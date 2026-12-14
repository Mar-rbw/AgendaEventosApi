from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView)
from drf_spectacular.views import (SpectacularAPIView, SpectacularSwaggerView)
from . import api

router = DefaultRouter()
# Categorias
router.register('categorias', api.CategoriaViewSet, basename='categoria')

# Eventos
router.register('eventos', api.EventoViewSet, basename='evento')

urlpatterns = [
    path('', include(router.urls)),
    # Autenticacion
    path('auth/register/', api.RegistroView.as_view(), name="registro"),
    path('auth/token/', TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/profile/', api.PerfilView.as_view(), name='perfil'),
    # Etiquetas
    # Etiqueta solo puede crear y obtener
    path('etiquetas/', api.EtiquetaListCreateAPIView.as_view(), name='etiqueta_list_create'),
    # Ruta de Swagger
    path('api/schema/', SpectacularAPIView.as_view(), name='schema'),
    path('api/docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
]