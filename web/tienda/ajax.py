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


def AdminEliminarTamaño(request):
    nombre = request.GET.get("nombre-tamaño")
    exito=False
    if Tamaño.objects.filter(nombre=nombre).exists():
        tamaño = Tamaño.objects.get(nombre=nombre)
        tamaño.delete()
        exito=True
    return JsonResponse({"exito":exito})

def AdminEliminarColor(request):
    nombre = request.GET.get("nombre-color")
    exito=False
    if Color.objects.filter(nombre=nombre).exists():
        color = Color.objects.get(nombre=nombre)
        color.delete()
        exito=True
    return JsonResponse({"exito":exito})

def AdminEliminarSubcategoria(request):
    nombre = request.GET.get("nombre-subcategoria")
    exito=False
    if SubcategoriaRopa.objects.filter(nombre=nombre).exists():
        subcategoria = SubcategoriaRopa.objects.get(nombre=nombre)
        subcategoria.delete()
        exito=True
    return JsonResponse({"exito":exito})