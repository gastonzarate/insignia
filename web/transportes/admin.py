from django.contrib import admin
from transportes.models import Viaje, Cliente, Chofer, Pago
# Register your models here.
admin.site.register(Viaje)
admin.site.register(Cliente)
admin.site.register(Chofer)
admin.site.register(Pago)