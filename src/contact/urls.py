from django.urls import path
from .views import MassegeCreateView

urlpatterns=[
    
    path('create_massege/',MassegeCreateView.as_view())
]