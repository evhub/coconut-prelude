#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xecb3fcef

# Compiled with Coconut version 3.4.0-post_dev10
# This file was compiled from ../../prelude-source/Control/Arrow.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Arrow: the function Arrow.

Only the function instance is provided (Arrow combinators are mostly
used on functions). (>>>) and (<<<) are Coconut's ..> and <.., and
(***), (&&&), (+++), and (|||) are available as custom operators.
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



from prelude.base.types import Either  #9 (line in Coconut source)
from prelude.base.types import Left  #9 (line in Coconut source)
from prelude.base.types import Right  #9 (line in Coconut source)
from prelude.base.types import either  #9 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #12 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #12 (line in Coconut source)

def arr(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]) -> _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0]:  #12 (line in Coconut source)
    """
    arr :: (b -> c) -> a b c
    -- for functions, the identity
    """  #16 (line in Coconut source)
    return func  #17 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(arr)  #12 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #20 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #20 (line in Coconut source)

def first(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_1]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_C_0])], (_coconut.typing.Tuple[_coconut_typevar_B_1, _coconut_typevar_C_0])]:  #20 (line in Coconut source)
    """
    first :: a b c -> a (b, d) (c, d)
    """  #23 (line in Coconut source)
    @_coconut_mark_as_match  #24 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #24 (line in Coconut source)
        _coconut_match_check_0 = False  #24 (line in Coconut source)
        _coconut_match_temp_0 = False  #24 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #24 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_sentinel  #24 (line in Coconut source)
        if TYPE_CHECKING:  #24 (line in Coconut source)
            x = _coconut_sentinel  #24 (line in Coconut source)
            y = _coconut_sentinel  #24 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #24 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #24 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #24 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #24 (line in Coconut source)
        if _coconut_match_args_len == 1:  #24 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #24 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_1, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2):  #24 (line in Coconut source)
                _coconut_match_temp_0 = _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)  #24 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #24 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_1[1]  #24 (line in Coconut source)
                if not _coconut_match_kwargs:  #24 (line in Coconut source)
                    _coconut_match_check_0 = True  #24 (line in Coconut source)
        if _coconut_match_check_0:  #24 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #24 (line in Coconut source)
                x = _coconut_match_set_name_x  #24 (line in Coconut source)
            if _coconut_match_set_name_y is not _coconut_sentinel:  #24 (line in Coconut source)
                y = _coconut_match_set_name_y  #24 (line in Coconut source)
        if _coconut_match_check_0 and (_coconut_match_temp_0):  #24 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y)) => (func(x), y)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #24 (line in Coconut source)
        if _coconut_match_check_0 is False:  #24 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y)) => (func(x), y)', _coconut_match_args)  #24 (line in Coconut source)
        return (func(x), y)  #24 (line in Coconut source)

    return _coconut_lambda_0  #24 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first)  #20 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #27 (line in Coconut source)

def second(func: _coconut.typing.Callable[[_coconut_typevar_A_2], _coconut_typevar_B_2]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_C_1, _coconut_typevar_A_2])], (_coconut.typing.Tuple[_coconut_typevar_C_1, _coconut_typevar_B_2])]:  #27 (line in Coconut source)
    """
    second :: a b c -> a (d, b) (d, c)
    """  #30 (line in Coconut source)
    @_coconut_mark_as_match  #31 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #31 (line in Coconut source)
        _coconut_match_check_1 = False  #31 (line in Coconut source)
        _coconut_match_temp_2 = False  #31 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #31 (line in Coconut source)
        _coconut_match_set_name_y = _coconut_sentinel  #31 (line in Coconut source)
        if TYPE_CHECKING:  #31 (line in Coconut source)
            x = _coconut_sentinel  #31 (line in Coconut source)
            y = _coconut_sentinel  #31 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #31 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #31 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #31 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #31 (line in Coconut source)
        if _coconut_match_args_len == 1:  #31 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #31 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_3, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #31 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)  #31 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3[0]  #31 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3[1]  #31 (line in Coconut source)
                if not _coconut_match_kwargs:  #31 (line in Coconut source)
                    _coconut_match_check_1 = True  #31 (line in Coconut source)
        if _coconut_match_check_1:  #31 (line in Coconut source)
            if _coconut_match_set_name_x is not _coconut_sentinel:  #31 (line in Coconut source)
                x = _coconut_match_set_name_x  #31 (line in Coconut source)
            if _coconut_match_set_name_y is not _coconut_sentinel:  #31 (line in Coconut source)
                y = _coconut_match_set_name_y  #31 (line in Coconut source)
        if _coconut_match_check_1 and (_coconut_match_temp_2):  #31 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((x, y)) => (x, func(y))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #31 (line in Coconut source)
        if _coconut_match_check_1 is False:  #31 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((x, y)) => (x, func(y))', _coconut_match_args)  #31 (line in Coconut source)
        return (x, func(y))  #31 (line in Coconut source)

    return _coconut_lambda_1  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(second)  #27 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #34 (line in Coconut source)

def split(f: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_B_3], g: _coconut.typing.Callable[[_coconut_typevar_C_2], _coconut_typevar_D_0]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_C_2])], (_coconut.typing.Tuple[_coconut_typevar_B_3, _coconut_typevar_D_0])]:  #34 (line in Coconut source)
    """
    (***) :: a b c -> a b' c' -> a (b, b') (c, c')
    -- Coconut's lift_apart((,))(f, g), applied to a pair
    """  #38 (line in Coconut source)
    return lambda pair: (lift_apart((_coconut_comma_op), f, g))(*pair)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #34 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #42 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #42 (line in Coconut source)

def fanout(f: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_B_4], g: _coconut.typing.Callable[[_coconut_typevar_A_4], _coconut_typevar_C_3]) -> _coconut.typing.Callable[[_coconut_typevar_A_4], (_coconut.typing.Tuple[_coconut_typevar_B_4, _coconut_typevar_C_3])]:  #42 (line in Coconut source)
    """
    (&&&) :: a b c -> a b c' -> a b (c, c')
    -- Coconut's lift((,))(f, g)
    """  #46 (line in Coconut source)
    return lift((_coconut_comma_op), f, g)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fanout)  #42 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #50 (line in Coconut source)

def left(func: _coconut.typing.Callable[[_coconut_typevar_A_5], _coconut_typevar_B_5]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_5, _coconut_typevar_C_4]], Either[_coconut_typevar_B_5, _coconut_typevar_C_4]]:  #50 (line in Coconut source)
    """
    left :: a b c -> a (Either b d) (Either c d)
    """  #53 (line in Coconut source)
    return lambda e: either(lambda x: Left(func(x)), Right, e)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(left)  #50 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #57 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #57 (line in Coconut source)

def right(func: _coconut.typing.Callable[[_coconut_typevar_A_6], _coconut_typevar_B_6]) -> _coconut.typing.Callable[[Either[_coconut_typevar_C_5, _coconut_typevar_A_6]], Either[_coconut_typevar_C_5, _coconut_typevar_B_6]]:  #57 (line in Coconut source)
    """
    right :: a b c -> a (Either d b) (Either d c)
    """  #60 (line in Coconut source)
    return lambda e: either(Left, lambda x: Right(func(x)), e)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(right)  #57 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_B_7 = _coconut.typing.TypeVar("_coconut_typevar_B_7", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_C_6 = _coconut.typing.TypeVar("_coconut_typevar_C_6", infer_variance=True)  #64 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #64 (line in Coconut source)

def choose(f: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_7], g: _coconut.typing.Callable[[_coconut_typevar_C_6], _coconut_typevar_D_1]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_7, _coconut_typevar_C_6]], Either[_coconut_typevar_B_7, _coconut_typevar_D_1]]:  #64 (line in Coconut source)
    """
    (+++) :: a b c -> a b' c' -> a (Either b b') (Either c c')
    """  #67 (line in Coconut source)
    return lambda e: either(lambda x: Left(f(x)), lambda x: Right(g(x)), e)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(choose)  #64 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_B_8 = _coconut.typing.TypeVar("_coconut_typevar_B_8", infer_variance=True)  #71 (line in Coconut source)
_coconut_typevar_C_7 = _coconut.typing.TypeVar("_coconut_typevar_C_7", infer_variance=True)  #71 (line in Coconut source)

def fanin(f: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_C_7], g: _coconut.typing.Callable[[_coconut_typevar_B_8], _coconut_typevar_C_7]) -> _coconut.typing.Callable[[Either[_coconut_typevar_A_8, _coconut_typevar_B_8]], _coconut_typevar_C_7]:  #71 (line in Coconut source)
    """
    (|||) :: a b d -> a c d -> a (Either b c) d
    """  #74 (line in Coconut source)
    return lambda e: either(f, g, e)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fanin)  #71 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #78 (line in Coconut source)
_coconut_typevar_B_9 = _coconut.typing.TypeVar("_coconut_typevar_B_9", infer_variance=True)  #78 (line in Coconut source)

def app(pair: (_coconut.typing.Tuple[_coconut.typing.Callable[[_coconut_typevar_A_9], _coconut_typevar_B_9], _coconut_typevar_A_9])) -> _coconut_typevar_B_9:  #78 (line in Coconut source)
    """
    app :: a (a b c, b) c
    """  #81 (line in Coconut source)
    _coconut_where_f_0, _coconut_where_x_0 = pair  #83 (line in Coconut source)



    return _coconut_where_f_0(_coconut_where_x_0)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #78 (line in Coconut source)


_coconut_op_U2a_U2a_U2a = split  #91 (line in Coconut source)
_coconut_op_U26_U26_U26 = fanout  #92 (line in Coconut source)
_coconut_op_U2b_U2b_U2b = choose  #93 (line in Coconut source)
_coconut_op_U7c_U7c_U7c = fanin  #94 (line in Coconut source)


__all__ = ["arr", "first", "second", "split", "fanout", "left", "right", "choose", "fanin", "app", "_coconut_op_U2a_U2a_U2a", "_coconut_op_U26_U26_U26", "_coconut_op_U2b_U2b_U2b", "_coconut_op_U7c_U7c_U7c"]  #97 (line in Coconut source)
