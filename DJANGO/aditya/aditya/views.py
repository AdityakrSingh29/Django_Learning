from django.http import HttpResponse
from django.shortcuts import render 

def home(request):
    d={"title":"django",
       "user_name":"aditya",
       "loggedin":True,
       "languages":["java","python","C++"]
       }

    return render(request,'index.html',d)