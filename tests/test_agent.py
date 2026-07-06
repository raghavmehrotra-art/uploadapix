import pytest
from unittest.mock import patch
from src.agent.agent import FraudInvestigatorAgent

@pytest.fixture
@patch('litellm.completion')
def agent(mock_llm_completion):
    return FraudInvestigatorAgent()

@patch('litellm.completion')
def test_analyze_transaction(mock_llm_completion, agent):
    mock_llm_completion.return_value = {'fraud_detected': True, 'risk_score': 85.5, 'action_plan': 'Flag for manual review and notify the user.'}
    transaction_data = {
        'transaction_id': 'abc123',
        'user_id': 'user456',
        'amount': 150.75,
        'currency': 'USD',
        'location': 'New York, NY',
        'timestamp': '2023-10-01T12:30:00Z'
    }
    result = agent.analyze_transaction(transaction_data)
    assert result['fraud_detected'] is True
    assert result['risk_score'] == 85.5
    assert result['action_plan'] == 'Flag for manual review and notify the user.'

@patch('litellm.completion')
def test_detect_location_offset(mock_llm_completion, agent):
    mock_llm_completion.return_value = {'offset_detected': True, 'offset_value': 347.0, 'recommendation': 'Investigate further due to significant location discrepancy.'}
    location_data = {
        'transaction_id': 'xyz789',
        'expected_location': 'San Francisco, CA',
        'actual_location': 'Los Angeles, CA'
    }
    result = agent.detect_location_offset(location_data)
    assert result['offset_detected'] is True
    assert result['offset_value'] == 347.0
    assert result['recommendation'] == 'Investigate further due to significant location discrepancy.'
