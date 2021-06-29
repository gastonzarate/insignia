from django.conf.urls import url
from django.contrib.auth.decorators import login_required

from transportes.views import *
from transportes.ajax import *
from django.contrib.admin.views.decorators import staff_member_required

urlpatterns = [
    url(r'^eliminar/viaje/$', EliminarViaje, name='eliminar_viaje'),
    url(r'^viajes/nuevo/$', NuevoViaje, name='nuevo_viaje'),
    url(r'^viajes/nuevo/cliente/$', NuevoClienteAjax, name='transportes_nuevo_cliente'),
    url(r'^viajes/nuevo/chofer/$', NuevoChoferAjax, name='transportes_nuevo_chofer'),
    url(r'^viajes/lista/$', ListaViajes, name='transportes_lista_viajes'),
    url(r'^clientes/lista/$', ListaClientes, name='transportes_lista_clientes'),
    url(r'^clientes/lista/pagos/$', ListaPagos, name='transportes_lista_pagos'),
    url(r'^clientes/historial/$', HistorialCliente, name='historial_cliente'),
    url(r'^clientes/pagar/viajes/$', PagarViajes, name='pagar_viajes'),
    url(r'^ver/viajes/de/pago/$', VerViajesDePago, name='ver_viajes_de_pago'),
    url(r'^viajes/nuevo/vehiculo/$', NuevoVehiculoAjax , name = 'transportes_nuevo_vehiculo'),
    url(r'^gastos/nuevos/$', agregarGastoAjax, name = 'transportes_lista_de_gastos'),
    url(r'^gastos/nuevo/$', ListaGastos, name = 'transportes_lista_gastos'),
    url(r'^recordatorio/lista/$', ListaRecordatorios, name = 'transportes_lista_recordatorios'),
    url(r'^recordatorio/nuevo/$', agregarRecordatorio, name = 'transportes_nuevo_recordatorios'),

]
