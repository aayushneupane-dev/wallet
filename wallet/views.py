from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import AccountBalance
from .serializers import AccountBalanceSerializer


@api_view(['GET'])
def get_account_balance(request, account_id):
    try:
        account_balance = AccountBalance.objects.get(account_id=account_id)
    except AccountBalance.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    serializer = AccountBalanceSerializer(account_balance)
    return Response(serializer.data)


@api_view(['PUT'])
def update_account_balance(request, account_id):
    try:
        account_balance = AccountBalance.objects.get(account_id=account_id)
    except AccountBalance.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    serializer = AccountBalanceSerializer(account_balance, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

def create_account_balance(request):
    if request.method == 'POST':
        serializer = AccountBalanceSerializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
    
def delete_account_balance(request, account_id):
    try:
        account_balance = AccountBalance.objects.get(account_id=account_id)
    except AccountBalance.DoesNotExist:
        return Response(status=status.HTTP_404_NOT_FOUND)

    account_balance.delete()
    return Response(status=status.HTTP_204_NO_CONTENT)


    
            
            