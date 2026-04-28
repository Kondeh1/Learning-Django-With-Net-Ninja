from django.urls import path
from . import views

#Defining the list of url patterns 
urlpatterns =[
    path('', views.index)
]