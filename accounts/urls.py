from django.urls import path
from . import views
from django.urls import path
from .views import InternshipRequestListCreateView, InternshipRequestDetailView

urlpatterns = [
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('lecturer/', views.lecturer_dashboard, name='lecturer_dashboard'),
    path('profile/', views.profile_view, name='profile'),
    path('register/', views.register_view, name='register'),
    path('requests/new/', views.create_internship_request, name='create_request'),
    path('requests/<int:pk>/status/', views.update_request_status, name='update_request_status'),
    path('api/v1/internships/', InternshipRequestListCreateView.as_view(), name='internship-list-create'),
    path('api/v1/internships/<int:pk>/', InternshipRequestDetailView.as_view(), name='internship-detail'),
]
