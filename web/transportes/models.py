from django.db import models
from model_utils.managers import InheritanceManager
from accounts.models import MyUser
from django.utils.timezone import now


# Create your models here.

class CondicionFrenteAlIva(models.Model):
    nombre = models.CharField(max_length=256)
    codigo = models.CharField(max_length=256)

    def __str__(self):
        return self.nombre

    def get_codigo(self):
        return self.codigo

    def get_nombre(self):
        return self.nombre

    def es_consumidor_final(self):
        return self.id==1

    def es_responsable_inscripto(self):
        return self.id==2

    def es_monotributo(self):
        return self.id==3

    def es_exento(self):
        return self.id==4


class TipoDocumento(models.Model):
    nombre = models.CharField(max_length=30)

    def __str__(self):
        return self.nombre

    def get_name(self):
        return self.nombre

class Viaje(models.Model):
    cliente = models.ForeignKey('Cliente')
    chofer = models.ForeignKey('Chofer')
    fecha = models.DateField()
    precio = models.FloatField()
    precio_km = models.FloatField()
    kilometraje = models.IntegerField()
    estado_viaje = models.ForeignKey('EstadoViaje',default=1)
    user = models.ForeignKey(MyUser,null=True,blank=True) 
    pago = models.ForeignKey('Pago',null=True,blank=True)
    destino = models.CharField(max_length=256,blank=True,null=True)
    origen = models.CharField(max_length=256,blank=True,null=True)
    peajes = models.FloatField(default=0)
    arranque = models.FloatField(default=0)
    cantidad_animales = models.IntegerField(default=0)
    precio_por_animal = models.FloatField(default=0)
    chasis = models.BooleanField(default=False)

    def __str__(self):
        return self.cliente.get_nombre()

    def set_viaje(self,viaje):
        self.cliente = viaje.cliente
        self.chofer = viaje.chofer
        self.fecha = viaje.fecha
        self.precio = viaje.precio
        self.precio_km = viaje.precio_km
        self.kilometraje = viaje.kilometraje
        self.user = viaje.user
        self.destino = viaje.destino
        self.origen = viaje.origen
        self.peajes = viaje.peajes
        self.arranque = viaje.arranque
        self.cantidad_animales = viaje.cantidad_animales
        self.precio_por_animal = viaje.precio_por_animal
        self.chasis = viaje.chasis

    def get_precio_por_animal(self):
        return self.precio_por_animal

    def es_chasis(self):
        return self.chasis

    def get_origen(self):
        return self.origen

    def get_peajes(self):
        return self.peajes

    def get_arranque(self):
        return self.arranque

    def get_cantidad_animales(self):
        return self.cantidad_animales

    def eliminar(self):
        return self.get_estado().eliminar(self)

    def get_cliente(self):
        return self.cliente

    def pagar(self,pago):
        self.get_estado().pagar(self,pago)
    
    def set_pago(self,pago):
        self.pago=pago

    def get_chofer(self):
        return self.chofer
    
    def get_pago(self):
        return self.pago
    
    def get_precio(self):
        return self.precio

    def esta_realizado(self):
        self.get_estado().esta_realizado(self)
    
    def get_precio_km(self):
        return self.precio_km
    
    def get_distancia(self):
        return self.kilometraje
    
    def get_fecha(self):
        return self.fecha
    
    def get_fecha_str(self):
        return "{}/{}/{}".format(self.fecha.day,self.fecha.month,self.fecha.year)

    def get_destino(self):
        return self.destino
    
    def set_user(self,user):
        self.user = user

    def set_estado(self,estado):
        self.estado_viaje= estado
    
    def get_estado(self):
        return EstadoViaje.objects.get_subclass(id=self.estado_viaje.id)


class Pago(models.Model):
    fecha = models.DateField()
    total = models.FloatField(null=True,blank=True)
    cliente = models.ForeignKey('Cliente')

    def set_total(self,total):
        self.total = total
        self.save()
    
    def get_viajes(self):
        return Viaje.objects.filter(pago=self)

    def get_cliente(self):
        return self.cliente

    def get_total(self):
        return self.total
    
    def get_fecha(self):
        return self.fecha
    
    def get_fecha_str(self):
       return "{}/{}/{}".format(self.fecha.day,self.fecha.month,self.fecha.year)


class Chofer(models.Model):
    nombre = models.CharField(max_length=256)

    def __str__(self):
        return self.nombre
    
    def get_nombre(self):
        return self.nombre

class Cliente(models.Model):
    nombre = models.CharField(max_length=256)
    direccion = models.CharField(max_length=256)
    dni = models.IntegerField()
    tipo_documento = models.ForeignKey("TipoDocumento")
    condicion_iva = models.ForeignKey("CondicionFrenteAlIva")

    def __str__(self):
        return self.nombre
    
    def get_nombre(self):
        return self.nombre
    
    def get_direccion(self):
        return self.direccion
    
    def get_dni(self):
        return self.dni

    def get_tipo_documento(self):
        return self.tipo_documento
    
    def get_condicion_iva(self):
        return self.condicion_iva

    def tiene_pagos(self):
        return Pago.objects.filter(cliente=self).exists()

    def adeuda_viajes(self):
        return Viaje.objects.filter(cliente=self,estado_viaje__in=[Pendiente.objects.all().first(), Realizado.objects.all().first()]).exists()
        
class Configuracion(models.Model):
    precio_km = models.FloatField()

    def get_precio_km(self):
        return self.precio_km

class EstadoViaje(models.Model):
    nombre = models.CharField(max_length=256)
    objects = InheritanceManager()

    def __str__(self):
        return self.nombre

    def es_pendiente(self):
        return False

    def es_realizado(self):
        return False

    def es_pagado(self):
        return False

    def es_eliminado(self):
        pass

    def esta_realizado(self,viaje):
        pass

    def pagar(self,viaje,pago):
        pass

    def eliminar(self,viaje):
        return False

class Pendiente(EstadoViaje):

    def es_pendiente(self):
        return True

    def es_realizado(self):
        return False

    def es_pagado(self):
        return False

    def es_eliminado(self):
        return False

    def esta_realizado(self,viaje):
        ahora = now().date()
        fecha = viaje.get_fecha()
        dias = (ahora - fecha).days
        if dias>0:
            viaje.set_estado(Realizado.objects.all().first())
            viaje.save()

    def pagar(self,viaje,pago):
        viaje.set_pago(pago)
        viaje.set_estado(Pagado.objects.all().first())
        viaje.save()

    def eliminar(self,viaje):
        viaje.set_estado(Eliminado.objects.all().first())
        viaje.save()
        return True
        
    
class Realizado(EstadoViaje):

    def es_pendiente(self):
        return False

    def es_realizado(self):
        return True

    def es_pagado(self):
        return False

    def es_eliminado(self):
        return False
    
    def esta_realizado(self,viaje):
        pass

    def pagar(self,viaje,pago):
        viaje.set_pago(pago)
        viaje.set_estado(Pagado.objects.all().first())
        viaje.save()


    def eliminar(self,viaje):
        viaje.set_estado(Eliminado.objects.all().first())
        viaje.save()
        return True

class Pagado(EstadoViaje):

    def es_pendiente(self):
        return False

    def es_realizado(self):
        return False

    def es_pagado(self):
        return True

    def es_eliminado(self):
        return False

    def esta_realizado(self,viaje):
        pass

    def pagar(self,viaje,pago):
        pass

    def eliminar(self,viaje):
        return False

class Eliminado(EstadoViaje):

    def es_pendiente(self):
        return False

    def es_realizado(self):
        return False

    def es_pagado(self):
        return False

    def es_eliminado(self):
        return True
    
    def esta_realizado(self,viaje):
        pass

    def pagar(self,viaje,pago):
        pass

    def eliminar(self,viaje):
        return False