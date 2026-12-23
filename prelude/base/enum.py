#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3f8dc353

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/base/enum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Enum and Bounded type classes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from fractions import Fraction as _Fraction  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.typevars import TypeForm  #9 (line in Coconut source)


class Enum(T.Protocol):  #12 (line in Coconut source)
    """
    class Enum a where
        succ, pred :: a -> a
        toEnum :: Int -> a
        fromEnum :: a -> Int
        enumFrom :: a -> [a]                    -- [n..]
        enumFromThen :: a -> a -> [a]           -- [n,n'..]
        enumFromTo :: a -> a -> [a]             -- [n..m]
        enumFromThenTo :: a -> a -> a -> [a]    -- [n,n'..m]
    -- instances: bool, int, float, Fraction, str (Char), None (()), and
    --  data types with deriving(Enum) (or that define __fromEnum__ and
    --  __toEnum__)
    """  #25 (line in Coconut source)


class Bounded(T.Protocol):  #28 (line in Coconut source)
    """
    class Bounded a where
        minBound, maxBound :: a
    -- minBound and maxBound take either a type or a value of that type
    --  (e.g. minBound(Ordering) or minBound(eq)), since Python can't
    --  infer them from the type of their result; overridden by the
    --  __minBound__ and __maxBound__ static methods
    """  #36 (line in Coconut source)


def _type_of(x: T.Any) -> type:  #39 (line in Coconut source)
    return x if (isinstance)(x, type) else type(x)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #39 (line in Coconut source)


def _is_fractional(x: T.Any) -> bool:  #43 (line in Coconut source)
# (Data.Fixed's numbers are Rationals, but enumerate by their precision)
    return (issubclass)(_type_of(x), (float, _Fraction)) and not (defines)(x, "__fromEnum__")  #45 (line in Coconut source)


# Bounded:

#: the bounds of Haskell's (64-bit) Int, used as the bounds of int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_fractional)  #43 (line in Coconut source)


INT_MIN_BOUND: int = -2**63  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
INT_MAX_BOUND: int = 2**63 - 1  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)


def _is_subtype(x: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #55 (line in Coconut source)
    return (issubclass)(_type_of(x), classes)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #55 (line in Coconut source)


def _is_unit(x: T.Any) -> bool:  #59 (line in Coconut source)
    return x is None or x is type(None)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unit)  #59 (line in Coconut source)


def _tuple_value(x: T.Any) -> bool:  #63 (line in Coconut source)
    return type(x) is tuple  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple_value)  #63 (line in Coconut source)


if TYPE_CHECKING:  #67 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #67 (line in Coconut source)
    @_coconut.typing.overload  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def minBound(x: TypeForm[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #67 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
    @_coconut.typing.overload  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def minBound(x: T.Any) -> T.Any:  #67 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    def minBound(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #67 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #67 (line in Coconut source)
else:  #67 (line in Coconut source)
    @_coconut_tco  #67 (line in Coconut source)
    @_coconut_match_params('0 x')  #72 (line in Coconut source)
    def minBound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #67 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #67 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #67 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #67 (line in Coconut source)

        if TYPE_CHECKING:  #67 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #67 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #67 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #67 (line in Coconut source)
        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
                x = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                x = _coconut_match_set_name_x  #75 (line in Coconut source)
                if (defines)(x, "__minBound__"):  #75 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__minBound__"))()  #75 (line in Coconut source)
                else:  #75 (line in Coconut source)
                    _coconut_match_check_0 = False  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
                x = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #76 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                x = _coconut_match_set_name_x  #76 (line in Coconut source)
                if _is_subtype(x, bool):  #76 (line in Coconut source)

                    return False  #76 (line in Coconut source)
                else:  #76 (line in Coconut source)
                    _coconut_match_check_0 = False  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
                x = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #77 (line in Coconut source)
                if not _coconut_match_kwargs:  #77 (line in Coconut source)
                    _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                x = _coconut_match_set_name_x  #77 (line in Coconut source)
                if _is_subtype(x, int):  #77 (line in Coconut source)

                    return INT_MIN_BOUND  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut_match_check_0 = False  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
                x = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                x = _coconut_match_set_name_x  #78 (line in Coconut source)
                if _is_subtype(x, str):  #78 (line in Coconut source)

                    return "\x00"  #78 (line in Coconut source)
                else:  #78 (line in Coconut source)
                    _coconut_match_check_0 = False  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
                x = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                if (_is_unit)(_coconut_match_temp_4):  #79 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #79 (line in Coconut source)
                    if not _coconut_match_kwargs:  #79 (line in Coconut source)
                        _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                x = _coconut_match_set_name_x  #79 (line in Coconut source)

                return None  #79 (line in Coconut source)

        if not _coconut_match_check_0:  #80 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #80 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #80 (line in Coconut source)
                x = _coconut_sentinel  #80 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #80 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #80 (line in Coconut source)
                if (_tuple_value)(_coconut_match_temp_5):  #80 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #80 (line in Coconut source)
                    if not _coconut_match_kwargs:  #80 (line in Coconut source)
                        _coconut_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_match_check_0:  #80 (line in Coconut source)
                x = _coconut_match_set_name_x  #80 (line in Coconut source)

                return tuple((minBound(y) for y in x))  #80 (line in Coconut source)

        if not _coconut_match_check_0:  #81 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #81 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #81 (line in Coconut source)
                x = _coconut_sentinel  #81 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #81 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #81 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #81 (line in Coconut source)
                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                    _coconut_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_match_check_0:  #81 (line in Coconut source)
                x = _coconut_match_set_name_x  #81 (line in Coconut source)

                raise TypeError("no Bounded instance for " + repr(_type_of(x)))  #82 (line in Coconut source)



        if _coconut_match_check_0 is False:  #67 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def minBound[A]:', _coconut_match_args, _coconut_match_kwargs)  #67 (line in Coconut source)




if TYPE_CHECKING:  #85 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #85 (line in Coconut source)
    @_coconut.typing.overload  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def maxBound(x: TypeForm[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #85 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
    @_coconut.typing.overload  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def maxBound(x: T.Any) -> T.Any:  #85 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def maxBound(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #85 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #85 (line in Coconut source)
else:  #85 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    @_coconut_match_params('0 x')  #90 (line in Coconut source)
    def maxBound(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #85 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #85 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

        if TYPE_CHECKING:  #85 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #85 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #85 (line in Coconut source)
        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #93 (line in Coconut source)
                x = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                x = _coconut_match_set_name_x  #93 (line in Coconut source)
                if (defines)(x, "__maxBound__"):  #93 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__maxBound__"))()  #93 (line in Coconut source)
                else:  #93 (line in Coconut source)
                    _coconut_match_check_1 = False  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #94 (line in Coconut source)
                x = _coconut_sentinel  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #94 (line in Coconut source)
                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                    _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                x = _coconut_match_set_name_x  #94 (line in Coconut source)
                if _is_subtype(x, bool):  #94 (line in Coconut source)

                    return True  #94 (line in Coconut source)
                else:  #94 (line in Coconut source)
                    _coconut_match_check_1 = False  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
                x = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                x = _coconut_match_set_name_x  #95 (line in Coconut source)
                if _is_subtype(x, int):  #95 (line in Coconut source)

                    return INT_MAX_BOUND  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_1 = False  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #96 (line in Coconut source)
                x = _coconut_sentinel  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                x = _coconut_match_set_name_x  #96 (line in Coconut source)
                if _is_subtype(x, str):  #96 (line in Coconut source)

                    return "\U0010ffff"  #96 (line in Coconut source)
                else:  #96 (line in Coconut source)
                    _coconut_match_check_1 = False  #96 (line in Coconut source)

        if not _coconut_match_check_1:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #97 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                x = _coconut_sentinel  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                if (_is_unit)(_coconut_match_temp_11):  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_1 = True  #97 (line in Coconut source)
            if _coconut_match_check_1:  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)

                return None  #97 (line in Coconut source)

        if not _coconut_match_check_1:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                x = _coconut_sentinel  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                if (_tuple_value)(_coconut_match_temp_12):  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_1 = True  #98 (line in Coconut source)
            if _coconut_match_check_1:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)

                return tuple((maxBound(y) for y in x))  #98 (line in Coconut source)

        if not _coconut_match_check_1:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #99 (line in Coconut source)
                x = _coconut_sentinel  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_1 = True  #99 (line in Coconut source)
            if _coconut_match_check_1:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)

                raise TypeError("no Bounded instance for " + repr(_type_of(x)))  #100 (line in Coconut source)


# Enum:



        if _coconut_match_check_1 is False:  #85 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maxBound[A]:', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)




if TYPE_CHECKING:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    def fromEnum(x: T.Any) -> int:  #106 (line in Coconut source)
        """
    fromEnum :: Enum a => a -> Int
    -- overridden by the __fromEnum__ method
    """  #106 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    @_coconut_tco  #106 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #110 (line in Coconut source)
    def fromEnum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #106 (line in Coconut source)
        """
    fromEnum :: Enum a => a -> Int
    -- overridden by the __fromEnum__ method
    """  #106 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #106 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #106 (line in Coconut source)

        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #106 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #106 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #106 (line in Coconut source)
        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
                x = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                x = _coconut_match_set_name_x  #112 (line in Coconut source)
                if (defines)(x, "__fromEnum__"):  #112 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__fromEnum__"))()  #112 (line in Coconut source)
                else:  #112 (line in Coconut source)
                    _coconut_match_check_2 = False  #112 (line in Coconut source)

        if not _coconut_match_check_2:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #113 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #113 (line in Coconut source)
                x = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #113 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, str):  #113 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #113 (line in Coconut source)
                    if not _coconut_match_kwargs:  #113 (line in Coconut source)
                        _coconut_match_check_2 = True  #113 (line in Coconut source)
            if _coconut_match_check_2:  #113 (line in Coconut source)
                x = _coconut_match_set_name_x  #113 (line in Coconut source)

                return ord(x)  #113 (line in Coconut source)

        if not _coconut_match_check_2:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #114 (line in Coconut source)
                x = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_2 = True  #114 (line in Coconut source)
            if _coconut_match_check_2:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)
                if x is None or x == ():  #114 (line in Coconut source)

                    return 0  #114 (line in Coconut source)
                else:  #114 (line in Coconut source)
                    _coconut_match_check_2 = False  #114 (line in Coconut source)

        if not _coconut_match_check_2:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #115 (line in Coconut source)
            if TYPE_CHECKING:  #115 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #115 (line in Coconut source)
                x = _coconut_sentinel  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #115 (line in Coconut source)
                if not _coconut_match_kwargs:  #115 (line in Coconut source)
                    _coconut_match_check_2 = True  #115 (line in Coconut source)
            if _coconut_match_check_2:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)

                return int(x)  #115 (line in Coconut source)



        if _coconut_match_check_2 is False:  #106 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromEnum:', _coconut_match_args, _coconut_match_kwargs)  #106 (line in Coconut source)




if not TYPE_CHECKING:  #126 (line in Coconut source)
    def _coconut_match_default_0():  #126 (line in Coconut source)
        return int  #126 (line in Coconut source)
if not TYPE_CHECKING:  #127 (line in Coconut source)
    def _coconut_match_default_1():  #127 (line in Coconut source)
        return int  #127 (line in Coconut source)
if not TYPE_CHECKING:  #128 (line in Coconut source)
    def _coconut_match_default_2():  #128 (line in Coconut source)
        return int  #128 (line in Coconut source)
if not TYPE_CHECKING:  #129 (line in Coconut source)
    def _coconut_match_default_3():  #129 (line in Coconut source)
        return int  #129 (line in Coconut source)
if not TYPE_CHECKING:  #130 (line in Coconut source)
    def _coconut_match_default_4():  #130 (line in Coconut source)
        return int  #130 (line in Coconut source)
if not TYPE_CHECKING:  #132 (line in Coconut source)
    def _coconut_match_default_5():  #132 (line in Coconut source)
        return int  #132 (line in Coconut source)
if TYPE_CHECKING:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    def toEnum(n: int, typ: T.Any=...) -> T.Any:  #118 (line in Coconut source)
        """
    toEnum :: Enum a => Int -> a
    -- toEnum(n, T) converts n to the type T, which defaults to int
    --  (e.g. toEnum(1, Ordering) == eq); overridden by the __toEnum__
    --  static method
    """  #118 (line in Coconut source)

        ...  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    @_coconut_tco  #118 (line in Coconut source)
    @_coconut_match_params('0 n, typ=...', {"n": 'int', "typ": 'T.Any', "return": 'T.Any'})  #124 (line in Coconut source)
    def toEnum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #118 (line in Coconut source)
        """
    toEnum :: Enum a => Int -> a
    -- toEnum(n, T) converts n to the type T, which defaults to int
    --  (e.g. toEnum(1, Ordering) == eq); overridden by the __toEnum__
    --  static method
    """  #118 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #118 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #118 (line in Coconut source)

        if TYPE_CHECKING:  #118 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #118 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #118 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #118 (line in Coconut source)
        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #126 (line in Coconut source)
                n = _coconut_sentinel  #126 (line in Coconut source)
                typ = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #126 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_18  #126 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_19 is _coconut_sentinel:  #126 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_default_0()  #126 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_19  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                n = _coconut_match_set_name_n  #126 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #126 (line in Coconut source)
                if (defines)(typ, "__toEnum__"):  #126 (line in Coconut source)

                    return _coconut_tail_call_of(method(typ, "__toEnum__"))(n)  #126 (line in Coconut source)
                else:  #126 (line in Coconut source)
                    _coconut_match_check_3 = False  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #127 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #127 (line in Coconut source)
                n = _coconut_sentinel  #127 (line in Coconut source)
                typ = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #127 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #127 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_20  #127 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_21 is _coconut_sentinel:  #127 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_default_1()  #127 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_21  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                n = _coconut_match_set_name_n  #127 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #127 (line in Coconut source)
                if _is_subtype(typ, bool) and n in (0, 1):  #127 (line in Coconut source)

                    return bool(n)  #127 (line in Coconut source)
                else:  #127 (line in Coconut source)
                    _coconut_match_check_3 = False  #127 (line in Coconut source)

        if not _coconut_match_check_3:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #128 (line in Coconut source)
                n = _coconut_sentinel  #128 (line in Coconut source)
                typ = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #128 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_22  #128 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_23 is _coconut_sentinel:  #128 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_default_2()  #128 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_23  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_3 = True  #128 (line in Coconut source)
            if _coconut_match_check_3:  #128 (line in Coconut source)
                n = _coconut_match_set_name_n  #128 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #128 (line in Coconut source)
                if _is_subtype(typ, str):  #128 (line in Coconut source)

                    return chr(n)  #128 (line in Coconut source)
                else:  #128 (line in Coconut source)
                    _coconut_match_check_3 = False  #128 (line in Coconut source)

        if not _coconut_match_check_3:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #129 (line in Coconut source)
                typ = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #129 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #129 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_match_temp_24 is _coconut_sentinel:  #129 (line in Coconut source)
                        _coconut_match_temp_24 = _coconut_match_default_3()  #129 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_24  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_3 = True  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #129 (line in Coconut source)
                if _is_unit(typ):  #129 (line in Coconut source)

                    return None  #129 (line in Coconut source)
                else:  #129 (line in Coconut source)
                    _coconut_match_check_3 = False  #129 (line in Coconut source)

        if not _coconut_match_check_3:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #130 (line in Coconut source)
                n = _coconut_sentinel  #130 (line in Coconut source)
                typ = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #130 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #130 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_25  #130 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_26 is _coconut_sentinel:  #130 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut_match_default_4()  #130 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_26  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_3 = True  #130 (line in Coconut source)
            if _coconut_match_check_3:  #130 (line in Coconut source)
                n = _coconut_match_set_name_n  #130 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #130 (line in Coconut source)
                if _is_subtype(typ, bool) or _is_unit(typ):  #130 (line in Coconut source)

                    raise ValueError("toEnum: bad argument " + repr(n) + " for " + ("Bool" if _is_subtype(typ, bool) else "()"))  #131 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_3 = False  #130 (line in Coconut source)

        if not _coconut_match_check_3:  #132 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #132 (line in Coconut source)
            if TYPE_CHECKING:  #132 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #132 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_sentinel  #132 (line in Coconut source)
                n = _coconut_sentinel  #132 (line in Coconut source)
                typ = _coconut_sentinel  #132 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #132 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #132 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #132 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_27  #132 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_match_temp_28 is _coconut_sentinel:  #132 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_default_5()  #132 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_28  #132 (line in Coconut source)
                if not _coconut_match_kwargs:  #132 (line in Coconut source)
                    _coconut_match_check_3 = True  #132 (line in Coconut source)
            if _coconut_match_check_3:  #132 (line in Coconut source)
                n = _coconut_match_set_name_n  #132 (line in Coconut source)
                typ = _coconut_match_set_name_typ  #132 (line in Coconut source)

                return _coconut_tail_call_of(_type_of(typ))(n)  #132 (line in Coconut source)



        if _coconut_match_check_3 is False:  #118 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toEnum:', _coconut_match_args, _coconut_match_kwargs)  #118 (line in Coconut source)




@_coconut_tco  #135 (line in Coconut source)
def _is_enum(x: T.Any) -> bool:  #135 (line in Coconut source)
    """Whether x (a value or a type) is an Enum through __toEnum__, as derived ones are."""  #136 (line in Coconut source)
    return _coconut_tail_call_of((defines))(x, "__toEnum__")  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enum)  #135 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _is_bounded_enum(x: T.Any) -> bool:  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        return _is_enum(x) and (defines)(x, "__minBound__")  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        _coconut_tail_operand_0 = _is_enum(x)  #141 (line in Coconut source)
        if not _coconut_tail_operand_0:  #141 (line in Coconut source)
            return _coconut_tail_operand_0  #141 (line in Coconut source)
        return _coconut_tail_call_of((defines))(x, "__minBound__")  #141 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_bounded_enum)  #140 (line in Coconut source)


def _bounds(x: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #144 (line in Coconut source)
    """The fromEnum of the bounds of a bounded, non-numeric Enum (one that isn't Bounded, like Data.Time's Day, has none)."""  #145 (line in Coconut source)
    return (fromEnum(minBound(x)), fromEnum(maxBound(x))) if _is_bounded_enum(x) or (isinstance)(x, (bool, str)) else None  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #144 (line in Coconut source)


def _to_enum_like(x: T.Any) -> _coconut.typing.Callable[[int], T.Any]:  #149 (line in Coconut source)
    """toEnum for the type of x."""  #150 (line in Coconut source)
    return _coconut_complex_partial(toEnum, {1: type(x)}, 2, ())  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_enum_like)  #149 (line in Coconut source)


def _is_number(x: T.Any) -> bool:  #154 (line in Coconut source)
    return (isinstance)(x, (int, float, _Fraction)) and not (isinstance)(x, bool) and not (defines)(x, "__fromEnum__")  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #154 (line in Coconut source)


if TYPE_CHECKING:  #158 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def succ(x: _coconut_typevar_A_2) -> _coconut_typevar_A_2:  #158 (line in Coconut source)
        """
    succ :: Enum a => a -> a
    """  #158 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #158 (line in Coconut source)
else:  #158 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    @_coconut_match_params('0 x')  #161 (line in Coconut source)
    def succ(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #158 (line in Coconut source)
        """
    succ :: Enum a => a -> a
    """  #158 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #158 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #158 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #158 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #158 (line in Coconut source)
        if not _coconut_match_check_4:  # type: ignore  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #163 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #163 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #163 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_29  # type: ignore  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #163 (line in Coconut source)
                    _coconut_match_check_4 = True  # type: ignore  #163 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #163 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #163 (line in Coconut source)
                if (defines)(x, "__succ__"):  # type: ignore  #163 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__succ__"))()  # type: ignore  #163 (line in Coconut source)
                else:  # type: ignore  #163 (line in Coconut source)
                    _coconut_match_check_4 = False  # type: ignore  #163 (line in Coconut source)

        if not _coconut_match_check_4:  # type: ignore  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #164 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #164 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #164 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #164 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_30):  # type: ignore  #164 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_30  # type: ignore  #164 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #164 (line in Coconut source)
                        _coconut_match_check_4 = True  # type: ignore  #164 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #164 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #164 (line in Coconut source)

                return x + 1  # type: ignore  #164 (line in Coconut source)

        if not _coconut_match_check_4:  # type: ignore  #165 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #165 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #165 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #165 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #165 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #165 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31  # type: ignore  #165 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #165 (line in Coconut source)
                    _coconut_match_check_4 = True  # type: ignore  #165 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #165 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #165 (line in Coconut source)
                if _bounds(x) is not None and fromEnum(x) >= _bounds(x)[1]:  # type: ignore  #165 (line in Coconut source)

                    raise ValueError("succ: bad argument " + repr(x))  #166 (line in Coconut source)
                else:  # type: ignore  #165 (line in Coconut source)
                    _coconut_match_check_4 = False  # type: ignore  #165 (line in Coconut source)

        if not _coconut_match_check_4:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #167 (line in Coconut source)
            if TYPE_CHECKING:  #167 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #167 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #167 (line in Coconut source)
                x = _coconut_sentinel  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #167 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32  #167 (line in Coconut source)
                if not _coconut_match_kwargs:  #167 (line in Coconut source)
                    _coconut_match_check_4 = True  #167 (line in Coconut source)
            if _coconut_match_check_4:  #167 (line in Coconut source)
                x = _coconut_match_set_name_x  #167 (line in Coconut source)

                return _coconut_tail_call_of(_to_enum_like(x))(fromEnum(x) + 1)  #167 (line in Coconut source)



        if _coconut_match_check_4 is False:  #158 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def succ[A]:', _coconut_match_args, _coconut_match_kwargs)  #158 (line in Coconut source)




if TYPE_CHECKING:  #170 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    def pred(x: _coconut_typevar_A_3) -> _coconut_typevar_A_3:  #170 (line in Coconut source)
        """
    pred :: Enum a => a -> a
    """  #170 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #170 (line in Coconut source)
else:  #170 (line in Coconut source)
    @_coconut_tco  #170 (line in Coconut source)
    @_coconut_match_params('0 x')  #173 (line in Coconut source)
    def pred(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)
        """
    pred :: Enum a => a -> a
    """  #170 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #170 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

        if TYPE_CHECKING:  #170 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #170 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #170 (line in Coconut source)
        if not _coconut_match_check_5:  # type: ignore  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #175 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #175 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #175 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #175 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #175 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #175 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_33  # type: ignore  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #175 (line in Coconut source)
                    _coconut_match_check_5 = True  # type: ignore  #175 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #175 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #175 (line in Coconut source)
                if (defines)(x, "__pred__"):  # type: ignore  #175 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__pred__"))()  # type: ignore  #175 (line in Coconut source)
                else:  # type: ignore  #175 (line in Coconut source)
                    _coconut_match_check_5 = False  # type: ignore  #175 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #176 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #176 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #176 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #176 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #176 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_34):  # type: ignore  #176 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_34  # type: ignore  #176 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #176 (line in Coconut source)
                        _coconut_match_check_5 = True  # type: ignore  #176 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #176 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #176 (line in Coconut source)

                return x - 1  # type: ignore  #176 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #177 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #177 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #177 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #177 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #177 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #177 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #177 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  # type: ignore  #177 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #177 (line in Coconut source)
                    _coconut_match_check_5 = True  # type: ignore  #177 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #177 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #177 (line in Coconut source)
                if _bounds(x) is not None and fromEnum(x) <= _bounds(x)[0]:  # type: ignore  #177 (line in Coconut source)

                    raise ValueError("pred: bad argument " + repr(x))  #178 (line in Coconut source)
                else:  # type: ignore  #177 (line in Coconut source)
                    _coconut_match_check_5 = False  # type: ignore  #177 (line in Coconut source)

        if not _coconut_match_check_5:  #179 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #179 (line in Coconut source)
                x = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #179 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_36  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_5 = True  #179 (line in Coconut source)
            if _coconut_match_check_5:  #179 (line in Coconut source)
                x = _coconut_match_set_name_x  #179 (line in Coconut source)

                return _coconut_tail_call_of(_to_enum_like(x))(fromEnum(x) - 1)  #179 (line in Coconut source)



        if _coconut_match_check_5 is False:  #170 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pred[A]:', _coconut_match_args, _coconut_match_kwargs)  #170 (line in Coconut source)




def _as_string_if_char(x: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #182 (line in Coconut source)
    """Enumerations of Chars are Strings."""  #183 (line in Coconut source)
    return "".join(xs) if (isinstance)(x, str) else xs  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_string_if_char)  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _int_enum_from_then_to(n: int, n2: int, m: int) -> _coconut.typing.Iterable[int]:  #187 (line in Coconut source)
    _coconut_where_step_0 = n2 - n  #192 (line in Coconut source)


    if _coconut_where_step_0 == 0:  #188 (line in Coconut source)
        if n <= m:  #188 (line in Coconut source)
            return _coconut_tail_call_of(iterate)(ident, n)  #188 (line in Coconut source)
        return ()  #188 (line in Coconut source)
    return range(n, m + 1, _coconut_where_step_0) if _coconut_where_step_0 > 0 else range(n, m - 1, _coconut_where_step_0)  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_enum_from_then_to)  #187 (line in Coconut source)


def _fractional_enum_from_then(n: T.Any, n2: T.Any) -> _coconut.typing.Iterable[T.Any]:  #195 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (n,), lambda: _fractional_enum_from_then(n2, n2 + n2 - n))))  # type: ignore  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fractional_enum_from_then)  #195 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def enumFrom(x: _coconut_typevar_A_4) -> _coconut.typing.Iterable[_coconut_typevar_A_4]:  #199 (line in Coconut source)
        """
    enumFrom :: Enum a => a -> [a]
    enumFrom(x) == [x..]
    """  #199 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #199 (line in Coconut source)
else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('0 x')  #203 (line in Coconut source)
    def enumFrom(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)
        """
    enumFrom :: Enum a => a -> [a]
    enumFrom(x) == [x..]
    """  #199 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        if TYPE_CHECKING:  #199 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #199 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_6:  # type: ignore  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #205 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #205 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #205 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #205 (line in Coconut source)
                if (_is_fractional)(_coconut_match_temp_37):  # type: ignore  #205 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_37  # type: ignore  #205 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #205 (line in Coconut source)
                        _coconut_match_check_6 = True  # type: ignore  #205 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #205 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #205 (line in Coconut source)
# an Integer (since the fractional case came first)
                return _coconut_tail_call_of(_fractional_enum_from_then)(x, x + 1)  # type: ignore  #205 (line in Coconut source)


        if not _coconut_match_check_6:  # type: ignore  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #207 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #207 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #207 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #207 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #207 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #207 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #207 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_38):  # type: ignore  #207 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_38  # type: ignore  #207 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #207 (line in Coconut source)
                        _coconut_match_check_6 = True  # type: ignore  #207 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #207 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #207 (line in Coconut source)

                return count(x)  # type: ignore  #207 (line in Coconut source)

        if not _coconut_match_check_6:  # type: ignore  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #208 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #208 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #208 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #208 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #208 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #208 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #208 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  # type: ignore  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #208 (line in Coconut source)
                    _coconut_match_check_6 = True  # type: ignore  #208 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #208 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #208 (line in Coconut source)
                if _bounds(x) is not None:  # type: ignore  #208 (line in Coconut source)

                    return _coconut_tail_call_of(enumFromTo)(x, toEnum(_bounds(x)[1], type(x)))  # type: ignore  #208 (line in Coconut source)
                else:  # type: ignore  #208 (line in Coconut source)
                    _coconut_match_check_6 = False  # type: ignore  #208 (line in Coconut source)

        if not _coconut_match_check_6:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #209 (line in Coconut source)
                x = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #209 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_40  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_6 = True  #209 (line in Coconut source)
            if _coconut_match_check_6:  #209 (line in Coconut source)
                x = _coconut_match_set_name_x  #209 (line in Coconut source)

                return (map)(_to_enum_like(x), count(fromEnum(x)))  #209 (line in Coconut source)



        if _coconut_match_check_6 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFrom[A]:', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




if TYPE_CHECKING:  #212 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def enumFromThen(x: _coconut_typevar_A_5, x2: _coconut_typevar_A_5) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #212 (line in Coconut source)
        """
    enumFromThen :: Enum a => a -> a -> [a]
    enumFromThen(x, x2) == [x, x2..]
    """  #212 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('0 x, x2')  #216 (line in Coconut source)
    def enumFromThen(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """
    enumFromThen :: Enum a => a -> a -> [a]
    enumFromThen(x, x2) == [x, x2..]
    """  #212 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #212 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_7:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if TYPE_CHECKING:  #218 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #218 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  #218 (line in Coconut source)
                x = _coconut_sentinel  #218 (line in Coconut source)
                x2 = _coconut_sentinel  #218 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #218 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #218 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  #218 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_42  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_7 = True  #218 (line in Coconut source)
            if _coconut_match_check_7:  #218 (line in Coconut source)
                x = _coconut_match_set_name_x  #218 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #218 (line in Coconut source)
                if _is_fractional(x) or _is_fractional(x2):  #218 (line in Coconut source)

                    return _coconut_tail_call_of(_fractional_enum_from_then)(_like_other(x, x2), x2)  #218 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    _coconut_match_check_7 = False  #218 (line in Coconut source)

        if not _coconut_match_check_7:  # type: ignore  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #219 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #219 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #219 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #219 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #219 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #219 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #219 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #219 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_43):  # type: ignore  #219 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_43  # type: ignore  #219 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_44  # type: ignore  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #219 (line in Coconut source)
                        _coconut_match_check_7 = True  # type: ignore  #219 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #219 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #219 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  # type: ignore  #219 (line in Coconut source)

                return count(x, x2 - x)  # type: ignore  #219 (line in Coconut source)

        if not _coconut_match_check_7:  # type: ignore  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #220 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #220 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #220 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #220 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #220 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #220 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #220 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_45  # type: ignore  #220 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_46  # type: ignore  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #220 (line in Coconut source)
                    _coconut_match_check_7 = True  # type: ignore  #220 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #220 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #220 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  # type: ignore  #220 (line in Coconut source)
                if _bounds(x) is not None:  # type: ignore  #220 (line in Coconut source)

                    return _coconut_tail_call_of(enumFromThenTo)(x, x2, toEnum(_bounds(x)[1] if fromEnum(x2) >= fromEnum(x) else _bounds(x)[0], type(x)))  # type: ignore  #220 (line in Coconut source)
                else:  # type: ignore  #220 (line in Coconut source)
                    _coconut_match_check_7 = False  # type: ignore  #220 (line in Coconut source)

        if not _coconut_match_check_7:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #223 (line in Coconut source)
            if TYPE_CHECKING:  #223 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #223 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #223 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  #223 (line in Coconut source)
                x = _coconut_sentinel  #223 (line in Coconut source)
                x2 = _coconut_sentinel  #223 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #223 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #223 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #223 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_48  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_7 = True  #223 (line in Coconut source)
            if _coconut_match_check_7:  #223 (line in Coconut source)
                x = _coconut_match_set_name_x  #223 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #223 (line in Coconut source)

                return (map)(_to_enum_like(x), count(fromEnum(x), fromEnum(x2) - fromEnum(x)))  #223 (line in Coconut source)



        if _coconut_match_check_7 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThen[A]:', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




@_coconut_tco  #226 (line in Coconut source)
def _like_other(x: T.Any, y: T.Any) -> T.Any:  #226 (line in Coconut source)
    """x as the type of y, if x is an int (in Haskell, they have the same type)."""  #227 (line in Coconut source)
    if (isinstance)(x, int):  #228 (line in Coconut source)
        return _coconut_tail_call_of(type(y))(x)  #228 (line in Coconut source)
    return x  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_like_other)  #226 (line in Coconut source)


if TYPE_CHECKING:  #231 (line in Coconut source)
    _coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    def enumFromTo(x: _coconut_typevar_A_6, y: _coconut_typevar_A_6) -> _coconut.typing.Iterable[_coconut_typevar_A_6]:  #231 (line in Coconut source)
        """
    enumFromTo :: Enum a => a -> a -> [a]
    enumFromTo(x, y) == [x..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #231 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #231 (line in Coconut source)
else:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #236 (line in Coconut source)
    def enumFromTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)
        """
    enumFromTo :: Enum a => a -> a -> [a]
    enumFromTo(x, y) == [x..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #231 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #231 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

        if TYPE_CHECKING:  #231 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #231 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #231 (line in Coconut source)
        if not _coconut_match_check_8:  #238 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #238 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #238 (line in Coconut source)
                x = _coconut_sentinel  #238 (line in Coconut source)
                y = _coconut_sentinel  #238 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #238 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #238 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #238 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_49  #238 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_50  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_8 = True  #238 (line in Coconut source)
            if _coconut_match_check_8:  #238 (line in Coconut source)
                x = _coconut_match_set_name_x  #238 (line in Coconut source)
                y = _coconut_match_set_name_y  #238 (line in Coconut source)
                if _is_fractional(x) or _is_fractional(y):  #238 (line in Coconut source)

                    start = (_like_other)(x, y)  #239 (line in Coconut source)
                    return (takewhile)(_coconut_complex_partial(_coconut.operator.le, {1: y + _Fraction(1, 2)}, 2, ()), _fractional_enum_from_then(start, start + 1))  # type: ignore  #240 (line in Coconut source)
                else:  #238 (line in Coconut source)
                    _coconut_match_check_8 = False  #238 (line in Coconut source)

        if not _coconut_match_check_8:  # type: ignore  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #241 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #241 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #241 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #241 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #241 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #241 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #241 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #241 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #241 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #241 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_51):  # type: ignore  #241 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_51  # type: ignore  #241 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_52  # type: ignore  #241 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #241 (line in Coconut source)
                        _coconut_match_check_8 = True  # type: ignore  #241 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #241 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #241 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #241 (line in Coconut source)

                return range(x, y + 1)  # type: ignore  #241 (line in Coconut source)

        if not _coconut_match_check_8:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #242 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #242 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #242 (line in Coconut source)
                x = _coconut_sentinel  #242 (line in Coconut source)
                y = _coconut_sentinel  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #242 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #242 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_53  #242 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_54  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_8 = True  #242 (line in Coconut source)
            if _coconut_match_check_8:  #242 (line in Coconut source)
                x = _coconut_match_set_name_x  #242 (line in Coconut source)
                y = _coconut_match_set_name_y  #242 (line in Coconut source)

                return _coconut_tail_call_of((_as_string_if_char))(x,  #245 (line in Coconut source)
                    (map)(_to_enum_like(x),  #244 (line in Coconut source)
                    range(fromEnum(x), fromEnum(y) + 1)))  #243 (line in Coconut source)



        if _coconut_match_check_8 is False:  #231 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromTo[A]:', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)




if TYPE_CHECKING:  #249 (line in Coconut source)
    _coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    def enumFromThenTo(x: _coconut_typevar_A_7, x2: _coconut_typevar_A_7, y: _coconut_typevar_A_7) -> _coconut.typing.Iterable[_coconut_typevar_A_7]:  #249 (line in Coconut source)
        """
    enumFromThenTo :: Enum a => a -> a -> a -> [a]
    enumFromThenTo(x, x2, y) == [x, x2..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #249 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params('0 x, x2, y')  #254 (line in Coconut source)
    def enumFromThenTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """
    enumFromThenTo :: Enum a => a -> a -> a -> [a]
    enumFromThenTo(x, x2, y) == [x, x2..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #249 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        if TYPE_CHECKING:  #249 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #249 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #249 (line in Coconut source)
        if not _coconut_match_check_9:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if TYPE_CHECKING:  #256 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #256 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  #256 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #256 (line in Coconut source)
                x = _coconut_sentinel  #256 (line in Coconut source)
                x2 = _coconut_sentinel  #256 (line in Coconut source)
                y = _coconut_sentinel  #256 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #256 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #256 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #256 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  #256 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_56  #256 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_57  #256 (line in Coconut source)
                if not _coconut_match_kwargs:  #256 (line in Coconut source)
                    _coconut_match_check_9 = True  #256 (line in Coconut source)
            if _coconut_match_check_9:  #256 (line in Coconut source)
                x = _coconut_match_set_name_x  #256 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #256 (line in Coconut source)
                y = _coconut_match_set_name_y  #256 (line in Coconut source)
                if _is_fractional(x) or _is_fractional(x2) or _is_fractional(y):  #256 (line in Coconut source)

                    mid = (x2 - x) / 2  # type: ignore  #257 (line in Coconut source)
                    cond = (_coconut_complex_partial(_coconut.operator.le, {1: y + mid}, 2, ())) if x2 >= x else (_coconut_complex_partial(_coconut.operator.ge, {1: y + mid}, 2, ()))  # type: ignore  #258 (line in Coconut source)
                    start = (_like_other)((_like_other)(x, x2), y)  #259 (line in Coconut source)
                    return (takewhile)(cond, _fractional_enum_from_then(start, (_like_other)(x2, start)))  #260 (line in Coconut source)
                else:  #256 (line in Coconut source)
                    _coconut_match_check_9 = False  #256 (line in Coconut source)

        if not _coconut_match_check_9:  # type: ignore  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #261 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #261 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #261 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #261 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #261 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #261 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #261 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #261 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #261 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  # type: ignore  #261 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #261 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #261 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  # type: ignore  #261 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_58):  # type: ignore  #261 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_58  # type: ignore  #261 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_59  # type: ignore  #261 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_60  # type: ignore  #261 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #261 (line in Coconut source)
                        _coconut_match_check_9 = True  # type: ignore  #261 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #261 (line in Coconut source)
                x = _coconut_match_set_name_x  # type: ignore  #261 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  # type: ignore  #261 (line in Coconut source)
                y = _coconut_match_set_name_y  # type: ignore  #261 (line in Coconut source)

                return _coconut_tail_call_of(_int_enum_from_then_to)(x, x2, y)  # type: ignore  #261 (line in Coconut source)

        if not _coconut_match_check_9:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if TYPE_CHECKING:  #262 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #262 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #262 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  #262 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #262 (line in Coconut source)
                x = _coconut_sentinel  #262 (line in Coconut source)
                x2 = _coconut_sentinel  #262 (line in Coconut source)
                y = _coconut_sentinel  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #262 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #262 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #262 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #262 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #262 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_62  #262 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_63  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_9 = True  #262 (line in Coconut source)
            if _coconut_match_check_9:  #262 (line in Coconut source)
                x = _coconut_match_set_name_x  #262 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #262 (line in Coconut source)
                y = _coconut_match_set_name_y  #262 (line in Coconut source)

                return _coconut_tail_call_of((_as_string_if_char))(x,  #265 (line in Coconut source)
                    (map)(_to_enum_like(x),  #264 (line in Coconut source)
                    _int_enum_from_then_to(fromEnum(x), fromEnum(x2), fromEnum(y))))  #263 (line in Coconut source)



        if _coconut_match_check_9 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThenTo[A]:', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




__all__ = [  #269 (line in Coconut source)
    "Enum",  #270 (line in Coconut source)
    "Bounded",  #271 (line in Coconut source)
    "INT_MIN_BOUND",  #272 (line in Coconut source)
    "INT_MAX_BOUND",  #273 (line in Coconut source)
    "minBound",  #274 (line in Coconut source)
    "maxBound",  #275 (line in Coconut source)
    "fromEnum",  #276 (line in Coconut source)
    "toEnum",  #277 (line in Coconut source)
    "succ",  #278 (line in Coconut source)
    "pred",  #279 (line in Coconut source)
    "enumFrom",  #280 (line in Coconut source)
    "enumFromThen",  #281 (line in Coconut source)
    "enumFromTo",  #282 (line in Coconut source)
    "enumFromThenTo"]  #283 (line in Coconut source)
