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

class Vehiculo (models.Model):
    modelo = models.CharField(max_length=256)
    patente = models.CharField(max_length=256)

class Gastos (models.Model):
    detalle = models.CharField(max_length=256)
    monto = models.FloatField()
    fecha = models.DateField(null = True)

class Recordatorios (models.Model):
    recordatorio = models.CharField(max_length=256)
    fecha = models.DateField(null = True)


class Viaje(models.Model):
    vehiculo = models.ForeignKey('Vehiculo', null = True, blank = True)
    cliente = models.ForeignKey('Cliente')
    chofer = models.ForeignKey('Chofer')
    fecha = models.DateField()
    precio = models.FloatField(default=0)
    precio_km = models.FloatField(default=0)
    kilometraje = models.IntegerField(default=0)
    estado_viaje = models.ForeignKey('EstadoViaje',default=1)
    user = models.ForeignKey(MyUser,null=True,blank=True) 
    pago = models.ForeignKey('Pago',null=True,blank=True)
    destino = models.CharField(max_length=256,blank=True,null=True)
    destino_1 = models.CharField(max_length=256,blank=True,null=True)
    destino_2 = models.CharField(max_length=256,blank=True,null=True)
    destino_3 = models.CharField(max_length=256,blank=True,null=True)
    destino_4 = models.CharField(max_length=256,blank=True,null=True)
    destino_5 = models.CharField(max_length=256,blank=True,null=True)
    destino_6 = models.CharField(max_length=256,blank=True,null=True)
    destino_7 = models.CharField(max_length=256,blank=True,null=True)
    destino_8 = models.CharField(max_length=256,blank=True,null=True)
    destino_9 = models.CharField(max_length=256,blank=True,null=True)
    
    origen = models.CharField(max_length=256,blank=True,null=True)
    origen_1 = models.CharField(max_length=256,blank=True,null=True)
    origen_2 = models.CharField(max_length=256,blank=True,null=True)
    origen_3 = models.CharField(max_length=256,blank=True,null=True)
    origen_4 = models.CharField(max_length=256,blank=True,null=True)
    origen_5= models.CharField(max_length=256,blank=True,null=True)
    origen_6 = models.CharField(max_length=256,blank=True,null=True)
    origen_7 = models.CharField(max_length=256,blank=True,null=True)
    origen_8 = models.CharField(max_length=256,blank=True,null=True)
    origen_9= models.CharField(max_length=256,blank=True,null=True)
    
    cantidad_animales = models.IntegerField(default=0)
    cantidad_animales_1 = models.IntegerField(default=0)
    cantidad_animales_2 = models.IntegerField(default=0)
    cantidad_animales_3 = models.IntegerField(default=0)
    cantidad_animales_4 = models.IntegerField(default=0)
    cantidad_animales_5 = models.IntegerField(default=0)
    cantidad_animales_6 = models.IntegerField(default=0)
    cantidad_animales_7 = models.IntegerField(default=0)
    cantidad_animales_8 = models.IntegerField(default=0)
    cantidad_animales_9 = models.IntegerField(default=0)

    precio_por_animal = models.FloatField(default=0)
    precio_por_animal_1 = models.FloatField(default=0)
    precio_por_animal_2 = models.FloatField(default=0)
    precio_por_animal_3 = models.FloatField(default=0)
    precio_por_animal_4 = models.FloatField(default=0)
    precio_por_animal_5 = models.FloatField(default=0)
    precio_por_animal_6 = models.FloatField(default=0)
    precio_por_animal_7 = models.FloatField(default=0)
    precio_por_animal_8 = models.FloatField(default=0)
    precio_por_animal_9 = models.FloatField(default=0)
    

    peajes = models.FloatField(default=0)
    arranque = models.FloatField(default=0)
    chasis = models.BooleanField(default=False)

    def __str__(self):
        return self.cliente.get_nombre()

    def set_viaje(self,viaje):
        self.cliente = viaje.cliente
        self.chofer = viaje.chofer
        self.vehiculo = viaje.vehiculo
        self.fecha = viaje.fecha
        self.precio = viaje.precio
        self.precio_km = viaje.precio_km
        self.kilometraje = viaje.kilometraje
        self.user = viaje.user
        self.destino = viaje.destino
        self.destino_1 = viaje.destino_1
        self.destino_2 = viaje.destino_2
        self.destino_3 = viaje.destino_3
        self.destino_4 = viaje.destino_4
        self.destino_5 = viaje.destino_5
        self.destino_6 = viaje.destino_6
        self.destino_7 = viaje.destino_7
        self.destino_8 = viaje.destino_8
        self.destino_9 = viaje.destino_9
        
        self.origen = viaje.origen
        self.origen_1 = viaje.origen_1
        self.origen_2 = viaje.origen_2
        self.origen_3 = viaje.origen_3
        self.origen_4 = viaje.origen_4
        self.origen_5 = viaje.origen_5
        self.origen_6 = viaje.origen_6
        self.origen_7 = viaje.origen_7
        self.origen_8 = viaje.origen_8
        self.origen_9 = viaje.origen_9
        
        self.peajes = viaje.peajes
        self.arranque = viaje.arranque
        self.cantidad_animales = viaje.cantidad_animales
        self.cantidad_animales_1 = viaje.cantidad_animales_1
        self.cantidad_animales_2 = viaje.cantidad_animales_2
        self.cantidad_animales_3 = viaje.cantidad_animales_3
        self.cantidad_animales_4 = viaje.cantidad_animales_4
        self.cantidad_animales_5 = viaje.cantidad_animales_5
        self.cantidad_animales_6 = viaje.cantidad_animales_6
        self.cantidad_animales_7 = viaje.cantidad_animales_7
        self.cantidad_animales_8 = viaje.cantidad_animales_8
        self.cantidad_animales_9 = viaje.cantidad_animales_9
        
        self.precio_por_animal = viaje.precio_por_animal
        self.precio_por_animal_1 = viaje.precio_por_animal_1
        self.precio_por_animal_2 = viaje.precio_por_animal_2
        self.precio_por_animal_3 = viaje.precio_por_animal_3
        self.precio_por_animal_4 = viaje.precio_por_animal_4
        self.precio_por_animal_5 = viaje.precio_por_animal_5
        self.precio_por_animal_6 = viaje.precio_por_animal_6
        self.precio_por_animal_7 = viaje.precio_por_animal_7
        self.precio_por_animal_8 = viaje.precio_por_animal_8
        self.precio_por_animal_9 = viaje.precio_por_animal_9
        
        
        self.chasis = viaje.chasis

    def get_precio_por_animal(self):
        return self.precio_por_animal

    def get_precio_por_animal_1(self):
        return self.precio_por_animal_1

    def get_precio_por_animal_2(self):
        return self.precio_por_animal_2

    def get_precio_por_animal_3(self):
        return self.precio_por_animal_3

    def get_precio_por_animal_4(self):
        return self.precio_por_animal_4

    def get_precio_por_animal_5(self):
        return self.precio_por_animal_5

    def get_precio_por_animal_6(self):
        return self.precio_por_animal_6

    def get_precio_por_animal_7(self):
        return self.precio_por_animal_7

    def get_precio_por_animal_8(self):
        return self.precio_por_animal_8

    def get_precio_por_animal_9(self):
        return self.precio_por_animal_9

    def es_chasis(self):
        return self.chasis

    def get_origen(self):
        return self.origen

    def get_origen_1(self):
        return self.origen_1

    def get_origen_2(self):
        return self.origen_2

    def get_origen_3(self):
        return self.origen_3

    def get_origen_4(self):
        return self.origen_4

    def get_origen_5(self):
        return self.origen_5

    def get_origen_6(self):
        return self.origen_6

    def get_origen_7(self):
        return self.origen_7

    def get_origen_8(self):
        return self.origen_8

    def get_origen_9(self):
        return self.origen_9

    def get_peajes(self):
        return self.peajes

    def get_arranque(self):
        return self.arranque

    def get_cantidad_animales(self):
        return self.cantidad_animales

    def get_cantidad_animales_1(self):
        return self.cantidad_animales_1

    def get_cantidad_animales_2(self):
        return self.cantidad_animales_2

    def get_cantidad_animales_3(self):
        return self.cantidad_animales_3

    def get_cantidad_animales_4(self):
        return self.cantidad_animales_4

    def get_cantidad_animales_5(self):
        return self.cantidad_animales_5

    def get_cantidad_animales_6(self):
        return self.cantidad_animales_6

    def get_cantidad_animales_7(self):
        return self.cantidad_animales_7

    def get_cantidad_animales_8(self):
        return self.cantidad_animales_8

    def get_cantidad_animales_9(self):
        return self.cantidad_animales_9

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
    
    def get_destino_1(self):
        return self.destino_1
    
    def get_destino_2(self):
        return self.destino_2
    
    def get_destino_3(self):
        return self.destino_3
    
    def get_destino_4(self):
        return self.destino_4
    
    def get_destino_5(self):
        return self.destino_5
    
    def get_destino_6(self):
        return self.destino_6
    
    def get_destino_7(self):
        return self.destino_7
    
    def get_destino_8(self):
        return self.destino_8
    
    def get_destino_9(self):
        return self.destino_9
    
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
    direccion = models.CharField(max_length=256,null=True,blank=True)
    dni = models.IntegerField(null=True,blank=True)
    tipo_documento = models.ForeignKey("TipoDocumento",null=True,blank=True)
    condicion_iva = models.ForeignKey("CondicionFrenteAlIva",null=True,blank=True)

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
