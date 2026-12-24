#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x34143902

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/Data/Foldable1.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Foldable1: folds over non-empty structures, which need no starting
value (a Semigroup is enough for fold1 and foldMap1).

Haskell's types rule out empty structures; here an empty one raises
ErrorCall.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #9 (line in Coconut source)

from prelude.base.types import Ord  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.classes import mappend  #12 (line in Coconut source)
from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.foldable import toList  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.foldable import foldrM  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.foldable import foldlM  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.foldable import maximumBy  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.base.foldable import minimumBy  # NOQA (re-exported)  #13 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #14 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #17 (line in Coconut source)

def _elements(name: str, xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #17 (line in Coconut source)
    """The elements of xs, which mustn't be empty."""  #18 (line in Coconut source)
    return (lambda ys: ys if ys else error(f"Data.Foldable1.{name}: empty structure"))((tuple)(toList(xs)))  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_elements)  #17 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #22 (line in Coconut source)
_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #22 (line in Coconut source)

def foldMap1(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_S_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> _coconut_typevar_S_0:  #22 (line in Coconut source)
    """
    foldMap1 :: (Foldable1 t, Semigroup s) => (a -> s) -> t a -> s
    """  #25 (line in Coconut source)
    return (  #26 (line in Coconut source)
        (reduce)(lambda acc, x: mappend(x, acc),  #30 (line in Coconut source)
        (map)(func,  #29 (line in Coconut source)
        (reversed)(  #28 (line in Coconut source)
        _elements("foldMap1", xs)))))  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap1)  #22 (line in Coconut source)


foldMap1_ = foldMap1  # foldMap1' (evaluation is already strict)  #34 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #37 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def fold1(xs: _coconut.typing.Iterable[_coconut_typevar_S_1]) -> _coconut_typevar_S_1:  #37 (line in Coconut source)
    """
    fold1 :: (Foldable1 t, Semigroup m) => t m -> m
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(foldMap1)(ident, xs)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1)  #37 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #44 (line in Coconut source)

def toNonEmpty(xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> NonEmpty[_coconut_typevar_A_2]:  #44 (line in Coconut source)
    """
    toNonEmpty :: Foldable1 t => t a -> NonEmpty a
    """  #47 (line in Coconut source)
    return (lambda ys: NonEmpty(ys[0], list(ys[1:])))(_elements("toNonEmpty", xs))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toNonEmpty)  #44 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #51 (line in Coconut source)

def head(xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_A_3:  #51 (line in Coconut source)
    """
    head :: Foldable1 t => t a -> a
    """  #54 (line in Coconut source)
    return _elements("head", xs)[0]  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #51 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #58 (line in Coconut source)

def last(xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #58 (line in Coconut source)
    """
    last :: Foldable1 t => t a -> a
    """  #61 (line in Coconut source)
    return _elements("last", xs)[-1]  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #58 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", bound='Ord', infer_variance=True)  #65 (line in Coconut source)

def maximum(xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #65 (line in Coconut source)
    """
    maximum :: (Foldable1 t, Ord a) => t a -> a
    """  #68 (line in Coconut source)
    return (max)(_elements("maximum", xs))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #65 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", bound='Ord', infer_variance=True)  #72 (line in Coconut source)

def minimum(xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> _coconut_typevar_A_6:  #72 (line in Coconut source)
    """
    minimum :: (Foldable1 t, Ord a) => t a -> a
    """  #75 (line in Coconut source)
    return (min)(_elements("minimum", xs))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #72 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #79 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #79 (line in Coconut source)

def foldrMap1(func: _coconut.typing.Callable[[_coconut_typevar_A_7], _coconut_typevar_B_0], step: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_0], _coconut_typevar_B_0], xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> _coconut_typevar_B_0:  #79 (line in Coconut source)
    """
    foldrMap1 :: Foldable1 t => (a -> b) -> (a -> b -> b) -> t a -> b
    -- maps the last element with func, then folds the rest into it from
    --  the right with step
    """  #84 (line in Coconut source)
    return (lambda ys: (_coconut_complex_partial(reduce, {0: lambda acc, x: step(x, acc), 2: func(ys[-1])}, 3, ()))((reversed)(ys[:-1])))(_elements("foldrMap1", xs))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrMap1)  #79 (line in Coconut source)


foldrMap1_ = foldrMap1  #88 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #91 (line in Coconut source)

def foldlMap1(func: _coconut.typing.Callable[[_coconut_typevar_A_8], _coconut_typevar_B_1], step: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_8], _coconut_typevar_B_1], xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> _coconut_typevar_B_1:  #91 (line in Coconut source)
    """
    foldlMap1 :: Foldable1 t => (a -> b) -> (b -> a -> b) -> t a -> b
    -- maps the first element with func, then folds the rest into it from
    --  the left with step
    """  #96 (line in Coconut source)
    return (lambda ys: reduce(step, ys[1:], func(ys[0])))(_elements("foldlMap1", xs))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlMap1)  #91 (line in Coconut source)


foldlMap1_ = foldlMap1  #100 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #103 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def foldr1(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_A_9], _coconut_typevar_A_9], xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #103 (line in Coconut source)
    """
    foldr1 :: Foldable1 t => (a -> a -> a) -> t a -> a
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(foldrMap1)(ident, func, xs)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #103 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #110 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[_coconut_typevar_A_10, _coconut_typevar_A_10], _coconut_typevar_A_10], xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #110 (line in Coconut source)
    """
    foldl1 :: Foldable1 t => (a -> a -> a) -> t a -> a
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(foldlMap1)(ident, func, xs)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #110 (line in Coconut source)


foldr1_ = foldr1  #117 (line in Coconut source)
foldl1_ = foldl1  #118 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #121 (line in Coconut source)
def intercalate1(sep: _coconut_typevar_S_2, xs: _coconut.typing.Iterable[_coconut_typevar_S_2]) -> _coconut_typevar_S_2:  #121 (line in Coconut source)
    """
    intercalate1 :: (Foldable1 t, Semigroup m) => m -> t m -> m
    -- e.g. intercalate1(", ", ["a", "b", "c"]) == "a, b, c"
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(foldr1)(lambda x, acc: mappend(x, mappend(sep, acc)), xs)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intercalate1)  #121 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #129 (line in Coconut source)

def foldrM1(func: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_A_11], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> T.Any:  #129 (line in Coconut source)
    """
    foldrM1 :: (Foldable1 t, Monad m) => (a -> a -> m a) -> t a -> m a
    """  #132 (line in Coconut source)
    return (lambda ys: foldrM(func, ys[-1], ys[:-1]))(_elements("foldrM1", xs))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM1)  #129 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #136 (line in Coconut source)

def foldlM1(func: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_A_12], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> T.Any:  #136 (line in Coconut source)
    """
    foldlM1 :: (Foldable1 t, Monad m) => (a -> a -> m a) -> t a -> m a
    """  #139 (line in Coconut source)
    return (lambda ys: foldlM(func, ys[0], ys[1:]))(_elements("foldlM1", xs))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM1)  #136 (line in Coconut source)


_coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #143 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #143 (line in Coconut source)

def foldrMapM1(func: _coconut.typing.Callable[[_coconut_typevar_A_13], T.Any], step: _coconut.typing.Callable[[_coconut_typevar_A_13, _coconut_typevar_B_2], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> T.Any:  #143 (line in Coconut source)
    """
    foldrMapM1 :: (Foldable1 t, Monad m) => (a -> m b) -> (a -> b -> m b) -> t a -> m b
    """  #146 (line in Coconut source)
    return (lambda ys: (bind)(func(ys[-1]), (lambda z: foldrM(step, z, ys[:-1]))))(_elements("foldrMapM1", xs))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrMapM1)  #143 (line in Coconut source)


_coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #150 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #150 (line in Coconut source)

def foldlMapM1(func: _coconut.typing.Callable[[_coconut_typevar_A_14], T.Any], step: _coconut.typing.Callable[[_coconut_typevar_B_3, _coconut_typevar_A_14], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> T.Any:  #150 (line in Coconut source)
    """
    foldlMapM1 :: (Foldable1 t, Monad m) => (a -> m b) -> (b -> a -> m b) -> t a -> m b
    """  #153 (line in Coconut source)
    return (lambda ys: (bind)(func(ys[0]), (lambda z: foldlM(step, z, ys[1:]))))(_elements("foldlMapM1", xs))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlMapM1)  #150 (line in Coconut source)


__all__ = [  #157 (line in Coconut source)
    "foldMap1",  #158 (line in Coconut source)
    "foldMap1_",  #159 (line in Coconut source)
    "fold1",  #160 (line in Coconut source)
    "toNonEmpty",  #161 (line in Coconut source)
    "head",  #162 (line in Coconut source)
    "last",  #163 (line in Coconut source)
    "maximum",  #164 (line in Coconut source)
    "minimum",  #165 (line in Coconut source)
    "foldrMap1",  #166 (line in Coconut source)
    "foldrMap1_",  #167 (line in Coconut source)
    "foldlMap1",  #168 (line in Coconut source)
    "foldlMap1_",  #169 (line in Coconut source)
    "foldr1",  #170 (line in Coconut source)
    "foldl1",  #171 (line in Coconut source)
    "foldr1_",  #172 (line in Coconut source)
    "foldl1_",  #173 (line in Coconut source)
    "intercalate1",  #174 (line in Coconut source)
    "foldrM1",  #175 (line in Coconut source)
    "foldlM1",  #176 (line in Coconut source)
    "foldrMapM1",  #177 (line in Coconut source)
    "foldlMapM1",  #178 (line in Coconut source)
    "maximumBy",  #179 (line in Coconut source)
    "minimumBy"]  #180 (line in Coconut source)
