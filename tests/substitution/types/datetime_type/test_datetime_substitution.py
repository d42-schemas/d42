from datetime import datetime, timedelta

import pytest
from baby_steps import given, then, when
from pytest import raises

from d42 import schema
from d42.substitution import substitute
from d42.substitution.errors import SubstitutionError


def test_datetime_substitution():
    with given:
        sch = schema.datetime
        value = datetime.now()

    with when:
        res = substitute(sch, value)

    with then:
        assert res == schema.datetime(value)
        assert res != sch


def test_datetime_value_substitution():
    with given:
        value = datetime.now()
        sch = schema.datetime(value)

    with when:
        res = substitute(sch, value)

    with then:
        assert res == sch == schema.datetime(value)
        assert id(res) != id(sch)


def test_datetime_substitution_invalid_value_error():
    with given:
        sch = schema.datetime

    with when, raises(Exception) as exception:
        substitute(sch, None)

    with then:
        assert exception.type is SubstitutionError


def test_datetime_substitution_incorrect_value_error():
    with given:
        value = datetime.now()
        sch = schema.datetime(value)

    with when, raises(Exception) as exception:
        substitute(sch, value + timedelta(days=1))

    with then:
        assert exception.type is SubstitutionError


@pytest.mark.parametrize("value", [
    datetime(2023, 6, 1),
    datetime(2023, 1, 1),
])
def test_datetime_substitution_min(value: datetime):
    with given:
        min_value = datetime(2023, 1, 1)
        sch = schema.datetime.min(min_value)

    with when:
        res = substitute(sch, value)

    with then:
        assert res == schema.datetime(value).min(min_value)
        assert res != sch


def test_datetime_substitution_min_value_error():
    with given:
        sch = schema.datetime.min(datetime(2023, 1, 1))

    with when, raises(Exception) as exception:
        substitute(sch, datetime(2022, 12, 31))

    with then:
        assert exception.type is SubstitutionError


@pytest.mark.parametrize("value", [
    datetime(2023, 6, 1),
    datetime(2023, 12, 31),
])
def test_datetime_substitution_max(value: datetime):
    with given:
        max_value = datetime(2023, 12, 31)
        sch = schema.datetime.max(max_value)

    with when:
        res = substitute(sch, value)

    with then:
        assert res == schema.datetime(value).max(max_value)
        assert res != sch


def test_datetime_substitution_max_value_error():
    with given:
        sch = schema.datetime.max(datetime(2023, 12, 31))

    with when, raises(Exception) as exception:
        substitute(sch, datetime(2024, 1, 1))

    with then:
        assert exception.type is SubstitutionError


@pytest.mark.parametrize("value", [
    datetime(2023, 1, 1),
    datetime(2023, 6, 1),
    datetime(2023, 12, 31),
])
def test_datetime_substitution_min_max(value: datetime):
    with given:
        min_value, max_value = datetime(2023, 1, 1), datetime(2023, 12, 31)
        sch = schema.datetime.min(min_value).max(max_value)

    with when:
        res = substitute(sch, value)

    with then:
        assert res == schema.datetime(value).min(min_value).max(max_value)
        assert res != sch


@pytest.mark.parametrize("value", [
    datetime(2022, 12, 31),
    datetime(2024, 1, 1),
])
def test_datetime_substitution_min_max_value_error(value: datetime):
    with given:
        sch = schema.datetime.min(datetime(2023, 1, 1)).max(datetime(2023, 12, 31))

    with when, raises(Exception) as exception:
        substitute(sch, value)

    with then:
        assert exception.type is SubstitutionError
