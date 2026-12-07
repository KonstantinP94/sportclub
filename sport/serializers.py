from rest_framework import serializers
from .models import Trainer, Slot, Booking, Review

class TrainerSerializer(serializers.ModelSerializer):
    """Сериализатор для тренера. Превращает объект Trainer в JSON и обратно."""
    
    class Meta:
        model = Trainer
        fields = ['id', 'first_name', 'last_name', 'specialization', 'experience', 'photo', 'description']
        
        
class SlotSerializer(serializers.ModelSerializer):
    """Сериализатор для слота. Показывает тренера через вложенный сериализатор (только чтение)."""
    trainer = TrainerSerializer(read_only=True)  # вложенный объект, только чтение
    
    class Meta:
        mosel = Slot
        fields = ['id', 'trainer', 'date', 'start_time', 'end_time', 'is_booked']
        
        
class BookingSerializer(serializers.ModelSerializer):
    """Сериализатор для брони. Показывает слот и пользователя."""
    slot = SlotSerializer(read_only=True)
    user = serializers.StringRelatedField(read_only=True)  # вернёт username как строку
    
    class Meta:
        model = Booking
        fields = ['id', 'user', 'slot', 'created_at']
        

class ReviewSerializer(serializers.ModelSerializer):
    """Сериализатор для отзыва. Показывает тренера и пользователя."""
    trainer = TrainerSerializer(read_only=True)
    user = serializers.StringRelatedField(read_only=True)
    
    class Meta:
        model = Review
        fields = ['id', 'trainer', 'user', 'rating', 'text', 'created_at']