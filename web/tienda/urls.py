from django.conf.urls import url
from django.contrib.auth.decorators import login_required

from tienda.ajax import *
from tienda.views import *
from django.contrib.admin.views.decorators import staff_member_required


urlpatterns = [
    url(r'^tienda/catalogo/$', CatalogoView, name='catalogo'),
    url(r'^tienda/vaciar/carrito/$', VaciarCarrito, name='vaciar_carrito'),
    url(r'^tienda/carrito/$', CarritoView, name='carrito'),
    url(r'^tienda/compras/$', login_required(Compras), name='compras'),
    url(r'^tienda/detalle/producto/(?P<prenda_id>(\d*))/$', DetalleProducto, name='detalle_producto'),
    url(r'^tienda/ejemplar/agregar/$', AgregarCarrito, name='agregar_carrito'),
    url(r'^carrito/eliminar/detalle/(?P<detalle_id>(\d*))/$', EliminarDetalle, name='eliminar_detalle'),
    url(r'^carrito/cambiar/detalle/$', CambiarCantidadDetalle, name='tienda_cambiar_detalle'),
    url(r'^tienda/admin/cambiar/imagen/principal/$', staff_member_required(CambiarImagenPrincipal), name='tienda_cambiar_imagen_principal'),
    url(r'^producto/ver/mas/(?P<prenda_id>(\d*))/$', PrendaVerMas, name='tienda_catalogo_ver_mas'),
    url(r'^producto/ejemplares/(?P<prenda_id>(\d*))/$', staff_member_required(ListaEjemplares), name='admin_ejemplares'),
    url(r'^nuevo/ejemplar/(?P<prenda_id>(\d*))/$', staff_member_required(NuevoEjemplar), name='tienda_admin_nuevo_ejemplar'),
    url(r'^editar/ejemplar/(?P<prenda_id>(\d*))/$', staff_member_required(EditarEjemplar), name='tienda_admin_editar_ejemplar'),
    url(r'^tienda/admin/clientes/$', staff_member_required(Clientes), name='admin_clientes'),
    url(r'^tienda/admin/home/$', staff_member_required(AdminHome), name='admin_home'),
    url(r'^tienda/admin/productos/$', staff_member_required(AdminProductos), name='tienda_admin_productos'),
    url(r'^tienda/admin/nuevo/producto/$', staff_member_required(AdminNuevoProducto), name='tienda_admin_nuevo_producto'),
    url(r'^tienda/admin/editar/producto/$', staff_member_required(AdminEditarProducto), name='tienda_admin_editar_producto'),
    url(r'^tienda/admin/eliminar/producto/$', staff_member_required(AdminEliminarProducto), name='tienda_admin_eliminar_producto'),
    url(r'^tienda/envio/checkout/$', login_required(CheckoutView), name='checkout_envio'),
    url(r'^tienda/direccion/checkout/$', login_required(Direccion), name='checkout_direccion'),
    url(r'^tienda/pago/checkout/$', login_required(Pago), name='checkout_pago'),
    url(r'^tienda/listo/checkout/(?P<compra_id>(\d*))/$', login_required(Listo), name='checkout_listo'),
    url(r'^tienda/nueva/categoria/$', staff_member_required(AdminNuevaCategoria), name='admin_nueva_categoria'),
    url(r'^tienda/nuevo/tamaño/$', staff_member_required(AdminNuevoTamaño), name='admin_nuevo_tamaño'),
    url(r'^tienda/eliminar/tamaño/$', staff_member_required(AdminEliminarTamaño), name='admin_eliminar_tamaño'),
    url(r'^tienda/eliminar/ejemplar/$', staff_member_required(AdminEliminarEjemplar), name='tienda_admin_eliminar_ejemplar'),
    url(r'^tienda/nuevo/color/$', staff_member_required(AdminNuevoColor), name='admin_nuevo_color'),
    url(r'^tienda/eliminar/color/$', staff_member_required(AdminEliminarColor), name='admin_eliminar_color'),
    url(r'^tienda/nueva/categoria$', staff_member_required(AdminNuevaCategoria), name='admin_nueva_categoria'),
    url(r'^tienda/nueva/subcategoria$', staff_member_required(AdminNuevaSubcategoria), name='admin_nueva_subcategoria'),
    url(r'^tienda/eliminar/subcategoria$', staff_member_required(AdminEliminarSubcategoria), name='admin_eliminar_subcategoria'),
    url(r'^tienda/buscar_colores/', ColoresDeTalle, name='buscar_colores'),
    url(r'^tienda/buscar_cantidades/$', CantidadDeColoresTamaño, name='buscar_cantidades'),
    url(r'^tienda/admin/inscriptos/(?P<sorteo_id>(\d*))/$', staff_member_required(ListaParticipantes), name='admin_sorteo_inscriptos'),
    url(r'^tienda/admin/sorteos/$', staff_member_required(ListaSorteos), name='tienda_admin_sorteos'),
    url(r'^tienda/admin/nuevo/sorteos/$', staff_member_required(NuevoSorteo), name='tienda_admin_nuevo_sorteo'),
    url(r'^tienda/admin/editar/sorteos/$', staff_member_required(EditarSorteo), name='tienda_admin_editar_sorteo'),
    url(r'^tienda/admin/eliminar/sorteos/$', staff_member_required(EliminarSorteo), name='tienda_admin_eliminar_sorteo'),
    url(r'^tienda/admin/ventas/$', staff_member_required(Ventas), name='tienda_admin_ventas'),
    url(r'^tienda/admin/detalle/ventas/(?P<venta_id>(\d*))/$', staff_member_required(DetalleVenta), name='tienda_admin_detalle_ventas'),
    url(r'^sorteos/(?P<sorteo_id>(\d*))/$', Sorteos, name='sorteo'),
    url(r'^sorteos/gracias/(?P<participante_id>(\d*))/$', Gracias, name='gracias'),
    url(r'^sorteos/sortear/$', Sortear, name='sortear'),
]
