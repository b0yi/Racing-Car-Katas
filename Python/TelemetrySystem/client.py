import random

class TelemetryClient:
    """
    Simulates communication with a telemetry server.
    The focus of the exercise is on other classes, so this implementation fakes the connection and responses.
    """

    DIAGNOSTIC_MESSAGE = "AT#UD"

    def __init__(self):
        self._online_status = False
        self._diagnostic_message_just_sent = False

    @property
    def online_status(self):
        """Returns the current online status of the client."""
        return self._online_status

    def connect(self, telemetry_server_connection_string):
        """
        Attempts to connect to the telemetry server using the provided connection string.
        
        Args:
            telemetry_server_connection_string (str): The connection string for the server.
        
        Raises:
            Exception: If the connection string is None or empty.
        """
        self._validate_non_empty_string(telemetry_server_connection_string)

        # Fake the connection with 20% chances of success
        success = random.randint(1, 10) <= 2
        self._online_status = success

    def disconnect(self):
        """Disconnects from the telemetry server."""
        self._online_status = False

    def send(self, message):
        """
        Sends a message to the server. Simulates remembering if the last message was a diagnostic one.
        
        Args:
            message (str): The message to send.
        
        Raises:
            Exception: If the message is None or empty.
        """
        self._validate_non_empty_string(message)

        # The simulation of Send() actually just remembers if the last message sent was a diagnostic message.
        # This information will be used to simulate the Receive(). Indeed there is no real server listening.
        self._diagnostic_message_just_sent = (message == TelemetryClient.DIAGNOSTIC_MESSAGE)

    def receive(self):
        """
        Receives a message from the server. Simulates diagnostic or random responses.
        
        Returns:
            str: The received message.
        """
        if self._diagnostic_message_just_sent:
            # Simulate the reception of the diagnostic message
            message = self._get_diagnostic_response()
            self._diagnostic_message_just_sent = False
        else:
            # Simulate the reception of a response message returning a random message.
            message = self._generate_random_message()

        return message

    def _validate_non_empty_string(self, input_string):
        """
        Validates that the input is a non-empty string.
        
        Args:
            input_string (str): The string to validate.
        
        Raises:
            Exception: If the input is None or empty.
        """
        if input_string is None or input_string == "":
            raise Exception()

    def _get_diagnostic_response(self):
        """
        Returns the simulated diagnostic response message.
        
        Returns:
            str: The diagnostic message.
        """
        return """\
LAST TX rate................ 100 MBPS\r\n
HIGHEST TX rate............. 100 MBPS\r\n
LAST RX rate................ 100 MBPS\r\n
HIGHEST RX rate............. 100 MBPS\r\n
BIT RATE.................... 100000000\r\n
WORD LEN.................... 16\r\n
WORD/FRAME.................. 511\r\n
BITS/FRAME.................. 8192\r\n
MODULATION TYPE............. PCM/FM\r\n
TX Digital Los.............. 0.75\r\n
RX Digital Los.............. 0.10\r\n
BEP Test.................... -5\r\n
Local Rtrn Count............ 00\r\n
Remote Rtrn Count........... 00"""

    def _generate_random_message(self):
        """
        Generates a random simulated response message.
        
        Returns:
            str: A random string message.
        """
        message = ""
        message_length = random.randint(0, 50) + 60
        for _ in range(message_length + 1):
            message += chr(random.randint(0, 40) + 86)
        return message
