from django.http import JsonResponse
from django.db.models.deletion import ProtectedError
from rest_framework.views import exception_handler


def manejador_excepciones(exc, context):

    if isinstance(exc, ProtectedError):
        return JsonResponse(
            {'detail': 'La categoría tiene eventos asociados.'},
            status=409
        )

    response = exception_handler(exc, context)

    if response is None:
        return None

    if response.status_code == 400:

        datos = response.data

        if isinstance(datos, dict) and "non_field_errors" in datos:
            datos = dict(datos)
            datos["detail"] = " ".join(
                datos.pop("non_field_errors")
            )

        return JsonResponse(
            datos,
            status=400,
            safe=False
        )
        
    if response.status_code == 401:
        return JsonResponse(
            {'detail': 'Autenticación inválida o requerida.'},
            status=401,
            headers={
            'WWW-Authenticate': response.get(
                'WWW-Authenticate', 'Bearer'
            )
        }
    )

    if response.status_code == 403:
        return JsonResponse(
            {'detail': 'No tiene permisos para realizar esta operación.'},
            status=403,
    )

    if response.status_code == 404:
        return JsonResponse(
            {'detail': 'El recurso solicitado no existe.'},
            status=404
    )

    return response