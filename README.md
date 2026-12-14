# Django LiveView Quick Start

Minimal example project of [Django LiveView](https://django-liveview.andros.dev/): a button that greets you over a WebSocket, without writing JavaScript. It is the code of the [Quick start](https://django-liveview.andros.dev/quick-start/) tutorial.

It uses Django LiveView 3 on [django-asgi-realtime](https://pypi.org/project/django-asgi-realtime/): no Channels and no Redis. `runserver` serves the WebSockets, and messages between processes travel through a SQLite file (`pubsub.sqlite3`).

## Run with Docker

```bash
docker compose up
```

Visit http://localhost:8000, write your name and click "Say Hello".

## Run without Docker

Requires Python 3.12+.

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

## Tests

```bash
python manage.py test
# or with Docker
docker compose run --rm web python manage.py test
```

## Where things are

- `myproject/settings.py`: `django_asgi_realtime` and `liveview` in `INSTALLED_APPS`, `LIVEVIEW_TRANSPORT` and the SQLite `PUBSUB`
- `myproject/asgi.py`: the ASGI application of django-asgi-realtime
- `myproject/urls.py`: the LiveView WebSocket route, `liveview_path()`
- `app/liveview_components/hello.py`: the `say_hello` handler
- `app/templates/`: the page and the HTML fragment the handler sends

To use Django Channels instead, see [Install](https://django-liveview.andros.dev/docs/install/).

## Contributing

Contributions are welcome! Please see the [contribution guidelines](https://git.andros.dev/andros/contribute) for instructions on how to submit issues or pull requests.
