from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import PaymentRecordViewSet, RateLimitedLoginView

router = DefaultRouter()
router.register(r'payments', PaymentRecordViewSet, basename='payment')
router.register(r'login', RateLimitedLoginView, basename='login')

urlpatterns = [
    path('', include(router.urls)),
]