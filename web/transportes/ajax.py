from tienda.models import Prenda, SubcategoriaRopa, DetalleCarrito
from tienda.models import Prenda, Color, Tamaño, SubcategoriaRopa, Ejemplar, Sorteo
from django.http import JsonResponse
from tienda.models import CategoriaRopa
from transportes.models import Cliente, Chofer

def NuevoClienteAjax(request):
    nombre = request.GET.get("nombre")
    direccion = request.GET.get("direccion")
    telefono = request.GET.get("telefono")
    tipodocumento = request.GET.get("tipodocumento")
    dni = request.GET.get("dni")
    condicioniva = request.GET.get("condicioniva")
    cliente, creado = Cliente.objects.get_or_create(nombre=nombre,direccion=direccion,telefono=telefono,tipo_documento_id=tipodocumento,dni=dni,condicion_iva_id=condicioniva)
    return JsonResponse({"creado":creado,"id":cliente.id,"nombre":cliente.get_nombre()})

def NuevoChoferAjax(request):
    nombre = request.GET.get("nombre")
    chofer, creado = Chofer.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":chofer.id,"nombre":chofer.get_nombre()})

def AdminNuevoColor(request):
    nombre = request.GET.get("nombre-color")
    color, creado = Color.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":color.id,"nombre":color.get_nombre()})

