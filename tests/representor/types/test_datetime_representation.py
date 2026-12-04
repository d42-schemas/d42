from datetime import datetime

from baby_steps import given, then, when

from d42 import schema
from d42.representation import represent


def test_datetime_representation():
    with given:
        sch = schema.datetime

    with when:
        res = represent(sch)

    with then:
        assert res == "schema.datetime"


def test_datetime_value_representation():
    with given:
        dt = datetime.now()
        sch = schema.datetime(dt)

    with when:
        res = represent(sch)

    with then:
        assert res == f"schema.datetime({dt!r})"


def test_datetime_min_value_representation():
    with given:
        dt = datetime(2023, 1, 1)
        sch = schema.datetime.min(dt)

    with when:
        res = represent(sch)

    with then:
        assert res == f"schema.datetime.min({dt!r})"


def test_datetime_max_value_representation():
    with given:
        dt = datetime(2023, 12, 31)
        sch = schema.datetime.max(dt)

    with when:
        res = represent(sch)

    with then:
        assert res == f"schema.datetime.max({dt!r})"


def test_datetime_min_max_value_representation():
    with given:
        min_value, max_value = datetime(2023, 1, 1), datetime(2023, 12, 31)
        sch = schema.datetime.min(min_value).max(max_value)

    with when:
        res = represent(sch)

    with then:
        assert res == f"schema.datetime.min({min_value!r}).max({max_value!r})"


def test_datetime_min_max_with_value_representation():
    with given:
        value = datetime(2023, 6, 1)
        min_value, max_value = datetime(2023, 1, 1), datetime(2023, 12, 31)
        sch = schema.datetime(value).min(min_value).max(max_value)

    with when:
        res = represent(sch)

    with then:
        assert res == (
            f"schema.datetime({value!r}).min({min_value!r}).max({max_value!r})"
        )
