from numb3rs import validate
def test_true():
    assert(validate("1.1.1.1")) == True
def test_false():
    assert(validate("2123546.23456.123456.23456")) == False
 