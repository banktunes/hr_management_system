from django.contrib.auth.models import User
from rest_framework import serializers
from .models import Employee

# --- User Serializer for creating system users ---
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email', 'first_name', 'last_name', 'password']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)  # hashes password properly
        return user

# --- Employee Serializer (you already have this) ---
class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'
