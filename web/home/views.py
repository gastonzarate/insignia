from __future__ import absolute_import

from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render
from django.utils.timezone import now

from accounts.forms import MyUserForm
from accounts.models import MyUser, CodeValidator, _generate_code
from django.core.urlresolvers import reverse
from django.http import HttpResponseRedirect
from django.views.generic import TemplateView
from django.views.generic.base import View
from django.views.generic.edit import FormView
from home.emails import email_verify_password, email_welcome
from tienda.forms import NewsletterForm
from tienda.models import SuscriptoNewsletter, PaginaPrincipalImagenes, CategoriaRopa, Prenda
from .forms import SignupForm, LoginForm, SupportForm
from tienda.views import oferta1,oferta2,mas_vendidas,categorias,suscribir



class SignupView(FormView):
    template_name = 'home_signup.html'
    form_class = MyUserForm

    def get(self, request,**kwargs):
        return render(request,self.template_name,{'form':MyUserForm(),
                                                'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                'oferta1':oferta1(),'oferta2':oferta2()})

    def form_valid(self, form):
        first_name = form.cleaned_data['first_name']
        last_name = form.cleaned_data['last_name']
        email = form.cleaned_data['email']
        cel = form.cleaned_data['cel']
        password = form.cleaned_data['password']
        confirm_password = form.cleaned_data['confirm_password']
        deseo_ofertas = form.cleaned_data['deseo_ofertas']

        if password != confirm_password:
            form.add_error("password", "Las contraseñas no coinciden")
            return super(SignupView, self).form_invalid(form)
        else:
            user = MyUser.objects.filter(email=email)
            if len(user)==0:
                user = MyUser.objects.create_user(email=email, password=password, first_name=first_name, last_name=last_name, cel=cel, username=email,
                                                  verify_email=False)
                if deseo_ofertas:
                    suscripto = SuscriptoNewsletter(email=email,user=user)
                    suscripto.save()
            else:
                user=user[0]
                if user.verify_email:
                    form.add_error("email","El email ya se encuentra registrado")
                    return super(SignupView, self).form_invalid(form)
                else:
                    code = CodeValidator.objects.filter(user=user)
                    code.delete()

            code = CodeValidator(code=_generate_code(), user=user)
            code.save()

            email_verify_password(code,user)

        return super(SignupView, self).form_valid(form)

    def get_success_url(self):
        return reverse('signup_email_sent_page')


class SignupEmailSentView(TemplateView):
    template_name = 'home_signup_email_sent.html'

    def get(self, request, *args, **kwargs):
        return render(request,self.template_name,{'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                'oferta1':oferta1(),'oferta2':oferta2()})



class SignupVerifyView(View):
    def get(self, request, format=None):
        code = request.GET.get('code', '')
        code = code[2:len(code)-1]
        code_validator = CodeValidator.objects.filter(code=code)

        # Handle other error responses from API
        if len(code_validator)!=1:
            return HttpResponseRedirect(reverse('signup_not_verified_page'))

        user = code_validator.first().user.activate_email()

        code = CodeValidator.objects.filter(user=user)
        code.delete()

        email_welcome(user)

        return HttpResponseRedirect(reverse('signup_verified_page'))

def LoginView(request):
    template_name = 'home_login.html'
    form_class = LoginForm
    is_staff = False

    user = request.user

    if user.is_authenticated:
        if user.get_is_staff():
            return HttpResponseRedirect(reverse('admin_home'))
        else:
            return HttpResponseRedirect(reverse('index'))
    
    if request.method=="POST":
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']

            user = authenticate(username=email, password=password)
            if user is not None and user.verify_email:
                if not user.is_active:
                    user.set_is_active(True)
                    user.save()
                login(request, user)
                next = request.GET.get("next")
                if next:
                    return HttpResponseRedirect(next)
                else :
                    return HttpResponseRedirect(reverse('index'))
            else:
                # Return an 'invalid login' error message.
                form.add_error("email","El email o password son invalidos")
    else:
        form = LoginForm()

    return render(request,template_name,{'form':form,
                                            'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                            'oferta1':oferta1(),'oferta2':oferta2()})


class LogoutView(View):
    def get(self, request):
        logout(request)
        return HttpResponseRedirect(reverse('inicio'))

class SignupNotVerified(TemplateView):
    template_name = 'home_signup_not_verified.html'

    def get(self, request, *args, **kwargs):
        return render(request,self.template_name,{'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                'oferta1':oferta1(),'oferta2':oferta2()})


class SignupVerified(TemplateView):
    template_name = 'home_signup_verified.html'

    def get(self, request, *args, **kwargs):
        return render(request,self.template_name,{'categorias':categorias(),'prendas_mas_vendidas': mas_vendidas(),
                                                'oferta1':oferta1(),'oferta2':oferta2()})


def Unsubscribe(request):
    email = request.GET.get("email","")
    if email:
        sus = SuscriptoNewsletter.objects.filter(email=email)
        sus.delete()
    else:
        user = request.user
        user.set_subscribe_email(False)
        user.save()
    return render(request,'home_unsubscribe.html',{})


def HomeView(request):
    if request.META['HTTP_HOST'] == "www.insigniaclothing.com.ar":
        exito = False
        email_user = request.GET.get("email")
        if email_user:
            suscripto = SuscriptoNewsletter(email=email_user)
            suscripto.save()
            exito = True

        context = {}
        form = NewsletterForm
        if request.method=="POST" and request.GET.get("nn")=="nn":
            form_newsletter = form(request.POST)
            if form_newsletter.is_valid():
                exito=suscribir(form_newsletter.cleaned_data['email'])
        else:
            form = NewsletterForm()
        context['exito'] = exito
        context['form'] = form
        context['imagenes'] = PaginaPrincipalImagenes.objects.all().first()
        context['categorias'] = CategoriaRopa.objects.all()
        context['prendas_mas_vendidas'] = Prenda.objects.all().order_by("-cantidad_vendidas")[:6]
        if len(Prenda.objects.all())>=2:
            context["oferta1"] = Prenda.objects.all().order_by("-descuento")[0]
            context["oferta2"] = Prenda.objects.all().order_by("-descuento")[1]
        return render(request,'index.html',context)
    else:
        if request.user.is_authenticated:
            return HttpResponseRedirect(reverse('transportes_lista_viajes'))
        else:
            if request.method=="POST":
                form = LoginForm(request.POST)
                if form.is_valid():
                    email = form.cleaned_data['email']
                    password = form.cleaned_data['password']

                    user = authenticate(username=email, password=password)
                    if user is not None and user.verify_email:
                        if not user.is_active:
                            user.set_is_active(True)
                            user.save()
                        login(request, user)
                        return HttpResponseRedirect(reverse('transportes_lista_viajes'))
                    else:
                        # Return an 'invalid login' error message.
                        form.add_error("email","El email o password son invalidos")
            else:
                form = LoginForm()
            return render(request,'transporte_login.html',{'form':form})

def InfoEnvios(request):
    return render(request,'home_info_envios.html',context=None)

def InfoTyc(request):
    return render(request,'home_info_tyc.html',context=None)

def InfoDevoluciones(request):
    return render(request,'home_info_devoluciones.html',context=None)

def custom_404(request):
    return render(request,'404.html',{},status=404)


def custom_500(request):
    return render(request,'500.html',{},status=500)