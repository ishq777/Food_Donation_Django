from django.shortcuts import render, redirect, get_object_or_404
from .models import NGO
from .forms import NGOForm, NGOEditForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.http import HttpResponse
from restaurants.models import FoodPackage,PackageDescription, Restaurant
from functools import wraps



# custom made decorator
def ngo_required(view_func):
    @wraps(view_func)
    def wrapper(request, *args, **kwargs):
        if request.user.role != 'ngo':
            return HttpResponse("Unauthorized", status=403)
        return view_func(request, *args, **kwargs)
    return wrapper


@login_required(login_url='login')
@ngo_required
def ngo_home(request):

    user = request.user
    display = NGO.objects.all(user=user)
    
    context = {
        'display' : display
    }
    return render(request, 'ngo/home.html', context)


@login_required(login_url='login')
@ngo_required
def ngo_profile(request):

    ngo = NGO.objects.filter(user=request.user).first()

    if request.method == 'POST':
        form = NGOForm(request.POST, request.FILES, instance=ngo) #when u say instance u can edit with populated fields

        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect('ngo')

    else:
        form = NGOForm(instance=ngo)

    context = {'form': form}

    return render(request, 'ngo/profile.html', context)



@login_required(login_url='login')
@ngo_required
def ngo_packages(request):
    packages = FoodPackage.objects.filter(
        status='open',
        accepted_by__isnull=True,
        is_active=True
    )
    return render(request, 'ngo/packages.html', {'packages': packages})




@login_required(login_url='login')
@ngo_required
def accept_package(request, pk):
    package = get_object_or_404(FoodPackage,pk=pk)

    if package.status == 'open' and package.accepted_by is None:
        package.status = 'reserved'
        package.accepted_by = request.user.ngo
        package.save()

    return redirect('ngo_packages')



@login_required(login_url='login')
@ngo_required
def package_status(request,pk):

    package = get_object_or_404(FoodPackage,pk=pk)
    
    status = package.deliverystatus

    context = {
        'status' : status
    }

    return render(request, 'ngo/delivery.html', context ) 
