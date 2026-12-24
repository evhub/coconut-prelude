#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9876ed89

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Numeric/AD/Derivatives.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The functions of Numeric.AD, which explains them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude.base.classes import fmap  #7 (line in Coconut source)
from prelude.base.foldable import mapAccumL  #8 (line in Coconut source)
from prelude.base.foldable import toList  #8 (line in Coconut source)
from prelude.Control.Comonad.Cofree import Cofree  #9 (line in Coconut source)
from prelude.Control.Comonad.Cofree import LazyTail  #9 (line in Coconut source)
from prelude.Numeric.AD.Internal import ADNumber  #10 (line in Coconut source)
from prelude.Numeric.AD.Internal import Forward  #10 (line in Coconut source)
from prelude.Numeric.AD.Internal import derivatives  #10 (line in Coconut source)
from prelude.Numeric.AD.Internal import new_level  #10 (line in Coconut source)
from prelude.Numeric.AD.Internal import sensitivities  #10 (line in Coconut source)
from prelude.Numeric.AD.Internal import split  #10 (line in Coconut source)
from prelude.Numeric.AD.Internal import towers  #10 (line in Coconut source)
from prelude.Numeric.AD.Internal import variables  #10 (line in Coconut source)


#: any of the numbers that these functions give to a function (Haskell's AD s a)
if TYPE_CHECKING:  #23 (line in Coconut source)
    AD = _coconut.TypeAliasType("AD", 'ADNumber')  # type: _coconut.typing.TypeAlias  #23 (line in Coconut source)
else:  #23 (line in Coconut source)
    AD = _coconut_type_alias('AD', 'ADNumber', _coconut.globals())  #23 (line in Coconut source)



def auto(x: T.Any) -> T.Any:  #26 (line in Coconut source)
    """
    auto :: Mode t => Scalar t -> t
    -- a constant as a number that works out derivatives: here, any number will
    --  do as it is
    """  #31 (line in Coconut source)
    return x  #32 (line in Coconut source)


# One variable:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auto)  #26 (line in Coconut source)


def _forward(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #38 (line in Coconut source)
    """func's result (and the level it's at) with the derivative by x."""  #39 (line in Coconut source)
    _coconut_where_level_0 = new_level()  #41 (line in Coconut source)


    return (_coconut_where_level_0, func(Forward(x, 1, _coconut_where_level_0)))  #40 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_forward)  #38 (line in Coconut source)


_coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #44 (line in Coconut source)

def diff(func: _coconut.typing.Callable[[_coconut_typevar_N_0], T.Any], x: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #44 (line in Coconut source)
    """
    diff :: Num a => (forall s. AD s (Forward a) -> AD s (Forward a)) -> a -> a
    -- the derivative of func at x
    """  #48 (line in Coconut source)
    return diff_(func, x)[1]  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff)  #44 (line in Coconut source)


_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #52 (line in Coconut source)
def diff_(func: _coconut.typing.Callable[[_coconut_typevar_N_1], T.Any], x: _coconut_typevar_N_1) -> (_coconut.typing.Tuple[_coconut_typevar_N_1, _coconut_typevar_N_1]):  #52 (line in Coconut source)
    """
    diff' :: Num a => (forall s. AD s (Forward a) -> AD s (Forward a)) -> a -> (a, a)
    -- func(x), and the derivative
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(split)(*_forward(func, x))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diff_)  #52 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def diffF(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #60 (line in Coconut source)
    """
    diffF :: (Functor f, Num a) => (forall s. AD s (Forward a) -> f (AD s (Forward a))) -> a -> f a
    -- the derivative of each number that func gives
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), diffF_(func, x))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffF)  #60 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def diffF_(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #68 (line in Coconut source)
    """
    diffF' :: (Functor f, Num a) => (forall s. AD s (Forward a) -> f (AD s (Forward a))) -> a -> f (a, a)
    """  #71 (line in Coconut source)
    _coconut_where_level_1, _coconut_where_ys_0 = _forward(func, x)  #73 (line in Coconut source)


# Every derivative of one variable:


    return _coconut_tail_call_of(fmap)(_coconut_partial(split, _coconut_where_level_1), _coconut_where_ys_0)  #72 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffF_)  #68 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def diffs(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #79 (line in Coconut source)
    """
    diffs :: Num a => (forall s. AD s (Tower a) -> AD s (Tower a)) -> a -> [a]
    -- func(x), its first derivative, its second, and so on; for a polynomial,
    --  this ends
    """  #84 (line in Coconut source)
    if TYPE_CHECKING:  #85 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(x)) for [x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #85 (line in Coconut source)
    else:  #85 (line in Coconut source)
        @_coconut_tco  #85 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #85 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #85 (line in Coconut source)
            _coconut_match_check_0 = False  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #85 (line in Coconut source)
                x = _coconut_sentinel  #85 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #85 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #85 (line in Coconut source)
            if _coconut_match_args_len == 1:  #85 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #85 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 1):  #85 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0[0]  #85 (line in Coconut source)
                    if not _coconut_match_kwargs:  #85 (line in Coconut source)
                        _coconut_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_match_check_0:  #85 (line in Coconut source)
                x = _coconut_match_set_name_x  #85 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #85 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'dus((def ((x,)) => func(x)), ([x, 1],))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)
            if _coconut_match_check_0 is False:  #85 (line in Coconut source)
                raise _coconut_FunctionMatchError('dus((def ((x,)) => func(x)), ([x, 1],))', _coconut_match_args, _coconut_match_kwargs)  #85 (line in Coconut source)
            return _coconut_tail_call_of(func)(x)  #85 (line in Coconut source)

    return _coconut_tail_call_of(dus)((((lambda _coconut_lambda_arg_0: ([(func(x)) for [x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), ([x, 1],))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffs)  #79 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def diffs0(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> _coconut.typing.Iterable[T.Any]:  #88 (line in Coconut source)
    """
    diffs0 :: Num a => (forall s. AD s (Tower a) -> AD s (Tower a)) -> a -> [a]
    -- diffs, followed by zeros
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(diffs(func, x))  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffs0)  #88 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def diffsF(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #96 (line in Coconut source)
    """
    diffsF :: (Functor f, Num a) => (forall s. AD s (Tower a) -> f (AD s (Tower a))) -> a -> f [a]
    """  #99 (line in Coconut source)
    if TYPE_CHECKING:  #100 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(x)) for [x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #100 (line in Coconut source)
    else:  #100 (line in Coconut source)
        @_coconut_tco  #100 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #100 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #100 (line in Coconut source)
            _coconut_match_check_1 = False  #100 (line in Coconut source)
            if TYPE_CHECKING:  #100 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #100 (line in Coconut source)
                x = _coconut_sentinel  #100 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #100 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #100 (line in Coconut source)
            if _coconut_match_args_len == 1:  #100 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #100 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 1):  #100 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1[0]  #100 (line in Coconut source)
                    if not _coconut_match_kwargs:  #100 (line in Coconut source)
                        _coconut_match_check_1 = True  #100 (line in Coconut source)
            if _coconut_match_check_1:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #100 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'dusF((def ((x,)) => func(x)), ([x, 1],))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)
            if _coconut_match_check_1 is False:  #100 (line in Coconut source)
                raise _coconut_FunctionMatchError('dusF((def ((x,)) => func(x)), ([x, 1],))', _coconut_match_args, _coconut_match_kwargs)  #100 (line in Coconut source)
            return _coconut_tail_call_of(func)(x)  #100 (line in Coconut source)

    return _coconut_tail_call_of(dusF)((((lambda _coconut_lambda_arg_0: ([(func(x)) for [x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), ([x, 1],))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffsF)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def diffs0F(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #103 (line in Coconut source)
    """
    diffs0F :: (Functor f, Num a) => (forall s. AD s (Tower a) -> f (AD s (Tower a))) -> a -> f [a]
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_padded, diffsF(func, x))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(diffs0F)  #103 (line in Coconut source)


def _padded(xs: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Iterable[T.Any]:  #110 (line in Coconut source)
    return _coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (_coconut_eager_thunk(lambda: xs), lambda: cycle([0,]))))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_padded)  #110 (line in Coconut source)


def taylor(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, dx: T.Any) -> _coconut.typing.Iterable[T.Any]:  #114 (line in Coconut source)
    """
    taylor :: Fractional a => (forall s. AD s (Tower a) -> AD s (Tower a)) -> a -> a -> [a]
    -- the terms of the Taylor series around x for func(x + dx)
    """  #118 (line in Coconut source)
    return map((_coconut.operator.mul), diffs(func, x), scan(lambda term, n: term * dx / n, count(1), 1))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taylor)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def taylor0(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any, dx: T.Any) -> _coconut.typing.Iterable[T.Any]:  #122 (line in Coconut source)
    """
    taylor0 :: Fractional a => (forall s. AD s (Tower a) -> AD s (Tower a)) -> a -> a -> [a]
    -- taylor, followed by zeros
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(taylor(func, x, dx))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taylor0)  #122 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def maclaurin(func: _coconut.typing.Callable[[T.Any], T.Any], dx: T.Any) -> _coconut.typing.Iterable[T.Any]:  #130 (line in Coconut source)
    """
    maclaurin :: Fractional a => (forall s. AD s (Tower a) -> AD s (Tower a)) -> a -> [a]
    -- the Taylor series around 0
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(taylor)(func, 0 * dx, dx)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maclaurin)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def maclaurin0(func: _coconut.typing.Callable[[T.Any], T.Any], dx: T.Any) -> _coconut.typing.Iterable[T.Any]:  #138 (line in Coconut source)
    """
    maclaurin0 :: Fractional a => (forall s. AD s (Tower a) -> AD s (Tower a)) -> a -> [a]
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(maclaurin(func, dx))  #142 (line in Coconut source)


# A direction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maclaurin0)  #138 (line in Coconut source)


def du(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #148 (line in Coconut source)
    """
    du :: (Functor f, Num a) => (forall s. f (AD s (Forward a)) -> AD s (Forward a)) -> f (a, a) -> a
    -- the derivative in a direction, given (x, the direction's component) for
    --  each variable: du((def ([x, y]) => x * y), [(3, 1), (2, 0)]) == 2
    """  #153 (line in Coconut source)
    return du_(func, xs)[1]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(du)  #148 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def du_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #157 (line in Coconut source)
    """
    du' :: (Functor f, Num a) => (forall s. f (AD s (Forward a)) -> AD s (Forward a)) -> f (a, a) -> (a, a)
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(split)(*_along(func, xs))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(du_)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def duF(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #164 (line in Coconut source)
    """
    duF :: (Functor f, Functor g, Num a) => (forall s. f (AD s (Forward a)) -> g (AD s (Forward a))) -> f (a, a) -> g a
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), duF_(func, xs))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(duF)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def duF_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #171 (line in Coconut source)
    """
    duF' :: (Functor f, Functor g, Num a) => (forall s. f (AD s (Forward a)) -> g (AD s (Forward a))) -> f (a, a) -> g (a, a)
    """  #174 (line in Coconut source)
    _coconut_where_level_2, _coconut_where_ys_1 = _along(func, xs)  #176 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(_coconut_partial(split, _coconut_where_level_2), _coconut_where_ys_1)  #175 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(duF_)  #171 (line in Coconut source)


def _along(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #179 (line in Coconut source)
    _coconut_where_level_3 = new_level()  #181 (line in Coconut source)


    if TYPE_CHECKING:  #184 (line in Coconut source)
        _coconut_lambda_2 = (lambda _coconut_lambda_arg_0: ([(Forward(x, dx, _coconut_where_level_3)) for [x, dx] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #184 (line in Coconut source)
    else:  #184 (line in Coconut source)
        @_coconut_tco  #184 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #184 (line in Coconut source)
        def _coconut_lambda_2(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #184 (line in Coconut source)
            _coconut_match_check_2 = False  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #184 (line in Coconut source)
                _coconut_match_set_name_dx = _coconut_sentinel  #184 (line in Coconut source)
                x = _coconut_sentinel  #184 (line in Coconut source)
                dx = _coconut_sentinel  #184 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #184 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #184 (line in Coconut source)
            if _coconut_match_args_len == 1:  #184 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #184 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #184 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_2[0]  #184 (line in Coconut source)
                    _coconut_match_set_name_dx = _coconut_match_temp_2[1]  #184 (line in Coconut source)
                    if not _coconut_match_kwargs:  #184 (line in Coconut source)
                        _coconut_match_check_2 = True  #184 (line in Coconut source)
            if _coconut_match_check_2:  #184 (line in Coconut source)
                x = _coconut_match_set_name_x  #184 (line in Coconut source)
                dx = _coconut_match_set_name_dx  #184 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #184 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(level, func(\\fmap((def ((x, dx)) => Forward(x, dx, level)), xs))) where:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #184 (line in Coconut source)
            if _coconut_match_check_2 is False:  #184 (line in Coconut source)
                raise _coconut_FunctionMatchError('(level, func(\\fmap((def ((x, dx)) => Forward(x, dx, level)), xs))) where:', _coconut_match_args, _coconut_match_kwargs)  #184 (line in Coconut source)
            return _coconut_tail_call_of(Forward)(x, dx, _coconut_where_level_3)  #184 (line in Coconut source)

    return (_coconut_where_level_3, func(fmap((((lambda _coconut_lambda_arg_0: ([(Forward(x, dx, _coconut_where_level_3)) for [x, dx] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_2)), xs)))  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_along)  #179 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def dus(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #184 (line in Coconut source)
    """
    dus :: (Functor f, Num a) => (forall s. f (AD s (Tower a)) -> AD s (Tower a)) -> f [a] -> [a]
    -- all of the derivatives of func as its variables change with time, given
    --  each variable's own: [value, velocity, acceleration, ...]
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(derivatives)(*_through(func, xs))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dus)  #184 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def dus0(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> _coconut.typing.Iterable[T.Any]:  #193 (line in Coconut source)
    """
    dus0 :: (Functor f, Num a) => (forall s. f (AD s (Tower a)) -> AD s (Tower a)) -> f [a] -> [a]
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_padded)(dus(func, xs))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dus0)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def dusF(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #200 (line in Coconut source)
    """
    dusF :: (Functor f, Functor g, Num a) => (forall s. f (AD s (Tower a)) -> g (AD s (Tower a))) -> f [a] -> g [a]
    """  #203 (line in Coconut source)
    _coconut_where_level_4, _coconut_where_ys_2 = _through(func, xs)  #205 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(_coconut_partial(derivatives, _coconut_where_level_4), _coconut_where_ys_2)  #204 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(dusF)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def dus0F(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #208 (line in Coconut source)
    """
    dus0F :: (Functor f, Functor g, Num a) => (forall s. f (AD s (Tower a)) -> g (AD s (Tower a))) -> f [a] -> g [a]
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_padded, dusF(func, xs))  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dus0F)  #208 (line in Coconut source)


def _through(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> (_coconut.typing.Tuple[int, T.Any]):  #215 (line in Coconut source)
    _coconut_where_level_5, _coconut_where_numbers_0 = towers([list(x) for x in toList(xs)])  #217 (line in Coconut source)


# Several variables:


    return (_coconut_where_level_5, func(_filled(xs, _coconut_where_numbers_0)))  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_through)  #215 (line in Coconut source)


def _filled(like: T.Any, items: T.List[T.Any]) -> T.Any:  #223 (line in Coconut source)
    """A structure like another one, with other items, in order."""  #224 (line in Coconut source)
    return mapAccumL((lambda i, _: (i + 1, items[i])), 0, like)[1]  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_filled)  #223 (line in Coconut source)


def _nth(func: _coconut.typing.Callable[[T.Any], T.Any], i: int) -> _coconut.typing.Callable[[T.Any], T.Any]:  #228 (line in Coconut source)
    """The function that gives one of the numbers that func does."""  #229 (line in Coconut source)
    return lambda xs: list(toList(func(xs)))[i]  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nth)  #228 (line in Coconut source)


def _backward(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> (_coconut.typing.Tuple[_coconut.typing.Callable[[T.Any], (_coconut.typing.Tuple[T.Any, T.List[T.Any]])], T.Any]):  #233 (line in Coconut source)
    """func's result, and what finds a number of it and its derivatives by xs."""  #234 (line in Coconut source)
    _coconut_where_plain_0 = list(toList(xs))  #236 (line in Coconut source)
    _coconut_where_level_6, _coconut_where_numbers_1 = variables(_coconut_where_plain_0)  #237 (line in Coconut source)


    return (_coconut_partial(sensitivities, _coconut_where_level_6, _coconut_where_plain_0), func(_filled(xs, _coconut_where_numbers_1)))  #235 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_backward)  #233 (line in Coconut source)


def grad(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #240 (line in Coconut source)
    """
    grad :: (Traversable f, Num a) => (forall s. f (AD s (Sparse a)) -> AD s (Sparse a)) -> f a -> f a
    -- the derivative by each variable: grad((def ([x, y, z]) => x * y + z), [1, 2, 3]) == [2, 1, 1]
    """  #244 (line in Coconut source)
    return grad_(func, xs)[1]  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grad)  #240 (line in Coconut source)


def grad_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #248 (line in Coconut source)
    """
    grad' :: (Traversable f, Num a) => (forall s. f (AD s (Sparse a)) -> AD s (Sparse a)) -> f a -> (a, f a)
    -- func(xs), and the gradient
    """  #252 (line in Coconut source)
    _coconut_where_derive_0, _coconut_where_result_0 = _backward(func, xs)  #254 (line in Coconut source)
    _coconut_where_y_0, _coconut_where_dys_0 = _coconut_where_derive_0(_coconut_where_result_0)  #255 (line in Coconut source)


    return (_coconut_where_y_0, _filled(xs, _coconut_where_dys_0))  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(grad_)  #248 (line in Coconut source)


def gradWith(  #258 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #259 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #260 (line in Coconut source)
    xs: T.Any  #261 (line in Coconut source)
    ) -> T.Any:  #262 (line in Coconut source)
    """
    gradWith :: (Traversable f, Num a) => (a -> a -> b) -> (forall s. f (AD s (Sparse a)) -> AD s (Sparse a)) -> f a -> f b
    -- each variable combined with the derivative by it:
    --  gradWith(((x, dx) => x - 0.1 * dx), loss, xs) is a step downhill
    """  #267 (line in Coconut source)
    return gradWith_(combine, func, xs)[1]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradWith)  #258 (line in Coconut source)


def gradWith_(combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any], func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #271 (line in Coconut source)
    """
    gradWith' :: (Traversable f, Num a) => (a -> a -> b) -> (forall s. f (AD s (Sparse a)) -> AD s (Sparse a)) -> f a -> (a, f b)
    """  #274 (line in Coconut source)
    _coconut_where_derive_1, _coconut_where_result_1 = _backward(func, xs)  #276 (line in Coconut source)
    _coconut_where_y_1, _coconut_where_dys_1 = _coconut_where_derive_1(_coconut_where_result_1)  #277 (line in Coconut source)


    return (_coconut_where_y_1, _filled(xs, list(map(combine, toList(xs), _coconut_where_dys_1))))  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(gradWith_)  #271 (line in Coconut source)


@_coconut_tco  #280 (line in Coconut source)
def grads(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> Cofree[T.Any]:  #280 (line in Coconut source)
    """
    grads :: (Traversable f, Num a) => (forall s. f (AD s (Sparse a)) -> AD s (Sparse a)) -> f a -> Cofree f a
    -- func(xs), and below it, at each variable, the same for the derivative by
    --  it, and so on for all of the orders, as they're looked at
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of(Cofree.lazy)(func(xs), lambda: _filled(xs, [  #286 (line in Coconut source)
        grads(_nth(_coconut_partial(grad, func), i), xs) for i, _ in enumerate(toList(xs))]))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(grads)  #280 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def jacobian(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #291 (line in Coconut source)
    """
    jacobian :: (Traversable f, Functor g, Num a) => (forall s. f (AD s (Sparse a)) -> g (AD s (Sparse a))) -> f a -> g (f a)
    -- the gradient of each number that func gives
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), jacobian_(func, xs))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobian)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def jacobian_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #299 (line in Coconut source)
    """
    jacobian' :: (Traversable f, Functor g, Num a) => (forall s. f (AD s (Sparse a)) -> g (AD s (Sparse a))) -> f a -> g (a, f a)
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(jacobianWith_)((lambda _, dx: dx), func, xs)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobian_)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def jacobianWith(  #306 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #307 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #308 (line in Coconut source)
    xs: T.Any  #309 (line in Coconut source)
    ) -> T.Any:  #310 (line in Coconut source)
    """
    jacobianWith :: (Traversable f, Functor g, Num a) => (a -> a -> b) -> (forall s. f (AD s (Sparse a)) -> g (AD s (Sparse a))) -> f a -> g (f b)
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), jacobianWith_(combine, func, xs))  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobianWith)  #306 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def jacobianWith_(  #317 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #318 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #319 (line in Coconut source)
    xs: T.Any  #320 (line in Coconut source)
    ) -> T.Any:  #321 (line in Coconut source)
    """
    jacobianWith' :: (Traversable f, Functor g, Num a) => (a -> a -> b) -> (forall s. f (AD s (Sparse a)) -> g (AD s (Sparse a))) -> f a -> g (a, f b)
    """  #324 (line in Coconut source)
    _coconut_where_derive_2, _coconut_where_results_0 = _backward(func, xs)  #326 (line in Coconut source)

    def _coconut_where_row_0(result: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #328 (line in Coconut source)
        _coconut_where_y_2, _coconut_where_dys_2 = _coconut_where_derive_2(result)  #330 (line in Coconut source)


        return (_coconut_where_y_2, _filled(xs, list(map(combine, toList(xs), _coconut_where_dys_2))))  #329 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_row_0, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut})  #328 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(_coconut_where_row_0, _coconut_where_results_0)  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobianWith_)  #317 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def jacobians(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #333 (line in Coconut source)
    """
    jacobians :: (Traversable f, Functor g, Num a) => (forall s. f (AD s (Sparse a)) -> g (AD s (Sparse a))) -> f a -> g (Cofree f a)
    -- grads, for each number that func gives
    """  #337 (line in Coconut source)
    results = func(xs)  #338 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(results, [  #339 (line in Coconut source)
        grads(_nth(func, i), xs) for i, _ in enumerate(toList(results))])  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobians)  #333 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def jacobianT(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #344 (line in Coconut source)
    """
    jacobianT :: (Traversable f, Functor g, Num a) => (forall s. f (AD s (Forward a)) -> g (AD s (Forward a))) -> f a -> f (g a)
    -- the transpose of the jacobian: the derivatives of all of the numbers
    --  that func gives, by each variable
    """  #349 (line in Coconut source)
    return _coconut_tail_call_of(jacobianWithT)((lambda _, dx: dx), func, xs)  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobianT)  #344 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def jacobianWithT(  #353 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #354 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #355 (line in Coconut source)
    xs: T.Any  #356 (line in Coconut source)
    ) -> T.Any:  #357 (line in Coconut source)
    """
    jacobianWithT :: (Traversable f, Functor g, Num a) => (a -> a -> b) -> (forall s. f (AD s (Forward a)) -> g (AD s (Forward a))) -> f a -> f (g b)
    """  #360 (line in Coconut source)
    _coconut_where_plain_1 = list(toList(xs))  #365 (line in Coconut source)


# Second derivatives:


    return _coconut_tail_call_of(_filled)(xs, [  #361 (line in Coconut source)
        fmap(_coconut_partial(combine, x), duF(func, _filled(xs, [(y, 1 if i == j else 0) for j, y in enumerate(_coconut_where_plain_1)])))  #362 (line in Coconut source)
        for i, x in enumerate(_coconut_where_plain_1)])  #363 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(jacobianWithT)  #353 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def hessian(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #371 (line in Coconut source)
    """
    hessian :: (Traversable f, Num a) => (forall s. f (AD s (Sparse a)) -> AD s (Sparse a)) -> f a -> f (f a)
    -- the derivative by each variable of the derivative by each variable
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(jacobian)(_coconut_partial(grad, func), xs)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hessian)  #371 (line in Coconut source)


def hessian_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #379 (line in Coconut source)
    """
    hessian' :: (Traversable f, Num a) => (forall s. f (AD s (Sparse a)) -> AD s (Sparse a)) -> f a -> (a, f (a, f a))
    -- func(xs), and at each variable, the derivative by it, with its gradient
    """  #383 (line in Coconut source)
    return (func(xs), jacobian_(_coconut_partial(grad, func), xs))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hessian_)  #379 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def hessianF(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #387 (line in Coconut source)
    """
    hessianF :: (Traversable f, Functor g, Num a) => (forall s. f (AD s (Sparse a)) -> g (AD s (Sparse a))) -> f a -> g (f (f a))
    """  #390 (line in Coconut source)
    if TYPE_CHECKING:  #391 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(fmap(_coconut.operator.itemgetter((1)), below)) for [_coconut_wildcard, below] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #391 (line in Coconut source)
    else:  #391 (line in Coconut source)
        @_coconut_tco  #391 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #391 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #391 (line in Coconut source)
            _coconut_match_check_3 = False  #391 (line in Coconut source)
            if TYPE_CHECKING:  #391 (line in Coconut source)
                _coconut_match_set_name_below = _coconut_sentinel  #391 (line in Coconut source)
                below = _coconut_sentinel  #391 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #391 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #391 (line in Coconut source)
            if _coconut_match_args_len == 1:  #391 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #391 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_3) == 2):  #391 (line in Coconut source)
                    _coconut_match_set_name_below = _coconut_match_temp_3[1]  #391 (line in Coconut source)
                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                        _coconut_match_check_3 = True  #391 (line in Coconut source)
            if _coconut_match_check_3:  #391 (line in Coconut source)
                below = _coconut_match_set_name_below  #391 (line in Coconut source)
            if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #391 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'\\fmap((def ((_, below)) => \\fmap(.[1], below)), hessianF_(func, xs))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #391 (line in Coconut source)
            if _coconut_match_check_3 is False:  #391 (line in Coconut source)
                raise _coconut_FunctionMatchError('\\fmap((def ((_, below)) => \\fmap(.[1], below)), hessianF_(func, xs))', _coconut_match_args, _coconut_match_kwargs)  #391 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), below)  #391 (line in Coconut source)

    return _coconut_tail_call_of(fmap)((((lambda _coconut_lambda_arg_0: ([(fmap(_coconut.operator.itemgetter((1)), below)) for [_coconut_wildcard, below] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), hessianF_(func, xs))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hessianF)  #387 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def hessianF_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #394 (line in Coconut source)
    """
    hessianF' :: (Traversable f, Functor g, Num a) => (forall s. f (AD s (Sparse a)) -> g (AD s (Sparse a))) -> f a -> g (a, f (a, f a))
    """  #397 (line in Coconut source)
    results = func(xs)  #398 (line in Coconut source)
    return _coconut_tail_call_of(_filled)(results, [  #399 (line in Coconut source)
        hessian_(_nth(func, i), xs) for i, _ in enumerate(toList(results))])  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hessianF_)  #394 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def hessianProduct(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #404 (line in Coconut source)
    """
    hessianProduct :: (Traversable f, Num a) => (forall s. f (AD s (On (Reverse s (Forward a)))) -> AD s (On (Reverse s (Forward a)))) -> f (a, a) -> f a
    -- the hessian times a vector, without working out the hessian, given (x,
    --  the vector's component) for each variable
    """  #409 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut.operator.itemgetter((1)), hessianProduct_(func, xs))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hessianProduct)  #404 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def hessianProduct_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #413 (line in Coconut source)
    """
    hessianProduct' :: (Traversable f, Num a) => (forall s. f (AD s (On (Reverse s (Forward a)))) -> AD s (On (Reverse s (Forward a)))) -> f (a, a) -> f (a, a)
    -- the gradient, and the hessian times the vector
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(duF_)(_coconut_partial(grad, func), xs)  #418 (line in Coconut source)


# For functions of several arguments:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hessianProduct_)  #413 (line in Coconut source)


def vgrad(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., T.Tuple[T.Any, ...]]:  #424 (line in Coconut source)
    """
    vgrad :: Grad i o o' a => i -> o
    -- grad, for a function that takes its variables as arguments:
    --  vgrad((x, y) => x * y)(3, 2) == (2, 3)
    """  #429 (line in Coconut source)
    return lambda *xs: grad((lambda ys: func(*ys)), xs)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vgrad)  #424 (line in Coconut source)


def vgrad_(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., (_coconut.typing.Tuple[T.Any, T.Any])]:  #433 (line in Coconut source)
    """
    vgrad' :: Grad i o o' a => i -> o'
    """  #436 (line in Coconut source)
    return lambda *xs: grad_((lambda ys: func(*ys)), xs)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vgrad_)  #433 (line in Coconut source)


def vgrads(func: _coconut.typing.Callable[..., T.Any]) -> _coconut.typing.Callable[..., Cofree[T.Any]]:  #440 (line in Coconut source)
    """
    vgrads :: Grads i o a => i -> o
    """  #443 (line in Coconut source)
    return lambda *xs: grads((lambda ys: func(*ys)), xs)  #444 (line in Coconut source)


# Jets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(vgrads)  #440 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #450 (line in Coconut source)
class Jet(LazyTail[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #450 (line in Coconut source)
    """
    data Jet f a = a :- Jet f (f a)
    -- a value, all of its first derivatives, all of its second ones, and so on:
    --  jet(grads(f, xs)).tail.tail.head is the hessian
    """  #455 (line in Coconut source)


def headJet(j: Jet[T.Any]) -> T.Any:  #458 (line in Coconut source)
    """
    headJet :: Jet f a -> a
    """  #461 (line in Coconut source)
    return j.head  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headJet)  #458 (line in Coconut source)


def tailJet(j: Jet[T.Any]) -> Jet[T.Any]:  #465 (line in Coconut source)
    """
    tailJet :: Jet f a -> Jet f (f a)
    """  #468 (line in Coconut source)
    return j.tail  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailJet)  #465 (line in Coconut source)


@_coconut_tco  #472 (line in Coconut source)
def jet(w: Cofree[T.Any]) -> Jet[T.Any]:  #472 (line in Coconut source)
    """
    jet :: Functor f => Cofree f a -> Jet f a
    -- by order, rather than by variable
    """  #476 (line in Coconut source)
    return _coconut_tail_call_of(_jet_below)(ident, w)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jet)  #472 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _jet_below(over_layers: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any]], _coconut.typing.Callable[[T.Any], T.Any]], w: T.Any) -> Jet[T.Any]:  #480 (line in Coconut source)
    """The jet of the cofrees below a number of layers, which over_layers maps a function over."""  #481 (line in Coconut source)
    return _coconut_tail_call_of(Jet.lazy)(  #482 (line in Coconut source)
        over_layers(((lambda _coconut_obj: _coconut_obj.head) if TYPE_CHECKING else _coconut.operator.attrgetter("head")))(w),  #483 (line in Coconut source)
        lambda: _jet_below((lambda func: over_layers(_coconut_partial(fmap, func))), over_layers(((lambda _coconut_obj: _coconut_obj.tail) if TYPE_CHECKING else _coconut.operator.attrgetter("tail")))(w)))  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_jet_below)  #480 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def unjet(j: Jet[T.Any]) -> Cofree[T.Any]:  #488 (line in Coconut source)
    """
    unjet :: Representable f => Jet f a -> Cofree f a
    -- jet's inverse
    """  #492 (line in Coconut source)
    return _coconut_tail_call_of(_unjet)(j, [])  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unjet)  #488 (line in Coconut source)


@_coconut_tco  #496 (line in Coconut source)
def _unjet(j: Jet[T.Any], path: T.List[int]) -> Cofree[T.Any]:  #496 (line in Coconut source)
    @_coconut_tco  #497 (line in Coconut source)
    def tail() -> T.Any:  #497 (line in Coconut source)
        below = _followed(j.tail, path)  #498 (line in Coconut source)
        return _coconut_tail_call_of(_filled)(  #499 (line in Coconut source)
            below, [_unjet(j, path + [i,]) for i, _ in enumerate(toList(below))])  #500 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail, None, lambda: {"T": lambda: T})  #497 (line in Coconut source)


    return _coconut_tail_call_of(Cofree.lazy)(_followed(j, path), tail)  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unjet)  #496 (line in Coconut source)


def _followed(j: Jet[T.Any], path: T.List[int]) -> T.Any:  #506 (line in Coconut source)
    """What's at a path (the places of variables), in the order of derivatives that has paths of its length."""  #507 (line in Coconut source)
    _coconut_where_level_7 = reduce((lambda tail, _: tail.tail), path, j)  #509 (line in Coconut source)


    return reduce((lambda xs, i: ((list)(toList(xs)))[i]), path, _coconut_where_level_7.head)  #508 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_followed)  #506 (line in Coconut source)


__all__ = [  #512 (line in Coconut source)
    "auto",  #513 (line in Coconut source)
    "diff",  #514 (line in Coconut source)
    "diff_",  #515 (line in Coconut source)
    "diffF",  #516 (line in Coconut source)
    "diffF_",  #517 (line in Coconut source)
    "diffs",  #518 (line in Coconut source)
    "diffs0",  #519 (line in Coconut source)
    "diffsF",  #520 (line in Coconut source)
    "diffs0F",  #521 (line in Coconut source)
    "taylor",  #522 (line in Coconut source)
    "taylor0",  #523 (line in Coconut source)
    "maclaurin",  #524 (line in Coconut source)
    "maclaurin0",  #525 (line in Coconut source)
    "du",  #526 (line in Coconut source)
    "du_",  #527 (line in Coconut source)
    "duF",  #528 (line in Coconut source)
    "duF_",  #529 (line in Coconut source)
    "dus",  #530 (line in Coconut source)
    "dus0",  #531 (line in Coconut source)
    "dusF",  #532 (line in Coconut source)
    "dus0F",  #533 (line in Coconut source)
    "grad",  #534 (line in Coconut source)
    "grad_",  #535 (line in Coconut source)
    "gradWith",  #536 (line in Coconut source)
    "gradWith_",  #537 (line in Coconut source)
    "grads",  #538 (line in Coconut source)
    "jacobian",  #539 (line in Coconut source)
    "jacobian_",  #540 (line in Coconut source)
    "jacobianWith",  #541 (line in Coconut source)
    "jacobianWith_",  #542 (line in Coconut source)
    "jacobians",  #543 (line in Coconut source)
    "jacobianT",  #544 (line in Coconut source)
    "jacobianWithT",  #545 (line in Coconut source)
    "hessian",  #546 (line in Coconut source)
    "hessian_",  #547 (line in Coconut source)
    "hessianF",  #548 (line in Coconut source)
    "hessianF_",  #549 (line in Coconut source)
    "hessianProduct",  #550 (line in Coconut source)
    "hessianProduct_",  #551 (line in Coconut source)
    "vgrad",  #552 (line in Coconut source)
    "vgrad_",  #553 (line in Coconut source)
    "vgrads",  #554 (line in Coconut source)
    "Jet",  #555 (line in Coconut source)
    "headJet",  #556 (line in Coconut source)
    "tailJet",  #557 (line in Coconut source)
    "jet",  #558 (line in Coconut source)
    "unjet",  #559 (line in Coconut source)
    "AD"]  #560 (line in Coconut source)
