#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x50eb54f8

# Compiled with Coconut version 3.4.0-post_dev31
# This file was compiled from ../../prelude-source/tests/test_http_api_data.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for http-api-data, mostly from its documentation's examples."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #3 (line in Coconut source)

from prelude import EQ  #5 (line in Coconut source)
from prelude import LT  #5 (line in Coconut source)
from prelude import Just  #5 (line in Coconut source)
from prelude import Left  #5 (line in Coconut source)
from prelude import Maybe  #5 (line in Coconut source)
from prelude import Either  #5 (line in Coconut source)
from prelude import Ordering  #5 (line in Coconut source)
from prelude import Right  #5 (line in Coconut source)
from prelude import nothing  #5 (line in Coconut source)
from prelude import show  #5 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #6 (line in Coconut source)
from prelude.Data.Fixed import Centi  #7 (line in Coconut source)
from prelude.Data.Int import Int8  #8 (line in Coconut source)
from prelude.Data.Monoid import Sum  #9 (line in Coconut source)
from prelude.Data.Text.Read import hexadecimal  #10 (line in Coconut source)
from prelude.Data.Text.Read import rational  #10 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import Monday  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import DayOfWeek  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #11 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import Month  #12 (line in Coconut source)
from prelude.Data.Time.Calendar.Month import fromYearMonth  #12 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Q1  #13 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import Quarter  #13 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import QuarterOfYear  #13 (line in Coconut source)
from prelude.Data.Time.Calendar.Quarter import fromYearQuarter  #13 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #14 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #14 (line in Coconut source)
from prelude.Data.UUID import UUID  #15 (line in Coconut source)
from prelude.Data.Version import Version  #16 (line in Coconut source)
from prelude.Data.Version import makeVersion  #16 (line in Coconut source)
from prelude.Data.Word import Word8  #17 (line in Coconut source)
from prelude.Numeric.Natural import Natural  #18 (line in Coconut source)
from prelude.Web.FormUrlEncoded import FormOptions  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import fromForm  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import genericFromForm  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import genericToForm  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import lookupMaybe  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import parseAll  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import parseUnique  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import toForm  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import toListStable  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import urlDecodeAsForm  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import urlDecodeForm  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import urlEncodeAsForm  #19 (line in Coconut source)
from prelude.Web.FormUrlEncoded import urlEncodeAsFormStable  #19 (line in Coconut source)
from prelude.Web.HttpApiData import LenientData  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseBoundedHeader  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseBoundedTextData  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseHeader  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseHeaderWithPrefix  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParam  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseQueryParams  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseUrlPiece  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseUrlPieceMaybe  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseUrlPieces  #34 (line in Coconut source)
from prelude.Web.HttpApiData import parseUrlPieceWithPrefix  #34 (line in Coconut source)
from prelude.Web.HttpApiData import readTextData  #34 (line in Coconut source)
from prelude.Web.HttpApiData import toEncodedQueryParam  #34 (line in Coconut source)
from prelude.Web.HttpApiData import toEncodedUrlPiece  #34 (line in Coconut source)
from prelude.Web.HttpApiData import toHeader  #34 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #34 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParams  #34 (line in Coconut source)
from prelude.Web.HttpApiData import toUrlPiece  #34 (line in Coconut source)

from prelude.base.operators import _coconut_op_U3c_U3e  #55 (line in Coconut source)


class _coconut_union_Color(_coconut.union_base):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    if TYPE_CHECKING:  #58 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Red], _coconut.typing.Type[DarkBlue]], ...]]'  #58 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Color]]'  #58 (line in Coconut source)
    else:  #58 (line in Coconut source)
        _coconut_union_variants = ('Red', 'DarkBlue')  #58 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Color'))(_coconut_union_Color)  #58 (line in Coconut source)
class Red(_coconut_union_Color, _coconut.collections.namedtuple("Red", ()), _coconut.union_variant):  #59 (line in Coconut source)
    __slots__ = ()  #59 (line in Coconut source)
    _coconut_is_data = True  #59 (line in Coconut source)
    __match_args__ = ()  #59 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #59 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #59 (line in Coconut source)
    def __eq__(self, other):  #59 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #59 (line in Coconut source)
    def __hash__(self):  #59 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #59 (line in Coconut source)
    if not TYPE_CHECKING:  #59 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #59 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #59 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #59 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #59 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #59 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #59 (line in Coconut source)

class DarkBlue(_coconut_union_Color, _coconut.collections.namedtuple("DarkBlue", ()), _coconut.union_variant):  #60 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ()  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)



if TYPE_CHECKING:  #58 (line in Coconut source)
    Color = Red | DarkBlue  #58 (line in Coconut source)
else:  #58 (line in Coconut source)
    _coconut_union_Color.__union_variants__ = (Red, DarkBlue)  #58 (line in Coconut source)
    _coconut_union_Color.__union__ = _coconut_union_Color  #58 (line in Coconut source)
    Color = _coconut_union_Color  #58 (line in Coconut source)

class UserId(_coconut.typing.NamedTuple("UserId", [("n", 'int')])):  #63 (line in Coconut source)
    __slots__ = ()  #63 (line in Coconut source)
    _coconut_is_data = True  #63 (line in Coconut source)
    __match_args__ = ('n',)  #63 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #63 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #63 (line in Coconut source)
    def __eq__(self, other):  #63 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #63 (line in Coconut source)
    def __hash__(self):  #63 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #63 (line in Coconut source)
    if not TYPE_CHECKING:  #63 (line in Coconut source)
        n: int  #63 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #63 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #63 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #63 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #63 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #63 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #63 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #63 (line in Coconut source)

    def __toUrlPiece__(self) -> str:  #64 (line in Coconut source)
        return f"u{self.n}"  #64 (line in Coconut source)


    @staticmethod  #66 (line in Coconut source)
    def __parseUrlPiece__(s: str) -> Either[str, UserId]:  #67 (line in Coconut source)
        return (fmap)(UserId, parseUrlPieceWithPrefix(int, "u", s))  #67 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #67 (line in Coconut source)

if TYPE_CHECKING:  #70 (line in Coconut source)
    MaybeInt = _coconut.TypeAliasType("MaybeInt", 'Maybe[int]')  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    MaybeInt = _coconut_type_alias('MaybeInt', 'Maybe[int]', _coconut.globals())  #70 (line in Coconut source)

if TYPE_CHECKING:  #71 (line in Coconut source)
    IntOrBool = _coconut.TypeAliasType("IntOrBool", 'Either[int, bool]')  #71 (line in Coconut source)
else:  #71 (line in Coconut source)
    IntOrBool = _coconut_type_alias('IntOrBool', 'Either[int, bool]', _coconut.globals())  #71 (line in Coconut source)

if TYPE_CHECKING:  #72 (line in Coconut source)
    OptionalInt = _coconut.TypeAliasType("OptionalInt", '_coconut.typing.Optional[int]')  #72 (line in Coconut source)
else:  #72 (line in Coconut source)
    OptionalInt = _coconut_type_alias('OptionalInt', '_coconut.typing.Optional[int]', _coconut.globals())  #72 (line in Coconut source)



def test_documented_examples() -> None:  #75 (line in Coconut source)
    assert toUrlPiece(True) == "true"  #76 (line in Coconut source)
    assert parseUrlPiece(bool, "false") == Right(False)  #77 (line in Coconut source)
    assert parseUrlPieces(bool, ["true", "false", "undefined"]) == Left("could not parse: `undefined'")  #78 (line in Coconut source)
    assert toQueryParam(45.2) == "45.2"  #79 (line in Coconut source)
    assert parseQueryParam(int, "452") == Right(452)  #80 (line in Coconut source)
    assert (list)(toQueryParams(range(1, 6))) == ["1", "2", "3", "4", "5"]  #81 (line in Coconut source)
    assert parseQueryParams(Int8, ["127", "255"]) == Left("out of bounds: `255' (should be between -128 and 127)")  #82 (line in Coconut source)
    assert (toHeader("hello"), parseHeader(str, b"world")) == (b"hello", Right("world"))  #83 (line in Coconut source)
    assert toQueryParam(fromGregorian(2015, 10, 3)) == "2015-10-03"  #84 (line in Coconut source)
    assert parseQueryParam(Day, "2016-12-01") == Right(fromGregorian(2016, 12, 1))  #85 (line in Coconut source)
    assert parseUrlPieceMaybe(int, "12") == Just(12)  #86 (line in Coconut source)
    assert parseUrlPieceMaybe(int, "hello") == nothing  #87 (line in Coconut source)
    assert parseUrlPieceWithPrefix(int, "Just ", "just 10") == Right(10)  #88 (line in Coconut source)
    assert parseUrlPieceWithPrefix(bool, "Left ", "left") == Left("could not parse: `left'")  #89 (line in Coconut source)
    assert parseHeaderWithPrefix(str, b"Bearer ", b"Bearer foo") == Right("foo")  #90 (line in Coconut source)
    assert parseHeaderWithPrefix(int, b"Bearer ", b"foo") == Left("could not parse: `\"foo\"'")  #91 (line in Coconut source)
    assert toUrlPiece(()) == "_"  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_documented_examples)  #75 (line in Coconut source)


def test_both_ways() -> None:  #95 (line in Coconut source)
    values: T.List[(_coconut.typing.Tuple[T.Any, T.Any, str])] = [  #96 (line in Coconut source)
        (int, -3, "-3"), (bool, True, "true"), (float, 1.5, "1.5"), (Natural, Natural(3), "3"), (Word8, Word8(255), "255"),  #97 (line in Coconut source)
        (Ordering, EQ(), "eq"), (MaybeInt, Just(3), "just 3"), (MaybeInt, nothing, "nothing"), (IntOrBool, Left(3), "left 3"),  #98 (line in Coconut source)
        (IntOrBool, Right(True), "right true"), (Sum[int], Sum(3), "3"), (Centi, Centi("1.25"), "1.25"),  #99 (line in Coconut source)
        (Version, makeVersion([1, 2]), "1.2"), (DayOfWeek, Monday(), "monday"), (Month, fromYearMonth(2020, 3), "2020-03"),  #100 (line in Coconut source)
        (Quarter, fromYearQuarter(2020, Q1()), "2020-q1"), (QuarterOfYear, Q1(), "q1"), (Color, DarkBlue(), "darkblue"),  #101 (line in Coconut source)
        (UserId, UserId(3), "u3"), (UUID, UUID(3), "00000000-0000-0000-0000-000000000003")]  #102 (line in Coconut source)
    assert [toUrlPiece(x) for _, x, _ in values] == [s for _, _, s in values]  #104 (line in Coconut source)
    assert [parseUrlPiece(tp, s) for tp, _, s in values] == [Right(x) for _, x, _ in values]  #105 (line in Coconut source)
    time = parseUrlPiece(UTCTime, "2020-01-02T03:04:05.5Z")  #106 (line in Coconut source)
    assert [toUrlPiece(t) for t in time] == ["2020-01-02T03:04:05.5Z",]  #107 (line in Coconut source)
    assert [toUrlPiece(t) for t in parseUrlPiece(NominalDiffTime, "0.1")] == ["0.100000000000",]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_both_ways)  #95 (line in Coconut source)


def test_errors() -> None:  #111 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[T.Any, str, str])] = [  #112 (line in Coconut source)
        (int, "x", "could not parse: `x' (input does not start with a digit)"),  #113 (line in Coconut source)
        (int, "1x", "could not parse: `1x'"),  #114 (line in Coconut source)
        (Natural, "-1", "underflow: -1 (should be a non-negative integer)"),  #115 (line in Coconut source)
        (Word8, "-1", "could not parse: `-1' (input does not start with a digit)"),  #116 (line in Coconut source)
        (Color, "green", "could not parse: `green'"),  #117 (line in Coconut source)
        (Month, "2020-13", "could not parse: `2020-13'"),  #118 (line in Coconut source)
        (Day, "2020-02-30", "could not parse: `2020-02-30'")]  #119 (line in Coconut source)
    assert [parseUrlPiece(tp, s) for tp, s, _ in cases] == [Left(message) for _, _, message in cases]  #121 (line in Coconut source)
    assert parseUrlPiece(LenientData[int], "x") == Right(LenientData(Left(cases[0][2])))  #122 (line in Coconut source)
    assert (parseUrlPiece(OptionalInt, "3"), parseHeader(int, b"\xff")) == (Right(3), Left('could not decode "\\255"'))  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #111 (line in Coconut source)


def test_encoded_and_bounded() -> None:  #126 (line in Coconut source)
    assert toLazyByteString(toEncodedUrlPiece("a b/c")) == b"a%20b%2Fc"  #127 (line in Coconut source)
    assert toLazyByteString(toEncodedQueryParam("a b/c")) == b"a%20b%2Fc"  #128 (line in Coconut source)
    assert parseBoundedTextData(Ordering, "LT") == Right(LT())  #129 (line in Coconut source)
    assert (parseBoundedHeader(bool, b"true"), parseBoundedHeader(bool, b"True")) == (  #130 (line in Coconut source)
        Right(True), Left("could not parse: `\"True\"'"))  #131 (line in Coconut source)
    assert readTextData(MaybeInt, "Just 3") == Right(Just(3))  #133 (line in Coconut source)


# Forms:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encoded_and_bounded)  #126 (line in Coconut source)


class User(_coconut.typing.NamedTuple("User", [("name", 'str'), ("age", 'int'), ("email", 'Maybe[str]'), ("tags", '_coconut.typing.Sequence[str]')])):  #138 (line in Coconut source)
    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('name', 'age', 'email', 'tags')  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        name: str  #138 (line in Coconut source)
        age: int  #138 (line in Coconut source)
        email: Maybe[str]  #138 (line in Coconut source)
        tags: _coconut.typing.Sequence[str]  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age, email, tags,) = _coconut.data_field_getters(4)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    def __new__(cls, name: str, age: int, email: Maybe[str], tags: _coconut.typing.Sequence[str]=[]):  #138 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name, age, email, tags))  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #138 (line in Coconut source)
        _field_defaults = {"tags": __new__.__defaults__[0]}  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age', 'email', 'tags'))  #138 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    IntsByName = _coconut.TypeAliasType("IntsByName", 'T.Dict[str, _coconut.typing.Sequence[int]]')  #141 (line in Coconut source)
else:  #141 (line in Coconut source)
    IntsByName = _coconut_type_alias('IntsByName', 'T.Dict[str, _coconut.typing.Sequence[int]]', _coconut.globals())  #141 (line in Coconut source)

if TYPE_CHECKING:  #142 (line in Coconut source)
    Pairs = _coconut.TypeAliasType("Pairs", '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, int])]')  #142 (line in Coconut source)
else:  #142 (line in Coconut source)
    Pairs = _coconut_type_alias('Pairs', '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, int])]', _coconut.globals())  #142 (line in Coconut source)



def test_forms() -> None:  #145 (line in Coconut source)
    ann = User("Ann B", 3, nothing, ["x", "y"])  #146 (line in Coconut source)
    assert urlEncodeAsForm(ann) == b"name=Ann%20B&age=3&tags=x&tags=y"  #147 (line in Coconut source)
    assert urlEncodeAsFormStable(ann) == b"age=3&name=Ann%20B&tags=x&tags=y"  #148 (line in Coconut source)
    assert (  #149 (line in Coconut source)
        [urlDecodeAsForm(User, s) for s in [urlEncodeAsForm(ann), b"age=3&tags=x&tags=y&name=Ann+B"]]  #150 (line in Coconut source)
        == [Right(ann),] * 2)  #151 (line in Coconut source)
    assert urlDecodeAsForm(User, b"name=%C3%A9&age=1&email=e%40x") == Right(User("é", 1, Just("e@x"), []))  #153 (line in Coconut source)
    assert [urlDecodeAsForm(User, s) for s in [b"name=a", b"name=a&name=b&age=1", b"name=a&age=x", b"a=b=c"]] == [  #154 (line in Coconut source)
        Left('Could not find key "age"'),  #155 (line in Coconut source)
        Left('Duplicate key "name"'),  #156 (line in Coconut source)
        Left("could not parse: `x' (input does not start with a digit)"),  #157 (line in Coconut source)
        Left("not a valid pair: a=b=c")]  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_forms)  #145 (line in Coconut source)


def test_form_values() -> None:  #162 (line in Coconut source)
    form = toForm([("b", 1), ("a", 2), ("b", 3)])  #163 (line in Coconut source)
    assert show(form) == 'fromList [("a","2"),("b","1"),("b","3")]'  #164 (line in Coconut source)
    assert show(Just(form)) == 'Just (fromList [("a","2"),("b","1"),("b","3")])'  #165 (line in Coconut source)
    assert fromForm(IntsByName, form) == Right({"b": [1, 3], "a": [2,]})  #166 (line in Coconut source)
    assert fromForm(Pairs, form) == Right([("b", 1), ("b", 3), ("a", 2)])  #167 (line in Coconut source)
    assert toForm({"b": [1, 3], "a": [2,]}) == form  #168 (line in Coconut source)
    assert toListStable((_coconut_op_U3c_U3e)(form, toForm([("a", 4),]))) == [("a", "2"), ("a", "4"), ("b", "1"), ("b", "3")]  #169 (line in Coconut source)
    assert (parseAll(int, "b", form), parseAll(int, "c", form)) == (Right([1, 3]), Right([]))  #170 (line in Coconut source)
    assert (parseUnique(int, "a", form), lookupMaybe("c", form)) == (Right(2), Right(nothing))  #171 (line in Coconut source)
    assert urlDecodeForm(b"a&b=") == Right(toForm([("a", ""), ("b", "")]))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_form_values)  #162 (line in Coconut source)


def test_form_options() -> None:  #175 (line in Coconut source)
    opts = FormOptions(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))  #176 (line in Coconut source)
    user = User("A", 1, Just("e"))  #177 (line in Coconut source)
    form = genericToForm(opts, user)  #178 (line in Coconut source)
    assert toListStable(form) == [("AGE", "1"), ("EMAIL", "e"), ("NAME", "A")]  #179 (line in Coconut source)
    assert genericFromForm(opts, User, form) == Right(user)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_form_options)  #175 (line in Coconut source)


def test_text_read() -> None:  #183 (line in Coconut source)
    assert (hexadecimal("0xffg"), hexadecimal("ff"), hexadecimal("0X1")) == (  #184 (line in Coconut source)
        Right((255, "g")), Right((255, "")), Right((1, "")))  #185 (line in Coconut source)
    assert [rational(s) for s in ["-3.5e1x", "+3", "3.foo", "3e", ".3"]] == [  #187 (line in Coconut source)
        Right((-35.0, "x")),  #188 (line in Coconut source)
        Right((3.0, "")),  #189 (line in Coconut source)
        Right((3.0, ".foo")),  #190 (line in Coconut source)
        Right((3.0, "e")),  #191 (line in Coconut source)
        Left("input does not start with a digit")]  #192 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_read)  #183 (line in Coconut source)
