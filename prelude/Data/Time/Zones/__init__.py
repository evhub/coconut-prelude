#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x35c2cb38

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Data/Time/Zones/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Zones: times in places whose offset from UTC changes (the tz package). A
TimeZone is one offset, and a TZ has all of those that a place has had.

    paris = await loadTZFromDB("Europe/Paris")
    utcToLocalTimeTZ(paris, await getCurrentTime)

For times of day that a place skips, or has twice, see localTimeToUTCFull.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



import math  #11 (line in Coconut source)
from bisect import bisect_right as _bisect_right  #12 (line in Coconut source)

from prelude.base.deriving import deriving  # (Read is a module here)  #14 (line in Coconut source)
from prelude.base.deriving import Read as _Read  # (Read is a module here)  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #16 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #16 (line in Coconut source)
from prelude.Data.Time.Clock.POSIX import utcTimeToPOSIXSeconds  #17 (line in Coconut source)
from prelude.Data.Time.LocalTime import LocalTime  #18 (line in Coconut source)
from prelude.Data.Time.LocalTime import localTimeToUTC  #18 (line in Coconut source)
from prelude.Data.Time.LocalTime import TimeZone  #18 (line in Coconut source)
from prelude.Data.Time.LocalTime import utc  #18 (line in Coconut source)
from prelude.Data.Time.LocalTime import utcToLocalTime  #18 (line in Coconut source)
from prelude.Data.Time.Zones.Read import loadLocalTZ  #21 (line in Coconut source)
from prelude.Data.Time.Zones.Read import loadSystemTZ  #21 (line in Coconut source)
from prelude.Data.Time.Zones.Read import loadTZFromDB  #21 (line in Coconut source)
from prelude.Data.Time.Zones.Read import loadTZFromFile  #21 (line in Coconut source)
from prelude.Data.Time.Zones.Types import _zone_at  # NOQA (private)  #27 (line in Coconut source)
from prelude.Data.Time.Zones.Types import TZ  # NOQA (private)  #27 (line in Coconut source)
from prelude.Data.Time.Zones.Types import utcTZ  # NOQA (private)  #27 (line in Coconut source)


def _index_at(tz: TZ, seconds: int) -> int:  #30 (line in Coconut source)
    return _bisect_right(tz.trans, seconds, 1) - 1  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_index_at)  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _posix(t: UTCTime) -> int:  #33 (line in Coconut source)
    return _coconut_tail_call_of(math.floor)(utcTimeToPOSIXSeconds(t))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_posix)  #33 (line in Coconut source)


def diffForPOSIX(tz: TZ, seconds: int) -> int:  #36 (line in Coconut source)
    """
    diffForPOSIX :: TZ -> Int64 -> Int
    -- the offset from UTC in seconds, at a time in seconds since 1970
    """  #40 (line in Coconut source)
    return tz.diffs[_index_at(tz, seconds)]  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffForPOSIX)  #36 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def timeZoneForPOSIX(tz: TZ, seconds: int) -> TimeZone:  #44 (line in Coconut source)
    """
    timeZoneForPOSIX :: TZ -> Int64 -> TimeZone
    -- the offset at a time. It's rounded down to a minute, which only makes a difference for the
    -- old ones that a place had by its longitude
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(_zone_at)(tz, _index_at(tz, seconds))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeZoneForPOSIX)  #44 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def timeZoneForUTCTime(tz: TZ, t: UTCTime) -> TimeZone:  #53 (line in Coconut source)
    """
    timeZoneForUTCTime :: TZ -> UTCTime -> TimeZone
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(timeZoneForPOSIX)(tz, _posix(t))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(timeZoneForUTCTime)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def utcToLocalTimeTZ(tz: TZ, t: UTCTime) -> LocalTime:  #60 (line in Coconut source)
    """
    utcToLocalTimeTZ :: TZ -> UTCTime -> LocalTime
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(utcToLocalTime)(utc, addUTCTime(diffForPOSIX(tz, _posix(t)), t))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcToLocalTimeTZ)  #60 (line in Coconut source)


@deriving(_Read)  #67 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('FromLocal'))  #68 (line in Coconut source)
class _coconut_union_FromLocal(_coconut.union_base):  #68 (line in Coconut source)
    """
    data FromLocal
      = FLGap {_flIx :: Int, _flRes :: Int64}
      | FLUnique {_flIx :: Int, _flRes :: Int64}
      | FLDouble {_flIx :: Int, _flRes1 :: Int64, _flRes2 :: Int64}
    -- what localToPOSIX finds, with the index of the (first) offset
    """  #75 (line in Coconut source)
    __slots__ = ()  #68 (line in Coconut source)
    if TYPE_CHECKING:  #68 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FLGap], _coconut.typing.Type[FLUnique], _coconut.typing.Type[FLDouble]], ...]]'  #68 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FromLocal]]'  #68 (line in Coconut source)
    else:  #68 (line in Coconut source)
        _coconut_union_variants = ('FLGap', 'FLUnique', 'FLDouble')  #68 (line in Coconut source)
class FLGap(_coconut_union_FromLocal, _coconut.NamedTuple("FLGap", [("ix", 'int'), ("res", 'int')]), _coconut.union_variant):  #76 (line in Coconut source)
    __slots__ = ()  #76 (line in Coconut source)
    _coconut_is_data = True  #76 (line in Coconut source)
    __match_args__ = ('ix', 'res')  #76 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #76 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #76 (line in Coconut source)
    def __eq__(self, other):  #76 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #76 (line in Coconut source)
    def __hash__(self):  #76 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #76 (line in Coconut source)
    if not TYPE_CHECKING:  #76 (line in Coconut source)
        ix: int  #76 (line in Coconut source)
        res: int  #76 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #76 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #76 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #76 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #76 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #76 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ix, res,) = _coconut.data_field_getters(2)  #76 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #76 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ix', 'res'))  #76 (line in Coconut source)
class FLUnique(_coconut_union_FromLocal, _coconut.NamedTuple("FLUnique", [("ix", 'int'), ("res", 'int')]), _coconut.union_variant):  #77 (line in Coconut source)
    __slots__ = ()  #77 (line in Coconut source)
    _coconut_is_data = True  #77 (line in Coconut source)
    __match_args__ = ('ix', 'res')  #77 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #77 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #77 (line in Coconut source)
    def __eq__(self, other):  #77 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #77 (line in Coconut source)
    def __hash__(self):  #77 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #77 (line in Coconut source)
    if not TYPE_CHECKING:  #77 (line in Coconut source)
        ix: int  #77 (line in Coconut source)
        res: int  #77 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #77 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #77 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #77 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #77 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #77 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ix, res,) = _coconut.data_field_getters(2)  #77 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #77 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ix', 'res'))  #77 (line in Coconut source)
class FLDouble(_coconut_union_FromLocal, _coconut.NamedTuple("FLDouble", [("ix", 'int'), ("res1", 'int'), ("res2", 'int')]), _coconut.union_variant):  #78 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('ix', 'res1', 'res2')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        ix: int  #78 (line in Coconut source)
        res1: int  #78 (line in Coconut source)
        res2: int  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ix, res1, res2,) = _coconut.data_field_getters(3)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ix', 'res1', 'res2'))  #78 (line in Coconut source)


if TYPE_CHECKING:  #68 (line in Coconut source)
    FromLocal: _coconut.typing.TypeAlias = FLGap | FLUnique | FLDouble  #68 (line in Coconut source)
else:  #68 (line in Coconut source)
    _coconut_union_FromLocal.__union_variants__ = (FLGap, FLUnique, FLDouble)  #68 (line in Coconut source)
    _coconut_union_FromLocal.__union__ = _coconut_union_FromLocal  #68 (line in Coconut source)
    FromLocal = _coconut_union_FromLocal  #68 (line in Coconut source)

def localToPOSIX(tz: TZ, local: int) -> FromLocal:  #81 (line in Coconut source)
    """
    localToPOSIX :: TZ -> Int64 -> FromLocal
    -- from a local time, as the seconds since 1970 that it would be in UTC
    """  #85 (line in Coconut source)
    i = _index_at(tz, local - 86400)  #86 (line in Coconut source)
    before = local - tz.diffs[i]  #87 (line in Coconut source)
    if i == len(tz.trans) - 1:  #88 (line in Coconut source)
        return FLUnique(i, before)  #89 (line in Coconut source)
    change, after = tz.trans[i + 1], local - tz.diffs[i + 1]  #90 (line in Coconut source)
    _coconut_case_match_to_0 = (before < change, after >= change)  #91 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
    if not TYPE_CHECKING:  #92 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #92 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #92 (line in Coconut source)
        if TYPE_CHECKING:  #92 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #92 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #92 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is False):  #92 (line in Coconut source)
            _coconut_case_match_check_0 = True  #92 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #92 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
        return FLGap(i, before)  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #94 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #94 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is True) and (_coconut_case_match_to_0[1] is False):  #94 (line in Coconut source)
                _coconut_case_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #94 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (True, False)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
            return FLUnique(i, before)  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #96 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] is False) and (_coconut_case_match_to_0[1] is True):  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #96 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (False, True)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
            return FLUnique(i + 1, after)  #97 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #98 (line in Coconut source)
        return FLDouble(i, before, after)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(localToPOSIX)  #81 (line in Coconut source)


@deriving(_Read)  #102 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('LocalToUTCResult'))  #103 (line in Coconut source)
class _coconut_union_LocalToUTCResult(_coconut.union_base):  #103 (line in Coconut source)
    """
    data LocalToUTCResult
      = LTUNone {_ltuResult :: UTCTime, _ltuZone :: TimeZone}
      | LTUUnique {_ltuResult :: UTCTime, _ltuZone :: TimeZone}
      | LTUAmbiguous
          { _ltuFirst :: UTCTime, _ltuSecond :: UTCTime
          , _ltuFirstZone :: TimeZone, _ltuSecondZone :: TimeZone }
    -- LTUNone is for a time that's skipped, as if the clocks hadn't changed yet, and
    -- LTUAmbiguous for one that there is twice
    """  #113 (line in Coconut source)
    __slots__ = ()  #103 (line in Coconut source)
    if TYPE_CHECKING:  #103 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[LTUNone], _coconut.typing.Type[LTUUnique], _coconut.typing.Type[LTUAmbiguous]], ...]]'  #103 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_LocalToUTCResult]]'  #103 (line in Coconut source)
    else:  #103 (line in Coconut source)
        _coconut_union_variants = ('LTUNone', 'LTUUnique', 'LTUAmbiguous')  #103 (line in Coconut source)
class LTUNone(_coconut_union_LocalToUTCResult, _coconut.NamedTuple("LTUNone", [("result", 'UTCTime'), ("zone", 'TimeZone')]), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('result', 'zone')  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        result: UTCTime  #114 (line in Coconut source)
        zone: TimeZone  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, zone,) = _coconut.data_field_getters(2)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'zone'))  #114 (line in Coconut source)
class LTUUnique(_coconut_union_LocalToUTCResult, _coconut.NamedTuple("LTUUnique", [("result", 'UTCTime'), ("zone", 'TimeZone')]), _coconut.union_variant):  #115 (line in Coconut source)
    __slots__ = ()  #115 (line in Coconut source)
    _coconut_is_data = True  #115 (line in Coconut source)
    __match_args__ = ('result', 'zone')  #115 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #115 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #115 (line in Coconut source)
    def __eq__(self, other):  #115 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #115 (line in Coconut source)
    def __hash__(self):  #115 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #115 (line in Coconut source)
    if not TYPE_CHECKING:  #115 (line in Coconut source)
        result: UTCTime  #115 (line in Coconut source)
        zone: TimeZone  #115 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #115 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #115 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #115 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #115 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #115 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (result, zone,) = _coconut.data_field_getters(2)  #115 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #115 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('result', 'zone'))  #115 (line in Coconut source)

class LTUAmbiguous(_coconut_union_LocalToUTCResult, _coconut.NamedTuple("LTUAmbiguous", [("first", 'UTCTime'), ("second", 'UTCTime'), ("firstZone", 'TimeZone'), ("secondZone", 'TimeZone')]), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('first', 'second', 'firstZone', 'secondZone')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        first: UTCTime  #117 (line in Coconut source)
        second: UTCTime  #117 (line in Coconut source)
        firstZone: TimeZone  #117 (line in Coconut source)
        secondZone: TimeZone  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (first, second, firstZone, secondZone,) = _coconut.data_field_getters(4)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('first', 'second', 'firstZone', 'secondZone'))  #117 (line in Coconut source)


if TYPE_CHECKING:  #103 (line in Coconut source)
    LocalToUTCResult: _coconut.typing.TypeAlias = LTUNone | LTUUnique | LTUAmbiguous  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    _coconut_union_LocalToUTCResult.__union_variants__ = (LTUNone, LTUUnique, LTUAmbiguous)  #103 (line in Coconut source)
    _coconut_union_LocalToUTCResult.__union__ = _coconut_union_LocalToUTCResult  #103 (line in Coconut source)
    LocalToUTCResult = _coconut_union_LocalToUTCResult  #103 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    def _full_result(tz: TZ, as_utc: UTCTime, found: FromLocal) -> LocalToUTCResult:  #125 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #125 (line in Coconut source)
            if _coconut.isinstance(found, FLGap) or _coconut.isinstance(found, FLUnique) or _coconut.isinstance(found, FLDouble):  #125 (line in Coconut source)
                pass  #125 (line in Coconut source)
            else:  #125 (line in Coconut source)
                _coconut.match_must_be_total(found)  #125 (line in Coconut source)
        if _coconut.isinstance(found, FLGap):  #127 (line in Coconut source)
            _coconut_case_i_0 = found.ix  #127 (line in Coconut source)
            return LTUNone(_at_offset(tz, _coconut_case_i_0, as_utc), _zone_at(tz, _coconut_case_i_0))  #127 (line in Coconut source)
        if _coconut.isinstance(found, FLUnique):  #128 (line in Coconut source)
            _coconut_case_i_1 = found.ix  #128 (line in Coconut source)
            return LTUUnique(  #128 (line in Coconut source)
                _at_offset(tz, _coconut_case_i_1, as_utc), _zone_at(tz, _coconut_case_i_1))  #129 (line in Coconut source)
        if _coconut.isinstance(found, FLDouble):  #131 (line in Coconut source)
            _coconut_case_i_2 = found.ix  #131 (line in Coconut source)
            return LTUAmbiguous(  #131 (line in Coconut source)
                _at_offset(tz, _coconut_case_i_2, as_utc),  #132 (line in Coconut source)
                _at_offset(tz, _coconut_case_i_2 + 1, as_utc),  #133 (line in Coconut source)
                _zone_at(tz, _coconut_case_i_2),  #134 (line in Coconut source)
                _zone_at(tz, _coconut_case_i_2 + 1))  #135 (line in Coconut source)


        raise _coconut.NotImplementedError  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    @_coconut_match_params('3 tz, as_utc, found', {"tz": 'TZ', "as_utc": 'UTCTime', "found": 'FromLocal', "return": 'LocalToUTCResult'})  #125 (line in Coconut source)
    def _full_result(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #125 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #125 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #125 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #125 (line in Coconut source)
        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tz" not in _coconut_match_kwargs) and ("as_utc" not in _coconut_match_kwargs):  #127 (line in Coconut source)
                _coconut_match_set_name_tz = _coconut_match_args[0]  #127 (line in Coconut source)
                _coconut_match_set_name_as_utc = _coconut_match_args[1]  #127 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, FLGap):  #127 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, FLGap, 'FLGap', 2)  #127 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_1[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                tz = _coconut_match_set_name_tz  #127 (line in Coconut source)
                as_utc = _coconut_match_set_name_as_utc  #127 (line in Coconut source)
                i = _coconut_match_set_name_i  #127 (line in Coconut source)

                return LTUNone(_at_offset(tz, i, as_utc), _zone_at(tz, i))  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tz" not in _coconut_match_kwargs) and ("as_utc" not in _coconut_match_kwargs):  #128 (line in Coconut source)
                _coconut_match_set_name_tz = _coconut_match_args[0]  #128 (line in Coconut source)
                _coconut_match_set_name_as_utc = _coconut_match_args[1]  #128 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, FLUnique):  #128 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, FLUnique, 'FLUnique', 2)  #128 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_3[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                tz = _coconut_match_set_name_tz  #128 (line in Coconut source)
                as_utc = _coconut_match_set_name_as_utc  #128 (line in Coconut source)
                i = _coconut_match_set_name_i  #128 (line in Coconut source)

                return LTUUnique(  #128 (line in Coconut source)
                    _at_offset(tz, i, as_utc), _zone_at(tz, i))  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tz" not in _coconut_match_kwargs) and ("as_utc" not in _coconut_match_kwargs):  #131 (line in Coconut source)
                _coconut_match_set_name_tz = _coconut_match_args[0]  #131 (line in Coconut source)
                _coconut_match_set_name_as_utc = _coconut_match_args[1]  #131 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[2]  #131 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, FLDouble):  #131 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, FLDouble, 'FLDouble', 3)  #131 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #131 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_5[0]  #131 (line in Coconut source)
                        if not _coconut_match_kwargs:  #131 (line in Coconut source)
                            _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                tz = _coconut_match_set_name_tz  #131 (line in Coconut source)
                as_utc = _coconut_match_set_name_as_utc  #131 (line in Coconut source)
                i = _coconut_match_set_name_i  #131 (line in Coconut source)

                return LTUAmbiguous(  #131 (line in Coconut source)
                    _at_offset(tz, i, as_utc),  #132 (line in Coconut source)
                    _at_offset(tz, i + 1, as_utc),  #133 (line in Coconut source)
                    _zone_at(tz, i),  #134 (line in Coconut source)
                    _zone_at(tz, i + 1))  #135 (line in Coconut source)



        if _coconut_match_check_0 is False:  #125 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _full_result', _coconut_match_args, _coconut_match_kwargs)  #125 (line in Coconut source)




@_coconut_tco  #139 (line in Coconut source)
def _at_offset(tz: TZ, i: int, as_utc: UTCTime) -> UTCTime:  #139 (line in Coconut source)
    return _coconut_tail_call_of(addUTCTime)(  #139 (line in Coconut source)
        -tz.diffs[i], as_utc)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_at_offset)  #139 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def localTimeToUTCFull(tz: TZ, t: LocalTime) -> LocalToUTCResult:  #144 (line in Coconut source)
    """
    localTimeToUTCFull :: TZ -> LocalTime -> LocalToUTCResult
    """  #147 (line in Coconut source)
    _coconut_where_as_utc_0 = localTimeToUTC(utc, t)  #149 (line in Coconut source)


    #: localTimeToUTCTZ :: TZ -> LocalTime -> UTCTime
    #: -- the second one, if there is a time twice
    return _coconut_tail_call_of(_full_result)(tz, _coconut_where_as_utc_0, localToPOSIX(tz, _posix(_coconut_where_as_utc_0)))  #148 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeToUTCFull)  #144 (line in Coconut source)


def localTimeToUTCTZ(tz: TZ, t: LocalTime) -> UTCTime:  #154 (line in Coconut source)
    _coconut_case_match_to_1 = localTimeToUTCFull(tz, t)  #154 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #155 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #155 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #155 (line in Coconut source)
        result = _coconut.unmatched  #155 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, LTUNone):  #155 (line in Coconut source)
        _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_case_match_to_1, LTUNone, 'LTUNone', 2)  #155 (line in Coconut source)
        if _coconut_match_temp_6 is not None:  #155 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_6[0]  #155 (line in Coconut source)
            _coconut_case_match_check_1 = True  #155 (line in Coconut source)
    if _coconut_case_match_check_1:  #155 (line in Coconut source)
        result = _coconut_match_set_name_result  #155 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #155 (line in Coconut source)
        return result  #155 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #156 (line in Coconut source)
        if TYPE_CHECKING:  #156 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #156 (line in Coconut source)
            _coconut_match_set_name_result = _coconut.unmatched  #156 (line in Coconut source)
            result = _coconut.unmatched  #156 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, LTUUnique):  #156 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_data_fields(_coconut_case_match_to_1, LTUUnique, 'LTUUnique', 2)  #156 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #156 (line in Coconut source)
                _coconut_match_set_name_result = _coconut_match_temp_7[0]  #156 (line in Coconut source)
                _coconut_case_match_check_1 = True  #156 (line in Coconut source)
        if _coconut_case_match_check_1:  #156 (line in Coconut source)
            result = _coconut_match_set_name_result  #156 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #156 (line in Coconut source)
            return result  #156 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #157 (line in Coconut source)
            _coconut_match_set_name_second = _coconut.unmatched  #157 (line in Coconut source)
            second = _coconut.unmatched  #157 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, LTUAmbiguous):  #157 (line in Coconut source)
            _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_case_match_to_1, LTUAmbiguous, 'LTUAmbiguous', 4)  #157 (line in Coconut source)
            if _coconut_match_temp_8 is not None:  #157 (line in Coconut source)
                _coconut_match_set_name_second = _coconut_match_temp_8[1]  #157 (line in Coconut source)
                _coconut_case_match_check_1 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_1:  #157 (line in Coconut source)
            second = _coconut_match_set_name_second  #157 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #157 (line in Coconut source)
            return second  #157 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #154 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, LTUNone) or _coconut.isinstance(_coconut_case_match_to_1, LTUUnique) or _coconut.isinstance(_coconut_case_match_to_1, LTUAmbiguous):  #154 (line in Coconut source)
                _coconut.match_already_handled()  #154 (line in Coconut source)
            else:  #154 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #154 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #154 (line in Coconut source)

    raise _coconut_MatchError('def localTimeToUTCTZ(tz: TZ, t: LocalTime) -> UTCTime = match localTimeToUTCFull(tz, t):', _coconut_case_match_to_1)  #154 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(localTimeToUTCTZ)  #154 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def diffForAbbr(tz: TZ, name: str) -> Maybe[int]:  #160 (line in Coconut source)
    """
    diffForAbbr :: TZ -> String -> Maybe Int
    -- the offset that had an abbreviation last, such as "CEST"
    """  #164 (line in Coconut source)
    _coconut_where_found_0 = [diff for diff, (_, abbr) in zip(tz.diffs, tz.infos) if abbr == name]  #166 (line in Coconut source)


    if _coconut_where_found_0:  #165 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_found_0[-1])  #165 (line in Coconut source)
    return nothing  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffForAbbr)  #160 (line in Coconut source)


__all__ = [  #169 (line in Coconut source)
    "TZ", "utcTZ", "diffForPOSIX", "timeZoneForPOSIX", "timeZoneForUTCTime",  #170 (line in Coconut source)
    "utcToLocalTimeTZ", "LocalToUTCResult", "LTUNone", "LTUUnique", "LTUAmbiguous",  #171 (line in Coconut source)
    "localTimeToUTCFull",  #172 (line in Coconut source)
    "localTimeToUTCTZ",  #173 (line in Coconut source)
    "FromLocal",  #174 (line in Coconut source)
    "FLGap",  #175 (line in Coconut source)
    "FLUnique",  #176 (line in Coconut source)
    "FLDouble",  #177 (line in Coconut source)
    "localToPOSIX", "loadTZFromFile", "loadTZFromDB", "loadSystemTZ", "loadLocalTZ",  #178 (line in Coconut source)
    "diffForAbbr"]  #179 (line in Coconut source)
