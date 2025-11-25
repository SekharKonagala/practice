from django.contrib import admin
from .models import Employee,Department,Employee_dup
# Register your models here.
class EmployeeAdmin(admin.ModelAdmin):
    list_display=['empno','empname','salary','department','grade']
    list_editable=['empname']
    list_filter=['salary','department']
    def grade(self,obj):
        if obj.salary>200000:
            return 'High'
        elif obj.salary>150000:
            return 'Medium'
        else:
            return 'Low'
admin.site.register(Employee,EmployeeAdmin)
admin.site.register(Employee_dup,EmployeeAdmin)
admin.site.register(Department)
