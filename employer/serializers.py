from rest_framework import serializers
from .models import Employer

class EmployerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employer
        fields = ['employer_id', 'name', 'email', 'phone', 'address', 'description', 'created_at', 'updated_at']
        read_only_fields = ['employer_id', 'created_at', 'updated_at']