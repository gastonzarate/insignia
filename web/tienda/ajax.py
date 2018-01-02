from django.http import JsonResponse

from tienda.models import CategoriaRopa


def AdminNuevaCategoria(request):
    nombre = request.GET.get("nombre-categoria")

    categoria, creado = CategoriaRopa.objects.get_or_create(nombre=nombre)

    return JsonResponse({"creado":creado,"id":categoria.id,"nombre":categoria.get_nombre()})
