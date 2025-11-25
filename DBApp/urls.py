from django.urls import path
from .import views
urlpatterns=[
    path('login/',views.loginpage,name='loginurl'),
    path('logout/',views.logoutpage,name='logouturl'),
    path('register/',views.registeruser,name='registerurl'),
    path('',views.dbprocessing),
    path('insert/',views.insertemployee,name='inserturl'),
    path('select/<int:pno>/',views.selectemployee,name='selecturl'),
    path('update/<int:eno>/',views.updatemployee,name='updateurl'),
    path('delete/<int:eno>/',views.deleteemployee,name='deleteurl'),
]