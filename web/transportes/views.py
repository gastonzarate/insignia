from django.shortcuts import render
from transportes.templates import *
from transportes.forms import *
from transportes.models import Cliente, Chofer, TipoDocumento, CondicionFrenteAlIva, Pendiente, Pago, Realizado, Vehiculo, Gastos, Recordatorios
from django.http import HttpResponseRedirect
from django.urls import reverse
from datetime import datetime

# Create your views here.

def NuevoViaje(request):
    template_name = "nuevo_viaje.html"
    id = request.GET.get("id")
    viaje = None
    if Viaje.objects.filter(id=id).exists():
        viaje = Viaje.objects.get(id=id)

    if request.method =="POST":
        form = FormNuevoViaje(request.POST)
        if form.is_valid():
            viaje_nuevo=form.save(commit=False)
            viaje_nuevo.set_user(request.user)
            if not viaje:
                viaje_nuevo.save()
            else:
                viaje.set_viaje(viaje_nuevo)
                viaje.save()
            return HttpResponseRedirect(reverse("transportes_lista_viajes"))
    else:
        if not viaje:
            form = FormNuevoViaje()
        else:
            form = FormNuevoViaje(instance=viaje)


    return render(request,template_name=template_name,context={"form":form,"clientes":Cliente.objects.all(),
                    "choferes":Chofer.objects.all(),"tipos_documento":TipoDocumento.objects.all(),
                    "vehiculos":Vehiculo.objects.all(),
                    "condiciones_iva":CondicionFrenteAlIva.objects.all(),
                    "company":"Transporte Gomez",
                    "viaje":viaje})


def ListaViajes(request):
    
    template_name = "lista_viajes.html"
    month = request.GET.get('month')
    year = request.GET.get('year')
    
    if not month and not year:
        fecha = datetime.now()
        month = fecha.month
        year = fecha.year

    next_year = int(year)+1 if int(month)+1>12 else year 
    next_month = 1 if int(month)+1>12 else int(month)+1
    last_year =  int(year)-1 if int(month)-1<1 else year
    last_month = 12 if int(month)-1<1 else int(month)-1
        
    viajes = Viaje.objects.filter(fecha__month=month, fecha__year=year)

    for viaje in Viaje.objects.filter(estado_viaje=Pendiente.objects.all().first()):
        viaje.esta_realizado()

    return render(request,template_name=template_name,context={"viajes":viajes,"company":"Transporte Gomez", 
                                            "next_month":next_month,
                                            "next_year":next_year,
                                            "last_month":last_month,
                                            "year": year,
                                            "month": month,
                                            "last_year":last_year})


def ListaClientes(request):
    
    template_name = "lista_clientes.html"

    return render(request,template_name=template_name,context={"clientes":Cliente.objects.all(),"company":"Transporte Gomez"})

def HistorialCliente(request):

    id_cliente = request.GET.get("id_cliente")
    template_name = "lista_viajes_lista.html"

    return render(request,template_name=template_name,context={"ver_historial":True,
    "id_cliente":id_cliente,
    "ver_historial":True,
    "viajes":Viaje.objects.filter(cliente_id=id_cliente, estado_viaje__in=[Pendiente.objects.all().first(),Realizado.objects.all().first()]).order_by('-fecha'),
    "company":"Transporte Gomez",
    "cliente":Cliente.objects.get(id=id_cliente),
    "estoy_cliente":True})

def PagarViajes(request):
    id_cliente = request.GET.get("id_cliente")
    ids_viajes = request.GET.get("viajes")
    ids = ids_viajes.split(",")
    total = 0
    pago = Pago.objects.create(fecha=datetime.now(),cliente_id=id_cliente)
    
    for id in ids:
        viaje = Viaje.objects.filter(id=id).first()
        total += viaje.get_precio()
        viaje.pagar(pago)

    pago.set_total(total)

    return HttpResponseRedirect(reverse("transportes_lista_pagos")+"?id_cliente="+id_cliente)

def ListaPagos(request):

    cliente = Cliente.objects.get(id=request.GET.get('id_cliente'))
    
    template_name = "lista_pagos.html"

    return render(request,template_name=template_name,context={"pagos":Pago.objects.filter(cliente=cliente),"company":"Transporte Gomez","cliente":cliente})

def VerViajesDePago(request):
    id_pago = request.GET.get("id_pago")
    
    template_name = "lista_viajes.html"

    viajes = Viaje.objects.filter(pago_id=id_pago).order_by('-fecha')

    return render(request,template_name=template_name,context={"viajes":viajes,"company":"Transporte Gomez"})

def ListaGastos(request):

    template_name = "lista_gastos.html"

    return render(request,template_name=template_name,context={"gastos":Gastos.objects.all(),"company":"Transporte Gomez"})

def ListaRecordatorios(request):

    template_name = "lista_recordatorios.html"
    month = request.GET.get('month')
    year = request.GET.get('year')
    
    if not month and not year:
        fecha = datetime.now()
        month = fecha.month
        year = fecha.year

    next_year = int(year)+1 if int(month)+1>12 else year 
    next_month = 1 if int(month)+1>12 else int(month)+1
    last_year =  int(year)-1 if int(month)-1<1 else year
    last_month = 12 if int(month)-1<1 else int(month)-1
    
    recordatorios = Recordatorios.objects.filter(fecha__month=month, fecha__year=year)

    return render(request,template_name=template_name,context={"recordatorios":recordatorios,
                                             "next_month":next_month,
                                            "next_year":next_year,
                                            "last_month":last_month,
                                            "year": year,
                                            "month": month,
                                            "last_year":last_year,
                                            "company":"Transporte Gomez"})

