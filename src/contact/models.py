from django.db import models
from django.core.validators import *
from core.models import TimeStamp
import uuid
# Create your models here.

class ContactMassege(TimeStamp):
    """ This Class For Receiving Massege """
    
    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)                       
    
    name = models.CharField(validators=[MaxLengthValidator(50),MinLengthValidator(3)],verbose_name="اسم المرسل")
    email = models.EmailField(unique=True,verbose_name="ايميل المرسل")
    subject = models.CharField(validators=[MaxLengthValidator(50),MinLengthValidator(3)],verbose_name="عنوان الرساله")
    massege = models.TextField(verbose_name="محتوى الرساله",max_length=300)
    
    is_read = models.BooleanField(default=False, verbose_name='هل قرءت')
    
    def __str__(self):
        return self.name
   
    class Meta:
        ordering=["-created_at"]
        verbose_name='رساله'