from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import MovieViewSet, get_profile

router = DefaultRouter()
router.register(r'movies', MovieViewSet)

urlpatterns = [
    path('profile/', get_profile),
] + router.urls
