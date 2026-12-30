"""Ordering shared by the JSON and JSON5 comparisons."""


def item_key(value):
    """Compare array items independently of object key and nested array order."""
    if isinstance(value, dict):
        return 'object', [(key, item_key(value[key])) for key in sorted(value)]
    if isinstance(value, list):
        return 'array', sorted(item_key(item) for item in value)
    if isinstance(value, (int, float)):
        return 'number', value, str(value)
    return type(value).__name__, value
