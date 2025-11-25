from django.urls import path
from . import views

urlpatterns=[
    path('addition/',views.addition),
    path('mtable/',views.generatetable),
    path('user/',views.Employee1)
]