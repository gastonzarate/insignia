from django import forms
from s3direct.widgets import S3DirectWidget
from transportes.models import Viaje




class FormNuevoViaje(forms.ModelForm):
    class Meta:
        model = Viaje
        fields=['cliente','chofer','fecha','precio','precio_km','kilometraje',
        'destino','destino_1','destino_2','destino_3','destino_4','destino_5','destino_6','destino_7','destino_8','destino_9',
        'origen','origen_1','origen_2','origen_3','origen_4','origen_5','origen_6','origen_7','origen_8','origen_9',
        'cantidad_animales','cantidad_animales_1','cantidad_animales_2','cantidad_animales_3','cantidad_animales_4','cantidad_animales_5','cantidad_animales_6','cantidad_animales_7','cantidad_animales_8','cantidad_animales_9',
        'precio_por_animal','precio_por_animal_1','precio_por_animal_2','precio_por_animal_3','precio_por_animal_4','precio_por_animal_5','precio_por_animal_6','precio_por_animal_7','precio_por_animal_8','precio_por_animal_9',
        'peajes','arranque','chasis', 'vehiculo']
       


