from rest_framework import serializers
from .models import Amountperqty,BalanceDetails,VerifyPayment

class AmountperqtySerializer(serializers.ModelSerializer):
    class Meta:
        model=Amountperqty
        fields='__all__'

class BalanceDetailsSerializer(serializers.ModelSerializer):
    class Meta:
        model=BalanceDetails
        fields='__all__'


class VerifyPaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model=VerifyPayment
        fields='__all__'


# class CreatePaymentSerializer(serializers.ModelSerializer):
#     user_id = serializers.IntegerField()
#     amount = serializers.DecimalField(max_digits=10, decimal_places=2)


