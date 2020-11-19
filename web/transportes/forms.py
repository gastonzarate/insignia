from django import forms
from s3direct.widgets import S3DirectWidget
from transportes.models import Viaje




class FormNuevoViaje(forms.ModelForm):
    class Meta:
        model = Viaje
        fields=['cliente','chofer','fecha','precio','precio_km','kilometraje',
        'destino','destino_1','destino_2','destino_3','destino_4','destino_5','destino_6','destino_7','destino_8','destino_9',
        'origen','origen_1','origen_2','origen_3','origen_4','origen_5','origen_6','origen_7','origen_8','origen_9',
        'peajes','arranque','cantidad_animales','precio_por_animal','chasis']
       


