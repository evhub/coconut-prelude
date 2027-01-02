#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9c42c0c9

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/PostgreSQL/Binary/Encoding.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
PostgreSQL.Binary.Encoding: values as the bytes that PostgreSQL has for them.
An Encoding is its bytes.

    array(23, dimensionArray(int4_int32 ..> encodingArray, [1, 2, 3]))

Times are in microseconds since 2000, as every server has them nowadays; the
functions that end in _float are for ones that were built without integers
for times, before PostgreSQL 10.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import builtins as _builtins  #12 (line in Coconut source)
import struct as _struct  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.Data.Aeson.Types import Value  #16 (line in Coconut source)
from prelude.Data.Aeson import encode as encode  #17 (line in Coconut source)
from prelude.Data.IP import IPv4  #18 (line in Coconut source)
from prelude.Data.IP import AddrRange  #18 (line in Coconut source)
from prelude.Data.Scientific import Scientific  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #20 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #21 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #21 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #22 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #22 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #22 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  #22 (line in Coconut source)
from prelude.Data.UUID import UUID  #23 (line in Coconut source)
from prelude.Data.UUID import toByteString  #23 (line in Coconut source)
from prelude.base.foldable import toList  #24 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import maybe  #25 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import AnyRange  #26 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Bound  #26 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Empty  #26 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Excl  #26 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Incl  #26 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Inf  #26 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Multirange  #26 (line in Coconut source)
from prelude.PostgreSQL.Binary.Range import Range  #26 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    Encoding = _coconut.TypeAliasType("Encoding", 'bytes')  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    Encoding = _coconut_type_alias('Encoding', 'bytes', _coconut.globals())  #38 (line in Coconut source)


_INT2 = _struct.Struct(">h")  #40 (line in Coconut source)
_WORD2 = _struct.Struct(">H")  #41 (line in Coconut source)
_INT4 = _struct.Struct(">i")  #42 (line in Coconut source)
_WORD4 = _struct.Struct(">I")  #43 (line in Coconut source)
_INT8 = _struct.Struct(">q")  #44 (line in Coconut source)
_WORD8 = _struct.Struct(">Q")  #45 (line in Coconut source)
_FLOAT4 = _struct.Struct(">f")  #46 (line in Coconut source)
_FLOAT8 = _struct.Struct(">d")  #47 (line in Coconut source)

#: 2000-01-01, which PostgreSQL counts from, as a modified Julian day
EPOCH = 51544  #50 (line in Coconut source)
_MICROS_OF_DAY = 86400 * 10**6  #51 (line in Coconut source)


def encodingBytes(encoding: Encoding) -> bytes:  #54 (line in Coconut source)
    """
    encodingBytes :: Encoding -> ByteString
    """  #57 (line in Coconut source)
    return encoding  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodingBytes)  #54 (line in Coconut source)


def _packed(form: _struct.Struct, name: str) -> _coconut.typing.Callable[[T.Any], Encoding]:  #61 (line in Coconut source)
    """What packs numbers of one size, saying which don't fit."""  #62 (line in Coconut source)

    def pack(n: T.Any) -> Encoding:  #64 (line in Coconut source)
        try:  #65 (line in Coconut source)
            return form.pack(n)  #66 (line in Coconut source)
        except _struct.error as err:  #67 (line in Coconut source)
            raise OverflowError(f"{n!r} isn't an {name}") from err  #68 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pack, None, lambda: {"T": lambda: T, "Encoding": lambda: Encoding})  #64 (line in Coconut source)


    return pack  #70 (line in Coconut source)


#: int2_int16 :: Int16 -> Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_packed)  #61 (line in Coconut source)


int2_int16: _coconut.typing.Callable[[int], Encoding] = _packed(_INT2, "int2")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
#: int2_word16 :: Word16 -> Encoding
int2_word16: _coconut.typing.Callable[[int], Encoding] = _packed(_WORD2, "int2")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
#: int4_int32 :: Int32 -> Encoding
int4_int32: _coconut.typing.Callable[[int], Encoding] = _packed(_INT4, "int4")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
#: int4_word32 :: Word32 -> Encoding
int4_word32: _coconut.typing.Callable[[int], Encoding] = _packed(_WORD4, "int4")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
#: int8_int64 :: Int64 -> Encoding
int8_int64: _coconut.typing.Callable[[int], Encoding] = _packed(_INT8, "int8")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
#: int8_word64 :: Word64 -> Encoding
int8_word64: _coconut.typing.Callable[[int], Encoding] = _packed(_WORD8, "int8")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
#: float4 :: Float -> Encoding
float4: _coconut.typing.Callable[[float], Encoding] = _FLOAT4.pack  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
#: float8 :: Double -> Encoding
float8: _coconut.typing.Callable[[float], Encoding] = _FLOAT8.pack  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)


def bool(x: _builtins.bool) -> Encoding:  #91 (line in Coconut source)
    """
    bool :: Bool -> Encoding
    """  #94 (line in Coconut source)
    return b"\1" if x else b"\0"  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bool)  #91 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def numeric(x: Scientific) -> Encoding:  #98 (line in Coconut source)
    """
    numeric :: Scientific -> Encoding
    -- digits of 10000, and how many of them are before the point
    """  #102 (line in Coconut source)
    _coconut_where_extra_0 = x.base10Exponent % 4  #111 (line in Coconut source)
    _coconut_where_power_0 = x.base10Exponent - _coconut_where_extra_0  #112 (line in Coconut source)
    _coconut_where_digits_0 = [*unfold(  #113 (line in Coconut source)
        lambda n: (n % 10000, n // 10000) if n else None, abs(x.coefficient) * 10**_coconut_where_extra_0),  #114 (line in Coconut source)
        ][::-1]  #115 (line in Coconut source)


    return _coconut_tail_call_of(_struct.pack)(  #103 (line in Coconut source)
        f">HhHH{len(_coconut_where_digits_0)}H",  #104 (line in Coconut source)
        len(_coconut_where_digits_0),  #105 (line in Coconut source)
        len(_coconut_where_digits_0) + _coconut_where_power_0 // 4 - 1,  #106 (line in Coconut source)
        0x4000 if x.coefficient < 0 else 0,  #107 (line in Coconut source)
        max(0, -_coconut_where_power_0), *_coconut_where_digits_0)  #108 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(numeric)  #98 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def uuid(x: UUID) -> Encoding:  #118 (line in Coconut source)
    """
    uuid :: UUID -> Encoding
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(toByteString)(x)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uuid)  #118 (line in Coconut source)


def inet(x: AddrRange[T.Any]) -> Encoding:  #125 (line in Coconut source)
    """
    inet :: IPRange -> Encoding
    """  #128 (line in Coconut source)
    _coconut_where_is_v4_0 = (isinstance)(x.addr, IPv4)  #132 (line in Coconut source)
    _coconut_where_size_0 = 4 if _coconut_where_is_v4_0 else 16  #133 (line in Coconut source)


    return bytes([2 if _coconut_where_is_v4_0 else 3, x.mlen, 0, _coconut_where_size_0]) + x.addr.word.to_bytes(  #129 (line in Coconut source)
        _coconut_where_size_0, "big")  #130 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(inet)  #125 (line in Coconut source)


def macaddr(x: _coconut.typing.Sequence[int]) -> Encoding:  #136 (line in Coconut source)
    """
    macaddr :: (Word8, Word8, Word8, Word8, Word8, Word8) -> Encoding
    """  #139 (line in Coconut source)
    return bytes(x)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(macaddr)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def char_utf8(x: str) -> Encoding:  #143 (line in Coconut source)
    """
    char_utf8 :: Char -> Encoding
    """  #146 (line in Coconut source)
    return _coconut_tail_call_of(x.encode)()  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(char_utf8)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def text_strict(x: str) -> Encoding:  #150 (line in Coconut source)
    """
    text_strict :: Text -> Encoding
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(x.encode)()  #154 (line in Coconut source)


#: text_lazy :: L.Text -> Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(text_strict)  #150 (line in Coconut source)


text_lazy = text_strict  #158 (line in Coconut source)


def bytea_strict(x: bytes) -> Encoding:  #161 (line in Coconut source)
    """
    bytea_strict :: ByteString -> Encoding
    """  #164 (line in Coconut source)
    return bytes(x)  #165 (line in Coconut source)


#: bytea_lazy :: L.ByteString -> Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(bytea_strict)  #161 (line in Coconut source)


bytea_lazy = bytea_strict  #169 (line in Coconut source)


# Times:


@_coconut_tco  #175 (line in Coconut source)
def date(x: Day) -> Encoding:  #175 (line in Coconut source)
    """
    date :: Day -> Encoding
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(int4_int32)(x.toModifiedJulianDay - EPOCH)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(date)  #175 (line in Coconut source)


def _tod_micros(x: TimeOfDay) -> int:  #182 (line in Coconut source)
    return timeOfDayToTime(x).picoseconds // 10**6  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tod_micros)  #182 (line in Coconut source)


def _local_micros(x: LocalTime) -> int:  #185 (line in Coconut source)
    return ((x.localDay.toModifiedJulianDay - EPOCH) * _MICROS_OF_DAY  #186 (line in Coconut source)
        + _tod_micros(x.localTimeOfDay))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_local_micros)  #185 (line in Coconut source)


def _utc_micros(x: UTCTime) -> int:  #191 (line in Coconut source)
    return ((x.utctDay.toModifiedJulianDay - EPOCH) * _MICROS_OF_DAY  #192 (line in Coconut source)
        + x.utctDayTime.picoseconds // 10**6)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_utc_micros)  #191 (line in Coconut source)


def _interval_rest(x: DiffTime) -> (_coconut.typing.Tuple[int, bytes]):  #197 (line in Coconut source)
    """An interval's microseconds that don't make a day, and its days and months, which have 31."""  #198 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_micros_0 = divmod(x.picoseconds // 10**6, _MICROS_OF_DAY)  #200 (line in Coconut source)


    return (_coconut_where_micros_0, int4_int32(_coconut_where_days_0 % 31) + int4_int32(_coconut_where_days_0 // 31))  #199 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_interval_rest)  #197 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _zone(zone: TimeZone) -> Encoding:  #203 (line in Coconut source)
    return _coconut_tail_call_of(int4_int32)(-60 * zone.timeZoneMinutes)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zone)  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _seconds(micros: int) -> Encoding:  #206 (line in Coconut source)
    return _coconut_tail_call_of(float8)(micros / 10**6)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seconds)  #206 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def time_int(x: TimeOfDay) -> Encoding:  #209 (line in Coconut source)
    """
    time_int :: TimeOfDay -> Encoding
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(int8_int64)(_tod_micros(x))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(time_int)  #209 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def time_float(x: TimeOfDay) -> Encoding:  #216 (line in Coconut source)
    """
    time_float :: TimeOfDay -> Encoding
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(_seconds)(_tod_micros(x))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(time_float)  #216 (line in Coconut source)


def timetz_int(x: (_coconut.typing.Tuple[TimeOfDay, TimeZone])) -> Encoding:  #223 (line in Coconut source)
    """
    timetz_int :: (TimeOfDay, TimeZone) -> Encoding
    """  #226 (line in Coconut source)
    return time_int(x[0]) + _zone(x[1])  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timetz_int)  #223 (line in Coconut source)


def timetz_float(x: (_coconut.typing.Tuple[TimeOfDay, TimeZone])) -> Encoding:  #230 (line in Coconut source)
    """
    timetz_float :: (TimeOfDay, TimeZone) -> Encoding
    """  #233 (line in Coconut source)
    return time_float(x[0]) + _zone(x[1])  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timetz_float)  #230 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def timestamp_int(x: LocalTime) -> Encoding:  #237 (line in Coconut source)
    """
    timestamp_int :: LocalTime -> Encoding
    """  #240 (line in Coconut source)
    return _coconut_tail_call_of(int8_int64)(_local_micros(x))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timestamp_int)  #237 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def timestamp_float(x: LocalTime) -> Encoding:  #244 (line in Coconut source)
    """
    timestamp_float :: LocalTime -> Encoding
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(_seconds)(_local_micros(x))  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timestamp_float)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def timestamptz_int(x: UTCTime) -> Encoding:  #251 (line in Coconut source)
    """
    timestamptz_int :: UTCTime -> Encoding
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(int8_int64)(_utc_micros(x))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timestamptz_int)  #251 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def timestamptz_float(x: UTCTime) -> Encoding:  #258 (line in Coconut source)
    """
    timestamptz_float :: UTCTime -> Encoding
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(_seconds)(_utc_micros(x))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timestamptz_float)  #258 (line in Coconut source)


def interval_int(x: DiffTime) -> Encoding:  #265 (line in Coconut source)
    """
    interval_int :: DiffTime -> Encoding
    """  #268 (line in Coconut source)
    _coconut_where_micros_1, _coconut_where_rest_0 = _interval_rest(x)  #270 (line in Coconut source)


    return int8_int64(_coconut_where_micros_1) + _coconut_where_rest_0  #269 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval_int)  #265 (line in Coconut source)


def interval_float(x: DiffTime) -> Encoding:  #273 (line in Coconut source)
    """
    interval_float :: DiffTime -> Encoding
    """  #276 (line in Coconut source)
    _coconut_where_micros_2, _coconut_where_rest_1 = _interval_rest(x)  #278 (line in Coconut source)


    # JSON:


    return _seconds(_coconut_where_micros_2) + _coconut_where_rest_1  #277 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(interval_float)  #273 (line in Coconut source)


def json_bytes(x: bytes) -> Encoding:  #284 (line in Coconut source)
    """
    json_bytes :: ByteString -> Encoding
    """  #287 (line in Coconut source)
    return bytes(x)  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(json_bytes)  #284 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def json_ast(x: Value) -> Encoding:  #291 (line in Coconut source)
    """
    json_ast :: Value -> Encoding
    """  #294 (line in Coconut source)
    return _coconut_tail_call_of(encode)(x)  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(json_ast)  #291 (line in Coconut source)


def jsonb_bytes(x: bytes) -> Encoding:  #298 (line in Coconut source)
    """
    jsonb_bytes :: ByteString -> Encoding
    """  #301 (line in Coconut source)
    return b"\1" + x  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonb_bytes)  #298 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def jsonb_ast(x: Value) -> Encoding:  #305 (line in Coconut source)
    """
    jsonb_ast :: Value -> Encoding
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(jsonb_bytes)(encode(x))  #309 (line in Coconut source)


#: json_bytes_lazy, jsonb_bytes_lazy :: L.ByteString -> Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonb_ast)  #305 (line in Coconut source)


json_bytes_lazy = json_bytes  #313 (line in Coconut source)
jsonb_bytes_lazy = jsonb_bytes  #314 (line in Coconut source)


# What holds other values:


def sized(x: _coconut.typing.Optional[bytes]) -> bytes:  #320 (line in Coconut source)
    """A value with its length first, or NULL."""  #321 (line in Coconut source)
    return b"\xff\xff\xff\xff" if x is None else _INT4.pack(len(x)) + x  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sized)  #320 (line in Coconut source)


class Array(_coconut.NamedTuple("Array", [("dimensions", 'T.Tuple[int, ...]'), ("hasNull", '_builtins.bool'), ("elements", 'bytes')])):  #325 (line in Coconut source)
    """
    data Array
    -- an array, or something in one, without the type of its elements
    """  #329 (line in Coconut source)


    #: nullArray :: Array
    __slots__ = ()  #325 (line in Coconut source)
    _coconut_is_data = True  #325 (line in Coconut source)
    __match_args__ = ('dimensions', 'hasNull', 'elements')  #325 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #325 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #325 (line in Coconut source)
    def __eq__(self, other):  #325 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #325 (line in Coconut source)
    def __hash__(self):  #325 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #325 (line in Coconut source)
    if not TYPE_CHECKING:  #325 (line in Coconut source)
        dimensions: T.Tuple[int, ...]  #325 (line in Coconut source)
        hasNull: _builtins.bool  #325 (line in Coconut source)
        elements: bytes  #325 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #325 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #325 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #325 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #325 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #325 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (dimensions, hasNull, elements,) = _coconut.data_field_getters(3)  #325 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #325 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('dimensions', 'hasNull', 'elements'))  #325 (line in Coconut source)

nullArray: Array = Array((), True, sized(None))  #333 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #333 (line in Coconut source)


def encodingArray(x: Encoding) -> Array:  #336 (line in Coconut source)
    """
    encodingArray :: Encoding -> Array
    """  #339 (line in Coconut source)
    return Array((), False, sized(x))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodingArray)  #336 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #343 (line in Coconut source)

def dimensionArray(func: _coconut.typing.Callable[[_coconut_typevar_A_0], Array], xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> Array:  #343 (line in Coconut source)
    """
    dimensionArray :: (forall b. (b -> a -> b) -> b -> c -> b) -> (a -> Array) -> c -> Array
    -- an array of what func makes, which can be arrays too, if each has the
    --  same size. Anything Foldable will do, without saying how to fold it
    """  #348 (line in Coconut source)
    inner = [func(x) for x in toList(xs)]  #349 (line in Coconut source)
    if len(_coconut.frozenset((x.dimensions for x in inner))) > 1:  #350 (line in Coconut source)
        raise ValueError("an array's rows have to have the same length")  #351 (line in Coconut source)
    return Array(  #352 (line in Coconut source)
        (len(inner), *(inner[0].dimensions if inner else ())),  #353 (line in Coconut source)
        any((x.hasNull for x in inner)),  #354 (line in Coconut source)
        b"".join((x.elements for x in inner)))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimensionArray)  #343 (line in Coconut source)


def array(oid: int, x: Array) -> Encoding:  #359 (line in Coconut source)
    """
    array :: Word32 -> Array -> Encoding
    -- oid is the type of the elements
    """  #363 (line in Coconut source)
    return b"".join([  #364 (line in Coconut source)
        _struct.pack(">iiI", len(x.dimensions), x.hasNull, oid),  #365 (line in Coconut source)
        *(_struct.pack(">ii", size, 1) for size in x.dimensions),  #366 (line in Coconut source)
        x.elements])  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array)  #359 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #371 (line in Coconut source)

@_coconut_tco  #375 (line in Coconut source)
def array_foldable(oid: int, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut.typing.Optional[Encoding]], xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> Encoding:  #371 (line in Coconut source)
    """
    array_foldable :: Foldable foldable => Word32 -> (element -> Maybe Encoding) -> foldable element -> Encoding
    -- an element is NULL where func gives None
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(array)(oid, dimensionArray(lambda x: _element(func(x)), xs))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array_foldable)  #371 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def _element(x: _coconut.typing.Optional[Encoding]) -> Array:  #379 (line in Coconut source)
    if x is None:  #379 (line in Coconut source)
        return nullArray  #379 (line in Coconut source)
    return _coconut_tail_call_of(encodingArray)(x)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_element)  #379 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #382 (line in Coconut source)

@_coconut_tco  #385 (line in Coconut source)
def array_vector(oid: int, func: _coconut.typing.Callable[[_coconut_typevar_A_2], Encoding], xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> Encoding:  #382 (line in Coconut source)
    """
    array_vector :: Word32 -> (element -> Encoding) -> Vector element -> Encoding
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(array_foldable)(oid, func, xs)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(array_vector)  #382 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #389 (line in Coconut source)

@_coconut_tco  #392 (line in Coconut source)
def nullableArray_vector(oid: int, func: _coconut.typing.Callable[[_coconut_typevar_A_3], Encoding], xs: _coconut.typing.Iterable[Maybe[_coconut_typevar_A_3]]) -> Encoding:  #389 (line in Coconut source)
    """
    nullableArray_vector :: Word32 -> (element -> Encoding) -> Vector (Maybe element) -> Encoding
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of(array_foldable)(oid, lambda x: maybe(None, func, x), xs)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullableArray_vector)  #389 (line in Coconut source)


def hStore_foldable(pairs: _coconut.typing.Iterable[(_coconut.typing.Tuple[str, Maybe[str]])]) -> Encoding:  #396 (line in Coconut source)
    """
    hStore_foldable :: Foldable foldable => foldable (Text, Maybe Text) -> Encoding
    """  #399 (line in Coconut source)
    _coconut_where_items_0 = [*pairs,]  #407 (line in Coconut source)


    return b"".join([  #400 (line in Coconut source)
        int4_int32(len(_coconut_where_items_0)), *(  #401 (line in Coconut source)
            sized(key.encode()) + sized(maybe(None, ((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), value))  #403 (line in Coconut source)
            for key, value in _coconut_where_items_0)])  #404 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(hStore_foldable)  #396 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def hStore_map(pairs: T.Mapping[str, Maybe[str]]) -> Encoding:  #410 (line in Coconut source)
    """
    hStore_map :: Map Text (Maybe Text) -> Encoding
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(hStore_foldable)(pairs.items())  #414 (line in Coconut source)


#: hStore_hashMap :: HashMap Text (Maybe Text) -> Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(hStore_map)  #410 (line in Coconut source)


hStore_hashMap = hStore_map  #418 (line in Coconut source)


class Composite(_coconut.NamedTuple("Composite", [("size", 'int'), ("fields", 'bytes')])):  #421 (line in Coconut source)
    """
    data Composite
    -- a row's fields, which <> puts together
    """  #425 (line in Coconut source)

    __slots__ = ()  #421 (line in Coconut source)
    _coconut_is_data = True  #421 (line in Coconut source)
    __match_args__ = ('size', 'fields')  #421 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #421 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #421 (line in Coconut source)
    def __eq__(self, other):  #421 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #421 (line in Coconut source)
    def __hash__(self):  #421 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #421 (line in Coconut source)
    if not TYPE_CHECKING:  #421 (line in Coconut source)
        size: int  #421 (line in Coconut source)
        fields: bytes  #421 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #421 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #421 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #421 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #421 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #421 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, fields,) = _coconut.data_field_getters(2)  #421 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #421 (line in Coconut source)

    def __mappend__(self, other: Composite) -> Composite:  #427 (line in Coconut source)
        return Composite(self.size + other.size, self.fields + other.fields)  #428 (line in Coconut source)


    @staticmethod  #430 (line in Coconut source)
    def __mempty__() -> Composite:  #431 (line in Coconut source)
        return Composite(0, b"")  #431 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'fields'))  #431 (line in Coconut source)

def field(oid: int, x: Encoding) -> Composite:  #434 (line in Coconut source)
    """
    field :: Word32 -> Encoding -> Composite
    """  #437 (line in Coconut source)
    return Composite(1, _WORD4.pack(oid) + sized(x))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(field)  #434 (line in Coconut source)


def nullField(oid: int) -> Composite:  #441 (line in Coconut source)
    """
    nullField :: Word32 -> Composite
    """  #444 (line in Coconut source)
    return Composite(1, _WORD4.pack(oid) + sized(None))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nullField)  #441 (line in Coconut source)


def composite(x: Composite) -> Encoding:  #448 (line in Coconut source)
    """
    composite :: Composite -> Encoding
    """  #451 (line in Coconut source)
    return int4_int32(x.size) + x.fields  #452 (line in Coconut source)


# Ranges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(composite)  #448 (line in Coconut source)


if TYPE_CHECKING:  #458 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #458 (line in Coconut source)
    def _bound(func: _coconut.typing.Callable[[_coconut_typevar_A_4], Encoding], bound: Bound[_coconut_typevar_A_4], included: int, infinite: int) -> (_coconut.typing.Tuple[int, bytes]):  #458 (line in Coconut source)
        """A bound, and its flags, of those for a value that's in the range, and for no end."""  #458 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #458 (line in Coconut source)
            if _coconut.isinstance(bound, _coconut.unhandled_data_type(Inf, 0)[0] or Inf) or _coconut.isinstance(bound, _coconut.unhandled_data_type(Incl, 1)[0] or Incl) or _coconut.isinstance(bound, _coconut.unhandled_data_type(Excl, 1)[0] or Excl):  #458 (line in Coconut source)
                pass  #458 (line in Coconut source)
            else:  #458 (line in Coconut source)
                _coconut.match_must_be_total(bound)  #458 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Inf, 'Inf', 0)  # type: _coconut_matched_fields  #466 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Incl, 'Incl', 1)  # type: _coconut_matched_fields  #467 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Excl, 'Excl', 1)  # type: _coconut_matched_fields  #468 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Inf, _coconut.typing.cast(Inf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #466 (line in Coconut source)
        if _coconut.is_instance(bound, _coconut_case_instance_0):  #466 (line in Coconut source)
            return (infinite, b"")  #466 (line in Coconut source)
        if _coconut.isinstance(bound, Incl):  #467 (line in Coconut source)
            _coconut_case_x_0 = _coconut.data_fields_tuple(_coconut.fields_of(Incl)(bound))[0]  #467 (line in Coconut source)
            return (included, sized(func(_coconut_case_x_0)))  #467 (line in Coconut source)
        if _coconut.isinstance(bound, Excl):  #468 (line in Coconut source)
            _coconut_case_x_1 = _coconut.data_fields_tuple(_coconut.fields_of(Excl)(bound))[0]  #468 (line in Coconut source)
            return (0, sized(func(_coconut_case_x_1)))  #468 (line in Coconut source)


        raise _coconut.NotImplementedError  #458 (line in Coconut source)
else:  #458 (line in Coconut source)
    @_coconut_match_params('2 func, bound, included, infinite', {"included": 'int', "infinite": 'int', "return": '(_coconut.typing.Tuple[int, bytes])'})  #458 (line in Coconut source)
    def _bound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #458 (line in Coconut source)
        """A bound, and its flags, of those for a value that's in the range, and for no end."""  #458 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #458 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #458 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #458 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #458 (line in Coconut source)
        if not _coconut_match_check_0:  #466 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #466 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("infinite" in _coconut_match_kwargs)):  #466 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #466 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("infinite")  #466 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Inf if TYPE_CHECKING or _coconut_type(Inf) is _coconut_type else _coconut_checkable(Inf)):  #466 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_0, Inf, 'Inf', 0)  # type: _coconut_matched_fields  #466 (line in Coconut source)
                    _coconut_match_set_name_infinite = _coconut_match_temp_1  #466 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #466 (line in Coconut source)
                        if not _coconut_match_kwargs:  #466 (line in Coconut source)
                            _coconut_match_check_0 = True  #466 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #466 (line in Coconut source)
                        _coconut_match_check_0 = None  #466 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Inf, 'Inf', 0, ())  #466 (line in Coconut source)
            if _coconut_match_check_0:  #466 (line in Coconut source)
                infinite = _coconut_match_set_name_infinite  #466 (line in Coconut source)

                return (infinite, b"")  #466 (line in Coconut source)

        if not _coconut_match_check_0:  #467 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #467 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("func" not in _coconut_match_kwargs) and ("included" not in _coconut_match_kwargs):  #467 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #467 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #467 (line in Coconut source)
                _coconut_match_set_name_included = _coconut_match_args[2]  #467 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Incl if TYPE_CHECKING or _coconut_type(Incl) is _coconut_type else _coconut_checkable(Incl)):  #467 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Incl, 'Incl', 1)  # type: _coconut_matched_fields  #467 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #467 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #467 (line in Coconut source)
                        if not _coconut_match_kwargs:  #467 (line in Coconut source)
                            _coconut_match_check_0 = True  #467 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #467 (line in Coconut source)
                        _coconut_match_check_0 = None  #467 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Incl, 'Incl', 1, ())  #467 (line in Coconut source)
            if _coconut_match_check_0:  #467 (line in Coconut source)
                func = _coconut_match_set_name_func  #467 (line in Coconut source)
                x = _coconut_match_set_name_x  #467 (line in Coconut source)
                included = _coconut_match_set_name_included  #467 (line in Coconut source)

                return (included, sized(func(x)))  #467 (line in Coconut source)

        if not _coconut_match_check_0:  #468 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #468 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("func" not in _coconut_match_kwargs):  #468 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #468 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #468 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Excl if TYPE_CHECKING or _coconut_type(Excl) is _coconut_type else _coconut_checkable(Excl)):  #468 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Excl, 'Excl', 1)  # type: _coconut_matched_fields  #468 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #468 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_6[0]  #468 (line in Coconut source)
                        if not _coconut_match_kwargs:  #468 (line in Coconut source)
                            _coconut_match_check_0 = True  #468 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_6 is None:  #468 (line in Coconut source)
                        _coconut_match_check_0 = None  #468 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_5, Excl, 'Excl', 1, ())  #468 (line in Coconut source)
            if _coconut_match_check_0:  #468 (line in Coconut source)
                func = _coconut_match_set_name_func  #468 (line in Coconut source)
                x = _coconut_match_set_name_x  #468 (line in Coconut source)

                return (0, sized(func(x)))  #468 (line in Coconut source)



        if not _coconut_match_check_0:  #458 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _bound[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #458 (line in Coconut source)




if TYPE_CHECKING:  #471 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #471 (line in Coconut source)
    def range_(func: _coconut.typing.Callable[[_coconut_typevar_A_5], Encoding], x: AnyRange[_coconut_typevar_A_5]) -> Encoding:  #471 (line in Coconut source)
        """
    range :: (a -> Encoding) -> Range a -> Encoding
    """  #471 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #471 (line in Coconut source)
            if _coconut.isinstance(x, _coconut.unhandled_data_type(Empty, 0)[0] or Empty) or _coconut.isinstance(x, _coconut.unhandled_data_type(Range, 2)[0] or Range):  #471 (line in Coconut source)
                pass  #471 (line in Coconut source)
            else:  #471 (line in Coconut source)
                _coconut.match_must_be_total(x)  #471 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #476 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Range, 'Range', 2)  # type: _coconut_matched_fields  #477 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Empty, _coconut.typing.cast(Empty, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #476 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_1):  #476 (line in Coconut source)
            return b"\1"  #476 (line in Coconut source)
        if _coconut.isinstance(x, Range):  #477 (line in Coconut source)
            lower = _coconut.data_fields_tuple(_coconut.fields_of(Range)(x))[0]  #477 (line in Coconut source)
            upper = _coconut.data_fields_tuple(_coconut.fields_of(Range)(x))[1]  #477 (line in Coconut source)
            flags, left = _bound(func, lower, 2, 8)  #478 (line in Coconut source)
            more_flags, right = _bound(func, upper, 4, 16)  #479 (line in Coconut source)
            return bytes([flags | more_flags,]) + left + right  #480 (line in Coconut source)


        raise _coconut.NotImplementedError  #471 (line in Coconut source)
else:  #471 (line in Coconut source)
    @_coconut_match_params('2 func, x', {"return": 'Encoding'})  #471 (line in Coconut source)
    def range_(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #471 (line in Coconut source)
        """
    range :: (a -> Encoding) -> Range a -> Encoding
    """  #471 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #471 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #471 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #471 (line in Coconut source)
        if not _coconut_match_check_1:  #476 (line in Coconut source)
            if _coconut_match_args_len == 2:  #476 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #476 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Empty if TYPE_CHECKING or _coconut_type(Empty) is _coconut_type else _coconut_checkable(Empty)):  #476 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Empty, 'Empty', 0)  # type: _coconut_matched_fields  #476 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #476 (line in Coconut source)
                        if not _coconut_match_kwargs:  #476 (line in Coconut source)
                            _coconut_match_check_1 = True  #476 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #476 (line in Coconut source)
                        _coconut_match_check_1 = None  #476 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_7, Empty, 'Empty', 0, ())  #476 (line in Coconut source)
            if _coconut_match_check_1:  #476 (line in Coconut source)

                return b"\1"  #476 (line in Coconut source)

        if not _coconut_match_check_1:  #477 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #477 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #477 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #477 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Range if TYPE_CHECKING or _coconut_type(Range) is _coconut_type else _coconut_checkable(Range)):  #477 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Range, 'Range', 2)  # type: _coconut_matched_fields  #477 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #477 (line in Coconut source)
                        _coconut_match_set_name_lower = _coconut_match_temp_10[0]  #477 (line in Coconut source)
                        _coconut_match_set_name_upper = _coconut_match_temp_10[1]  #477 (line in Coconut source)
                        if not _coconut_match_kwargs:  #477 (line in Coconut source)
                            _coconut_match_check_1 = True  #477 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #477 (line in Coconut source)
                        _coconut_match_check_1 = None  #477 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, Range, 'Range', 2, ())  #477 (line in Coconut source)
            if _coconut_match_check_1:  #477 (line in Coconut source)
                func = _coconut_match_set_name_func  #477 (line in Coconut source)
                lower = _coconut_match_set_name_lower  #477 (line in Coconut source)
                upper = _coconut_match_set_name_upper  #477 (line in Coconut source)

                flags, left = _bound(func, lower, 2, 8)  #478 (line in Coconut source)
                more_flags, right = _bound(func, upper, 4, 16)  #479 (line in Coconut source)
                return bytes([flags | more_flags,]) + left + right  #480 (line in Coconut source)



        if not _coconut_match_check_1:  #471 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def range_[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #471 (line in Coconut source)




_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #483 (line in Coconut source)

def multirange(func: _coconut.typing.Callable[[_coconut_typevar_A_6], Encoding], xs: Multirange[_coconut_typevar_A_6]) -> Encoding:  #483 (line in Coconut source)
    """
    multirange :: (a -> Encoding) -> Multirange a -> Encoding
    """  #486 (line in Coconut source)
    return int4_int32(len(xs)) + b"".join((sized(range_(func, x)) for x in xs))  #487 (line in Coconut source)


#: int4range :: Range Int32 -> Encoding
if not TYPE_CHECKING: _coconut_lazy_annotate_def(multirange)  #483 (line in Coconut source)


int4range: _coconut.typing.Callable[[AnyRange[int]], Encoding] = _coconut_partial(range_, int4_int32)  #491 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #491 (line in Coconut source)
#: int8range :: Range Int64 -> Encoding
int8range: _coconut.typing.Callable[[AnyRange[int]], Encoding] = _coconut_partial(range_, int8_int64)  #493 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #493 (line in Coconut source)
#: numrange :: Range Scientific -> Encoding
numrange: _coconut.typing.Callable[[AnyRange[Scientific]], Encoding] = _coconut_partial(range_, numeric)  #495 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #495 (line in Coconut source)
#: tsrange_int :: Range LocalTime -> Encoding
tsrange_int: _coconut.typing.Callable[[AnyRange[LocalTime]], Encoding] = _coconut_partial(range_, timestamp_int)  #497 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #497 (line in Coconut source)
#: tsrange_float :: Range LocalTime -> Encoding
tsrange_float: _coconut.typing.Callable[[AnyRange[LocalTime]], Encoding] = _coconut_partial(range_, timestamp_float)  #499 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #499 (line in Coconut source)
#: tstzrange_int :: Range UTCTime -> Encoding
tstzrange_int: _coconut.typing.Callable[[AnyRange[UTCTime]], Encoding] = _coconut_partial(range_, timestamptz_int)  #501 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #501 (line in Coconut source)
#: tstzrange_float :: Range UTCTime -> Encoding
tstzrange_float: _coconut.typing.Callable[[AnyRange[UTCTime]], Encoding] = _coconut_partial(range_, timestamptz_float)  #503 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #503 (line in Coconut source)
#: daterange :: Range Day -> Encoding
daterange: _coconut.typing.Callable[[AnyRange[Day]], Encoding] = _coconut_partial(range_, date)  #505 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #505 (line in Coconut source)

#: int4multirange :: Multirange Int32 -> Encoding
int4multirange: _coconut.typing.Callable[[Multirange[int]], Encoding] = _coconut_partial(multirange, int4_int32)  #508 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #508 (line in Coconut source)
#: int8multirange :: Multirange Int64 -> Encoding
int8multirange: _coconut.typing.Callable[[Multirange[int]], Encoding] = _coconut_partial(multirange, int8_int64)  #510 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #510 (line in Coconut source)
#: nummultirange :: Multirange Scientific -> Encoding
nummultirange: _coconut.typing.Callable[[Multirange[Scientific]], Encoding] = _coconut_partial(multirange, numeric)  #512 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #512 (line in Coconut source)
#: tsmultirange_int :: Multirange LocalTime -> Encoding
tsmultirange_int: _coconut.typing.Callable[[Multirange[LocalTime]], Encoding] = _coconut_partial(multirange, timestamp_int)  #514 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #514 (line in Coconut source)
#: tsmultirange_float :: Multirange LocalTime -> Encoding
tsmultirange_float: _coconut.typing.Callable[[Multirange[LocalTime]], Encoding] = _coconut_partial(multirange, timestamp_float)  #516 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #516 (line in Coconut source)
#: tstzmultirange_int :: Multirange UTCTime -> Encoding
tstzmultirange_int: _coconut.typing.Callable[[Multirange[UTCTime]], Encoding] = _coconut_partial(multirange, timestamptz_int)  #518 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #518 (line in Coconut source)
#: tstzmultirange_float :: Multirange UTCTime -> Encoding
tstzmultirange_float: _coconut.typing.Callable[[Multirange[UTCTime]], Encoding] = _coconut_partial(multirange, timestamptz_float)  #520 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #520 (line in Coconut source)
#: datemultirange :: Multirange Day -> Encoding
datemultirange: _coconut.typing.Callable[[Multirange[Day]], Encoding] = _coconut_partial(multirange, date)  #522 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #522 (line in Coconut source)


__all__ = [  #525 (line in Coconut source)
    "Array",  #526 (line in Coconut source)
    "array",  #527 (line in Coconut source)
    "array_foldable",  #528 (line in Coconut source)
    "array_vector",  #529 (line in Coconut source)
    "bool",  #530 (line in Coconut source)
    "bytea_lazy",  #531 (line in Coconut source)
    "bytea_strict",  #532 (line in Coconut source)
    "char_utf8",  #533 (line in Coconut source)
    "composite",  #534 (line in Coconut source)
    "Composite",  #535 (line in Coconut source)
    "date",  #536 (line in Coconut source)
    "datemultirange",  #537 (line in Coconut source)
    "daterange",  #538 (line in Coconut source)
    "dimensionArray",  #539 (line in Coconut source)
    "Encoding",  #540 (line in Coconut source)
    "encodingArray",  #541 (line in Coconut source)
    "encodingBytes",  #542 (line in Coconut source)
    "EPOCH",  #543 (line in Coconut source)
    "field",  #544 (line in Coconut source)
    "float4",  #545 (line in Coconut source)
    "float8",  #546 (line in Coconut source)
    "hStore_foldable",  #547 (line in Coconut source)
    "hStore_hashMap",  #548 (line in Coconut source)
    "hStore_map",  #549 (line in Coconut source)
    "inet",  #550 (line in Coconut source)
    "int2_int16",  #551 (line in Coconut source)
    "int2_word16",  #552 (line in Coconut source)
    "int4_int32",  #553 (line in Coconut source)
    "int4_word32",  #554 (line in Coconut source)
    "int4multirange",  #555 (line in Coconut source)
    "int4range",  #556 (line in Coconut source)
    "int8_int64",  #557 (line in Coconut source)
    "int8_word64",  #558 (line in Coconut source)
    "int8multirange",  #559 (line in Coconut source)
    "int8range",  #560 (line in Coconut source)
    "interval_float",  #561 (line in Coconut source)
    "interval_int",  #562 (line in Coconut source)
    "json_ast",  #563 (line in Coconut source)
    "json_bytes",  #564 (line in Coconut source)
    "json_bytes_lazy",  #565 (line in Coconut source)
    "jsonb_ast",  #566 (line in Coconut source)
    "jsonb_bytes",  #567 (line in Coconut source)
    "jsonb_bytes_lazy",  #568 (line in Coconut source)
    "macaddr",  #569 (line in Coconut source)
    "multirange",  #570 (line in Coconut source)
    "nullableArray_vector",  #571 (line in Coconut source)
    "nullArray",  #572 (line in Coconut source)
    "nullField",  #573 (line in Coconut source)
    "numeric",  #574 (line in Coconut source)
    "nummultirange",  #575 (line in Coconut source)
    "numrange",  #576 (line in Coconut source)
    "range_",  #577 (line in Coconut source)
    "sized",  #578 (line in Coconut source)
    "text_lazy",  #579 (line in Coconut source)
    "text_strict",  #580 (line in Coconut source)
    "time_float",  #581 (line in Coconut source)
    "time_int",  #582 (line in Coconut source)
    "timestamp_float",  #583 (line in Coconut source)
    "timestamp_int",  #584 (line in Coconut source)
    "timestamptz_float",  #585 (line in Coconut source)
    "timestamptz_int",  #586 (line in Coconut source)
    "timetz_float",  #587 (line in Coconut source)
    "timetz_int",  #588 (line in Coconut source)
    "tsmultirange_float",  #589 (line in Coconut source)
    "tsmultirange_int",  #590 (line in Coconut source)
    "tsrange_float",  #591 (line in Coconut source)
    "tsrange_int",  #592 (line in Coconut source)
    "tstzmultirange_float",  #593 (line in Coconut source)
    "tstzmultirange_int",  #594 (line in Coconut source)
    "tstzrange_float",  #595 (line in Coconut source)
    "tstzrange_int",  #596 (line in Coconut source)
    "uuid"]  #597 (line in Coconut source)
