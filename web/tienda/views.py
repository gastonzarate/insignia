from random import shuffle, random, randint
import json
import os
from django.http import HttpResponseRedirect
from django.shortcuts import render
from django.urls import reverse
from tienda.forms import *
from tienda.models import *
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.shortcuts import get_object_or_404
import mercadopago
from django.db import transaction
from tienda.models import SuscriptoNewsletter
from accounts.models import MyUser
from home.emails import email_newsletter,email_pago

def suscribir(email):
    exito = True 
    if not SuscriptoNewsletter.objects.filter(email=email).exists():
        suscripto = SuscriptoNewsletter.objects.create(email=email)
        exito=True
        email_newsletter(suscripto.get_email())
    elif MyUser.objects.filter(email=email):
        user = MyUser.objects.get(email=email)
        user.set_subscribe_email(True)
        user.save()
        email_newsletter(user.get_email())
        exito=True
    return exito


def DetalleVenta(request,venta_id):
    return render(request,'admin_detalle_venta.html',{"venta":CarritoCompra.objects.get(id=venta_id)})

def Ventas(request):
    return render(request,'admin_ventas.html',{'compras':CarritoCompra.objects.all().order_by("-fecha_compra")})


def CambiarImagenPrincipal(request):
    template_name = 'admin_cambiar_index.html'
    exito=False
    if request.method=="POST":
        form = FormPaginaPrincipalImagenes(request.POST)
        if form.is_valid():
            if PaginaPrincipalImagenes.objects.all().exists():
                PaginaPrincipalImagenes.objects.all().first().set_imagenes(form.save(commit=False))
            else:
                form.save()
            exito=True
    elif PaginaPrincipalImagenes.objects.all().exists():
        form = FormPaginaPrincipalImagenes(instance=PaginaPrincipalImagenes.objects.all().first())
    else:
        form = FormPaginaPrincipalImagenes()
    return render(request,template_name=template_name,context={"form":form,"exito":exito})


def get_orden(id):
    return {
        '4':"-prenda__descuento",
        '3':"-prenda__estrellas",
        '2':"-precio",
        '1':"precio"
    }[id]

def filtrar_distintos_ejemplares(ejemplares):
    dic = {}
    lista =[]
    for ejemplar in ejemplares:
        if not ejemplar in dic:
            dic[ejemplar]= ejemplar
            lista.append(ejemplar)
    return lista

def CatalogoView(request):
    subcategoria_id=request.GET.get("subcategoria_id") if request.GET.get("subcategoria_id") else ""
    categoria_id=request.GET.get("categoria_id") if request.GET.get("categoria_id") else ""
    tamaño_id=request.GET.get("tamaño_id") if request.GET.get("tamaño_id") else ""
    orden=get_orden(request.GET.get("orden_id")) if request.GET.get("orden_id") else ""
    orden_id = request.GET.get("orden_id") if request.GET.get("orden_id") else ""

    exito = False
    if request.method=="POST" and request.GET.get("nn")=="nn":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            exito=suscribir(form.cleaned_data['email'])
    else:
        form = NewsletterForm()


    if subcategoria_id and tamaño_id and orden:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1,2],prenda__subcategoria_id=subcategoria_id,tamaño_id=tamaño_id).\
            order_by(orden)
        lista_ejemplares = filtrar_distintos_ejemplares(lista_ejemplares)
    elif categoria_id and tamaño_id and orden:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1, 2], prenda__subcategoria__categoria_id=categoria_id,tamaño_id=tamaño_id). \
            order_by(orden)
        lista_ejemplares = filtrar_distintos_ejemplares(lista_ejemplares)
    elif subcategoria_id and tamaño_id:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1, 2],
                                                   prenda__subcategoria_id=subcategoria_id,tamaño_id=tamaño_id).distinct('prenda')
    elif subcategoria_id and orden:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1, 2],
                                                   prenda__subcategoria_id=subcategoria_id).order_by(orden)
        lista_ejemplares = filtrar_distintos_ejemplares(lista_ejemplares)
    elif categoria_id and tamaño_id:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1, 2],
                                                   prenda__subcategoria__categoria_id=categoria_id,
                                                   tamaño_id=tamaño_id).distinct('prenda')
    elif categoria_id and orden:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1, 2],
                                                   prenda__subcategoria__categoria_id=categoria_id).order_by(orden)
    elif tamaño_id and orden:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1, 2],
                                                   tamaño_id=tamaño_id).order_by(orden)
        lista_ejemplares = filtrar_distintos_ejemplares(lista_ejemplares)
    elif tamaño_id:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1, 2],
                                                   tamaño_id=tamaño_id).distinct('prenda')
    elif categoria_id:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1, 2],
                                                   prenda__subcategoria__categoria_id=categoria_id).distinct('prenda')
    elif orden:
        lista_ejemplares=Ejemplar.objects.all().order_by(orden)
        lista_ejemplares = filtrar_distintos_ejemplares(lista_ejemplares)
    elif subcategoria_id:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1,2],prenda__subcategoria_id=subcategoria_id).distinct('prenda')
    else:
        lista_ejemplares = Ejemplar.objects.filter(estado_id__in=[1,2]).distinct('prenda')

    paginator = Paginator(lista_ejemplares,9)
    page = request.GET.get('page')
    try:
        ejemplares = paginator.page(page)
    except PageNotAnInteger:
        ejemplares = paginator.page(1)
    except EmptyPage:
        ejemplares = paginator.page(paginator.num_pages)


    return render(request,template_name='tienda_catalogo.html',context={'ejemplares':ejemplares,
                                                               'categoria_id':categoria_id,'tamaño_id':tamaño_id,'orden_id':orden_id,
                                                                        'tamaños':Tamaño.objects.all(), 'subcategoria_id':subcategoria_id,
                                                                        'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                                        'oferta1':oferta1(),'oferta2':oferta2(), "exito":exito,"form":form})

def Compras(request):
    template_name = 'tienda_productos_comprados.html'
    context = {}
    lista_detalles = []
    exito = False
    
    if request.method=="POST" and request.GET.get("nn")=="nn":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            exito=suscribir(form.cleaned_data['email'])
    else:
        form = NewsletterForm()

    
    carritos = CarritoCompra.objects.filter(user=request.user,estado=2)
    for car in carritos:
        lista_detalles += car.get_detalle()

    paginator = Paginator(lista_detalles, 9)
    page = request.GET.get('page')
    try:
        detalles = paginator.page(page)
    except PageNotAnInteger:
        detalles = paginator.page(1)
    except EmptyPage:
        detalles = paginator.page(paginator.num_pages) 

    return render(request,template_name=template_name,context={'detalles': detalles,'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                                        'oferta1':oferta1(),'oferta2':oferta2(),'form':form, "exito":exito})

def Clientes(request):
    template_name = 'tienda_clientes.html'
    return render(request,template_name=template_name,context={"suscriptos":SuscriptoNewsletter.objects.exclude(user__isnull=False),"users": MyUser.objects.all()})


def DetalleProducto(request,prenda_id):
    template_name = 'tienda_detalle_producto.html'
    return render(request,template_name=template_name,context=None)

def PrendaVerMas(request,prenda_id):
    template_name = 'tienda_detalle_producto.html'
    context = {}
    id_tam = request.GET.get("id_tam")
    id_col = request.GET.get("id_col")

    exito = False
    if request.method=="POST" and request.GET.get("nn")=="nn":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            exito=suscribir(form.cleaned_data['email'])
    else:
        form = NewsletterForm()
    context['exito']=exito
    context['form']=form

    prenda = get_object_or_404(Prenda,id=prenda_id)
    #Obtengo todos los ejemplares
    tamaños = Tamaño.objects.filter(id__in=Ejemplar.objects.filter(prenda=prenda,estado__id=1).values("tamaño").order_by("precio"))
    colores = Color.objects.filter(id__in=Ejemplar.objects.filter(prenda=prenda,estado__id=1).values("color").order_by("precio"))
    #Obtengo el ejemplar de precio mas bajo
    if id_tam or id_col:
        ejemplar = Ejemplar.objects.get(prenda=prenda,tamaño_id=id_tam,color_id=id_col)
    else:
        ejemplar = Ejemplar.objects.filter(prenda=prenda,estado__id=1).order_by("precio").first()
    context["prenda"]=prenda
    context["tamaños"]=tamaños
    context["colores"]=colores
    context["ejemplar"]=ejemplar

    context['categorias'] = categorias()
    context['prendas_mas_vendidas'] = mas_vendidas()
    context["oferta1"] = oferta1()
    context["oferta2"] = oferta2()
    context["exito"]=exito
    
    return render(request,template_name=template_name,context=context)

def ListaEjemplares(request,prenda_id):
    prenda = Prenda.objects.get(id=prenda_id)
    return render(request,"admin_ejemplares.html",{"prenda":prenda})

def NuevoEjemplar(request,prenda_id):
    prenda = Prenda.objects.get(id=prenda_id)
    if request.method =="POST":
        form = NuevoEjemplarFormulario(request.POST)
        if form.is_valid():
            ejemplar=form.save(commit=False)

            seguir = request.POST.get("seguir")
            if Ejemplar.objects.filter(prenda=prenda,color=ejemplar.get_color(),tamaño=ejemplar.get_tamaño()).exists():
                form.add_error("color", "Ya existe un producto con esa combinacion de color y tamaño")
            else:
                ejemplar.set_prenda(prenda)
                ejemplar.verificar_estado()
                if seguir == "1":
                    return HttpResponseRedirect(reverse("tienda_admin_nuevo_ejemplar", kwargs={"prenda_id": prenda_id}))
                else:
                    return HttpResponseRedirect(reverse("admin_ejemplares",kwargs={"prenda_id": prenda_id}))
    else:
        ejemplar = prenda.get_random_ejemplar()
        if ejemplar:
            form = NuevoEjemplarFormulario(initial={'precio':ejemplar.get_precio()})
        else:
            form = NuevoEjemplarFormulario()
    return render(request,"admin_nuevo_ejemplar.html",{"prenda":prenda,"form":form})


def EditarEjemplar(request,prenda_id):
    prenda = Prenda.objects.get(id=prenda_id)
    id=request.GET.get("ejemplar_id","")
    ejemplar = Ejemplar.objects.get(id=id)
    if request.method =="POST":
        form = NuevoEjemplarFormulario(request.POST)
        if form.is_valid():
            aux = form.save(commit=False)
            if not Ejemplar.objects.exclude(id=id).exclude(estado_id=3).filter(prenda=prenda,color=aux.get_color(),tamaño=aux.get_tamaño()).exists():
                ejemplar.set_data(aux)
                ejemplar.verificar_estado()
                return HttpResponseRedirect(reverse("admin_ejemplares",kwargs={"prenda_id":prenda_id}))
            else:
                form.add_error("color", "Ya existe un producto con esa combinacion de color y tamaño")
    else:
        form = NuevoEjemplarFormulario(instance=ejemplar)
    return render(request,"admin_nuevo_ejemplar.html",{"prenda":prenda,"form":form})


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
            prenda = form.save()
            return HttpResponseRedirect(reverse('tienda_admin_nuevo_ejemplar',kwargs={'prenda_id':prenda.id}))
    else:
        form = FormNuevoProducto()
    return render(request,template_name,{'form':form,'categorias':CategoriaRopa.objects.all()})

@transaction.non_atomic_requests
def VaciarCarrito(request):
    compra = CarritoCompra.objects.get(user=request.user,estado_id=1)
    compra.vaciar_carrito()
    return HttpResponseRedirect(reverse('catalogo'))

def CheckoutView(request):
    user = request.user
    template_name = 'tienda_checkout_envio.html'
    tipo_envio = request.GET.get('tipo_envio','')
    exito = False
    if request.method=="POST" and request.GET.get("nn")=="nn":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            exito=suscribir(form.cleaned_data['email'])
    else:
        form = NewsletterForm()
    
    #1 Paga el envio
    #2 Retira en sucursal
    if tipo_envio=="1":
        return HttpResponseRedirect(reverse('checkout_direccion'))
    elif tipo_envio=="2":
        compra =CarritoCompra.objects.get(user=user,estado_id=1)
        compra.eliminar_envio()
        return HttpResponseRedirect(reverse('checkout_pago'))

    return render(request,template_name,{'categorias':CategoriaRopa.objects.all(),'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                                        'oferta1':oferta1(),'oferta2':oferta2(),'form':form,"exito":exito})


def Direccion(request):
    template_name = 'tienda_checkout_direccion.html'
    user = request.user
 
    exito = False
    if request.method=="POST" and request.GET.get("nn")=="nn":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            exito=suscribir(form.cleaned_data['email'])
    else:
        form = NewsletterForm()
    
    provincia = None
    if request.method=='POST':
        form_envio=EnvioForm(request.POST)
        if form_envio.is_valid():
            compra = CarritoCompra.objects.get(user=user,estado_id=1)
            compra.set_envio(form_envio.save())
            return HttpResponseRedirect(reverse('checkout_pago'))
    else:
        if CarritoCompra.objects.filter(user=user,estado_id=1).exists():
            compra = CarritoCompra.objects.get(user=user,estado_id=1)    
            form_envio = EnvioForm(instance=compra.get_envio())
            provincia = compra.get_provincia()

        elif CarritoCompra.objects.filter(user=user,estado_id=2).exists():
            compra = CarritoCompra.objects.filter(user=user,estado_id=2).order_by("-fecha_compra").first()    
            form_envio = EnvioForm(instance=compra.get_envio())
            provincia = compra.get_provincia()

        else:
            form_envio = EnvioForm(initial={'nombre':user.get_first_name(),'apellido':user.get_last_name(),
                'celular':user.get_cel(),'email':user.get_email()})
    return render(request,template_name=template_name,context={'form_envio':form_envio,'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                                        'oferta1':oferta1(),'oferta2':oferta2(),'form':form,'provincia':provincia,"exito":exito})


@transaction.non_atomic_requests
def Pago(request):
    user = request.user
    
    exito = False
    if request.method=="POST" and request.GET.get("nn")=="nn":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            exito=suscribir(form.cleaned_data['email'])
    else:
        form = NewsletterForm()
  
    compra = CarritoCompra.objects.get(user=user,estado_id=1)
    if compra.verificar_compra():
        return HttpResponseRedirect(reverse('carrito'))
    
    code = None
    description = None
    if request.POST.get('token',''):
        mp = mercadopago.MP(os.environ.get('ACCESS_TOKEN_MP'))
        dic = {
            "transaction_amount": compra.get_total_con_envio(),
            "token": "%s" %request.POST.get('token',''),
            "installments": 1,
            "description": "Compra de indumentaria Insignia",
            "payment_method_id": request.POST.get('paymentMethodId',''),
            "payer": {
                "email": request.POST.get("email")
            },
            "external_reference": compra.id,
            "statement_descriptor": "Compra de productos Insignia",
        }
        payment = mp.post("/v1/payments", dic )
        json.dumps(payment, indent=4)

        if payment['status'] == 201:
            if payment['response']['status'] == 'approved':
                compra.pagar()
                email_pago(compra)
                return HttpResponseRedirect(reverse('checkout_listo',kwargs={"compra_id":compra.id}))
            else:
                description = payment['response']['status']
                code = 201
        else:
            code = payment['response']['cause'][0]['code']
            description = notificacion_pago(code)

    return render(request,'tienda_checkout_pago.html',{'code':code,'description':description,
                                            'PUBLIC_KEY_MP': os.environ.get('PUBLIC_KEY_MP'),
                                            'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                            'oferta1':oferta1(),'oferta2':oferta2(),'form':form,"exito":exito})

def notificacion_pago(id):
    opciones ={
        1:"Campos incorrectos.",
        2001:"Ya se publicó la misma solicitud en el último minuto.",
        2004:"Mercado Pago no se encuentra disponible.",
        2010:"Tarjeta no encontrada.",
        2017:"Cantidad de transaccion no valida.",
        2018:"La acción solicitada no es válida para el estado de pago actual.",
        2022:"Ha excedido el número máximo de reembolsos por este pago.",
        2024:"Pago demasiado viejo para ser reembolsado.",
        2025:"Tipo de operación no permitida ser reembolsada.",
        2027:"La acción solicitada no es válida para el tipo de método de pago actual.",
        2029:"Pago sin movimientos.",
        2030:"No dispone de suficiente dinero.",
        2031:"No dispone de suficiente dinero disponible.",
        2035:"Campos no validos.",
        2040:"El correo electrónico no existe.",
        3000:"Debe proporcionar el nombre que figura en la tarjeta.",
        3006:"Numero de tarjeta invalido.",
        3009:"Pago no autorizado.",
        3010:"Tarjeta no encontrada en la lista blanca.",
        3012:"Codigo de seguridad invalido.",
        3013:"Debe ingresar un codigo de seguridad.",
        3015:"Numero de tarjeta invalido, demasiado corto.",
        3016:"Numero de tarjeta invalido.",
        3018:"Debe ingresar un mes de vencimiento.",
        3019:"Debe ingresar un año de vencimiento valido.",
        3020:"Debe ingresar el nombre que figura en la tarjeta.",
        3021:"Debe ingresar un numero de documento.",
        3022:"Debe ingresar un numero de documento.",
        3029:"Mes de vencimiento no valido.",
        3030:"Año de vencimiento no valido.",
        4002:"Monto no valido.",
        4023:"Monto no valido.",
        4037:"Monto no valido.",
        4050:"Debe ingresar un email valido.",
        4051:"El email no puede superar los 254 caracteres."
    }
    return opciones.get(id,"No se pudo realizar el pago, tarjeta no valida.")



def Listo(request,compra_id):
    compra = CarritoCompra.objects.get(id=compra_id)
    exito = False
    if request.method=="POST" and request.GET.get("nn")=="nn":
        form = NewsletterForm(request.POST)
        if form.is_valid():
            exito=suscribir(form.cleaned_data['email'])
    else:
        form = NewsletterForm()
  
    return render(request,'tienda_checkout_listo.html',{'compra':compra,
                                            'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                            'oferta1':oferta1(),'oferta2':oferta2(),'form':form,"exito":exito})


@transaction.non_atomic_requests
def AgregarCarrito(request):
    ejemplar = get_object_or_404(Ejemplar,prenda_id=request.GET.get("prenda_id"), color_id=request.GET.get("color_id"),tamaño_id=request.GET.get("tamaño_id"),estado__id=1)
    cantidad = int(request.GET.get("cantidad","1"))
    if request.GET.get("next"):
        next = request.GET.get("next").replace(".-.", "&")
    else:
        next= reverse('tienda_catalogo_ver_mas',kwargs={'prenda_id':ejemplar.get_prenda().id})
    if not ejemplar.hay_stock(cantidad):
        return HttpResponseRedirect(reverse("tienda_catalogo_ver_mas",kwargs={"prenda_id":ejemplar.get_prenda().id})+"?sin_stock=True")
    user = request.user
    if user.is_authenticated:
        if CarritoCompra.objects.filter(user=user, estado=1).exists():
            carrito =CarritoCompra.objects.get(user=user, estado=1)
        else:
            carrito = CarritoCompra(user=user)
            carrito.save()
        carrito.agregar_ejemplar(ejemplar,cantidad)
        return HttpResponseRedirect(next)

    else:
        return HttpResponseRedirect(reverse('login_page')+"?next="+reverse("tienda_catalogo_ver_mas",kwargs={"prenda_id":ejemplar.get_prenda().id}))

def oferta1():
    return Prenda.objects.all().exclude(estado_id=3).order_by("-descuento").first()

def oferta2():
   return Prenda.objects.all().exclude(estado_id=3).order_by("?").first()

def mas_vendidas():
    return Prenda.objects.exclude(estado_id=3).all().order_by("-cantidad_vendidas")[:6]

def categorias():
    return CategoriaRopa.objects.all()

def CarritoView(request):
    if CarritoCompra.objects.filter(user=request.user,estado=1).exists():
        compra = CarritoCompra.objects.get(user=request.user,estado=1)
        compra.verificar_compra()
        
        exito = False
        if request.method=="POST" and request.GET.get("nn")=="nn":
            form = NewsletterForm(request.POST)
            if form.is_valid():
                exito=suscribir(form.cleaned_data['email'])
        else:
            form = NewsletterForm()
        return render(request, "tienda_carrito.html",{'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                                        'oferta1':oferta1(),'oferta2':oferta2(),'form':form,"exito":exito})
    else:
        return HttpResponseRedirect(reverse('catalogo'))

@transaction.non_atomic_requests
def EliminarDetalle(request,detalle_id):
    detalle = DetalleCarrito.objects.get(id=detalle_id)
    carrito = detalle.get_carrito_compra()
    if carrito.get_estado().es_incompleta():
        detalle.delete()
    if carrito.get_detalle():
        return HttpResponseRedirect(reverse("carrito"))
    else:
        return HttpResponseRedirect(reverse("catalogo"))

def verificar_sorteos_disponibles():
    for sorteo in Sorteo.objects.filter(estado_id=1):
        sorteo.verificar_finalizacion()

def ListaSorteos(request):
    template_name = "admin_sorteos.html"  
    verificar_sorteos_disponibles()
    return render(request,template_name=template_name,context={'sorteos':
        Sorteo.objects.all().order_by("-fecha_finalizacion")})

def ListaParticipantes(request,sorteo_id):
    template_name = "admin_sorteos_inscriptos.html"
    return render(request,template_name=template_name,context={'inscriptos':
        Participantes.objects.filter(sorteo_id=sorteo_id).order_by('fecha_inscripto'),'sorteo':Sorteo.objects.get(id=sorteo_id)})

def NuevoSorteo(request):
    if request.method=="POST":
        form = NuevoSorteoForm(request.POST)
        if form.is_valid():
            form.save()
            return HttpResponseRedirect(reverse('tienda_admin_sorteos'))
    else:
        form = NuevoSorteoForm()
    return render(request,'admin_sorteos_nuevo.html',{'form':form})


def EditarSorteo(request):
    sorteo = Sorteo.objects.get(id=request.GET.get("sorteo_id"))
    if request.method=="POST":
        form = NuevoSorteoForm(request.POST)
        if form.is_valid():
            sorteo.set_datos(form.save(commit=False))
            return HttpResponseRedirect(reverse('tienda_admin_sorteos'))
    else:
        form = NuevoSorteoForm(instance=sorteo)
    return render(request,'admin_sorteos_nuevo.html',{'form':form})



def Sorteos(request,sorteo_id):
    sorteo = Sorteo.objects.get(id=sorteo_id)
    sorteo.verificar_finalizacion()
    if request.method=="POST":
        form = ParticipanteForm(request.POST)
        if request.user.is_authenticated:
            if not Participantes.objects.filter(sorteo=sorteo,user=request.user).exists():
                participante = Participantes.objects.create(user=request.user,sorteo=sorteo,ganador=False)
            else:
                participante = Participantes.objects.get(sorteo=sorteo, user=request.user)
        elif form.is_valid():
            participante = form.save(commit=False)
            participante.set_sorteo(sorteo)
            participante.set_es_ganador(False)
            if not Participantes.objects.filter(sorteo=sorteo,email=participante.get_email()).exists():
                participante.save()
            else:
                participante = Participantes.objects.get(sorteo=sorteo,email=participante.get_email())
        return HttpResponseRedirect(reverse('gracias',kwargs={"participante_id":participante.id}))
    else:
        form = ParticipanteForm()
    return render(request,'sorteo.html',{'form':form,'sorteo':sorteo})

def Gracias(request,participante_id):
    participante = Participantes.objects.get(id=participante_id)
    return render(request,'gracias.html',{'participante':participante})

@transaction.non_atomic_requests
def Sortear(request):
    sorteo = Sorteo.objects.get(id=request.GET.get("sorteo_id"))
    sorteo.verificar_finalizacion()
    if (Participantes.objects.filter(sorteo_id=sorteo,ganador=True).exists()):
        ganador_anterior = Participantes.objects.get(sorteo_id=sorteo,ganador=True)
        ganador_anterior.set_es_ganador(False)
        ganador_anterior.save()

    participantes = Participantes.objects.filter(sorteo_id=sorteo)
    rango = (len(participantes)) -1
    if rango>0:
        id_ganador = randint(0,rango)
        ganador = participantes[id_ganador]
        ganador.set_es_ganador(True)
        ganador.save()
    else:
        ganador=""    
    return render(request, template_name='admin_sorteos_inscriptos.html', context={'inscriptos':Participantes.objects.filter(sorteo_id=sorteo).order_by('fecha_inscripto'),'sorteo': sorteo,'ganador':ganador})
