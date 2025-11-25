from django.db import models

# Create your models here.
class Department(models.Model):
    deptno=models.IntegerField(primary_key=True)
    deptname=models.CharField(max_length=20)
    def __str__(self):
        return self.deptname
class Employee(models.Model):
    empno=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=20)
    salary=models.IntegerField()
    department=models.ForeignKey(Department,null=True,on_delete=models.SET_NULL)
    profile_pic=models.ImageField(upload_to='images/',null=True)
    video=models.FileField(upload_to='videos/',null=True)
    grade=models.CharField(max_length=20,null=True)
    def __str__(self):
        return self.empname

# Abstract model
class Base(models.Model):
    empno=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=20)
    class Meta:
        abstract=True
class Table1(Base):
    address=models.CharField(max_length=100)
class Table2(Base):
    mobile=models.CharField(max_length=15)

# multi-table
class Base2(models.Model):
    empno=models.IntegerField(primary_key=True)
    empname=models.CharField(max_length=20)
class Table3(Base2):
    address=models.CharField(max_length=100)
class Table4(Base2):
    mobile=models.CharField(max_length=15)

class Employee_dup(Employee):
    class Meta:
        proxy=True
        ordering=['-salary']