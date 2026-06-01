from django.db import models
import datetime
# Create your models here.

class TimeStamp(models.Model):
    """ This to The Time Of Inhertant Classes"""
    
    created_at = models.DateTimeField(default=datetime.datetime.now(), verbose_name='تاريخ الانشاء')
    updated_at = models.DateTimeField(null=True, blank=True, verbose_name='تاريخ التحديث')
    
    class Meta:
        abstract= True