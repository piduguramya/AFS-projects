from django.urls import path
from . import views

urlpatterns = [
    path("recharge/create/", views.CreatePaymentOrder.as_view(), name="create_payment_order"),
    path("recharge/verify/", views.VerifyAndCapture.as_view(), name="verify_capture"),
]









