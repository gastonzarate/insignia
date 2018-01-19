from django import forms
from s3direct.widgets import S3DirectWidget
from tienda.models import SuscriptoNewsletter, SubcategoriaRopa, Sexo, Marca, Tamaño, Color, Prenda,Ejemplar, PaginaPrincipalImagenes,Sorteo, Participantes, Envio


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
        fields=['nombre','descripcion','subcategoria','descuento','sexo','foto1','foto2','foto3','foto4','foto5']
        widgets={
            'nombre':forms.TextInput(attrs={'class':'form-control'}),
            'descripcion':forms.TextInput(attrs={'class':'form-control'}),
            'subcategoria':forms.Select(attrs={"required": True, "class": "form-control subcategoria-producto"}),
            'descuento':forms.NumberInput(attrs={'class':'form-control'}),
            'sexo':forms.Select(attrs={"required": True, "class": "form-control"})
        }

class NuevoEjemplarFormulario(forms.ModelForm):
    class Meta:
        model= Ejemplar
        fields=["color","tamaño","precio","cantidad"]
        widgets={
            'tamaño': forms.Select(attrs={"required": True, "class": "form-control tamaño-producto"}),
            'color': forms.Select(attrs={"required": True, "class": "form-control color-producto"}),
            'cantidad': forms.NumberInput(attrs={'class': 'form-control'}),
            'precio': forms.NumberInput(attrs={'class': 'form-control'}),
        }

class FormPaginaPrincipalImagenes(forms.ModelForm):
    class Meta:
        model = PaginaPrincipalImagenes
        fields=["fotohead","fotocarrusel1","fotocarrusel2","fotocarrusel3"]

class NuevoSorteoForm(forms.ModelForm):
    class Meta:
        model=Sorteo
        fields=['nombre','descripcion','foto','fecha_finalizacion']
        widgets={
            'nombre':forms.TextInput(attrs={'class':'form-control','required':True}),
            'descripcion':forms.TextInput(attrs={'class':'form-control','required':True}),
            'fecha_finalizacion':forms.DateInput(attrs={'class':'form-control','placeholder':"dd/mm/aaaa",'required':True}),
        }

class ParticipanteForm(forms.ModelForm):
    class Meta:
        model = Participantes
        fields=['nombre','dni','email']
        widgets={
            'nombre':forms.TextInput(attrs={'class':'form-control text-center','placeholder':'Nombre','required':True}),
            'dni':forms.TextInput(attrs={'class':'form-control text-center','placeholder':'DNI','required':True}),
            'email':forms.EmailInput(attrs={'class':'form-control text-center','placeholder':'Email','required':True})
        }

class EnvioForm(forms.ModelForm):
    class Meta:
        model = Envio
        fields=['nombre','apellido','celular','email','provincia','localidad','direccion','codigo_postal']
        widgets={
            'nombre':forms.TextInput(attrs={'class':'form-control text-center','required':True}),
            'apellido':forms.TextInput(attrs={'class':'form-control text-center','required':True}),
            'celular':forms.TextInput(attrs={'class':'form-control text-center','required':True}),
            'email':forms.EmailInput(attrs={'class':'form-control text-center','required':True}),
            'provincia':forms.Select(attrs={'class':'form-control text-center','required':True}),
            'localidad':forms.TextInput(attrs={'class':'form-control text-center','required':True}),
            'direccion':forms.TextInput(attrs={'class':'form-control text-center','required':True}),
            'codigo_postal':forms.TextInput(attrs={'class':'form-control text-center','required':True}),
        }