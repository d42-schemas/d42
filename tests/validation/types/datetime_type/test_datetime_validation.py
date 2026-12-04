from datetime import datetime, timedelta

import pytest
from baby_steps import given, then, when
from th import PathHolder

from d42 import schema
from d42.validation import validate
from d42.validation.errors import (
    MaxValueValidationError,
    MinValueValidationError,
    TypeValidationError,
    ValueValidationError,
)


def test_datetime_type_validation():
    with given:
        value = datetime.now()

    with when:
        result = validate(schema.datetime, value)

    with then:
        assert result.get_errors() == []


def test_datetime_type_validation_error():
    with given:
        value = str(datetime.now())

    with when:
        result = validate(schema.datetime, value)

    with then:
        assert result.get_errors() == [TypeValidationError(PathHolder(), value, datetime)]


def test_datetime_value_validation():
    with given:
        value = datetime.now()

    with when:
        result = validate(schema.datetime(value), value)

    with then:
        assert result.get_errors() == []


def test_datetime_value_validation_error():
    with given:
        expected_value = datetime.now()
        actual_value = datetime.now() + timedelta(days=1)

    with when:
        result = validate(schema.datetime(expected_value), actual_value)

    with then:
        assert result.get_errors() == [
            ValueValidationError(PathHolder(), actual_value, expected_value)
        ]


def test_datetime_type_validation_kwargs():
    with given:
        expected_value = datetime.now()
        actual_value = datetime.now() + timedelta(days=1)
        path = PathHolder().items[0]["key"]

    with when:
        result = validate(schema.datetime(expected_value), actual_value, path=path)

    with then:
        assert result.get_errors() == [
            ValueValidationError(path, actual_value, expected_value)
        ]


@pytest.mark.parametrize("value", [
    datetime(2023, 1, 1),
    datetime(2023, 6, 1),
])
def test_datetime_min_value_validation(value: datetime):
    with when:
        result = validate(schema.datetime.min(datetime(2023, 1, 1)), value)

    with then:
        assert result.get_errors() == []


def test_datetime_min_value_validation_error():
    with given:
        min_value = datetime(2023, 1, 1)
        actual_value = datetime(2022, 12, 31)

    with when:
        result = validate(schema.datetime.min(min_value), actual_value)

    with then:
        assert result.get_errors() == [
            MinValueValidationError(PathHolder(), actual_value, min_value)
        ]


@pytest.mark.parametrize("value", [
    datetime(2023, 6, 1),
    datetime(2023, 12, 31),
])
def test_datetime_max_value_validation(value: datetime):
    with when:
        result = validate(schema.datetime.max(datetime(2023, 12, 31)), value)

    with then:
        assert result.get_errors() == []


def test_datetime_max_value_validation_error():
    with given:
        max_value = datetime(2023, 12, 31)
        actual_value = datetime(2024, 1, 1)

    with when:
        result = validate(schema.datetime.max(max_value), actual_value)

    with then:
        assert result.get_errors() == [
            MaxValueValidationError(PathHolder(), actual_value, max_value)
        ]


@pytest.mark.parametrize("value", [
    datetime(2023, 1, 1),
    datetime(2023, 6, 1),
    datetime(2023, 12, 31),
])
def test_datetime_min_max_value_validation(value: datetime):
    with when:
        result = validate(
            schema.datetime.min(datetime(2023, 1, 1)).max(datetime(2023, 12, 31)),
            value,
        )

    with then:
        assert result.get_errors() == []


def test_datetime_min_max_greater_value_validation_error():
    with given:
        min_value = datetime(2023, 1, 1)
        max_value = datetime(2023, 12, 31)
        actual_value = datetime(2024, 1, 1)

    with when:
        result = validate(schema.datetime.min(min_value).max(max_value), actual_value)

    with then:
        assert result.get_errors() == [
            MaxValueValidationError(PathHolder(), actual_value, max_value)
        ]


def test_datetime_min_max_less_value_validation_error():
    with given:
        min_value = datetime(2023, 1, 1)
        max_value = datetime(2023, 12, 31)
        actual_value = datetime(2022, 12, 31)

    with when:
        result = validate(schema.datetime.min(min_value).max(max_value), actual_value)

    with then:
        assert result.get_errors() == [
            MinValueValidationError(PathHolder(), actual_value, min_value)
        ]
