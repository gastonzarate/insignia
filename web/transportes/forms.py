from django import forms
from s3direct.widgets import S3DirectWidget
from transportes.models import Viaje




class FormNuevoViaje(forms.ModelForm):
    class Meta:
        model = Viaje
        fields=['cliente','chofer','fecha','precio','precio_km','kilometraje','destino','origen','peajes','arranque','cantidad_animales','precio_por_animal','chasis']
       


