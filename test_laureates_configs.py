from laureates_configs import (
    org_processor,
    person_processor,
    process_orgs,
    process_persons,
    process_year,
)


def test_process_year() -> None:
    assert process_year('1943-00-00') == 1943
    assert process_year('1943') == 1943
    assert process_year('0000-00-00') is None
    assert process_year(None) is None
    assert process_year('unknown') is None
    assert process_year('1943-unknown') is None
    assert process_year('1943-01') is None


def test_person_processor() -> None:
    raw = {
        'id': '745', 'knownName': {'en': 'A. Michael Spence'},
        'gender': 'male', 'birth': {
            'date': '1943-11-07', 'place': {
                'country': {'en': 'USA'}, 'countryNow': {'en': 'USA'},
            },
        },
        'nobelPrizes': [{'awardYear': '2001'}],
    }
    result = person_processor()(raw)
    assert result == process_persons(raw)
    assert result['id'] == '745'
    assert result['name'] == 'A. Michael Spence'
    assert result['birth_year'] == 1943
    assert result['gender'] == 'male'
    assert result['country_birth'] == result['country_now'] == 'USA'
    assert result['prizes_relevant'][0]['award_year'] == 2001
    assert person_processor()({})['birth_year'] is None


def test_org_processor() -> None:
    raw = {'id': '1', 'orgName': {'en': 'Example'}, 'founded': {
        'date': '1900-00-00', 'place': {'country': {'en': 'France'}},
    }}
    result = org_processor()(raw)
    assert result == process_orgs(raw)
    assert result == {
        'id': '1', 'name': 'Example', 'founded_year': 1900,
        'country_founded': 'France', 'country_now': None,
        'prizes_relevant': [],
    }
