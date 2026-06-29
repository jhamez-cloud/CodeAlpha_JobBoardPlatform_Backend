from rest_framework import serializers
from .models import JobApplication
from joblisting.serializers import JobListingReadSerializer
from candidate.serializers import CandidateSerializer
from resume.serializers import ResumeReadSerializer

class JobApplicationWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = JobApplication
        fields = ['application_id', 'joblisting', 'candidate', 'resume', 'created_at', 'status', 'updated_at']
        read_only_fields = ['application_id', 'created_at', 'updated_at']

class JobApplicationReadSerializer(serializers.ModelSerializer):
    joblisting = JobListingReadSerializer()
    candidate = CandidateSerializer()
    resume = ResumeReadSerializer()
    class Meta:
        model = JobApplication
        fields = '__all__'
        read_only_fields = ['application_id','created_at','updated_at']