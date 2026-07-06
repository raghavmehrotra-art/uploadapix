import pytest
from unittest.mock import patch
from src.tools.transaction_analysis_tool import TransactionAnalysisTool
from src.tools.offset_detection_tool import OffsetDetectionTool

@patch('litellm.completion')
def test_transaction_analysis_tool(mock_completion):
    mock_completion.return_value = {
        'suspicious': True,
        'details': 'High risk transaction pattern detected.'
    }
    tool = TransactionAnalysisTool()
    result = tool.analyze({'amount': 150.75, 'location': 'New York, NY'})
    assert result['suspicious'] is True
    assert 'High risk transaction pattern detected.' in result['details']

@patch('litellm.completion')
def test_offset_detection_tool(mock_completion):
    mock_completion.return_value = {
        'offset_detected': True,
        'details': 'Location offset anomaly detected.'
    }
    tool = OffsetDetectionTool()
    result = tool.detect({'location': 'New York, NY'})
    assert result['offset_detected'] is True
    assert 'Location offset anomaly detected.' in result['details']
