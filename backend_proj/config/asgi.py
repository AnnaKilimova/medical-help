import os
from channels.routing import ProtocolTypeRouter, URLRouter
from django.core.asgi import get_asgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

django_asgi_app = get_asgi_application()

def get_ws_application():
    from chat.middleware import JWTAuthMiddleware
    from chat import routing
    return JWTAuthMiddleware(
        URLRouter(routing.websocket_urlpatterns)
    )

application = ProtocolTypeRouter({
    "http": django_asgi_app,
    "websocket": get_ws_application(),
})
