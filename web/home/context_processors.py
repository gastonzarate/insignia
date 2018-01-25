import os
from django.contrib.sites.shortcuts import get_current_site
from django.utils.functional import SimpleLazyObject
from tienda.models import CarritoCompra


def site(request):
    site = SimpleLazyObject(lambda: get_current_site(request))
    protocol = 'https' if request.is_secure() else 'http'

    return {
        'site': site,
        'site_root': SimpleLazyObject(lambda: "{0}://{1}".format(protocol, site.domain)),
    }

def carrito_compra(request):
    if request.user.is_authenticated and CarritoCompra.objects.filter(user=request.user,estado=1).exists():
        return {"carritocompra":CarritoCompra.objects.get(user=request.user,estado=1)}
    else:
        return {"carritocompra":""}

def company(request):
    return os.environ.get("COMPANY","")