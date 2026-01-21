from um import count


def test_correct():
    assert(count(" Hello Um WOW um, um um ya i keep forgetting , um bye?")) == 5
    assert(count("Um")) == 1