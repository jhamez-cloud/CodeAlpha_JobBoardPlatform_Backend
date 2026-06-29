from django.contrib import admin
from unfold.admin import ModelAdmin
from .models import Employer

# Register your models here.
@admin.register(Employer)
class EmployerAdmin(ModelAdmin):
    list_display = ('employer_id','name','email','phone','address','updated_at')
    search_fields = ('employer_id','name','email','phone')