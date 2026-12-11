from django.urls import path, include
from rest_framework.routers import DefaultRouter
from rest_framework.authtoken.views import obtain_auth_token
from . import api_views

from drf_spectacular.views import SpectacularAPIView, SpectacularSwaggerView

# Роутер автоматически создаёт маршруты для ViewSet-ов
router = DefaultRouter()
router.register(r'trainers', api_views.TrainerViewSet)
router.register(r'slots', api_views.SlotViewSet)
router.register(r'bookings', api_views.BookingViewSet)
router.register(r'reviews', api_views.ReviewViewSet)

urlpatterns = [
    path('auth/login/', obtain_auth_token, name = 'api_token_auth'),
    path('schema/', SpectacularAPIView.as_view(), name='schema'), 
    path('docs/', SpectacularSwaggerView.as_view(url_name='schema'), name='swagger-ui'),
    path('', include(router.urls)),
]