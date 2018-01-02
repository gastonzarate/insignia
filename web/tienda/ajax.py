<<<<<<< HEAD
from tienda.models import Prenda, Color, Tamaño
=======
from tienda.models import Prenda, SubcategoriaRopa
>>>>>>> e9cbe16ba2b2414371b7f5656f473fe631eb6384
from django.http import JsonResponse
from tienda.models import CategoriaRopa


def AdminEliminarProducto(request):
    producto = Prenda.objects.get(id=request.GET.get("producto_id"))
    return JsonResponse({"borrado":producto.eliminar()})


def AdminNuevaCategoria(request):
    nombre = request.GET.get("nombre-categoria")
    categoria, creado = CategoriaRopa.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":categoria.id,"nombre":categoria.get_nombre()})

<<<<<<< HEAD


def AdminNuevoTamaño(request):
    nombre = request.GET.get("nombre-tamaño")
    tamaño, creado = Tamaño.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":tamaño.id,"nombre":tamaño.get_nombre()})


def AdminNuevoColor(request):
    nombre = request.GET.get("nombre-color")
    color, creado = Color.objects.get_or_create(nombre=nombre)
    return JsonResponse({"creado":creado,"id":color.id,"nombre":color.get_nombre()})
=======
def AdminNuevaSubcategoria(request):
    nombre = request.GET.get("nombre-subcategoria")
    id_categoria = request.GET.get("id-categoria")

    subcategoria, creado = SubcategoriaRopa.objects.get_or_create(nombre=nombre,categoria_id=id_categoria)
>>>>>>> e9cbe16ba2b2414371b7f5656f473fe631eb6384
