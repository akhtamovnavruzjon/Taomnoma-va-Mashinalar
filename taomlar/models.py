from django.db import models

class Taom(models.Model):
    name=models.CharField(max_length=50,verbose_name='Taom nomi ')
    price=models.IntegerField(null=False,verbose_name='Narxi')
    url=models.URLField()

    class Meta:
        verbose_name='Taomlar'

    def __str__(self):
        return self.name

class Contact_us(models.Model):
    full_name=models.CharField()
    email=models.EmailField()
    message=models.TextField()

    class Meta:
        verbose_name = "Aloqa"
        verbose_name_plural = "Aloqalar"

    def __str__(self):
        return self.full_name

class Ariza(models.Model):
    ism=models.CharField()
    familya=models.CharField()
    email=models.EmailField()
    telefon=models.CharField()
    kompaniya=models.CharField()
    lavozim=models.CharField(max_length=150)
    bio=models.TextField()
    photo_save=models.ImageField(upload_to='photo_save/')
    maruza_mavzusi=models.CharField()
    kategoriya=models.CharField()
    tinglovchi_darajasi=models.CharField()
    annotatsiya=models.TextField()
    file=models.FileField(upload_to='mavzufayli/')
    uskunalar=models.CharField()
    ishtirok_formati=models.CharField()

    class Meta:
        verbose_name = "Ma'ruza"
        verbose_name_plural = "Ma'ruzalar"

    def __str__(self):
        return self.ism


