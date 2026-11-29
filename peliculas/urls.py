from django.urls import path

from . import views

urlpatterns = [
    path("peliculas/", views.catalogo),
    path("peliculas/agregar/", views.agregar),
]
