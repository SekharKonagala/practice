from rest_framework import serializers
from DBApp.models import Employee
class EmpSerializers(serializers.ModelSerializer):    
    class Meta:
        model=Employee
        fields='__all__'