from django.contrib import admin
from .models import *
# Register your models here.

@admin.register(Projects)
class ProjectsAdmin(admin.ModelAdmin):
    
    list_display=('title', 'is_active' , 'created_at' , 'updated_at')
    
    list_display_links=['title']
    
    list_editable=['is_active']
    
    list_filter=('is_active', 'created_at')
    
    search_fields = ['title']