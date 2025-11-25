from django.shortcuts import render,redirect
from django.urls import reverse_lazy
from django.views import View
from django.views.generic.edit import CreateView,UpdateView,DeleteView
from django.views.generic import ListView,DetailView
from DBApp.models import Employee
# Create your views here.
class FirstView(View):
    def get(self,request):
        return render(request,'classApp/calculator.html')
    def post(self,request):
        v1=int(request.POST['t1'])
        v2=int(request.POST['t2'])
        res=v1+v2
        return render(request,'classApp/calculator.html',{'result':res})
class SecondView(FirstView):
    def post(self,request):
        v1=int(request.POST['t1'])
        v2=int(request.POST['t2'])
        res=v1*v2
        return render(request,'classApp/calculator.html',{'result':res})
    
class InsertView( CreateView):
    model=Employee
    fields='__all__'
    template_name='classApp/insert.html'
    def get_success_url(self):
        return reverse_lazy('selecturl',args=[1])
class SubView(FirstView):
    def post(self,request):
        v1=int(request.POST['t1'])
        v2=int(request.POST['t2'])
        res=v1-v2
        return render(request,'classApp/calculator.html',{'result':res})
class SelectView(ListView):
    model=Employee
    template_name='classApp/select.html'
class ModifyView(UpdateView):
    model=Employee
    fields='__all__'
    template_name='classApp/update.html'
    success_url = reverse_lazy('selecturl',args=[1])

