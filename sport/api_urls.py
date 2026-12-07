from django.urls import path, include
from rest_framework.routers import DefaultRouter
from . import api_views

# Роутер автоматически создаёт маршруты для ViewSet-ов
router = DefaultRouter()
router.register(r'trainers', api_views.TrainerViewSet)
router.register(r'slots', api_views.SlotViewSet)
router.register(r'bookings', api_views.BookingViewSet)
router.register(r'reviews', api_views.ReviewViewSet)

urlpatterns = [
    path('', include(router.urls)),
]