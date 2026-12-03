from django.shortcuts import render

from datetime import datetime

# Create your views here.

class User:
    def __init__(self,name,age):
        self.name = name
        self.age = age

def home(request):
    context = {
        "name": "Bishal Bhattarai",
        "age": 26,
        "skills" : ["Python","Java","Javascript"],
        "user": User("Ram",34),
        "blog" : {
            "title": "Django Tempalte info",
            "content" : "<b> This is Bold </b>",
            "created_at" : datetime(2025,8,5,10,30)
        },
        "empty_value": None
    }

    # if the context is in array then use {context} 



    return render(request, 'blog/index.html', context) 
        
        


