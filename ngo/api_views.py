from rest_framework.response import Response
from django.shortcuts import get_object_or_404
from rest_framework.views import APIView
from rest_framework import status
from .serializers import NGOSerializer
from rest_framework.permissions import IsAuthenticated
from .models import NGO
from restaurants.models import FoodPackage
from rest_framework.pagination import PageNumberPagination
from django.http import Http404


class MyPagination(PageNumberPagination):
    page_size = 2


# ---------------- NGO PROFILE ---------------- #

class NGOProfileView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        ngo = NGO.objects.get(user=request.user)
        serializer = NGOSerializer(ngo)
        return Response(serializer.data, status=status.HTTP_200_OK)


class NGOProfileCreate(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request):
        serializer = NGOSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save(user=request.user)
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class NGOProfileModify(APIView):

    permission_classes = [IsAuthenticated]

    def get_object(self, pk):
        try:
            return NGO.objects.get(pk=pk)
        except NGO.DoesNotExist:
            raise Http404

    def patch(self, request, pk):
        ngo = self.get_object(pk)
        serializer = NGOSerializer(ngo, data=request.data, partial=True)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_200_OK)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


# ---------------- PACKAGE ---------------- #

class NGOPackageView(APIView):

    permission_classes = [IsAuthenticated]

    def get(self, request):
        packages = FoodPackage.objects.filter(
            status='open',
            accepted_by__isnull=True,
            is_active=True
        )
        from restaurants.serializers import FoodPackageSerializer
        serializer = FoodPackageSerializer(packages, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class NGOPackageAccept(APIView):

    permission_classes = [IsAuthenticated]

    def post(self, request, pk):
        package = get_object_or_404(FoodPackage, pk=pk)

        if package.status != 'open' or package.accepted_by is not None:
            return Response(
                {"error": "Package already accepted"},
                status=status.HTTP_400_BAD_REQUEST
            )

        package.status = 'reserved'
        package.accepted_by = request.user.ngo
        package.save()

        return Response(
            {"message": "Package accepted successfully"},
            status=status.HTTP_200_OK
        )