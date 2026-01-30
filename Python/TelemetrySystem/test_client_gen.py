import pytest
from unittest.mock import patch
from client import TelemetryClient

def test_init():
    client = TelemetryClient()
    assert client.online_status == False

def test_connect_none():
    client = TelemetryClient()
    with pytest.raises(Exception):
        client.connect(None)

def test_connect_empty():
    client = TelemetryClient()
    with pytest.raises(Exception):
        client.connect("")

def test_connect_success():
    with patch('client.random.randint', return_value=1):
        client = TelemetryClient()
        client.connect("valid")
        assert client.online_status == True

def test_connect_failure():
    with patch('client.random.randint', return_value=3):
        client = TelemetryClient()
        client.connect("valid")
        assert client.online_status == False

def test_disconnect():
    with patch('client.random.randint', return_value=1):
        client = TelemetryClient()
        client.connect("valid")
        assert client.online_status == True
        client.disconnect()
        assert client.online_status == False

def test_send_none():
    client = TelemetryClient()
    with pytest.raises(Exception):
        client.send(None)

def test_send_empty():
    client = TelemetryClient()
    with pytest.raises(Exception):
        client.send("")

def test_receive_diagnostic():
    client = TelemetryClient()
    client.send(TelemetryClient.DIAGNOSTIC_MESSAGE)
    message = client.receive()
    expected = """\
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
    assert message == expected

def test_receive_random():
    client = TelemetryClient()
    client.send("not diagnostic")
    with patch('client.random.randint') as mock_rand:
        # First call: length = 10 + 60 = 70
        # Then 70 calls for chars: 0 each -> chr(86) = 'V'
        mock_rand.side_effect = [10] + [0] * 70
        message = client.receive()
        assert message == 'V' * 70
        assert len(message) == 70
        assert all(c == 'V' for c in message)  # Weird output: all 'V' with this mock

def test_receive_after_diagnostic():
    client = TelemetryClient()
    client.send(TelemetryClient.DIAGNOSTIC_MESSAGE)
    _ = client.receive()  # Consume diagnostic
    with patch('client.random.randint') as mock_rand:
        mock_rand.side_effect = [5] + [1] * 65  # length=65, chars=chr(87)='W'
        message = client.receive()
        assert message == 'W' * 65
        assert len(message) == 65
        assert all(c == 'W' for c in message)  # Now random since flag reset