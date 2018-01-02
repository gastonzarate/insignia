from tienda.models import Prenda, SubcategoriaRopa
from django.http import JsonResponse
from tienda.models import CategoriaRopa


def AdminEliminarProducto(request):
    producto = Prenda.objects.get(id=request.GET.get("producto_id"))
    return JsonResponse({"borrado":producto.eliminar()})


def AdminNuevaCategoria(request):
    nombre = request.GET.get("nombre-categoria")

    categoria, creado = CategoriaRopa.objects.get_or_create(nombre=nombre)

    return JsonResponse({"creado":creado,"id":categoria.id,"nombre":categoria.get_nombre()})

def AdminNuevaSubcategoria(request):
    nombre = request.GET.get("nombre-subcategoria")
    id_categoria = request.GET.get("id-categoria")

    subcategoria, creado = SubcategoriaRopa.objects.get_or_create(nombre=nombre,categoria_id=id_categoria)