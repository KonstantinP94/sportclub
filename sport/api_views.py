from rest_framework import viewsets
from .models import Trainer, Slot, Review, Booking
from .serializers import TrainerSerializer, SlotSerializer, ReviewSerializer, BookingSerializer

class TrainerViewSet(viewsets.ReadOnlyModelViewSet):
    """API для тренеров. Только чтение (GET)."""
    queryset = Trainer.objects.all()
    serializer_class = TrainerSerializer
    
class SlotViewSet(viewsets.ReadOnlyModelViewSet):
    """API для слотов. Только чтение."""
    queryset = Slot.objects.all()
    serializer_class = SlotSerializer
    
    
class BookingViewSet(viewsets.ReadOnlyModelViewSet):
    """API для броней. Только чтение (пока)."""
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    
    
class ReviewViewSet(viewsets.ReadOnlyModelViewSet):
    """API для отзывов. Только чтение (пока)."""
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
    
    
    