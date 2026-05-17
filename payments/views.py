from rest_framework import viewsets, status
from rest_framework.permissions import IsAuthenticated, IsAdminUser
from rest_framework.response import Response
from rest_framework.decorators import action
from django.contrib.auth import authenticate
from django_ratelimit.decorators import ratelimit
from django.utils.decorators import method_decorator
import logging

from .models import PaymentRecord
from .serializers import PaymentRecordSerializer

logger = logging.getLogger('payments')


class PaymentRecordViewSet(viewsets.ModelViewSet):
    serializer_class = PaymentRecordSerializer

    def get_queryset(self):
        user = self.request.user
        if user.is_staff:
            return PaymentRecord.objects.all()
        return PaymentRecord.objects.filter(owner=user)

    def get_permissions(self):
        if self.action in ['destroy']:
            permission_classes = [IsAdminUser]
        else:
            permission_classes = [IsAuthenticated]
        return [permission() for permission in permission_classes]

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

    def retrieve(self, request, *args, **kwargs):
        instance = self.get_object()
        logger.warning(
            f"User '{request.user.username}' accessed "
            f"payment record ID {instance.id}"
        )
        serializer = self.get_serializer(instance)
        return Response(serializer.data)


@method_decorator(
    ratelimit(key='ip', rate='5/m', block=True),
    name='dispatch'
)
class RateLimitedLoginView(viewsets.ViewSet):
    permission_classes = []

    def create(self, request):
        username = request.data.get('username')
        password = request.data.get('password')
        user = authenticate(username=username, password=password)

        if user is None:
            logger.warning(
                f"Failed login attempt for username: '{username}' "
                f"from IP: {request.META.get('REMOTE_ADDR')}"
            )
            return Response(
                {"error": "Invalid credentials"},
                status=status.HTTP_401_UNAUTHORIZED
            )

        logger.warning(
            f"Successful login for username: '{username}'"
        )
        return Response({"message": "Login successful"})