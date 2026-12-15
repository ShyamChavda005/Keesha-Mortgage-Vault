from django.shortcuts import render
from .models import services


def home(request) :
    service_data = services.objects.all()
    return render(request, 'home.html', {'services': service_data})


def about(request):
    return render(request, 'about.html')


def mortgage(request):
    service_data = services.objects.all()
    return render(request, 'mortgage.html', {'services': service_data})


def contact(request):
    service_data = services.objects.all()
    return render(request, 'contact.html', {'services': service_data})
