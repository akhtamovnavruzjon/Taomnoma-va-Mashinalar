
from django.urls import path
from .views import home_page,taom_page,contact_us,ariza_page

urlpatterns = [
    path('',home_page,name='home'),
    path('taom/',taom_page,name='taom'),
    path('contact/',contact_us,name='contact'),
    path('ariza/',ariza_page,name='ariza'),
]