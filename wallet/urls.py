
from django.urls import path

from .views import (
    get_account_balance,
    update_account_balance,
    create_account_balance,
    delete_account_balance
)

urlpatterns = [
    path('account/<str:account_id>/', get_account_balance, name='get_account_balance'),
    path('account/update/<str:account_id>/', update_account_balance, name='update_account_balance'),
    path('account/create/', create_account_balance, name='create_account_balance'),
    path('account/delete/<str:account_id>/', delete_account_balance, name='delete_account_balance'),
]
