from django.shortcuts import render
from rest_framework.decorators import api_view
from .serializer import EmpSerializers
from DBApp.models import Employee
from rest_framework.response import Response
from rest_framework.status import HTTP_200_OK,HTTP_400_BAD_REQUEST,HTTP_201_CREATED,HTTP_404_NOT_FOUND
# Create your views here.
def addition(request):
    if request.method == "GET":
        obj=render(request,'calculatorApp/addition.html')
        return obj
    if request.method == "POST":
        print(request.POST)
        n1=int(request.POST['t1'])
        n2=int(request.POST['t2'])
        if 'add' in request.POST:
            action="addition"
            res=n1+n2
        elif 'sub' in request.POST:
            action="substraction"
            res=n2-n1
        elif 'multi' in request.POST:
            action="multiplication"
            res=n1*n2
        else:
            action="division"
            res=n2//n1 
        return render(request,'calculatorApp/addition.html',{'result':res,'action':action})

def generatetable(request):
    if request.method == 'GET':
        return render(request,'calculatorApp/mtable.html')
    if request.method == 'POST':
        num=int(request.POST['t1'])
        output=[]
        for i in range(1,11):
            st=str(i)+' * '+str(num)+' = '+str(i*num)
            output.append(st)
        return render(request,'calculatorApp/mtable.html',{'result':output})
@api_view(['GET','post'])
def Employee1(request):
    if request.method=='GET':
        obj=Employee.objects.all()
        emp_obj=EmpSerializers(obj,many=True)
        return Response(emp_obj.data,status=HTTP_200_OK)