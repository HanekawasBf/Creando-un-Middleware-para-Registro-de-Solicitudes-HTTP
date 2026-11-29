import json

from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt

from .models import Pelicula


def catalogo(request):
    # GET: devuelve todas las películas
    peliculas = list(Pelicula.objects.values("id", "titulo", "anio"))
    return JsonResponse(peliculas, safe=False)


@csrf_exempt  # para poder probar con Postman sin token CSRF
def agregar(request):
    # POST: agrega una película
    if request.method != "POST":
        return JsonResponse({"error": "Usa POST"}, status=405)

    datos = json.loads(request.body)
    pelicula = Pelicula.objects.create(titulo=datos["titulo"], anio=datos["anio"])
    return JsonResponse({"id": pelicula.id, "titulo": pelicula.titulo}, status=201)
