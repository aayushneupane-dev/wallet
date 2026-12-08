from django.db import models

class AccountBalance(models.Model):
    account_id = models.CharField(max_length=100, unique=True)
    balance = models.CharField(max_length=100, default='0.00')
    
    