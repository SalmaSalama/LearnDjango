from django.http import HttpResponse
from django.shortcuts import render

# Create your views here.

def test(request):
    return render(request,'index1.html')

def article(request, numero):
    return render(request,f'article_{numero}.html')


