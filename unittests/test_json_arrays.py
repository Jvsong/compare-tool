"""Compare arrays using both JSON readers."""
import pytest
from src.json_comp import compare_jsondata
from src.json5_comp import compare_json5data


@pytest.mark.parametrize('compare', [compare_jsondata, compare_json5data])
def test_object_array(tmp_path, compare):
    """Reordering objects, keys and nested arrays does not change the result."""
    left = tmp_path / 'left.json'
    right = tmp_path / 'right.json'
    left.write_text('{"items": [{"id": 10}, {"tags": ["z", "a"], "id": 2}]}')
    right.write_text('{"items": [{"id": 2, "tags": ["a", "z"]}, {"id": 10}]}')
    assert compare(left, right) == [
        (['items', 'listitem000', 'id', '2'], 'both'),
        (['items', 'listitem000', 'tags', 'listitem000', 'a'], 'both'),
        (['items', 'listitem000', 'tags', 'listitem001', 'z'], 'both'),
        (['items', 'listitem001', 'id', '10'], 'both')]


@pytest.mark.parametrize('compare', [compare_jsondata, compare_json5data])
def test_top_level_array(tmp_path, compare):
    """Keep differences visible when the document itself is an array."""
    left = tmp_path / 'left.json'
    right = tmp_path / 'right.json'
    left.write_text('[{"id": 1}, {"id": 2}]')
    right.write_text('[{"id": 3}, {"id": 1}]')
    assert compare(left, right) == [
        (['listitem000', 'id', '1'], 'both'),
        (['listitem001', 'id', '2'], 'left'),
        (['listitem001', 'id', '3'], 'right')]
