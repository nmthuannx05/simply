from django.shortcuts import render
from django.http import HttpResponse

def home(request):
    return HttpResponse("Hello Simply Project 🚀")

# Create your views here.
