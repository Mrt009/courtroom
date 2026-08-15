from django.urls import path
from django.contrib import admin
from .consumers import TestConsumer

websocket_urlpatterns = [
    # This creates the exact route: ws://localhost:8000/ws/test/
    path('ws/test/', TestConsumer.as_asgi()),
]
urlpatterns = [
    # Ensure this exact line exists
    path('admin/', admin.site.urls),
]
