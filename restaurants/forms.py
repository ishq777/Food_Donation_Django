from django import forms
from .models import Restaurant, FoodPackage, PackageDescription
from django.forms import inlineformset_factory


#use the concept of inheritance
class BaseForm(forms.ModelForm):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


# ---------- RESTAURANT ----------
class RestaurantProfileForm(BaseForm):
    class Meta:
        model = Restaurant
        exclude = ['user']  


# ---------- FOOD PACKAGE ----------
class FoodPackageForm(BaseForm):
    class Meta:
        model = FoodPackage
        exclude = ['restaurant']


# ---------- PACKAGE DESCRIPTION ----------
class PackageDescriptionForm(BaseForm):
    class Meta:
        model = PackageDescription
        exclude = ['package']


# ---------- FORMSET ----------
PackageFormSet = inlineformset_factory(
    FoodPackage,
    PackageDescription,
    form=PackageDescriptionForm,
    extra=1,
    can_delete=True
)