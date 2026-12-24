#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x25702ca1

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../../prelude-source/Data/Time/Clock/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Time.Clock: UTC times and lengths of time (the time package).
Lengths of time, DiffTime and NominalDiffTime, count picoseconds exactly;
they act as numbers of seconds (DiffTime(…) + 1.5, x * 2, x / 3, abs,
comparisons with numbers, float(x)), and show as e.g. "1.5s". A UTCTime
is a Day and the DiffTime since its midnight.

    t = getCurrentTime |> unIO
    later = addUTCTime(nominalDay, t)
    diffUTCTime(later, t) == 86400
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
import time as _time  #14 (line in Coconut source)
import math as _math  #15 (line in Coconut source)
from fractions import Fraction as _Fraction  #16 (line in Coconut source)

from prelude.base.io import IO  #18 (line in Coconut source)
from prelude.Data.Fixed import showFixed  #19 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #20 (line in Coconut source)
from prelude.Data.Time.Calendar import showGregorian  #20 (line in Coconut source)

_PICO = 10**12  #22 (line in Coconut source)


if TYPE_CHECKING:  #25 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    def _to_pico(x: T.Any) -> int:  #25 (line in Coconut source)
        """A length of time, or a number of seconds, in picoseconds (rounding down, as Haskell's Pico does)."""  #25 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_PicoSeconds, _coconut.typing.cast(_PicoSeconds, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #28 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #28 (line in Coconut source)
            _coconut_case_x_0 = x  #28 (line in Coconut source)
            return _coconut_case_x_0._pico()  #28 (line in Coconut source)
        if _coconut.isinstance(x, int):  #29 (line in Coconut source)
            _coconut_case_x_1 = x  #29 (line in Coconut source)
            return _coconut_case_x_1 * _PICO  #29 (line in Coconut source)
        return _math.floor(_Fraction(x) * _PICO)  #30 (line in Coconut source)


else:  #25 (line in Coconut source)
    @_coconut_tco  #25 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #26 (line in Coconut source)
    def _to_pico(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #25 (line in Coconut source)
        """A length of time, or a number of seconds, in picoseconds (rounding down, as Haskell's Pico does)."""  #25 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #25 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #25 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #25 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #25 (line in Coconut source)
        if not _coconut_match_check_0:  #28 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #28 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #28 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #28 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, _PicoSeconds):  #28 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #28 (line in Coconut source)
                    if not _coconut_match_kwargs:  #28 (line in Coconut source)
                        _coconut_match_check_0 = True  #28 (line in Coconut source)
            if _coconut_match_check_0:  #28 (line in Coconut source)
                x = _coconut_match_set_name_x  #28 (line in Coconut source)

                return _coconut_tail_call_of(x._pico)()  #28 (line in Coconut source)

        if not _coconut_match_check_0:  #29 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #29 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #29 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #29 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, int):  #29 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #29 (line in Coconut source)
                    if not _coconut_match_kwargs:  #29 (line in Coconut source)
                        _coconut_match_check_0 = True  #29 (line in Coconut source)
            if _coconut_match_check_0:  #29 (line in Coconut source)
                x = _coconut_match_set_name_x  #29 (line in Coconut source)

                return x * _PICO  #29 (line in Coconut source)

        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #30 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #30 (line in Coconut source)
                if not _coconut_match_kwargs:  #30 (line in Coconut source)
                    _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                x = _coconut_match_set_name_x  #30 (line in Coconut source)

                return _coconut_tail_call_of(_math.floor)(_Fraction(x) * _PICO)  #30 (line in Coconut source)



        if _coconut_match_check_0 is False:  #25 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_pico:', _coconut_match_args, _coconut_match_kwargs)  #25 (line in Coconut source)




class _PicoSeconds():  #33 (line in Coconut source)
    """
    The Num, Fractional, Real, and Ord instances shared by DiffTime and
    NominalDiffTime, which hold a whole number of picoseconds. (A data
    type's own methods, tuple's included, come before its from-bases', so
    each type subclasses this mixin first and a data type second.)
    """  #39 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)

    @_coconut_tco  # type: ignore  #42 (line in Coconut source)
    def _pico(self) -> int:  # type: ignore  #42 (line in Coconut source)
        return _coconut_tail_call_of(tuple.__getitem__)(self, 0)  # type: ignore  #42 (line in Coconut source)


    @_coconut_tco  # type: ignore  #44 (line in Coconut source)
    def _with_pico(self, pico: int) -> T.Any:  # type: ignore  #44 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(pico)  # type: ignore  #44 (line in Coconut source)


    @_coconut_tco  #46 (line in Coconut source)
    def seconds(self) -> _Fraction:  #46 (line in Coconut source)
        """This length of time in seconds, exactly."""  #47 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(self._pico(), _PICO)  #48 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #50 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #50 (line in Coconut source)
            self._pico() + _to_pico(other))  #51 (line in Coconut source)


    @_coconut_tco  #54 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #54 (line in Coconut source)
            _to_pico(other) + self._pico())  #55 (line in Coconut source)


    @_coconut_tco  #58 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #58 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #58 (line in Coconut source)
            self._pico() - _to_pico(other))  #59 (line in Coconut source)


    @_coconut_tco  #62 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #62 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #62 (line in Coconut source)
            _to_pico(other) - self._pico())  #63 (line in Coconut source)


    @_coconut_tco  #66 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #66 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #66 (line in Coconut source)
            _math.floor(self._pico() * _Fraction(_to_pico(other), _PICO)))  #67 (line in Coconut source)


    @_coconut_tco  #70 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #70 (line in Coconut source)
        return _coconut_tail_call_of(self.__mul__)(other)  #70 (line in Coconut source)


    @_coconut_tco  #72 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #72 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #72 (line in Coconut source)
            _math.floor(self._pico() / _Fraction(_to_pico(other), _PICO)))  #73 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def __neg__(self) -> T.Any:  #76 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(-self._pico())  #76 (line in Coconut source)


    def __pos__(self) -> T.Any:  #78 (line in Coconut source)
        return self  #78 (line in Coconut source)


    @_coconut_tco  #80 (line in Coconut source)
    def __abs__(self) -> T.Any:  #80 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(abs(self._pico()))  #80 (line in Coconut source)


    def __float__(self) -> float:  #82 (line in Coconut source)
        return self._pico() / _PICO  #82 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #84 (line in Coconut source)
        return (_comparable(other) and self._pico() == _to_pico(other))  #85 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #88 (line in Coconut source)
        return not self.__eq__(other)  #88 (line in Coconut source)


    def __hash__(self) -> int:  #90 (line in Coconut source)
        return hash(self.seconds())  #90 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #92 (line in Coconut source)
        return self._pico() < _to_pico(other)  #92 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #94 (line in Coconut source)
        return self._pico() <= _to_pico(other)  #94 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #96 (line in Coconut source)
        return self._pico() > _to_pico(other)  #96 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #98 (line in Coconut source)
        return self._pico() >= _to_pico(other)  #98 (line in Coconut source)


    def __show__(self) -> str:  #100 (line in Coconut source)
        return showFixed(True, self.seconds()) + "s"  #100 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #100 (line in Coconut source)

def _comparable(x: object) -> bool:  #103 (line in Coconut source)
    return (isinstance)(x, (_PicoSeconds, int, float, _Fraction)) and not (isinstance)(x, bool)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparable)  #103 (line in Coconut source)


class _DiffTime(_coconut.typing.NamedTuple("_DiffTime", [("picoseconds", 'int')])):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('picoseconds',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        picoseconds: int  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (picoseconds,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('picoseconds',))  #107 (line in Coconut source)


class DiffTime(_PicoSeconds, _DiffTime):  #110 (line in Coconut source)
    """
    data DiffTime
    -- a length of time in seconds (picosecond resolution), such as the
    --  time since midnight; it can include leap seconds
    """  #115 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)


class _NominalDiffTime(_coconut.typing.NamedTuple("_NominalDiffTime", [("picoseconds", 'int')])):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('picoseconds',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        picoseconds: int  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (picoseconds,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('picoseconds',))  #119 (line in Coconut source)


class NominalDiffTime(_PicoSeconds, _NominalDiffTime):  #122 (line in Coconut source)
    """
    data NominalDiffTime
    -- a length of UTC time in seconds (picosecond resolution), ignoring
    --  leap seconds (so a nominal day is always 86400 seconds)
    """  #127 (line in Coconut source)
    __slots__ = ()  #128 (line in Coconut source)


def secondsToDiffTime(seconds: T.Any) -> DiffTime:  #131 (line in Coconut source)
    """
    secondsToDiffTime :: Integer -> DiffTime
    """  #134 (line in Coconut source)
    return DiffTime(_to_pico(seconds))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondsToDiffTime)  #131 (line in Coconut source)


def picosecondsToDiffTime(pico: int) -> DiffTime:  #138 (line in Coconut source)
    """
    picosecondsToDiffTime :: Integer -> DiffTime
    """  #141 (line in Coconut source)
    return DiffTime(pico)  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(picosecondsToDiffTime)  #138 (line in Coconut source)


def diffTimeToPicoseconds(t: DiffTime) -> int:  #145 (line in Coconut source)
    """
    diffTimeToPicoseconds :: DiffTime -> Integer
    """  #148 (line in Coconut source)
    return t.picoseconds  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffTimeToPicoseconds)  #145 (line in Coconut source)


def secondsToNominalDiffTime(seconds: T.Any) -> NominalDiffTime:  #152 (line in Coconut source)
    """
    secondsToNominalDiffTime :: Pico -> NominalDiffTime
    """  #155 (line in Coconut source)
    return NominalDiffTime(_to_pico(seconds))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondsToNominalDiffTime)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def nominalDiffTimeToSeconds(t: NominalDiffTime) -> _Fraction:  #159 (line in Coconut source)
    """
    nominalDiffTimeToSeconds :: NominalDiffTime -> Pico
    -- the number of seconds, as an exact Fraction
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(t.seconds)()  #164 (line in Coconut source)


#: nominalDay :: NominalDiffTime
if not TYPE_CHECKING: _coconut_lazy_annotate_def(nominalDiffTimeToSeconds)  #159 (line in Coconut source)


nominalDay: NominalDiffTime = NominalDiffTime(86400 * _PICO)  #168 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #168 (line in Coconut source)


class UTCTime(_coconut.typing.NamedTuple("UTCTime", [("utctDay", 'Day'), ("utctDayTime", 'DiffTime')])):  #171 (line in Coconut source)
    """
    data UTCTime = UTCTime {utctDay :: Day, utctDayTime :: DiffTime}
    -- shown as YYYY-MM-DD HH:MM:SS[.sss] UTC
    """  #175 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('utctDay', 'utctDayTime')  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        utctDay: Day  #171 (line in Coconut source)
        utctDayTime: DiffTime  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (utctDay, utctDayTime,) = _coconut.data_field_getters(2)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    __record_syntax__ = True  #176 (line in Coconut source)

    def __show__(self) -> str:  #178 (line in Coconut source)
        _coconut_where_h_0, _coconut_where_m_0, _coconut_where_s_0 = _hms(self.utctDayTime._pico())  #179 (line in Coconut source)


        return showGregorian(self.utctDay) + " " + _show_hms(_coconut_where_h_0, _coconut_where_m_0, DiffTime(_coconut_where_s_0)) + " UTC"  #178 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('utctDay', 'utctDayTime'))  #176 (line in Coconut source)

if TYPE_CHECKING:  #182 (line in Coconut source)
    def _hms(pico: int) -> (_coconut.typing.Tuple[int, int, int]):  #182 (line in Coconut source)
        """Hours, minutes, and picoseconds into the minute, from picoseconds since midnight (a leap second is 23:59:60.x)."""  #182 (line in Coconut source)

        if pico >= 86400 * _PICO:  #185 (line in Coconut source)
            return (23, 59, pico - 86340 * _PICO)  #185 (line in Coconut source)
        minutes, seconds = divmod(pico, 60 * _PICO)  #187 (line in Coconut source)
        h, m = divmod(minutes, 60)  #188 (line in Coconut source)
        return (h, m, seconds)  #189 (line in Coconut source)


else:  #182 (line in Coconut source)
    @_coconut_match_params('0 pico', {"pico": 'int', "return": '(_coconut.typing.Tuple[int, int, int])'})  #182 (line in Coconut source)
    def _hms(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
        """Hours, minutes, and picoseconds into the minute, from picoseconds since midnight (a leap second is 23:59:60.x)."""  #182 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #182 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #182 (line in Coconut source)
        if not _coconut_match_check_1:  #185 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pico" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pico")  #185 (line in Coconut source)
                _coconut_match_set_name_pico = _coconut_match_temp_3  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_1 = True  #185 (line in Coconut source)
            if _coconut_match_check_1:  #185 (line in Coconut source)
                pico = _coconut_match_set_name_pico  #185 (line in Coconut source)
                if pico >= 86400 * _PICO:  #185 (line in Coconut source)

                    return (23, 59, pico - 86340 * _PICO)  #185 (line in Coconut source)
                else:  #185 (line in Coconut source)
                    _coconut_match_check_1 = False  #185 (line in Coconut source)

        if not _coconut_match_check_1:  #186 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #186 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pico" in _coconut_match_kwargs)):  #186 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pico")  #186 (line in Coconut source)
                _coconut_match_set_name_pico = _coconut_match_temp_4  #186 (line in Coconut source)
                if not _coconut_match_kwargs:  #186 (line in Coconut source)
                    _coconut_match_check_1 = True  #186 (line in Coconut source)
            if _coconut_match_check_1:  #186 (line in Coconut source)
                pico = _coconut_match_set_name_pico  #186 (line in Coconut source)

                minutes, seconds = divmod(pico, 60 * _PICO)  #187 (line in Coconut source)
                h, m = divmod(minutes, 60)  #188 (line in Coconut source)
                return (h, m, seconds)  #189 (line in Coconut source)



        if _coconut_match_check_1 is False:  #182 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hms:', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)




def _show_hms(h: int, m: int, seconds: T.Any) -> str:  #192 (line in Coconut source)
    """HH:MM:SS[.sss], with seconds a number or a length of time."""  #193 (line in Coconut source)
    _coconut_where_zero_0 = "0" if _to_pico(seconds) < 10 * _PICO else ""  #195 (line in Coconut source)


# POSIX time:

#: the Day of the POSIX epoch, 1970-01-01
    return f"{h:02d}:{m:02d}:{_coconut_where_zero_0}{showFixed(True, _Fraction(_to_pico(seconds), _PICO))}"  #194 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_hms)  #192 (line in Coconut source)


_EPOCH_MJD = 40587  #201 (line in Coconut source)

#: type POSIXTime = NominalDiffTime: seconds since 1970-01-01 00:00 UTC
if TYPE_CHECKING:  #204 (line in Coconut source)
    POSIXTime = _coconut.TypeAliasType("POSIXTime", 'NominalDiffTime')  # type: _coconut.typing.TypeAlias  #204 (line in Coconut source)
else:  #204 (line in Coconut source)
    POSIXTime = _coconut_type_alias('POSIXTime', 'NominalDiffTime', _coconut.globals())  #204 (line in Coconut source)


#: posixDayLength :: NominalDiffTime
posixDayLength: NominalDiffTime = nominalDay  #207 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #207 (line in Coconut source)


def posixSecondsToUTCTime(t: NominalDiffTime) -> UTCTime:  #210 (line in Coconut source)
    """
    posixSecondsToUTCTime :: POSIXTime -> UTCTime
    """  #213 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_pico_0 = divmod(_to_pico(t), 86400 * _PICO)  #215 (line in Coconut source)


    return UTCTime(Day(_coconut_where_days_0 + _EPOCH_MJD), DiffTime(_coconut_where_pico_0))  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(posixSecondsToUTCTime)  #210 (line in Coconut source)


def utcTimeToPOSIXSeconds(t: UTCTime) -> NominalDiffTime:  #218 (line in Coconut source)
    """
    utcTimeToPOSIXSeconds :: UTCTime -> POSIXTime
    -- a leap second counts as the second before it
    """  #222 (line in Coconut source)
    return NominalDiffTime(  #223 (line in Coconut source)
        (t.utctDay.toModifiedJulianDay - _EPOCH_MJD) * 86400 * _PICO  #224 (line in Coconut source)
        + min(t.utctDayTime._pico(), 86400 * _PICO - 1))  #225 (line in Coconut source)


#: getPOSIXTime :: IO POSIXTime
if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcTimeToPOSIXSeconds)  #218 (line in Coconut source)


getPOSIXTime: IO[NominalDiffTime] = IO(lambda: NominalDiffTime(_time.time_ns() * 1000))  #230 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #230 (line in Coconut source)

#: getCurrentTime :: IO UTCTime
getCurrentTime: IO[UTCTime] = IO(  #233 (line in Coconut source)
    lambda: posixSecondsToUTCTime(NominalDiffTime(_time.time_ns() * 1000)))  #234 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #233 (line in Coconut source)


@_coconut_tco  #238 (line in Coconut source)
def addUTCTime(t: T.Any, utc: UTCTime) -> UTCTime:  #238 (line in Coconut source)
    """
    addUTCTime :: NominalDiffTime -> UTCTime -> UTCTime
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(posixSecondsToUTCTime)(utcTimeToPOSIXSeconds(utc) + t)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUTCTime)  #238 (line in Coconut source)


def diffUTCTime(a: UTCTime, b: UTCTime) -> NominalDiffTime:  #245 (line in Coconut source)
    """
    diffUTCTime :: UTCTime -> UTCTime -> NominalDiffTime
    -- a - b
    """  #249 (line in Coconut source)
    return utcTimeToPOSIXSeconds(a) - utcTimeToPOSIXSeconds(b)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffUTCTime)  #245 (line in Coconut source)


class UniversalTime(_coconut.typing.NamedTuple("UniversalTime", [("getModJulianDate", '_Fraction')])):  #253 (line in Coconut source)
    """
    newtype UniversalTime = ModJulianDate {getModJulianDate :: Rational}
    -- UT1, which follows the Earth's rotation, as a Modified Julian Date
    --  (a number of days)
    """  #258 (line in Coconut source)


    __slots__ = ()  #253 (line in Coconut source)
    _coconut_is_data = True  #253 (line in Coconut source)
    __match_args__ = ('getModJulianDate',)  #253 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #253 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #253 (line in Coconut source)
    def __eq__(self, other):  #253 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #253 (line in Coconut source)
    def __hash__(self):  #253 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #253 (line in Coconut source)
    if not TYPE_CHECKING:  #253 (line in Coconut source)
        getModJulianDate: _Fraction  #253 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #253 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #253 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #253 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #253 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #253 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getModJulianDate,) = _coconut.data_field_getters(1)  #253 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #253 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getModJulianDate',))  #253 (line in Coconut source)

ModJulianDate = UniversalTime  #261 (line in Coconut source)

#: getTime_resolution :: DiffTime
#: -- the resolution of getCurrentTime
getTime_resolution: DiffTime = DiffTime(  #265 (line in Coconut source)
    max(1, _to_pico(_time.get_clock_info("time").resolution)))  #266 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #265 (line in Coconut source)


__all__ = [  #270 (line in Coconut source)
    "DiffTime",  #271 (line in Coconut source)
    "NominalDiffTime",  #272 (line in Coconut source)
    "secondsToDiffTime",  #273 (line in Coconut source)
    "picosecondsToDiffTime",  #274 (line in Coconut source)
    "diffTimeToPicoseconds",  #275 (line in Coconut source)
    "secondsToNominalDiffTime",  #276 (line in Coconut source)
    "nominalDiffTimeToSeconds",  #277 (line in Coconut source)
    "nominalDay",  #278 (line in Coconut source)
    "UTCTime",  #279 (line in Coconut source)
    "POSIXTime",  #280 (line in Coconut source)
    "posixDayLength",  #281 (line in Coconut source)
    "posixSecondsToUTCTime",  #282 (line in Coconut source)
    "utcTimeToPOSIXSeconds",  #283 (line in Coconut source)
    "getPOSIXTime",  #284 (line in Coconut source)
    "getCurrentTime",  #285 (line in Coconut source)
    "addUTCTime",  #286 (line in Coconut source)
    "diffUTCTime",  #287 (line in Coconut source)
    "getTime_resolution",  #288 (line in Coconut source)
    "UniversalTime",  #289 (line in Coconut source)
    "ModJulianDate"]  #290 (line in Coconut source)
