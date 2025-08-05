from rest_framework import serializers
from .models import Useraccounts

class UseraccountsSerializer(serializers.ModelSerializer):
    class Meta:
        model=Useraccounts
        fields='__all__'

