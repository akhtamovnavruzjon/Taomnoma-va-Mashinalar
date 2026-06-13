from django.shortcuts import render

def bosh_sahifa(request):
    return render(request,'mashinalar_uchun/bosh_sahifa.html')

def car_page(request):
    return render(request,'mashinalar_uchun/mashinalar.html')