from rest_framework import serializers
from .models import NGO
from restaurants.models import FoodPackage, PackageDescription


class NGOSerializer(serializers.ModelSerializer):

    class Meta:
        model = NGO
        fields = "__all__"
        read_only_fields = ['user']


class NGOFoodPackageSerializer(serializers.ModelSerializer):

    class Meta:
        model = FoodPackage
        fields = ['accepted_by']


class NGOPackageDescriptionSerializer(serializers.ModelSerializer):

    class Meta:
        model = PackageDescription
        fields = "__all__"
        read_only_fields = fields