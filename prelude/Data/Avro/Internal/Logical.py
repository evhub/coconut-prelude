#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2d52a020

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../../../prelude-source/Data/Avro/Internal/Logical.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Avro.Internal.Logical (the avro package): between the numbers, bytes, and
text that are written and what a schema's logical type says that they mean.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



from decimal import Decimal as _Decimal  #6 (line in Coconut source)
from fractions import Fraction as _Fraction  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Date  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import Decimal  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import LocalTimestampMicros  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import LocalTimestampMillis  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import LogicalType  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import SchemaError  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimeMicros  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimeMillis  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimestampMicros  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import TimestampMillis  #11 (line in Coconut source)
from prelude.Data.Avro.Schema.Schema import UUID  #11 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #15 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #16 (line in Coconut source)
from prelude.Data.Time.Clock import NominalDiffTime  #16 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #16 (line in Coconut source)
from prelude.Data.Time.Clock import posixSecondsToUTCTime  #16 (line in Coconut source)
from prelude.Data.Time.Clock import utcTimeToPOSIXSeconds  #16 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #19 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeOfDay  #19 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #19 (line in Coconut source)
from prelude.Data.Time.LocalTime import timeOfDayToTime  #19 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  #19 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalTime  #19 (line in Coconut source)
import prelude.Data.UUID as _UUID  #22 (line in Coconut source)

_EPOCH = 40587  # (1970-01-01 as a Day)  #24 (line in Coconut source)
_MILLI = 10**9  # (in picoseconds)  #25 (line in Coconut source)
_MICRO = 10**6  #26 (line in Coconut source)


def _posix(t: UTCTime) -> int:  #29 (line in Coconut source)
    return utcTimeToPOSIXSeconds(t).picoseconds  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix)  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def _from_posix(picoseconds: int) -> UTCTime:  #32 (line in Coconut source)
    return _coconut_tail_call_of(posixSecondsToUTCTime)(NominalDiffTime(picoseconds))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_posix)  #32 (line in Coconut source)


class Raw(_coconut.NamedTuple("Raw", [("value", '_coconut.typing.Union[int, bytes, str]')])):  #36 (line in Coconut source)
    """Something that's already what's written, whatever its schema means by it."""  #37 (line in Coconut source)


    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ('value',)  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        value: _coconut.typing.Union[int, bytes, str]  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #36 (line in Coconut source)

if TYPE_CHECKING:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    def to_raw(logical: _coconut.typing.Optional[LogicalType], x: T.Any) -> T.Any:  #40 (line in Coconut source)
        """
    What's written for something with a logical type. What already is that, such as
    an int for a date, is left as it is.
    """  #40 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Date, 'Date', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Day, 'Day', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, TimeMillis, 'TimeMillis', 0)  # type: _coconut_matched_fields  #49 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, TimeMicros, 'TimeMicros', 0)  # type: _coconut_matched_fields  #50 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, TimestampMillis, 'TimestampMillis', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TimestampMicros, 'TimestampMicros', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, LocalTimestampMillis, 'LocalTimestampMillis', 0)  # type: _coconut_matched_fields  #54 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, LocalTimestampMicros, 'LocalTimestampMicros', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, UUID, 'UUID', 0)  # type: _coconut_matched_fields  #58 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, Decimal, 'Decimal', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
        if _coconut.isinstance(x, Raw):  #46 (line in Coconut source)
            _coconut_case_x_0 = x.value  #46 (line in Coconut source)
            return _coconut_case_x_0  #46 (line in Coconut source)
        if logical is None:  #47 (line in Coconut source)
            return x  #47 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Date, _coconut.typing.cast(Date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #48 (line in Coconut source)
        _coconut_case_item_0 = x  #48 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_0) and _coconut.bool():  #48 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, Day)  #48 (line in Coconut source)
            n = _coconut.data_fields_tuple(_coconut.fields_of(Day)(_coconut_case_item_0))[0]  #48 (line in Coconut source)
            return n - _EPOCH  #48 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(TimeMillis, _coconut.typing.cast(TimeMillis, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #49 (line in Coconut source)
        _coconut_case_item_1 = x  #49 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(DiffTime, _coconut.typing.cast(DiffTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #49 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_1) and _coconut.bool():  #49 (line in Coconut source)
            _coconut_case_t_0 = _coconut_sentinel  #49 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_2)  #49 (line in Coconut source)
            return _coconut_case_t_0.picoseconds // _MILLI  #49 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(TimeMicros, _coconut.typing.cast(TimeMicros, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #50 (line in Coconut source)
        _coconut_case_item_2 = x  #50 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(DiffTime, _coconut.typing.cast(DiffTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #50 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_3) and _coconut.bool():  #50 (line in Coconut source)
            _coconut_case_t_1 = _coconut_sentinel  #50 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_4)  #50 (line in Coconut source)
            return _coconut_case_t_1.picoseconds // _MICRO  #50 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(TimeOfDay, _coconut.typing.cast(TimeOfDay, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #51 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_5):  #51 (line in Coconut source)
            _coconut_case_logical_0 = _coconut_case_t_2 = _coconut_sentinel  #51 (line in Coconut source)
            return to_raw(_coconut_case_logical_0, timeOfDayToTime(_coconut_case_t_2))  #51 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(TimestampMillis, _coconut.typing.cast(TimestampMillis, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #52 (line in Coconut source)
        _coconut_case_item_3 = x  #52 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #52 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_6) and _coconut.bool():  #52 (line in Coconut source)
            _coconut_case_t_3 = _coconut_sentinel  #52 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_3, _coconut_case_instance_7)  #52 (line in Coconut source)
            return _posix(_coconut_case_t_3) // _MILLI  #52 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(TimestampMicros, _coconut.typing.cast(TimestampMicros, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        _coconut_case_item_4 = x  #53 (line in Coconut source)
        _coconut_case_instance_9 = _coconut.instance_of(UTCTime, _coconut.typing.cast(UTCTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #53 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_8) and _coconut.bool():  #53 (line in Coconut source)
            _coconut_case_t_4 = _coconut_sentinel  #53 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_4, _coconut_case_instance_9)  #53 (line in Coconut source)
            return _posix(_coconut_case_t_4) // _MICRO  #53 (line in Coconut source)
        _coconut_case_instance_10 = _coconut.instance_of(LocalTimestampMillis, _coconut.typing.cast(LocalTimestampMillis, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #54 (line in Coconut source)
        _coconut_case_item_5 = x  #54 (line in Coconut source)
        _coconut_case_instance_11 = _coconut.instance_of(LocalTime, _coconut.typing.cast(LocalTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #54 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_10) and _coconut.bool():  #54 (line in Coconut source)
            _coconut_case_t_5 = _coconut_sentinel  #54 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_5, _coconut_case_instance_11)  #54 (line in Coconut source)
            return _posix(localTimeToUTC(utc, _coconut_case_t_5)) // _MILLI  #55 (line in Coconut source)
        _coconut_case_instance_12 = _coconut.instance_of(LocalTimestampMicros, _coconut.typing.cast(LocalTimestampMicros, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        _coconut_case_item_6 = x  #56 (line in Coconut source)
        _coconut_case_instance_13 = _coconut.instance_of(LocalTime, _coconut.typing.cast(LocalTime, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #56 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_12) and _coconut.bool():  #56 (line in Coconut source)
            _coconut_case_t_6 = _coconut_sentinel  #56 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_6, _coconut_case_instance_13)  #56 (line in Coconut source)
            return _posix(localTimeToUTC(utc, _coconut_case_t_6)) // _MICRO  #57 (line in Coconut source)
        _coconut_case_instance_14 = _coconut.instance_of(UUID, _coconut.typing.cast(UUID, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #58 (line in Coconut source)
        _coconut_case_item_7 = x  #58 (line in Coconut source)
        _coconut_case_instance_15 = _coconut.instance_of(_UUID.UUID, _coconut.typing.cast(_UUID.UUID, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #58 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_14) and _coconut.bool():  #58 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #58 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_7, _coconut_case_instance_15)  #58 (line in Coconut source)
            return _UUID.toString(_coconut_case_x_1)  #58 (line in Coconut source)
        _coconut_case_item_8 = x  #59 (line in Coconut source)
        if _coconut.isinstance(logical, Decimal) and _coconut.bool():  #59 (line in Coconut source)
            _coconut_case_x_2 = _coconut_sentinel  #59 (line in Coconut source)
            precision = _coconut.data_fields_tuple(_coconut.fields_of(Decimal)(logical))[0]  #59 (line in Coconut source)
            scale = _coconut.data_fields_tuple(_coconut.fields_of(Decimal)(logical))[1]  #59 (line in Coconut source)
            unscaled = _Fraction(_coconut_case_x_2) * 10**scale  #60 (line in Coconut source)
            if unscaled.denominator != 1 or abs(unscaled) >= 10**precision:  #61 (line in Coconut source)
                raise SchemaError(f"{_coconut_case_x_2} isn't a decimal({precision},{scale})")  #62 (line in Coconut source)
            return int(unscaled)  #63 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #64 (line in Coconut source)
        return _coconut_case_x_3  #64 (line in Coconut source)


else:  #40 (line in Coconut source)
    @_coconut_tco  #40 (line in Coconut source)
    @_coconut_match_params('0 logical, x', {"logical": '_coconut.typing.Optional[LogicalType]', "x": 'T.Any', "return": 'T.Any'})  #40 (line in Coconut source)
    def to_raw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #40 (line in Coconut source)
        """
    What's written for something with a logical type. What already is that, such as
    an int for a date, is left as it is.
    """  #40 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #40 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #40 (line in Coconut source)
        while True:  #40 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #40 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #40 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #40 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #40 (line in Coconut source)
            if not _coconut_match_check_0:  #46 (line in Coconut source)
                if _coconut_match_args_len == 2:  #46 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #46 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Raw):  #46 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Raw and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Raw, 'Raw', 1)  #46 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #46 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #46 (line in Coconut source)
                            if not _coconut_match_kwargs:  #46 (line in Coconut source)
                                _coconut_match_check_0 = True  #46 (line in Coconut source)
                if _coconut_match_check_0:  #46 (line in Coconut source)
                    x = _coconut_match_set_name_x  #46 (line in Coconut source)

                    return x  #46 (line in Coconut source)

            if not _coconut_match_check_0:  #47 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #47 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #47 (line in Coconut source)
                    if _coconut_match_args[0] is None:  #47 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #47 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_2  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
                if _coconut_match_check_0:  #47 (line in Coconut source)
                    x = _coconut_match_set_name_x  #47 (line in Coconut source)

                    return x  #47 (line in Coconut source)

            if not _coconut_match_check_0:  #48 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #48 (line in Coconut source)
                if _coconut_match_args_len == 2:  #48 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #48 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #48 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_3, Date if TYPE_CHECKING or _coconut_type(Date) is _coconut_type else _coconut_checkable(Date))) and (_coconut.isinstance(_coconut_match_temp_4, Day if TYPE_CHECKING or _coconut_type(Day) is _coconut_type else _coconut_checkable(Day))):  #48 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_3, Date, 'Date', 0)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_4, Day, 'Day', 1)  # type: _coconut_matched_fields  #48 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_6 is not None):  #48 (line in Coconut source)
                            _coconut_match_set_name_n = _coconut_match_temp_6[0]  #48 (line in Coconut source)
                            if not _coconut_match_kwargs:  #48 (line in Coconut source)
                                _coconut_match_check_0 = True  #48 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #48 (line in Coconut source)
                            _coconut_match_check_0 = None  #48 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_3, Date, 'Date', 0, ())  #48 (line in Coconut source)
                if _coconut_match_check_0:  #48 (line in Coconut source)
                    n = _coconut_match_set_name_n  #48 (line in Coconut source)

                    return n - _EPOCH  #48 (line in Coconut source)

            if not _coconut_match_check_0:  #49 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #49 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #49 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[0]  #49 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #49 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, TimeMillis if TYPE_CHECKING or _coconut_type(TimeMillis) is _coconut_type else _coconut_checkable(TimeMillis)):  #49 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_7, TimeMillis, 'TimeMillis', 0)  # type: _coconut_matched_fields  #49 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and ((isinstance)(_coconut_match_temp_8, DiffTime)):  #49 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_8  #49 (line in Coconut source)
                            if not _coconut_match_kwargs:  #49 (line in Coconut source)
                                _coconut_match_check_0 = True  #49 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #49 (line in Coconut source)
                            _coconut_match_check_0 = None  #49 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_7, TimeMillis, 'TimeMillis', 0, ())  #49 (line in Coconut source)
                if _coconut_match_check_0:  #49 (line in Coconut source)
                    t = _coconut_match_set_name_t  #49 (line in Coconut source)

                    return t.picoseconds // _MILLI  #49 (line in Coconut source)

            if not _coconut_match_check_0:  #50 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #50 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #50 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0]  #50 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #50 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_10, TimeMicros if TYPE_CHECKING or _coconut_type(TimeMicros) is _coconut_type else _coconut_checkable(TimeMicros)):  #50 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_10, TimeMicros, 'TimeMicros', 0)  # type: _coconut_matched_fields  #50 (line in Coconut source)
                        if (_coconut_match_temp_12 is not None) and ((isinstance)(_coconut_match_temp_11, DiffTime)):  #50 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_11  #50 (line in Coconut source)
                            if not _coconut_match_kwargs:  #50 (line in Coconut source)
                                _coconut_match_check_0 = True  #50 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #50 (line in Coconut source)
                            _coconut_match_check_0 = None  #50 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_10, TimeMicros, 'TimeMicros', 0, ())  #50 (line in Coconut source)
                if _coconut_match_check_0:  #50 (line in Coconut source)
                    t = _coconut_match_set_name_t  #50 (line in Coconut source)

                    return t.picoseconds // _MICRO  #50 (line in Coconut source)

            if not _coconut_match_check_0:  #51 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #51 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("logical" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #51 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("logical")  #51 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #51 (line in Coconut source)
                    _coconut_match_set_name_logical = _coconut_match_temp_13  #51 (line in Coconut source)
                    if (isinstance)(_coconut_match_temp_14, TimeOfDay):  #51 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_14  #51 (line in Coconut source)
                        if not _coconut_match_kwargs:  #51 (line in Coconut source)
                            _coconut_match_check_0 = True  #51 (line in Coconut source)
                if _coconut_match_check_0:  #51 (line in Coconut source)
                    logical = _coconut_match_set_name_logical  #51 (line in Coconut source)
                    t = _coconut_match_set_name_t  #51 (line in Coconut source)

                    try:  #51 (line in Coconut source)
                        _coconut_tre_check_0 = to_raw is _coconut_recursive_func_0  #51 (line in Coconut source)
                    except _coconut.NameError:  #51 (line in Coconut source)
                        _coconut_tre_check_0 = False  #51 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #51 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(logical, timeOfDayToTime(t))  #51 (line in Coconut source)
                        continue  #51 (line in Coconut source)
                    else:  #51 (line in Coconut source)
                        return _coconut_tail_call_of(to_raw)(logical, timeOfDayToTime(t))  #51 (line in Coconut source)


            if not _coconut_match_check_0:  #52 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #52 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #52 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_args[0]  #52 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #52 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_15, TimestampMillis if TYPE_CHECKING or _coconut_type(TimestampMillis) is _coconut_type else _coconut_checkable(TimestampMillis)):  #52 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, TimestampMillis, 'TimestampMillis', 0)  # type: _coconut_matched_fields  #52 (line in Coconut source)
                        if (_coconut_match_temp_17 is not None) and ((isinstance)(_coconut_match_temp_16, UTCTime)):  #52 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_16  #52 (line in Coconut source)
                            if not _coconut_match_kwargs:  #52 (line in Coconut source)
                                _coconut_match_check_0 = True  #52 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #52 (line in Coconut source)
                            _coconut_match_check_0 = None  #52 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_15, TimestampMillis, 'TimestampMillis', 0, ())  #52 (line in Coconut source)
                if _coconut_match_check_0:  #52 (line in Coconut source)
                    t = _coconut_match_set_name_t  #52 (line in Coconut source)

                    return _posix(t) // _MILLI  #52 (line in Coconut source)

            if not _coconut_match_check_0:  #53 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #53 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #53 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_args[0]  #53 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #53 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, TimestampMicros if TYPE_CHECKING or _coconut_type(TimestampMicros) is _coconut_type else _coconut_checkable(TimestampMicros)):  #53 (line in Coconut source)
                        _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, TimestampMicros, 'TimestampMicros', 0)  # type: _coconut_matched_fields  #53 (line in Coconut source)
                        if (_coconut_match_temp_20 is not None) and ((isinstance)(_coconut_match_temp_19, UTCTime)):  #53 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_19  #53 (line in Coconut source)
                            if not _coconut_match_kwargs:  #53 (line in Coconut source)
                                _coconut_match_check_0 = True  #53 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #53 (line in Coconut source)
                            _coconut_match_check_0 = None  #53 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_18, TimestampMicros, 'TimestampMicros', 0, ())  #53 (line in Coconut source)
                if _coconut_match_check_0:  #53 (line in Coconut source)
                    t = _coconut_match_set_name_t  #53 (line in Coconut source)

                    return _posix(t) // _MICRO  #53 (line in Coconut source)

            if not _coconut_match_check_0:  #54 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #54 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #54 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_args[0]  #54 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #54 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_21, LocalTimestampMillis if TYPE_CHECKING or _coconut_type(LocalTimestampMillis) is _coconut_type else _coconut_checkable(LocalTimestampMillis)):  #54 (line in Coconut source)
                        _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_21, LocalTimestampMillis, 'LocalTimestampMillis', 0)  # type: _coconut_matched_fields  #54 (line in Coconut source)
                        if (_coconut_match_temp_23 is not None) and ((isinstance)(_coconut_match_temp_22, LocalTime)):  #54 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_22  #54 (line in Coconut source)
                            if not _coconut_match_kwargs:  #54 (line in Coconut source)
                                _coconut_match_check_0 = True  #54 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #54 (line in Coconut source)
                            _coconut_match_check_0 = None  #54 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_21, LocalTimestampMillis, 'LocalTimestampMillis', 0, ())  #54 (line in Coconut source)
                if _coconut_match_check_0:  #54 (line in Coconut source)
                    t = _coconut_match_set_name_t  #54 (line in Coconut source)

                    return _posix(localTimeToUTC(utc, t)) // _MILLI  #55 (line in Coconut source)

            if not _coconut_match_check_0:  #56 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #56 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("t" in _coconut_match_kwargs)):  #56 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[0]  #56 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("t")  #56 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_24, LocalTimestampMicros if TYPE_CHECKING or _coconut_type(LocalTimestampMicros) is _coconut_type else _coconut_checkable(LocalTimestampMicros)):  #56 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_24, LocalTimestampMicros, 'LocalTimestampMicros', 0)  # type: _coconut_matched_fields  #56 (line in Coconut source)
                        if (_coconut_match_temp_26 is not None) and ((isinstance)(_coconut_match_temp_25, LocalTime)):  #56 (line in Coconut source)
                            _coconut_match_set_name_t = _coconut_match_temp_25  #56 (line in Coconut source)
                            if not _coconut_match_kwargs:  #56 (line in Coconut source)
                                _coconut_match_check_0 = True  #56 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #56 (line in Coconut source)
                            _coconut_match_check_0 = None  #56 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_24, LocalTimestampMicros, 'LocalTimestampMicros', 0, ())  #56 (line in Coconut source)
                if _coconut_match_check_0:  #56 (line in Coconut source)
                    t = _coconut_match_set_name_t  #56 (line in Coconut source)

                    return _posix(localTimeToUTC(utc, t)) // _MICRO  #57 (line in Coconut source)

            if not _coconut_match_check_0:  #58 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #58 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #58 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[0]  #58 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #58 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_27, UUID if TYPE_CHECKING or _coconut_type(UUID) is _coconut_type else _coconut_checkable(UUID)):  #58 (line in Coconut source)
                        _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, UUID, 'UUID', 0)  # type: _coconut_matched_fields  #58 (line in Coconut source)
                        if (_coconut_match_temp_29 is not None) and ((isinstance)(_coconut_match_temp_28, _UUID.UUID)):  #58 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_28  #58 (line in Coconut source)
                            if not _coconut_match_kwargs:  #58 (line in Coconut source)
                                _coconut_match_check_0 = True  #58 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_29 is None:  #58 (line in Coconut source)
                            _coconut_match_check_0 = None  #58 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_27, UUID, 'UUID', 0, ())  #58 (line in Coconut source)
                if _coconut_match_check_0:  #58 (line in Coconut source)
                    x = _coconut_match_set_name_x  #58 (line in Coconut source)

                    return _coconut_tail_call_of(_UUID.toString)(x)  #58 (line in Coconut source)

            if not _coconut_match_check_0:  #59 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #59 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #59 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[0]  #59 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #59 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_30, Decimal if TYPE_CHECKING or _coconut_type(Decimal) is _coconut_type else _coconut_checkable(Decimal)):  #59 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_fields(_coconut_match_temp_30, Decimal, 'Decimal', 2)  # type: _coconut_matched_fields  #59 (line in Coconut source)
                        if _coconut_match_temp_32 is not None:  #59 (line in Coconut source)
                            _coconut_match_set_name_precision = _coconut_match_temp_32[0]  #59 (line in Coconut source)
                            _coconut_match_set_name_scale = _coconut_match_temp_32[1]  #59 (line in Coconut source)
                            if (isinstance)(_coconut_match_temp_31, (int, _Fraction, _Decimal)):  #59 (line in Coconut source)
                                _coconut_match_set_name_x = _coconut_match_temp_31  #59 (line in Coconut source)
                                if not _coconut_match_kwargs:  #59 (line in Coconut source)
                                    _coconut_match_check_0 = True  #59 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_32 is None:  #59 (line in Coconut source)
                            _coconut_match_check_0 = None  #59 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_30, Decimal, 'Decimal', 2, ())  #59 (line in Coconut source)
                if _coconut_match_check_0:  #59 (line in Coconut source)
                    precision = _coconut_match_set_name_precision  #59 (line in Coconut source)
                    scale = _coconut_match_set_name_scale  #59 (line in Coconut source)
                    x = _coconut_match_set_name_x  #59 (line in Coconut source)

                    unscaled = _Fraction(x) * 10**scale  #60 (line in Coconut source)
                    if unscaled.denominator != 1 or abs(unscaled) >= 10**precision:  #61 (line in Coconut source)
                        raise SchemaError(f"{x} isn't a decimal({precision},{scale})")  #62 (line in Coconut source)
                    return int(unscaled)  #63 (line in Coconut source)

            if not _coconut_match_check_0:  #64 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #64 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #64 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #64 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_33  #64 (line in Coconut source)
                    if not _coconut_match_kwargs:  #64 (line in Coconut source)
                        _coconut_match_check_0 = True  #64 (line in Coconut source)
                if _coconut_match_check_0:  #64 (line in Coconut source)
                    x = _coconut_match_set_name_x  #64 (line in Coconut source)

                    return x  #64 (line in Coconut source)



            if not _coconut_match_check_0:  #40 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def to_raw', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #40 (line in Coconut source)
            return None  #40 (line in Coconut source)

    _coconut_recursive_func_0 = to_raw  #40 (line in Coconut source)



if TYPE_CHECKING:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def from_raw(logical: _coconut.typing.Optional[LogicalType], x: T.Any) -> T.Any:  #67 (line in Coconut source)
        """What something means, in the type that's most like its logical type."""  #67 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, Date, 'Date', 0)  # type: _coconut_matched_fields  #70 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, TimeMillis, 'TimeMillis', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, TimeMicros, 'TimeMicros', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, TimestampMillis, 'TimestampMillis', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, TimestampMicros, 'TimestampMicros', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, LocalTimestampMillis, 'LocalTimestampMillis', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, LocalTimestampMicros, 'LocalTimestampMicros', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, UUID, 'UUID', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Decimal, 'Decimal', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
        _coconut_case_instance_16 = _coconut.instance_of(Date, _coconut.typing.cast(Date, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #70 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_16):  #70 (line in Coconut source)
            _coconut_case_n_0 = x  #70 (line in Coconut source)
            return Day(_coconut_case_n_0 + _EPOCH)  #70 (line in Coconut source)
        _coconut_case_instance_17 = _coconut.instance_of(TimeMillis, _coconut.typing.cast(TimeMillis, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #71 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_17):  #71 (line in Coconut source)
            _coconut_case_n_1 = x  #71 (line in Coconut source)
            return DiffTime(_coconut_case_n_1 * _MILLI)  #71 (line in Coconut source)
        _coconut_case_instance_18 = _coconut.instance_of(TimeMicros, _coconut.typing.cast(TimeMicros, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #72 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_18):  #72 (line in Coconut source)
            _coconut_case_n_2 = x  #72 (line in Coconut source)
            return DiffTime(_coconut_case_n_2 * _MICRO)  #72 (line in Coconut source)
        _coconut_case_instance_19 = _coconut.instance_of(TimestampMillis, _coconut.typing.cast(TimestampMillis, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #73 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_19):  #73 (line in Coconut source)
            _coconut_case_n_3 = x  #73 (line in Coconut source)
            return _from_posix(_coconut_case_n_3 * _MILLI)  #73 (line in Coconut source)
        _coconut_case_instance_20 = _coconut.instance_of(TimestampMicros, _coconut.typing.cast(TimestampMicros, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #74 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_20):  #74 (line in Coconut source)
            _coconut_case_n_4 = x  #74 (line in Coconut source)
            return _from_posix(_coconut_case_n_4 * _MICRO)  #74 (line in Coconut source)
        _coconut_case_instance_21 = _coconut.instance_of(LocalTimestampMillis, _coconut.typing.cast(LocalTimestampMillis, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #75 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_21):  #75 (line in Coconut source)
            _coconut_case_n_5 = x  #75 (line in Coconut source)
            return utcToLocalTime(utc, _from_posix(_coconut_case_n_5 * _MILLI))  #75 (line in Coconut source)
        _coconut_case_instance_22 = _coconut.instance_of(LocalTimestampMicros, _coconut.typing.cast(LocalTimestampMicros, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #76 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_22):  #76 (line in Coconut source)
            _coconut_case_n_6 = x  #76 (line in Coconut source)
            return utcToLocalTime(utc, _from_posix(_coconut_case_n_6 * _MICRO))  #76 (line in Coconut source)
        _coconut_case_instance_23 = _coconut.instance_of(UUID, _coconut.typing.cast(UUID, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #77 (line in Coconut source)
        if _coconut.is_instance(logical, _coconut_case_instance_23):  #77 (line in Coconut source)
            s = x  #77 (line in Coconut source)
            _coconut_case_match_to_0 = _UUID.fromString(s)  #78 (line in Coconut source)
            _coconut_case_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_sentinel  #79 (line in Coconut source)
                found = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #79 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                if _coconut_match_temp_34 is not None:  #79 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_34[0]  #79 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_case_match_check_0:  #79 (line in Coconut source)
                found = _coconut_match_set_name_found  #79 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
                return found  #80 (line in Coconut source)
            if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
                raise SchemaError(f"{s!r} isn't a UUID")  #82 (line in Coconut source)

            return None  #77 (line in Coconut source)
        if _coconut.isinstance(logical, Decimal):  #83 (line in Coconut source)
            scale = _coconut.data_fields_tuple(_coconut.fields_of(Decimal)(logical))[1]  #83 (line in Coconut source)
            return _Decimal(from_bytes(x)).scaleb(-scale)  #83 (line in Coconut source)
        return x  #84 (line in Coconut source)


else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('1 logical, x', {"logical": '_coconut.typing.Optional[LogicalType]', "x": 'T.Any', "return": 'T.Any'})  #67 (line in Coconut source)
    def from_raw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """What something means, in the type that's most like its logical type."""  #67 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
        if not _coconut_match_check_1:  #70 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #70 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #70 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #70 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #70 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Date if TYPE_CHECKING or _coconut_type(Date) is _coconut_type else _coconut_checkable(Date)):  #70 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_35, Date, 'Date', 0)  # type: _coconut_matched_fields  #70 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_36  #70 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #70 (line in Coconut source)
                        if not _coconut_match_kwargs:  #70 (line in Coconut source)
                            _coconut_match_check_1 = True  #70 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #70 (line in Coconut source)
                        _coconut_match_check_1 = None  #70 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_35, Date, 'Date', 0, ())  #70 (line in Coconut source)
            if _coconut_match_check_1:  #70 (line in Coconut source)
                n = _coconut_match_set_name_n  #70 (line in Coconut source)

                return _coconut_tail_call_of(Day)(n + _EPOCH)  #70 (line in Coconut source)

        if not _coconut_match_check_1:  #71 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #71 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #71 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #71 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #71 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, TimeMillis if TYPE_CHECKING or _coconut_type(TimeMillis) is _coconut_type else _coconut_checkable(TimeMillis)):  #71 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_38, TimeMillis, 'TimeMillis', 0)  # type: _coconut_matched_fields  #71 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_39  #71 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #71 (line in Coconut source)
                        if not _coconut_match_kwargs:  #71 (line in Coconut source)
                            _coconut_match_check_1 = True  #71 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #71 (line in Coconut source)
                        _coconut_match_check_1 = None  #71 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_38, TimeMillis, 'TimeMillis', 0, ())  #71 (line in Coconut source)
            if _coconut_match_check_1:  #71 (line in Coconut source)
                n = _coconut_match_set_name_n  #71 (line in Coconut source)

                return _coconut_tail_call_of(DiffTime)(n * _MILLI)  #71 (line in Coconut source)

        if not _coconut_match_check_1:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #72 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #72 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, TimeMicros if TYPE_CHECKING or _coconut_type(TimeMicros) is _coconut_type else _coconut_checkable(TimeMicros)):  #72 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_41, TimeMicros, 'TimeMicros', 0)  # type: _coconut_matched_fields  #72 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_42  #72 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #72 (line in Coconut source)
                        if not _coconut_match_kwargs:  #72 (line in Coconut source)
                            _coconut_match_check_1 = True  #72 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #72 (line in Coconut source)
                        _coconut_match_check_1 = None  #72 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_41, TimeMicros, 'TimeMicros', 0, ())  #72 (line in Coconut source)
            if _coconut_match_check_1:  #72 (line in Coconut source)
                n = _coconut_match_set_name_n  #72 (line in Coconut source)

                return _coconut_tail_call_of(DiffTime)(n * _MICRO)  #72 (line in Coconut source)

        if not _coconut_match_check_1:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0]  #73 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #73 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, TimestampMillis if TYPE_CHECKING or _coconut_type(TimestampMillis) is _coconut_type else _coconut_checkable(TimestampMillis)):  #73 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_44, TimestampMillis, 'TimestampMillis', 0)  # type: _coconut_matched_fields  #73 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_45  #73 (line in Coconut source)
                    if _coconut_match_temp_46 is not None:  #73 (line in Coconut source)
                        if not _coconut_match_kwargs:  #73 (line in Coconut source)
                            _coconut_match_check_1 = True  #73 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #73 (line in Coconut source)
                        _coconut_match_check_1 = None  #73 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_44, TimestampMillis, 'TimestampMillis', 0, ())  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)
                n = _coconut_match_set_name_n  #73 (line in Coconut source)

                return _coconut_tail_call_of(_from_posix)(n * _MILLI)  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0]  #74 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #74 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_47, TimestampMicros if TYPE_CHECKING or _coconut_type(TimestampMicros) is _coconut_type else _coconut_checkable(TimestampMicros)):  #74 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_47, TimestampMicros, 'TimestampMicros', 0)  # type: _coconut_matched_fields  #74 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_48  #74 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #74 (line in Coconut source)
                        if not _coconut_match_kwargs:  #74 (line in Coconut source)
                            _coconut_match_check_1 = True  #74 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #74 (line in Coconut source)
                        _coconut_match_check_1 = None  #74 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_47, TimestampMicros, 'TimestampMicros', 0, ())  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                n = _coconut_match_set_name_n  #74 (line in Coconut source)

                return _coconut_tail_call_of(_from_posix)(n * _MICRO)  #74 (line in Coconut source)

        if not _coconut_match_check_1:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[0]  #75 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #75 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, LocalTimestampMillis if TYPE_CHECKING or _coconut_type(LocalTimestampMillis) is _coconut_type else _coconut_checkable(LocalTimestampMillis)):  #75 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_fields(_coconut_match_temp_50, LocalTimestampMillis, 'LocalTimestampMillis', 0)  # type: _coconut_matched_fields  #75 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_51  #75 (line in Coconut source)
                    if _coconut_match_temp_52 is not None:  #75 (line in Coconut source)
                        if not _coconut_match_kwargs:  #75 (line in Coconut source)
                            _coconut_match_check_1 = True  #75 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_52 is None:  #75 (line in Coconut source)
                        _coconut_match_check_1 = None  #75 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_50, LocalTimestampMillis, 'LocalTimestampMillis', 0, ())  #75 (line in Coconut source)
            if _coconut_match_check_1:  #75 (line in Coconut source)
                n = _coconut_match_set_name_n  #75 (line in Coconut source)

                return _coconut_tail_call_of(utcToLocalTime)(utc, _from_posix(n * _MILLI))  #75 (line in Coconut source)

        if not _coconut_match_check_1:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("n" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0]  #76 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("n")  #76 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_53, LocalTimestampMicros if TYPE_CHECKING or _coconut_type(LocalTimestampMicros) is _coconut_type else _coconut_checkable(LocalTimestampMicros)):  #76 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_53, LocalTimestampMicros, 'LocalTimestampMicros', 0)  # type: _coconut_matched_fields  #76 (line in Coconut source)
                    _coconut_match_set_name_n = _coconut_match_temp_54  #76 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #76 (line in Coconut source)
                        if not _coconut_match_kwargs:  #76 (line in Coconut source)
                            _coconut_match_check_1 = True  #76 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #76 (line in Coconut source)
                        _coconut_match_check_1 = None  #76 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_53, LocalTimestampMicros, 'LocalTimestampMicros', 0, ())  #76 (line in Coconut source)
            if _coconut_match_check_1:  #76 (line in Coconut source)
                n = _coconut_match_set_name_n  #76 (line in Coconut source)

                return _coconut_tail_call_of(utcToLocalTime)(utc, _from_posix(n * _MICRO))  #76 (line in Coconut source)

        if not _coconut_match_check_1:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[0]  #77 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, UUID if TYPE_CHECKING or _coconut_type(UUID) is _coconut_type else _coconut_checkable(UUID)):  #77 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_fields(_coconut_match_temp_56, UUID, 'UUID', 0)  # type: _coconut_matched_fields  #77 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_57  #77 (line in Coconut source)
                    if _coconut_match_temp_58 is not None:  #77 (line in Coconut source)
                        if not _coconut_match_kwargs:  #77 (line in Coconut source)
                            _coconut_match_check_1 = True  #77 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_58 is None:  #77 (line in Coconut source)
                        _coconut_match_check_1 = None  #77 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_56, UUID, 'UUID', 0, ())  #77 (line in Coconut source)
            if _coconut_match_check_1:  #77 (line in Coconut source)
                s = _coconut_match_set_name_s  #77 (line in Coconut source)

                _coconut_case_match_to_0 = _UUID.fromString(s)  #78 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #79 (line in Coconut source)
                if TYPE_CHECKING:  #79 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_sentinel  #79 (line in Coconut source)
                    found = _coconut_sentinel  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #79 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #79 (line in Coconut source)
                        _coconut_match_set_name_found = _coconut_match_temp_34[0]  #79 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #79 (line in Coconut source)
                if _coconut_case_match_check_0:  #79 (line in Coconut source)
                    found = _coconut_match_set_name_found  #79 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
                    return found  #80 (line in Coconut source)
                if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
                    raise SchemaError(f"{s!r} isn't a UUID")  #82 (line in Coconut source)

        if not _coconut_match_check_1:  #83 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #83 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #83 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0]  #83 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #83 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_59, Decimal if TYPE_CHECKING or _coconut_type(Decimal) is _coconut_type else _coconut_checkable(Decimal)):  #83 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_59, Decimal, 'Decimal', 2)  # type: _coconut_matched_fields  #83 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_60  #83 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #83 (line in Coconut source)
                        _coconut_match_set_name_scale = _coconut_match_temp_61[1]  #83 (line in Coconut source)
                        if not _coconut_match_kwargs:  #83 (line in Coconut source)
                            _coconut_match_check_1 = True  #83 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #83 (line in Coconut source)
                        _coconut_match_check_1 = None  #83 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_59, Decimal, 'Decimal', 2, ())  #83 (line in Coconut source)
            if _coconut_match_check_1:  #83 (line in Coconut source)
                scale = _coconut_match_set_name_scale  #83 (line in Coconut source)
                x = _coconut_match_set_name_x  #83 (line in Coconut source)

                return _coconut_tail_call_of(_Decimal(from_bytes(x)).scaleb)(-scale)  #83 (line in Coconut source)

        if not _coconut_match_check_1:  #84 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #84 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("x" in _coconut_match_kwargs)):  #84 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x")  #84 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_62  #84 (line in Coconut source)
                if not _coconut_match_kwargs:  #84 (line in Coconut source)
                    _coconut_match_check_1 = True  #84 (line in Coconut source)
            if _coconut_match_check_1:  #84 (line in Coconut source)
                x = _coconut_match_set_name_x  #84 (line in Coconut source)

                return x  #84 (line in Coconut source)



        if not _coconut_match_check_1:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def from_raw', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #67 (line in Coconut source)




if TYPE_CHECKING:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    def from_bytes(x: _coconut.typing.Union[int, bytes]) -> int:  #87 (line in Coconut source)
        """A decimal's digits, which are two's complement if they're bytes."""  #87 (line in Coconut source)

        if _coconut.isinstance(x, bytes):  #90 (line in Coconut source)
            _coconut_case_x_4 = x  #90 (line in Coconut source)
            return int.from_bytes(_coconut_case_x_4, "big", signed=True)  #90 (line in Coconut source)
        return x  #91 (line in Coconut source)


else:  #87 (line in Coconut source)
    @_coconut_tco  #87 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[int, bytes]', "return": 'int'})  #87 (line in Coconut source)
    def from_bytes(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #87 (line in Coconut source)
        """A decimal's digits, which are two's complement if they're bytes."""  #87 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #87 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #87 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #87 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #87 (line in Coconut source)
        if not _coconut_match_check_2:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_63, bytes):  #90 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_63  #90 (line in Coconut source)
                    if not _coconut_match_kwargs:  #90 (line in Coconut source)
                        _coconut_match_check_2 = True  #90 (line in Coconut source)
            if _coconut_match_check_2:  #90 (line in Coconut source)
                x = _coconut_match_set_name_x  #90 (line in Coconut source)

                return _coconut_tail_call_of(int.from_bytes)(x, "big", signed=True)  #90 (line in Coconut source)

        if not _coconut_match_check_2:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_64  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_2 = True  #91 (line in Coconut source)
            if _coconut_match_check_2:  #91 (line in Coconut source)
                x = _coconut_match_set_name_x  #91 (line in Coconut source)

                return x  #91 (line in Coconut source)



        if _coconut_match_check_2 is False:  #87 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def from_bytes', _coconut_match_args, _coconut_match_kwargs)  #87 (line in Coconut source)




@_coconut_tco  #94 (line in Coconut source)
def to_bytes(n: int, size: _coconut.typing.Optional[int]=None) -> bytes:  #94 (line in Coconut source)
    """A decimal's digits in as few bytes as they fit into, or in this many."""  #95 (line in Coconut source)
    needed = (n if n >= 0 else ~n).bit_length() // 8 + 1  #96 (line in Coconut source)
    if size is not None and needed > size:  #97 (line in Coconut source)
        raise SchemaError(f"{n} doesn't fit into {size} bytes")  #98 (line in Coconut source)
    return _coconut_tail_call_of(n.to_bytes)(needed if size is None else size, "big", signed=True)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(to_bytes)  #94 (line in Coconut source)


__all__ = [  #102 (line in Coconut source)
    "Raw",  #103 (line in Coconut source)
    "to_raw",  #104 (line in Coconut source)
    "from_raw",  #105 (line in Coconut source)
    "from_bytes",  #106 (line in Coconut source)
    "to_bytes"]  #107 (line in Coconut source)
