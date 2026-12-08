
from rest_framework import serializers
from .models import AccountBalance


# GENERAL ACCOUNT SERIALIZER
class AccountBalanceSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountBalance
        fields = '__all__'


# GET ACCOUNT BALANCE SERIALIZER
class AccountBalanceGetSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountBalance
        fields = ['account_id', 'balance']


# CREATE ACCOUNT SERIALIZER
class AccountBalanceCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountBalance
        fields = ['account_id', 'balance']

    def validate_account_id(self, value):
        if not value or not value.strip():
            raise serializers.ValidationError(
                "Account ID cannot be empty."
            )

        if len(value) > 100:
            raise serializers.ValidationError(
                "Account ID cannot exceed 100 characters."
            )

        if AccountBalance.objects.filter(account_id=value).exists():
            raise serializers.ValidationError(
                "This account ID already exists."
            )

        return value

    def validate_balance(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Balance cannot be negative."
            )

        return value


# UPDATE ACCOUNT BALANCE SERIALIZER
class AccountBalanceUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountBalance
        fields = ['balance']

    def validate_balance(self, value):
        if value < 0:
            raise serializers.ValidationError(
                "Balance cannot be negative."
            )

        return value


# DELETE ACCOUNT SERIALIZER
class AccountBalanceDeleteSerializer(serializers.ModelSerializer):
    class Meta:
        model = AccountBalance
        fields = ['account_id']
    