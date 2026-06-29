from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import JobListing

# Register your models here.
@admin.register(JobListing)
class JobListingAdmin(ModelAdmin):
    list_display = ('job_id','title','employer','employment_type','salary','deadline','updated_at')
    search_fields = ('job_id','title','employer__name')
    list_filter = ('created_at','updated_at')