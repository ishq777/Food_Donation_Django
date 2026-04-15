from .models import Restaurant, FoodPackage, PackageDescription
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import RestaurantProfileForm, FoodPackageForm, PackageFormSet
from django.http import HttpResponse



# custom made decorator
def restaurant_required(view_func):
    def wrapper(request, *args, **kwargs):
        if request.user.role != 'restaurant':
            return HttpResponse("Unauthorized", status=403)
        return view_func(request, *args, **kwargs)
    return wrapper

# display everything about the restaurant
@login_required(login_url='login')
@restaurant_required
def restaurant(request):

    user = request.user
    if not user:
        messages.error(request, 'Invalid User')

    display = Restaurant.objects.all()
    context = {
        'display' : display
    }
    return render(request, 'restaurants/home.html', context)


# fill the restaurant profile
@login_required(login_url='login')
@restaurant_required
def restaurant_profile(request):

    restaurant = Restaurant.objects.filter(user=request.user).first()

    if request.method == 'POST':
        form = RestaurantProfileForm(request.POST, request.FILES, instance=restaurant) #when u say instance u can edit with populated fields

        if form.is_valid():
            obj = form.save(commit=False)
            obj.user = request.user
            obj.save()
            return redirect('restaurant')

    else:
        form = RestaurantProfileForm(instance=restaurant)

    context = {'form': form}

    return render(request, 'restaurants/profile.html', context)


# for creating the package
@login_required(login_url='login')
@restaurant_required
def package_create(request):

    restaurant = Restaurant.objects.filter(user=request.user).first()

    if request.method == 'POST':
        food_package_form = FoodPackageForm(request.POST)
        package_info_form = PackageFormSet(request.POST)
        
        if food_package_form.is_valid() and package_info_form.is_valid():

            food_package = food_package_form.save(commit=False)
            food_package.restaurant = restaurant
            food_package.save()

            package_info_form.instance = food_package
            package_info_form.save()

            return redirect('view_food_packages')

    else:
        food_package_form = FoodPackageForm()
        package_info_form = PackageFormSet()

    
    context = {
        'food_package_form' : food_package_form,
        'package_info_form' : package_info_form,
    }

    return render(request, 'restaurants/create/package.html', context)


# display details of the package and contents
@login_required(login_url='login')
@restaurant_required
def package_details(request, pk):

    restaurant = Restaurant.objects.filter(user=request.user, is_active=True).first()
    package = FoodPackage.objects.filter(id=pk, restaurant=restaurant).first()
    details = PackageDescription.objects.filter(package=package, is_active=True)

    total_items = 0
    total_weight = 0

    for d in details:
        count = d.package_items.count()   # 🔥 correct
        total_items += count
        total_weight += float(d.package_weight)  # sum weights

    context = {
        'package_items': total_items,
        'package_weight': total_weight,
        'package': package,
        'details': details,
    }

    return render(request, 'restaurants/package_details.html', context)



# full menu display depending on the type
@login_required(login_url='login')
@restaurant_required
def menu_details(request):

    restaurant = Restaurant.objects.filter(user=request.user)
    
    food_type = request.GET.get('type')

    if food_type:
        menu = menu.filter(type=food_type)

    context = {
        'menu':menu,
        'food_type' : food_type,
    }

    return render(request, 'restaurants/menu.html', context)



# this is for the package status
@login_required(login_url='login')
@restaurant_required
def package_status(request):

    restaurant = Restaurant.objects.filter(user=request.user)

    accepted_by = request.GET.get('accepted_by')

    status = request.GET.get('status')

    if accepted_by and status:
        package = package.filter(status=status)
    else:
        return ({'Error!'})
    
    context = {
        'accepted_by': accepted_by,
        'status' : status,
    }

    return render(request, 'restaurants/package/status.html', context)
    




