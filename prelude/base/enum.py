#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb2d9096

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../prelude-source/base/enum.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Enum and Bounded type classes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev10', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
    return (issubclass)(_type_of(x), (float, _Fraction))  #43 (line in Coconut source)


# Bounded:

#: the bounds of Haskell's (64-bit) Int, used as the bounds of int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_fractional)  #42 (line in Coconut source)


INT_MIN_BOUND: int = -2**63  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
INT_MAX_BOUND: int = 2**63 - 1  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)


def _is_subtype(x: T.Any, classes: _coconut.typing.Union[type, T.Tuple[type, ...]]) -> bool:  #53 (line in Coconut source)
    return (issubclass)(_type_of(x), classes)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_subtype)  #53 (line in Coconut source)


def _is_unit(x: T.Any) -> bool:  #57 (line in Coconut source)
    return x is None or x is type(None)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_unit)  #57 (line in Coconut source)


def _tuple_value(x: T.Any) -> bool:  #61 (line in Coconut source)
    return type(x) is tuple  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple_value)  #61 (line in Coconut source)


if TYPE_CHECKING:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    def minBound(x: T.Any) -> T.Any:  #65 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #65 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    @_coconut_tco  #65 (line in Coconut source)
    @_coconut_mark_as_match  #70 (line in Coconut source)
    def minBound(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #65 (line in Coconut source)
        """
    minBound :: Bounded a => a
    -- minBound(T) or minBound(x) gives the minimum value of the type T or of
    --  the type of x; overridden by the __minBound__ static method
    """  #65 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #65 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #65 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #65 (line in Coconut source)
        if TYPE_CHECKING:  #65 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #65 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #65 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #65 (line in Coconut source)
        if not _coconut_match_check_0:  #72 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #72 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                x = _coconut_sentinel  #72 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #72 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #72 (line in Coconut source)
                if not _coconut_match_kwargs:  #72 (line in Coconut source)
                    _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #72 (line in Coconut source)
                    x = _coconut_match_set_name_x  #72 (line in Coconut source)
            if _coconut_match_check_0 and not ((defines)(x, "__minBound__")):  #72 (line in Coconut source)
                _coconut_match_check_0 = False  #72 (line in Coconut source)

            if _coconut_match_check_0:  #72 (line in Coconut source)

                    if TYPE_CHECKING:  #72 (line in Coconut source)
                        assert (defines)(x, "__minBound__")  #72 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__minBound__"))()  #72 (line in Coconut source)

        if not _coconut_match_check_0:  #73 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #73 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #73 (line in Coconut source)
                x = _coconut_sentinel  #73 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #73 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #73 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1  #73 (line in Coconut source)
                if not _coconut_match_kwargs:  #73 (line in Coconut source)
                    _coconut_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_match_check_0:  #73 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #73 (line in Coconut source)
                    x = _coconut_match_set_name_x  #73 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(x, bool)):  #73 (line in Coconut source)
                _coconut_match_check_0 = False  #73 (line in Coconut source)

            if _coconut_match_check_0:  #73 (line in Coconut source)

                    if TYPE_CHECKING:  #73 (line in Coconut source)
                        assert _is_subtype(x, bool)  #73 (line in Coconut source)
                    return False  #73 (line in Coconut source)

        if not _coconut_match_check_0:  #74 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #74 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                x = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #74 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_match_check_0:  #74 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #74 (line in Coconut source)
                    x = _coconut_match_set_name_x  #74 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(x, int)):  #74 (line in Coconut source)
                _coconut_match_check_0 = False  #74 (line in Coconut source)

            if _coconut_match_check_0:  #74 (line in Coconut source)

                    if TYPE_CHECKING:  #74 (line in Coconut source)
                        assert _is_subtype(x, int)  #74 (line in Coconut source)
                    return INT_MIN_BOUND  #74 (line in Coconut source)

        if not _coconut_match_check_0:  #75 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #75 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #75 (line in Coconut source)
                x = _coconut_sentinel  #75 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #75 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #75 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #75 (line in Coconut source)
                if not _coconut_match_kwargs:  #75 (line in Coconut source)
                    _coconut_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_match_check_0:  #75 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #75 (line in Coconut source)
                    x = _coconut_match_set_name_x  #75 (line in Coconut source)
            if _coconut_match_check_0 and not (_is_subtype(x, str)):  #75 (line in Coconut source)
                _coconut_match_check_0 = False  #75 (line in Coconut source)

            if _coconut_match_check_0:  #75 (line in Coconut source)

                    if TYPE_CHECKING:  #75 (line in Coconut source)
                        assert _is_subtype(x, str)  #75 (line in Coconut source)
                    return "\x00"  #75 (line in Coconut source)

        if not _coconut_match_check_0:  #76 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #76 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #76 (line in Coconut source)
                x = _coconut_sentinel  #76 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #76 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #76 (line in Coconut source)
                if (_is_unit)(_coconut_match_temp_4):  #76 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4  #76 (line in Coconut source)
                    if not _coconut_match_kwargs:  #76 (line in Coconut source)
                        _coconut_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_match_check_0:  #76 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #76 (line in Coconut source)
                    x = _coconut_match_set_name_x  #76 (line in Coconut source)

            if _coconut_match_check_0:  #76 (line in Coconut source)

                    return None  #76 (line in Coconut source)

        if not _coconut_match_check_0:  #77 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #77 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #77 (line in Coconut source)
                x = _coconut_sentinel  #77 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #77 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #77 (line in Coconut source)
                if (_tuple_value)(_coconut_match_temp_5):  #77 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5  #77 (line in Coconut source)
                    if not _coconut_match_kwargs:  #77 (line in Coconut source)
                        _coconut_match_check_0 = True  #77 (line in Coconut source)
            if _coconut_match_check_0:  #77 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #77 (line in Coconut source)
                    x = _coconut_match_set_name_x  #77 (line in Coconut source)

            if _coconut_match_check_0:  #77 (line in Coconut source)

                    return tuple((minBound(y) for y in x))  #77 (line in Coconut source)

        if not _coconut_match_check_0:  #78 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #78 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #78 (line in Coconut source)
                x = _coconut_sentinel  #78 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #78 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #78 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_6  #78 (line in Coconut source)
                if not _coconut_match_kwargs:  #78 (line in Coconut source)
                    _coconut_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_match_check_0:  #78 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #78 (line in Coconut source)
                    x = _coconut_match_set_name_x  #78 (line in Coconut source)

            if _coconut_match_check_0:  #78 (line in Coconut source)

                    raise TypeError("no Bounded instance for " + repr(_type_of(x)))  #79 (line in Coconut source)



        if _coconut_match_check_0 is False:  #65 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def minBound:', _coconut_match_args)  #65 (line in Coconut source)




if TYPE_CHECKING:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def maxBound(x: T.Any) -> T.Any:  #82 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #82 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    @_coconut_mark_as_match  #87 (line in Coconut source)
    def maxBound(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #82 (line in Coconut source)
        """
    maxBound :: Bounded a => a
    -- maxBound(T) or maxBound(x) gives the maximum value of the type T or of
    --  the type of x; overridden by the __maxBound__ static method
    """  #82 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #82 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #82 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #82 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #82 (line in Coconut source)
        if TYPE_CHECKING:  #82 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #82 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #82 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #82 (line in Coconut source)
        if not _coconut_match_check_1:  #89 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #89 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                x = _coconut_sentinel  #89 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #89 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #89 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_7  #89 (line in Coconut source)
                if not _coconut_match_kwargs:  #89 (line in Coconut source)
                    _coconut_match_check_1 = True  #89 (line in Coconut source)
            if _coconut_match_check_1:  #89 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #89 (line in Coconut source)
                    x = _coconut_match_set_name_x  #89 (line in Coconut source)
            if _coconut_match_check_1 and not ((defines)(x, "__maxBound__")):  #89 (line in Coconut source)
                _coconut_match_check_1 = False  #89 (line in Coconut source)

            if _coconut_match_check_1:  #89 (line in Coconut source)

                    if TYPE_CHECKING:  #89 (line in Coconut source)
                        assert (defines)(x, "__maxBound__")  #89 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__maxBound__"))()  #89 (line in Coconut source)

        if not _coconut_match_check_1:  #90 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #90 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #90 (line in Coconut source)
            if TYPE_CHECKING:  #90 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #90 (line in Coconut source)
                x = _coconut_sentinel  #90 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #90 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #90 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_8  #90 (line in Coconut source)
                if not _coconut_match_kwargs:  #90 (line in Coconut source)
                    _coconut_match_check_1 = True  #90 (line in Coconut source)
            if _coconut_match_check_1:  #90 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #90 (line in Coconut source)
                    x = _coconut_match_set_name_x  #90 (line in Coconut source)
            if _coconut_match_check_1 and not (_is_subtype(x, bool)):  #90 (line in Coconut source)
                _coconut_match_check_1 = False  #90 (line in Coconut source)

            if _coconut_match_check_1:  #90 (line in Coconut source)

                    if TYPE_CHECKING:  #90 (line in Coconut source)
                        assert _is_subtype(x, bool)  #90 (line in Coconut source)
                    return True  #90 (line in Coconut source)

        if not _coconut_match_check_1:  #91 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #91 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #91 (line in Coconut source)
                x = _coconut_sentinel  #91 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #91 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #91 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_9  #91 (line in Coconut source)
                if not _coconut_match_kwargs:  #91 (line in Coconut source)
                    _coconut_match_check_1 = True  #91 (line in Coconut source)
            if _coconut_match_check_1:  #91 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #91 (line in Coconut source)
                    x = _coconut_match_set_name_x  #91 (line in Coconut source)
            if _coconut_match_check_1 and not (_is_subtype(x, int)):  #91 (line in Coconut source)
                _coconut_match_check_1 = False  #91 (line in Coconut source)

            if _coconut_match_check_1:  #91 (line in Coconut source)

                    if TYPE_CHECKING:  #91 (line in Coconut source)
                        assert _is_subtype(x, int)  #91 (line in Coconut source)
                    return INT_MAX_BOUND  #91 (line in Coconut source)

        if not _coconut_match_check_1:  #92 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #92 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #92 (line in Coconut source)
                x = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #92 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #92 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_10  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_1 = True  #92 (line in Coconut source)
            if _coconut_match_check_1:  #92 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #92 (line in Coconut source)
                    x = _coconut_match_set_name_x  #92 (line in Coconut source)
            if _coconut_match_check_1 and not (_is_subtype(x, str)):  #92 (line in Coconut source)
                _coconut_match_check_1 = False  #92 (line in Coconut source)

            if _coconut_match_check_1:  #92 (line in Coconut source)

                    if TYPE_CHECKING:  #92 (line in Coconut source)
                        assert _is_subtype(x, str)  #92 (line in Coconut source)
                    return "\U0010ffff"  #92 (line in Coconut source)

        if not _coconut_match_check_1:  #93 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #93 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                x = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #93 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #93 (line in Coconut source)
                if (_is_unit)(_coconut_match_temp_11):  #93 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_11  #93 (line in Coconut source)
                    if not _coconut_match_kwargs:  #93 (line in Coconut source)
                        _coconut_match_check_1 = True  #93 (line in Coconut source)
            if _coconut_match_check_1:  #93 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #93 (line in Coconut source)
                    x = _coconut_match_set_name_x  #93 (line in Coconut source)

            if _coconut_match_check_1:  #93 (line in Coconut source)

                    return None  #93 (line in Coconut source)

        if not _coconut_match_check_1:  #94 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #94 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #94 (line in Coconut source)
                x = _coconut_sentinel  #94 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #94 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #94 (line in Coconut source)
                if (_tuple_value)(_coconut_match_temp_12):  #94 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_12  #94 (line in Coconut source)
                    if not _coconut_match_kwargs:  #94 (line in Coconut source)
                        _coconut_match_check_1 = True  #94 (line in Coconut source)
            if _coconut_match_check_1:  #94 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #94 (line in Coconut source)
                    x = _coconut_match_set_name_x  #94 (line in Coconut source)

            if _coconut_match_check_1:  #94 (line in Coconut source)

                    return tuple((maxBound(y) for y in x))  #94 (line in Coconut source)

        if not _coconut_match_check_1:  #95 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #95 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                x = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #95 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #95 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_13  #95 (line in Coconut source)
                if not _coconut_match_kwargs:  #95 (line in Coconut source)
                    _coconut_match_check_1 = True  #95 (line in Coconut source)
            if _coconut_match_check_1:  #95 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #95 (line in Coconut source)
                    x = _coconut_match_set_name_x  #95 (line in Coconut source)

            if _coconut_match_check_1:  #95 (line in Coconut source)

                    raise TypeError("no Bounded instance for " + repr(_type_of(x)))  #96 (line in Coconut source)


# Enum:



        if _coconut_match_check_1 is False:  #82 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def maxBound:', _coconut_match_args)  #82 (line in Coconut source)




if TYPE_CHECKING:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    def fromEnum(x: T.Any) -> int:  #102 (line in Coconut source)
        """
    fromEnum :: Enum a => a -> Int
    -- overridden by the __fromEnum__ method
    """  #102 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #102 (line in Coconut source)
else:  #102 (line in Coconut source)
    @_coconut_tco  #102 (line in Coconut source)
    @_coconut_mark_as_match  #106 (line in Coconut source)
    def fromEnum(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #102 (line in Coconut source)
        """
    fromEnum :: Enum a => a -> Int
    -- overridden by the __fromEnum__ method
    """  #102 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #102 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #102 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #102 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #102 (line in Coconut source)
        if TYPE_CHECKING:  #102 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #102 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #102 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #102 (line in Coconut source)
        if not _coconut_match_check_2:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #108 (line in Coconut source)
            if TYPE_CHECKING:  #108 (line in Coconut source)
                x = _coconut_sentinel  #108 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #108 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_14  #108 (line in Coconut source)
                if not _coconut_match_kwargs:  #108 (line in Coconut source)
                    _coconut_match_check_2 = True  #108 (line in Coconut source)
            if _coconut_match_check_2:  #108 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #108 (line in Coconut source)
                    x = _coconut_match_set_name_x  #108 (line in Coconut source)
            if _coconut_match_check_2 and not ((defines)(x, "__fromEnum__")):  #108 (line in Coconut source)
                _coconut_match_check_2 = False  #108 (line in Coconut source)

            if _coconut_match_check_2:  #108 (line in Coconut source)

                    if TYPE_CHECKING:  #108 (line in Coconut source)
                        assert (defines)(x, "__fromEnum__")  #108 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__fromEnum__"))()  #108 (line in Coconut source)

        if not _coconut_match_check_2:  #109 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #109 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #109 (line in Coconut source)
            if TYPE_CHECKING:  #109 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #109 (line in Coconut source)
                x = _coconut_sentinel  #109 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #109 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #109 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_15, str):  #109 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_15  #109 (line in Coconut source)
                    if not _coconut_match_kwargs:  #109 (line in Coconut source)
                        _coconut_match_check_2 = True  #109 (line in Coconut source)
            if _coconut_match_check_2:  #109 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #109 (line in Coconut source)
                    x = _coconut_match_set_name_x  #109 (line in Coconut source)

            if _coconut_match_check_2:  #109 (line in Coconut source)

                    return ord(x)  #109 (line in Coconut source)

        if not _coconut_match_check_2:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #110 (line in Coconut source)
            if TYPE_CHECKING:  #110 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #110 (line in Coconut source)
                x = _coconut_sentinel  #110 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #110 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_16  #110 (line in Coconut source)
                if not _coconut_match_kwargs:  #110 (line in Coconut source)
                    _coconut_match_check_2 = True  #110 (line in Coconut source)
            if _coconut_match_check_2:  #110 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #110 (line in Coconut source)
                    x = _coconut_match_set_name_x  #110 (line in Coconut source)
            if _coconut_match_check_2 and not (x is None or x == ()):  #110 (line in Coconut source)
                _coconut_match_check_2 = False  #110 (line in Coconut source)

            if _coconut_match_check_2:  #110 (line in Coconut source)

                    if TYPE_CHECKING:  #110 (line in Coconut source)
                        assert x is None or x == ()  #110 (line in Coconut source)
                    return 0  #110 (line in Coconut source)

        if not _coconut_match_check_2:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #111 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #111 (line in Coconut source)
            if TYPE_CHECKING:  #111 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #111 (line in Coconut source)
                x = _coconut_sentinel  #111 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #111 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_2 = True  #111 (line in Coconut source)
            if _coconut_match_check_2:  #111 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #111 (line in Coconut source)
                    x = _coconut_match_set_name_x  #111 (line in Coconut source)

            if _coconut_match_check_2:  #111 (line in Coconut source)

                    return int(x)  #111 (line in Coconut source)



        if _coconut_match_check_2 is False:  #102 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromEnum:', _coconut_match_args)  #102 (line in Coconut source)




if TYPE_CHECKING:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    def toEnum(n: int, typ: T.Any=...) -> T.Any:  #114 (line in Coconut source)
        """
    toEnum :: Enum a => Int -> a
    -- toEnum(n, T) converts n to the type T, which defaults to int
    --  (e.g. toEnum(1, Ordering) == eq); overridden by the __toEnum__
    --  static method
    """  #114 (line in Coconut source)

        ...  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_tco  #114 (line in Coconut source)
    @_coconut_mark_as_match  #120 (line in Coconut source)
    def toEnum(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    toEnum :: Enum a => Int -> a
    -- toEnum(n, T) converts n to the type T, which defaults to int
    --  (e.g. toEnum(1, Ordering) == eq); overridden by the __toEnum__
    --  static method
    """  #114 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #114 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #114 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #114 (line in Coconut source)
        if TYPE_CHECKING:  #114 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #114 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #114 (line in Coconut source)
        if not _coconut_match_check_3:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #122 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                n = _coconut_sentinel  #122 (line in Coconut source)
                typ = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #122 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_18  #122 (line in Coconut source)
                if _coconut_match_temp_19 is _coconut_sentinel:  #122 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut.globals().copy()  #122 (line in Coconut source)
                    _coconut_match_temp_20.update(_coconut.locals())  #122 (line in Coconut source)
                    if not TYPE_CHECKING:  #122 (line in Coconut source)
                        try:  #122 (line in Coconut source)
                            _coconut_match_temp_20["int"] = int  #122 (line in Coconut source)
                        except _coconut.NameError:  #122 (line in Coconut source)
                            pass  #122 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #122 (line in Coconut source)
                        _coconut_match_temp_20["n"] = _coconut_match_set_name_n  #122 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_19 = int', _coconut_match_temp_20)  #122 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_20["_coconut_match_temp_19"]  #122 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_19  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_3 = True  #122 (line in Coconut source)
            if _coconut_match_check_3:  #122 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #122 (line in Coconut source)
                    n = _coconut_match_set_name_n  #122 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #122 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #122 (line in Coconut source)
            if _coconut_match_check_3 and not ((defines)(typ, "__toEnum__")):  #122 (line in Coconut source)
                _coconut_match_check_3 = False  #122 (line in Coconut source)

            if _coconut_match_check_3:  #122 (line in Coconut source)

                    if TYPE_CHECKING:  #122 (line in Coconut source)
                        assert (defines)(typ, "__toEnum__")  #122 (line in Coconut source)
                    return _coconut_tail_call_of(method(typ, "__toEnum__"))(n)  #122 (line in Coconut source)

        if not _coconut_match_check_3:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #123 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
                n = _coconut_sentinel  #123 (line in Coconut source)
                typ = _coconut_sentinel  #123 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #123 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #123 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_21  #123 (line in Coconut source)
                if _coconut_match_temp_22 is _coconut_sentinel:  #123 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut.globals().copy()  #123 (line in Coconut source)
                    _coconut_match_temp_23.update(_coconut.locals())  #123 (line in Coconut source)
                    if not TYPE_CHECKING:  #123 (line in Coconut source)
                        try:  #123 (line in Coconut source)
                            _coconut_match_temp_23["int"] = int  #123 (line in Coconut source)
                        except _coconut.NameError:  #123 (line in Coconut source)
                            pass  #123 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #123 (line in Coconut source)
                        _coconut_match_temp_23["n"] = _coconut_match_set_name_n  #123 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_22 = int', _coconut_match_temp_23)  #123 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_temp_23["_coconut_match_temp_22"]  #123 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_22  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_3 = True  #123 (line in Coconut source)
            if _coconut_match_check_3:  #123 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #123 (line in Coconut source)
                    n = _coconut_match_set_name_n  #123 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #123 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #123 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(typ, bool) and n in (0, 1)):  #123 (line in Coconut source)
                _coconut_match_check_3 = False  #123 (line in Coconut source)

            if _coconut_match_check_3:  #123 (line in Coconut source)

                    if TYPE_CHECKING:  #123 (line in Coconut source)
                        assert _is_subtype(typ, bool) and n in (0, 1)  #123 (line in Coconut source)
                    return bool(n)  #123 (line in Coconut source)

        if not _coconut_match_check_3:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #124 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #124 (line in Coconut source)
            if TYPE_CHECKING:  #124 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #124 (line in Coconut source)
                n = _coconut_sentinel  #124 (line in Coconut source)
                typ = _coconut_sentinel  #124 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #124 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #124 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_24  #124 (line in Coconut source)
                if _coconut_match_temp_25 is _coconut_sentinel:  #124 (line in Coconut source)
                    _coconut_match_temp_26 = _coconut.globals().copy()  #124 (line in Coconut source)
                    _coconut_match_temp_26.update(_coconut.locals())  #124 (line in Coconut source)
                    if not TYPE_CHECKING:  #124 (line in Coconut source)
                        try:  #124 (line in Coconut source)
                            _coconut_match_temp_26["int"] = int  #124 (line in Coconut source)
                        except _coconut.NameError:  #124 (line in Coconut source)
                            pass  #124 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #124 (line in Coconut source)
                        _coconut_match_temp_26["n"] = _coconut_match_set_name_n  #124 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_25 = int', _coconut_match_temp_26)  #124 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_26["_coconut_match_temp_25"]  #124 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_25  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_3 = True  #124 (line in Coconut source)
            if _coconut_match_check_3:  #124 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #124 (line in Coconut source)
                    n = _coconut_match_set_name_n  #124 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #124 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #124 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(typ, str)):  #124 (line in Coconut source)
                _coconut_match_check_3 = False  #124 (line in Coconut source)

            if _coconut_match_check_3:  #124 (line in Coconut source)

                    if TYPE_CHECKING:  #124 (line in Coconut source)
                        assert _is_subtype(typ, str)  #124 (line in Coconut source)
                    return chr(n)  #124 (line in Coconut source)

        if not _coconut_match_check_3:  #125 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #125 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #125 (line in Coconut source)
            if TYPE_CHECKING:  #125 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #125 (line in Coconut source)
                typ = _coconut_sentinel  #125 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #125 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #125 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #125 (line in Coconut source)
                    if _coconut_match_temp_27 is _coconut_sentinel:  #125 (line in Coconut source)
                        _coconut_match_temp_28 = _coconut.globals().copy()  #125 (line in Coconut source)
                        _coconut_match_temp_28.update(_coconut.locals())  #125 (line in Coconut source)
                        if not TYPE_CHECKING:  #125 (line in Coconut source)
                            try:  #125 (line in Coconut source)
                                _coconut_match_temp_28["int"] = int  #125 (line in Coconut source)
                            except _coconut.NameError:  #125 (line in Coconut source)
                                pass  #125 (line in Coconut source)

                        _coconut_exec('_coconut_match_temp_27 = int', _coconut_match_temp_28)  #125 (line in Coconut source)
                        _coconut_match_temp_27 = _coconut_match_temp_28["_coconut_match_temp_27"]  #125 (line in Coconut source)
                    _coconut_match_set_name_typ = _coconut_match_temp_27  #125 (line in Coconut source)
                    if not _coconut_match_kwargs:  #125 (line in Coconut source)
                        _coconut_match_check_3 = True  #125 (line in Coconut source)
            if _coconut_match_check_3:  #125 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #125 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #125 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_unit(typ)):  #125 (line in Coconut source)
                _coconut_match_check_3 = False  #125 (line in Coconut source)

            if _coconut_match_check_3:  #125 (line in Coconut source)

                    if TYPE_CHECKING:  #125 (line in Coconut source)
                        assert _is_unit(typ)  #125 (line in Coconut source)
                    return None  #125 (line in Coconut source)

        if not _coconut_match_check_3:  #126 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #126 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #126 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #126 (line in Coconut source)
            if TYPE_CHECKING:  #126 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #126 (line in Coconut source)
                n = _coconut_sentinel  #126 (line in Coconut source)
                typ = _coconut_sentinel  #126 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #126 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #126 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #126 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_29  #126 (line in Coconut source)
                if _coconut_match_temp_30 is _coconut_sentinel:  #126 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut.globals().copy()  #126 (line in Coconut source)
                    _coconut_match_temp_31.update(_coconut.locals())  #126 (line in Coconut source)
                    if not TYPE_CHECKING:  #126 (line in Coconut source)
                        try:  #126 (line in Coconut source)
                            _coconut_match_temp_31["int"] = int  #126 (line in Coconut source)
                        except _coconut.NameError:  #126 (line in Coconut source)
                            pass  #126 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #126 (line in Coconut source)
                        _coconut_match_temp_31["n"] = _coconut_match_set_name_n  #126 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_30 = int', _coconut_match_temp_31)  #126 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_temp_31["_coconut_match_temp_30"]  #126 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_30  #126 (line in Coconut source)
                if not _coconut_match_kwargs:  #126 (line in Coconut source)
                    _coconut_match_check_3 = True  #126 (line in Coconut source)
            if _coconut_match_check_3:  #126 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #126 (line in Coconut source)
                    n = _coconut_match_set_name_n  #126 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #126 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #126 (line in Coconut source)
            if _coconut_match_check_3 and not (_is_subtype(typ, bool) or _is_unit(typ)):  #126 (line in Coconut source)
                _coconut_match_check_3 = False  #126 (line in Coconut source)

            if _coconut_match_check_3:  #126 (line in Coconut source)

                    if TYPE_CHECKING:  #126 (line in Coconut source)
                        assert _is_subtype(typ, bool) or _is_unit(typ)  #126 (line in Coconut source)
                    raise ValueError("toEnum: bad argument " + repr(n) + " for " + ("Bool" if _is_subtype(typ, bool) else "()"))  #127 (line in Coconut source)

        if not _coconut_match_check_3:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #128 (line in Coconut source)
            _coconut_match_set_name_n = _coconut_sentinel  #128 (line in Coconut source)
            _coconut_match_set_name_typ = _coconut_sentinel  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #128 (line in Coconut source)
                n = _coconut_sentinel  #128 (line in Coconut source)
                typ = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("n" in _coconut_match_kwargs)) and (not (_coconut_match_args_len > 1 and "typ" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("n")  #128 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("typ") if "typ" in _coconut_match_kwargs else _coconut_sentinel  #128 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_match_temp_32  #128 (line in Coconut source)
                if _coconut_match_temp_33 is _coconut_sentinel:  #128 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut.globals().copy()  #128 (line in Coconut source)
                    _coconut_match_temp_34.update(_coconut.locals())  #128 (line in Coconut source)
                    if not TYPE_CHECKING:  #128 (line in Coconut source)
                        try:  #128 (line in Coconut source)
                            _coconut_match_temp_34["int"] = int  #128 (line in Coconut source)
                        except _coconut.NameError:  #128 (line in Coconut source)
                            pass  #128 (line in Coconut source)

                    if _coconut_match_set_name_n is not _coconut_sentinel:  #128 (line in Coconut source)
                        _coconut_match_temp_34["n"] = _coconut_match_set_name_n  #128 (line in Coconut source)
                    _coconut_exec('_coconut_match_temp_33 = int', _coconut_match_temp_34)  #128 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_temp_34["_coconut_match_temp_33"]  #128 (line in Coconut source)
                _coconut_match_set_name_typ = _coconut_match_temp_33  #128 (line in Coconut source)
                if not _coconut_match_kwargs:  #128 (line in Coconut source)
                    _coconut_match_check_3 = True  #128 (line in Coconut source)
            if _coconut_match_check_3:  #128 (line in Coconut source)
                if _coconut_match_set_name_n is not _coconut_sentinel:  #128 (line in Coconut source)
                    n = _coconut_match_set_name_n  #128 (line in Coconut source)
                if _coconut_match_set_name_typ is not _coconut_sentinel:  #128 (line in Coconut source)
                    typ = _coconut_match_set_name_typ  #128 (line in Coconut source)

            if _coconut_match_check_3:  #128 (line in Coconut source)

                    return _coconut_tail_call_of(_type_of(typ))(n)  #128 (line in Coconut source)



        if _coconut_match_check_3 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toEnum:', _coconut_match_args)  #114 (line in Coconut source)




@_coconut_tco  #131 (line in Coconut source)
def _is_enum(x: T.Any) -> bool:  #131 (line in Coconut source)
    """Whether x (a value or a type) is an Enum through __toEnum__, as derived ones are."""  #132 (line in Coconut source)
    return _coconut_tail_call_of((defines))(x, "__toEnum__")  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_enum)  #131 (line in Coconut source)


def _is_bounded_enum(x: T.Any) -> bool:  #136 (line in Coconut source)
    return _is_enum(x) and (defines)(x, "__minBound__")  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_bounded_enum)  #136 (line in Coconut source)


def _bounds(x: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])]:  #140 (line in Coconut source)
    """The fromEnum of the bounds of a bounded, non-numeric Enum (one that isn't Bounded, like Data.Time's Day, has none)."""  #141 (line in Coconut source)
    return (fromEnum(minBound(x)), fromEnum(maxBound(x))) if _is_bounded_enum(x) or (isinstance)(x, (bool, str)) else None  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bounds)  #140 (line in Coconut source)


def _to_enum_like(x: T.Any) -> _coconut.typing.Callable[[int], T.Any]:  #145 (line in Coconut source)
    """toEnum for the type of x."""  #146 (line in Coconut source)
    return _coconut_complex_partial(toEnum, {1: type(x)}, 2, ())  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_enum_like)  #145 (line in Coconut source)


def _is_number(x: T.Any) -> bool:  #150 (line in Coconut source)
    return (isinstance)(x, (int, float, _Fraction)) and not (isinstance)(x, bool)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_number)  #150 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def succ(x: _coconut_typevar_A_0) -> _coconut_typevar_A_0:  #154 (line in Coconut source)
        """
    succ :: Enum a => a -> a
    """  #154 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_mark_as_match  #157 (line in Coconut source)
    def succ(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    succ :: Enum a => a -> a
    """  #154 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #154 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #154 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #154 (line in Coconut source)
        if TYPE_CHECKING:  #154 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #154 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #154 (line in Coconut source)
        if not _coconut_match_check_4:  # type: ignore  #159 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #159 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #159 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #159 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #159 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #159 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #159 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_35  # type: ignore  #159 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #159 (line in Coconut source)
                    _coconut_match_check_4 = True  # type: ignore  #159 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #159 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #159 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #159 (line in Coconut source)
            if _coconut_match_check_4 and not ((defines)(x, "__succ__")):  # type: ignore  #159 (line in Coconut source)
                _coconut_match_check_4 = False  # type: ignore  #159 (line in Coconut source)

            if _coconut_match_check_4:  # type: ignore  #159 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #159 (line in Coconut source)
                        assert (defines)(x, "__succ__")  # type: ignore  #159 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__succ__"))()  # type: ignore  #159 (line in Coconut source)

        if not _coconut_match_check_4:  # type: ignore  #160 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #160 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #160 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #160 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #160 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #160 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #160 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #160 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_36):  # type: ignore  #160 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_36  # type: ignore  #160 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #160 (line in Coconut source)
                        _coconut_match_check_4 = True  # type: ignore  #160 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #160 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #160 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #160 (line in Coconut source)

            if _coconut_match_check_4:  # type: ignore  #160 (line in Coconut source)

                    return x + 1  # type: ignore  #160 (line in Coconut source)

        if not _coconut_match_check_4:  # type: ignore  #161 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #161 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #161 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #161 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #161 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #161 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_37  # type: ignore  #161 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #161 (line in Coconut source)
                    _coconut_match_check_4 = True  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_check_4:  # type: ignore  #161 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #161 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_check_4 and not (_bounds(x) is not None and fromEnum(x) >= _bounds(x)[1]):  # type: ignore  #161 (line in Coconut source)
                _coconut_match_check_4 = False  # type: ignore  #161 (line in Coconut source)

            if _coconut_match_check_4:  # type: ignore  #161 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #161 (line in Coconut source)
                        assert _bounds(x) is not None and fromEnum(x) >= _bounds(x)[1]  # type: ignore  #161 (line in Coconut source)
                    raise ValueError("succ: bad argument " + repr(x))  #162 (line in Coconut source)

        if not _coconut_match_check_4:  #163 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #163 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                x = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #163 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_38  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_4 = True  #163 (line in Coconut source)
            if _coconut_match_check_4:  #163 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #163 (line in Coconut source)
                    x = _coconut_match_set_name_x  #163 (line in Coconut source)

            if _coconut_match_check_4:  #163 (line in Coconut source)

                    return _coconut_tail_call_of(_to_enum_like(x))(fromEnum(x) + 1)  #163 (line in Coconut source)



        if _coconut_match_check_4 is False:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def succ[A]:', _coconut_match_args)  #154 (line in Coconut source)




if TYPE_CHECKING:  #166 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    def pred(x: _coconut_typevar_A_1) -> _coconut_typevar_A_1:  #166 (line in Coconut source)
        """
    pred :: Enum a => a -> a
    """  #166 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #166 (line in Coconut source)
else:  #166 (line in Coconut source)
    @_coconut_tco  #166 (line in Coconut source)
    @_coconut_mark_as_match  #169 (line in Coconut source)
    def pred(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #166 (line in Coconut source)
        """
    pred :: Enum a => a -> a
    """  #166 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #166 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #166 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #166 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #166 (line in Coconut source)
        if TYPE_CHECKING:  #166 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #166 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #166 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #166 (line in Coconut source)
        if not _coconut_match_check_5:  # type: ignore  #171 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #171 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #171 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #171 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #171 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #171 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #171 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_39  # type: ignore  #171 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #171 (line in Coconut source)
                    _coconut_match_check_5 = True  # type: ignore  #171 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #171 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #171 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #171 (line in Coconut source)
            if _coconut_match_check_5 and not ((defines)(x, "__pred__")):  # type: ignore  #171 (line in Coconut source)
                _coconut_match_check_5 = False  # type: ignore  #171 (line in Coconut source)

            if _coconut_match_check_5:  # type: ignore  #171 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #171 (line in Coconut source)
                        assert (defines)(x, "__pred__")  # type: ignore  #171 (line in Coconut source)
                    return _coconut_tail_call_of(method(x, "__pred__"))()  # type: ignore  #171 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #172 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #172 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #172 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #172 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #172 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #172 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #172 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #172 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_40):  # type: ignore  #172 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_40  # type: ignore  #172 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #172 (line in Coconut source)
                        _coconut_match_check_5 = True  # type: ignore  #172 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #172 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #172 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #172 (line in Coconut source)

            if _coconut_match_check_5:  # type: ignore  #172 (line in Coconut source)

                    return x - 1  # type: ignore  #172 (line in Coconut source)

        if not _coconut_match_check_5:  # type: ignore  #173 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #173 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #173 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #173 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #173 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #173 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #173 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #173 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_41  # type: ignore  #173 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #173 (line in Coconut source)
                    _coconut_match_check_5 = True  # type: ignore  #173 (line in Coconut source)
            if _coconut_match_check_5:  # type: ignore  #173 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #173 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #173 (line in Coconut source)
            if _coconut_match_check_5 and not (_bounds(x) is not None and fromEnum(x) <= _bounds(x)[0]):  # type: ignore  #173 (line in Coconut source)
                _coconut_match_check_5 = False  # type: ignore  #173 (line in Coconut source)

            if _coconut_match_check_5:  # type: ignore  #173 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #173 (line in Coconut source)
                        assert _bounds(x) is not None and fromEnum(x) <= _bounds(x)[0]  # type: ignore  #173 (line in Coconut source)
                    raise ValueError("pred: bad argument " + repr(x))  #174 (line in Coconut source)

        if not _coconut_match_check_5:  #175 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #175 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #175 (line in Coconut source)
                x = _coconut_sentinel  #175 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #175 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #175 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_42  #175 (line in Coconut source)
                if not _coconut_match_kwargs:  #175 (line in Coconut source)
                    _coconut_match_check_5 = True  #175 (line in Coconut source)
            if _coconut_match_check_5:  #175 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #175 (line in Coconut source)
                    x = _coconut_match_set_name_x  #175 (line in Coconut source)

            if _coconut_match_check_5:  #175 (line in Coconut source)

                    return _coconut_tail_call_of(_to_enum_like(x))(fromEnum(x) - 1)  #175 (line in Coconut source)



        if _coconut_match_check_5 is False:  #166 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def pred[A]:', _coconut_match_args)  #166 (line in Coconut source)




def _as_string_if_char(x: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #178 (line in Coconut source)
    """Enumerations of Chars are Strings."""  #179 (line in Coconut source)
    return "".join(xs) if (isinstance)(x, str) else xs  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_string_if_char)  #178 (line in Coconut source)


def _int_enum_from_then_to(n: int, n2: int, m: int) -> _coconut.typing.Iterable[int]:  #183 (line in Coconut source)
    _coconut_where_step_0 = n2 - n  #188 (line in Coconut source)


    return ((iterate(ident, n) if n <= m else ()) if _coconut_where_step_0 == 0 else range(n, m + 1, _coconut_where_step_0) if _coconut_where_step_0 > 0 else range(n, m - 1, _coconut_where_step_0))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_int_enum_from_then_to)  #183 (line in Coconut source)


def _fractional_enum_from_then(n: T.Any, n2: T.Any) -> _coconut.typing.Iterable[T.Any]:  #191 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: (n,), lambda: _fractional_enum_from_then(n2, n2 + n2 - n))))  # type: ignore  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fractional_enum_from_then)  #191 (line in Coconut source)


if TYPE_CHECKING:  #195 (line in Coconut source)
    _coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    def enumFrom(x: _coconut_typevar_A_2) -> _coconut.typing.Iterable[_coconut_typevar_A_2]:  #195 (line in Coconut source)
        """
    enumFrom :: Enum a => a -> [a]
    enumFrom(x) == [x..]
    """  #195 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    @_coconut_tco  #195 (line in Coconut source)
    @_coconut_mark_as_match  #199 (line in Coconut source)
    def enumFrom(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #195 (line in Coconut source)
        """
    enumFrom :: Enum a => a -> [a]
    enumFrom(x) == [x..]
    """  #195 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #195 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #195 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #195 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #195 (line in Coconut source)
        if TYPE_CHECKING:  #195 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #195 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #195 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #195 (line in Coconut source)
        if not _coconut_match_check_6:  # type: ignore  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #201 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #201 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #201 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #201 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #201 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #201 (line in Coconut source)
                if (_is_fractional)(_coconut_match_temp_43):  # type: ignore  #201 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_43  # type: ignore  #201 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #201 (line in Coconut source)
                        _coconut_match_check_6 = True  # type: ignore  #201 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #201 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #201 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #201 (line in Coconut source)
# an Integer (since the fractional case came first)
            if _coconut_match_check_6:  # type: ignore  #201 (line in Coconut source)

                    return _coconut_tail_call_of(_fractional_enum_from_then)(x, x + 1)  # type: ignore  #201 (line in Coconut source)


        if not _coconut_match_check_6:  # type: ignore  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #203 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #203 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #203 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #203 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #203 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #203 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_44):  # type: ignore  #203 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_44  # type: ignore  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #203 (line in Coconut source)
                        _coconut_match_check_6 = True  # type: ignore  #203 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #203 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #203 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #203 (line in Coconut source)

            if _coconut_match_check_6:  # type: ignore  #203 (line in Coconut source)

                    return count(x)  # type: ignore  #203 (line in Coconut source)

        if not _coconut_match_check_6:  # type: ignore  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #204 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #204 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #204 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #204 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  # type: ignore  #204 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #204 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_45  # type: ignore  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #204 (line in Coconut source)
                    _coconut_match_check_6 = True  # type: ignore  #204 (line in Coconut source)
            if _coconut_match_check_6:  # type: ignore  #204 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #204 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #204 (line in Coconut source)
            if _coconut_match_check_6 and not (_bounds(x) is not None):  # type: ignore  #204 (line in Coconut source)
                _coconut_match_check_6 = False  # type: ignore  #204 (line in Coconut source)

            if _coconut_match_check_6:  # type: ignore  #204 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #204 (line in Coconut source)
                        assert _bounds(x) is not None  # type: ignore  #204 (line in Coconut source)
                    return _coconut_tail_call_of(enumFromTo)(x, toEnum(_bounds(x)[1], type(x)))  # type: ignore  #204 (line in Coconut source)

        if not _coconut_match_check_6:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #205 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #205 (line in Coconut source)
            if TYPE_CHECKING:  #205 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #205 (line in Coconut source)
                x = _coconut_sentinel  #205 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #205 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_46  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_6 = True  #205 (line in Coconut source)
            if _coconut_match_check_6:  #205 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #205 (line in Coconut source)
                    x = _coconut_match_set_name_x  #205 (line in Coconut source)

            if _coconut_match_check_6:  #205 (line in Coconut source)

                    return (map)(_to_enum_like(x), count(fromEnum(x)))  #205 (line in Coconut source)



        if _coconut_match_check_6 is False:  #195 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFrom[A]:', _coconut_match_args)  #195 (line in Coconut source)




if TYPE_CHECKING:  #208 (line in Coconut source)
    _coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def enumFromThen(x: _coconut_typevar_A_3, x2: _coconut_typevar_A_3) -> _coconut.typing.Iterable[_coconut_typevar_A_3]:  #208 (line in Coconut source)
        """
    enumFromThen :: Enum a => a -> a -> [a]
    enumFromThen(x, x2) == [x, x2..]
    """  #208 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #208 (line in Coconut source)
else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_mark_as_match  #212 (line in Coconut source)
    def enumFromThen(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)
        """
    enumFromThen :: Enum a => a -> a -> [a]
    enumFromThen(x, x2) == [x, x2..]
    """  #208 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #208 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #208 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #208 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
        if not _coconut_match_check_7:  #214 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #214 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #214 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #214 (line in Coconut source)
            if TYPE_CHECKING:  #214 (line in Coconut source)
                x = _coconut_sentinel  #214 (line in Coconut source)
                x2 = _coconut_sentinel  #214 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  #214 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #214 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #214 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_47  #214 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_48  #214 (line in Coconut source)
                if not _coconut_match_kwargs:  #214 (line in Coconut source)
                    _coconut_match_check_7 = True  #214 (line in Coconut source)
            if _coconut_match_check_7:  #214 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #214 (line in Coconut source)
                    x = _coconut_match_set_name_x  #214 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #214 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #214 (line in Coconut source)
            if _coconut_match_check_7 and not (_is_fractional(x) or _is_fractional(x2)):  #214 (line in Coconut source)
                _coconut_match_check_7 = False  #214 (line in Coconut source)

            if _coconut_match_check_7:  #214 (line in Coconut source)

                    if TYPE_CHECKING:  #214 (line in Coconut source)
                        assert _is_fractional(x) or _is_fractional(x2)  #214 (line in Coconut source)
                    return _coconut_tail_call_of(_fractional_enum_from_then)(x, x2)  #214 (line in Coconut source)

        if not _coconut_match_check_7:  # type: ignore  #215 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #215 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #215 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #215 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #215 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #215 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #215 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #215 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #215 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #215 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #215 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_49):  # type: ignore  #215 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_49  # type: ignore  #215 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_50  # type: ignore  #215 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #215 (line in Coconut source)
                        _coconut_match_check_7 = True  # type: ignore  #215 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #215 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #215 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #215 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  # type: ignore  #215 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  # type: ignore  #215 (line in Coconut source)

            if _coconut_match_check_7:  # type: ignore  #215 (line in Coconut source)

                    return count(x, x2 - x)  # type: ignore  #215 (line in Coconut source)

        if not _coconut_match_check_7:  # type: ignore  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #216 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #216 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #216 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #216 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #216 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #216 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #216 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  # type: ignore  #216 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #216 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #216 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_51  # type: ignore  #216 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_52  # type: ignore  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #216 (line in Coconut source)
                    _coconut_match_check_7 = True  # type: ignore  #216 (line in Coconut source)
            if _coconut_match_check_7:  # type: ignore  #216 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #216 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #216 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  # type: ignore  #216 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  # type: ignore  #216 (line in Coconut source)
            if _coconut_match_check_7 and not (_bounds(x) is not None):  # type: ignore  #216 (line in Coconut source)
                _coconut_match_check_7 = False  # type: ignore  #216 (line in Coconut source)

            if _coconut_match_check_7:  # type: ignore  #216 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #216 (line in Coconut source)
                        assert _bounds(x) is not None  # type: ignore  #216 (line in Coconut source)
                    return _coconut_tail_call_of(enumFromThenTo)(x, x2, toEnum(_bounds(x)[1] if fromEnum(x2) >= fromEnum(x) else _bounds(x)[0], type(x)))  # type: ignore  #216 (line in Coconut source)

        if not _coconut_match_check_7:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #219 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                x = _coconut_sentinel  #219 (line in Coconut source)
                x2 = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #219 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #219 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_53  #219 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_54  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_7 = True  #219 (line in Coconut source)
            if _coconut_match_check_7:  #219 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #219 (line in Coconut source)
                    x = _coconut_match_set_name_x  #219 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #219 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #219 (line in Coconut source)

            if _coconut_match_check_7:  #219 (line in Coconut source)

                    return (map)(_to_enum_like(x), count(fromEnum(x), fromEnum(x2) - fromEnum(x)))  #219 (line in Coconut source)



        if _coconut_match_check_7 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThen[A]:', _coconut_match_args)  #208 (line in Coconut source)




if TYPE_CHECKING:  #222 (line in Coconut source)
    _coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    def enumFromTo(x: _coconut_typevar_A_4, y: _coconut_typevar_A_4) -> _coconut.typing.Iterable[_coconut_typevar_A_4]:  #222 (line in Coconut source)
        """
    enumFromTo :: Enum a => a -> a -> [a]
    enumFromTo(x, y) == [x..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #222 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_tco  #222 (line in Coconut source)
    @_coconut_mark_as_match  #227 (line in Coconut source)
    def enumFromTo(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)
        """
    enumFromTo :: Enum a => a -> a -> [a]
    enumFromTo(x, y) == [x..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #222 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #222 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #222 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #222 (line in Coconut source)
        if TYPE_CHECKING:  #222 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #222 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #222 (line in Coconut source)
        if not _coconut_match_check_8:  # type: ignore  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #229 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #229 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #229 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #229 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #229 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #229 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #229 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #229 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_55  # type: ignore  #229 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_56  # type: ignore  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #229 (line in Coconut source)
                    _coconut_match_check_8 = True  # type: ignore  #229 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #229 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #229 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #229 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  # type: ignore  #229 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #229 (line in Coconut source)
            if _coconut_match_check_8 and not (_is_fractional(x) or _is_fractional(y)):  # type: ignore  #229 (line in Coconut source)
                _coconut_match_check_8 = False  # type: ignore  #229 (line in Coconut source)

            if _coconut_match_check_8:  # type: ignore  #229 (line in Coconut source)

                    if TYPE_CHECKING:  # type: ignore  #229 (line in Coconut source)
                        assert _is_fractional(x) or _is_fractional(y)  # type: ignore  #229 (line in Coconut source)
                    return ((takewhile)(_coconut_complex_partial(_coconut.operator.le, {1: y + _Fraction(1, 2)}, 2, ()), _fractional_enum_from_then(x, x + 1)))  # type: ignore  #229 (line in Coconut source)

        if not _coconut_match_check_8:  # type: ignore  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #232 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #232 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #232 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #232 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #232 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #232 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #232 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  # type: ignore  #232 (line in Coconut source)
                _coconut_match_temp_57 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #232 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  # type: ignore  #232 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_57):  # type: ignore  #232 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_57  # type: ignore  #232 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_58  # type: ignore  #232 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #232 (line in Coconut source)
                        _coconut_match_check_8 = True  # type: ignore  #232 (line in Coconut source)
            if _coconut_match_check_8:  # type: ignore  #232 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #232 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #232 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  # type: ignore  #232 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #232 (line in Coconut source)

            if _coconut_match_check_8:  # type: ignore  #232 (line in Coconut source)

                    return range(x, y + 1)  # type: ignore  #232 (line in Coconut source)

        if not _coconut_match_check_8:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #233 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                x = _coconut_sentinel  #233 (line in Coconut source)
                y = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("y" in _coconut_match_kwargs)):  #233 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #233 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("y")  #233 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_59  #233 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_60  #233 (line in Coconut source)
                if not _coconut_match_kwargs:  #233 (line in Coconut source)
                    _coconut_match_check_8 = True  #233 (line in Coconut source)
            if _coconut_match_check_8:  #233 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #233 (line in Coconut source)
                    x = _coconut_match_set_name_x  #233 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #233 (line in Coconut source)
                    y = _coconut_match_set_name_y  #233 (line in Coconut source)

            if _coconut_match_check_8:  #233 (line in Coconut source)

                    return _coconut_tail_call_of((_as_string_if_char))(x, (map)(_to_enum_like(x), range(fromEnum(x), fromEnum(y) + 1)))  #233 (line in Coconut source)



        if _coconut_match_check_8 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromTo[A]:', _coconut_match_args)  #222 (line in Coconut source)




if TYPE_CHECKING:  #240 (line in Coconut source)
    _coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    def enumFromThenTo(x: _coconut_typevar_A_5, x2: _coconut_typevar_A_5, y: _coconut_typevar_A_5) -> _coconut.typing.Iterable[_coconut_typevar_A_5]:  #240 (line in Coconut source)
        """
    enumFromThenTo :: Enum a => a -> a -> a -> [a]
    enumFromThenTo(x, x2, y) == [x, x2..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #240 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #240 (line in Coconut source)
else:  #240 (line in Coconut source)
    @_coconut_tco  #240 (line in Coconut source)
    @_coconut_mark_as_match  #245 (line in Coconut source)
    def enumFromThenTo(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #240 (line in Coconut source)
        """
    enumFromThenTo :: Enum a => a -> a -> a -> [a]
    enumFromThenTo(x, x2, y) == [x, x2..y]
    -- enumerations of Chars are Strings, as in Haskell
    """  #240 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #240 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #240 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #240 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #240 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #240 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #240 (line in Coconut source)
        if not _coconut_match_check_9:  #247 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #247 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                x = _coconut_sentinel  #247 (line in Coconut source)
                x2 = _coconut_sentinel  #247 (line in Coconut source)
                y = _coconut_sentinel  #247 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #247 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #247 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #247 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #247 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_61  #247 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_62  #247 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_63  #247 (line in Coconut source)
                if not _coconut_match_kwargs:  #247 (line in Coconut source)
                    _coconut_match_check_9 = True  #247 (line in Coconut source)
            if _coconut_match_check_9:  #247 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #247 (line in Coconut source)
                    x = _coconut_match_set_name_x  #247 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #247 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #247 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #247 (line in Coconut source)
                    y = _coconut_match_set_name_y  #247 (line in Coconut source)
            if _coconut_match_check_9 and not (_is_fractional(x) or _is_fractional(x2) or _is_fractional(y)):  #247 (line in Coconut source)
                _coconut_match_check_9 = False  #247 (line in Coconut source)

            if _coconut_match_check_9:  #247 (line in Coconut source)

                    if TYPE_CHECKING:  #247 (line in Coconut source)
                        assert _is_fractional(x) or _is_fractional(x2) or _is_fractional(y)  #247 (line in Coconut source)
                    mid = (x2 - x) / 2  # type: ignore  #248 (line in Coconut source)
                    cond = (_coconut_complex_partial(_coconut.operator.le, {1: y + mid}, 2, ())) if x2 >= x else (_coconut_complex_partial(_coconut.operator.ge, {1: y + mid}, 2, ()))  # type: ignore  #249 (line in Coconut source)
                    return (takewhile)(cond, _fractional_enum_from_then(x, x2))  #250 (line in Coconut source)

        if not _coconut_match_check_9:  # type: ignore  #251 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #251 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  # type: ignore  #251 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  # type: ignore  #251 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  # type: ignore  #251 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #251 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  # type: ignore  #251 (line in Coconut source)
                x = _coconut_sentinel  # type: ignore  #251 (line in Coconut source)
                x2 = _coconut_sentinel  # type: ignore  #251 (line in Coconut source)
                y = _coconut_sentinel  # type: ignore  #251 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  # type: ignore  #251 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  # type: ignore  #251 (line in Coconut source)
                _coconut_match_temp_65 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  # type: ignore  #251 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  # type: ignore  #251 (line in Coconut source)
                if (_is_number)(_coconut_match_temp_64):  # type: ignore  #251 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_64  # type: ignore  #251 (line in Coconut source)
                    _coconut_match_set_name_x2 = _coconut_match_temp_65  # type: ignore  #251 (line in Coconut source)
                    _coconut_match_set_name_y = _coconut_match_temp_66  # type: ignore  #251 (line in Coconut source)
                    if not _coconut_match_kwargs:  # type: ignore  #251 (line in Coconut source)
                        _coconut_match_check_9 = True  # type: ignore  #251 (line in Coconut source)
            if _coconut_match_check_9:  # type: ignore  #251 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  # type: ignore  #251 (line in Coconut source)
                    x = _coconut_match_set_name_x  # type: ignore  #251 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  # type: ignore  #251 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  # type: ignore  #251 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  # type: ignore  #251 (line in Coconut source)
                    y = _coconut_match_set_name_y  # type: ignore  #251 (line in Coconut source)

            if _coconut_match_check_9:  # type: ignore  #251 (line in Coconut source)

                    return _coconut_tail_call_of(_int_enum_from_then_to)(x, x2, y)  # type: ignore  #251 (line in Coconut source)

        if not _coconut_match_check_9:  #252 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #252 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #252 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #252 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #252 (line in Coconut source)
                x = _coconut_sentinel  #252 (line in Coconut source)
                x2 = _coconut_sentinel  #252 (line in Coconut source)
                y = _coconut_sentinel  #252 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #252 (line in Coconut source)
                _coconut_match_temp_67 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #252 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #252 (line in Coconut source)
                _coconut_match_temp_69 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #252 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_67  #252 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_68  #252 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_69  #252 (line in Coconut source)
                if not _coconut_match_kwargs:  #252 (line in Coconut source)
                    _coconut_match_check_9 = True  #252 (line in Coconut source)
            if _coconut_match_check_9:  #252 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #252 (line in Coconut source)
                    x = _coconut_match_set_name_x  #252 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #252 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #252 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #252 (line in Coconut source)
                    y = _coconut_match_set_name_y  #252 (line in Coconut source)

            if _coconut_match_check_9:  #252 (line in Coconut source)

                    return _coconut_tail_call_of((_as_string_if_char))(x, (map)(_to_enum_like(x), _int_enum_from_then_to(fromEnum(x), fromEnum(x2), fromEnum(y))))  #252 (line in Coconut source)



        if _coconut_match_check_9 is False:  #240 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThenTo[A]:', _coconut_match_args)  #240 (line in Coconut source)




__all__ = ["Enum", "Bounded", "INT_MIN_BOUND", "INT_MAX_BOUND", "minBound", "maxBound", "fromEnum", "toEnum", "succ", "pred", "enumFrom", "enumFromThen", "enumFromTo", "enumFromThenTo"]  #259 (line in Coconut source)
