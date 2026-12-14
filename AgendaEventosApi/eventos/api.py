from rest_framework import generics

class RegistroView(generics.CreateAPIView):
    pass

class PerfilView(generics.RetrieveAPIView):
    pass

class EtiquetaListCreateAPIView(generics.ListCreateAPIView):
    pass
#    queryset = x.objects.all()
#    serializer_class = xSerializer