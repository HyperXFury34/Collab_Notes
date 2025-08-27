from channels.generic.websocket import AsyncWebsocketConsumer
import json

class NotesConsumer(AsyncWebsocketConsumer):
    async def connect(self):
        self.room = "shared"
        await self.channel_layer.group_add(self.room, self.channel_name)
        await self.accept()

    async def disconnect(self, code):
        await self.channel_layer.group_discard(self.room, self.channel_name)

    async def receive(self, text_data=None, bytes_data=None):
        await self.channel_layer.group_send(self.room, {"type": "broadcast", "payload": text_data})

    async def broadcast(self, event):
        await self.send(text_data=event["payload"])
