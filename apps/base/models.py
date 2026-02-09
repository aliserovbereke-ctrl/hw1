from django.db import models

# Create your models here.
class CompanyInfo(models.Model):
    name = models.CharField(max_length=50,verbose_name="Имя")
    about = models.TextField(verbose_name="Описание")
    logo = models.CharField(max_length=50,verbose_name="Логотип")
    address = models.CharField(max_length=100,verbose_name="Адрес")
    email = models.CharField(max_length=50,verbose_name="email")
    phone = models.CharField(max_length=50,verbose_name="Номер телефона")
    working_hours = models.DateTimeField(verbose_name="Время работы")
    
    class Meta:
        verbose_name = "Информацию"
        verbose_name_plural = "Информации"

    