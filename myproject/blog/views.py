from django.shortcuts import render

from django.http import HttpResponse
# Create your views here.

def home(request):
    return HttpResponse("Welcome to the blog")

def about(reqiest):
    return HttpResponse("Welecome to the About")