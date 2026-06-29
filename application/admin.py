from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import JobApplication

# Register your models here.
@admin.register(JobApplication)
class JobApplicationAdmin(ModelAdmin):
    list_display = ('application_id','joblisting','candidate','resume','created_at','status')
    list_filter = ('status',)
    search_fields = ('application_id','candidate__fullname','resume__candidate__fullname')