import os

from django.db import models

# Create your models here.
from s3direct.fields import S3DirectField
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
    tamaño = models.ForeignKey('Tamaño')
    cantidad_vendidas = models.IntegerField(null=True,blank=True)
    foto1 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    foto2 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    foto3 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    foto4 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    foto5 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    color = models.ForeignKey('Color')
    cantidad = models.IntegerField()
    estado = models.ForeignKey('EstadoPrenda',default=1)


    def __str__(self):
        return self.nombre

    def get_nombre(self):
        return self.nombre

    def get_descripcion(self):
        return self.descripcion

    def get_subcategoria(self):
        return self.subcategoria

    def get_sexo(self):
        return self.sexo

    def get_tamaño(self):
        return self.tamaño

    def get_cantidad_disponible(self):
        return self.cantidad

    def get_cantidad_vendidas(self):
        return self.cantidad_vendidas if self.cantidad_vendidas else 0

    def get_descuento(self):
        return self.descuento

    def set_estado_id(self,id):
        estado_id=id

    def get_precio(self):
        return self.precio

    def get_estado(self):
        return self.estado

    def set_estado_eliminado(self):
        self.estado.set_eliminado(self)

    def eliminar(self):
        if self.get_cantidad_vendidas()>0:
            self.set_estado_eliminado()
            self.save()
        else:
            self.delete()
        return True

    def set_data(self,prenda):
        self.nombre = prenda.nombre
        self.descripcion=prenda.descripcion
        self.subcategoria = prenda.subcategoria
        self.precio = prenda.precio
        self.descuento=prenda.descuento
        self.sexo=prenda.sexo
        self.tamaño=prenda.tamaño
        self.color=prenda.color
        self.foto1=prenda.foto1
        self.foto2=prenda.foto2
        self.foto3=prenda.foto3
        self.foto4=prenda.foto4
        self.foto5=prenda.foto5
        self.cantidad=prenda.cantidad
        self.save()

class Color(models.Model):
    nombre = models.CharField(max_length=256)

    def get_nombre(self):
        return self.nombre

    def __str__(self):
        return self.nombre

class Tamaño(models.Model):
    nombre = models.CharField(max_length=256)

    def get_nombre(self):
        return self.nombre

    def __str__(self):
        return self.nombre

class Marca(models.Model):
    nombre = models.CharField(max_length=256)

    def __str__(self):
        return self.nombre

class Sexo(models.Model):
    nombre = models.CharField(max_length=256)


    def __str__(self):
        return self.nombre

class SubcategoriaRopa(models.Model):
    nombre = models.CharField(max_length=256)
    categoria = models.ForeignKey('CategoriaRopa')

    def __str__(self):
        return self.categoria.get_nombre()+"-"+self.nombre


    def get_nombre(self):
        return self.categoria.get_nombre()+"-"+self.nombre

class CategoriaRopa(models.Model):
    nombre = models.CharField(max_length=256)

    def get_nombre(self):
        return self.nombre

    def __str__(self):
        return self.nombre

class EstadoPrenda(models.Model):
    nombre = models.CharField(max_length=256)

    def set_eliminado(self,prenda):
        prenda.set_estado_id(3)

    def __str__(self):
        return self.nombre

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

    def __str__(self):
        return self.nombre

class SuscriptoNewsletter(models.Model):
    email = models.EmailField()

    def __str__(self):
        return self.email