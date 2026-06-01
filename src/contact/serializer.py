from rest_framework import serializers
from .models import ContactMassege

class ContactMassegeSerializer(serializers.ModelSerializer):
    """ This Class For Seialize Data From ContactMassege Model """
     
    class Meta:
        model= ContactMassege
        fields= ['name', 'email', 'subject', 'massege']