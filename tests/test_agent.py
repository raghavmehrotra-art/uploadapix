import pytest
from unittest.mock import patch
from src.agent.agent import FraudInvestigatorAgent

@pytest.fixture
@patch('src.tools.transaction_analysis_tool.TransactionAnalysisTool')
@patch('src.tools.offset_detection_tool.OffsetDetectionTool')
def fraud_investigator_agent(mock_transaction_tool, mock_offset_tool):
    return FraudInvestigatorAgent()

@patch('litellm.completion')
def test_analyze_transaction(mock_completion, fraud_investigator_agent):
    mock_completion.return_value = {
        'fraud_detected': True,
        'recommendations': [
            'Flag this transaction for manual review.',
            'Contact the customer for verification.',
            'Monitor future transactions from this location.'
        ],
        'confidence_score': 0.87
    }
    transaction_data = {
        'transaction_id': 'TX123456789',
        'amount': 150.75,
        'currency': 'USD',
        'location': 'New York, NY',
        'chargeback_history': ['TX987654321', 'TX123456788']
    }
    result = fraud_investigator_agent.analyze_transaction(transaction_data)
    assert result['fraud_detected'] is True
    assert len(result['recommendations']) == 3
    assert result['confidence_score'] == 0.87
