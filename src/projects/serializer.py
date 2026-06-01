from rest_framework import serializers
from .models import Projects


class ProjectSerializer(serializers.ModelSerializer):
    """ This Class For Seialize Data From Projects Model """
    
    class Meta:
        model = Projects 
        fields = '__all__'
        
        