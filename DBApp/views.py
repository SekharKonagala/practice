from django.shortcuts import render,redirect,get_object_or_404
from django.http import HttpResponse
from .models import Employee,Department
from django.core.paginator import Paginator
from django.contrib.auth import authenticate,login,logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.forms import UserCreationForm
from .forms import RegisterForm
from .decorators import checkuser
# Create your views here.
def dbprocessing(request):
    return HttpResponse('DBApp is called')
@checkuser
def insertemployee(request):
    if request.method == 'GET':
        depts=Department.objects.all()
        return render(request,'DBApp/insert.html',{'departments':depts})
    if request.method == 'POST':
        print(request.POST)
        print(request.FILES)
        eno=int(request.POST['eno'])
        ename=request.POST['ename']
        esal=int(request.POST['esal'])
        deptid=int(request.POST['dept'])
        epic=request.FILES['epic']
        evideo=request.FILES['evideo']
        dobj=Department.objects.get(deptno=deptid)
        depts=Department.objects.all()
        eobj=Employee.objects.create(empno=eno,empname=ename,salary=esal,department=dobj,profile_pic=epic,video=evideo)
        return redirect('selecturl',pno=1)
@login_required(login_url='loginurl')
def selectemployee(request,pno):
    if request.method == 'GET':
        emps=Employee.objects.select_related('department')
        Paginator_obj=Paginator(emps,2)
        page_obj=Paginator_obj.get_page(pno)
        return render(request,'DBApp/select.html',{'employees':page_obj})
def updatemployee(request,eno):
    def getemployee(eno):
        emp=Employee.objects.get(empno=eno)
        return emp

    if request.method == 'GET':
        emp=Employee.objects.get(empno=eno)
        depts=Department.objects.all()
        return render(request,'DBApp/update.html',{'employee':emp,'departments':depts})
    if request.method == 'POST':
        emp=getemployee(eno)
        ename=request.POST['ename']
        esal=int(request.POST['esal'])
        deptid=int(request.POST['dept'])
        dobj=Department.objects.get(deptno=deptid)
        emp.empname=ename
        emp.salary=esal
        emp.department=dobj
        emp.save()
        return redirect('selecturl',pno=1)
def deleteemployee(request,eno):
    if request.method=='GET':
        emp=get_object_or_404(Employee,empno=eno)
        return render(request,'DBApp/delete.html',{'employee':emp})
    if request.method=='POST':
        emp=get_object_or_404(Employee,empno=eno)
        emp.delete()
        return redirect('selecturl',pno=1)
def loginpage(request):
    if request.method=='GET':
        return render(request,'DBApp/login.html')
    if request.method=='POST':
        uname=request.POST['uname']
        pwd=request.POST['pwd']

        uobj=authenticate(request,username=uname,password=pwd)
        if uobj is None:
            return redirect('loginurl')
        else:
            login(request, uobj)
            return redirect('selecturl',pno=1)
def logoutpage(request):
    logout(request)
    return redirect('loginurl')
def registeruser(request):
    if request.method=='GET':
        emptyform=RegisterForm()
        return render(request,'DBApp/register.html',{'form':emptyform})
    if request.method=='POST':
        dataForm=RegisterForm(request.POST)
        if dataForm.is_valid()==True:
            dataForm.save()
            return redirect('loginurl')
        else:
            return render(request,'DBApp/register.html',{'form':dataForm})
