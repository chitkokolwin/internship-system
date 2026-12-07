from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import CustomUser


class CustomUserCreationForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True)
    last_name = forms.CharField(max_length=50, required=True)
    student_id = forms.CharField(max_length=10, required=True, label="Student ID")
    faculty = forms.CharField(max_length=100, required=True, label="Faculty / Department")

    class Meta(UserCreationForm.Meta):
        model = CustomUser
        fields = (
            "username",
            "first_name",
            "last_name",
            "email",
            "student_id",
            "faculty",
        )

from .models import CustomUser, InternshipRequest


class InternshipRequestForm(forms.ModelForm):
    class Meta:
        model = InternshipRequest
        fields = ('company_name', 'position')
        labels = {
            'company_name': 'Company / Organization Name',
            'position': 'Internship Role / Position',
        }