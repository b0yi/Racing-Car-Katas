import random

class TelemetryClient(object):
    """
    Simulates communication with a telemetry server.
    The focus is on the simulation rather than real server interaction.
    """

    DIAGNOSTIC_MESSAGE = "AT#UD"
    SUCCESS_THRESHOLD = 2
    TOTAL_RANDOM = 10
    MIN_MESSAGE_LENGTH = 60
    RANDOM_LENGTH_RANGE = 50
    BASE_CHAR_CODE = 86
    RANDOM_CHAR_RANGE = 40
    DIAGNOSTIC_RESPONSE = """\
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

    def __init__(self):
        self._online_status = False
        self._diagnosticMessageJustSent = False

    @property
    def online_status(self):
        """
        Get the online status of the client.
        """
        return self._online_status

    def connect(self, telemetry_server_connection_string):
        """
        Simulate connecting to the telemetry server.
        
        Args:
            telemetry_server_connection_string (str): The connection string.
        
        Raises:
            ValueError: If the connection string is None or empty.
        """
        if not telemetry_server_connection_string:
            raise ValueError("Connection string cannot be None or empty")

        # Fake the connection with 20% chances of success
        success = random.randint(1, self.TOTAL_RANDOM) <= self.SUCCESS_THRESHOLD
        self._online_status = success

    def disconnect(self):
        """
        Disconnect from the telemetry server.
        """
        self._online_status = False

    def send(self, message):
        """
        Simulate sending a message to the server.
        
        Args:
            message (str): The message to send.
        
        Raises:
            ValueError: If the message is None or empty.
        """
        if not message:
            raise ValueError("Message cannot be None or empty")

        # The simulation of Send() actually just remembers if the last message sent was a diagnostic message.
        # This information will be used to simulate the Receive(). Indeed there is no real server listening.
        self._diagnosticMessageJustSent = (message == self.DIAGNOSTIC_MESSAGE)

    def receive(self):
        """
        Simulate receiving a message from the server.
        
        Returns:
            str: The received message.
        """
        if self._diagnosticMessageJustSent:
            message = self._get_diagnostic_response()
        else:
            message = self._generate_random_message()
        return message

    def _get_diagnostic_response(self):
        """
        Get the diagnostic response message.
        
        Returns:
            str: The diagnostic response.
        """
        self._diagnosticMessageJustSent = False
        return self.DIAGNOSTIC_RESPONSE

    def _generate_random_message(self):
        """
        Generate a random message.
        
        Returns:
            str: A randomly generated message.
        """
        message = ""
        message_length = random.randint(0, self.RANDOM_LENGTH_RANGE) + self.MIN_MESSAGE_LENGTH
        for _ in range(message_length):
            message += chr(random.randint(0, self.RANDOM_CHAR_RANGE) + self.BASE_CHAR_CODE)
        return message
