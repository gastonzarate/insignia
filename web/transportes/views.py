from django.shortcuts import render
from transportes.templates import *
from transportes.forms import *
from transportes.models import Cliente, Chofer, TipoDocumento, CondicionFrenteAlIva
from django.http import HttpResponseRedirect
from django.urls import reverse

# Create your views here.

def NuevoViaje(request):
    
    template_name = "nuevo_viaje.html"

    if request.method =="POST":
        form = FormNuevoViaje(request.POST)
        if form.is_valid():
            viaje=form.save()
            return HttpResponseRedirect(reverse("transportes_lista_viajes"))
    else:
        form = FormNuevoViaje()

    return render(request,template_name=template_name,context={"form":form,"clientes":Cliente.objects.all(),"choferes":Chofer.objects.all(),"tipos_documento":TipoDocumento.objects.all(),"condiciones_iva":CondicionFrenteAlIva.objects.all()})

def ListaViajes(request):
    
    template_name = "nuevo_viaje.html"

    if request.method =="POST":
        form = FormNuevoViaje(request.POST)
        if form.is_valid():
            viaje=form.save()
            return HttpResponseRedirect(reverse("transportes_lista_viajes"))
    else:
        form = FormNuevoViaje()

    return render(request,template_name=template_name,context={"form":form,"clientes":Cliente.objects.all(),"choferes":Chofer.objects.all(),"tipos_documento":TipoDocumento.objects.all(),"condiciones_iva":CondicionFrenteAlIva.objects.all()})
