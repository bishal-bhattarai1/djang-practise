from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.

def home(request,post_id):
    return HttpResponse(f"Show Blog post {post_id}")

def user_profile(request,user_name):
    return HttpResponse(f"Profile of user is: {user_name}")

def article_by_year(request,year):
    return HttpResponse(f"Year is {year}")

def article_details(request,year,month):
    return HttpResponse(f"<h1> Articls of {year} - {month}</h1>")

def day_details(request,**kwargs):
    return HttpResponse(f"<h1> Day is {kwargs} </h1>")
