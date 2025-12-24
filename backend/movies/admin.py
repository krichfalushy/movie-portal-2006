from django.contrib import admin
from .models import Movie

# Register your models here.


@admin.register(Movie)
class MovieAdmin(admin.ModelAdmin):
    list_display = ('title', 'release_year', 'genre', 'director')
    search_fields = ('title', 'director')
    list_filter = ('genre', 'release_year')
