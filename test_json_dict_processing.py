from json_dict_processing import (
    Config,
    create_processor,
    extract_nested_value,
    process_dictionary_with_config,
    process_list_of_dicts_with_config,
)


def test_extract_nested_value() -> None:
    obj = {'a': {'b': 0}, 'c': None}
    assert extract_nested_value(obj, ['a', 'b']) == 0
    assert extract_nested_value(obj, ['a', 'x']) is None
    assert extract_nested_value(obj, ['c', 'x']) is None
    assert extract_nested_value(obj, []) == obj


def test_process_dictionary() -> None:
    config: Config = {'x': ['a', 'b'], 'y': (['id'], int), 'z': ['z']}
    obj = {'a': {'b': 'hello'}, 'id': '5'}
    assert process_dictionary_with_config(obj, config) == {
        'x': 'hello', 'y': 5, 'z': None,
    }
    config = {
        'value': (
            ['missing'],
            lambda value: None if value is None else int(value),
        ),
    }
    assert process_dictionary_with_config(
        {}, config
    ) == {'value': None}


def test_list_and_factory() -> None:
    config: Config = {'x': ['value']}
    records = [{'value': 1}, {}]
    expected = [{'x': 1}, {'x': None}]
    assert process_list_of_dicts_with_config(records, config) == expected
    assert process_list_of_dicts_with_config(None, config) == []
    assert create_processor(config, True)(records) == expected
    assert create_processor(config)(records[0]) == expected[0]
