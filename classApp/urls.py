from django.urls import path
from .import views
urlpatterns=[
    path('addition/',views.FirstView.as_view()),
    path('multi/',views.SecondView.as_view()),
    path('insert/',views.InsertView.as_view()),
    path('sub/',views.SubView.as_view()),
    path('select/',views.SelectView.as_view()),
    path('update/<int:pk>/',views.ModifyView.as_view()),
]