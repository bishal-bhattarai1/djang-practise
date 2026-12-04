from django.urls import path
from . import views

urlpatterns = [
    path("home/",views.home_details,name="home_details")
]