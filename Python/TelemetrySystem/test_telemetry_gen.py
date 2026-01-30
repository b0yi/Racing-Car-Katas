import pytest
from unittest.mock import Mock, patch
from telemetry import TelemetryDiagnostics
from client import TelemetryClient

@patch('telemetry.TelemetryClient')
def test_check_transmission_success_after_disconnect(mock_client_class):
    mock_client = Mock()
    mock_client.online_status = False
    mock_client.disconnect = Mock(side_effect=lambda: setattr(mock_client, 'online_status', False))
    mock_client.connect = Mock(side_effect=lambda conn_str: setattr(mock_client, 'online_status', True))
    mock_client.send = Mock()
    mock_client.receive = Mock(return_value="diagnostic response")
    mock_client_class.return_value = mock_client

    td = TelemetryDiagnostics()
    td.check_transmission()

    assert td.diagnostic_info == "diagnostic response"
    mock_client.disconnect.assert_called_once()
    mock_client.connect.assert_called_once_with(TelemetryDiagnostics.DiagnosticChannelConnectionString)
    mock_client.send.assert_called_once_with(TelemetryClient.DIAGNOSTIC_MESSAGE)
    mock_client.receive.assert_called_once()

@patch('telemetry.TelemetryClient')
def test_check_transmission_success_after_two_retries(mock_client_class):
    mock_client = Mock()
    mock_client.online_status = False
    mock_client.disconnect = Mock(side_effect=lambda: setattr(mock_client, 'online_status', False))
    # Simulate connect failing twice, succeeding on third
    connect_call_count = 0
    def connect_side_effect(conn_str):
        nonlocal connect_call_count
        connect_call_count += 1
        if connect_call_count == 3:
            mock_client.online_status = True
    mock_client.connect = Mock(side_effect=connect_side_effect)
    mock_client.send = Mock()
    mock_client.receive = Mock(return_value="diagnostic response after retries")
    mock_client_class.return_value = mock_client

    td = TelemetryDiagnostics()
    td.check_transmission()

    assert td.diagnostic_info == "diagnostic response after retries"
    mock_client.disconnect.assert_called_once()
    assert mock_client.connect.call_count == 3
    mock_client.connect.assert_has_calls([
        pytest.mock.call(TelemetryDiagnostics.DiagnosticChannelConnectionString),
        pytest.mock.call(TelemetryDiagnostics.DiagnosticChannelConnectionString),
        pytest.mock.call(TelemetryDiagnostics.DiagnosticChannelConnectionString)
    ])
    mock_client.send.assert_called_once_with(TelemetryClient.DIAGNOSTIC_MESSAGE)
    mock_client.receive.assert_called_once()

@patch('telemetry.TelemetryClient')
def test_check_transmission_failure_after_three_retries(mock_client_class):
    mock_client = Mock()
    mock_client.online_status = False
    mock_client.disconnect = Mock(side_effect=lambda: setattr(mock_client, 'online_status', False))
    mock_client.connect = Mock()  # Does not set online_status to True
    mock_client.send = Mock()
    mock_client.receive = Mock(return_value="should not reach here")
    mock_client_class.return_value = mock_client

    td = TelemetryDiagnostics()
    with pytest.raises(Exception, match="Unable to connect."):
        td.check_transmission()

    assert td.diagnostic_info == ""
    mock_client.disconnect.assert_called_once()
    assert mock_client.connect.call_count == 3
    mock_client.connect.assert_has_calls([
        pytest.mock.call(TelemetryDiagnostics.DiagnosticChannelConnectionString),
        pytest.mock.call(TelemetryDiagnostics.DiagnosticChannelConnectionString),
        pytest.mock.call(TelemetryDiagnostics.DiagnosticChannelConnectionString)
    ])
    mock_client.send.assert_not_called()
    mock_client.receive.assert_not_called()