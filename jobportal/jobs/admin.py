from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import EmployerProfile, Job, Application

@admin.register(EmployerProfile)
class EmployerProfileAdmin(admin.ModelAdmin):
    list_display = ("user", "company_name", "created_at")
    search_fields = ("company_name", "user__username")
    list_filter = ("created_at",)


@admin.register(Job)
class JobAdmin(admin.ModelAdmin):
    list_display = ("title", "company", "location", "employer", "posted_at")
    search_fields = ("title", "company", "location")
    list_filter = ("location", "posted_at")
    ordering = ("-posted_at",)


@admin.register(Application)
class ApplicationAdmin(admin.ModelAdmin):
    list_display = ("job", "applicant", "status", "applied_at")
    search_fields = ("job__title", "applicant__username")
    list_filter = ("status", "applied_at")
    ordering = ("-applied_at",)
