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

