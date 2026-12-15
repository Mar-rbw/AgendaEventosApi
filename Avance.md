# Creación de proyecto

Se reviso

https://www-freecodecamp-org.translate.goog/news/how-to-build-a-rest-api-in-django/?_x_tr_sl=en&_x_tr_tl=es&_x_tr_hl=es&_x_tr_pto=tc

# Revisión de proyecto de api GTA

Se utilizo el siguiente codigo como referencia para la creación de urls y el detalle de cada endpoint. Se dejaran comentados para no producir error hasta la creación del mismo

```python
from django.urls import include, path
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView,
                                            TokenVerifyView)

from . import api # desde la raiz de la app importamos el archiv api.py

router = DefaultRouter()
router.register('categorias', api.CategoriaViewSet, basename='categoria')
router.register('tecnologias', api.TecnologiaViewSet, basename='tecnologia')
router.register('proyectos', api.ProtectoViewSet, basename='proyecto')

urlpatterns = [
    path('', include(router.urls)),
    # Autenticacion con JWT
    path('auth/register/', api.RegistroView.as_view(), name="registro"),
    path('auth/token/', TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/token/verify/', TokenVerifyView.as_view(), name='token_verify'),
    path('auth/profile/', api.PerfilView.as_view(), name='perfil')
]
```

# Busqueda de información sobre APi view
Se reviso la ppt 21
https://medium.com/@moizsardar056/mastering-generic-views-in-django-django-rest-framework-drf-183699e95f79

# Se empezo a crear el model

- Se reviso formato de los datos
- Se utilizara el modelo Auth_user proporcionado por django para el usuario
- Se reviso para ver los validators que podria ayudar en la validaciones del modelo:
https://docs.djangoproject.com/en/6.1/ref/validators/
- AL no encontrar un validador dedicado a espacio en blanco, se utilizo la IA para generar un validator y formatter para titulo.
- Entre las propuestas se sugiriero utilizar el validador basado en regex. El resultado fue el siguiente:
```python
sin_espacios_extremos = RegexValidator(
    regex=r"^\S(.*\S)?$",
    message="No se permiten espacios en blanco al inicio o al final.",
)
```
Se descarto el uso de la función. Por la forma planteada, el regex se volvia innecesariamente complejo y complejo su mantenibilidad a futuro sin fuertes conocimientos del mismo.

Otra propuesta dada fue la siguiente y seleccionada
```python
def validar_sin_espacios_extremos(value):
    if isinstance(value, str) and value != value.strip():
        raise ValidationError(
            "No se permiten espacios en blanco al inicio o al final."
        )


class Etiqueta(models.Model):
    nombre = models.CharField(
        max_length=100,
        validators=[validar_sin_espacios_extremos],
    )

    def save(self, *args, **kwargs):
        if isinstance(self.nombre, str):
            # Formatea espacios internos dobles y extremos antes de guardar
            self.nombre = re.sub(r"\s+", " ", self.nombre.strip())
        super().save(*args, **kwargs)
```

-Se selecciono el siguiente codigo al presentar con mayor simplesa y mantenibilidad el uso de regex. Donde el validator, revisa si no se aplico un strip y el save le da el formato con el uso de regex más comprensible
-Pensamiento del relator: No dar un limite de caracteres a una descripcion puede ser peligroso? Bueno, no esta declarado en el contrato y tampoco puedo predecir la extensión del json a entregar. Entonces, nada que hacerle por ahora. Tambien tendria que hacerle un tratamiento de trim?? pero la extensión de una descripción no se podria explotar algo. Deberia agregar tildes?? pero y si no tengo la sqlite no configurada para tildes?
- Parece que soy estupido y no diferencie lo que era el gatillante del save en models y en el serializers al momento de aplicar y guardar los datos. Se movera su manejo a el serializer.
- Se termino de configurar el models.py
- Se procedio con un check, hubo un error en views. Se hizo el cambio en path('api/v1/', include('eventos.urls')). Hubo un error de AttributeError: module 'eventos.api' has no attribute 'CategoriaViewSet'. Did you mean: 'CategoriaViewSetViewSet'? Era que CategoriaViewSetViewSet y no CategoriaViewSet en api.py. Ahora el check no presenta problemas.
- Se logro makemigrations, migrate, showmigrations sobre eventos

# Serializers
## Revisión de repo GTA
- Se reviso el contenido de la repo
- Se encontro https://www-django--rest--framework-org.translate.goog/api-guide/fields/?_x_tr_sl=en&_x_tr_tl=es&_x_tr_hl=es&_x_tr_pto=tc#charfield
- Se encontro lo siguiente
```
read_only¶
Los campos de solo lectura se incluyen en la salida de la API, pero no deben incluirse en la entrada durante las operaciones de creación o actualización. Cualquier campo de solo lectura que se incluya incorrectamente en la entrada del serializador será ignorado.

Configure esto para True garantizar que el campo se utilice al serializar una representación, pero no al crear o actualizar una instancia durante la deserialización.

Por defecto es False

Firma: CharField(max_length=None, min_length=None, allow_blank=False, trim_whitespace=True)

max_length- Valida que la entrada no contenga más de este número de caracteres.
min_length- Valida que la entrada contenga al menos este número de caracteres.
allow_blank- Si se establece en True, la cadena vacía se considerará un valor válido. Si se establece en , Falsela cadena vacía se considerará inválida y generará un error de validación. El valor predeterminado es False.
trim_whitespace- Si se establece en , True se recortan los espacios en blanco iniciales y finales. El valor predeterminado es True.
```
- Se realizo una modificación para hacer seguimiento a posterior. Se creo en el serializador organizador con el proposito de al llamar, pase el nombre y no el numero de id para ver si realmente funciono la relación. 
- Se termino de crear los serializers.


# JWT
## COnfiguración de JWT
- Se reviso el ppt 22.
- Se termino de configurar JWT en el entorno
-Se realizarón la serialización y queryset y permisos
- Se esta revisando detalle de cada endpoint en la tabla respyestas esperadas estaban la información de paginación
- Se tuvo que buscar una opcion de commit para los serializadores para utilizar al usuario loggiado sea guardado como organizador al momento de crear un evento.
- Se encontro https://medium.com/@lakshminp/drf-object-creation-methods-60476bb9783e
```python
def perform_create(self, serializer):
    serializer.save(owner=self.request.user)
```
- Intente pero hubo error. Se me olvido lo siguiente:
# urls.py
from django.urls import path
from .views import ProductListAPI
urlpatterns = [
    path("api/products/", ProductListAPI.as_view(), name="product_list_api"),
]

Why .as_view() Is Required
Core Reason:
Django expects a function, but you wrote a class
- Y me acabo de dar cuenta que me falta, "Genio"
```python
path('', include(router.urls)),
```
- Debo buscar sobre como crear permisos personalizados.
- Encontre https://testdriven-io.translate.goog/blog/built-in-permission-classes-drf/?_x_tr_sl=en&_x_tr_tl=es&_x_tr_hl=es&_x_tr_pto=sge
- No se encontro lo que buscaba. 
Encontre:
https://www.django-rest-framework.org/api-guide/permissions/#djangoobjectpermissions
- Se nombra especificamente el hacer custom permissions
Encontre el codigo necesario 
```python
class IsOwnerOrReadOnly(permissions.BasePermission):
    """
    Object-level permission to only allow owners of an object to edit it.
    Assumes the model instance has an `owner` attribute.
    """

    def has_object_permission(self, request, view, obj):
        # Read permissions are allowed to any request,
        # so we'll always allow GET, HEAD or OPTIONS requests.
        if request.method in permissions.SAFE_METHODS:
            return True

        # Instance must have an attribute named `owner`.
        return obj.owner == request.user
```
- Pensamientos de redactor: No habiamos dejado un protect en etiqueta? que error era si uno queria borrar algo con protect? 401? 410? Vamos a buscarlo. Genuinamente no me acuerdo
- Se pregunto en google "Que error genera intentar borrar algo en una base de datos relacional con un atributo protegido" y la IA(Gemini creo) respondio "Al intentar borrar un registro que está siendo referenciado por una clave foránea (ForeignKey) con on_delete=models.PROTECT, Django lanza la excepción ProtectedError (django.db.models.deletion.ProtectedError).

¿Qué ocurre en la API (Django / DRF)?

• Si no capturas la excepción: El servidor fallará internamente y devolverá un error HTTP 500 Internal Server Error.
• Si usas Django REST Framework (DRF) sin manejo personalizado: DRF no captura ProtectedError por defecto (a diferencia de otras excepciones propias), por lo que también responderá con un 500 Internal Server Error.

¿Cómo manejarlo correctamente en una API?

Para evitar el error 500 y darle una respuesta clara al cliente, debes capturar la excepción en el método destroy de tu vista (APIView o ModelViewSet) y devolver un código HTTP 400 Bad Request o 409 Conflict"


-No estuve ni cerca. A ver... Si intenta borrar con protect, manda un ProtectError(categorizada como excepcion). En ese caso, el servidor falla y manda un error 500 si no es manejado. Se sugiere utilizar el método destroy de en este caso ModelViewSet para devolver un 400 o 409
- Nada que ver, era Categoria y no etiqueta. Ta potente el olvido.


## CORS
- Creo que despues de toda la configuración podria implementar el CORS para probar la integración.-
- Se abre el ppt 27
- Se termino de configurar el CORS en settings y  cambio a   'http://127.0.0.1:3000','http://localhost:3000'.
- Se hizo Check. Hubo el siguiente error TypeError: Field.__init__() got an unexpected keyword argument 'trim_whirespace'
- Era un error de escritura  en trim_whitespace
- Ya no hay error en Check
- Si funciona el CORS siii.

## Paginación 

- Según el diagnostico nos presenta lo siguiente

A5 · Listado de eventos: paginación, búsqueda y filtros — 2/9
✓
A5.1 [E1 · Núcleo] El listado trae el sobre count, next, previous y results
✗
A5.2 [E1 · Núcleo] Tamaño de página por defecto 6 y "next" apunta a la página 2
La primera página debe traer 6 eventos y trae 1.
✗
A5.3 [E1 · Núcleo] La segunda página trae los 4 restantes, con next null y previous con URL
La página 2 debe traer 4 eventos y trae 1.
✗
A5.4 [E1 · Avanzado] page_size cambia el tamaño de la página
Con page_size=3 deben venir 3 eventos y vienen 1.
✓
A5.5 [E1 · Núcleo] Una página que no existe responde 404 con "detail"
✗
A5.6 [E1 · Avanzado] search busca en título, descripción y lugar, sin distinguir mayúsculas
La búsqueda debe considerar el campo descripcion.
✗
A5.7 [E1 · Avanzado] ordering: por defecto titulo ascendente; admite titulo, id y prefijo -
La API no respondió o la petición fue bloqueada (¿API apagada, URL base incorrecta o CORS sin configurar?).
✗
A5.8 [E1 · Avanzado] categoria filtra por id; un valor no numérico se ignora
El filtro por categoría debe devolver 2 eventos y devolvió 12.
✗
A5.9 [E1 · Avanzado] mios=1: con token solo los eventos del usuario; sin token se ignora
Con token, mios=1 debe devolver los 8 eventos de ana y devolvió 12.

- Entonces, a seguir con el sistema de paginación
- Encontre en https://www.django-rest-framework.org/api-guide/pagination/#details-and-limitations
- La forma en que el usuario pueda pedir menos elementos de una pagina. Si este tiene una tanda de 6 y pide 3 se le dan 3 pero si supera los 6 no lo toma
-Pensamiento del relator: Quien dijo que era buena idea crear limitOff para las paginaciones. Podria servir para redes sociales pero sigo asustado que posiblemente Python pueda soporta esa carga con el patron de diseño observador. Quien hizo esa configuración estaba loco.
 - Con eso deberia estar listo
 ## Filtros
Se me olvido agregar esto
https://www.django-rest-framework.org/api-guide/viewsets/
- Bueno se logro implementar 

## Que no se te olviden las credenciales
Username: admin
Email address: admin@admin.cl 
Password: Admin2143

# Implementación de Swagger
- Se coloco drf-spectacular en requiremnts
- Se integro a Installed_apps
- Se agrego Default_Schema_Class
- Se implemento Spectacular_settings
- Se importaron las API views y se agregaron a la urls
- Se creo un usuario para pruebas
Credenciales:
Steven
Steven2143

## Manejo de excepciones
- Se revisaron la ppt 19
- Se intento buscar más información sobre el manejo de excepciones personalizados
https://www-django--rest--framework-org.translate.goog/api-guide/exceptions/?_x_tr_sl=en&_x_tr_tl=es&_x_tr_hl=es&_x_tr_pto=tc#custom-exception-handling
- Se encontro Parsers cuando se exploro entre los articulos 
-Se encontro 
```python
The default set of parsers may be set globally, using the DEFAULT_PARSER_CLASSES setting. For example, the following settings would allow only requests with JSON content, instead of the default of JSON or form data.


REST_FRAMEWORK = {
    'DEFAULT_PARSER_CLASSES': [
        'rest_framework.parsers.JSONParser',
    ]
}

```
- Se integro "EXCEPTION_HANDLER": "eventos.exceptions.manejador_excepciones" para los custom exceptions
- Se creo exceptions.py
- Se integra el siguiente código 

```python
from rest_framework.views import exception_handler

def custom_exception_handler(exc, context):
    # Call REST framework's default exception handler first,
    # to get the standard error response.
    response = exception_handler(exc, context)

    # Now add the HTTP status code to the response.
    if response is not None:
        response.data['status_code'] = response.status_code

    return response
```
- Se tuvo que utilizar ia para arreglar el siguiente codigo:
```python
if response.status_code == 401:
    return JsonResponse(
        {'detail': 'Autenticación inválida o requerida.'},
        status=401,
        headers=dict(response.headers),
        content_type='application/json'
    )
```
headers=dict(response.headers) daba problemas para almacenar el encabezado. Se podria utilizar www-authentication, bear.
- Se le consulto a la IA para cubrir los casos de details junto con errores especificos
- non_field_errors soporta los errores generales
    if response.status_code == 400:
        datos = response.data
        if isinstance(datos, dict) and 'non_field_errors' in datos:
            datos = dict(datos)
            datos['detail'] = ' '.join(
                datos.pop('non_field_errors')
            )
        return JsonResponse(
            datos,
            status=400,
            safe=False
        )

# Https
- Se empezo a crear y organizar los https como si fuera una base
- Se logro diseñar la base de los http
- Se le pregunto en el buscador directamente "declarar constantes en http". -Se consiguio la siguiente información
```python
@baseUrl = https://ejemplo.com
@token = tu_token_aqui

GET {{baseUrl}}/usuarios
Authorization: Bearer {{token}}
```
- Se le paso a la IA el archivo http para mejorar la legibilidad y escritura de comentarios
- Al momento de hacer pruebas de filtro.http. Se encontro lo siguiente
### E1 - Categoria Unicode - limite adicional
## Ojito
GET {{baseUrl}}/eventos/?categoria=%C2%B2 HTTP/1.1
- La solución es agregar categoria.isascii()
- Se reviso la ppt 28
- Se agrego limitar peticiones: throttling
