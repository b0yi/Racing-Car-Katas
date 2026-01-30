from client import TelemetryClient


class TelemetryDiagnostics:
    """Class for performing telemetry diagnostics."""

    DiagnosticChannelConnectionString = "*111#"

    def __init__(self):
        """Initialize the telemetry diagnostics with a client."""
        self._telemetry_client = TelemetryClient()
        self.diagnostic_info = ""

    def check_transmission(self):
        """Check the transmission by connecting, sending diagnostic message, and receiving info."""
        self.diagnostic_info = ""
        self._telemetry_client.disconnect()
        self._connect_with_retry()
        self._telemetry_client.send(TelemetryClient.DIAGNOSTIC_MESSAGE)
        self.diagnostic_info = self._telemetry_client.receive()

    def _connect_with_retry(self):
        """Attempt to connect with retries."""
        retry_left = 3
        while not self._telemetry_client.online_status and retry_left > 0:
            self._telemetry_client.connect(TelemetryDiagnostics.DiagnosticChannelConnectionString)
            retry_left -= 1
        if not self._telemetry_client.online_status:
            raise Exception("Unable to connect.")
