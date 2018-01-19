from django.contrib import admin

# Register your models here.
from tienda.models import SuscriptoNewsletter, SubcategoriaRopa, CategoriaRopa, Tamaño, Color, Prenda, CarritoCompra, \
    DetalleCarrito, Sorteo, Participantes, Ejemplar, Envio

admin.site.register(SuscriptoNewsletter)
admin.site.register(CategoriaRopa)
admin.site.register(SubcategoriaRopa)
admin.site.register(Tamaño)
admin.site.register(Color)
admin.site.register(Prenda)
admin.site.register(CarritoCompra)
admin.site.register(DetalleCarrito)
admin.site.register(Sorteo)
admin.site.register(Participantes)
admin.site.register(Ejemplar)
admin.site.register(Envio)
