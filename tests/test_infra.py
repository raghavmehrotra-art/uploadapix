import pytest
from unittest.mock import patch
from src.infra.memory_store import MemoryStore

@pytest.fixture
def memory_store():
    return MemoryStore()

@patch('redis.Redis')
def test_memory_store_set_get(mock_redis, memory_store):
    mock_redis_instance = mock_redis.return_value
    mock_redis_instance.get.return_value = b'cached_value'
    memory_store.set('key', 'value')
    result = memory_store.get('key')
    assert result == 'cached_value'

@patch('redis.Redis')
def test_memory_store_delete(mock_redis, memory_store):
    mock_redis_instance = mock_redis.return_value
    memory_store.set('key', 'value')
    memory_store.delete('key')
    mock_redis_instance.delete.assert_called_with('key')
