from django.db import models

# Create your models here.


class Movie(models.Model):
    title = models.CharField(max_length=255, verbose_name="Назва")
    description = models.TextField(verbose_name="Опис")
    release_year = models.IntegerField(verbose_name="Рік виходу")
    genre = models.CharField(max_length=100, verbose_name="Жанр")
    director = models.CharField(max_length=255, verbose_name="Режисер")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title
