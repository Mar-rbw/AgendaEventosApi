from rest_framework import generics, viewsets

class RegistroView(generics.CreateAPIView):
    pass

class PerfilView(generics.RetrieveAPIView):
    pass

class CategoriaViewSet(viewsets.ModelViewSet):
    pass
#    queryset = x.objects.order_by('y')
#    serializer_class = xSerializer

class EventoViewSet(viewsets.ModelViewSet):
    pass
#    queryset = x.objects.order_by('y')
#    serializer_class = xSerializer

class EtiquetaListCreateAPIView(generics.ListCreateAPIView):
    pass
#    queryset = x.objects.all()
#    serializer_class = xSerializer