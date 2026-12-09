"""Start and stop the local demo website in a background thread."""

from __future__ import annotations

import threading

from werkzeug.serving import BaseWSGIServer, make_server

from demo_app.app import create_app
from framework.logger import get_logger

log = get_logger(__name__)


class LiveServer:
    """Runs the Flask demo app on a free port so tests never clash with other apps."""

    def __init__(
        self, host: str = "127.0.0.1", port: int = 0, public_host: str = "127.0.0.1"
    ) -> None:
        self._server: BaseWSGIServer = make_server(host, port, create_app(), threaded=True)
        self._thread = threading.Thread(target=self._server.serve_forever, daemon=True)
        self.public_host = public_host

    @property
    def url(self) -> str:
        return f"http://{self.public_host}:{self._server.port}"

    def start(self) -> str:
        self._thread.start()
        log.info("Demo website started at %s", self.url)
        return self.url

    def stop(self) -> None:
        self._server.shutdown()
        self._thread.join(timeout=5)
        log.info("Demo website stopped")
