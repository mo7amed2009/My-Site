from django.db import models
from core.models import TimeStamp
from django.core.validators import MaxValueValidator , MinValueValidator
import uuid
# Create your models here.

class Projects(TimeStamp):
    """  This Class For Projects """
    
    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)                       
    
    title = models.CharField(validators=[MaxValueValidator(50),MinValueValidator(5)], verbose_name='أسم المشروع')
    description = models.TextField(validators=[MaxValueValidator(250),MinValueValidator(10)],verbose_name='وصف المشروع')
    technologies = models.CharField(max_length=500, verbose_name="التقنيات المستخدمة", null=True, blank=True)
    
    image = models.ImageField(upload_to='photos/%y/%m/%d', null=True, blank=True)
    
    slug = models.SlugField(validators=[MaxValueValidator(50),MinValueValidator(5)],verbose_name='عنوان البحث',unique=True)
    
    live = models.URLField(verbose_name='مسار موقع المشروع', null=True, blank=True)
    GithibUrl = models.URLField(null=True, blank=True)
    
    is_active = models.BooleanField(default=True) 
    
    def __str__(self):
        return self.title
    
    class Meta:
        ordering=["-created_at"]
        verbose_name='مشروع'