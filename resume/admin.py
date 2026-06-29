from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Resume

# Register your models here.
@admin.register(Resume)
class ResumeAdmin(ModelAdmin):
    list_display = ('resume_id','candidate','joblisting','resume_document','created_at','updated_at')
    search_fields = ('resume_id','candidate__fullname','joblisting__title')
    list_filter = ('created_at','joblisting__title')