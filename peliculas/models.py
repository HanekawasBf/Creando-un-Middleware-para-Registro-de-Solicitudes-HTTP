from django.db import models


class Pelicula(models.Model):
    titulo = models.CharField(max_length=100)
    anio = models.IntegerField()

    def __str__(self):
        return self.titulo
