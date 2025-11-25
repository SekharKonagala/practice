from django.urls import path 
from .import views
from rest_framework.authtoken.views import obtain_auth_token
from rest_framework.routers import DefaultRouter
from .views import EmpViewSet
router=DefaultRouter()
router.register('employee',EmpViewSet,basename='employee')
urlpatterns=[
    path('registerapi/',views.registeruser),
    path('loginapi/',obtain_auth_token),
    path('getemployeesapi/',views.getemployees),
    path('modifyapi/<int:pk>/',views.modifyemployee),
    path('insertemployeeapi/',views.myinsertemployee),
    path('getemployeeapi/',views.GetGenericEmployee.as_view()),
    path('getclassapi/',views.GetGenericEmployee.as_view()),
]

urlpatterns=urlpatterns+router.urls