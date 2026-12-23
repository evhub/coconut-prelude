#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xce7bcf3c

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/System/Clock/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Clock (from the clock package): the system's clocks, to the nanosecond.

    start = await getTime(Monotonic())
    ...
    end = await getTime(Monotonic())
    toNanoSecs(diffTimeSpec(end, start))

A TimeSpec is also a number, of nanoseconds, so TimeSpec(1, 5) + 10 is
TimeSpec(1, 15). System.Clock.Seconds has times that are numbers of seconds.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import time as _time  #13 (line in Coconut source)

from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.util import deriving  #16 (line in Coconut source)


class _coconut_union_Clock(_coconut.union_base):  #19 (line in Coconut source)
    """
    data Clock = Monotonic | Realtime | ProcessCPUTime | ThreadCPUTime | MonotonicRaw | Boottime
    -- Monotonic never goes backwards, and Realtime is the time since 1970.
    --  MonotonicRaw (without NTP's adjustments) and Boottime (which also
    --  counts while the system is suspended) are only on some systems
    """  #25 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    if TYPE_CHECKING:  #19 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Monotonic], _coconut.typing.Type[Realtime], _coconut.typing.Type[ProcessCPUTime], _coconut.typing.Type[ThreadCPUTime], _coconut.typing.Type[MonotonicRaw], _coconut.typing.Type[Boottime]], ...]]'  #19 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Clock]]'  #19 (line in Coconut source)
    else:  #19 (line in Coconut source)
        _coconut_union_variants = ('Monotonic', 'Realtime', 'ProcessCPUTime', 'ThreadCPUTime', 'MonotonicRaw', 'Boottime')  #19 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Clock'))(_coconut_union_Clock)  #19 (line in Coconut source)
class Monotonic(_coconut_union_Clock, _coconut.collections.namedtuple("Monotonic", ()), _coconut.union_variant):  #26 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    _coconut_is_data = True  #26 (line in Coconut source)
    __match_args__ = ()  #26 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #26 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #26 (line in Coconut source)
    def __eq__(self, other):  #26 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #26 (line in Coconut source)
    def __hash__(self):  #26 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #26 (line in Coconut source)
    if not TYPE_CHECKING:  #26 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #26 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #26 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #26 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #26 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #26 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #26 (line in Coconut source)

class Realtime(_coconut_union_Clock, _coconut.collections.namedtuple("Realtime", ()), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ()  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

class ProcessCPUTime(_coconut_union_Clock, _coconut.collections.namedtuple("ProcessCPUTime", ()), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ()  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

class ThreadCPUTime(_coconut_union_Clock, _coconut.collections.namedtuple("ThreadCPUTime", ()), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ()  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)

class MonotonicRaw(_coconut_union_Clock, _coconut.collections.namedtuple("MonotonicRaw", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)

class Boottime(_coconut_union_Clock, _coconut.collections.namedtuple("Boottime", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)



if TYPE_CHECKING:  #19 (line in Coconut source)
    Clock = Monotonic | Realtime | ProcessCPUTime | ThreadCPUTime | MonotonicRaw | Boottime  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    _coconut_union_Clock.__union_variants__ = (Monotonic, Realtime, ProcessCPUTime, ThreadCPUTime, MonotonicRaw, Boottime)  #19 (line in Coconut source)
    _coconut_union_Clock.__union__ = _coconut_union_Clock  #19 (line in Coconut source)
    Clock = _coconut_union_Clock  #19 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(Clock)  #34 (line in Coconut source)

#: s2ns :: Num a => a
#: -- the nanoseconds in a second
s2ns: int = 10**9  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


if TYPE_CHECKING:  #41 (line in Coconut source)
    class _coconut_data_fields_TimeSpec(_coconut.data_ops, _coconut.typing.NamedTuple("TimeSpec", [("sec", 'int'), ("nsec", 'int')])):  #41 (line in Coconut source)
        pass  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_data_fields_TimeSpec = _coconut.typing.NamedTuple("TimeSpec", [("sec", 'int'), ("nsec", 'int')])  #41 (line in Coconut source)
class TimeSpec(_coconut_data_fields_TimeSpec):  #41 (line in Coconut source)
    """
    data TimeSpec = TimeSpec {sec :: Int64, nsec :: Int64}
    """  #44 (line in Coconut source)

    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ('sec', 'nsec')  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        sec: int  #41 (line in Coconut source)
        nsec: int  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sec, nsec,) = _coconut.data_field_getters(2)  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)

    @_coconut_tco  # type: ignore[override]  #46 (line in Coconut source)
    def __add__(self, other: _coconut.typing.Union[TimeSpec, int]) -> TimeSpec:  # type: ignore[override]  #46 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(int(self) + int(other))  # type: ignore[override]  #46 (line in Coconut source)


    def __radd__(self, other: int) -> TimeSpec:  #48 (line in Coconut source)
        return self + other  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __sub__(self, other: _coconut.typing.Union[TimeSpec, int]) -> TimeSpec:  #50 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(int(self) - int(other))  #50 (line in Coconut source)


    @_coconut_tco  #52 (line in Coconut source)
    def __rsub__(self, other: int) -> TimeSpec:  #52 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(other - int(self))  #52 (line in Coconut source)


    @_coconut_tco  # type: ignore[override]  #54 (line in Coconut source)
    def __mul__(self, other: _coconut.typing.Union[TimeSpec, int]) -> TimeSpec:  # type: ignore[override]  #54 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(int(self) * int(other))  # type: ignore[override]  #54 (line in Coconut source)


    def __rmul__(self, other: int) -> TimeSpec:  # type: ignore[override]  #56 (line in Coconut source)
        return self * other  # type: ignore[override]  #56 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __floordiv__(self, other: _coconut.typing.Union[TimeSpec, int]) -> TimeSpec:  #58 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(int(self) // int(other))  #58 (line in Coconut source)


    @_coconut_tco  #60 (line in Coconut source)
    def __mod__(self, other: _coconut.typing.Union[TimeSpec, int]) -> TimeSpec:  #60 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(int(self) % int(other))  #60 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __neg__(self) -> TimeSpec:  #62 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(-int(self))  #62 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def __abs__(self) -> TimeSpec:  #64 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(abs(int(self)))  #64 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __int__(self) -> int:  #66 (line in Coconut source)
        return _coconut_tail_call_of(toNanoSecs)(self)  #66 (line in Coconut source)


    @_coconut_tco  #68 (line in Coconut source)
    def __fromEnum__(self) -> int:  #68 (line in Coconut source)
        return _coconut_tail_call_of(toNanoSecs)(self)  #68 (line in Coconut source)


    @staticmethod  #70 (line in Coconut source)
    @_coconut_tco  #71 (line in Coconut source)
    def __toEnum__(n: int) -> TimeSpec:  #71 (line in Coconut source)
        return _coconut_tail_call_of(fromNanoSecs)(n)  #71 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #73 (line in Coconut source)
        return (isinstance)(other, TimeSpec) and int(self) == int(other)  #73 (line in Coconut source)


    def __hash__(self) -> int:  #75 (line in Coconut source)
        return hash(toNanoSecs(self))  #75 (line in Coconut source)


    def __lt__(self, other: TimeSpec) -> bool:  # type: ignore[override]  #77 (line in Coconut source)
        return int(self) < int(other)  # type: ignore[override]  #77 (line in Coconut source)


    def __le__(self, other: TimeSpec) -> bool:  # type: ignore[override]  #79 (line in Coconut source)
        return int(self) <= int(other)  # type: ignore[override]  #79 (line in Coconut source)


    def __gt__(self, other: TimeSpec) -> bool:  # type: ignore[override]  #81 (line in Coconut source)
        return int(self) > int(other)  # type: ignore[override]  #81 (line in Coconut source)


    def __ge__(self, other: TimeSpec) -> bool:  # type: ignore[override]  #83 (line in Coconut source)
        return int(self) >= int(other)  # type: ignore[override]  #83 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sec', 'nsec'))  # type: ignore[override]  #83 (line in Coconut source)

def fromNanoSecs(n: int) -> TimeSpec:  #86 (line in Coconut source)
    """
    fromNanoSecs :: Integer -> TimeSpec
    """  #89 (line in Coconut source)
    return TimeSpec(*divmod(n, s2ns))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromNanoSecs)  #86 (line in Coconut source)


def toNanoSecs(t: TimeSpec) -> int:  #93 (line in Coconut source)
    """
    toNanoSecs :: TimeSpec -> Integer
    """  #96 (line in Coconut source)
    return t.sec * s2ns + t.nsec  #97 (line in Coconut source)


#: timeSpecAsNanoSecs :: TimeSpec -> Integer
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNanoSecs)  #93 (line in Coconut source)


timeSpecAsNanoSecs: _coconut.typing.Callable[[TimeSpec], int] = toNanoSecs  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def normalize(t: TimeSpec) -> TimeSpec:  #104 (line in Coconut source)
    """
    normalize :: TimeSpec -> TimeSpec
    -- with nsec from 0 up to a second
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(fromNanoSecs)(toNanoSecs(t))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(normalize)  #104 (line in Coconut source)


def diffTimeSpec(x: TimeSpec, y: TimeSpec) -> TimeSpec:  #112 (line in Coconut source)
    """
    diffTimeSpec :: TimeSpec -> TimeSpec -> TimeSpec
    -- the absolute difference
    """  #116 (line in Coconut source)
    return abs(x - y)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffTimeSpec)  #112 (line in Coconut source)


if TYPE_CHECKING:  #120 (line in Coconut source)
    def _clock_name(clock: Clock) -> str:  #120 (line in Coconut source)
        """What Python's time module calls it."""  #120 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #120 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(clock: Clock) -> None:  #120 (line in Coconut source)
        if _coconut.isinstance(clock, Monotonic) or _coconut.isinstance(clock, Realtime) or _coconut.isinstance(clock, ProcessCPUTime) or _coconut.isinstance(clock, ThreadCPUTime) or _coconut.isinstance(clock, MonotonicRaw) or _coconut.isinstance(clock, Boottime):  #120 (line in Coconut source)
            pass  #120 (line in Coconut source)
        else:  #120 (line in Coconut source)
            _coconut.match_must_be_total(clock)  #120 (line in Coconut source)

else:  #120 (line in Coconut source)
    @_coconut_match_params('1 clock', {"clock": 'Clock', "return": 'str'})  #120 (line in Coconut source)
    def _clock_name(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #120 (line in Coconut source)
        """What Python's time module calls it."""  #120 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #120 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #120 (line in Coconut source)

        if TYPE_CHECKING:  #120 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #120 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #120 (line in Coconut source)
        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Monotonic):  #123 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Monotonic and _coconut.len(_coconut_match_temp_0) == 0 else _coconut_match_data_fields(_coconut_match_temp_0, Monotonic, 'Monotonic', 0)  #123 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)

                return "CLOCK_MONOTONIC"  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #124 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Realtime):  #124 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is Realtime and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, Realtime, 'Realtime', 0)  #124 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)

                return "CLOCK_REALTIME"  #124 (line in Coconut source)

        if not _coconut_match_check_0:  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
            if _coconut_match_args_len == 1:  #125 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #125 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ProcessCPUTime):  #125 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is ProcessCPUTime and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, ProcessCPUTime, 'ProcessCPUTime', 0)  #125 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #125 (line in Coconut source)
                        if not _coconut_match_kwargs:  #125 (line in Coconut source)
                            _coconut_match_check_0 = True  #125 (line in Coconut source)
            if _coconut_match_check_0:  #125 (line in Coconut source)

                return "CLOCK_PROCESS_CPUTIME_ID"  #125 (line in Coconut source)

        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ThreadCPUTime):  #126 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ThreadCPUTime and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, ThreadCPUTime, 'ThreadCPUTime', 0)  #126 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)

                return "CLOCK_THREAD_CPUTIME_ID"  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, MonotonicRaw):  #127 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is MonotonicRaw and _coconut.len(_coconut_match_temp_8) == 0 else _coconut_match_data_fields(_coconut_match_temp_8, MonotonicRaw, 'MonotonicRaw', 0)  #127 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)

                return "CLOCK_MONOTONIC_RAW"  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Boottime):  #128 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Boottime and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, Boottime, 'Boottime', 0)  #128 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)

                return "CLOCK_BOOTTIME"  #128 (line in Coconut source)



        if _coconut_match_check_0 is False:  #120 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _clock_name:', _coconut_match_args, _coconut_match_kwargs)  #120 (line in Coconut source)




def _clock_id(clock: Clock) -> int:  #131 (line in Coconut source)
    clock_id = getattr(_time, _clock_name(clock), None)  #132 (line in Coconut source)
    if clock_id is None:  #133 (line in Coconut source)
        raise OSError(f"this system has no {clock} clock")  #134 (line in Coconut source)
    return clock_id  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clock_id)  #131 (line in Coconut source)


if TYPE_CHECKING:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def _now(clock: Clock) -> int:  #138 (line in Coconut source)
        """The time in nanoseconds."""  #138 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #138 (line in Coconut source)
else:  #138 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    @_coconut_match_params('0 clock', {"clock": 'Clock', "return": 'int'})  #139 (line in Coconut source)
    def _now(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #138 (line in Coconut source)
        """The time in nanoseconds."""  #138 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #138 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #138 (line in Coconut source)

        if TYPE_CHECKING:  #138 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #138 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #138 (line in Coconut source)
        if not _coconut_match_check_1:  #142 (line in Coconut source)
            if _coconut_match_args_len == 1:  #142 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #142 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, Monotonic):  #142 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is Monotonic and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, Monotonic, 'Monotonic', 0)  #142 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)

                return _coconut_tail_call_of(_time.monotonic_ns)()  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Realtime):  #143 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_14 if _coconut_type(_coconut_match_temp_14) is Realtime and _coconut.len(_coconut_match_temp_14) == 0 else _coconut_match_data_fields(_coconut_match_temp_14, Realtime, 'Realtime', 0)  #143 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #143 (line in Coconut source)
                        if not _coconut_match_kwargs:  #143 (line in Coconut source)
                            _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)

                return _coconut_tail_call_of(_time.time_ns)()  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #144 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, ProcessCPUTime):  #144 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is ProcessCPUTime and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, ProcessCPUTime, 'ProcessCPUTime', 0)  #144 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)

                return _coconut_tail_call_of(_time.process_time_ns)()  #144 (line in Coconut source)

        if not _coconut_match_check_1:  #145 (line in Coconut source)
            if TYPE_CHECKING:  #145 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #145 (line in Coconut source)
            if _coconut_match_args_len == 1:  #145 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #145 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ThreadCPUTime):  #145 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ThreadCPUTime and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, ThreadCPUTime, 'ThreadCPUTime', 0)  #145 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_1 = True  #145 (line in Coconut source)
            if _coconut_match_check_1:  #145 (line in Coconut source)

                return _coconut_tail_call_of(_time.thread_time_ns)()  #145 (line in Coconut source)

        if not _coconut_match_check_1:  #146 (line in Coconut source)
            if TYPE_CHECKING:  #146 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #146 (line in Coconut source)
                _coconut_match_set_name_clock = _coconut_sentinel  #146 (line in Coconut source)
                clock = _coconut_sentinel  #146 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("clock" in _coconut_match_kwargs)):  #146 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("clock")  #146 (line in Coconut source)
                _coconut_match_set_name_clock = _coconut_match_temp_20  #146 (line in Coconut source)
                if not _coconut_match_kwargs:  #146 (line in Coconut source)
                    _coconut_match_check_1 = True  #146 (line in Coconut source)
            if _coconut_match_check_1:  #146 (line in Coconut source)
                clock = _coconut_match_set_name_clock  #146 (line in Coconut source)

                return _coconut_tail_call_of(_time.clock_gettime_ns)(_clock_id(clock))  #146 (line in Coconut source)



        if _coconut_match_check_1 is False:  #138 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _now:', _coconut_match_args, _coconut_match_kwargs)  #138 (line in Coconut source)




if TYPE_CHECKING:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def _resolution(clock: Clock) -> float:  #149 (line in Coconut source)
        """In seconds."""  #149 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #149 (line in Coconut source)
else:  #149 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    @_coconut_match_params('0 clock', {"clock": 'Clock', "return": 'float'})  #150 (line in Coconut source)
    def _resolution(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #149 (line in Coconut source)
        """In seconds."""  #149 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #149 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #149 (line in Coconut source)

        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #149 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #149 (line in Coconut source)
        if not _coconut_match_check_2:  #152 (line in Coconut source)
            if _coconut_match_args_len == 1:  #152 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #152 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, Monotonic):  #152 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Monotonic and _coconut.len(_coconut_match_temp_21) == 0 else _coconut_match_data_fields(_coconut_match_temp_21, Monotonic, 'Monotonic', 0)  #152 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_2 = True  #152 (line in Coconut source)
            if _coconut_match_check_2:  #152 (line in Coconut source)

                return _time.get_clock_info("monotonic").resolution  #152 (line in Coconut source)

        if not _coconut_match_check_2:  #153 (line in Coconut source)
            if TYPE_CHECKING:  #153 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #153 (line in Coconut source)
            if _coconut_match_args_len == 1:  #153 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0]  #153 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_23, Realtime):  #153 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_23 if _coconut_type(_coconut_match_temp_23) is Realtime and _coconut.len(_coconut_match_temp_23) == 0 else _coconut_match_data_fields(_coconut_match_temp_23, Realtime, 'Realtime', 0)  #153 (line in Coconut source)
                    if _coconut_match_temp_24 is not None:  #153 (line in Coconut source)
                        if not _coconut_match_kwargs:  #153 (line in Coconut source)
                            _coconut_match_check_2 = True  #153 (line in Coconut source)
            if _coconut_match_check_2:  #153 (line in Coconut source)

                return _time.get_clock_info("time").resolution  #153 (line in Coconut source)

        if not _coconut_match_check_2:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #154 (line in Coconut source)
            if _coconut_match_args_len == 1:  #154 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0]  #154 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_25, ProcessCPUTime):  #154 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is ProcessCPUTime and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, ProcessCPUTime, 'ProcessCPUTime', 0)  #154 (line in Coconut source)
                    if _coconut_match_temp_26 is not None:  #154 (line in Coconut source)
                        if not _coconut_match_kwargs:  #154 (line in Coconut source)
                            _coconut_match_check_2 = True  #154 (line in Coconut source)
            if _coconut_match_check_2:  #154 (line in Coconut source)

                return _time.get_clock_info("process_time").resolution  #154 (line in Coconut source)

        if not _coconut_match_check_2:  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #155 (line in Coconut source)
            if _coconut_match_args_len == 1:  #155 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_27, ThreadCPUTime):  #155 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_temp_27 if _coconut_type(_coconut_match_temp_27) is ThreadCPUTime and _coconut.len(_coconut_match_temp_27) == 0 else _coconut_match_data_fields(_coconut_match_temp_27, ThreadCPUTime, 'ThreadCPUTime', 0)  #155 (line in Coconut source)
                    if _coconut_match_temp_28 is not None:  #155 (line in Coconut source)
                        if not _coconut_match_kwargs:  #155 (line in Coconut source)
                            _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)

                return _time.get_clock_info("thread_time").resolution  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                _coconut_match_set_name_clock = _coconut_sentinel  #156 (line in Coconut source)
                clock = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("clock" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("clock")  #156 (line in Coconut source)
                _coconut_match_set_name_clock = _coconut_match_temp_29  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                clock = _coconut_match_set_name_clock  #156 (line in Coconut source)

                return _coconut_tail_call_of(_time.clock_getres)(_clock_id(clock))  #156 (line in Coconut source)



        if _coconut_match_check_2 is False:  #149 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _resolution:', _coconut_match_args, _coconut_match_kwargs)  #149 (line in Coconut source)




@_coconut_tco  #159 (line in Coconut source)
def getTime(clock: Clock) -> IO[TimeSpec]:  #159 (line in Coconut source)
    """
    getTime :: Clock -> IO TimeSpec
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: fromNanoSecs(_now(clock)))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getTime)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def getRes(clock: Clock) -> IO[TimeSpec]:  #166 (line in Coconut source)
    """
    getRes :: Clock -> IO TimeSpec
    -- the clock's resolution
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: fromNanoSecs(round(_resolution(clock) * s2ns)))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRes)  #166 (line in Coconut source)


__all__ = [  #174 (line in Coconut source)
    "TimeSpec",  #175 (line in Coconut source)
    "Clock",  #176 (line in Coconut source)
    "s2ns",  #177 (line in Coconut source)
    "fromNanoSecs",  #178 (line in Coconut source)
    "toNanoSecs",  #179 (line in Coconut source)
    "timeSpecAsNanoSecs",  #180 (line in Coconut source)
    "normalize",  #181 (line in Coconut source)
    "diffTimeSpec",  #182 (line in Coconut source)
    "getTime",  #183 (line in Coconut source)
    "getRes",  #184 (line in Coconut source)
    "Monotonic",  #185 (line in Coconut source)
    "Realtime",  #186 (line in Coconut source)
    "ProcessCPUTime",  #187 (line in Coconut source)
    "ThreadCPUTime",  #188 (line in Coconut source)
    "MonotonicRaw",  #189 (line in Coconut source)
    "Boottime"]  #190 (line in Coconut source)
