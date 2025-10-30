from django.urls import path
from . import views

urlpatterns = [
    path('', views.health_check),  # Health check
    path('v1/webhooks/transactions', views.transaction_webhook),  # Webhook
    path('v1/transactions/<str:transaction_id>', views.get_transaction),  # Query
]
