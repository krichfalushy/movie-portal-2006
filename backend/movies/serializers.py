from rest_framework import serializers
from .models import Movie
from django.contrib.auth import get_user_model

User = get_user_model()


class MovieSerializer(serializers.ModelSerializer):
    class Meta:
        model = Movie
        fields = '__all__'


class CustomUserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User

        fields = ('id', 'username', 'email', 'is_staff', 'is_superuser')
        read_only_fields = ('is_staff', 'is_superuser')

