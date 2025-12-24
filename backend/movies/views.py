from django.shortcuts import render
from rest_framework import viewsets, permissions
from django_filters import rest_framework as filters
from .models import Movie
from .serializers import MovieSerializer

from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

# Create your views here.


class MovieFilter(filters.FilterSet):
    # icontains означає "містить текст (ігноруючи регістр)"
    title = filters.CharFilter(lookup_expr='icontains')
    genre = filters.CharFilter(lookup_expr='icontains')
    director = filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Movie
        fields = ['title', 'genre', 'director']


class IsAdminOrReadOnly(permissions.BasePermission):
    def has_permission(self, request, view):
        # Дозволити всім читати (GET, HEAD, OPTIONS)
        if request.method in permissions.SAFE_METHODS:
            return True
        # Редагувати/видаляти - тільки якщо юзер залогінений І є персоналом
        return request.user and request.user.is_authenticated and request.user.is_staff


class MovieViewSet(viewsets.ModelViewSet):
    queryset = Movie.objects.all().order_by('-created_at')
    serializer_class = MovieSerializer
    permission_classes = [IsAdminOrReadOnly]

    filter_backends = (filters.DjangoFilterBackend,)
    filterset_class = MovieFilter


@api_view(['GET'])
@permission_classes([IsAuthenticated])
def get_profile(request):
    return Response({
        "id": request.user.id,
        "username": request.user.username,
        "email": request.user.email,
        "is_staff": request.user.is_staff,
        "is_superuser": request.user.is_superuser
    })

