from datetime import datetime
from pathlib import Path

from django.conf import settings
from django.utils import timezone

ARCHIVO_LOG = Path(settings.BASE_DIR) / "logs" / "requests.log"


class RegistroSolicitudesMiddleware:
    def __init__(self, get_response):
        self.get_response = get_response
        ARCHIVO_LOG.parent.mkdir(exist_ok=True)

    def __call__(self, request):
        # Hora local (America/Tijuana) en que se recibió la solicitud
        ahora = timezone.localtime().strftime("%Y-%m-%d %H:%M:%S %Z")
        entrada = f"{ahora} | {request.method} | {request.get_full_path()}\n"

        # "a" = agrega al final y conserva las entradas anteriores
        with open(ARCHIVO_LOG, "a", encoding="utf-8") as archivo:
            archivo.write(entrada)

        return self.get_response(request)
