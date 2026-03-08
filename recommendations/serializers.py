from rest_framework import serializers
from .models import Student, Professor, Skill, RecommendationRequest, RecommendationLetter

class StudentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Student
        fields = ['id', 'name', 'email', 'university', 'created_at']

class ProfessorSerializer(serializers.ModelSerializer):
    class Meta:
        model = Professor
        fields = ['id', 'name', 'email', 'department', 'created_at']

class SkillSerializer(serializers.ModelSerializer):
    class Meta:
        model = Skill
        fields = ['id', 'name']

class RecommendationRequestSerializer(serializers.ModelSerializer):
    student_name = serializers.ReadOnlyField(source='student.name')
    professor_name = serializers.ReadOnlyField(source='professor.name')

    class Meta:
        model = RecommendationRequest
        fields = ['id', 'student', 'student_name', 'professor', 'professor_name', 'message', 'status', 'created_at']

class RecommendationLetterSerializer(serializers.ModelSerializer):
    class Meta:
        model = RecommendationLetter
        fields = ['id', 'request', 'content', 'skills', 'created_at']