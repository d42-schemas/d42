from datetime import datetime, timedelta

from baby_steps import given, then, when
from pytest import raises

from d42 import schema
from d42.declaration import DeclarationError
from d42.declaration.types import DateTimeSchema


def test_datetime_declaration():
    with when:
        sch = schema.datetime

    with then:
        assert isinstance(sch, DateTimeSchema)


def test_datetime_value_declaration():
    with given:
        value = datetime.now()

    with when:
        sch = schema.datetime(value)

    with then:
        assert sch.props.value == value


def test_datetime_invalid_value_type_declaration_error():
    with when, raises(Exception) as exception:
        schema.datetime(timedelta())

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            "`schema.datetime` value must be an instance of 'datetime', "
            "instance of 'timedelta' datetime.timedelta(0) given"
        )


def test_datetime_already_declared_declaration_error():
    with given:
        dt = datetime.now()

    with when, raises(Exception) as exception:
        schema.datetime(dt)(dt)

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == f"`schema.datetime({dt!r})` is already declared"


def test_datetime_min_value_declaration():
    with given:
        min_value = datetime(2023, 1, 1)

    with when:
        sch = schema.datetime.min(min_value)

    with then:
        assert sch.props.min == min_value


def test_datetime_invalid_min_value_type_declaration_error():
    with when, raises(Exception) as exception:
        schema.datetime.min(timedelta())

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            "`schema.datetime` value must be an instance of 'datetime', "
            "instance of 'timedelta' datetime.timedelta(0) given"
        )


def test_datetime_value_already_declared_min_declaration_error():
    with given:
        min_value = datetime(2023, 1, 1)

    with when, raises(Exception) as exception:
        schema.datetime.min(min_value)(datetime(2023, 6, 1))

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            f"`schema.datetime.min({min_value!r})` is already declared"
        )


def test_datetime_min_value_already_declared_less_value_declaration_error():
    with given:
        value = datetime(2023, 6, 1)
        sch = schema.datetime(value)

    with when, raises(Exception) as exception:
        sch.min(datetime(2023, 6, 2))

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            f"`{sch!r}` min value must be less than or equal to {value}, "
            f"{datetime(2023, 6, 2)} given"
        )


def test_datetime_min_value_already_declared_min_declaration_error():
    with given:
        min_value = datetime(2023, 1, 1)

    with when, raises(Exception) as exception:
        schema.datetime.min(min_value).min(datetime(2023, 2, 1))

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            f"`schema.datetime.min({min_value!r})` is already declared"
        )


def test_datetime_max_value_declaration():
    with given:
        max_value = datetime(2023, 12, 31)

    with when:
        sch = schema.datetime.max(max_value)

    with then:
        assert sch.props.max == max_value


def test_datetime_invalid_max_value_type_declaration_error():
    with when, raises(Exception) as exception:
        schema.datetime.max(timedelta())

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            "`schema.datetime` value must be an instance of 'datetime', "
            "instance of 'timedelta' datetime.timedelta(0) given"
        )


def test_datetime_value_already_declared_max_declaration_error():
    with given:
        max_value = datetime(2023, 12, 31)

    with when, raises(Exception) as exception:
        schema.datetime.max(max_value)(datetime(2023, 6, 1))

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            f"`schema.datetime.max({max_value!r})` is already declared"
        )


def test_datetime_max_value_already_declared_greater_value_declaration_error():
    with given:
        value = datetime(2023, 6, 1)
        sch = schema.datetime(value)

    with when, raises(Exception) as exception:
        sch.max(datetime(2023, 5, 31))

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            f"`{sch!r}` max value must be greater than or equal to {value}, "
            f"{datetime(2023, 5, 31)} given"
        )


def test_datetime_max_value_already_declared_max_declaration_error():
    with given:
        max_value = datetime(2023, 12, 31)

    with when, raises(Exception) as exception:
        schema.datetime.max(max_value).max(datetime(2023, 11, 30))

    with then:
        assert exception.type is DeclarationError
        assert str(exception.value) == (
            f"`schema.datetime.max({max_value!r})` is already declared"
        )


def test_datetime_min_max_value_declaration():
    with given:
        min_value, max_value = datetime(2023, 1, 1), datetime(2023, 12, 31)

    with when:
        sch = schema.datetime.min(min_value).max(max_value)

    with then:
        assert sch.props.min == min_value
        assert sch.props.max == max_value


def test_datetime_min_max_with_value_declaration():
    with given:
        value = datetime(2023, 6, 1)
        min_value, max_value = datetime(2023, 1, 1), datetime(2023, 12, 31)

    with when:
        sch = schema.datetime(value).min(min_value).max(max_value)

    with then:
        assert sch.props.value == value
        assert sch.props.min == min_value
        assert sch.props.max == max_value
