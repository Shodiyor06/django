from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.
def home_view(x):
    return HttpResponse("<h1>home</h1>")

def about_view(x):
    return HttpResponse("<h1>about</h1>")

def contact_view(x):
    return HttpResponse("<h1>contact</h1>")

def login_view(x):
    return HttpResponse("<h1>login</h1>")

def register_view(x):
    return HttpResponse("<h1>register</h1>")

def profile_view(x):    
    return HttpResponse("<h1>profile</h1>")