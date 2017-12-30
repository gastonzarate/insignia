from django import forms

from tienda.models import SuscriptoNewsletter, SubcategoriaRopa, Sexo, Marca, Tamaño, Color


class NewsletterForm(forms.ModelForm):
    class Meta:
        model=SuscriptoNewsletter
        fields=["email"]
        widgets={
            "email":forms.EmailInput(attrs={"class":"form-control","placeholder":"Tu email","required":True})
        }

class FormNuevoProducto(forms.Form):
    nombre = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    descripcion = forms.CharField(widget=forms.TextInput(attrs={'class':'form-control'}))
    subcategoria= forms.ModelChoiceField(queryset=SubcategoriaRopa.objects.all(), widget=forms.Select(
        attrs={"required": True, "class": "form-control"}))
    precio = forms.FloatField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    descuento = forms.FloatField(widget=forms.NumberInput(attrs={'class':'form-control'}))
    sexo = forms.ModelChoiceField(queryset=Sexo.objects.all(), widget=forms.Select(
        attrs={"required": True, "class": "form-control"}))
    marca = forms.ModelChoiceField(queryset=Marca.objects.all(), widget=forms.Select(
        attrs={"required": True, "class": "form-control"}))
    tamaño = forms.ModelChoiceField(queryset=Tamaño.objects.all(), widget=forms.Select(
        attrs={"required": True, "class": "form-control"}))
    color = forms.ModelChoiceField(queryset=Color.objects.all(), widget=forms.Select(
        attrs={"required": True, "class": "form-control"}))
    foto1 = forms.ImageField(widget=forms.FileInput(attrs={'class':'form-control'}))
    foto2 = forms.ImageField(widget=forms.FileInput(attrs={'class':'form-control'}))
    foto3 = forms.ImageField(widget=forms.FileInput(attrs={'class':'form-control'}))
    foto4 = forms.ImageField(widget=forms.FileInput(attrs={'class':'form-control'}))
    foto5 = forms.ImageField(widget=forms.FileInput(attrs={'class':'form-control'}))
    cantidad_stock = forms.IntegerField(widget=forms.NumberInput(attrs={'class':'form-control'}))