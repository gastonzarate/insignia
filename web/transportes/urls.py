from django.conf.urls import url
from django.contrib.auth.decorators import login_required

from tienda.ajax import *
from tienda.views import *
from transportes.views import *
from django.contrib.admin.views.decorators import staff_member_required


urlpatterns = [
    url(r'^viajes/nuevo/$', NuevoViaje, name='nuevo_viaje'),
]
