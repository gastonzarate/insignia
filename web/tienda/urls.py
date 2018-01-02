from django.conf.urls import url

from tienda.ajax import AdminNuevaCategoria
from tienda.views import *

urlpatterns = [
    url(r'^tienda/catalogo/$', CatalogoView, name='catalogo'),
    url(r'^tienda/carrito/$', CarritoView, name='carrito'),
    url(r'^tienda/admin/home/$', AdminHome, name='admin_home'),
    url(r'^tienda/admin/productos/$', AdminProductos, name='tienda_admin_productos'),
    url(r'^tienda/admin/nuevo/producto$', AdminNuevoProducto, name='tienda_admin_nuevo_producto'),
    url(r'^tienda/checkout/$', CheckoutView, name='checkout'),
    url(r'^tienda/nueva/categoria$', AdminNuevaCategoria, name='admin_nueva_categoria'),

]
