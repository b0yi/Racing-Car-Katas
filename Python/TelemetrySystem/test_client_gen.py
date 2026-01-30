import pytest
import random
from client import TelemetryClient

class TestTelemetryClient:
    def test_init(self):
        client = TelemetryClient()
        assert client.online_status == False

    def test_connect_none_or_empty_raises(self):
        client = TelemetryClient()
        with pytest.raises(Exception):
            client.connect(None)
        with pytest.raises(Exception):
            client.connect("")

    def test_connect_success(self, mocker):
        client = TelemetryClient()
        mocker.patch('random.randint', return_value=1)  # <=2, so success
        client.connect("valid")
        assert client.online_status == True

    def test_connect_failure(self, mocker):
        client = TelemetryClient()
        mocker.patch('random.randint', return_value=3)  # >2, failure
        client.connect("valid")
        assert client.online_status == False

    def test_disconnect(self):
        client = TelemetryClient()
        client._online_status = True
        client.disconnect()
        assert client.online_status == False

    def test_send_none_or_empty_raises(self):
        client = TelemetryClient()
        with pytest.raises(Exception):
            client.send(None)
        with pytest.raises(Exception):
            client.send("")

    def test_send_diagnostic(self):
        client = TelemetryClient()
        client.send(TelemetryClient.DIAGNOSTIC_MESSAGE)
        assert client._diagnosticMessageJustSent == True

    def test_send_non_diagnostic(self):
        client = TelemetryClient()
        client.send("other")
        assert client._diagnosticMessageJustSent == False

    def test_receive_diagnostic(self):
        client = TelemetryClient()
        client.send(TelemetryClient.DIAGNOSTIC_MESSAGE)
        message = client.receive()
        expected = """LAST TX rate................ 100 MBPS\r\nHIGHEST TX rate............. 100 MBPS\r\nLAST RX rate................ 100 MBPS\r\nHIGHEST RX rate............. 100 MBPS\r\nBIT RATE.................... 100000000\r\nWORD LEN.................... 16\r\nWORD/FRAME.................. 511\r\nBITS/FRAME.................. 8192\r\nMODULATION TYPE............. PCM/FM\r\nTX Digital Los.............. 0.75\r\nRX Digital Los.............. 0.10\r\nBEP Test.................... -5\r\nLocal Rtrn Count............ 00\r\nRemote Rtrn Count........... 00"""
        assert message == expected
        assert client._diagnosticMessageJustSent == False

    def test_receive_random(self, mocker):
        client = TelemetryClient()
        client.send("other")  # not diagnostic
        # Mock random.randint: first for length (0), then 60 times for chars (0 each)
        mocker.patch('random.randint', side_effect=[0] + [0] * 60)
        message = client.receive()
        assert len(message) == 60
        assert all(ord(c) >= 86 and ord(c) <= 126 for c in message)
        assert message == 'V' * 60  # chr(86 + 0) = 'V'