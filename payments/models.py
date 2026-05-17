from django.db import models
from django.contrib.auth.models import User
from cryptography.fernet import Fernet
import base64
import os

# Generate or load encryption key
# In production, store this in environment variables!
ENCRYPTION_KEY = Fernet.generate_key()
cipher = Fernet(ENCRYPTION_KEY)


class PaymentRecord(models.Model):
    """
    Stores sensitive payment information.
    Card number is encrypted before saving.
    """
    owner = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='payments'
    )
    # Encrypted card number stored here
    encrypted_card_number = models.TextField()
    cardholder_name = models.CharField(max_length=100)
    amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def set_card_number(self, card_number):
        """Encrypt and store the card number."""
        encrypted = cipher.encrypt(card_number.encode())
        self.encrypted_card_number = encrypted.decode()

    def get_card_number(self):
        """Decrypt and return the card number."""
        decrypted = cipher.decrypt(
            self.encrypted_card_number.encode()
        )
        return decrypted.decode()

    def __str__(self):
        return f"{self.cardholder_name} - ${self.amount}"

    class Meta:
        ordering = ['-created_at']