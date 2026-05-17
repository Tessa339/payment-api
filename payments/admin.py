from django.contrib import admin
from .models import PaymentRecord


@admin.register(PaymentRecord)
class PaymentRecordAdmin(admin.ModelAdmin):
    list_display = [
        'cardholder_name',
        'amount',
        'owner',
        'created_at'
    ]
    list_filter = ['created_at']
    search_fields = ['cardholder_name']
    # Hide encrypted card number from admin view
    exclude = ['encrypted_card_number']