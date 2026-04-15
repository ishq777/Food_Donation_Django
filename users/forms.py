from django import forms
from .models import User, UserProfile


class RegistrationForm(forms.ModelForm):

    email = forms.EmailField(widget=forms.EmailInput(attrs={

        'class': 'form-control',
        'placeholder': 'email@.com',

    }))

    username = forms.CharField(max_length=25, widget=forms.TextInput(attrs={

        'class': 'form-control',
        'placeholder': 'Username',
    }))

    role = forms.ChoiceWidget(max_length=15, widget=forms.TextInput(attrs={

        'class': 'form-control',
        'placeholder': 'Select Role',
    }))


    first_name = forms.CharField(max_length=25, widget=forms.TextInput(attrs={

        'class': 'form-control',
        'placeholder': 'First Name',
    }))
     
    last_name = forms.CharField(max_length=25, widget=forms.TextInput(attrs={

        'class': 'form-control',
        'placeholder': 'Last Name',
    }))


    password = forms.CharField(widget=forms.PasswordInput(attrs={

        'class': 'form-control',
        'placeholder': 'Enter Password'
    }))

    confirm_password = forms.CharField(widget=forms.PasswordInput(attrs={

        'class': 'form-control',
        'placeholder': 'Confirm Password'
    }))

    




class LoginForm(forms.ModelForm):
    email = forms.EmailField(max_length=15, widget=forms.TextInput(attrs={

        'class': 'form-control',
        'placeholder':'enter the username',
    }))

    password = forms.PasswordInput(max_length=15, widget=forms.PasswordInput(attrs={

        'class': 'form-control',
        'placeholder':'enter password',
    }))

    class Meta:
        model = User
        fields = ('first_name', 'last_name', 'email', 'username','role' ,'password')


    def clean(self):
        cleaned_data = super(RegistrationForm,self).clean()
        password = cleaned_data.get('password')
        confirm_password = cleaned_data.get('confirm_password')

        if password != confirm_password:
            raise forms.ValidationError("password mismatch")
        


#instead of defining the form-control each time write a func for it 
    # def __init__(self, *args,**kwargs):
    #     super(RegistrationForm, self).__init__(*args, **kwargs)
    #     for field in self.fields:
    #         self.fields[field].widget.attrs['class'] = 'form-control'



class UserEditForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ('first_name', 'email', 'username','role')

    #instead of defining the form-control each time write a func for it 
    def __init__(self, *args,**kwargs):
        super(UserEditForm, self).__init__(*args, **kwargs)
        for field in self.fields:
            self.fields[field].widget.attrs['class'] = 'form-control'



class UserProfileForm(forms.ModelForm):

    profile_picture = forms.ImageField(required=False, error_messages={'invalid':("images files only")}, widget=forms.FileInput)

    class Meta:
        model = UserProfile
        fields = ('address_line_1', 'address_line_2','city','state', 'country', 'profile_picture')

    def __init__(self, *args,**kwargs):
            super(UserProfileForm, self).__init__(*args, **kwargs)
            for field in self.fields:
             self.fields[field].widget.attrs['class'] = 'form-control'

