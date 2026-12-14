from rest_framework import generics, viewsets, permissions, response, status, filters
from django.db.models.deletion import ProtectedError


from .models import Categoria, Etiqueta, Evento
from .serializers import (CategoriaSerializer, EtiquetaSerializer,
                          EventoSerializer, RegistroSerializer,
                          UsuarioSerializer)
from .paginacion import EventoPaginacion

# Permiso Dueño de evento
class EsOrganizadorOReadOnly(permissions.BasePermission):
    message = "Sin permiso, solo el organizador puede modificar o eliminar el evento."
    
    def has_object_permission(self, request, view, obj):
        if request.method in permissions.SAFE_METHODS:
            return True
        
        return obj.organizador == request.user


# Autheticacion

class RegistroView(generics.CreateAPIView):
    serializer_class = RegistroSerializer
    permission_classes = [permissions.AllowAny]
    authentication_classes = []

class PerfilView(generics.RetrieveAPIView):
    serializer_class = UsuarioSerializer
    permission_classes = [permissions.IsAuthenticated]
    
    def get_object(self):
        return self.request.user

# Categorías

class CategoriaViewSet(viewsets.ModelViewSet):
    queryset = Categoria.objects.order_by('nombre')
    serializer_class = CategoriaSerializer
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly
    ]
    pagination_class = None
    
    def destroy(self, request, *args, **kwargs):
        try:
            return super().destroy(request, *args, **kwargs)
        except ProtectedError:
            return response.Response(
                {
                    "detail": "No se puede eliminar una categoría con eventos asociados."
                },
                status=status.HTTP_409_CONFLICT
            )
# Eventos

class EventoViewSet(viewsets.ModelViewSet):

    filter_backends = [
        filters.SearchFilter,
        filters.OrderingFilter
    ]

    search_fields = [
        "titulo",
        "descripcion",
        "lugar"
    ]

    ordering_fields = ["titulo", "id"]
    ordering = ["titulo"]

    pagination_class = EventoPaginacion
    serializer_class = EventoSerializer

    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly,
        EsOrganizadorOReadOnly
    ]

    def get_queryset(self):

        queryset = Evento.objects.select_related(
            "categoria",
            "organizador"
        ).prefetch_related("etiquetas")

        if self.action != "list":
            return queryset

        categoria = self.request.query_params.get("categoria")

        if categoria and categoria.isdigit():
            queryset = queryset.filter(
                categoria_id=categoria
            )

        if (
            self.request.query_params.get("mios") == "1"
            and self.request.user.is_authenticated
        ):
            queryset = queryset.filter(
                organizador=self.request.user
            )

        return queryset

    def filter_queryset(self, queryset):

        if self.action == "list":
            return super().filter_queryset(queryset)

        return queryset

    def perform_create(self, serializer):
        serializer.save(organizador=self.request.user)

class EtiquetaListCreateAPIView(generics.ListCreateAPIView):
    queryset = Etiqueta.objects.order_by("nombre")
    serializer_class = EtiquetaSerializer
    permission_classes = [
        permissions.IsAuthenticatedOrReadOnly
    ]
    pagination_class = None