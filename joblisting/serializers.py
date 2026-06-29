from rest_framework import serializers
from .models import JobListing
from employer.serializers import EmployerSerializer

class JobListingWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobListing
        fields = ['job_id', 'employer', 'title', 'description', 'location', 'employment_type', 'salary', 'deadline', 'created_at', 'updated_at']
        read_only_fields = ['job_id', 'created_at', 'updated_at']

class JobListingReadSerializer(serializers.ModelSerializer):
    employer = EmployerSerializer()
    job_available = serializers.ReadOnlyField()
    class Meta:
        model = JobListing
        fields = '__all__'
        read_only_fields = ['job_id', 'created_at', 'updated_at']