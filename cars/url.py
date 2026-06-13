
from django.urls import path
from .views import bosh_sahifa,car_page

urlpatterns = [
    path('',bosh_sahifa,name='hom'),
    path('mashinalar/',car_page,name='car'),
]