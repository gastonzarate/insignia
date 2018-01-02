from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from tienda.forms import FormNuevoProducto
from tienda.models import Prenda, EstadoPrenda


def CatalogoView(request):
    template_name = 'tienda_catalogo.html'

    return render(request,template_name=template_name,context=None)

def CarritoView(request):
    template_name = 'tienda_carrito.html'

    return render(request,template_name=template_name,context=None)

def AdminHome(request):
    template_name = 'admin_home.html'
    return render(request,template_name=template_name,context=None)

def AdminProductos(request):
    template_name = 'admin_productos.html'
    return render(request,template_name=template_name,context=None)

def AdminEditarProducto(request):
    prenda = Prenda.objects.get(id=request.GET.get("producto_id"))
    if request.method == 'POST':
        form = FormNuevoProducto(request.POST)
        if form.is_valid():
            prenda.set_data(form.save(commit=False))
            return HttpResponseRedirect(reverse('tienda_admin_productos'))
    else:
        form = FormNuevoProducto(instance=prenda)
    return render(request,'admin_nuevo_producto.html',{"form":form})

def AdminNuevoProducto(request):
    template_name = 'admin_nuevo_producto.html'

    if request.method == 'POST':
        form_nuevo_producto = FormNuevoProducto(request.POST)
        if form_nuevo_producto.is_valid():
            nombre = form_nuevo_producto.cleaned_data['nombre']
            descripcion = form_nuevo_producto.cleaned_data['descripcion']
            id_subcategoria = form_nuevo_producto.cleaned_data['subcategoria']
            precio = form_nuevo_producto.cleaned_data['precio']
            descuento = form_nuevo_producto.cleaned_data['descuento']
            id_sexo = form_nuevo_producto.cleaned_data['sexo']
            id_marca = form_nuevo_producto.cleaned_data['marca']
            id_tamaño = form_nuevo_producto.cleaned_data['tamaño']
            id_color = form_nuevo_producto.cleaned_data['color']
            cantidad_stock = form_nuevo_producto.cleaned_data['cantidad_stock']

            prenda = Prenda(nombre=nombre,descripcion=descripcion,subcategoria=id_subcategoria,precio=precio,descuento=descuento,sexo=id_sexo,
                            marca=id_marca,tamaño=id_tamaño,color=id_color,cantidad=cantidad_stock,estado=EstadoPrenda.objects.filter(nombre='Stock'))
            prenda.save()

            return HttpResponseRedirect(reverse('tienda_admin_nuevo_producto'))
    else:
        form = FormNuevoProducto()
    return render(request,template_name,{'form':form})

def CheckoutView(request):
    template_name = 'tienda_checkout.html'
    return render(request,template_name=template_name,context=None)

