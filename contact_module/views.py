from django.shortcuts import render, redirect
from django.urls import reverse
from django.views import View
from django.views.generic.edit import FormView
from site_module.models import Siteseetting
from  .forms import Contactusforms,Contactusmodelform
from .models import Contactus


class Contactusview(FormView):
    template_name = 'contact_module/contact_us_page.html'
    form_class = Contactusmodelform
    success_url = '/contact-us/ '
    def get_context_data(self,*args, **kwargs):
       context= super().get_context_data(*args,**kwargs)
       setting:Siteseetting=Siteseetting.objects.filter(is_main_setting=True).first()
       context['site_setting']=setting
       return context
    def form_valid(self, form):
        form.save()
        return super().form_valid()


    def post(self,request):
        contact_form = Contactusmodelform(request.POST)
        if contact_form.is_valid():
            contact_form.save()
            return redirect('home-page')

        return render(request, 'contact_module/contact_us_page.html', {
            'contact_form': contact_form
        })


