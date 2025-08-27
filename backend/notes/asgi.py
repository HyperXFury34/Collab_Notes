import os
from django.core.asgi import get_asgi_application
from channels.routing import ProtocolTypeRouter, URLRouter
from django.urls import path
from .ws import NotesConsumer

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'notes.settings')
django_app = get_asgi_application()

application = ProtocolTypeRouter({
    "http": django_app,
    "websocket": URLRouter([
        path("ws/notes", NotesConsumer.as_asgi()),
    ]),
})
