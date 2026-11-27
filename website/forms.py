from django import forms
from .models import *


class inputform(forms.ModelForm):
    # name = models.CharField(max_length=200)
    # email = models.EmailField()
    # subject = models.CharField(max_length=254)
    # message = models.TextField()
    

    class Meta:
        model = Mails_contact 
        fields =  '__all__' 