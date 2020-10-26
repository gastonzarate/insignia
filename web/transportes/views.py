from django.shortcuts import render
from transportes.templates import *
from transportes.forms import *
from transportes.models import Cliente, Chofer
# Create your views here.

def NuevoViaje(request):
    
    template_name = "nuevo_viaje.html"

    if request.method =="POST":
        form = FormNuevoViaje(request.POST)
        if form.is_valid():
            viaje=form.save()
            pass
    else:
        form = FormNuevoViaje()

    return render(request,template_name=template_name,context={"form":form,"clientes":Cliente.objects.all(),"choferes":Chofer.objects.all()})

   
