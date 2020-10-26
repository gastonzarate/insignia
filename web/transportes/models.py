from django.db import models
from model_utils.managers import InheritanceManager
from accounts.models import MyUser

# Create your models here.

class Viaje(models.Model):
    cliente = models.ForeignKey('Cliente')
    chofer = models.ForeignKey('Chofer')
    fecha = models.DateField()
    precio = models.FloatField()
    precio_km = models.FloatField()
    kilometraje = models.IntegerField()
    estado_viaje = models.ForeignKey('EstadoViaje')
    user = models.ForeignKey(MyUser) 
    pago = models.ForeignKey('Pago')

class Pago(models.Model):
    fecha = models.DateField()
    total = models.FloatField()
    cliente = models.ForeignKey('Cliente')

class Ubicacion(models.Model):
    nombre = models.CharField(max_length=256)
    cliente = models.ForeignKey('Cliente')

class Chofer(models.Model):
    nombre = models.CharField(max_length=256)

class Cliente(models.Model):
    nombre = models.CharField(max_length=256)
    direccion = models.CharField(max_length=256)
    telefono = models.CharField(max_length=256)
    dni = models.IntegerField()
    tipo_documento = models.ForeignKey("TipoDocumento")
    condicion_iva = models.ForeignKey("CondicionIva")

class TipoDocumento(models.Model):
    nombre = models.CharField(max_length=256)

class CondicionIva(models.Model):
    nombre = models.CharField(max_length=256)

class Configuracion(models.Model):
    precio_km = models.FloatField()

class EstadoViaje(models.Model):
    nombre = models.CharField(max_length=256)
    objects = InheritanceManager()

    def __str__(self):
        return self.nombre

    def pendiente(self):
        pass

    def realizado(self):
        pass

    def pagado(self):
        pass

    def eliminado(self):
        pass

class Pendiente(EstadoViaje):

    def pendiente(self):
        return True

    def realizado(self):
        return False

    def pagado(self):
        return False

    def eliminado(self):
        return False
    
class Realizado(EstadoViaje):

    def pendiente(self):
        return False

    def realizado(self):
        return True

    def pagado(self):
        return False

    def eliminado(self):
        return False

class Pagado(EstadoViaje):

    def pendiente(self):
        return False

    def realizado(self):
        return False

    def pagado(self):
        return True

    def eliminado(self):
        return False

class Eliminado(EstadoViaje):

    def pendiente(self):
        return False

    def realizado(self):
        return False

    def pagado(self):
        return False

    def eliminado(self):
        return True