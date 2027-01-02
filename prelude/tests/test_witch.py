#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3317fc92

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_witch.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Witch: conversions between types, many of them from the witch package's own tests."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
    _coconut_pop_path = False
    _coconut_other_header = None
    if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
        # (when the header in sys.modules is another package's, compiled by another version of Coconut or with other options,
        #  use the header that was already loaded for this package if there is one, since running it again would give
        #  this module different built-ins than the rest of its package, and put the other package's header back afterwards)
        _coconut_other_header = _coconut_cached__coconut__
        if _coconut_other_header is not None:
            _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_other_header
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_loaded_header = _coconut_headers.get(_coconut_header_info, _coconut_headers.get(_coconut_file_dir))
        if _coconut_loaded_header is not None:
            _coconut_sys.modules['__coconut__'] = _coconut_loaded_header
        else:
            _coconut_sys.modules.pop('__coconut__', None)
            _coconut_sys.path.insert(0, _coconut_file_dir)
            _coconut_pop_path = True
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
            if not _coconut_module_name:
                _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
                if not (_coconut_module_name[:1].isalpha() and _coconut_module_name.replace("_", "").isalnum() and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py"))):
                    _coconut_module_name = None
            if _coconut_module_name:
                _coconut_full_module_name = str(_coconut_module_name + ".__coconut__")
                import __coconut__ as _coconut__coconut__
                _coconut__coconut__.__name__ = _coconut_full_module_name
                for _coconut_v in vars(_coconut__coconut__).values():
                    if getattr(_coconut_v, "__module__", None) == '__coconut__':
                        try:
                            _coconut_v.__module__ = _coconut_full_module_name
                        except AttributeError:
                            _coconut_v_type = type(_coconut_v)
                            if getattr(_coconut_v_type, "__module__", None) == '__coconut__':
                                _coconut_v_type.__module__ = _coconut_full_module_name
                _coconut_sys.modules[_coconut_full_module_name] = _coconut__coconut__
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
if not TYPE_CHECKING:
    if _coconut_pop_path:
        _coconut_sys.path.pop(0)
        _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
        if _coconut_loaded_header is not None:
            _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
            _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
            _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
    if _coconut_other_header is not None:
        _coconut_sys.modules['__coconut__'] = _coconut_other_header
if not TYPE_CHECKING:
    try:
        __file__ = _coconut_os.path.abspath(__file__) if __file__ else __file__
    except NameError:
        pass
    else:
        if __file__ and '__coconut_cache__' in __file__:
            _coconut_file_comps = []
            while __file__:
                __file__, _coconut_file_comp = _coconut_os.path.split(__file__)
                if not _coconut_file_comp:
                    _coconut_file_comps.append(__file__)
                    break
                if _coconut_file_comp != '__coconut_cache__':
                    _coconut_file_comps.append(_coconut_file_comp)
            __file__ = _coconut_os.path.join(*reversed(_coconut_file_comps))

# Compiled Coconut: -----------------------------------------------------------



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from fractions import Fraction  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude.base.newtype import Wrapper  #8 (line in Coconut source)
from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Exception import LossOfPrecision  #10 (line in Coconut source)
from prelude.Control.Exception import Overflow  #10 (line in Coconut source)
from prelude.Control.Exception import Underflow  #10 (line in Coconut source)
from prelude.Data.Either import isLeft  #11 (line in Coconut source)
from prelude.Data.Fixed import Centi  #12 (line in Coconut source)
from prelude.Data.Fixed import Deci  #12 (line in Coconut source)
from prelude.Data.Fixed import Pico  #12 (line in Coconut source)
from prelude.Data.Int import Int8  #13 (line in Coconut source)
from prelude.Data.Int import Int16  #13 (line in Coconut source)
from prelude.Data.Int import Int32  #13 (line in Coconut source)
from prelude.Data.Int import Int64  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #14 (line in Coconut source)
from prelude.Data.Monoid import All  #15 (line in Coconut source)
from prelude.Data.Monoid import Any  #15 (line in Coconut source)
from prelude.Data.Monoid import Dual  #15 (line in Coconut source)
from prelude.Data.Monoid import Endo  #15 (line in Coconut source)
from prelude.Data.Monoid import First  #15 (line in Coconut source)
from prelude.Data.Monoid import Sum  #15 (line in Coconut source)
from prelude.Data.Sequence import Seq  #16 (line in Coconut source)
from prelude.Data.Time.Calendar import CalendarDiffDays  #17 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #17 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfWeek  #17 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import UniversalTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock.System import SystemTime  #26 (line in Coconut source)
from prelude.Data.Time.LocalTime import CalendarDiffTime  #27 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #27 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #27 (line in Coconut source)
from prelude.Data.Time.LocalTime import ZonedTime  #27 (line in Coconut source)
from prelude.Data.Time.LocalTime import hoursToTimeZone  #27 (line in Coconut source)
from prelude.Data.Word import Word  #34 (line in Coconut source)
from prelude.Data.Word import Word8  #34 (line in Coconut source)
from prelude.Data.Word import Word16  #34 (line in Coconut source)
from prelude.Data.Word import Word32  #34 (line in Coconut source)
from prelude.Data.Word import Word64  #34 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #35 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Witch")  # NOQA (all of it is tested)  #36 (line in Coconut source)
from prelude.Witch import *  # NOQA (all of it is tested)  #36 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #36 (line in Coconut source)
from prelude.tests.helpers import raised  #37 (line in Coconut source)


_INF = float("inf")  #40 (line in Coconut source)
_MAX = 2**53 - 1  #41 (line in Coconut source)

_INTS: _coconut.typing.Sequence[T.Any] = [  #43 (line in Coconut source)
    Int8, Int16, Int32, Int64, Word8, Word16, Word32, Word64, Word, Natural, int]  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


def _range(tp: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #48 (line in Coconut source)
    """The least and greatest values to try of a type of ints."""  #49 (line in Coconut source)
    return (  #50 (line in Coconut source)
        (-10**30, 10**30) if tp is int  #51 (line in Coconut source)
        else (0, 10**30) if tp is Natural  #52 (line in Coconut source)
        else (int(tp.__minBound__()), int(tp.__maxBound__())))  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_range)  #48 (line in Coconut source)


@pytest.mark.parametrize("target", _INTS, ids=((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__")))  #57 (line in Coconut source)
@pytest.mark.parametrize("source", _INTS, ids=((lambda _coconut_obj: _coconut_obj.__name__) if TYPE_CHECKING else _coconut.operator.attrgetter("__name__")))  #58 (line in Coconut source)
@_coconut_lazy_annotated  #59 (line in Coconut source)
def test_ints(source: T.Any, target: T.Any) -> None:  #59 (line in Coconut source)
    """A conversion between ints always works just when the target has all of the source's values."""  #60 (line in Coconut source)
    low, high = _range(source)  #61 (line in Coconut source)
    to_low, to_high = _range(target)  #62 (line in Coconut source)
    samples = [n for n in (low, -1, 0, 1, 100, high) if low <= n <= high]  #63 (line in Coconut source)
    results = [tryInto(target, source(n)) for n in samples]  #64 (line in Coconut source)
    assert [  #65 (line in Coconut source)
        isLeft(r) == (not to_low <= n <= to_high)  #66 (line in Coconut source)
        and (isLeft(r) or r == Right(target(n)) and all((type(y) is target for y in r)))  #67 (line in Coconut source)
        for n, r in zip(samples, results)  #68 (line in Coconut source)
        ] == [True,] * len(samples)  #69 (line in Coconut source)
    total = raised(lambda: into(target, source(0))) is None  #70 (line in Coconut source)
    assert total == (to_low <= low and high <= to_high)  #71 (line in Coconut source)



def test_floats() -> None:  #74 (line in Coconut source)
    assert (into(float, Int8(-128)), into(float, Word32(2**32 - 1))) == (  #75 (line in Coconut source)
        -128.0,  #76 (line in Coconut source)
        4294967295.0)  #77 (line in Coconut source)
    assert tryInto(float, _MAX) == Right(float(_MAX))  #79 (line in Coconut source)
    assert isLeft(tryInto(float, _MAX + 1)) and isLeft(tryInto(float, -_MAX - 1))  #80 (line in Coconut source)
    assert tryInto(int, float(_MAX)) == Right(_MAX)  #81 (line in Coconut source)
    assert (  #82 (line in Coconut source)
        [isLeft(tryInto(int, x)) for x in (_MAX + 1.0, 0.5, float("nan"), _INF, -_INF)]  #83 (line in Coconut source)
        == [True,] * 5)  #84 (line in Coconut source)
    assert [tryInto(Word8, x) for x in (0.0, 255.0)] == [  #86 (line in Coconut source)
        Right(Word8(0)),  #87 (line in Coconut source)
        Right(Word8(255))]  #88 (line in Coconut source)
    assert (  #90 (line in Coconut source)
        [isLeft(tryInto(Word8, x)) for x in (256.0, -1.0, 0.5, float("nan"), _INF)]  #91 (line in Coconut source)
        == [True,] * 5)  #92 (line in Coconut source)
    assert tryInto(Natural, 3.0) == Right(Natural(3)) and isLeft(tryInto(Natural, -1.0))  #94 (line in Coconut source)
    assert into(complex, 1.5) == 1.5 + 0j  #95 (line in Coconut source)
    assert tryInto(float, 1.5 + 0j) == Right(1.5) and isLeft(tryInto(float, 1j))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_floats)  #74 (line in Coconut source)


def test_fractions() -> None:  #99 (line in Coconut source)
    assert tryInto(Fraction, 0.1) == Right(Fraction(1, 10))  #100 (line in Coconut source)
    assert tryInto(Fraction, -1.5e-3) == Right(Fraction(-3, 2000))  #101 (line in Coconut source)
    assert (  #102 (line in Coconut source)
        into(Fraction, Int8(3)) == Fraction(3)  #103 (line in Coconut source)
        and type(into(Fraction, Int8(3))) is Fraction)  #104 (line in Coconut source)
    assert tryInto(int, Fraction(6, 2)) == Right(3) and isLeft(  #106 (line in Coconut source)
        tryInto(int, Fraction(1, 2)))  #107 (line in Coconut source)
    assert into(float, Fraction(1, 4)) == 0.25  #109 (line in Coconut source)
    assert into(float, Fraction(-10**400)) == -_INF  #110 (line in Coconut source)
    assert tryInto(Deci, Fraction(1, 10)) == Right(Deci(0.1))  #111 (line in Coconut source)
    assert isLeft(tryInto(Deci, Fraction(1, 100)))  #112 (line in Coconut source)
    assert into(Centi, 3) == Centi(3)  #113 (line in Coconut source)
    assert into(Fraction, Centi(1.25)) == Fraction(5, 4)  #114 (line in Coconut source)
    assert tryInto(int, Centi(2)) == Right(2) and isLeft(tryInto(int, Centi(2.5)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_fractions)  #99 (line in Coconut source)


def test_newtypes() -> None:  #118 (line in Coconut source)
    assert into(Sum[int], 3) == Sum(3) and into(int, Sum(3)) == 3  #119 (line in Coconut source)
    assert into(Dual, "a") == Dual("a") and into(str, Dual("a")) == "a"  #120 (line in Coconut source)
    assert into(All, True) == All(True) and into(bool, Any(False)) is False  #121 (line in Coconut source)
    assert (  #122 (line in Coconut source)
        into(First, Just(1)) == First(Just(1))  #123 (line in Coconut source)
        and into(Maybe[int], First(nothing)) == nothing)  #124 (line in Coconut source)
    assert into(Endo, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))).appEndo(2) == 3  #126 (line in Coconut source)
    # only if what's in it is right:
    assert "no From instance" in str(raised(lambda: into(str, Sum(3))))  #128 (line in Coconut source)
    assert "no From instance" in str(raised(lambda: into(Sum[str], 3)))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newtypes)  #118 (line in Coconut source)


def test_containers() -> None:  #132 (line in Coconut source)
    assert tryInto(NonEmpty, [1, 2]) == Right(NonEmpty(1, [2,])) and isLeft(  #133 (line in Coconut source)
        tryInto(NonEmpty, []))  #134 (line in Coconut source)
    assert into(list, NonEmpty(1, [2,])) == [1, 2]  #136 (line in Coconut source)
    assert into(frozenset, [1, 2, 1]) == frozenset({1, 2})  #137 (line in Coconut source)
    assert into(list, frozenset({3, 1, 2})) == [1, 2, 3]  #138 (line in Coconut source)
    pairs = [("b", 2), ("a", 1)]  #139 (line in Coconut source)
    assert into(frozendict, pairs) == {"a": 1, "b": 2} == into(dict, pairs)  #140 (line in Coconut source)
    assert (  #141 (line in Coconut source)
        into(list, {"b": 2, "a": 1})  #142 (line in Coconut source)
        == [("a", 1), ("b", 2)]  #143 (line in Coconut source)
        == into(list, frozendict(pairs)))  #144 (line in Coconut source)
    assert into(Seq, [1, 2]) == Seq(1, 2) and into(list, Seq(1, 2)) == [1, 2]  #146 (line in Coconut source)
    assert into(str, ["a", "b"]) == "ab" and into(list, "ab") == ["a", "b"]  #147 (line in Coconut source)
    # nothing to do:
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #149 (line in Coconut source)
    assert into(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0], [1,]) == [1,] and into(Maybe[int], Just(1)) == Just(1)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_containers)  #132 (line in Coconut source)


def test_times() -> None:  #152 (line in Coconut source)
    assert into(Day, 0) == Day(0) and into(int, Day(5)) == 5  #153 (line in Coconut source)
    assert into(DayOfWeek, Day(0)) == into(DayOfWeek, Day(7))  #154 (line in Coconut source)
    assert (  #155 (line in Coconut source)
        into(Fraction, UniversalTime(Fraction(1, 2)))  #156 (line in Coconut source)
        == Fraction(1, 2)  #157 (line in Coconut source)
        == into(UniversalTime, Fraction(1, 2)).getModJulianDate)  #158 (line in Coconut source)
    assert (  #160 (line in Coconut source)
        into(DiffTime, Pico(1.5)) == secondsToDiffTime(1.5)  #161 (line in Coconut source)
        and into(Pico, secondsToDiffTime(1.5)) == Pico(1.5))  #162 (line in Coconut source)
    assert into(NominalDiffTime, Pico(1)) == secondsToNominalDiffTime(1)  #164 (line in Coconut source)
    assert into(Pico, secondsToNominalDiffTime(0.25)) == Pico(0.25)  #165 (line in Coconut source)
    epoch = UTCTime(Day(40587), secondsToDiffTime(0))  #166 (line in Coconut source)
    assert into(NominalDiffTime, SystemTime(1, 0)) == secondsToNominalDiffTime(1)  #167 (line in Coconut source)
    assert into(NominalDiffTime, epoch) == secondsToNominalDiffTime(0)  #168 (line in Coconut source)
    assert (  #169 (line in Coconut source)
        into(UTCTime, secondsToNominalDiffTime(0))  #170 (line in Coconut source)
        == epoch  #171 (line in Coconut source)
        == into(UTCTime, SystemTime(0, 0)))  #172 (line in Coconut source)
    assert into(SystemTime, epoch) == SystemTime(0, 0)  #174 (line in Coconut source)
    assert (  #175 (line in Coconut source)
        into(TimeOfDay, secondsToDiffTime(3661))  #176 (line in Coconut source)
        == TimeOfDay(1, 1, 1)  #177 (line in Coconut source)
        == into(TimeOfDay, Fraction(3661, 86400)))  #178 (line in Coconut source)
    assert into(DiffTime, TimeOfDay(1, 1, 1)) == secondsToDiffTime(3661)  #180 (line in Coconut source)
    assert into(Fraction, TimeOfDay(12, 0, 0)) == Fraction(1, 2)  #181 (line in Coconut source)
    assert into(CalendarDiffTime, CalendarDiffDays(0, 1)) == CalendarDiffTime(  #182 (line in Coconut source)
        0, secondsToNominalDiffTime(86400))  #183 (line in Coconut source)
    assert into(CalendarDiffTime, secondsToNominalDiffTime(1)) == CalendarDiffTime(  #185 (line in Coconut source)
        0, secondsToNominalDiffTime(1))  #186 (line in Coconut source)
    assert (  #188 (line in Coconut source)
        into(  #189 (line in Coconut source)
            UTCTime,  #190 (line in Coconut source)
            ZonedTime(LocalTime(Day(40587), TimeOfDay(1, 0, 0)), hoursToTimeZone(1)))  #191 (line in Coconut source)
        == epoch)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_times)  #152 (line in Coconut source)


def test_encodings() -> None:  #197 (line in Coconut source)
    text = "aé日😀"  #198 (line in Coconut source)
    assert into(UTF_8, text) == UTF_8(text.encode())  #199 (line in Coconut source)
    unicode: _coconut.typing.Sequence[T.Any] = [UTF_8, UTF_16LE, UTF_16BE, UTF_32LE, UTF_32BE]  #200 (line in Coconut source)
    assert [tryInto(str, into(tp, text)) for tp in unicode] == [Right(text),] * 5  #201 (line in Coconut source)
    assert [into(tp, "$").unTagged for tp in unicode] == [  #202 (line in Coconut source)
        b"\x24", b"\x24\0", b"\0\x24", b"\x24\0\0\0", b"\0\0\0\x24"]  #203 (line in Coconut source)
    assert [isLeft(tryInto(str, tp(b"\xff"))) for tp in unicode] == [True,] * 5  #205 (line in Coconut source)
    assert into(UTF_8, "\ud800") == UTF_8("\ufffd".encode())  #206 (line in Coconut source)
    assert tryInto(ISO_8859_1, "é") == Right(ISO_8859_1(b"\xe9")) and isLeft(  #207 (line in Coconut source)
        tryInto(ISO_8859_1, "日"))  #208 (line in Coconut source)
    assert into(str, ISO_8859_1(b"\xe9")) == "é"  #210 (line in Coconut source)
    assert into(bytes, UTF_8(b"a")) == b"a" and into(UTF_8, b"a") == UTF_8(b"a")  #211 (line in Coconut source)


# Conversions of one's own:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encodings)  #197 (line in Coconut source)


class Name(_coconut.NamedTuple("Name", [("text", 'str')])):  #217 (line in Coconut source)
    __slots__ = ()  #217 (line in Coconut source)
    _coconut_is_data = True  #217 (line in Coconut source)
    __match_args__ = ('text',)  #217 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #217 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #217 (line in Coconut source)
    def __eq__(self, other):  #217 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #217 (line in Coconut source)
    def __hash__(self):  #217 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #217 (line in Coconut source)
    if not TYPE_CHECKING:  #217 (line in Coconut source)
        text: str  #217 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #217 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #217 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #217 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #217 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #217 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #217 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #217 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #217 (line in Coconut source)


@From  #220 (line in Coconut source)
@_coconut_lazy_annotated  #221 (line in Coconut source)
def _name_to_text(name: Name) -> str:  #221 (line in Coconut source)
    return name.text  #221 (line in Coconut source)



@TryFrom  #224 (line in Coconut source)
@_coconut_tco  #225 (line in Coconut source)
@_coconut_lazy_annotated  #225 (line in Coconut source)
def _text_to_name(text: str) -> Maybe[Name]:  #225 (line in Coconut source)
    if text:  #225 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Name(text))  #225 (line in Coconut source)
    return nothing  #225 (line in Coconut source)



class Age(_coconut.NamedTuple("Age", [("years", 'int')])):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ('years',)  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        years: int  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (years,) = _coconut.data_field_getters(1)  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('years',))  #228 (line in Coconut source)


@TryFrom  #231 (line in Coconut source)
@_coconut_tco  #232 (line in Coconut source)
@_coconut_lazy_annotated  #232 (line in Coconut source)
def _int_to_age(n: int) -> Either[Exception, Age]:  #232 (line in Coconut source)
    if n < 0:  #233 (line in Coconut source)
        return _coconut_tail_call_of(Left)(ValueError("nobody is that young"))  #233 (line in Coconut source)
    return _coconut_tail_call_of(Right)(Age(n))  #233 (line in Coconut source)



class Meters(_coconut.NamedTuple("Meters", [("getMeters", 'float')]), Wrapper):  #236 (line in Coconut source)
    __slots__ = ()  #236 (line in Coconut source)
    _coconut_is_data = True  #236 (line in Coconut source)
    __match_args__ = ('getMeters',)  #236 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #236 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #236 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #236 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
    def __eq__(self, other):  #236 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #236 (line in Coconut source)
    def __hash__(self):  #236 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #236 (line in Coconut source)
    if not TYPE_CHECKING:  #236 (line in Coconut source)
        getMeters: float  #236 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getMeters,) = _coconut.data_field_getters(1)  #236 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #236 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #236 (line in Coconut source)
        __iter_getitem__ = None  #236 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getMeters',))  #236 (line in Coconut source)


def test_declared() -> None:  #239 (line in Coconut source)
    assert into(str, Name("Ada")) == "Ada"  #240 (line in Coconut source)
    assert tryInto(Name, "Ada") == Right(Name("Ada")) and isLeft(tryInto(Name, ""))  #241 (line in Coconut source)
    assert tryInto(Age, 3) == Right(Age(3)) == tryInto(Age, Int8(3))  #242 (line in Coconut source)
    assert into(Meters, 1.5) == Meters(1.5) and into(float, Meters(1.5)) == 1.5  #243 (line in Coconut source)
    # what's declared can still be called:
    assert _name_to_text(Name("Bo")) == "Bo"  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_declared)  #239 (line in Coconut source)


def test_errors() -> None:  #248 (line in Coconut source)
    def failure(result: T.Any) -> T.Any:  #249 (line in Coconut source)
        _coconut_case_match_to_0 = result  #249 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #250 (line in Coconut source)
        if TYPE_CHECKING:  #250 (line in Coconut source)
            _coconut_match_set_name_exc = _coconut.unmatched  #250 (line in Coconut source)
            exc = _coconut.unmatched  #250 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #250 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #250 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #250 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_0[0]  #250 (line in Coconut source)
                _coconut_case_match_check_0 = True  #250 (line in Coconut source)
        if _coconut_case_match_check_0:  #250 (line in Coconut source)
            exc = _coconut_match_set_name_exc  #250 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #250 (line in Coconut source)
            return exc  #250 (line in Coconut source)
        return None  #251 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure, None, lambda: {"T": lambda: T})  #249 (line in Coconut source)


    failed = failure(tryInto(Age, -1))  #253 (line in Coconut source)
    assert (failed.source, failed.target) == (-1, Age)  #254 (line in Coconut source)
    assert str(failed) == "can't convert -1 to Age: nobody is that young"  #255 (line in Coconut source)
    assert str(failure(tryInto(Name, ""))) == 'can\'t convert "" to Name'  #256 (line in Coconut source)
    causes = [  #257 (line in Coconut source)
        type(failure(tryInto(tp, x)).exception.x)  #258 (line in Coconut source)
        for tp, x in (  #259 (line in Coconut source)
            (Natural, -1),  #260 (line in Coconut source)
            (float, 10**20),  #261 (line in Coconut source)
            (float, -10**20),  #262 (line in Coconut source)
            (Fraction, float("nan")))]  #263 (line in Coconut source)
    assert causes == [Underflow, Overflow, Underflow, LossOfPrecision]  #266 (line in Coconut source)
    assert failure(tryInto(Int8, 200)).exception == nothing  #267 (line in Coconut source)
    assert (isinstance)(raised(lambda: unsafeInto(Age, -1)), TryFromException)  #268 (line in Coconut source)
    assert unsafeInto(Int8, 100) == Int8(100)  #269 (line in Coconut source)
    assert "it can fail, so use tryInto" in str(raised(lambda: into(Name, "Ada")))  #270 (line in Coconut source)
    assert "no TryFrom instance from Integer to Name" in str(  #271 (line in Coconut source)
        raised(lambda: tryInto(Name, 3)))  #272 (line in Coconut source)
    assert "no From instance from Bool" in str(raised(lambda: into(int, True)))  #274 (line in Coconut source)
    moved = (  #275 (line in Coconut source)
        (withTarget)(str,  #278 (line in Coconut source)
        (withSource)("x", failed)))  #277 (line in Coconut source)
    assert (moved.source, moved.target, moved.exception) == ("x", str, failed.exception)  #280 (line in Coconut source)
    no_types: T.Any = ident  #281 (line in Coconut source)
    assert "one argument" in str(raised(lambda: From(no_types)))  #282 (line in Coconut source)
    no_maybe: T.Any = _name_to_text  #283 (line in Coconut source)
    assert "returns a Maybe" in str(raised(lambda: TryFrom(no_maybe)))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #248 (line in Coconut source)


def test_combinators() -> None:  #287 (line in Coconut source)
    assert over(int, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), Sum(2)) == Sum(3)  #288 (line in Coconut source)
    assert via(int, Fraction, Int8(3)) == Fraction(3)  #289 (line in Coconut source)
    assert tryVia(int, Int8, 3.0) == Right(Int8(3))  #290 (line in Coconut source)
    failures = [  #291 (line in Coconut source)
        (exc.source, exc.target)  #292 (line in Coconut source)
        for r in (tryVia(int, Int8, 3.5), tryVia(int, Int8, 300.0))  #293 (line in Coconut source)
        if (isinstance)(r, Left)  #294 (line in Coconut source)
        for exc in [T.cast(T.Any, r)[0],]]  #295 (line in Coconut source)
    assert failures == [(3.5, Int8), (300.0, Int8)]  #297 (line in Coconut source)


# Data types of the same shape:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combinators)  #287 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #303 (line in Coconut source)
    __slots__ = ()  #303 (line in Coconut source)
    if TYPE_CHECKING:  #303 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Rectangle]], ...]]'  #303 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #303 (line in Coconut source)
    else:  #303 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Rectangle')  #303 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #303 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("radius", 'Int8')]), _coconut.union_variant):  #304 (line in Coconut source)
    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ('radius',)  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        radius: Int8  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (radius,) = _coconut.data_field_getters(1)  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('radius',))  #304 (line in Coconut source)
class Rectangle(_coconut_union_Shape, _coconut.NamedTuple("Rectangle", [("width", 'Int8'), ("height", 'Int8')]), _coconut.union_variant):  #305 (line in Coconut source)
    __slots__ = ()  #305 (line in Coconut source)
    _coconut_is_data = True  #305 (line in Coconut source)
    __match_args__ = ('width', 'height')  #305 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #305 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #305 (line in Coconut source)
    def __eq__(self, other):  #305 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #305 (line in Coconut source)
    def __hash__(self):  #305 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #305 (line in Coconut source)
    if not TYPE_CHECKING:  #305 (line in Coconut source)
        width: Int8  #305 (line in Coconut source)
        height: Int8  #305 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #305 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #305 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #305 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #305 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #305 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, height,) = _coconut.data_field_getters(2)  #305 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #305 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'height'))  #305 (line in Coconut source)


if TYPE_CHECKING:  #303 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = Circle | Rectangle  #303 (line in Coconut source)
else:  #303 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Rectangle)  #303 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #303 (line in Coconut source)
    Shape = _coconut_union_Shape  #303 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #308 (line in Coconut source)
class _coconut_union_Area(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #308 (line in Coconut source)
    __slots__ = ()  #308 (line in Coconut source)
    if TYPE_CHECKING:  #308 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Area[_coconut.typing.Any]], ...]]'  #308 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Area[_coconut.typing.Any]]]'  #308 (line in Coconut source)
    else:  #308 (line in Coconut source)
        _coconut_union_variants = ('Round', 'Square')  #308 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Area = _coconut.class_named(_coconut_py_str('Area'))(_coconut_union_Area)  #308 (line in Coconut source)
if TYPE_CHECKING:  #309 (line in Coconut source)
    class _coconut_data_fields_Round(_coconut.typing.Tuple['_coconut_typevar_A_0'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #309 (line in Coconut source)
        __match_args__ = ('by',)  #309 (line in Coconut source)
        def __new__(cls, by: '_coconut_typevar_A_0'):  #309 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #309 (line in Coconut source)
        @_coconut.property  #309 (line in Coconut source)
        def by(self) -> '_coconut_typevar_A_0':  #309 (line in Coconut source)
            raise _coconut.NotImplementedError()  #309 (line in Coconut source)
else:  #309 (line in Coconut source)
    class _coconut_data_fields_Round(_coconut.NamedTuple("Round", [("by", '_coconut_typevar_A_0')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #309 (line in Coconut source)
        __slots__ = ()  #309 (line in Coconut source)
class Round(_coconut_union_Area[_coconut_typevar_A_0], _coconut_data_fields_Round[_coconut_typevar_A_0], _coconut.union_variant):  #309 (line in Coconut source)
    __slots__ = ()  #309 (line in Coconut source)
    _coconut_is_data = True  #309 (line in Coconut source)
    __match_args__ = ('by',)  #309 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #309 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #309 (line in Coconut source)
    def __eq__(self, other):  #309 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #309 (line in Coconut source)
    def __hash__(self):  #309 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #309 (line in Coconut source)
    if not TYPE_CHECKING:  #309 (line in Coconut source)
        by: _coconut_typevar_A_0  #309 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #309 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #309 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #309 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #309 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #309 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #309 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (by,) = _coconut.data_field_getters(1)  #309 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #309 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('by',))  #309 (line in Coconut source)
if TYPE_CHECKING:  #310 (line in Coconut source)
    class _coconut_data_fields_Square(_coconut.typing.Tuple['_coconut_typevar_A_0', 'int'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #310 (line in Coconut source)
        __match_args__ = ('x', 'y')  #310 (line in Coconut source)
        def __new__(cls, x: '_coconut_typevar_A_0', y: 'int'):  #310 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #310 (line in Coconut source)
        @_coconut.property  #310 (line in Coconut source)
        def x(self) -> '_coconut_typevar_A_0':  #310 (line in Coconut source)
            raise _coconut.NotImplementedError()  #310 (line in Coconut source)
        @_coconut.property  #310 (line in Coconut source)
        def y(self) -> 'int':  #310 (line in Coconut source)
            raise _coconut.NotImplementedError()  #310 (line in Coconut source)
else:  #310 (line in Coconut source)
    class _coconut_data_fields_Square(_coconut.NamedTuple("Square", [("x", '_coconut_typevar_A_0'), ("y", 'int')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #310 (line in Coconut source)
        __slots__ = ()  #310 (line in Coconut source)
class Square(_coconut_union_Area[_coconut_typevar_A_0], _coconut_data_fields_Square[_coconut_typevar_A_0], _coconut.union_variant):  #310 (line in Coconut source)
    __slots__ = ()  #310 (line in Coconut source)
    _coconut_is_data = True  #310 (line in Coconut source)
    __match_args__ = ('x', 'y')  #310 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #310 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #310 (line in Coconut source)
    def __eq__(self, other):  #310 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #310 (line in Coconut source)
    def __hash__(self):  #310 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #310 (line in Coconut source)
    if not TYPE_CHECKING:  #310 (line in Coconut source)
        x: _coconut_typevar_A_0  #310 (line in Coconut source)
        y: int  #310 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #310 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #310 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #310 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #310 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #310 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #310 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #310 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #310 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #310 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    Area: _coconut.typing.TypeAlias = _coconut.typing.Union[Round[_coconut_typevar_A_0], Square[_coconut_typevar_A_0]]  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    _coconut_union_Area.__union_variants__ = (Round, Square)  #308 (line in Coconut source)
    _coconut_union_Area.__union__ = _coconut_union_Area  #308 (line in Coconut source)
    Area = _coconut_union_Area  #308 (line in Coconut source)

class Pair1(_coconut.NamedTuple("Pair1", [("a", 'Int8'), ("name", 'Name')])):  #313 (line in Coconut source)
    __slots__ = ()  #313 (line in Coconut source)
    _coconut_is_data = True  #313 (line in Coconut source)
    __match_args__ = ('a', 'name')  #313 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #313 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #313 (line in Coconut source)
    def __eq__(self, other):  #313 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #313 (line in Coconut source)
    def __hash__(self):  #313 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #313 (line in Coconut source)
    if not TYPE_CHECKING:  #313 (line in Coconut source)
        a: Int8  #313 (line in Coconut source)
        name: Name  #313 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #313 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #313 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #313 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #313 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #313 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (a, name,) = _coconut.data_field_getters(2)  #313 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #313 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('a', 'name'))  #313 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #314 (line in Coconut source)
if TYPE_CHECKING:  #314 (line in Coconut source)
    class _coconut_data_fields_Pair2(_coconut.typing.Tuple['_coconut_typevar_A_1', 'str'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #314 (line in Coconut source)
        __match_args__ = ('first', 'second')  #314 (line in Coconut source)
        def __new__(cls, first: '_coconut_typevar_A_1', second: 'str'):  #314 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #314 (line in Coconut source)
        @_coconut.property  #314 (line in Coconut source)
        def first(self) -> '_coconut_typevar_A_1':  #314 (line in Coconut source)
            raise _coconut.NotImplementedError()  #314 (line in Coconut source)
        @_coconut.property  #314 (line in Coconut source)
        def second(self) -> 'str':  #314 (line in Coconut source)
            raise _coconut.NotImplementedError()  #314 (line in Coconut source)
else:  #314 (line in Coconut source)
    class _coconut_data_fields_Pair2(_coconut.NamedTuple("Pair2", [("first", '_coconut_typevar_A_1'), ("second", 'str')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #314 (line in Coconut source)
        __slots__ = ()  #314 (line in Coconut source)
class Pair2(_coconut_data_fields_Pair2[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #314 (line in Coconut source)
    __slots__ = ()  #314 (line in Coconut source)
    _coconut_is_data = True  #314 (line in Coconut source)
    __match_args__ = ('first', 'second')  #314 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #314 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #314 (line in Coconut source)
    def __eq__(self, other):  #314 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #314 (line in Coconut source)
    def __hash__(self):  #314 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #314 (line in Coconut source)
    if not TYPE_CHECKING:  #314 (line in Coconut source)
        first: _coconut_typevar_A_1  #314 (line in Coconut source)
        second: str  #314 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #314 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #314 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #314 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #314 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #314 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #314 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second,) = _coconut.data_field_getters(2)  #314 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #314 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second'))  #314 (line in Coconut source)


def test_generic() -> None:  #317 (line in Coconut source)
    assert intoGeneric(Pair2[int], Pair1(Int8(1), Name("x"))) == Pair2(1, "x")  #318 (line in Coconut source)
    areas: _coconut.typing.Sequence[T.Any] = [  #319 (line in Coconut source)
        intoGeneric(Area[float], s)  #320 (line in Coconut source)
        for s in (Circle(Int8(2)), Rectangle(Int8(1), Int8(2)))]  #321 (line in Coconut source)
    assert areas == [Round(2.0), Square(1.0, 2)] and type(areas[0].by) is float  #323 (line in Coconut source)
    assert "constructors" in str(raised(lambda: intoGeneric(Pair2[int], Circle(Int8(1)))))  #324 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_generic)  #317 (line in Coconut source)
