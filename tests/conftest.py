import pytest
from unittest.mock import patch

@pytest.fixture
def mock_llm_completion():
    with patch('litellm.completion') as mock:
        yield mock
