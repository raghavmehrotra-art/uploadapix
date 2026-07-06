import pytest
from unittest.mock import patch
from src.tools.transaction_analysis_tool import TransactionAnalysisTool
from src.tools.fraud_detection_api import FraudDetectionAPI

@pytest.fixture
@patch('litellm.completion')
def transaction_tool(mock_llm_completion):
    return TransactionAnalysisTool()

@pytest.fixture
@patch('litellm.completion')
def fraud_api(mock_llm_completion):
    return FraudDetectionAPI()

@patch('litellm.completion')
def test_transaction_analysis_tool(mock_llm_completion, transaction_tool):
    mock_llm_completion.return_value = {'analysis_result': 'Potential fraud detected'}
    transaction_data = {
        'transaction_id': 'abc123',
        'amount': 150.75,
        'currency': 'USD'
    }
    result = transaction_tool.analyze(transaction_data)
    assert result['analysis_result'] == 'Potential fraud detected'

@patch('litellm.completion')
def test_fraud_detection_api(mock_llm_completion, fraud_api):
    mock_llm_completion.return_value = {'fraud_confirmed': True}
    transaction_data = {
        'transaction_id': 'abc123',
        'user_id': 'user456'
    }
    result = fraud_api.confirm_fraud(transaction_data)
    assert result['fraud_confirmed'] is True
