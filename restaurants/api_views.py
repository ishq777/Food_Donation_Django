from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import status, viewsets
from .serializers import PackageDescriptionSerializer,FoodPackageSerializer,RestaurantProfileSerializer, RestaurantProfileModifySerializer, MenuSerializer, FoodTypeSerializer
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from .models import Restaurant, FoodPackage, PackageDescription, FoodType, MenuItem
from rest_framework.pagination import PageNumberPagination
from rest_framework.filters import SearchFilter, OrderingFilter


class MyPagination(PageNumberPagination):
    page_size = 2



class RestaurantProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):

        restaurant = Restaurant.objects.all()
        serializer = RestaurantProfileSerializer(restaurant, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    


class RestaurantProfileCreate(APIView):

    permission_classes = [IsAuthenticated]
    
    def post(self, request):

        serializer = RestaurantProfileSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        


class RestaurantProfileModify(APIView):

    permission_classes = [IsAuthenticated]

    def get_object(self,pk):

        try:
            return Restaurant.objects.get(pk=pk)
        except Restaurant.DoesNotExist:
            return Response(status=status.HTTP_404_NOT_FOUND)


    def patch(self, request,pk):
        restaurant = self.get_object(pk=pk)
        serializer = RestaurantProfileModifySerializer(restaurant, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_202_ACCEPTED)
        else:
            return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        


class MenuViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = MenuItem.objects.all()
    serializer_class = MenuSerializer
    pagination_class = MyPagination
    filter_backends = [SearchFilter, OrderingFilter]
    search_fields = ['name']
    ordering_fields = ['id']



class FoodPackageView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self,request):
        package = FoodPackage.objects.all()
        serializer = FoodPackageSerializer(package, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class FoodPackageCreate(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = FoodPackageSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        else:
            return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
        



class PackageDescriptionViewSet(viewsets.ModelViewSet):
    permission_classes = [IsAuthenticated]

    queryset = PackageDescription.objects.all()
    serializer_class = PackageDescriptionSerializer
    