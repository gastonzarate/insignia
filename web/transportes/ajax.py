from django.http import JsonResponse
from tienda.models import CategoriaRopa
from transportes.models import Cliente, Chofer, Viaje, Vehiculo, Gastos, Recordatorios

def NuevoClienteAjax(request):
    nombre = request.GET.get("nombre")
    direccion = request.GET.get("direccion")
    tipodocumento = request.GET.get("tipodocumento")
    dni = request.GET.get("dni") if request.GET.get("dni")!='' else 0  
    condicioniva = request.GET.get("condicioniva")
    cliente, creado = Cliente.objects.get_or_create(nombre=nombre,direccion=direccion,tipo_documento_id=tipodocumento,dni=dni,condicion_iva_id=condicioniva)
    return JsonResponse({"creado":creado,"id":cliente.id,"nombre":cliente.get_nombre()})

def NuevoChoferAjax(request):
    nombre = request.GET.get("nombre")
    chofer, creado = Chofer.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":chofer.id,"nombre":chofer.get_nombre()})

def NuevoVehiculoAjax(request):
    modelo = request.GET.get("modelo")
    patente = request.GET.get("patente")

    vehiculo, creado = Vehiculo.objects.get_or_create(modelo=modelo, patente=patente,)
    return JsonResponse({"creado":creado,"id":vehiculo.id,"modelo":modelo, "patente":patente})

def EliminarViaje(request):
    id = request.GET.get("id")
    viaje = Viaje.objects.get(id=id)
    eliminado = viaje.eliminar()
    return JsonResponse({"eliminado":eliminado})

def agregarGastoAjax(request):
    detalle = request.GET.get("detalle")
    monto = request.GET.get("monto")
    fecha = request.GET.get("fecha") if request.GET.get("fecha") else None

    gastos, creado = Gastos.objects.get_or_create(detalle=detalle, monto=monto, fecha=fecha,)
    return JsonResponse({"detalle":detalle, "monto":monto, "fecha":fecha})

def agregarRecordatorio(request):
    detalle = request.GET.get("detalle")
    fecha = request.GET.get("fecha") if request.GET.get("fecha") else None
    
    recordatorios, creado = Recordatorios.objects.get_or_create(recordatorio=detalle, fecha=fecha,)
    return JsonResponse({"detalle":detalle, "fecha":fecha})