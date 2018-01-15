from tienda.models import Prenda, SubcategoriaRopa
from tienda.models import Prenda, Color, Tamaño, SubcategoriaRopa
from django.http import JsonResponse
from tienda.models import CategoriaRopa


def AdminEliminarProducto(request):
    producto = Prenda.objects.get(id=request.GET.get("producto_id"))
    return JsonResponse({"borrado":producto.eliminar()})


def AdminNuevaCategoria(request):
    nombre = request.GET.get("nombre-categoria")
    categoria, creado = CategoriaRopa.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":categoria.id,"nombre":categoria.get_nombre()})

def AdminNuevoTamaño(request):
    nombre = request.GET.get("nombre-tamaño")
    tamaño, creado = Tamaño.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":tamaño.id,"nombre":tamaño.get_nombre()})


def AdminNuevoColor(request):
    nombre = request.GET.get("nombre-color")
    color, creado = Color.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":color.id,"nombre":color.get_nombre()})

def AdminNuevaSubcategoria(request):
    nombre = request.GET.get("nombre-subcategoria")
    id_categoria = request.GET.get("id-categoria")
    subcategoria, creado = SubcategoriaRopa.objects.get_or_create(nombre=nombre,categoria_id=id_categoria)
    return JsonResponse({"creado":creado,"id":subcategoria.id,"nombre":subcategoria.get_nombre()})

def AdminEliminarEjemplar(request):
    id = request.GET.get("id")
    exito=False
    if Ejemplar.objects.filter(id=id).exists():
        ejemplar = Ejemplar.objects.get(id=id)
        ejemplar.eliminar()
        exito=True
    return JsonResponse({"exito":exito})


def AdminEliminarTamaño(request):
    id = request.GET.get("id")
    exito=False
    if Tamaño.objects.filter(id=id).exists():
        tamaño = Tamaño.objects.get(id=id)
        tamaño.delete()
        exito=True
    return JsonResponse({"exito":exito})

def AdminEliminarColor(request):
    id = request.GET.get("id")
    exito=False
    if Color.objects.filter(id=id).exists():
        color = Color.objects.get(id=id)
        color.delete()
        exito=True
    return JsonResponse({"exito":exito})

def AdminEliminarSubcategoria(request):
    id = request.GET.get("id")
    exito=False
    if SubcategoriaRopa.objects.filter(id=id).exists():
        subcategoria = SubcategoriaRopa.objects.get(id=id)
        subcategoria.delete()
        exito=True
    return JsonResponse({"exito":exito})

def EliminarDetalle(request):
    detalle_id = request.GET.get("detalle_id")
    detalle = DetalleCarrito.objects.get(id=detalle_id)
    eliminado = False
    carrito = detalle.get_carrito_compra()
    if carrito.get_estado().es_incompleta():
        detalle.delete()
        eliminado=True
    retornar=False
    if not carrito.get_detalle():
        retornar=True
    return JsonResponse({"retornar":retornar,"eliminado":eliminado})


def CambiarCantidadDetalle(request):
    detalle_id = request.GET.get("detalle_id","")
    cantidad = request.GET.get("cantidad","")
    detalle = DetalleCarrito.objects.get(id=detalle_id)
    modificado=False
    if detalle.get_ejemplar().hay_stock(cantidad):
        detalle.set_cantidad(cantidad)
        modificado=True
    return JsonResponse({"modificado":modificado})
