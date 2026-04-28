from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name="home"),
    path('contact/', views.contact_view, name="contact"),
    path('new/', views.view, name="new"),
    path('contact/success', views.contact_success_view, name="contact-success")
]