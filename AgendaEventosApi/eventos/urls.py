from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework_simplejwt.views import (TokenObtainPairView,
                                            TokenRefreshView,
                                            TokenVerifyView)
from . import api

router = DefaultRouter()
# Categorias
router.register('categorias', api.CategoriaViewSet, basename='categoria')

# Eventos
router.register('eventos', api.EventoViewSet, basename='eventos')

# Etiquetas
# Etiqueta solo puede crear y obtener
router.register('etiquetas', api.EtiquetaListCreateAPIView, basename='etiquetas')

urlpatterns = [
    # Autenticacion
    path('auth/register/', api.RegistroView.as_view(), name="registro"),
    path('auth/token/', TokenObtainPairView.as_view(), name="token_obtain_pair"),
    path('auth/token/refresh/', TokenRefreshView.as_view(), name='token_refresh'),
    path('auth/profile/', api.PerfilView.as_view(), name='perfil'),
]


