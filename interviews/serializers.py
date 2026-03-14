from rest_framework import serializers
from .models import Interview

class InterviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Interview
        fields = ['id', 'user', 'interview_type', 'score', 'feedback', 'created_at']
        read_only_fields = ['user', 'created_at']
