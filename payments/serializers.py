from rest_framework import serializers
from .models import PaymentRecord


class PaymentRecordSerializer(serializers.ModelSerializer):
    # Accept card number as input but don't store it directly
    card_number = serializers.CharField(
        write_only=True,
        max_length=19
    )
    owner_username = serializers.ReadOnlyField(source='owner.username')

    class Meta:
        model = PaymentRecord
        fields = [
            'id',
            'owner',
            'owner_username',
            'card_number',
            'cardholder_name',
            'amount',
            'created_at',
        ]
        read_only_fields = ['owner', 'created_at', 'encrypted_card_number']

    def create(self, validated_data):
        # Extract card number and encrypt it
        card_number = validated_data.pop('card_number')
        payment = PaymentRecord(**validated_data)
        payment.set_card_number(card_number)
        payment.save()
        return payment