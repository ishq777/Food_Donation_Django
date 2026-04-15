from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import auth, messages
from django.contrib.auth.decorators import login_required
from django.views import View

from .forms import RegistrationForm, UserProfileForm, UserEditForm, LoginForm
from .models import User, UserProfile
from restaurants.models import Restaurant
from ngo.models import NGO


# ---------------- REGISTER ----------------
class Register(View):

    def get(self, request):
        return render(request, 'accounts/register.html', {
            'form': RegistrationForm()
        })

    def post(self, request):
        form = RegistrationForm(request.POST)

        if not form.is_valid():
            return render(request, 'accounts/register.html', {'form': form})

        user = User.objects.create(
            first_name=form.cleaned_data['first_name'],
            last_name=form.cleaned_data['last_name'],
            email=form.cleaned_data['email'],
            username=form.cleaned_data['username'],
            role=form.cleaned_data['role'],
        )

        user.set_password(form.cleaned_data['password'])
        user.save()

        if user.role == 'restaurant':
            Restaurant.objects.create(user=user)
        else:
            NGO.objects.create(user=user)

        UserProfile.objects.create(
            user=user,
            profile_picture='default/default-user.png'
        )

        return redirect('login')


# ---------------- LOGIN ----------------
class Login(View):

    def get(self, request):
        return render(request, 'accounts/login.html', {
            'form': LoginForm()
        })

    def post(self, request):
        form = LoginForm(request.POST)

        if not form.is_valid():
            return render(request, 'accounts/login.html', {'form': form})

        user = auth.authenticate(
            username=form.cleaned_data['email'],
            password=form.cleaned_data['password']
        )

        if user is None:
            return render(request, 'accounts/login.html', {
                'form': form,
                'error': 'Invalid credentials'
            })

        auth.login(request, user)
        return redirect('dashboard')


# ---------------- LOGOUT ----------------
@login_required(login_url='login')
def logout(request):
    auth.logout(request)
    return redirect('login')


# ---------------- DASHBOARD ----------------
@login_required(login_url='login')
def dashboard(request):
    role = request.user.role.lower()

    context = {}

    if role == 'ngo':
        context['ngo'] = NGO.objects.filter(user=request.user).first()
    elif role == 'restaurant':
        context['restaurant'] = Restaurant.objects.filter(user=request.user).first()

    return render(request, 'accounts/dashboard.html', context)


# ---------------- EDIT PROFILE ----------------
@login_required(login_url='login')
def edit_profile(request):
    userprofile = get_object_or_404(UserProfile, user=request.user)

    if request.method == 'POST':
        user_form = UserEditForm(request.POST, instance=request.user)
        profile_form = UserProfileForm(request.POST, request.FILES, instance=userprofile)

        if user_form.is_valid() and profile_form.is_valid():
            user_form.save()
            profile_form.save()
            messages.success(request, 'Profile updated')
            return redirect('edit_profile')

    else:
        user_form = UserEditForm(instance=request.user)
        profile_form = UserProfileForm(instance=userprofile)

    return render(request, 'accounts/edit_profile.html', {
        'user_form': user_form,
        'profile_form': profile_form,
        'userprofile': userprofile
    })