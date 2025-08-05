from django.shortcuts import render
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status,serializers
from .models import Amountperqty,BalanceDetails
from .serializers import (AmountperqtySerializer,
                            BalanceDetailsSerializer,
                            VerifyPaymentSerializer)
import razorpay
from django.db import transaction
from django.conf import settings
from .razorpay_client import client
from django.shortcuts import get_object_or_404

# Create your views here.
class QtyaddDetails(APIView):
    def post(self,request):
        qtydata=AmountperqtySerializer(data=request.data)

        if qtydata.is_valid():
            try:
                qtydata.save()
                return Response(qtydata.data,status=status.HTTP_201_CREATED)
            except Exception as e:
                return Response(str(e),status=status.HTTP_400_BAD_REQUEST)
        else:
            return Response(qtydata.errors,status=status.HTTP_400_BAD_REQUEST)


class QtyDetailsview(APIView):
    def get(self,request):
        queryset=Amountperqty.objects.all()
        data=AmountperqtySerializer(queryset,many=True).data

        return Response(data)



class CreatePaymentOrder(APIView):
    def post(self, request):
        serializer = BalanceDetailsSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        # Save the BalanceDetails record with provided user and amount
        balance_obj = serializer.save()

        # Now use balance_obj to initiate Razorpay order creation...
        amount = balance_obj.recharged_amount
        amount_paise = int(amount * 100)
        receipt = f"rcpt_{balance_obj.id}"

        try:
            razorpay_order = client.order.create({
                "amount": amount_paise,
                "currency": "INR",
                "receipt": receipt,
                "payment_capture": "0"
            })
        except Exception as e:
            return Response({"error": str(e)}, status=status.HTTP_400_BAD_REQUEST)

        return Response({
            "order_id": razorpay_order["id"],
            "amount": amount_paise
        }, status=status.HTTP_201_CREATED)
        
class VerifyAndCapture(APIView):
    def post(self, request):
        serializer = VerifyPaymentSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        data = serializer.validated_data

        db = get_object_or_404(BalanceDetails, user_id=data["user_id"])

        try:
            client.utility.verify_payment_signature({
                "razorpay_order_id": data["razorpay_order_id"],
                "razorpay_payment_id": data["razorpay_payment_id"],
                "razorpay_signature": data["razorpay_signature"]
            })
        except razorpay.errors.SignatureVerificationError:
            return Response({"error": "Invalid signature"}, status=status.HTTP_400_BAD_REQUEST)

        try:
            client.payment.capture(data["razorpay_payment_id"], int(db.recharged_amount * 100))
        except Exception as e:
            return Response({"error": "Capture failed: " + str(e)}, status=status.HTTP_400_BAD_REQUEST)

        with transaction.atomic():
            db.balance = (db.balance or 0) + db.recharged_amount
            db.spent = db.spent or 0
            db.save(update_fields=["balance", "spent", "expired_at"])

        return Response({"message": "Payment successful", "balance": str(db.balance)}, status=status.HTTP_200_OK)














