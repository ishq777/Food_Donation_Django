from django.forms import forms
from .models import NGO

class NGOForm(forms.ModelForm):
    
    class Meta:
        model = NGO
        exclude = ['user']


class NGOEditForm(forms.ModelForm):
    
    class Meta:
        model = NGO
        exclude = ['user', 'ngo_name','ngo_city', 'ngo_address1', 'ngo_address2', 'location']
