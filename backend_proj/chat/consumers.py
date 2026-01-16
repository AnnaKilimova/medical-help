import json
from channels.generic.websocket import AsyncWebsocketConsumer

class ChatConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        from django.contrib.auth import get_user_model
        from .models import Message

        User = get_user_model()

        if self.scope["user"].is_anonymous:
            await self.close()
        else:
            self.user = self.scope["user"]
            await self.accept()

    async def receive(self, text_data):
        from django.contrib.auth import get_user_model
        from .models import Message

        User = get_user_model()
        data = json.loads(text_data)
        receiver = await User.objects.aget(id=data["receiver_id"])

        message = await Message.objects.acreate(
            sender=self.user,
            receiver=receiver,
            text=data["message"]
        )

        await self.send(json.dumps({
            "message": message.text
        }))
