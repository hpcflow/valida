import pytest

from valida.casting import cast_string_to_bool
from valida.conditions import Value
from valida.datapath import DataPath
from valida.rules import Rule


@pytest.mark.parametrize("datum", ["hello", "", 0, 3.14, False, None, ...])
def test_empty_path_matches_scalar(datum):
    rule = Rule(path=[], condition=Value.dtype.equal_to(type(datum)))
    result = rule.test(datum)
    assert result.tested and result.is_valid
    assert result.sub_data == [(datum, ())]
    assert result.num_failures == 0


def test_empty_path_scalar_failure():
    result = Rule([], Value.dtype.eq(str)).test(42)
    assert result.tested and not result.is_valid
    assert result.failures[0].path == ()
    assert result.failures[0].value == 42
    assert result.failures[0].reasons


def test_empty_path_scalar_cast():
    rule = Rule([], Value.dtype.eq(bool), cast={str: cast_string_to_bool})
    assert rule.test("false").data is False
    assert rule.test("true").is_valid
    assert not rule.test("invalid").is_valid


def test_empty_path_scalar_length():
    assert Rule(DataPath().length(), Value.eq(0)).test("").is_valid


def test_nonempty_path_still_requires_a_container():
    with pytest.raises(TypeError):
        Rule([0], Value.eq("h")).test("hello")


def test_empty_path_requires_explicit_data():
    with pytest.raises(ValueError):
        DataPath().get_data()
