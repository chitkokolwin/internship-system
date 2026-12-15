from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.core.exceptions import PermissionDenied
from django.contrib.auth.models import Group
from .forms import CustomUserCreationForm
from .models import CustomUser
from django.shortcuts import render, redirect, get_object_or_404
from .models import CustomUser, InternshipRequest
from .forms import CustomUserCreationForm, InternshipRequestForm

def user_login(request):
    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            messages.success(request, f"Welcome back, {user.username}!")
            return redirect('dashboard')
        else:
            messages.error(request, "Invalid username or password.")
    else:
        form = AuthenticationForm()
    return render(request, 'accounts/login.html', {'form': form})


def user_logout(request):
    logout(request)
    messages.info(request, "You have been logged out.")
    return redirect('login')



@login_required
def dashboard(request):
    user = request.user
    is_admin = user.is_superuser or user.groups.filter(name='Admin').exists()
    is_lecturer = user.groups.filter(name='Lecturer').exists()
    is_student = user.groups.filter(name='Student').exists()

    if is_admin:
        role = 'Admin'
    elif is_lecturer:
        role = 'Lecturer'
    elif is_student:
        role = 'Student'
    else:
        role = 'Unassigned'

    context = {
        'user': user,
        'role': role,
        'is_admin': is_admin,
        'is_lecturer': is_lecturer,
        'is_student': is_student,
    }

    if is_admin:
        context['total_users'] = CustomUser.objects.count()
        context['student_count'] = CustomUser.objects.filter(groups__name='Student').count()
        context['lecturer_count'] = CustomUser.objects.filter(groups__name='Lecturer').count()
        context['recent_users'] = CustomUser.objects.order_by('-date_joined')[:5]
        context['all_requests'] = InternshipRequest.objects.select_related('student').order_by('-created_at')

    if is_lecturer:
        context['review_requests'] = InternshipRequest.objects.select_related('student').order_by('-created_at')

    if is_student:
        context['my_requests'] = InternshipRequest.objects.filter(student=user).order_by('-created_at')

    return render(request, 'accounts/dashboard.html', context)


@login_required
def lecturer_dashboard(request):
    if not (request.user.groups.filter(name='Lecturer').exists() or request.user.is_superuser):
        raise PermissionDenied

    all_requests = InternshipRequest.objects.select_related('student').order_by('-created_at')
    return render(request, 'accounts/lecturer_dashboard.html', {
        'requests': all_requests,
        'role': 'Lecturer',
    })

@login_required
def profile_view(request):
    groups = request.user.groups.values_list('name', flat=True)
    if groups:
        role = ", ".join(groups)
    elif request.user.is_superuser:
        role = "Superuser / Admin"
    else:
        role = "Unassigned"

    return render(request, 'accounts/profile.html', {
        'user': request.user,
        'role': role,
    })
def register_view(request):
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        form = CustomUserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            student_group, _ = Group.objects.get_or_create(name='Student')
            user.groups.add(student_group)
            messages.success(request, "Account created successfully! Please log in.")
            return redirect('login')
    else:
        form = CustomUserCreationForm()

    return render(request, 'accounts/register.html', {'form': form})

@login_required
def create_internship_request(request):
    is_student = request.user.groups.filter(name='Student').exists()
    if not (is_student or request.user.is_superuser):
        raise PermissionDenied

    if request.method == 'POST':
        form = InternshipRequestForm(request.POST)
        if form.is_valid():
            internship_req = form.save(commit=False)
            internship_req.student = request.user
            internship_req.save()
            messages.success(request, "Internship request submitted for lecturer review.")
            return redirect('dashboard')
    else:
        form = InternshipRequestForm()

    return render(request, 'accounts/create_request.html', {'form': form})


@login_required
def update_request_status(request, pk):
    is_lecturer = request.user.groups.filter(name='Lecturer').exists()
    if not (is_lecturer or request.user.is_superuser):
        raise PermissionDenied

    internship_req = get_object_or_404(InternshipRequest, pk=pk)
    if request.method == 'POST':
        new_status = request.POST.get('status')
        if new_status in ['Approved', 'Rejected', 'Pending']:
            internship_req.status = new_status
            internship_req.save()
            messages.success(
                request,
                f"Request for {internship_req.student.username} marked as {new_status}."
            )

    next_url = request.POST.get('next') or 'dashboard'
    return redirect(next_url)

# accounts/views.py (append at the bottom)
from rest_framework import generics
from .serializers import InternshipRequestSerializer


class InternshipRequestListCreateView(generics.ListCreateAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer

    def perform_create(self, serializer):
        serializer.save(student=self.request.user)


class InternshipRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = InternshipRequest.objects.all()
    serializer_class = InternshipRequestSerializer