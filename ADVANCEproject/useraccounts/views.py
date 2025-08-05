from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import Useraccounts
from .serializers import UseraccountsSerializer

# Create your views here.
class AddUserView(APIView):
    def post(self,request):
        dataserializer=UseraccountsSerializer(data=request.data)

        if dataserializer.is_valid():
            try:
                dataserializer.save()
                return Response(dataserializer.data,status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response(str(e),status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(dataserializer.errors,status=status.HTTP_400_BAD_REQUEST)

class ViewUsers(APIView):
    def get(self,request):
        queryset=Useraccounts.objects.all()
        data=UseraccountsSerializer(queryset,many=True).data

        return Response(data)




 

