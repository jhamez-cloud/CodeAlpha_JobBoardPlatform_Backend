from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Candidate

# Register your models here.
@admin.register(Candidate)
class CandidateAdmin(ModelAdmin):
    list_display = ('candidate_id','fullname','email','phone','address','updated_at')
    search_fields = ('candidate_id','fullname','email','phone')
    list_filter = ('created_at','updated_at')