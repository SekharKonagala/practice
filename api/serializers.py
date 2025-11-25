from rest_framework import serializers
from DBApp.models import Employee,Department
from rest_framework.exceptions import ValidationError
from django.contrib.auth.models import User
class EmpSerializers(serializers.ModelSerializer):
    class Meta:
        model = Employee 
        fields = '__all__'
class myEmpSerializers(serializers.Serializer):
    empno=serializers.IntegerField()
    empname=serializers.CharField(max_length=20)
    salary=serializers.IntegerField()
    bonus=serializers.IntegerField()
    department=serializers.IntegerField()
    def create(self,validated_data):
        eno=validated_data['empno']
        ename=validated_data['empname']
        esal=validated_data['salary']
        bonus=validated_data['bonus']
        dno=validated_data['department']
        egrade=validated_data['grade']
        dobj=Department.objects.get(deptno=dno)
        eobj= Employee.objects.create(empno=eno,empname=ename,salary=esal+bonus,department=dobj)
        return eobj
    def validate(self,validated_data):
        esal=validated_data['salary']
        if esal<0:
            raise ValidationError("negative salary is not allowed")
        return validated_data
class UserSerializers(serializers.ModelSerializer):
     class Meta:
         model=User
         fields = ['username', 'email', 'password']
         extra_kwargs = {'password': {'write_only': True}}

     def create(self, validated_data):
        user = User(
            username=validated_data['username'],
            email=validated_data['email']
        )
        user.set_password(validated_data['password'])
        user.save()
        return user

         