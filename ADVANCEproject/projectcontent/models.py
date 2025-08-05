from django.db import models
from useraccounts.models import Useraccounts

# Create your models here.
class Amountperqty(models.Model):
    qty=models.DecimalField(max_digits=10,decimal_places=2)
    price=models.DecimalField(max_digits=10,decimal_places=2)

    def __str__(self):
        return f'{self.price} per {self.qty}'  

class BalanceDetails(models.Model):
    user=models.ForeignKey(Useraccounts,on_delete=models.CASCADE)
    recharge_date=models.DateTimeField(auto_now_add=True)
    expired_at=models.DateTimeField(blank=True,null=True)
    recharged_amount=models.DecimalField(max_digits=10,decimal_places=2)
    spent=models.DecimalField(max_digits=10,decimal_places=2,blank=True,null=True)
    balance=models.DecimalField(max_digits=10,decimal_places=2,blank=True,null=True)

    def __str__(self):
        return self.user.user_name


class VerifyPayment(models.Model):
    reacharge = models.ForeignKey(BalanceDetails,on_delete=models.CASCADE)
    razorpay_order_id = models.CharField()
    razorpay_payment_id = models.CharField()
    razorpay_signature = models.CharField()

    def __str__(self):
        return f"{self.reacharge.user.user_name} got razor pay order id {self.razorpay_order_id}"




