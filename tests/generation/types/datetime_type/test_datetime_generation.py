from datetime import datetime

from baby_steps import given, then, when

from d42 import schema

from ..._fixtures import *  # noqa: F401, F403


def test_datetime_generation(*, generate, random_):
    with given:
        sch = schema.datetime

    with when:
        res = generate(sch)

    with then:
        assert isinstance(res, datetime)
        assert random_.mock_calls == []


def test_datetime_value_generation(*, generate, random_):
    with given:
        dt = datetime.now()
        sch = schema.datetime(dt)

    with when:
        res = generate(sch)

    with then:
        assert res == dt
        assert random_.mock_calls == []


def test_datetime_min_generation(*, generate):
    with given:
        min_val = datetime(2020, 1, 1)
        sch = schema.datetime.min(min_val)

    with when:
        res = generate(sch)

    with then:
        assert res >= min_val


def test_datetime_max_generation(*, generate):
    with given:
        max_val = datetime(2030, 1, 1)
        sch = schema.datetime.max(max_val)

    with when:
        res = generate(sch)

    with then:
        assert res <= max_val


def test_datetime_min_max_generation(*, generate):
    with given:
        min_val, max_val = datetime(2020, 1, 1), datetime(2030, 1, 1)
        sch = schema.datetime.min(min_val).max(max_val)

    with when:
        res = generate(sch)

    with then:
        assert min_val <= res <= max_val
