from rest_framework import serializers
from .models import Transaction

# Used for webhook POST payload validation
class WebhookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = ['transaction_id', 'source_account', 'destination_account', 'amount', 'currency']

# Used for fetching transaction details
class TransactionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Transaction
        fields = '__all__'
