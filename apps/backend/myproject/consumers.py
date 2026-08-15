import json
from channels.generic.websocket import AsyncWebsocketConsumer

class TestConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        # Accept the incoming connection handshake
        await self.accept()
        print("⚡ [Daphne] WebSocket connection established successfully!")
        
        # Immediately send a welcome message back to the client
        await self.send(text_data=json.dumps({
            'message': 'Connected to Django via Daphne ASGI!'
        }))

    async def disconnect(self, close_code):
        print(f"🔒 [Daphne] WebSocket disconnected. Code: {close_code}")

    async def receive(self, text_data):
        # Listen for messages sent by the frontend
        data = json.loads(text_data)
        client_message = data.get('message', '')
        print(f"📥 [Daphne] Received from client: {client_message}")

        # Echo the message straight back to the client
        await self.send(text_data=json.dumps({
            'message': f"Echo back: {client_message}"
        }))
