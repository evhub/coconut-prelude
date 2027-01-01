#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf230d23c

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
import time as _time  #14 (line in Coconut source)
import math as _math  #15 (line in Coconut source)
import re as _re  #16 (line in Coconut source)
from fractions import Fraction as _Fraction  #17 (line in Coconut source)

from prelude.base.io import IO  #19 (line in Coconut source)
from prelude.base.read import readParen  #20 (line in Coconut source)
from prelude.Data.Fixed import showFixed  #21 (line in Coconut source)
from prelude.Data.Time.Calendar import Day  #22 (line in Coconut source)
from prelude.Data.Time.Calendar import showGregorian  #22 (line in Coconut source)

_PICO = 10**12  #24 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    def _to_pico(x: T.Any) -> int:  #27 (line in Coconut source)
        """A length of time, or a number of seconds, in picoseconds (rounding down, as Haskell's Pico does)."""  #27 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(_PicoSeconds, _coconut.typing.cast(_PicoSeconds, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #30 (line in Coconut source)
        if _coconut.is_instance(x, _coconut_case_instance_0):  #30 (line in Coconut source)
            _coconut_case_x_0 = x  #30 (line in Coconut source)
            return _coconut_case_x_0._pico()  #30 (line in Coconut source)
        if _coconut.isinstance(x, int):  #31 (line in Coconut source)
            _coconut_case_x_1 = x  #31 (line in Coconut source)
            return _coconut_case_x_1 * _PICO  #31 (line in Coconut source)
        return _math.floor(_Fraction(x) * _PICO)  #32 (line in Coconut source)


else:  #27 (line in Coconut source)
    @_coconut_tco  #27 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #27 (line in Coconut source)
    def _to_pico(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #27 (line in Coconut source)
        """A length of time, or a number of seconds, in picoseconds (rounding down, as Haskell's Pico does)."""  #27 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #27 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #27 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #27 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #27 (line in Coconut source)
        if not _coconut_match_check_0:  #30 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #30 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #30 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #30 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, _PicoSeconds):  #30 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #30 (line in Coconut source)
                    if not _coconut_match_kwargs:  #30 (line in Coconut source)
                        _coconut_match_check_0 = True  #30 (line in Coconut source)
            if _coconut_match_check_0:  #30 (line in Coconut source)
                x = _coconut_match_set_name_x  #30 (line in Coconut source)

                return _coconut_tail_call_of(x._pico)()  #30 (line in Coconut source)

        if not _coconut_match_check_0:  #31 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #31 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #31 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #31 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, int):  #31 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #31 (line in Coconut source)
                    if not _coconut_match_kwargs:  #31 (line in Coconut source)
                        _coconut_match_check_0 = True  #31 (line in Coconut source)
            if _coconut_match_check_0:  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)

                return x * _PICO  #31 (line in Coconut source)

        if not _coconut_match_check_0:  #32 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #32 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #32 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #32 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #32 (line in Coconut source)
                if not _coconut_match_kwargs:  #32 (line in Coconut source)
                    _coconut_match_check_0 = True  #32 (line in Coconut source)
            if _coconut_match_check_0:  #32 (line in Coconut source)
                x = _coconut_match_set_name_x  #32 (line in Coconut source)

                return _coconut_tail_call_of(_math.floor)(_Fraction(x) * _PICO)  #32 (line in Coconut source)



        if _coconut_match_check_0 is False:  #27 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_pico', _coconut_match_args, _coconut_match_kwargs)  #27 (line in Coconut source)




_SECONDS = _re.compile(r"\s*(-?[0-9]+(?:\.[0-9]+)?)s\b")  #35 (line in Coconut source)


class _PicoSeconds():  #38 (line in Coconut source)
    """
    The Num, Fractional, Real, and Ord instances shared by DiffTime and
    NominalDiffTime, which hold a whole number of picoseconds. (A data
    type's own methods, tuple's included, come before its from-bases', so
    each type subclasses this mixin first and a data type second.)
    """  #44 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)

    @_coconut_tco  # type: ignore  #47 (line in Coconut source)
    def _pico(self) -> int:  # type: ignore  #47 (line in Coconut source)
        return _coconut_tail_call_of(tuple.__getitem__)(self, 0)  # type: ignore  #47 (line in Coconut source)


    @_coconut_tco  # type: ignore  #49 (line in Coconut source)
    def _with_pico(self, pico: int) -> T.Any:  # type: ignore  #49 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(pico)  # type: ignore  #49 (line in Coconut source)


    @_coconut_tco  #51 (line in Coconut source)
    def seconds(self) -> _Fraction:  #51 (line in Coconut source)
        """This length of time in seconds, exactly."""  #52 (line in Coconut source)
        return _coconut_tail_call_of(_Fraction)(self._pico(), _PICO)  #53 (line in Coconut source)


    @_coconut_tco  #55 (line in Coconut source)
    def __add__(self, other: T.Any) -> T.Any:  #55 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #55 (line in Coconut source)
            self._pico() + _to_pico(other))  #56 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def __radd__(self, other: T.Any) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #59 (line in Coconut source)
            _to_pico(other) + self._pico())  #60 (line in Coconut source)


    @_coconut_tco  #63 (line in Coconut source)
    def __sub__(self, other: T.Any) -> T.Any:  #63 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #63 (line in Coconut source)
            self._pico() - _to_pico(other))  #64 (line in Coconut source)


    @_coconut_tco  #67 (line in Coconut source)
    def __rsub__(self, other: T.Any) -> T.Any:  #67 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #67 (line in Coconut source)
            _to_pico(other) - self._pico())  #68 (line in Coconut source)


    @_coconut_tco  #71 (line in Coconut source)
    def __mul__(self, other: T.Any) -> T.Any:  #71 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #71 (line in Coconut source)
            _math.floor(self._pico() * _Fraction(_to_pico(other), _PICO)))  #72 (line in Coconut source)


    @_coconut_tco  #75 (line in Coconut source)
    def __rmul__(self, other: T.Any) -> T.Any:  #75 (line in Coconut source)
        return _coconut_tail_call_of(self.__mul__)(other)  #75 (line in Coconut source)


    @_coconut_tco  #77 (line in Coconut source)
    def __truediv__(self, other: T.Any) -> T.Any:  #77 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(  #77 (line in Coconut source)
            _math.floor(self._pico() / _Fraction(_to_pico(other), _PICO)))  #78 (line in Coconut source)


    @_coconut_tco  #81 (line in Coconut source)
    def __neg__(self) -> T.Any:  #81 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(-self._pico())  #81 (line in Coconut source)


    def __pos__(self) -> T.Any:  #83 (line in Coconut source)
        return self  #83 (line in Coconut source)


    @_coconut_tco  #85 (line in Coconut source)
    def __abs__(self) -> T.Any:  #85 (line in Coconut source)
        return _coconut_tail_call_of(self._with_pico)(abs(self._pico()))  #85 (line in Coconut source)


    def __float__(self) -> float:  #87 (line in Coconut source)
        return self._pico() / _PICO  #87 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #89 (line in Coconut source)
        return (_comparable(other) and self._pico() == _to_pico(other))  #90 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #93 (line in Coconut source)
        return not self.__eq__(other)  #93 (line in Coconut source)


    def __hash__(self) -> int:  #95 (line in Coconut source)
        return hash(self.seconds())  #95 (line in Coconut source)


    def __lt__(self, other: T.Any) -> bool:  #97 (line in Coconut source)
        return self._pico() < _to_pico(other)  #97 (line in Coconut source)


    def __le__(self, other: T.Any) -> bool:  #99 (line in Coconut source)
        return self._pico() <= _to_pico(other)  #99 (line in Coconut source)


    def __gt__(self, other: T.Any) -> bool:  #101 (line in Coconut source)
        return self._pico() > _to_pico(other)  #101 (line in Coconut source)


    def __ge__(self, other: T.Any) -> bool:  #103 (line in Coconut source)
        return self._pico() >= _to_pico(other)  #103 (line in Coconut source)


    def __show__(self) -> str:  #105 (line in Coconut source)
        return showFixed(True, self.seconds()) + "s"  #105 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #105 (line in Coconut source)

def _comparable(x: object) -> bool:  #108 (line in Coconut source)
    return (isinstance)(x, (_PicoSeconds, int, float, _Fraction)) and not (_coconut.isinstance)(x, bool)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_comparable)  #108 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #112 (line in Coconut source)

@_coconut_tco  #113 (line in Coconut source)
def _reads_seconds(tp: type[_coconut_typevar_A_0], s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[_coconut_typevar_A_0, str])]:  #112 (line in Coconut source)
    """What `show` makes of a length of time, such as 1.5s."""  #113 (line in Coconut source)
    return _coconut_tail_call_of(readParen(False, lambda t: [  #114 (line in Coconut source)
        (T.cast(T.Any, tp)(round(_Fraction(found[1]) * 10**12)), t[found.end():])  #115 (line in Coconut source)
        for found in (_SECONDS.match(t),)  #116 (line in Coconut source)
        if found])  #117 (line in Coconut source)
        )(s)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reads_seconds)  #112 (line in Coconut source)


class _DiffTime(_coconut.NamedTuple("_DiffTime", [("picoseconds", 'int')])):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('picoseconds',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        picoseconds: int  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (picoseconds,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('picoseconds',))  #121 (line in Coconut source)


class DiffTime(_PicoSeconds, _DiffTime):  #124 (line in Coconut source)
    """
    data DiffTime
    -- a length of time in seconds (picosecond resolution), such as the
    --  time since midnight; it can include leap seconds
    """  #129 (line in Coconut source)
    __slots__ = ()  #130 (line in Coconut source)

    @staticmethod  #132 (line in Coconut source)
    @_coconut_tco  #133 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[DiffTime, str])]:  #133 (line in Coconut source)
        return _coconut_tail_call_of(_reads_seconds)(DiffTime, s)  #133 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #133 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #133 (line in Coconut source)

class _NominalDiffTime(_coconut.NamedTuple("_NominalDiffTime", [("picoseconds", 'int')])):  #136 (line in Coconut source)
    __slots__ = ()  #136 (line in Coconut source)
    _coconut_is_data = True  #136 (line in Coconut source)
    __match_args__ = ('picoseconds',)  #136 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #136 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #136 (line in Coconut source)
    def __eq__(self, other):  #136 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #136 (line in Coconut source)
    def __hash__(self):  #136 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #136 (line in Coconut source)
    if not TYPE_CHECKING:  #136 (line in Coconut source)
        picoseconds: int  #136 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #136 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #136 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #136 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #136 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #136 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (picoseconds,) = _coconut.data_field_getters(1)  #136 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #136 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('picoseconds',))  #136 (line in Coconut source)


class NominalDiffTime(_PicoSeconds, _NominalDiffTime):  #139 (line in Coconut source)
    """
    data NominalDiffTime
    -- a length of UTC time in seconds (picosecond resolution), ignoring
    --  leap seconds (so a nominal day is always 86400 seconds)
    """  #144 (line in Coconut source)
    __slots__ = ()  #145 (line in Coconut source)

    @staticmethod  #147 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[NominalDiffTime, str])]:  #148 (line in Coconut source)
        return _coconut_tail_call_of(_reads_seconds)(  #148 (line in Coconut source)
            NominalDiffTime, s)  #149 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #148 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #148 (line in Coconut source)

def secondsToDiffTime(seconds: T.Any) -> DiffTime:  #153 (line in Coconut source)
    """
    secondsToDiffTime :: Integer -> DiffTime
    """  #156 (line in Coconut source)
    return DiffTime(_to_pico(seconds))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondsToDiffTime)  #153 (line in Coconut source)


def picosecondsToDiffTime(pico: int) -> DiffTime:  #160 (line in Coconut source)
    """
    picosecondsToDiffTime :: Integer -> DiffTime
    """  #163 (line in Coconut source)
    return DiffTime(pico)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(picosecondsToDiffTime)  #160 (line in Coconut source)


def diffTimeToPicoseconds(t: DiffTime) -> int:  #167 (line in Coconut source)
    """
    diffTimeToPicoseconds :: DiffTime -> Integer
    """  #170 (line in Coconut source)
    return t.picoseconds  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffTimeToPicoseconds)  #167 (line in Coconut source)


def secondsToNominalDiffTime(seconds: T.Any) -> NominalDiffTime:  #174 (line in Coconut source)
    """
    secondsToNominalDiffTime :: Pico -> NominalDiffTime
    """  #177 (line in Coconut source)
    return NominalDiffTime(_to_pico(seconds))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondsToNominalDiffTime)  #174 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def nominalDiffTimeToSeconds(t: NominalDiffTime) -> _Fraction:  #181 (line in Coconut source)
    """
    nominalDiffTimeToSeconds :: NominalDiffTime -> Pico
    -- the number of seconds, as an exact Fraction
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(t.seconds)()  #186 (line in Coconut source)


#: nominalDay :: NominalDiffTime
if not TYPE_CHECKING: _coconut_lazy_annotate_def(nominalDiffTimeToSeconds)  #181 (line in Coconut source)


nominalDay: NominalDiffTime = NominalDiffTime(86400 * _PICO)  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)


class UTCTime(_coconut.NamedTuple("UTCTime", [("utctDay", 'Day'), ("utctDayTime", 'DiffTime')])):  #193 (line in Coconut source)
    """
    data UTCTime = UTCTime {utctDay :: Day, utctDayTime :: DiffTime}
    -- shown as YYYY-MM-DD HH:MM:SS[.sss] UTC
    """  #197 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    _coconut_is_data = True  #193 (line in Coconut source)
    __match_args__ = ('utctDay', 'utctDayTime')  #193 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #193 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #193 (line in Coconut source)
    def __eq__(self, other):  #193 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #193 (line in Coconut source)
    def __hash__(self):  #193 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #193 (line in Coconut source)
    if not TYPE_CHECKING:  #193 (line in Coconut source)
        utctDay: Day  #193 (line in Coconut source)
        utctDayTime: DiffTime  #193 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #193 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #193 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #193 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #193 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #193 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (utctDay, utctDayTime,) = _coconut.data_field_getters(2)  #193 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #193 (line in Coconut source)
    __record_syntax__ = True  #198 (line in Coconut source)

    def __show__(self) -> str:  #200 (line in Coconut source)
        _coconut_where_h_0, _coconut_where_m_0, _coconut_where_s_0 = _hms(self.utctDayTime._pico())  #203 (line in Coconut source)

        return (showGregorian(self.utctDay) + " " + _show_hms(_coconut_where_h_0, _coconut_where_m_0, DiffTime(_coconut_where_s_0)) + " UTC")  #201 (line in Coconut source)


    @staticmethod  #205 (line in Coconut source)
    @_coconut_tco  #206 (line in Coconut source)
    def __readsPrec__(d: int, s: str) -> _coconut.typing.Sequence[(_coconut.typing.Tuple[UTCTime, str])]:  #206 (line in Coconut source)
        from prelude.Data.Time.Format import readsTime  #207 (line in Coconut source)
        return _coconut_tail_call_of(readsTime)(UTCTime, "%Y-%m-%d %H:%M:%S%Q %Z", s)  #208 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('utctDay', 'utctDayTime'))  #208 (line in Coconut source)

if TYPE_CHECKING:  #211 (line in Coconut source)
    def _hms(pico: int) -> (_coconut.typing.Tuple[int, int, int]):  #211 (line in Coconut source)
        """Hours, minutes, and picoseconds into the minute, from picoseconds since midnight (a leap second is 23:59:60.x)."""  #211 (line in Coconut source)

        if pico >= 86400 * _PICO:  #214 (line in Coconut source)
            return (23, 59, pico - 86340 * _PICO)  #214 (line in Coconut source)
        minutes, seconds = divmod(pico, 60 * _PICO)  #216 (line in Coconut source)
        h, m = divmod(minutes, 60)  #217 (line in Coconut source)
        return (h, m, seconds)  #218 (line in Coconut source)


else:  #211 (line in Coconut source)
    @_coconut_match_params('0 pico', {"pico": 'int', "return": '(_coconut.typing.Tuple[int, int, int])'})  #211 (line in Coconut source)
    def _hms(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """Hours, minutes, and picoseconds into the minute, from picoseconds since midnight (a leap second is 23:59:60.x)."""  #211 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #211 (line in Coconut source)
        if not _coconut_match_check_1:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pico" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pico")  #214 (line in Coconut source)
                _coconut_match_set_name_pico = _coconut_match_temp_3  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_1 = True  #214 (line in Coconut source)
            if _coconut_match_check_1:  #214 (line in Coconut source)
                pico = _coconut_match_set_name_pico  #214 (line in Coconut source)
                if pico >= 86400 * _PICO:  #214 (line in Coconut source)

                    return (23, 59, pico - 86340 * _PICO)  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut_match_check_1 = False  #214 (line in Coconut source)

        if not _coconut_match_check_1:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #215 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("pico" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pico")  #215 (line in Coconut source)
                _coconut_match_set_name_pico = _coconut_match_temp_4  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_1 = True  #215 (line in Coconut source)
            if _coconut_match_check_1:  #215 (line in Coconut source)
                pico = _coconut_match_set_name_pico  #215 (line in Coconut source)

                minutes, seconds = divmod(pico, 60 * _PICO)  #216 (line in Coconut source)
                h, m = divmod(minutes, 60)  #217 (line in Coconut source)
                return (h, m, seconds)  #218 (line in Coconut source)



        if _coconut_match_check_1 is False:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _hms', _coconut_match_args, _coconut_match_kwargs)  #211 (line in Coconut source)




def _show_hms(h: int, m: int, seconds: T.Any) -> str:  #221 (line in Coconut source)
    """HH:MM:SS[.sss], with seconds a number or a length of time."""  #222 (line in Coconut source)
    _coconut_where_zero_0 = "0" if _to_pico(seconds) < 10 * _PICO else ""  #226 (line in Coconut source)


    # POSIX time:

    #: the Day of the POSIX epoch, 1970-01-01
    return (  #223 (line in Coconut source)
        f"{h:02d}:{m:02d}:{_coconut_where_zero_0}{showFixed(True, _Fraction(_to_pico(seconds), _PICO))}")  #224 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_hms)  #221 (line in Coconut source)


_EPOCH_MJD = 40587  #232 (line in Coconut source)

#: type POSIXTime = NominalDiffTime: seconds since 1970-01-01 00:00 UTC
if TYPE_CHECKING:  #235 (line in Coconut source)
    POSIXTime = _coconut.TypeAliasType("POSIXTime", 'NominalDiffTime')  # type: _coconut.typing.TypeAlias  #235 (line in Coconut source)
else:  #235 (line in Coconut source)
    POSIXTime = _coconut_type_alias('POSIXTime', 'NominalDiffTime', _coconut.globals())  #235 (line in Coconut source)


#: posixDayLength :: NominalDiffTime
posixDayLength: NominalDiffTime = nominalDay  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)


def posixSecondsToUTCTime(t: NominalDiffTime) -> UTCTime:  #241 (line in Coconut source)
    """
    posixSecondsToUTCTime :: POSIXTime -> UTCTime
    """  #244 (line in Coconut source)
    _coconut_where_days_0, _coconut_where_pico_0 = divmod(_to_pico(t), 86400 * _PICO)  #246 (line in Coconut source)


    return UTCTime(Day(_coconut_where_days_0 + _EPOCH_MJD), DiffTime(_coconut_where_pico_0))  #245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(posixSecondsToUTCTime)  #241 (line in Coconut source)


def utcTimeToPOSIXSeconds(t: UTCTime) -> NominalDiffTime:  #249 (line in Coconut source)
    """
    utcTimeToPOSIXSeconds :: UTCTime -> POSIXTime
    -- a leap second counts as the second before it
    """  #253 (line in Coconut source)
    return NominalDiffTime(  #254 (line in Coconut source)
        (t.utctDay.toModifiedJulianDay - _EPOCH_MJD) * 86400 * _PICO  #255 (line in Coconut source)
        + min(t.utctDayTime._pico(), 86400 * _PICO - 1))  #256 (line in Coconut source)


#: getPOSIXTime :: IO POSIXTime
if not TYPE_CHECKING: _coconut_lazy_annotate_def(utcTimeToPOSIXSeconds)  #249 (line in Coconut source)


getPOSIXTime: IO[NominalDiffTime] = IO(lambda: NominalDiffTime(_time.time_ns() * 1000))  #261 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #261 (line in Coconut source)

#: getCurrentTime :: IO UTCTime
getCurrentTime: IO[UTCTime] = IO(  #264 (line in Coconut source)
    lambda: posixSecondsToUTCTime(NominalDiffTime(_time.time_ns() * 1000)))  #265 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def addUTCTime(t: T.Any, utc: UTCTime) -> UTCTime:  #269 (line in Coconut source)
    """
    addUTCTime :: NominalDiffTime -> UTCTime -> UTCTime
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(posixSecondsToUTCTime)(utcTimeToPOSIXSeconds(utc) + t)  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addUTCTime)  #269 (line in Coconut source)


def diffUTCTime(a: UTCTime, b: UTCTime) -> NominalDiffTime:  #276 (line in Coconut source)
    """
    diffUTCTime :: UTCTime -> UTCTime -> NominalDiffTime
    -- a - b
    """  #280 (line in Coconut source)
    return utcTimeToPOSIXSeconds(a) - utcTimeToPOSIXSeconds(b)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffUTCTime)  #276 (line in Coconut source)


class UniversalTime(_coconut.NamedTuple("UniversalTime", [("getModJulianDate", '_Fraction')])):  #284 (line in Coconut source)
    """
    newtype UniversalTime = ModJulianDate {getModJulianDate :: Rational}
    -- UT1, which follows the Earth's rotation, as a Modified Julian Date
    --  (a number of days)
    """  #289 (line in Coconut source)


    __slots__ = ()  #284 (line in Coconut source)
    _coconut_is_data = True  #284 (line in Coconut source)
    __match_args__ = ('getModJulianDate',)  #284 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #284 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #284 (line in Coconut source)
    def __eq__(self, other):  #284 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #284 (line in Coconut source)
    def __hash__(self):  #284 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #284 (line in Coconut source)
    if not TYPE_CHECKING:  #284 (line in Coconut source)
        getModJulianDate: _Fraction  #284 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #284 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #284 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #284 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #284 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #284 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getModJulianDate,) = _coconut.data_field_getters(1)  #284 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #284 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getModJulianDate',))  #284 (line in Coconut source)

ModJulianDate = UniversalTime  #292 (line in Coconut source)

#: getTime_resolution :: DiffTime
#: -- the resolution of getCurrentTime
getTime_resolution: DiffTime = DiffTime(  #296 (line in Coconut source)
    max(1, _to_pico(_time.get_clock_info("time").resolution)))  #297 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #296 (line in Coconut source)


__all__ = [  #301 (line in Coconut source)
    "DiffTime",  #302 (line in Coconut source)
    "NominalDiffTime",  #303 (line in Coconut source)
    "secondsToDiffTime",  #304 (line in Coconut source)
    "picosecondsToDiffTime",  #305 (line in Coconut source)
    "diffTimeToPicoseconds",  #306 (line in Coconut source)
    "secondsToNominalDiffTime",  #307 (line in Coconut source)
    "nominalDiffTimeToSeconds",  #308 (line in Coconut source)
    "nominalDay",  #309 (line in Coconut source)
    "UTCTime",  #310 (line in Coconut source)
    "POSIXTime",  #311 (line in Coconut source)
    "posixDayLength",  #312 (line in Coconut source)
    "posixSecondsToUTCTime",  #313 (line in Coconut source)
    "utcTimeToPOSIXSeconds",  #314 (line in Coconut source)
    "getPOSIXTime",  #315 (line in Coconut source)
    "getCurrentTime",  #316 (line in Coconut source)
    "addUTCTime",  #317 (line in Coconut source)
    "diffUTCTime",  #318 (line in Coconut source)
    "getTime_resolution",  #319 (line in Coconut source)
    "UniversalTime",  #320 (line in Coconut source)
    "ModJulianDate"]  #321 (line in Coconut source)
