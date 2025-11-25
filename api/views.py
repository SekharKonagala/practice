from django.shortcuts import render
from DBApp.models import Employee
from django.http import JsonResponse
from.serializers import EmpSerializers,myEmpSerializers,UserSerializers
from rest_framework.response import Response
from rest_framework.decorators import api_view,authentication_classes,permission_classes
from rest_framework.status import HTTP_201_CREATED,HTTP_400_BAD_REQUEST,HTTP_200_OK
from rest_framework.authtoken.models import Token
from rest_framework.authentication import TokenAuthentication
from rest_framework.permissions import IsAdminUser,IsAuthenticated
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework.pagination import PageNumberPagination
import json
from rest_framework.views import APIView
from rest_framework.generics import ListAPIView,ListCreateAPIView,UpdateAPIView,DestroyAPIView,RetrieveUpdateDestroyAPIView
from rest_framework import viewsets
# Create your views here.
@api_view(['GET','POST'])
#@authentication_classes([TokenAuthentication])
#@permission_classes([IsAuthenticated])
def getemployees(request):
    if request.method=='GET':
        emps=Employee.objects.all()
        paginator_obj=PageNumberPagination()
        paginator_obj.page_size=1
        page_obj=paginator_obj.paginate_queryset(emps,request)
        serializer_obj=EmpSerializers(page_obj,many=True)
        return paginator_obj.get_paginated_response(serializer_obj.data)
    if request.method=='POST':
        serializer_obj=EmpSerializers(data=request.data)
        if serializer_obj.is_valid()==True:
            serializer_obj.save()
            return Response(status=HTTP_201_CREATED)
        else:
            return Response(serializer_obj.errors,status=HTTP_400_BAD_REQUEST)
@api_view(['PUT','DELETE','GET'])
def modifyemployee(request,pk):
    def getemp(pk):
        emp=Employee.objects.get(empno=pk)
        return emp
    if request.method=='GET':
       emp=getemp(pk)
       serializer_obj=EmpSerializers(emp)
       return Response(serializer_obj.data,status=HTTP_200_OK)
    if request.method=='PUT':
        emp=getemp(pk)
        serializer_obj=EmpSerializers(emp,data=request.data)
        if serializer_obj.is_valid()==True:
            serializer_obj.save()
            return Response(status=HTTP_200_OK)
        else:
            return Response(serializer_obj.errors,status=HTTP_400_BAD_REQUEST)
    if request.method=='DELETE':
        emp=getemp(pk)
        emp.delete()
        return Response(status=HTTP_200_OK)
def calaculategrade(obj):
    if obj.validated_data['salary']>200000:
        grade='A'
    elif obj.validated_data['salary']>150000:
        grade='B'
    else:
        grade='C'
    obj.validated_data['grade']=grade
@api_view(['GET','POST'])
def myinsertemployee(request):
    if request.method=='GET':
        return Response(status=HTTP_200_OK)
    if request.method=='POST':
        serializer_obj=myEmpSerializers(data=request.data)
        if serializer_obj.is_valid()==True:
            calaculategrade(serializer_obj)
            eobj=serializer_obj.save()
            return Response(status=HTTP_201_CREATED)
        else:
            return Response(serializer_obj.errors,status=HTTP_400_BAD_REQUEST)  
@api_view(['GET','POST'])
def registeruser(request):
    if request.method=='POST':
        serializer_obj=UserSerializers(data=request.data)
        if  serializer_obj.is_valid()==True:
             uobj=serializer_obj.save()
             uobj.set_password(serializer_obj.validated_data['password'])
             uobj.save()
             token=Token.objects.create(user=uobj)
             return Response(status=HTTP_201_CREATED)
        else:
            return Response(serializer_obj.errors,status=HTTP_400_BAD_REQUEST)
class GetEmployee(APIView):
    def get(self,request):
        emps=Employee.objects.all()
        serializer_obj=EmpSerializers(emps,many=True)
        return Response(serializer_obj.data)
class GetGenericEmployee(ListAPIView):
    queryset=Employee.objects.all()
    serializer_class=EmpSerializers
    pagination_class=PageNumberPagination
class EmpViewSet(viewsets.ViewSet):
    def list(self,request):
        emps=Employee.objects.all()
        s_obj=EmpSerializers(emps,many=True)
        return Response(s_obj.data)
    def create(self,request):
        s_obj=EmpSerializers(data=request.data)
        if s_obj.is_valid()==True:
            s_obj.save()
        return Response(status=HTTP_201_CREATED)
    def update(self,request,pk):
        return Response('Employee is updated')
    def destroy(self,request,pk):
        emp=Employee.objects.get(empno=pk)
        emp.delete()
        return Response(status=HTTP_200_OK)
    def retrieve(self,request,pk):
          emp=Employee.objects.get(empno=pk)
          s_obj=EmpSerializers(emp)
          return Response(s_obj.data)
   

     