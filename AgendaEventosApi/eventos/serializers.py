from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from django.contrib.auth.models import User

from .models import Categoria, Etiqueta, Evento

class CategoriaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Categoria
        fields = ["id", "nombre"]
        read_only_fields = ["id"]

class EtiquetaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Etiqueta
        fields = ["id", "nombre"]
        read_only_fields = ["id"]

class EventoSerializer(serializers.ModelSerializer):
    categoria_detalle = CategoriaSerializer(source="categoria", read_only=True)
    etiquetas_detalle = EtiquetaSerializer(source="etiquetas", many=True, read_only=True)
    organizador = serializers.CharField(
        source="organizador.username",
        read_only=True
    )
    
    class Meta:
        model = Evento
        fields = ["id", "titulo", "descripcion", "lugar", "categoria", "categoria_detalle", "etiquetas", "etiquetas_detalle", "organizador"]
        read_only_fields = ["id"]
        
class UsuarioSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "username", "email"]
        read_only_fields = ["id"]
        
class RegistroSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, validators=[validate_password], trim_whirespace=False)
    password2 = serializers.CharField(write_only=True, trim_whirespace=False, label="Confirmar contraseña")
    
    class Meta:
        model = User
        fields = ["id", "username", "email", "password", "password2"]
        read_only_fields = ["id"]
        
    def validate(self, attrs):
        if attrs["password"] != attrs["password2"]:
            raise serializers.ValidationError({"password2": ["Las contraseñas no coinciden."]})
        return attrs

    def create(self, validated_data):
        validated_data.pop("password2")
        return User.objects.create_user(**validated_data)