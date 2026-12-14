"""
ASGI config for myproject project.

django-asgi-realtime serves HTTP and WebSockets. The LiveView WebSocket route
is in myproject/urls.py.
"""

import os

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "myproject.settings")

from django_asgi_realtime.asgi import get_asgi_application  # noqa: E402

application = get_asgi_application()
