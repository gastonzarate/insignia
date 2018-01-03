from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from tienda.forms import FormNuevoProducto
from tienda.models import Prenda, EstadoPrenda, CategoriaRopa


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
    return render(request,template_name,{'productos':Prenda.objects.all()})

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

        form = FormNuevoProducto(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('tienda_admin_nuevo_producto'))
    else:
        form = FormNuevoProducto()
    return render(request,template_name,{'form':form,'categorias':CategoriaRopa.objects.all()})

def CheckoutView(request):
    template_name = 'tienda_checkout.html'
    return render(request,template_name=template_name,context=None)

