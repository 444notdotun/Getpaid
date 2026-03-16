from django.conf import settings
from django.db import models

from wallet.utility import generate_reference_id


class Wallet(models.Model):
    CURRENCY_CHOICES = (
    ('NGN', 'naira'),
    ('USD', 'dollar'),
    ('EUR', 'euro'),
    )

    WALLET_STATUS=(
    ('ACTIVE', 'active'),
    ('INACTIVE', 'inactive'),
    ('SUSPENDED', 'suspended'),
    ('CLOSED', 'closed'),
    ('FROZEN', 'frozen'),
    )
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.PROTECT,related_name='wallet')
    wallet_number = models.CharField(max_length=10, unique=True)
    account_number = models.CharField(max_length=10, unique=True ,default=generate_reference_id())
    balance= models.DecimalField(max_digits=10, decimal_places=2,default=0.00)
    currency = models.CharField(max_length=3, default='NGN',choices=CURRENCY_CHOICES)
    status = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)





class Transaction(models.Model):
    TRANSACTION_TYPES = (
        ('DEBIT', 'DEBIT'),
        ('CREDIT', 'CREDIT'),
    )

    STATUS_CHOICES = (
        ('SUCCESSFUL', 'successful'),
        ('FAILED', 'failed'),
        ('PENDING', 'pending'),
    )




    reference = models.CharField(max_length=20, default=generate_reference_id())
    transaction_type = models.CharField(max_length=6, choices=TRANSACTION_TYPES)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    sender = models.ForeignKey(Wallet, on_delete=models.PROTECT,related_name='sender')
    receiver = models.CharField(max_length=20, default=generate_reference_id())
    status=models.CharField(max_length=10, choices=STATUS_CHOICES)
    description = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    idempotency=models.UUIDField(null=True,blank=True,editable=False,unique=True)



class Ledger(models.Model):
    TRANSACTION_TYPES = (
        ('DEBIT', 'DEBIT'),
        ('CREDIT', 'CREDIT'),
    )

    transaction=models.ForeignKey(Transaction, on_delete=models.PROTECT,related_name='ledger')
    amount =models.DecimalField(max_digits=10, decimal_places=2)
    balance_after = models.DecimalField(max_digits=10, decimal_places=2)
    wallet = models.ForeignKey(Wallet, on_delete=models.PROTECT)
    entry_type = models.CharField(max_length=6, choices=TRANSACTION_TYPES)
    created_at = models.DateTimeField(auto_now_add=True)




# Create your models here.
