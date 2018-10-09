import os
from django.db import models
from django.urls import reverse
from s3direct.fields import S3DirectField
from accounts.models import MyUser
from django.utils.timezone import now
from datetime import timedelta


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


class Ejemplar(models.Model):
    precio = models.FloatField()
    tamaño = models.ForeignKey('Tamaño')
    color = models.ForeignKey('Color')
    cantidad = models.IntegerField()
    prenda = models.ForeignKey("Prenda")
    estado = models.ForeignKey('EstadoPrenda', default=1)

    def set_prenda(self,prenda):
        self.prenda=prenda
        self.save()

    def get_precio(self):
        return self.precio

    def get_subtotal(self):
        return self.precio- self.precio*self.get_prenda().get_descuento()/100

    def get_tamaño(self):
        return self.tamaño

    def get_color(self):
        return self.color

    def get_nombre(self):
        return self.prenda.get_nombre()

    def get_foto1(self):
        return self.prenda.get_foto1()

    def get_descuento(self):
        return self.prenda.get_descuento()

    def get_descuento_bien(self):
        return "%i" %self.get_descuento()

    def get_prenda(self):
        return self.prenda

    def get_cantidad(self):
        return self.cantidad

    def get_cantidad_range(self):
        return range(self.cantidad)

    def get_estado(self):
        return self.estado

    def set_estado_id(self,id):
        self.estado_id=id

    def eliminar(self):
        self.set_estado_id(3)
        self.save()

    def hay_stock(self, cantidad):
        return (self.get_cantidad() - cantidad >= 0)

    def set_data(self,ejemplar):
        self.precio=ejemplar.precio
        self.tamaño=ejemplar.tamaño
        self.color=ejemplar.color
        self.cantidad=ejemplar.cantidad
        if ejemplar.cantidad>0:
            self.estado_id=1
        else:
            self.estado_id=2
        self.save()

    def vender(self,cantidad):
        self.cantidad-= cantidad
        self.save()
        self.verificar_estado()

    def get_prenda(self):
        return self.prenda

    def get_cantidad_range(self):
        return range(self.cantidad)

    def set_estado_stock(self):
        self.estado_id=1
    
    def set_estado_sin_stock(self):
        self.estado_id=2

    def verificar_estado(self):
        if self.hay_stock(1):
            self.set_estado_stock()
        else:
            self.set_estado_sin_stock()
        self.save()
        self.prenda.verificar_stock()


class EstadoEjemplar(models.Model):
    nombre = models.CharField(max_length=256)

    def __str__(self):
        return self.nombre

    def es_stock(self):
        return self.id == 1


class Prenda(models.Model):
    nombre = models.CharField(max_length=256)
    descripcion = models.TextField()
    subcategoria = models.ForeignKey('SubcategoriaRopa')
    descuento = models.FloatField(default=0)
    sexo = models.ForeignKey('Sexo')
    cantidad_vendidas = models.IntegerField(null=True,blank=True)
    foto1 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    foto2 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    foto3 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    foto4 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    foto5 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    estado = models.ForeignKey('EstadoPrenda',default=2)
    estrellas = models.FloatField(default=5)

    def get_descuento_bien(self):
        return "%i" %self.get_descuento()


    def verificar_stock(self):
        for ejemplar in self.get_ejemplares():
            if ejemplar.get_estado().es_stock():
                self.set_estado_stock()       
                return self.estado
        self.set_estado_sin_stock()            
        return self.estado

    def set_estado_stock(self):
        self.estado_id=1
        self.save()

    def set_estado_sin_stock(self):
        self.estado_id=2
        self.save()

    def __str__(self):
        return self.nombre        

    def get_foto1(self):
        return self.foto1 if self.foto1 else "/static/common/img/hero/hero-bg.jpg"

    def get_foto2(self):
        return self.foto2 if self.foto2 else "/static/common/img/hero/hero-bg.jpg"

    def get_foto3(self):
        return self.foto3 if self.foto3 else "/static/common/img/hero/hero-bg.jpg"

    def get_foto4(self):
        return self.foto4 if self.foto4 else "/static/common/img/hero/hero-bg.jpg"

    def get_foto5(self):
        return self.foto5 if self.foto5 else "/static/common/img/hero/hero-bg.jpg"

    def get_nombre(self):
        return self.nombre

    def get_descripcion(self):
        return self.descripcion

    def get_subcategoria(self):
        return self.subcategoria

    def get_sexo(self):
        return self.sexo

    def hay_stock(self,cantidad):
        return (self.get_cantidad_disponible()-cantidad>0)

    def get_tamaño(self):
        return self.tamaño

    def get_cantidad_disponible(self):
        total=0
        for ejemplar in self.get_ejemplares():
            total+=ejemplar.get_cantidad()
        return total

    def get_ejemplares(self):
        return Ejemplar.objects.filter(prenda=self)

    def get_tamaños(self):
        return Tamaño.objects.filter(id__in=Ejemplar.objects.filter(prenda=self,estado__id=1).values("tamaño"))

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
        self.descuento=prenda.descuento
        self.sexo=prenda.sexo
        self.foto1=prenda.foto1
        self.foto2=prenda.foto2
        self.foto3=prenda.foto3
        self.foto4=prenda.foto4
        self.foto5=prenda.foto5
        self.save()

    def get_random_ejemplar(self):
        if self.estado.es_stock():
            return Ejemplar.objects.filter(prenda__id=self.id,estado__id=1).first()
        else:
            return Ejemplar.objects.filter(prenda__id=self.id).first()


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

    def get_string_id(self):
        return "%i" % self.id

    def get_cantidad(self):
        return len(Ejemplar.objects.filter(tamaño=self))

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

    def get_nombre_solo(self):
        return self.nombre

    def get_nombre(self):
        return self.categoria.get_nombre()+"-"+self.nombre

    def get_string_id(self):
        return "%i" % self.id


class CategoriaRopa(models.Model):
    nombre = models.CharField(max_length=256)

    def get_nombre(self):
        return self.nombre

    def __str__(self):
        return self.nombre

    def get_subcategorias(self):
        return SubcategoriaRopa.objects.filter(categoria=self)

    def get_string_id(self):
        return "%i" % self.id


class EstadoPrenda(models.Model):
    nombre = models.CharField(max_length=256)

    def set_eliminado(self,prenda):
        prenda.set_estado_id(3)

    def __str__(self):
        return self.nombre

    def es_stock(self):
        return self.id == 1

class DetalleCarrito(models.Model):
    ejemplar = models.ForeignKey('Ejemplar')
    carrito_compra = models.ForeignKey('CarritoCompra')
    cantidad = models.IntegerField(default=1)
    precio = models.FloatField(null=True,blank=True)
    descuento = models.FloatField(null=True,blank=True)

    def get_ejemplar(self):
        return self.ejemplar

    def vender(self):
        self.precio = self.ejemplar.get_precio()
        self.decuento = self.ejemplar.get_descuento()
        self.save()
        self.ejemplar.vender(self.cantidad)

    def set_cantidad(self,cantidad):
        self.cantidad=cantidad

    def get_carrito_compra(self):
        return self.carrito_compra

    def get_cantidad(self):
        return self.cantidad

    def get_subtotal(self):
        return self.get_precio()*self.get_cantidad() - (self.get_precio()*self.get_cantidad())*(self.get_descuento()/100)

    def get_descuento(self):
        return self.descuento if self.descuento else self.get_ejemplar().get_descuento()

    def get_precio(self):
        return self.precio if self.precio else self.get_ejemplar().get_precio()

    def comprobar_stock(self):
        if self.ejemplar.get_estado().id==3 or self.ejemplar.get_prenda().get_estado().id==3:
            self.delete()
            return True
        elif not self.ejemplar.hay_stock(self.cantidad):
            if self.ejemplar.get_estado().es_stock():
                self.cantidad = self.ejemplar.get_cantidad() 
                return True
            else:
                self.delete()
        else:
            return False


class Provincia(models.Model):
    nombre = models.CharField(max_length=50)

    def __str__(self):
        return self.nombre


class Envio(models.Model):
    nombre = models.CharField(max_length=256)
    apellido = models.CharField(max_length=256)
    email = models.EmailField(max_length=256)
    celular = models.CharField(max_length=20)
    provincia = models.ForeignKey(Provincia)
    localidad = models.CharField(max_length=256)
    direccion = models.CharField(max_length=256)
    codigo_postal = models.CharField(max_length=10)

    def get_provincia(self):
        return self.provincia

    def get_nombre(self):
        return self.nombre

    def get_apellido(self):
        return self.apellido

    def get_email(self):
        return self.email

    def get_celular(self):
        return self.celular

    def get_localidad(self):
        return self.localidad

    def get_direccion(self):
        return self.direccion

    def get_codigo_postal(self):
        return self.codigo_postal


class CarritoCompra(models.Model):
    user = models.ForeignKey(MyUser)
    estado = models.ForeignKey('EstadoCarrito',default=1)
    fecha_compra = models.DateField(auto_now=True,null=True,blank=True)
    fecha_creacion= models.DateField(auto_now_add=True)
    envio = models.ForeignKey(Envio, blank=True,null=True)

    def get_user(self):
        return self.user

    def get_productos_comprados(self):
        return len(self.get_detalle())

    def pagar(self):
        for detalle in self.get_detalle():
            detalle.vender()
        self.estado_id=2
        self.save()

    def get_detalle(self):
        return DetalleCarrito.objects.filter(carrito_compra=self)

    def agregar_ejemplar(self,ejemplar,cantidad):
        if not ejemplar.hay_stock(cantidad):
            cantidad=ejemplar.get_cantidad()
        if not DetalleCarrito.objects.filter(carrito_compra=self,ejemplar=ejemplar).exists():
            DetalleCarrito.objects.create(carrito_compra=self,ejemplar=ejemplar,cantidad=cantidad)
        else:
            detalle = DetalleCarrito.objects.get(carrito_compra=self,ejemplar=ejemplar)
            if ejemplar.hay_stock(cantidad+detalle.get_cantidad()):
                detalle.set_cantidad(cantidad+detalle.get_cantidad())
            else:
                detalle.set_cantidad(ejemplar.get_cantidad())
            detalle.save()

    def get_estado(self):
        return self.estado

    def get_provincia(self):
        return self.envio.get_provincia() if self.envio else ""

    def get_total_con_envio(self):
        detalles = self.get_detalle()
        total = 0
        for detalle in detalles:
            total += detalle.get_subtotal()
        if self.envio:
            total+=self.get_costo_envio()
        return total

    def get_total(self):
        detalles = self.get_detalle()
        total = 0
        for detalle in detalles:
            total += detalle.get_subtotal()
        return total

    def get_fecha_compra(self):
        return self.fecha_compra

    def set_envio(self,envio):
        self.envio = envio
        self.save()

    def get_envio(self):
        return self.envio 

    def eliminar_envio(self):
        if self.envio:
            self.envio.delete()
            self.save()   

    def get_costo_envio(self):
        return 270

    def compra(self):
        for detalle in self.get_detalle():
            detalle.get_ejemplar().vender()
        self.estado_id=2
        self.save()

    def verificar_compra(self):
        error = False
        for detalle in self.get_detalle():
            if detalle.comprobar_stock():
                error=True
        return error

    def vaciar_carrito(self):
        for detalle in self.get_detalle():
            detalle.delete()

    def get_user(self):
        return self.user

class EstadoCarrito(models.Model):
    nombre = models.CharField(max_length=256)

    def __str__(self):
        return self.nombre

    def es_incompleta(self):
        return (self.id==1)

    def es_pagado(self):
        return (self.id==2)

class SuscriptoNewsletter(models.Model):
    email = models.EmailField()
    user = models.ForeignKey(MyUser,blank=True,null=True)

    def __str__(self):
        return self.email

    def get_email_completo(self):
        return self.user if self.user.get_email() else self.email

    def get_email(self):
        return self.email

    def get_user(self):
        return self.email


class PaginaPrincipalImagenes(models.Model):
    fotohead = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    fotocarrusel1 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    fotocarrusel2 =S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    fotocarrusel3 = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)

    def get_fotohead(self):
        return self.fotohead if self.fotohead else "/static/common/img/hero/hero-bg.png"

    def get_fotocarrusel1(self):
        return self.fotocarrusel1 if self.fotocarrusel1 else "/static/common/img/components/ingreso2.jpg"

    def get_fotocarrusel2(self):
        return self.fotocarrusel2 if self.fotocarrusel2 else "/static/common/img/components/ingreso1.jpg"

    def get_fotocarrusel3(self):
        return self.fotocarrusel3 if self.fotocarrusel3 else "/static/common/img/components/ingreso3.jpg"

    def set_imagenes(self,PaginaPrincipalImagenes):
        self.fotohead=PaginaPrincipalImagenes.fotohead
        self.fotocarrusel1 = PaginaPrincipalImagenes.fotocarrusel1
        self.fotocarrusel2 = PaginaPrincipalImagenes.fotocarrusel2
        self.fotocarrusel3 = PaginaPrincipalImagenes.fotocarrusel3
        self.save()


class EstadoSorteo(models.Model):
    nombre = models.CharField(max_length=256)

    def __str__(self):
        return self.nombre

    def esta_disponible(self):
        return self.id==1

class Sorteo(models.Model):
    nombre = models.CharField(max_length=256)
    descripcion = models.TextField()
    foto = S3DirectField(dest=os.environ.get('AWS_STORAGE_BUCKET_NAME'), blank=True, null=True)
    fecha_inicio = models.DateField(auto_now_add=True)
    fecha_finalizacion = models.DateField()
    estado = models.ForeignKey(EstadoSorteo,default=1)

    def get_nombre(self):
        return self.nombre

    def get_descripcion(self):
        return self.descripcion

    def get_foto(self):
        return self.foto if self.foto else "/static/common/img/component/imgdefectosorteo.jpg"

    def get_fecha_inicio(self):
        return "%i/%i/%i" % (self.fecha_inicio.day, self.fecha_inicio.month, self.fecha_inicio.year)

    def get_fecha_finalizacion(self):
        return "%i/%i/%i" % (self.fecha_finalizacion.day, self.fecha_finalizacion.month, self.fecha_finalizacion.year)

    def get_estado(self):
        return self.estado

    def esta_disponible(self):
        return self.estado.esta_disponible()

    def set_datos(self,sorteo):
        self.nombre=sorteo.nombre
        self.descripcion = sorteo.descripcion
        self.foto=sorteo.foto
        self.fecha_finalizacion = sorteo.fecha_finalizacion
        self.save()

    def get_participantes(self):
        return Participantes.objects.filter(sorteo=self)

    def verificar_finalizacion(self):
        days_now = (now().date() - self.fecha_finalizacion).days
        if(days_now > 0):
            self.estado_id=2
            self.save()

    def get_cantidad_inscriptos(self):
        return len(self.get_participantes())

    def get_link(self):
        return reverse('sorteo', kwargs={"sorteo_id":self.id})

    def get_fecha_finalizacion_regresiva(self):
        fecha = self.fecha_finalizacion+timedelta(1)
        return "%i/%i/%i" % (fecha.month,fecha.day,fecha.year)

class Participantes(models.Model):
    nombre = models.CharField(max_length=256,blank=True,null=True)
    email = models.EmailField(blank=True,null=True)
    dni = models.CharField(max_length=15,blank=True,null=True)
    user= models.ForeignKey(MyUser,blank=True,null=True)
    sorteo= models.ForeignKey(Sorteo)
    fecha_inscripto= models.DateField(auto_now_add=True)
    ganador=models.BooleanField(default=False)

    def get_nombre(self):
        return self.nombre if self.nombre else self.user.get_full_name()

    def get_email(self):
        return self.email if self.email else self.user.get_email()

    def get_dni(self):
        return self.dni

    def es_ganador(self):
        return self.ganador

    def get_sorteo(self):
        return self.sorteo

    def set_es_ganador(self, bool):
        self.ganador = bool

    def get_user(self):
        return self.user

    def set_sorteo(self,sorteo):
        self.sorteo=sorteo

    def get_fecha_inscripcion(self):
        return "%i/%i/%i" % (self.fecha_inscripto.day, self.fecha_inscripto.month, self.fecha_inscripto.year)

    def get_es_user(self):
        if self.user:
            return True
        else:
            return False
