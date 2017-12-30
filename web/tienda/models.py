from django.db import models

# Create your models here.
from accounts.models import MyUser


class Estrella(models.Model):
    nombre = models.CharField(max_length=256)

class Comentario(models.Model):
    nombre = models.CharField(max_length=256)
    comentario = models.TextField()
    email = models.EmailField()
    fecha = models.DateField()
    estrellas = models.ForeignKey('Estrella')
    titulo = models.CharField(max_length=256)
    user = models.ForeignKey(MyUser)

class Prenda(models.Model):
    nombre = models.CharField(max_length=256)
    descripcion = models.TextField()
    subcategoria = models.ForeignKey('SubcategoriaRopa')
    precio = models.FloatField()
    descuento = models.FloatField()
    sexo = models.ForeignKey('Sexo')
    marca = models.ForeignKey('Marca')
    tamaño = models.ForeignKey('Tamaño')
    cantidad_vendidas = models.IntegerField()
    foto1 = models.ImageField()
    foto2 = models.ImageField()
    foto3 = models.ImageField()
    foto4 = models.ImageField()
    foto5 = models.ImageField()
    color = models.ForeignKey('Color')
    cantidad = models.IntegerField()
    estado = models.ForeignKey('EstadoPrenda')

class Color(models.Model):
    nombre = models.CharField(max_length=256)

class Tamaño(models.Model):
    nombre = models.CharField(max_length=256)

class Marca(models.Model):
    nombre = models.CharField(max_length=256)

class Sexo(models.Model):
    nombre = models.CharField(max_length=256)

class SubcategoriaRopa(models.Model):
    nombre = models.CharField(max_length=256)
    categoria = models.ForeignKey('CategoriaRopa')

class CategoriaRopa(models.Model):
    nombre = models.CharField(max_length=256)

class EstadoPrenda(models.Model):
    nombre = models.CharField(max_length=256)

class DetalleCarrito(models.Model):
    prenda = models.ForeignKey('Prenda')
    carrito_compra = models.ForeignKey('CarritoCompra')
    precio = models.FloatField()
    descuento = models.FloatField()

class CarritoCompra(models.Model):
    token = models.CharField(max_length=256)
    user = models.ForeignKey(MyUser)
    estado = models.ForeignKey('EstadoCarrito')
    fecha_compra = models.DateField()

class EstadoCarrito(models.Model):
    nombre = models.CharField(max_length=256)

class SuscriptoNewsletter(models.Model):
    email = models.EmailField()

    def __str__(self):
        return self.email