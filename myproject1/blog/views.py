from django.shortcuts import render
from django.http import HttpResponse
# Create your views here.

def home(request):
    return HttpResponse("This is 2nd Project")

def mail(request):
    return HttpResponse ("Please do email")