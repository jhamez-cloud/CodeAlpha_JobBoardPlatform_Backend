from rest_framework import serializers
from .models import Resume
from candidate.serializers import CandidateSerializer
from joblisting.serializers import JobListingReadSerializer

class ResumeReadSerializer(serializers.ModelSerializer):
    candidate = CandidateSerializer()
    joblisting = JobListingReadSerializer()
    class Meta:
        model = Resume
        fields = '__all__'
        read_only_fields = ['resume_id', 'created_at', 'updated_at']

class ResumeWriteSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resume
        fields = ['resume_id', 'candidate', 'joblisting', 'resume_document', 'created_at', 'updated_at']
        read_only_fields = ['resume_id', 'created_at', 'updated_at']