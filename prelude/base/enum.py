#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x13609d59

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../prelude-source/base/enum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Enum and Bounded type classes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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


class Enum(T.Protocol):  #11 (line in Coconut source)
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
    """  #24 (line in Coconut source)


class Bounded(T.Protocol):  #27 (line in Coconut source)
    """
    class Bounded a where
        minBound, maxBound :: a
    -- minBound and maxBound take either a type or a value of that type
    --  (e.g. minBound(Ordering) or minBound(eq)), since Python can't
    --  infer them from the type of their result; overridden by the
    --  __minBound__ and __maxBound__ static methods
    """  #35 (line in Coconut source)


def _type_of(x: T.Any) -> type:  #38 (line in Coconut source)
    return x if (isinstance)(x, type) else type(x)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #38 (line in Coconut source)


def _is_fractional(x: T.Any) -> bool:  #42 (line in Coconut source)
# (Data.Fixed's numbers are Rationals, but enumerate by their precision)
    return (issubclass)(_type_of(x), (float, _Fraction)) and not (defines)(x, "__fromEnum__")  #44 (line in Coconut source)


# Bounded:

#: the bounds of Haskell's (64-bit) Int, used as the bounds of int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_fractional)  #42 (line in Coconut source)


INT_MIN_BOUND: int = -2**63  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
INT_MAX_BOUND: int = 2**63 - 1  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)


def _is_subtype(x: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #54 (line in Coconut source)
    return (issubclass)(_type_of(x), classes)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #54 (line in Coconut source)


def _is_unit(x: T.Any) -> bool:  #58 (line in Coconut source)
    return x is None or x is type(None)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unit)  #58 (line in Coconut source)


def _tuple_value(x: T.Any) -> bool:  #62 (line in Coconut source)
    return type(x) is tuple  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple_value)  #62 (line in Coconut source)


if TYPE_CHECKING:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    def minBound(x: T.Any) -> T.Any:  #66 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #66 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #66 (line in Coconut source)
else:  #66 (line in Coconut source)
    @_coconut_tco  #66 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #71 (line in Coconut source)
    def minBound(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #66 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #66 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #66 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #66 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #66 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #66 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #66 (line in Coconut source)
        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                x = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__minBound__")):  #73 (line in Coconut source)
                _coconut_match_check_0 = False  #73 (line in Coconut source)

            if _coconut_match_check_0:  #73 (line in Coconut source)

                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        assert (defines)(x, "__minBound__")  #73 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__minBound__"))()  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                x = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #74 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #74 (line in Coconut source)
                    x = _coconut_match_set_name_x  #74 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(x, bool)):  #74 (line in Coconut source)
                _coconut_match_check_0 = False  #74 (line in Coconut source)

            if _coconut_match_check_0:  #74 (line in Coconut source)

                    if TYPE_CHECKING:  #74 (line in Coconut source)
                        assert _is_subtype(x, bool)  #74 (line in Coconut source)
                    return False  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                x = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(x, int)):  #75 (line in Coconut source)
                _coconut_match_check_0 = False  #75 (line in Coconut source)

            if _coconut_match_check_0:  #75 (line in Coconut source)

                    if TYPE_CHECKING:  #75 (line in Coconut source)
                        assert _is_subtype(x, int)  #75 (line in Coconut source)
                    return INT_MIN_BOUND  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                x = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #76 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #76 (line in Coconut source)
                if not _coconut_match_kwargs:  #76 (line in Coconut source)
                    _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #76 (line in Coconut source)
                    x = _coconut_match_set_name_x  #76 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(x, str)):  #76 (line in Coconut source)
                _coconut_match_check_0 = False  #76 (line in Coconut source)

            if _coconut_match_check_0:  #76 (line in Coconut source)

                    if TYPE_CHECKING:  #76 (line in Coconut source)
                        assert _is_subtype(x, str)  #76 (line in Coconut source)
                    return "\x00"  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                x = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                if (_is_unit)(_coconut_match_temp_4):  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)

            if _coconut_match_check_0:  #77 (line in Coconut source)

                    return None  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #78 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                x = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #78 (line in Coconut source)
                if (_tuple_value)(_coconut_match_temp_5):  #78 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #78 (line in Coconut source)
                    if not _coconut_match_kwargs:  #78 (line in Coconut source)
                        _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)

            if _coconut_match_check_0:  #78 (line in Coconut source)

                    return tuple((minBound(y) for y in x))  #78 (line in Coconut source)

        if not _coconut_match_check_0:  #79 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #79 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #79 (line in Coconut source)
                x = _coconut_sentinel  #79 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #79 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #79 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #79 (line in Coconut source)
                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                    _coconut_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_match_check_0:  #79 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #79 (line in Coconut source)
                    x = _coconut_match_set_name_x  #79 (line in Coconut source)

            if _coconut_match_check_0:  #79 (line in Coconut source)

                    raise TypeError("no Bounded instance for " + repr(_type_of(x)))  #80 (line in Coconut source)



        if _coconut_match_check_0 is False:  #66 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def minBound:', _coconut_match_args)  #66 (line in Coconut source)




if TYPE_CHECKING:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    def maxBound(x: T.Any) -> T.Any:  #83 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #83 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #83 (line in Coconut source)
else:  #83 (line in Coconut source)
    @_coconut_tco  #83 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'T.Any'})  #88 (line in Coconut source)
    def maxBound(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #83 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #83 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #83 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #83 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #83 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #83 (line in Coconut source)
        if TYPE_CHECKING:  #83 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #83 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #83 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #83 (line in Coconut source)
        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                x = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(x, "__maxBound__")):  #90 (line in Coconut source)
                _coconut_match_check_1 = False  #90 (line in Coconut source)

            if _coconut_match_check_1:  #90 (line in Coconut source)

                    if TYPE_CHECKING:  #90 (line in Coconut source)
                        assert (defines)(x, "__maxBound__")  #90 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__maxBound__"))()  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                x = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #91 (line in Coconut source)
                    x = _coconut_match_set_name_x  #91 (line in Coconut source)
            if _coconut_match_check_1 and not (_is_subtype(x, bool)):  #91 (line in Coconut source)
                _coconut_match_check_1 = False  #91 (line in Coconut source)

            if _coconut_match_check_1:  #91 (line in Coconut source)

                    if TYPE_CHECKING:  #91 (line in Coconut source)
                        assert _is_subtype(x, bool)  #91 (line in Coconut source)
                    return True  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                x = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #92 (line in Coconut source)
                    x = _coconut_match_set_name_x  #92 (line in Coconut source)
            if _coconut_match_check_1 and not (_is_subtype(x, int)):  #92 (line in Coconut source)
                _coconut_match_check_1 = False  #92 (line in Coconut source)

            if _coconut_match_check_1:  #92 (line in Coconut source)

                    if TYPE_CHECKING:  #92 (line in Coconut source)
                        assert _is_subtype(x, int)  #92 (line in Coconut source)
                    return INT_MAX_BOUND  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                x = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #93 (line in Coconut source)
                if not _coconut_match_kwargs:  #93 (line in Coconut source)
                    _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #93 (line in Coconut source)
                    x = _coconut_match_set_name_x  #93 (line in Coconut source)
            if _coconut_match_check_1 and not (_is_subtype(x, str)):  #93 (line in Coconut source)
                _coconut_match_check_1 = False  #93 (line in Coconut source)

            if _coconut_match_check_1:  #93 (line in Coconut source)

                    if TYPE_CHECKING:  #93 (line in Coconut source)
                        assert _is_subtype(x, str)  #93 (line in Coconut source)
                    return "\U0010ffff"  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                x = _coconut_sentinel  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                if (_is_unit)(_coconut_match_temp_11):  #94 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)

            if _coconut_match_check_1:  #94 (line in Coconut source)

                    return None  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #95 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                x = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                if (_tuple_value)(_coconut_match_temp_12):  #95 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #95 (line in Coconut source)
                    if not _coconut_match_kwargs:  #95 (line in Coconut source)
                        _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)

            if _coconut_match_check_1:  #95 (line in Coconut source)

                    return tuple((maxBound(y) for y in x))  #95 (line in Coconut source)

        if not _coconut_match_check_1:  #96 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #96 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
                x = _coconut_sentinel  #96 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #96 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #96 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_1 = True  #96 (line in Coconut source)
            if _coconut_match_check_1:  #96 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #96 (line in Coconut source)
                    x = _coconut_match_set_name_x  #96 (line in Coconut source)

            if _coconut_match_check_1:  #96 (line in Coconut source)

                    raise TypeError("no Bounded instance for " + repr(_type_of(x)))  #97 (line in Coconut source)


# Enum:



        if _coconut_match_check_1 is False:  #83 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maxBound:', _coconut_match_args)  #83 (line in Coconut source)




if TYPE_CHECKING:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def fromEnum(x: T.Any) -> int:  #103 (line in Coconut source)
        """
    fromEnum :: Enum a => a -> Int
    -- overridden by the __fromEnum__ method
    """  #103 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #103 (line in Coconut source)
else:  #103 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'int'})  #107 (line in Coconut source)
    def fromEnum(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #103 (line in Coconut source)
        """
    fromEnum :: Enum a => a -> Int
    -- overridden by the __fromEnum__ method
    """  #103 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #103 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #103 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #103 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #103 (line in Coconut source)
        if TYPE_CHECKING:  #103 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #103 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #103 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #103 (line in Coconut source)
        if not _coconut_match_check_2:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                x = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #109 (line in Coconut source)
                if not _coconut_match_kwargs:  #109 (line in Coconut source)
                    _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                    x = _coconut_match_set_name_x  #109 (line in Coconut source)
            if _coconut_match_check_2 and not ((defines)(x, "__fromEnum__")):  #109 (line in Coconut source)
                _coconut_match_check_2 = False  #109 (line in Coconut source)

            if _coconut_match_check_2:  #109 (line in Coconut source)

                    if TYPE_CHECKING:  #109 (line in Coconut source)
                        assert (defines)(x, "__fromEnum__")  #109 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__fromEnum__"))()  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                x = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, str):  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #110 (line in Coconut source)
                    if not _coconut_match_kwargs:  #110 (line in Coconut source)
                        _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)

            if _coconut_match_check_2:  #110 (line in Coconut source)

                    return ord(x)  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                x = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)
            if _coconut_match_check_2 and not (x is None or x == ()):  #111 (line in Coconut source)
                _coconut_match_check_2 = False  #111 (line in Coconut source)

            if _coconut_match_check_2:  #111 (line in Coconut source)

                    if TYPE_CHECKING:  #111 (line in Coconut source)
                        assert x is None or x == ()  #111 (line in Coconut source)
                    return 0  #111 (line in Coconut source)

        if not _coconut_match_check_2:  #112 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #112 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #112 (line in Coconut source)
            if TYPE_CHECKING:  #112 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #112 (line in Coconut source)
                x = _coconut_sentinel  #112 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #112 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #112 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #112 (line in Coconut source)
                if not _coconut_match_kwargs:  #112 (line in Coconut source)
                    _coconut_match_check_2 = True  #112 (line in Coconut source)
            if _coconut_match_check_2:  #112 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #112 (line in Coconut source)
                    x = _coconut_match_set_name_x  #112 (line in Coconut source)

            if _coconut_match_check_2:  #112 (line in Coconut source)

                    return int(x)  #112 (line in Coconut source)



        if _coconut_match_check_2 is False:  #103 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromEnum:', _coconut_match_args)  #103 (line in Coconut source)




if TYPE_CHECKING:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    def toEnum(n: int, typ: T.Any=...) -> T.Any:  #115 (line in Coconut source)
        """
    toEnum :: Enum a => Int -> a
    -- toEnum(n, T) converts n to the type T, which defaults to int
    --  (e.g. toEnum(1, Ordering) == eq); overridden by the __toEnum__
    --  static method
    """  #115 (line in Coconut source)

        ...  #115 (line in Coconut source)
else:  #115 (line in Coconut source)
    @_coconut_tco  #115 (line in Coconut source)
    @_coconut_match_params('0 n, typ=...', {"n": 'int', "typ": 'T.Any', "return": 'T.Any'})  #121 (line in Coconut source)
    def toEnum(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #115 (line in Coconut source)
        """
    toEnum :: Enum a => Int -> a
    -- toEnum(n, T) converts n to the type T, which defaults to int
    --  (e.g. toEnum(1, Ordering) == eq); overridden by the __toEnum__
    --  static method
    """  #115 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #115 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #115 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #115 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #115 (line in Coconut source)
        if TYPE_CHECKING:  #115 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #115 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #115 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #115 (line in Coconut source)
        if not _coconut_match_check_3:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #123 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                n = _coconut_sentinel  #123 (line in Coconut source)
                typ = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #123 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_18  #123 (line in Coconut source)
                if _coconut_match_temp_19 is _coconut_sentinel:  #123 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut.globals().copy()  #123 (line in Coconut source)
                    _coconut_match_temp_20.update(_coconut.locals())  #123 (line in Coconut source)
                    if not TYPE_CHECKING:  #123 (line in Coconut source)
                        try:  #123 (line in Coconut source)
                            _coconut_match_temp_20["int"] = int  #123 (line in Coconut source)
                        except _coconut.NameError:  #123 (line in Coconut source)
                            pass  #123 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #123 (line in Coconut source)
                        _coconut_match_temp_20["n"] = _coconut_match_set_name_n  #123 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_19 = int', _coconut_match_temp_20)  #123 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_20["_coconut_match_temp_19"]  #123 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_19  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_3 = True  #123 (line in Coconut source)
            if _coconut_match_check_3:  #123 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #123 (line in Coconut source)
                    n = _coconut_match_set_name_n  #123 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #123 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #123 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(typ, "__toEnum__")):  #123 (line in Coconut source)
                _coconut_match_check_3 = False  #123 (line in Coconut source)

            if _coconut_match_check_3:  #123 (line in Coconut source)

                    if TYPE_CHECKING:  #123 (line in Coconut source)
                        assert (defines)(typ, "__toEnum__")  #123 (line in Coconut source)
                    return _coconut_tail_call_of(method(typ, "__toEnum__"))(n)  #123 (line in Coconut source)

        if not _coconut_match_check_3:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #124 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                n = _coconut_sentinel  #124 (line in Coconut source)
                typ = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #124 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_21  #124 (line in Coconut source)
                if _coconut_match_temp_22 is _coconut_sentinel:  #124 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut.globals().copy()  #124 (line in Coconut source)
                    _coconut_match_temp_23.update(_coconut.locals())  #124 (line in Coconut source)
                    if not TYPE_CHECKING:  #124 (line in Coconut source)
                        try:  #124 (line in Coconut source)
                            _coconut_match_temp_23["int"] = int  #124 (line in Coconut source)
                        except _coconut.NameError:  #124 (line in Coconut source)
                            pass  #124 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #124 (line in Coconut source)
                        _coconut_match_temp_23["n"] = _coconut_match_set_name_n  #124 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_22 = int', _coconut_match_temp_23)  #124 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_23["_coconut_match_temp_22"]  #124 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_22  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #124 (line in Coconut source)
                    n = _coconut_match_set_name_n  #124 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #124 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #124 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(typ, bool) and n in (0, 1)):  #124 (line in Coconut source)
                _coconut_match_check_3 = False  #124 (line in Coconut source)

            if _coconut_match_check_3:  #124 (line in Coconut source)

                    if TYPE_CHECKING:  #124 (line in Coconut source)
                        assert _is_subtype(typ, bool) and n in (0, 1)  #124 (line in Coconut source)
                    return bool(n)  #124 (line in Coconut source)

        if not _coconut_match_check_3:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #125 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                n = _coconut_sentinel  #125 (line in Coconut source)
                typ = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #125 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #125 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_24  #125 (line in Coconut source)
                if _coconut_match_temp_25 is _coconut_sentinel:  #125 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut.globals().copy()  #125 (line in Coconut source)
                    _coconut_match_temp_26.update(_coconut.locals())  #125 (line in Coconut source)
                    if not TYPE_CHECKING:  #125 (line in Coconut source)
                        try:  #125 (line in Coconut source)
                            _coconut_match_temp_26["int"] = int  #125 (line in Coconut source)
                        except _coconut.NameError:  #125 (line in Coconut source)
                            pass  #125 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #125 (line in Coconut source)
                        _coconut_match_temp_26["n"] = _coconut_match_set_name_n  #125 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_25 = int', _coconut_match_temp_26)  #125 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_26["_coconut_match_temp_25"]  #125 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_25  #125 (line in Coconut source)
                if not _coconut_match_kwargs:  #125 (line in Coconut source)
                    _coconut_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_match_check_3:  #125 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #125 (line in Coconut source)
                    n = _coconut_match_set_name_n  #125 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #125 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #125 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(typ, str)):  #125 (line in Coconut source)
                _coconut_match_check_3 = False  #125 (line in Coconut source)

            if _coconut_match_check_3:  #125 (line in Coconut source)

                    if TYPE_CHECKING:  #125 (line in Coconut source)
                        assert _is_subtype(typ, str)  #125 (line in Coconut source)
                    return chr(n)  #125 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                typ = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #126 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #126 (line in Coconut source)
                    if _coconut_match_temp_27 is _coconut_sentinel:  #126 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut.globals().copy()  #126 (line in Coconut source)
                        _coconut_match_temp_28.update(_coconut.locals())  #126 (line in Coconut source)
                        if not TYPE_CHECKING:  #126 (line in Coconut source)
                            try:  #126 (line in Coconut source)
                                _coconut_match_temp_28["int"] = int  #126 (line in Coconut source)
                            except _coconut.NameError:  #126 (line in Coconut source)
                                pass  #126 (line in Coconut source)

                        _coconut_exec('_coconut_match_temp_27 = int', _coconut_match_temp_28)  #126 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_28["_coconut_match_temp_27"]  #126 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_27  #126 (line in Coconut source)
                    if not _coconut_match_kwargs:  #126 (line in Coconut source)
                        _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #126 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #126 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_unit(typ)):  #126 (line in Coconut source)
                _coconut_match_check_3 = False  #126 (line in Coconut source)

            if _coconut_match_check_3:  #126 (line in Coconut source)

                    if TYPE_CHECKING:  #126 (line in Coconut source)
                        assert _is_unit(typ)  #126 (line in Coconut source)
                    return None  #126 (line in Coconut source)

        if not _coconut_match_check_3:  #127 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #127 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #127 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #127 (line in Coconut source)
            if TYPE_CHECKING:  #127 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #127 (line in Coconut source)
                n = _coconut_sentinel  #127 (line in Coconut source)
                typ = _coconut_sentinel  #127 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #127 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #127 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #127 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_29  #127 (line in Coconut source)
                if _coconut_match_temp_30 is _coconut_sentinel:  #127 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut.globals().copy()  #127 (line in Coconut source)
                    _coconut_match_temp_31.update(_coconut.locals())  #127 (line in Coconut source)
                    if not TYPE_CHECKING:  #127 (line in Coconut source)
                        try:  #127 (line in Coconut source)
                            _coconut_match_temp_31["int"] = int  #127 (line in Coconut source)
                        except _coconut.NameError:  #127 (line in Coconut source)
                            pass  #127 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #127 (line in Coconut source)
                        _coconut_match_temp_31["n"] = _coconut_match_set_name_n  #127 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_30 = int', _coconut_match_temp_31)  #127 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_31["_coconut_match_temp_30"]  #127 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_30  #127 (line in Coconut source)
                if not _coconut_match_kwargs:  #127 (line in Coconut source)
                    _coconut_match_check_3 = True  #127 (line in Coconut source)
            if _coconut_match_check_3:  #127 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #127 (line in Coconut source)
                    n = _coconut_match_set_name_n  #127 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #127 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #127 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(typ, bool) or _is_unit(typ)):  #127 (line in Coconut source)
                _coconut_match_check_3 = False  #127 (line in Coconut source)

            if _coconut_match_check_3:  #127 (line in Coconut source)

                    if TYPE_CHECKING:  #127 (line in Coconut source)
                        assert _is_subtype(typ, bool) or _is_unit(typ)  #127 (line in Coconut source)
                    raise ValueError("toEnum: bad argument " + repr(n) + " for " + ("Bool" if _is_subtype(typ, bool) else "()"))  #128 (line in Coconut source)

        if not _coconut_match_check_3:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #129 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #129 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                n = _coconut_sentinel  #129 (line in Coconut source)
                typ = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #129 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #129 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_32  #129 (line in Coconut source)
                if _coconut_match_temp_33 is _coconut_sentinel:  #129 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.globals().copy()  #129 (line in Coconut source)
                    _coconut_match_temp_34.update(_coconut.locals())  #129 (line in Coconut source)
                    if not TYPE_CHECKING:  #129 (line in Coconut source)
                        try:  #129 (line in Coconut source)
                            _coconut_match_temp_34["int"] = int  #129 (line in Coconut source)
                        except _coconut.NameError:  #129 (line in Coconut source)
                            pass  #129 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #129 (line in Coconut source)
                        _coconut_match_temp_34["n"] = _coconut_match_set_name_n  #129 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_33 = int', _coconut_match_temp_34)  #129 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_34["_coconut_match_temp_33"]  #129 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_33  #129 (line in Coconut source)
                if not _coconut_match_kwargs:  #129 (line in Coconut source)
                    _coconut_match_check_3 = True  #129 (line in Coconut source)
            if _coconut_match_check_3:  #129 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #129 (line in Coconut source)
                    n = _coconut_match_set_name_n  #129 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #129 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #129 (line in Coconut source)

            if _coconut_match_check_3:  #129 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(typ))(n)  #129 (line in Coconut source)



        if _coconut_match_check_3 is False:  #115 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toEnum:', _coconut_match_args)  #115 (line in Coconut source)




@_coconut_tco  #132 (line in Coconut source)
def _is_enum(x: T.Any) -> bool:  #132 (line in Coconut source)
    """Whether x (a value or a type) is an Enum through __toEnum__, as derived ones are."""  #133 (line in Coconut source)
    return _coconut_tail_call_of((defines))(x, "__toEnum__")  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enum)  #132 (line in Coconut source)


def _is_bounded_enum(x: T.Any) -> bool:  #137 (line in Coconut source)
    return _is_enum(x) and (defines)(x, "__minBound__")  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_bounded_enum)  #137 (line in Coconut source)


def _bounds(x: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #141 (line in Coconut source)
    """The fromEnum of the bounds of a bounded, non-numeric Enum (one that isn't Bounded, like Data.Time's Day, has none)."""  #142 (line in Coconut source)
    return (fromEnum(minBound(x)), fromEnum(maxBound(x))) if _is_bounded_enum(x) or (isinstance)(x, (bool, str)) else None  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #141 (line in Coconut source)


def _to_enum_like(x: T.Any) -> _coconut.typing.Callable[[int], T.Any]:  #146 (line in Coconut source)
    """toEnum for the type of x."""  #147 (line in Coconut source)
    return _coconut_complex_partial(toEnum, {1: type(x)}, 2, ())  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_enum_like)  #146 (line in Coconut source)


def _is_number(x: T.Any) -> bool:  #151 (line in Coconut source)
    return (isinstance)(x, (int, float, _Fraction)) and not (isinstance)(x, bool) and not (defines)(x, "__fromEnum__")  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #151 (line in Coconut source)


if TYPE_CHECKING:  #155 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    def succ(x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #155 (line in Coconut source)
        """
    succ :: Enum a => a -> a
    """  #155 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #155 (line in Coconut source)
else:  #155 (line in Coconut source)
    @_coconut_tco  #155 (line in Coconut source)
    @_coconut_match_params('0 x')  #158 (line in Coconut source)
    def succ(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #155 (line in Coconut source)
        """
    succ :: Enum a => a -> a
    """  #155 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #155 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #155 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #155 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #155 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #155 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #155 (line in Coconut source)
        if not _coconut_match_check_4:  # type: ignore  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #160 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #160 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #160 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #160 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  # type: ignore  #160 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #160 (line in Coconut source)
                    _coconut_match_check_4 = True  # type: ignore  #160 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #160 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #160 (line in Coconut source)
            if _coconut_match_check_4 and not ((defines)(x, "__succ__")):  # type: ignore  #160 (line in Coconut source)
                _coconut_match_check_4 = False  # type: ignore  #160 (line in Coconut source)

            if _coconut_match_check_4:  # type: ignore  #160 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #160 (line in Coconut source)
                        assert (defines)(x, "__succ__")  # type: ignore  #160 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__succ__"))()  # type: ignore  #160 (line in Coconut source)

        if not _coconut_match_check_4:  # type: ignore  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #161 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #161 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #161 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #161 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #161 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_36):  # type: ignore  #161 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  # type: ignore  #161 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #161 (line in Coconut source)
                        _coconut_match_check_4 = True  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #161 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #161 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #161 (line in Coconut source)

            if _coconut_match_check_4:  # type: ignore  #161 (line in Coconut source)

                    return x + 1  # type: ignore  #161 (line in Coconut source)

        if not _coconut_match_check_4:  # type: ignore  #162 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #162 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #162 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #162 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #162 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #162 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #162 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  # type: ignore  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #162 (line in Coconut source)
                    _coconut_match_check_4 = True  # type: ignore  #162 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #162 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #162 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #162 (line in Coconut source)
            if _coconut_match_check_4 and not (_bounds(x) is not None and fromEnum(x) >= _bounds(x)[1]):  # type: ignore  #162 (line in Coconut source)
                _coconut_match_check_4 = False  # type: ignore  #162 (line in Coconut source)

            if _coconut_match_check_4:  # type: ignore  #162 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #162 (line in Coconut source)
                        assert _bounds(x) is not None and fromEnum(x) >= _bounds(x)[1]  # type: ignore  #162 (line in Coconut source)
                    raise ValueError("succ: bad argument " + repr(x))  #163 (line in Coconut source)

        if not _coconut_match_check_4:  #164 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #164 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #164 (line in Coconut source)
            if TYPE_CHECKING:  #164 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #164 (line in Coconut source)
                x = _coconut_sentinel  #164 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #164 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #164 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #164 (line in Coconut source)
                if not _coconut_match_kwargs:  #164 (line in Coconut source)
                    _coconut_match_check_4 = True  #164 (line in Coconut source)
            if _coconut_match_check_4:  #164 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #164 (line in Coconut source)
                    x = _coconut_match_set_name_x  #164 (line in Coconut source)

            if _coconut_match_check_4:  #164 (line in Coconut source)

                    return _coconut_tail_call_of(_to_enum_like(x))(fromEnum(x) + 1)  #164 (line in Coconut source)



        if _coconut_match_check_4 is False:  #155 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def succ[A]:', _coconut_match_args)  #155 (line in Coconut source)




if TYPE_CHECKING:  #167 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    def pred(x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #167 (line in Coconut source)
        """
    pred :: Enum a => a -> a
    """  #167 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #167 (line in Coconut source)
else:  #167 (line in Coconut source)
    @_coconut_tco  #167 (line in Coconut source)
    @_coconut_match_params('0 x')  #170 (line in Coconut source)
    def pred(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #167 (line in Coconut source)
        """
    pred :: Enum a => a -> a
    """  #167 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #167 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #167 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #167 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #167 (line in Coconut source)
        if TYPE_CHECKING:  #167 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #167 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #167 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #167 (line in Coconut source)
        if not _coconut_match_check_5:  # type: ignore  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #172 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #172 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #172 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #172 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #172 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #172 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  # type: ignore  #172 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #172 (line in Coconut source)
                    _coconut_match_check_5 = True  # type: ignore  #172 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #172 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #172 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #172 (line in Coconut source)
            if _coconut_match_check_5 and not ((defines)(x, "__pred__")):  # type: ignore  #172 (line in Coconut source)
                _coconut_match_check_5 = False  # type: ignore  #172 (line in Coconut source)

            if _coconut_match_check_5:  # type: ignore  #172 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #172 (line in Coconut source)
                        assert (defines)(x, "__pred__")  # type: ignore  #172 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__pred__"))()  # type: ignore  #172 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #173 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #173 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #173 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #173 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #173 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #173 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_40):  # type: ignore  #173 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40  # type: ignore  #173 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #173 (line in Coconut source)
                        _coconut_match_check_5 = True  # type: ignore  #173 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #173 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #173 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #173 (line in Coconut source)

            if _coconut_match_check_5:  # type: ignore  #173 (line in Coconut source)

                    return x - 1  # type: ignore  #173 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #174 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #174 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #174 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #174 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #174 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #174 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #174 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #174 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  # type: ignore  #174 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #174 (line in Coconut source)
                    _coconut_match_check_5 = True  # type: ignore  #174 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #174 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #174 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #174 (line in Coconut source)
            if _coconut_match_check_5 and not (_bounds(x) is not None and fromEnum(x) <= _bounds(x)[0]):  # type: ignore  #174 (line in Coconut source)
                _coconut_match_check_5 = False  # type: ignore  #174 (line in Coconut source)

            if _coconut_match_check_5:  # type: ignore  #174 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #174 (line in Coconut source)
                        assert _bounds(x) is not None and fromEnum(x) <= _bounds(x)[0]  # type: ignore  #174 (line in Coconut source)
                    raise ValueError("pred: bad argument " + repr(x))  #175 (line in Coconut source)

        if not _coconut_match_check_5:  #176 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #176 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #176 (line in Coconut source)
                x = _coconut_sentinel  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #176 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_5 = True  #176 (line in Coconut source)
            if _coconut_match_check_5:  #176 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #176 (line in Coconut source)
                    x = _coconut_match_set_name_x  #176 (line in Coconut source)

            if _coconut_match_check_5:  #176 (line in Coconut source)

                    return _coconut_tail_call_of(_to_enum_like(x))(fromEnum(x) - 1)  #176 (line in Coconut source)



        if _coconut_match_check_5 is False:  #167 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pred[A]:', _coconut_match_args)  #167 (line in Coconut source)




def _as_string_if_char(x: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #179 (line in Coconut source)
    """Enumerations of Chars are Strings."""  #180 (line in Coconut source)
    return "".join(xs) if (isinstance)(x, str) else xs  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_string_if_char)  #179 (line in Coconut source)


def _int_enum_from_then_to(n: int, n2: int, m: int) -> _coconut.typing.Iterable[int]:  #184 (line in Coconut source)
    _coconut_where_step_0 = n2 - n  #189 (line in Coconut source)


    return ((iterate(ident, n) if n <= m else ()) if _coconut_where_step_0 == 0 else range(n, m + 1, _coconut_where_step_0) if _coconut_where_step_0 > 0 else range(n, m - 1, _coconut_where_step_0))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_enum_from_then_to)  #184 (line in Coconut source)


def _fractional_enum_from_then(n: T.Any, n2: T.Any) -> _coconut.typing.Iterable[T.Any]:  #192 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (n,), lambda: _fractional_enum_from_then(n2, n2 + n2 - n))))  # type: ignore  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fractional_enum_from_then)  #192 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    def enumFrom(x: _coconut_typevar_A_2) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #196 (line in Coconut source)
        """
    enumFrom :: Enum a => a -> [a]
    enumFrom(x) == [x..]
    """  #196 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    @_coconut_tco  #196 (line in Coconut source)
    @_coconut_match_params('0 x')  #200 (line in Coconut source)
    def enumFrom(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)
        """
    enumFrom :: Enum a => a -> [a]
    enumFrom(x) == [x..]
    """  #196 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #196 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #196 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #196 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_6:  # type: ignore  #202 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #202 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #202 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #202 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #202 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #202 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #202 (line in Coconut source)
                if (_is_fractional)(_coconut_match_temp_43):  # type: ignore  #202 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_43  # type: ignore  #202 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #202 (line in Coconut source)
                        _coconut_match_check_6 = True  # type: ignore  #202 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #202 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #202 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #202 (line in Coconut source)
# an Integer (since the fractional case came first)
            if _coconut_match_check_6:  # type: ignore  #202 (line in Coconut source)

                    return _coconut_tail_call_of(_fractional_enum_from_then)(x, x + 1)  # type: ignore  #202 (line in Coconut source)


        if not _coconut_match_check_6:  # type: ignore  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #204 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #204 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #204 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #204 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #204 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_44):  # type: ignore  #204 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  # type: ignore  #204 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #204 (line in Coconut source)
                        _coconut_match_check_6 = True  # type: ignore  #204 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #204 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #204 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #204 (line in Coconut source)

            if _coconut_match_check_6:  # type: ignore  #204 (line in Coconut source)

                    return count(x)  # type: ignore  #204 (line in Coconut source)

        if not _coconut_match_check_6:  # type: ignore  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #205 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #205 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #205 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #205 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_45  # type: ignore  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #205 (line in Coconut source)
                    _coconut_match_check_6 = True  # type: ignore  #205 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #205 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #205 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #205 (line in Coconut source)
            if _coconut_match_check_6 and not (_bounds(x) is not None):  # type: ignore  #205 (line in Coconut source)
                _coconut_match_check_6 = False  # type: ignore  #205 (line in Coconut source)

            if _coconut_match_check_6:  # type: ignore  #205 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #205 (line in Coconut source)
                        assert _bounds(x) is not None  # type: ignore  #205 (line in Coconut source)
                    return _coconut_tail_call_of(enumFromTo)(x, toEnum(_bounds(x)[1], type(x)))  # type: ignore  #205 (line in Coconut source)

        if not _coconut_match_check_6:  #206 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #206 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #206 (line in Coconut source)
                x = _coconut_sentinel  #206 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #206 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #206 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_46  #206 (line in Coconut source)
                if not _coconut_match_kwargs:  #206 (line in Coconut source)
                    _coconut_match_check_6 = True  #206 (line in Coconut source)
            if _coconut_match_check_6:  #206 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #206 (line in Coconut source)
                    x = _coconut_match_set_name_x  #206 (line in Coconut source)

            if _coconut_match_check_6:  #206 (line in Coconut source)

                    return (map)(_to_enum_like(x), count(fromEnum(x)))  #206 (line in Coconut source)



        if _coconut_match_check_6 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFrom[A]:', _coconut_match_args)  #196 (line in Coconut source)




if TYPE_CHECKING:  #209 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    def enumFromThen(x: _coconut_typevar_A_3, x2: _coconut_typevar_A_3) -> _coconut.typing.Iterable[_coconut_typevar_A_3]:  #209 (line in Coconut source)
        """
    enumFromThen :: Enum a => a -> a -> [a]
    enumFromThen(x, x2) == [x, x2..]
    """  #209 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    @_coconut_tco  #209 (line in Coconut source)
    @_coconut_match_params('0 x, x2')  #213 (line in Coconut source)
    def enumFromThen(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #209 (line in Coconut source)
        """
    enumFromThen :: Enum a => a -> a -> [a]
    enumFromThen(x, x2) == [x, x2..]
    """  #209 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #209 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #209 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #209 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #209 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #209 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #209 (line in Coconut source)
        if not _coconut_match_check_7:  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #215 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #215 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                x = _coconut_sentinel  #215 (line in Coconut source)
                x2 = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  #215 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #215 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #215 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #215 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_48  #215 (line in Coconut source)
                if not _coconut_match_kwargs:  #215 (line in Coconut source)
                    _coconut_match_check_7 = True  #215 (line in Coconut source)
            if _coconut_match_check_7:  #215 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #215 (line in Coconut source)
                    x = _coconut_match_set_name_x  #215 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #215 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #215 (line in Coconut source)
            if _coconut_match_check_7 and not (_is_fractional(x) or _is_fractional(x2)):  #215 (line in Coconut source)
                _coconut_match_check_7 = False  #215 (line in Coconut source)

            if _coconut_match_check_7:  #215 (line in Coconut source)

                    if TYPE_CHECKING:  #215 (line in Coconut source)
                        assert _is_fractional(x) or _is_fractional(x2)  #215 (line in Coconut source)
                    return _coconut_tail_call_of(_fractional_enum_from_then)(x, x2)  #215 (line in Coconut source)

        if not _coconut_match_check_7:  # type: ignore  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #216 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #216 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #216 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #216 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #216 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #216 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #216 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #216 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #216 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_49):  # type: ignore  #216 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_49  # type: ignore  #216 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_50  # type: ignore  #216 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #216 (line in Coconut source)
                        _coconut_match_check_7 = True  # type: ignore  #216 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #216 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #216 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #216 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  # type: ignore  #216 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  # type: ignore  #216 (line in Coconut source)

            if _coconut_match_check_7:  # type: ignore  #216 (line in Coconut source)

                    return count(x, x2 - x)  # type: ignore  #216 (line in Coconut source)

        if not _coconut_match_check_7:  # type: ignore  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #217 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #217 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #217 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #217 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #217 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #217 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #217 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #217 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #217 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_51  # type: ignore  #217 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_52  # type: ignore  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #217 (line in Coconut source)
                    _coconut_match_check_7 = True  # type: ignore  #217 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #217 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #217 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #217 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  # type: ignore  #217 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  # type: ignore  #217 (line in Coconut source)
            if _coconut_match_check_7 and not (_bounds(x) is not None):  # type: ignore  #217 (line in Coconut source)
                _coconut_match_check_7 = False  # type: ignore  #217 (line in Coconut source)

            if _coconut_match_check_7:  # type: ignore  #217 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #217 (line in Coconut source)
                        assert _bounds(x) is not None  # type: ignore  #217 (line in Coconut source)
                    return _coconut_tail_call_of(enumFromThenTo)(x, x2, toEnum(_bounds(x)[1] if fromEnum(x2) >= fromEnum(x) else _bounds(x)[0], type(x)))  # type: ignore  #217 (line in Coconut source)

        if not _coconut_match_check_7:  #220 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #220 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #220 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
                x = _coconut_sentinel  #220 (line in Coconut source)
                x2 = _coconut_sentinel  #220 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #220 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #220 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_53  #220 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_54  #220 (line in Coconut source)
                if not _coconut_match_kwargs:  #220 (line in Coconut source)
                    _coconut_match_check_7 = True  #220 (line in Coconut source)
            if _coconut_match_check_7:  #220 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #220 (line in Coconut source)
                    x = _coconut_match_set_name_x  #220 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #220 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #220 (line in Coconut source)

            if _coconut_match_check_7:  #220 (line in Coconut source)

                    return (map)(_to_enum_like(x), count(fromEnum(x), fromEnum(x2) - fromEnum(x)))  #220 (line in Coconut source)



        if _coconut_match_check_7 is False:  #209 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThen[A]:', _coconut_match_args)  #209 (line in Coconut source)




if TYPE_CHECKING:  #223 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    def enumFromTo(x: _coconut_typevar_A_4, y: _coconut_typevar_A_4) -> _coconut.typing.Iterable[_coconut_typevar_A_4]:  #223 (line in Coconut source)
        """
    enumFromTo :: Enum a => a -> a -> [a]
    enumFromTo(x, y) == [x..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #223 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #223 (line in Coconut source)
else:  #223 (line in Coconut source)
    @_coconut_tco  #223 (line in Coconut source)
    @_coconut_match_params('0 x, y')  #228 (line in Coconut source)
    def enumFromTo(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #223 (line in Coconut source)
        """
    enumFromTo :: Enum a => a -> a -> [a]
    enumFromTo(x, y) == [x..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #223 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #223 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #223 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #223 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #223 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #223 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #223 (line in Coconut source)
        if not _coconut_match_check_8:  # type: ignore  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #230 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #230 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #230 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #230 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #230 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #230 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #230 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #230 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  # type: ignore  #230 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_56  # type: ignore  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #230 (line in Coconut source)
                    _coconut_match_check_8 = True  # type: ignore  #230 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #230 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #230 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #230 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  # type: ignore  #230 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #230 (line in Coconut source)
            if _coconut_match_check_8 and not (_is_fractional(x) or _is_fractional(y)):  # type: ignore  #230 (line in Coconut source)
                _coconut_match_check_8 = False  # type: ignore  #230 (line in Coconut source)

            if _coconut_match_check_8:  # type: ignore  #230 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #230 (line in Coconut source)
                        assert _is_fractional(x) or _is_fractional(y)  # type: ignore  #230 (line in Coconut source)
                    return ((takewhile)(_coconut_complex_partial(_coconut.operator.le, {1: y + _Fraction(1, 2)}, 2, ()), _fractional_enum_from_then(x, x + 1)))  # type: ignore  #230 (line in Coconut source)

        if not _coconut_match_check_8:  # type: ignore  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #233 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #233 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #233 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #233 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #233 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #233 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #233 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #233 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #233 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #233 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_57):  # type: ignore  #233 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  # type: ignore  #233 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_58  # type: ignore  #233 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #233 (line in Coconut source)
                        _coconut_match_check_8 = True  # type: ignore  #233 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #233 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #233 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #233 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  # type: ignore  #233 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #233 (line in Coconut source)

            if _coconut_match_check_8:  # type: ignore  #233 (line in Coconut source)

                    return range(x, y + 1)  # type: ignore  #233 (line in Coconut source)

        if not _coconut_match_check_8:  #234 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #234 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #234 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #234 (line in Coconut source)
                x = _coconut_sentinel  #234 (line in Coconut source)
                y = _coconut_sentinel  #234 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #234 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #234 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #234 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_59  #234 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_60  #234 (line in Coconut source)
                if not _coconut_match_kwargs:  #234 (line in Coconut source)
                    _coconut_match_check_8 = True  #234 (line in Coconut source)
            if _coconut_match_check_8:  #234 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #234 (line in Coconut source)
                    x = _coconut_match_set_name_x  #234 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #234 (line in Coconut source)
                    y = _coconut_match_set_name_y  #234 (line in Coconut source)

            if _coconut_match_check_8:  #234 (line in Coconut source)

                    return _coconut_tail_call_of((_as_string_if_char))(x, (map)(_to_enum_like(x), range(fromEnum(x), fromEnum(y) + 1)))  #234 (line in Coconut source)



        if _coconut_match_check_8 is False:  #223 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromTo[A]:', _coconut_match_args)  #223 (line in Coconut source)




if TYPE_CHECKING:  #241 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    def enumFromThenTo(x: _coconut_typevar_A_5, x2: _coconut_typevar_A_5, y: _coconut_typevar_A_5) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #241 (line in Coconut source)
        """
    enumFromThenTo :: Enum a => a -> a -> a -> [a]
    enumFromThenTo(x, x2, y) == [x, x2..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #241 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_tco  #241 (line in Coconut source)
    @_coconut_match_params('0 x, x2, y')  #246 (line in Coconut source)
    def enumFromThenTo(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)
        """
    enumFromThenTo :: Enum a => a -> a -> a -> [a]
    enumFromThenTo(x, x2, y) == [x, x2..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #241 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #241 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #241 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #241 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #241 (line in Coconut source)
        if not _coconut_match_check_9:  #248 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #248 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #248 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                x = _coconut_sentinel  #248 (line in Coconut source)
                x2 = _coconut_sentinel  #248 (line in Coconut source)
                y = _coconut_sentinel  #248 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #248 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #248 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #248 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #248 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #248 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_62  #248 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_63  #248 (line in Coconut source)
                if not _coconut_match_kwargs:  #248 (line in Coconut source)
                    _coconut_match_check_9 = True  #248 (line in Coconut source)
            if _coconut_match_check_9:  #248 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #248 (line in Coconut source)
                    x = _coconut_match_set_name_x  #248 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #248 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #248 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #248 (line in Coconut source)
                    y = _coconut_match_set_name_y  #248 (line in Coconut source)
            if _coconut_match_check_9 and not (_is_fractional(x) or _is_fractional(x2) or _is_fractional(y)):  #248 (line in Coconut source)
                _coconut_match_check_9 = False  #248 (line in Coconut source)

            if _coconut_match_check_9:  #248 (line in Coconut source)

                    if TYPE_CHECKING:  #248 (line in Coconut source)
                        assert _is_fractional(x) or _is_fractional(x2) or _is_fractional(y)  #248 (line in Coconut source)
                    mid = (x2 - x) / 2  # type: ignore  #249 (line in Coconut source)
                    cond = (_coconut_complex_partial(_coconut.operator.le, {1: y + mid}, 2, ())) if x2 >= x else (_coconut_complex_partial(_coconut.operator.ge, {1: y + mid}, 2, ()))  # type: ignore  #250 (line in Coconut source)
                    return (takewhile)(cond, _fractional_enum_from_then(x, x2))  #251 (line in Coconut source)

        if not _coconut_match_check_9:  # type: ignore  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #252 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #252 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #252 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #252 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #252 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #252 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #252 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #252 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  # type: ignore  #252 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #252 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #252 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  # type: ignore  #252 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_64):  # type: ignore  #252 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_64  # type: ignore  #252 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_65  # type: ignore  #252 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_66  # type: ignore  #252 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #252 (line in Coconut source)
                        _coconut_match_check_9 = True  # type: ignore  #252 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #252 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #252 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #252 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  # type: ignore  #252 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  # type: ignore  #252 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  # type: ignore  #252 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #252 (line in Coconut source)

            if _coconut_match_check_9:  # type: ignore  #252 (line in Coconut source)

                    return _coconut_tail_call_of(_int_enum_from_then_to)(x, x2, y)  # type: ignore  #252 (line in Coconut source)

        if not _coconut_match_check_9:  #253 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #253 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #253 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #253 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #253 (line in Coconut source)
                x = _coconut_sentinel  #253 (line in Coconut source)
                x2 = _coconut_sentinel  #253 (line in Coconut source)
                y = _coconut_sentinel  #253 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #253 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #253 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #253 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #253 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_67  #253 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_68  #253 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_69  #253 (line in Coconut source)
                if not _coconut_match_kwargs:  #253 (line in Coconut source)
                    _coconut_match_check_9 = True  #253 (line in Coconut source)
            if _coconut_match_check_9:  #253 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #253 (line in Coconut source)
                    x = _coconut_match_set_name_x  #253 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #253 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #253 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #253 (line in Coconut source)
                    y = _coconut_match_set_name_y  #253 (line in Coconut source)

            if _coconut_match_check_9:  #253 (line in Coconut source)

                    return _coconut_tail_call_of((_as_string_if_char))(x, (map)(_to_enum_like(x), _int_enum_from_then_to(fromEnum(x), fromEnum(x2), fromEnum(y))))  #253 (line in Coconut source)



        if _coconut_match_check_9 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThenTo[A]:', _coconut_match_args)  #241 (line in Coconut source)




__all__ = ["Enum", "Bounded", "INT_MIN_BOUND", "INT_MAX_BOUND", "minBound", "maxBound", "fromEnum", "toEnum", "succ", "pred", "enumFrom", "enumFromThen", "enumFromTo", "enumFromThenTo"]  #260 (line in Coconut source)
