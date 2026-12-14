from django.test import TestCase
from django_asgi_realtime.testing import WebsocketTestClient


class SayHelloTest(TestCase):
	async def test_say_hello_greets_by_name(self):
		# Given
		client = WebsocketTestClient()

		async with client.connect("/ws/liveview/test-room/") as ws:
			# When
			await ws.send_json({"function": "say_hello", "form": {"name": "Django"}, "data": {}})
			response = await ws.receive_json(timeout=1)

		# Then
		self.assertEqual(response["target"], "#greeting")
		self.assertIn("Hello, Django!", response["html"])
