import pytest
from seasons import work
from datetime import date

def test_one_year():
    # 365 * 24 * 60 = 525,600 minutes
    dob = "2023-01-01"
    assert work(dob) == "one million, six hundred and seven thousand and forty minutes"


def test_invalid_format():
    # We catch the error and assert that it happened
    error_triggered = False
    try:
        work("01-01-2000")
    except ValueError:
        error_triggered = True
    
    assert error_triggered == True