from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import CustomUser, InternshipRequest

admin.site.register(CustomUser, UserAdmin)


@admin.register(InternshipRequest)
class InternshipRequestAdmin(admin.ModelAdmin):
    list_display = ('student', 'company_name', 'position', 'status', 'created_at')
    list_filter = ('status', 'created_at')
    search_fields = ('student__username', 'student__student_id', 'company_name', 'position')