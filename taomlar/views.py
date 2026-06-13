

from django.shortcuts import render,redirect
from .models import Taom, Contact_us,Ariza

def home_page(request):
    return render(request,'taomlar_uchun/home.html')

def taom_page(request):
    taoms=Taom.objects.all()
    return render(request,'taomlar_uchun/taom.html',context={ "taoms" : taoms })

def contact_us(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        user_text=request.POST.get('user_text')

        Contact_us.objects.create(
            full_name=name,
            email=email,
            message=user_text
        )
        return redirect('home')

    return render(request,'user_uchun/user_qoshish.html')

def ariza_page(request):
    if request.method=='POST':
        ism=request.POST.get('ism')
        familya=request.POST.get('familya')
        email=request.POST.get('email')
        telefon=request.POST.get('telefon')
        kompaniya=request.POST.get('kompaniya')
        lavozim=request.POST.get('lavozim')
        bio=request.POST.get('bio')
        image=request.FILES.get('image')
        mavzu=request.POST.get('mavzusi')
        kategoriya=request.POST.get('kategoriya')
        tinlovchi_d=request.POST.get('tinglovchi_darajasi')
        annotatsiya=request.POST.get('annotatsiya')
        file=request.FILES.get('file')
        uskunalar=", ".join(request.POST.getlist('uskunalar'))
        format=request.POST.get('format')

        Ariza.objects.create(
            ism=ism,
            familya=familya,
            email=email,
            telefon=telefon,
            kompaniya=kompaniya,
            lavozim=lavozim,
            bio=bio,
            photo_save=image,
            maruza_mavzusi=mavzu,
            kategoriya=kategoriya,
            tinglovchi_darajasi=tinlovchi_d,
            annotatsiya=annotatsiya,
            file=file,
            uskunalar=uskunalar,
            ishtirok_formati=format
        )
        return redirect('home')
    return render(request,'user_uchun/anketa.html')
