from django.shortcuts import render

from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from django.utils import timezone
from .models import Transaction
from .serializers import TransactionSerializer
import threading, time

# ✅ Health check endpoint
@api_view(['GET'])
def health_check(request):
    return Response({"status": "HEALTHY", "current_time": timezone.now()})

# ✅ Background function to simulate processing delay
def process_transaction(transaction_id):
    time.sleep(30)
    Transaction.objects.filter(transaction_id=transaction_id).update(
        status='PROCESSED', processed_at=timezone.now()
    )

# ✅ Webhook endpoint
@api_view(['POST'])
def transaction_webhook(request):
    serializer = TransactionSerializer(data=request.data)
    if serializer.is_valid():
        txn_id = serializer.validated_data['transaction_id']

        # Get or create ensures idempotency (no duplicates)
        transaction, created = Transaction.objects.get_or_create(
            transaction_id=txn_id,
            defaults=serializer.validated_data
        )

        if created:
            threading.Thread(target=process_transaction, args=(txn_id,)).start()

        return Response({"message": "Accepted"}, status=status.HTTP_202_ACCEPTED)

    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

# ✅ Transaction status endpoint
@api_view(['GET'])
def get_transaction(request, transaction_id):
    transaction = Transaction.objects.filter(transaction_id=transaction_id).first()
    if transaction:
        return Response(TransactionSerializer(transaction).data)
    return Response({"error": "Transaction not found"}, status=status.HTTP_404_NOT_FOUND)

