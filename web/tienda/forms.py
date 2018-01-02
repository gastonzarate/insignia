from django import forms
from s3direct.widgets import S3DirectWidget

from tienda.models import SuscriptoNewsletter, SubcategoriaRopa, Sexo, Marca, Tamaño, Color, Prenda


class NewsletterForm(forms.ModelForm):
    class Meta:
        model=SuscriptoNewsletter
        fields=["email"]
        widgets={
            "email":forms.EmailInput(attrs={"class":"form-control","placeholder":"Tu email","required":True})
        }

class FormNuevoProducto(forms.ModelForm):
    class Meta:
        model = Prenda
        fields=['nombre','descripcion','subcategoria','precio','descuento','sexo','tamaño','color','foto1','foto2','foto3','foto4','foto5','cantidad']
        widgets={
            'nombre':forms.TextInput(attrs={'class':'form-control'}),
            'descripcion':forms.TextInput(attrs={'class':'form-control'}),
            'subcategoria':forms.Select(attrs={"required": True, "class": "form-control subcategoria-producto"}),
            'precio':forms.NumberInput(attrs={'class':'form-control'}),
            'descuento':forms.NumberInput(attrs={'class':'form-control'}),
            'sexo':forms.Select(attrs={"required": True, "class": "form-control"}),
            'tamaño':forms.Select(attrs={"required": True, "class": "form-control tamaño-producto"}),
            'color':forms.Select(attrs={"required": True, "class": "form-control color-producto"}),
            'cantidad':forms.NumberInput(attrs={'class':'form-control'})
        }