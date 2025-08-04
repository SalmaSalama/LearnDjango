from datetime import datetime

from django.http import HttpResponse
from django.shortcuts import render


def vue_de_test(request):
    date = datetime.today()
    print(date)
    print(type(date))
    return render(request,"index.html", context={"prenom": "Salma"})