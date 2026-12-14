from django.db import models
from django.core.validators import MinLengthValidator 
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

def ValidatorTextoNoVacio(value):
    if not value.strip():
        raise ValidationError(
            "Mensaje ValidatorTextNoVacio: El campo no puede contener solo espacios en blanco."
        )

# Create your models here.
class Categoria(models.Model):
    nombre: str = models.CharField(
        max_length=100,
        validators=[
            MinLengthValidator(
                1,
                "Mensaje MinLengthValidator de Categoria: Debe tener al menos 1 caracter."
                ),
            ValidatorTextoNoVacio
            ]
        )
    
    class Meta:
        verbose_name = "Categoria"
        verbose_name_plural = "Categorias"
    
    def __str__(self):
        return self.nombre

class Etiqueta(models.Model):
    nombre: str = models.CharField(
        max_length=50,
        validators=[
            MinLengthValidator(
                1,
                "Mensaje MinLengthValidator de Etiqueta: Debe tener al menos 1 caracter."
                ),
            ValidatorTextoNoVacio
            ]
        )
    class Meta:
        verbose_name = "Etiqueta"
        verbose_name_plural = "Etiquetas"
    
    def __str__(self):
        return self.nombre

class Evento(models.Model):
    titulo = models.CharField(
        max_length=200,
        validators=[
            MinLengthValidator(
                3,
                "Mensaje MinLengthValidator de Titulo: Debe tener al menos 3 caracter."
            ),
            ValidatorTextoNoVacio
        ]
    )
    
    descripcion = models.TextField(
        validators=[
            MinLengthValidator(
                10,
                "Mensaje MinLengthValidator de descripcion: Debe tener al menos 10 caracter."
            ),
            ValidatorTextoNoVacio
        ]
    )
        
    lugar = models.CharField(
        max_length=150,
        validators=[
            MinLengthValidator(
                1,
                "Mensaje MinLengthValidator de lugar: Debe tener al menos 1 caracter."
            ),
            ValidatorTextoNoVacio
            ]
        )
    
    categoria = models.ForeignKey(
        Categoria,
        on_delete=models.PROTECT,
        null=True,
        blank=True,
        related_name="eventos"
    )
    
    etiquetas = models.ManyToManyField(
        Etiqueta,
        blank=True,
        related_name="eventos"
    )
    
    organizador = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name="eventos"
    )
     
    class Meta:
        verbose_name = "Evento"
        verbose_name_plural = "Eventos"
    
    def __str__(self):
        return self.titulo