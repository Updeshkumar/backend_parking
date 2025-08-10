from rest_framework import serializers
from django.contrib.auth import authenticate
from .models import User

class RegisterSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["mobile","password","name","email","profile_pic"]
        extra_kwargs = {"password": {"write_only": True}}

    def create(self, validated_data):
        return User.objects.create_user(**validated_data)

class LoginSerializer(serializers.Serializer):
    mobile = serializers.CharField()
    password = serializers.CharField()

    def validate(self, data):
        user = authenticate(mobile=data["mobile"], password=data["password"])
        if not user:
            raise serializers.ValidationError("Invalid mobile or password")
        data["user"] = user
        return data
