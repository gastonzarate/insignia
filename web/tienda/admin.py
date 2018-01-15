from django.contrib import admin

# Register your models here.
from tienda.models import SuscriptoNewsletter, SubcategoriaRopa, CategoriaRopa, Tamaño, Color, Prenda,CarritoCompra, DetalleCarrito

admin.site.register(SuscriptoNewsletter)
admin.site.register(CategoriaRopa)
admin.site.register(SubcategoriaRopa)
admin.site.register(Tamaño)
admin.site.register(Color)
admin.site.register(Prenda)
admin.site.register(CarritoCompra)
admin.site.register(DetalleCarrito)
