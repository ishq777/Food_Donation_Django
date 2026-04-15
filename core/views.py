from django.shortcuts import render
#from users.views import UserLoginView, UserRegistrationView




def home(request):

    return render(request, "home.html")