from django.conf.urls import url
from tienda.ajax import *
from tienda.views import *

urlpatterns = [
    url(r'^tienda/catalogo/$', CatalogoView, name='catalogo'),
    url(r'^tienda/carrito/$', CarritoView, name='carrito'),
    url(r'^tienda/compras/$', Compras, name='compras'),
    url(r'^tienda/detalle/producto/(?P<prenda_id>(\d*))/$', DetalleProducto, name='detalle_producto'),
    url(r'^tienda/ejemplar/agregar/$', AgregarCarrito, name='agregar_carrito'),
    url(r'^carrito/eliminar/detalle/(?P<detalle_id>(\d*))/$', EliminarDetalle, name='eliminar_detalle'),
    url(r'^carrito/cambiar/detalle/$', CambiarCantidadDetalle, name='tienda_cambiar_detalle'),
    url(r'^tienda/admin/cambiar/imagen/principal/$', CambiarImagenPrincipal, name='tienda_cambiar_imagen_principal'),
    url(r'^producto/ver/mas/(?P<prenda_id>(\d*))/$', PrendaVerMas, name='tienda_catalogo_ver_mas'),
    url(r'^producto/ejemplares/(?P<prenda_id>(\d*))/$', ListaEjemplares, name='admin_ejemplares'),
    url(r'^nuevo/ejemplar/(?P<prenda_id>(\d*))/$', NuevoEjemplar, name='tienda_admin_nuevo_ejemplar'),
    url(r'^editar/ejemplar/(?P<prenda_id>(\d*))/$', EditarEjemplar, name='tienda_admin_editar_ejemplar'),
    url(r'^tienda/admin/clientes/$', Clientes, name='admin_clientes'),
    url(r'^tienda/admin/home/$', AdminHome, name='admin_home'),
    url(r'^tienda/admin/productos/$', AdminProductos, name='tienda_admin_productos'),
    url(r'^tienda/admin/nuevo/producto/$', AdminNuevoProducto, name='tienda_admin_nuevo_producto'),
    url(r'^tienda/admin/editar/producto/$', AdminEditarProducto, name='tienda_admin_editar_producto'),
    url(r'^tienda/admin/eliminar/producto/$', AdminEliminarProducto, name='tienda_admin_eliminar_producto'),
    url(r'^tienda/checkout/$', CheckoutView, name='checkout'),
    url(r'^tienda/nueva/categoria/$', AdminNuevaCategoria, name='admin_nueva_categoria'),
    url(r'^tienda/nuevo/tamaño/$', AdminNuevoTamaño, name='admin_nuevo_tamaño'),
    url(r'^tienda/eliminar/tamaño/$', AdminEliminarTamaño, name='admin_eliminar_tamaño'),
    url(r'^tienda/eliminar/ejemplar/$', AdminEliminarEjemplar, name='tienda_admin_eliminar_ejemplar'),
    url(r'^tienda/nuevo/color/$', AdminNuevoColor, name='admin_nuevo_color'),
    url(r'^tienda/eliminar/color/$', AdminEliminarColor, name='admin_eliminar_color'),
    url(r'^tienda/nueva/categoria$', AdminNuevaCategoria, name='admin_nueva_categoria'),
    url(r'^tienda/nueva/subcategoria$', AdminNuevaSubcategoria, name='admin_nueva_subcategoria'),
    url(r'^tienda/eliminar/subcategoria$', AdminEliminarSubcategoria, name='admin_eliminar_subcategoria'),
    url(r'^tienda/buscar_colores/', ColoresDeTalle, name='buscar_colores'),
    url(r'^tienda/buscar_cantidades/$', CantidadDeColoresTamaño, name='buscar_cantidades'),
    url(r'^tienda/admin/inscriptos/(?P<sorteo_id>(\d*))/$', ListaParticipantes, name='admin_sorteo_inscriptos'),
    url(r'^tienda/admin/sorteos/$', ListaSorteos, name='tienda_admin_sorteos'),

]
