from rest_framework import serializers
from .models import Candidate

class CandidateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Candidate
        fields = ['candidate_id', 'fullname', 'email', 'phone', 'address', 'created_at', 'updated_at']
        read_only_fields = ['candidate_id', 'created_at', 'updated_at']