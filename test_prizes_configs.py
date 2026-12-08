from prizes_configs import prize_processor, process_award_year


def test_prize_processor() -> None:
    raw = {
        'prizeAmount': 100,
        'prizeAmountAdjusted': 200,
        'awardYear': '2001',
        'category': {'en': 'Physics'},
        'prizeStatus': 'received',
        'motivation': {'en': 'for a discovery'},
    }
    assert prize_processor()([raw]) == [{
        'prize_amount': 100, 'prize_amount_adjusted': 200,
        'award_year': 2001, 'category_en': 'Physics',
        'prize_status': 'received', 'motivation': 'for a discovery',
    }]
    assert prize_processor()(None) == []
    assert prize_processor()([{}])[0]['award_year'] is None


def test_award_year() -> None:
    assert process_award_year('2001') == 2001
    assert process_award_year('unknown') is None
    assert process_award_year(None) is None
    assert process_award_year(2001.5) is None
