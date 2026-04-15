from rest_framework import serializers
from .models import Restaurant, FoodPackage, PackageDescription, FoodType, MenuItem


class RestaurantProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = Restaurant
        read_only_fields = ['user' , 'slug']


class RestaurantProfileModifySerializer(serializers.ModelSerializer):

    class Meta:
        model = Restaurant
        read_only_fields = ['user' , 'slug', 'restaurant_city']


class FoodPackageSerializer(serializers.ModelSerializer):

    class Meta:
        model = FoodPackage
        read_only_fields = ['restaurant']



class PackageDescriptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = PackageDescription
        read_only_fields = ['package']



class MenuSerializer(serializers.ModelSerializer):

    class Meta:
        model = MenuItem
        fields = "__all__"


class FoodTypeSerializer(serializers.ModelSerializer):

    class Meta:
        model = FoodType
        read_only_fields = "__all__"