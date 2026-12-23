#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x54f3394b

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Vector/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Vector (the vector package): boxed, immutable, Int-indexed arrays.

A Vector is a tuple, so indexing is O(1), slicing and len are built in,
and every function here returns a tuple (import the module qualified):

    import prelude.Data.Vector as V

    v = V.generate(5, (.**2))         # (0, 1, 4, 9, 16)
    V.index(v, 2) == 4                # (!); (!!) and (!?) from prelude work too
    V.update(v, [(0, 10)])            # (//): (10, 1, 4, 9, 16)
    V.ifoldl((acc, i, x) => acc + i * x, 0, v)

Data.Vector.Mutable has mutable vectors in ST and IO, and modify and
create here run ST code on them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



import builtins as _builtins  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Either  #21 (line in Coconut source)
from prelude.base.types import Ordering  #21 (line in Coconut source)
from prelude.base.types import Unit  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.base.types import gt  #21 (line in Coconut source)
from prelude.base.types import eq  #21 (line in Coconut source)
from prelude.base.types import compare  #21 (line in Coconut source)
from prelude.base.foldable import traverse  #22 (line in Coconut source)
from prelude.base.foldable import mapM_ as _mapM_  #22 (line in Coconut source)
from prelude.base.foldable import foldMap as _foldMap  #22 (line in Coconut source)
from prelude.base.foldable import sequenceA  #22 (line in Coconut source)
from prelude.base.foldable import sequence_ as _sequence_  #22 (line in Coconut source)
from prelude.Control.Monad import foldM as _foldM  #23 (line in Coconut source)
from prelude.base.classes import fmap  #24 (line in Coconut source)
from prelude.base.classes import pure  #24 (line in Coconut source)
from prelude.base.classes import bind  #24 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #25 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #26 (line in Coconut source)
from prelude.Data.List import groupBy as _groupBy  #27 (line in Coconut source)
from prelude.Data.Vector.Mutable import thaw  #28 (line in Coconut source)
from prelude.Data.Vector.Mutable import freeze  #28 (line in Coconut source)
from prelude.Data.Vector.Mutable import MVector  #28 (line in Coconut source)


A = T.TypeVar("A")  #31 (line in Coconut source)
B = T.TypeVar("B")  #32 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    Vector = _coconut.TypeAliasType("Vector", 'T.Tuple[_coconut_typevar_A_0, ...]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Vector = _coconut_type_alias('Vector', 'T.Tuple[_coconut_typevar_A_0, ...]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #34 (line in Coconut source)



# Construction:

#: empty :: Vector a
empty: Vector[T.Any] = ()  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


def singleton(x: A) -> Vector[A]:  #43 (line in Coconut source)
    return (x,)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #43 (line in Coconut source)


def replicate(n: int, x: A) -> Vector[A]:  #46 (line in Coconut source)
    return (x,) * max(0, n)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #46 (line in Coconut source)


def generate(n: int, func: _coconut.typing.Callable[[int], A]) -> Vector[A]:  #49 (line in Coconut source)
    """
    generate :: Int -> (Int -> a) -> Vector a
    """  #52 (line in Coconut source)
    return (  #53 (line in Coconut source)
        (tuple)(  #56 (line in Coconut source)
        (_builtins.map)(func,  #55 (line in Coconut source)
        range(n))))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #49 (line in Coconut source)


def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> Vector[A]:  #60 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> Vector a
    -- x, func(x), func(func(x)), ... (n of them)
    """  #64 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(iterate(func, x), _coconut.slice(None, max(0, n))))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #60 (line in Coconut source)


def unfoldr(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Vector[A]:  #68 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> Vector a
    """  #71 (line in Coconut source)
    return (tuple)(unfold(lambda b: (_from_maybe)(func(b)), seed))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #68 (line in Coconut source)


def unfoldrN(n: int, func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Vector[A]:  #75 (line in Coconut source)
    """
    unfoldrN :: Int -> (b -> Maybe (a, b)) -> b -> Vector a
    -- at most n elements
    """  #79 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(unfold(lambda b: (_from_maybe)(func(b)), seed), _coconut.slice(None, max(0, n))))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #75 (line in Coconut source)


def _from_maybe(m: Maybe[T.Any]) -> T.Any:  #83 (line in Coconut source)
    return m.x if (isinstance)(m, Just) else None  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #83 (line in Coconut source)


def unfoldrExactN(n: int, func: _coconut.typing.Callable[[B], (_coconut.typing.Tuple[A, B])], seed: B) -> Vector[A]:  #86 (line in Coconut source)
    """
    unfoldrExactN :: Int -> (b -> (a, b)) -> b -> Vector a
    """  #89 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(unfold(func, seed), _coconut.slice(None, max(0, n))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrExactN)  #86 (line in Coconut source)


def constructN(n: int, func: _coconut.typing.Callable[[Vector[A]], A]) -> Vector[A]:  #93 (line in Coconut source)
    """
    constructN :: Int -> (Vector a -> a) -> Vector a
    -- each element computed from the ones before it
    """  #97 (line in Coconut source)
    def _coconut_lambda_0(v: Vector[A]):  #98 (line in Coconut source)
        return v + (func(v),)  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Vector": lambda: Vector, "A": lambda: A})  #98 (line in Coconut source)



    return _coconut_iter_getitem(iterate((_coconut_lambda_0), ()), max(0, n))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructN)  #93 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def enumFromN(x: T.Any, n: int) -> Vector[T.Any]:  #101 (line in Coconut source)
    """
    enumFromN :: Num a => a -> Int -> Vector a
    -- x, x + 1, ... (n of them)
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(enumFromStepN)(x, 1, n)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromN)  #101 (line in Coconut source)


def enumFromStepN(x: T.Any, step: T.Any, n: int) -> Vector[T.Any]:  #109 (line in Coconut source)
    """
    enumFromStepN :: Num a => a -> a -> Int -> Vector a
    """  #112 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(iterate((_coconut_complex_partial(_coconut.operator.add, {1: step}, 2, ())), x), _coconut.slice(None, max(0, n))))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromStepN)  #109 (line in Coconut source)


def enumFromTo(x: int, y: int) -> Vector[int]:  #116 (line in Coconut source)
    return (tuple)(range(x, y + 1))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromTo)  #116 (line in Coconut source)


if TYPE_CHECKING:  #119 (line in Coconut source)
    def enumFromThenTo(x: int, x2: int, y: int) -> Vector[int]:  #119 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #119 (line in Coconut source)
else:  #119 (line in Coconut source)
    @_coconut_match_params('0 x, x2, y', {"x": 'int', "x2": 'int', "y": 'int', "return": 'Vector[int]'})  #119 (line in Coconut source)
    def enumFromThenTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #119 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #119 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #119 (line in Coconut source)

        if TYPE_CHECKING:  #119 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #119 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #119 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #119 (line in Coconut source)
        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_sentinel  #121 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #121 (line in Coconut source)
                x = _coconut_sentinel  #121 (line in Coconut source)
                x2 = _coconut_sentinel  #121 (line in Coconut source)
                y = _coconut_sentinel  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #121 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #121 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #121 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #121 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_1  #121 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                x = _coconut_match_set_name_x  #121 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #121 (line in Coconut source)
                y = _coconut_match_set_name_y  #121 (line in Coconut source)
                if x2 != x:  #121 (line in Coconut source)

                    return (tuple)(range(x, y + (1 if x2 > x else -1), x2 - x))  #121 (line in Coconut source)
                else:  #121 (line in Coconut source)
                    _coconut_match_check_0 = False  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #122 (line in Coconut source)
            if TYPE_CHECKING:  #122 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #122 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_sentinel  #122 (line in Coconut source)
                x = _coconut_sentinel  #122 (line in Coconut source)
                y = _coconut_sentinel  #122 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #122 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #122 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #122 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #122 (line in Coconut source)
                if not _coconut_match_kwargs:  #122 (line in Coconut source)
                    _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                x = _coconut_match_set_name_x  #122 (line in Coconut source)
                y = _coconut_match_set_name_y  #122 (line in Coconut source)
                if y < x:  #122 (line in Coconut source)

                    return ()  #122 (line in Coconut source)
                else:  #122 (line in Coconut source)
                    _coconut_match_check_0 = False  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #123 (line in Coconut source)
            if TYPE_CHECKING:  #123 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #123 (line in Coconut source)
            if _coconut_match_args_len == 3:  #123 (line in Coconut source)
                if not _coconut_match_kwargs:  #123 (line in Coconut source)
                    _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)

                raise ValueError("enumFromThenTo: infinite vector")  #124 (line in Coconut source)



        if _coconut_match_check_0 is False:  #119 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThenTo:', _coconut_match_args, _coconut_match_kwargs)  #119 (line in Coconut source)




def fromList(xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #127 (line in Coconut source)
    return tuple(xs)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #127 (line in Coconut source)


def fromListN(n: int, xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #130 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(xs, _coconut.slice(None, max(0, n))))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListN)  #130 (line in Coconut source)


def toList(v: Vector[A]) -> T.List[A]:  #133 (line in Coconut source)
    return list(v)  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #133 (line in Coconut source)


def cons(x: A, v: Vector[A]) -> Vector[A]:  #136 (line in Coconut source)
    return (x,) + tuple(v)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #136 (line in Coconut source)


def snoc(v: Vector[A], x: A) -> Vector[A]:  #139 (line in Coconut source)
    return tuple(v) + (x,)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #139 (line in Coconut source)


def append(v1: Vector[A], v2: Vector[A]) -> Vector[A]:  #142 (line in Coconut source)
    """
    (++) :: Vector a -> Vector a -> Vector a
    """  #145 (line in Coconut source)
    return tuple(v1) + tuple(v2)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #142 (line in Coconut source)


def concat(vs: _coconut.typing.Iterable[Vector[A]]) -> Vector[A]:  #149 (line in Coconut source)
    return ((tuple)(  #152 (line in Coconut source)
        (flatten)(vs)))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #149 (line in Coconut source)


def force(v: Vector[A]) -> Vector[A]:  #156 (line in Coconut source)
    return tuple(v)  #156 (line in Coconut source)


# Accessors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #156 (line in Coconut source)


def length(v: Vector[T.Any]) -> int:  #162 (line in Coconut source)
    return len(v)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #162 (line in Coconut source)


def null(v: Vector[T.Any]) -> bool:  #165 (line in Coconut source)
    return not v  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #165 (line in Coconut source)


def index(v: Vector[A], i: int) -> A:  #168 (line in Coconut source)
    """
    (!) :: Vector a -> Int -> a
    """  #171 (line in Coconut source)
    if not 0 <= i < len(v):  #172 (line in Coconut source)
        raise IndexError(f"index out of bounds {(i, len(v))}")  #173 (line in Coconut source)
    return v[i]  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #168 (line in Coconut source)


unsafeIndex = index  #177 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def indexMaybe(v: Vector[A], i: int) -> Maybe[A]:  #180 (line in Coconut source)
    """
    (!?) :: Vector a -> Int -> Maybe a
    """  #183 (line in Coconut source)
    if 0 <= i < len(v):  #184 (line in Coconut source)
        return _coconut_tail_call_of(Just)(v[i])  #184 (line in Coconut source)
    return nothing  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def head(v: Vector[A]) -> A:  #187 (line in Coconut source)
    return _coconut_tail_call_of(index)(v, 0)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #187 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def last(v: Vector[A]) -> A:  #190 (line in Coconut source)
    return _coconut_tail_call_of(index)(v, len(v) - 1)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #190 (line in Coconut source)


def slice(i: int, n: int, v: Vector[A]) -> Vector[A]:  #193 (line in Coconut source)
    """
    slice :: Int -> Int -> Vector a -> Vector a
    -- the n elements starting at index i
    """  #197 (line in Coconut source)
    if i < 0 or n < 0 or i + n > len(v):  #198 (line in Coconut source)
        raise IndexError(f"slice: invalid slice {(i, n, len(v))}")  #199 (line in Coconut source)
    return tuple(v[i:i + n])  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #193 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def init(v: Vector[A]) -> Vector[A]:  #203 (line in Coconut source)
    if v:  #203 (line in Coconut source)
        return _coconut_tail_call_of(slice)(0, len(v) - 1, v)  #203 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("init")  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def tail(v: Vector[A]) -> Vector[A]:  #206 (line in Coconut source)
    if v:  #206 (line in Coconut source)
        return _coconut_tail_call_of(slice)(1, len(v) - 1, v)  #206 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("tail")  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #206 (line in Coconut source)


def _empty_error(name: str) -> T.NoReturn:  #209 (line in Coconut source)
    raise IndexError(f"{name}: empty vector")  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty_error)  #209 (line in Coconut source)


def take(n: int, v: Vector[A]) -> Vector[A]:  #213 (line in Coconut source)
    return tuple(v[:max(0, n)])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #213 (line in Coconut source)


def drop(n: int, v: Vector[A]) -> Vector[A]:  #216 (line in Coconut source)
    return tuple(v[max(0, n):])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #216 (line in Coconut source)


def splitAt(n: int, v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #219 (line in Coconut source)
    return (take(n, v), drop(n, v))  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #219 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def uncons(v: Vector[A]) -> Maybe[(_coconut.typing.Tuple[A, Vector[A]])]:  #222 (line in Coconut source)
    if v:  #222 (line in Coconut source)
        return _coconut_tail_call_of(Just)((v[0], tuple(v[1:])))  #222 (line in Coconut source)
    return nothing  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #222 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def unsnoc(v: Vector[A]) -> Maybe[(_coconut.typing.Tuple[Vector[A], A])]:  #225 (line in Coconut source)
    if v:  #225 (line in Coconut source)
        return _coconut_tail_call_of(Just)((tuple(v[:-1]), v[-1]))  #225 (line in Coconut source)
    return nothing  #225 (line in Coconut source)


# Updates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #225 (line in Coconut source)


def update(v: Vector[A], updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, A])]) -> Vector[A]:  #231 (line in Coconut source)
    """
    (//) :: Vector a -> [(Int, a)] -> Vector a
    -- v with the elements at the given indices replaced (later ones win)
    """  #235 (line in Coconut source)
    _coconut_where_new_0 = dict(_checked(len(v), updates))  #237 (line in Coconut source)


    return tuple((_coconut_where_new_0.get(i, x) for i, x in enumerate(v)))  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #231 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _checked(n: int, updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, T.Any])]) -> T.Iterator[(_coconut.typing.Tuple[int, T.Any])]:  #240 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(_coconut_partial(_check_index, n), updates)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #240 (line in Coconut source)


def _check_index(n: int, update: (_coconut.typing.Tuple[int, T.Any])) -> (_coconut.typing.Tuple[int, T.Any]):  #244 (line in Coconut source)
    if not 0 <= update[0] < n:  #245 (line in Coconut source)
        raise IndexError(f"index out of bounds {(update[0], n)}")  #246 (line in Coconut source)
    return update  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_index)  #244 (line in Coconut source)


def accum(func: _coconut.typing.Callable[[A, B], A], v: Vector[A], updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, B])]) -> Vector[A]:  #250 (line in Coconut source)
    """
    accum :: (a -> b -> a) -> Vector a -> [(Int, b)] -> Vector a
    -- each element combined with the values given for its index, in order
    """  #254 (line in Coconut source)
    _coconut_where_by_index_0 = (collectby)(_coconut.operator.itemgetter((0)), _checked(len(v), updates), value_func=_coconut.operator.itemgetter((1)))  #256 (line in Coconut source)


    return tuple((reduce(func, _coconut_where_by_index_0.get(i, ()), x) for i, x in enumerate(v)))  #255 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #250 (line in Coconut source)


accumulate = accum  #259 (line in Coconut source)


def reverse(v: Vector[A]) -> Vector[A]:  #262 (line in Coconut source)
    return tuple(v[::-1])  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #262 (line in Coconut source)


def backpermute(v: Vector[A], indices: _coconut.typing.Iterable[int]) -> Vector[A]:  #265 (line in Coconut source)
    """
    backpermute :: Vector a -> Vector Int -> Vector a
    -- the elements of v at the indices, in order
    """  #269 (line in Coconut source)
    return (  #270 (line in Coconut source)
        (tuple)(  #273 (line in Coconut source)
        (_builtins.map)(_coconut_partial(index, v), indices)))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpermute)  #265 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def modify(action: _coconut.typing.Callable[[MVector], T.Any], v: Vector[A]) -> Vector[A]:  #277 (line in Coconut source)
    """
    modify :: (forall s. MVector s a -> ST s ()) -> Vector a -> Vector a
    -- runs action on a mutable copy of v
    """  #281 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(thaw(v), (lambda mv: (bind)(action(mv), (lambda _: freeze(mv))))))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #277 (line in Coconut source)


@_coconut_tco  #285 (line in Coconut source)
def create(st: T.Any) -> Vector[T.Any]:  #285 (line in Coconut source)
    """
    create :: (forall s. ST s (MVector s a)) -> Vector a
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(st, freeze))  #289 (line in Coconut source)


# Elementwise operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #285 (line in Coconut source)


def map(func: _coconut.typing.Callable[[A], B], v: Vector[A]) -> Vector[B]:  #295 (line in Coconut source)
    return ((tuple)(  #298 (line in Coconut source)
        (_builtins.map)(func, v)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #295 (line in Coconut source)


def imap(func: _coconut.typing.Callable[[int, A], B], v: Vector[A]) -> Vector[B]:  #302 (line in Coconut source)
    """
    imap :: (Int -> a -> b) -> Vector a -> Vector b
    """  #305 (line in Coconut source)
    return (  #306 (line in Coconut source)
        (tuple)(  #310 (line in Coconut source)
        (starmap)(func,  #309 (line in Coconut source)
        (enumerate)(v))))  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imap)  #302 (line in Coconut source)


def concatMap(func: _coconut.typing.Callable[[A], Vector[B]], v: Vector[A]) -> Vector[B]:  #314 (line in Coconut source)
    return ((tuple)(  #318 (line in Coconut source)
        (flatten)(  #317 (line in Coconut source)
        (_builtins.map)(func, v))))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #314 (line in Coconut source)


def indexed(v: Vector[A]) -> Vector[(_coconut.typing.Tuple[int, A])]:  #322 (line in Coconut source)
    return ((tuple)(  #325 (line in Coconut source)
        (enumerate)(v)))  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexed)  #322 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #329 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Vector a -> m (Vector b)
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, tuple(v))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def imapM(func: _coconut.typing.Callable[[int, A], T.Any], v: Vector[A]) -> T.Any:  #336 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #336 (line in Coconut source)
    else:  #336 (line in Coconut source)
        @_coconut_tco  #336 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #336 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
            _coconut_match_check_1 = False  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #336 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #336 (line in Coconut source)
                i = _coconut_sentinel  #336 (line in Coconut source)
                x = _coconut_sentinel  #336 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
            if _coconut_match_args_len == 1:  #336 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #336 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #336 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_4[0]  #336 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[1]  #336 (line in Coconut source)
                    if not _coconut_match_kwargs:  #336 (line in Coconut source)
                        _coconut_match_check_1 = True  #336 (line in Coconut source)
            if _coconut_match_check_1:  #336 (line in Coconut source)
                i = _coconut_match_set_name_i  #336 (line in Coconut source)
                x = _coconut_match_set_name_x  #336 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #336 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def imapM(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = traverse((def ((i, x)) => func(i, x)), indexed(v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)
            if _coconut_match_check_1 is False:  #336 (line in Coconut source)
                raise _coconut_FunctionMatchError('def imapM(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = traverse((def ((i, x)) => func(i, x)), indexed(v))', _coconut_match_args, _coconut_match_kwargs)  #336 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #336 (line in Coconut source)

    return _coconut_tail_call_of(traverse)((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), indexed(v))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM)  #336 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def forM(v: Vector[A], func: _coconut.typing.Callable[[A], T.Any]) -> T.Any:  #339 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(func, v)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #339 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #342 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, v)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #342 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def forM_(v: Vector[A], func: _coconut.typing.Callable[[A], T.Any]) -> T.Any:  #345 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, v)  #345 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #345 (line in Coconut source)


def zipWith(  #351 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B], T.Any], v1: Vector[A], v2: Vector[B]  #352 (line in Coconut source)
    ) -> Vector[T.Any]:  #353 (line in Coconut source)
    return (tuple)(_builtins.map(func, v1, v2))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #351 (line in Coconut source)


def zipWith3(  #356 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], v1: Vector[T.Any], v2: Vector[T.Any], v3: Vector[T.Any]  #357 (line in Coconut source)
    ) -> Vector[T.Any]:  #358 (line in Coconut source)
    return (tuple)(_builtins.map(func, v1, v2, v3))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #356 (line in Coconut source)


def izipWith(func: _coconut.typing.Callable[[int, A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> Vector[T.Any]:  #362 (line in Coconut source)
    return (tuple)(_builtins.map(func, count(), v1, v2))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith)  #362 (line in Coconut source)


def zip(v1: Vector[A], v2: Vector[B]) -> Vector[(_coconut.typing.Tuple[A, B])]:  #366 (line in Coconut source)
    return (tuple)(_builtins.zip(v1, v2))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #366 (line in Coconut source)


def zip3(v1: Vector[T.Any], v2: Vector[T.Any], v3: Vector[T.Any]) -> Vector[T.Any]:  #369 (line in Coconut source)
    return (tuple)(_builtins.zip(v1, v2, v3))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #369 (line in Coconut source)


def unzip(v: Vector[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Vector[A], Vector[B]]):  #372 (line in Coconut source)
    return (tuple((p[0] for p in v)), tuple((p[1] for p in v)))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #372 (line in Coconut source)


def unzip3(v: Vector[T.Any]) -> (_coconut.typing.Tuple[Vector[T.Any], Vector[T.Any], Vector[T.Any]]):  #376 (line in Coconut source)
    return (tuple((p[0] for p in v)), tuple((p[1] for p in v)), tuple((p[2] for p in v)))  #377 (line in Coconut source)


# Filtering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #376 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #383 (line in Coconut source)
    return ((tuple)(  #386 (line in Coconut source)
        (_builtins.filter)(pred, v)))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #383 (line in Coconut source)


def ifilter(pred: _coconut.typing.Callable[[int, A], bool], v: Vector[A]) -> Vector[A]:  #390 (line in Coconut source)
    return tuple((x for i, x in enumerate(v) if pred(i, x)))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifilter)  #390 (line in Coconut source)


def mapMaybe(func: _coconut.typing.Callable[[A], Maybe[B]], v: Vector[A]) -> Vector[B]:  #393 (line in Coconut source)
    return tuple((m.x for m in _builtins.map(func, v) if (isinstance)(m, Just)))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #393 (line in Coconut source)


def imapMaybe(func: _coconut.typing.Callable[[int, A], Maybe[B]], v: Vector[A]) -> Vector[B]:  #397 (line in Coconut source)
    return tuple((m.x for m in starmap(func, enumerate(v)) if (isinstance)(m, Just)))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybe)  #397 (line in Coconut source)


def catMaybes(v: Vector[Maybe[A]]) -> Vector[A]:  #401 (line in Coconut source)
    return tuple((m.x for m in v if (isinstance)(m, Just)))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #401 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #404 (line in Coconut source)
    return ((tuple)(  #407 (line in Coconut source)
        (takewhile)(pred, v)))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #404 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #411 (line in Coconut source)
    return ((tuple)(  #414 (line in Coconut source)
        (dropwhile)(pred, v)))  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #411 (line in Coconut source)


def uniq(v: Vector[A]) -> Vector[A]:  #418 (line in Coconut source)
    """
    uniq :: Eq a => Vector a -> Vector a
    -- v without adjacent duplicates
    """  #422 (line in Coconut source)
    return tuple((x for i, x in enumerate(v) if i == 0 or x != v[i - 1]))  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniq)  #418 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #426 (line in Coconut source)
    return (tuple((x for x in v if pred(x))), tuple((x for x in v if not pred(x))))  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #426 (line in Coconut source)


@_coconut_tco  #430 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #430 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(takeWhile(pred, v)), v)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #430 (line in Coconut source)


@_coconut_tco  #433 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #433 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), v)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #433 (line in Coconut source)


def elem(x: A, v: Vector[A]) -> bool:  #436 (line in Coconut source)
    return x in v  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #436 (line in Coconut source)


def notElem(x: A, v: Vector[A]) -> bool:  #439 (line in Coconut source)
    return x not in v  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #439 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[A]:  #442 (line in Coconut source)
    return next((Just(x) for x in v if pred(x)), nothing)  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #442 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[int]:  #445 (line in Coconut source)
    return next(  #445 (line in Coconut source)
        (Just(i) for i, x in enumerate(v) if pred(x)), nothing)  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #445 (line in Coconut source)


def findIndices(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[int]:  #450 (line in Coconut source)
    return tuple((i for i, x in enumerate(v) if pred(x)))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #450 (line in Coconut source)


@_coconut_tco  #453 (line in Coconut source)
def elemIndex(x: A, v: Vector[A]) -> Maybe[int]:  #453 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(_coconut_partial((_coconut.operator.eq), x), v)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #453 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def elemIndices(x: A, v: Vector[A]) -> Vector[int]:  #456 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(_coconut_partial((_coconut.operator.eq), x), v)  #456 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #456 (line in Coconut source)


def foldl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> B:  #462 (line in Coconut source)
    return reduce(func, v, init)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #462 (line in Coconut source)


foldl_ = foldl  #465 (line in Coconut source)


@_coconut_tco  #468 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> A:  #468 (line in Coconut source)
    if v:  #468 (line in Coconut source)
        return reduce(func, v)  #468 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("foldl1")  #468 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #468 (line in Coconut source)


foldl1_ = foldl1  #471 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> B:  #474 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), v[::-1], init)  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #474 (line in Coconut source)


foldr_ = foldr  #477 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def foldr1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> A:  #480 (line in Coconut source)
    if v:  #481 (line in Coconut source)
        return reduce(lambda acc, x: func(x, acc), v[::-1])  #481 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("foldr1")  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #480 (line in Coconut source)


def ifoldl(func: _coconut.typing.Callable[[B, int, A], B], init: B, v: Vector[A]) -> B:  #485 (line in Coconut source)
    """
    ifoldl :: (a -> Int -> b -> a) -> a -> Vector b -> a
    """  #488 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(v), init)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldl)  #485 (line in Coconut source)


ifoldl_ = ifoldl  #492 (line in Coconut source)


def ifoldr(func: _coconut.typing.Callable[[int, A, B], B], init: B, v: Vector[A]) -> B:  #495 (line in Coconut source)
    """
    ifoldr :: (Int -> a -> b -> b) -> b -> Vector a -> b
    """  #498 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), tuple(enumerate(v))[::-1], init)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldr)  #495 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> bool:  #502 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(_builtins.map(pred, v))  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #502 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> bool:  #505 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(_builtins.map(pred, v))  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #505 (line in Coconut source)


@_coconut_tco  #508 (line in Coconut source)
def and_(v: Vector[bool]) -> bool:  #508 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(v)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #508 (line in Coconut source)


@_coconut_tco  #511 (line in Coconut source)
def or_(v: Vector[bool]) -> bool:  #511 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(v)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #511 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def sum(v: Vector[T.Any]) -> T.Any:  #514 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.sum)(v)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #514 (line in Coconut source)


def product(v: Vector[T.Any]) -> T.Any:  #517 (line in Coconut source)
    return reduce((_coconut.operator.mul), v, 1)  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #517 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def maximum(v: Vector[T.Any]) -> T.Any:  #520 (line in Coconut source)
    if v:  #520 (line in Coconut source)
        return max(v)  #520 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximum")  #520 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #520 (line in Coconut source)


@_coconut_tco  #523 (line in Coconut source)
def minimum(v: Vector[T.Any]) -> T.Any:  #523 (line in Coconut source)
    if v:  #523 (line in Coconut source)
        return min(v)  #523 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimum")  #523 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #523 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def maximumBy(cmp: T.Any, v: Vector[A]) -> A:  #526 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Vector a -> a
    -- the first of the maximal elements
    """  #530 (line in Coconut source)
    if v:  #531 (line in Coconut source)
        return reduce(lambda best, x: x if cmp(x, best) == gt else best, v)  #531 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximumBy")  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #526 (line in Coconut source)


@_coconut_tco  #534 (line in Coconut source)
def minimumBy(cmp: T.Any, v: Vector[A]) -> A:  #534 (line in Coconut source)
    if v:  #535 (line in Coconut source)
        return reduce(lambda best, x: x if cmp(best, x) == gt else best, v)  #535 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimumBy")  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #534 (line in Coconut source)


@_coconut_tco  #538 (line in Coconut source)
def maxIndex(v: Vector[T.Any]) -> int:  #538 (line in Coconut source)
    if v:  #538 (line in Coconut source)
        return max(range(len(v)), key=v.__getitem__)  #538 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maxIndex")  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndex)  #538 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def minIndex(v: Vector[T.Any]) -> int:  #541 (line in Coconut source)
    if v:  #541 (line in Coconut source)
        return min(range(len(v)), key=v.__getitem__)  #541 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minIndex")  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndex)  #541 (line in Coconut source)


@_coconut_tco  #544 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[B, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #544 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(func, init, v)  #544 (line in Coconut source)


# Scans:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #544 (line in Coconut source)


def prescanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #550 (line in Coconut source)
    """
    prescanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    -- the accumulator before each element: init, then the partial results
    --  except the last
    """  #555 (line in Coconut source)
    return scanl(func, init, v)[:-1]  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescanl)  #550 (line in Coconut source)


def postscanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #559 (line in Coconut source)
    """
    postscanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    -- the accumulator after each element
    """  #563 (line in Coconut source)
    return scanl(func, init, v)[1:]  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscanl)  #559 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #567 (line in Coconut source)
    """
    scanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    """  #570 (line in Coconut source)
    return (tuple)(scan(func, v, init))  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #567 (line in Coconut source)


def scanl1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> Vector[A]:  #574 (line in Coconut source)
    return (tuple)(scan(func, v))  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #574 (line in Coconut source)


def iscanl(func: _coconut.typing.Callable[[int, B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #577 (line in Coconut source)
    """
    iscanl :: (Int -> a -> b -> a) -> a -> Vector b -> Vector a
    """  #580 (line in Coconut source)
    return (tuple)(scan(lambda acc, ix: func(ix[0], acc, ix[1]), enumerate(v), init))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iscanl)  #577 (line in Coconut source)


def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #584 (line in Coconut source)
    return (  #585 (line in Coconut source)
        ((tuple)(  #587 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), v[::-1], init)))[_coconut.slice(None, None,  #586 (line in Coconut source)
        -1)])  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #584 (line in Coconut source)


def scanr1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> Vector[A]:  #592 (line in Coconut source)
    return (  #593 (line in Coconut source)
        ((tuple)(  #595 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), v[::-1])))[_coconut.slice(None, None,  #594 (line in Coconut source)
        -1)])  #596 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #592 (line in Coconut source)


def convert(v: _coconut.typing.Iterable[A]) -> Vector[A]:  #603 (line in Coconut source)
    return tuple(v)  #603 (line in Coconut source)


# Functions that skip the bounds checks in Haskell (they're still made here):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert)  #603 (line in Coconut source)


unsafeHead = head  #608 (line in Coconut source)
unsafeLast = last  #609 (line in Coconut source)
unsafeInit = init  #610 (line in Coconut source)
unsafeTail = tail  #611 (line in Coconut source)
unsafeTake = take  #612 (line in Coconut source)
unsafeDrop = drop  #613 (line in Coconut source)
unsafeSlice = slice  #614 (line in Coconut source)
unsafeUpd = unsafeUpdate = update  #615 (line in Coconut source)
unsafeAccum = unsafeAccumulate = accum  #616 (line in Coconut source)
unsafeBackpermute = backpermute  #617 (line in Coconut source)
unsafeFreeze = freeze  #618 (line in Coconut source)
unsafeThaw = thaw  #619 (line in Coconut source)


# Monadic construction and indexing:


@_coconut_tco  #625 (line in Coconut source)
def indexM(v: Vector[A], i: int) -> T.Any:  #625 (line in Coconut source)
    """
    indexM :: Monad m => Vector a -> Int -> m a
    """  #628 (line in Coconut source)
    return _coconut_tail_call_of(pure)(index(v, i))  #629 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexM)  #625 (line in Coconut source)


@_coconut_tco  #632 (line in Coconut source)
def headM(v: Vector[A]) -> T.Any:  #632 (line in Coconut source)
    return _coconut_tail_call_of(pure)(head(v))  #632 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headM)  #632 (line in Coconut source)


@_coconut_tco  #635 (line in Coconut source)
def lastM(v: Vector[A]) -> T.Any:  #635 (line in Coconut source)
    return _coconut_tail_call_of(pure)(last(v))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastM)  #635 (line in Coconut source)


unsafeIndexM = indexM  #638 (line in Coconut source)
unsafeHeadM = headM  #639 (line in Coconut source)
unsafeLastM = lastM  #640 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def replicateM(n: int, action: T.Any) -> T.Any:  #643 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> m (Vector a)
    """  #646 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(replicate(n, action))  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #643 (line in Coconut source)


@_coconut_tco  #650 (line in Coconut source)
def generateM(n: int, func: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #650 (line in Coconut source)
    """
    generateM :: Monad m => Int -> (Int -> m a) -> m (Vector a)
    """  #653 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(func, tuple(range(n)))  #654 (line in Coconut source)


#: a vector built from the left, as (all but the last element, the last element), or None if it's empty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateM)  #650 (line in Coconut source)


if TYPE_CHECKING:  #658 (line in Coconut source)
    _Cells = _coconut.TypeAliasType("_Cells", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #658 (line in Coconut source)
else:  #658 (line in Coconut source)
    _Cells = _coconut_type_alias('_Cells', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #658 (line in Coconut source)



def _from_cells(cells: _Cells) -> Vector[T.Any]:  #661 (line in Coconut source)
    return tuple(unfold(_uncell, cells))[::-1]  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_cells)  #661 (line in Coconut source)


def _uncell(cells: _Cells) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Cells])]:  #665 (line in Coconut source)
    return (cells[1], cells[0]) if cells is not None else None  #665 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncell)  #665 (line in Coconut source)


@_coconut_tco  #668 (line in Coconut source)
def _unfold_m(n: _coconut.typing.Optional[int], func: _coconut.typing.Callable[[T.Any], T.Any], cells: _Cells, seed: T.Any) -> T.Any:  #668 (line in Coconut source)
    """The elements that func gives, at most n (if there's a limit), after cells."""  #669 (line in Coconut source)
    if n is not None and n <= 0:  #670 (line in Coconut source)
        return _coconut_tail_call_of(pure)(_from_cells(cells))  #670 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(seed),  #670 (line in Coconut source)
        (lambda step: (  #671 (line in Coconut source)
            _unfold_m(n - 1 if n is not None else None, func, (cells, step.x[0]), step.x[1]) if (isinstance)(step, Just)  #672 (line in Coconut source)
            else pure(_from_cells(cells)))))  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfold_m)  #668 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def unfoldrM(func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #678 (line in Coconut source)
    """
    unfoldrM :: Monad m => (b -> m (Maybe (a, b))) -> b -> m (Vector a)
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(_unfold_m)(None, func, None, seed)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrM)  #678 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def unfoldrNM(n: int, func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #685 (line in Coconut source)
    """
    unfoldrNM :: Monad m => Int -> (b -> m (Maybe (a, b))) -> b -> m (Vector a)
    """  #688 (line in Coconut source)
    return _coconut_tail_call_of(_unfold_m)(n, func, None, seed)  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrNM)  #685 (line in Coconut source)


@_coconut_tco  #692 (line in Coconut source)
def unfoldrExactNM(n: int, func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #692 (line in Coconut source)
    """
    unfoldrExactNM :: Monad m => Int -> (b -> m (a, b)) -> b -> m (Vector a)
    """  #695 (line in Coconut source)
    return _coconut_tail_call_of(unfoldrNM)(n, _coconut_base_compose(func, (_coconut_partial(fmap, Just), 0, False)), seed)  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrExactNM)  #692 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def iterateNM(n: int, func: _coconut.typing.Callable[[A], T.Any], x: A) -> T.Any:  #699 (line in Coconut source)
    """
    iterateNM :: Monad m => Int -> (a -> m a) -> a -> m (Vector a)
    """  #702 (line in Coconut source)
    if n <= 0:  #703 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #703 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_cells,  #705 (line in Coconut source)
        _foldM(  #703 (line in Coconut source)
        lambda cells, _: (fmap)(lambda y: (cells, y), func(cells[1])), (None, x), range(n - 1)))  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateNM)  #699 (line in Coconut source)


@_coconut_tco  #708 (line in Coconut source)
def createT(st: T.Any) -> T.Any:  #708 (line in Coconut source)
    """
    createT :: Traversable f => (forall s. ST s (f (MVector s a))) -> f (Vector a)
    """  #711 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(st, _coconut_partial(traverse, freeze)))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createT)  #708 (line in Coconut source)


def constructrN(n: int, func: _coconut.typing.Callable[[Vector[A]], A]) -> Vector[A]:  #715 (line in Coconut source)
    """
    constructrN :: Int -> (Vector a -> a) -> Vector a
    -- constructN from the right
    """  #719 (line in Coconut source)
    def _coconut_lambda_2(v: Vector[A]):  #720 (line in Coconut source)
        return (func(v),) + v  #720 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Vector": lambda: Vector, "A": lambda: A})  #720 (line in Coconut source)



    return _coconut_iter_getitem(iterate((_coconut_lambda_2), ()), max(0, n))  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructrN)  #715 (line in Coconut source)


@_coconut_tco  #723 (line in Coconut source)
def update_(v: Vector[A], indices: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #723 (line in Coconut source)
    """
    update_ :: Vector a -> Vector Int -> Vector a -> Vector a
    """  #726 (line in Coconut source)
    return _coconut_tail_call_of(update)(v, _builtins.zip(indices, xs))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update_)  #723 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def accumulate_(func: _coconut.typing.Callable[[A, B], A], v: Vector[A], indices: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[B]) -> Vector[A]:  #730 (line in Coconut source)
    """
    accumulate_ :: (a -> b -> a) -> Vector a -> Vector Int -> Vector b -> Vector a
    """  #733 (line in Coconut source)
    return _coconut_tail_call_of(accum)(func, v, _builtins.zip(indices, xs))  #734 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumulate_)  #730 (line in Coconut source)


unsafeUpdate_ = update_  #737 (line in Coconut source)
unsafeAccumulate_ = accumulate_  #738 (line in Coconut source)


# More maps and zips:


@_coconut_tco  #744 (line in Coconut source)
def imapM_(func: _coconut.typing.Callable[[int, A], T.Any], v: Vector[A]) -> T.Any:  #744 (line in Coconut source)
    if TYPE_CHECKING:  #744 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #744 (line in Coconut source)
    else:  #744 (line in Coconut source)
        @_coconut_tco  #744 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #744 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #744 (line in Coconut source)
            _coconut_match_check_2 = False  #744 (line in Coconut source)
            if TYPE_CHECKING:  #744 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #744 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #744 (line in Coconut source)
                i = _coconut_sentinel  #744 (line in Coconut source)
                x = _coconut_sentinel  #744 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #744 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #744 (line in Coconut source)
            if _coconut_match_args_len == 1:  #744 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #744 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #744 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_5[0]  #744 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[1]  #744 (line in Coconut source)
                    if not _coconut_match_kwargs:  #744 (line in Coconut source)
                        _coconut_match_check_2 = True  #744 (line in Coconut source)
            if _coconut_match_check_2:  #744 (line in Coconut source)
                i = _coconut_match_set_name_i  #744 (line in Coconut source)
                x = _coconut_match_set_name_x  #744 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #744 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def imapM_(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = _mapM_((def ((i, x)) => func(i, x)), indexed(v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #744 (line in Coconut source)
            if _coconut_match_check_2 is False:  #744 (line in Coconut source)
                raise _coconut_FunctionMatchError('def imapM_(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = _mapM_((def ((i, x)) => func(i, x)), indexed(v))', _coconut_match_args, _coconut_match_kwargs)  #744 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #744 (line in Coconut source)

    return _coconut_tail_call_of(_mapM_)((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), indexed(v))  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM_)  #744 (line in Coconut source)


@_coconut_tco  #747 (line in Coconut source)
def iforM(v: Vector[A], func: _coconut.typing.Callable[[int, A], T.Any]) -> T.Any:  #747 (line in Coconut source)
    return _coconut_tail_call_of(imapM)(func, v)  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM)  #747 (line in Coconut source)


@_coconut_tco  #750 (line in Coconut source)
def iforM_(v: Vector[A], func: _coconut.typing.Callable[[int, A], T.Any]) -> T.Any:  #750 (line in Coconut source)
    return _coconut_tail_call_of(imapM_)(func, v)  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM_)  #750 (line in Coconut source)


def zipWith4(func: _coconut.typing.Callable[..., T.Any], *vs: Vector[T.Any]) -> Vector[T.Any]:  #753 (line in Coconut source)
    """
    zipWith4 :: (a -> b -> c -> d -> e) -> Vector a -> Vector b -> Vector c -> Vector d -> Vector e
    -- (any number of vectors)
    """  #757 (line in Coconut source)
    return (tuple)(starmap(func, _builtins.zip(*vs)))  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith4)  #753 (line in Coconut source)


zipWith5 = zipWith6 = zipWith4  #761 (line in Coconut source)


def izipWith3(func: _coconut.typing.Callable[..., T.Any], *vs: Vector[T.Any]) -> Vector[T.Any]:  #764 (line in Coconut source)
    """
    izipWith3 :: (Int -> a -> b -> c -> d) -> Vector a -> Vector b -> Vector c -> Vector d
    -- (any number of vectors)
    """  #768 (line in Coconut source)
    return (tuple)(starmap(func, _builtins.zip(count(), *vs)))  #769 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith3)  #764 (line in Coconut source)


izipWith4 = izipWith5 = izipWith6 = izipWith3  #772 (line in Coconut source)


def zip4(*vs: Vector[T.Any]) -> Vector[T.Any]:  #775 (line in Coconut source)
    """
    zip4 :: Vector a -> Vector b -> Vector c -> Vector d -> Vector (a, b, c, d)
    -- (any number of vectors)
    """  #779 (line in Coconut source)
    return (tuple)(_builtins.zip(*vs))  #780 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip4)  #775 (line in Coconut source)


zip5 = zip6 = zip4  #783 (line in Coconut source)


def _unzip_n(n: int, v: Vector[T.Any]) -> T.Any:  #786 (line in Coconut source)
    return tuple((tuple((xs[i] for xs in v)) for i in range(n)))  #786 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unzip_n)  #786 (line in Coconut source)


unzip4 = _coconut_partial(_unzip_n, 4)  #789 (line in Coconut source)
unzip5 = _coconut_partial(_unzip_n, 5)  #790 (line in Coconut source)
unzip6 = _coconut_partial(_unzip_n, 6)  #791 (line in Coconut source)


@_coconut_tco  #794 (line in Coconut source)
def zipWithM(func: _coconut.typing.Callable[[A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> T.Any:  #794 (line in Coconut source)
    """
    zipWithM :: Monad m => (a -> b -> m c) -> Vector a -> Vector b -> m (Vector c)
    """  #797 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(zipWith(func, v1, v2))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM)  #794 (line in Coconut source)


@_coconut_tco  #801 (line in Coconut source)
def izipWithM(func: _coconut.typing.Callable[[int, A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> T.Any:  #801 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(izipWith(func, v1, v2))  #801 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWithM)  #801 (line in Coconut source)


@_coconut_tco  #804 (line in Coconut source)
def zipWithM_(func: _coconut.typing.Callable[[A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> T.Any:  #804 (line in Coconut source)
    return _coconut_tail_call_of(_sequence_)(zipWith(func, v1, v2))  #804 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM_)  #804 (line in Coconut source)


@_coconut_tco  #807 (line in Coconut source)
def izipWithM_(func: _coconut.typing.Callable[[int, A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> T.Any:  #807 (line in Coconut source)
    return _coconut_tail_call_of(_sequence_)(izipWith(func, v1, v2))  #807 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWithM_)  #807 (line in Coconut source)


sequence = sequenceA  #810 (line in Coconut source)
sequence_ = _sequence_  #811 (line in Coconut source)


# More filters:


@_coconut_tco  #817 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #817 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Vector a -> m (Vector a)
    """  #820 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda keep: tuple((x for x, ok in _builtins.zip(v, keep) if ok)), mapM(pred, v))  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #817 (line in Coconut source)


@_coconut_tco  #824 (line in Coconut source)
def mapMaybeM(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #824 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(catMaybes, mapM(func, v))  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeM)  #824 (line in Coconut source)


@_coconut_tco  #827 (line in Coconut source)
def imapMaybeM(func: _coconut.typing.Callable[[int, A], T.Any], v: Vector[A]) -> T.Any:  #827 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(catMaybes, imapM(func, v))  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybeM)  #827 (line in Coconut source)


unstablePartition = partition  #830 (line in Coconut source)


def partitionWith(func: _coconut.typing.Callable[[A], Either[T.Any, T.Any]], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[T.Any], Vector[T.Any]]):  #833 (line in Coconut source)
    """
    partitionWith :: (a -> Either b c) -> Vector a -> (Vector b, Vector c)
    """  #836 (line in Coconut source)
    _coconut_where_lefts_0, _coconut_where_rights_0 = partitionEithers(map(func, v))  #838 (line in Coconut source)


    return (tuple(_coconut_where_lefts_0), tuple(_coconut_where_rights_0))  #837 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWith)  #833 (line in Coconut source)


def spanR(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #841 (line in Coconut source)
    """
    spanR :: (a -> Bool) -> Vector a -> (Vector a, Vector a)
    -- the longest suffix that satisfies pred, and what's before it
    """  #845 (line in Coconut source)
    _coconut_where_split_0 = len(v) - len(takeWhile(pred, v[::-1]))  #847 (line in Coconut source)


    return (drop(_coconut_where_split_0, v), take(_coconut_where_split_0, v))  #846 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanR)  #841 (line in Coconut source)


@_coconut_tco  #850 (line in Coconut source)
def breakR(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #850 (line in Coconut source)
    return _coconut_tail_call_of(spanR)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), v)  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakR)  #850 (line in Coconut source)


def groupBy(rel: _coconut.typing.Callable[[A, A], bool], v: Vector[A]) -> T.List[Vector[A]]:  #853 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> Vector a -> [Vector a]
    -- runs of elements that rel relates to the first one in the run
    """  #857 (line in Coconut source)
    return (  #858 (line in Coconut source)
        (list)(  #861 (line in Coconut source)
        (_builtins.map)(tuple,  #860 (line in Coconut source)
        _groupBy(rel, v))))  #859 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #853 (line in Coconut source)


@_coconut_tco  #865 (line in Coconut source)
def group(v: Vector[A]) -> T.List[Vector[A]]:  #865 (line in Coconut source)
    """
    group :: Eq a => Vector a -> [Vector a]
    """  #868 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), v)  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #865 (line in Coconut source)


@_coconut_tco  #872 (line in Coconut source)
def findIndexR(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[int]:  #872 (line in Coconut source)
    """
    findIndexR :: (a -> Bool) -> Vector a -> Maybe Int
    -- the index of the last element that satisfies pred
    """  #876 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda i: len(v) - 1 - i, findIndex(pred, v[::-1]))  #877 (line in Coconut source)


# More folds:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexR)  #872 (line in Coconut source)


foldr1_ = foldr1  #882 (line in Coconut source)
ifoldr_ = ifoldr  #883 (line in Coconut source)


@_coconut_tco  #886 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #886 (line in Coconut source)
    """
    foldMap :: Monoid m => (a -> m) -> Vector a -> m
    """  #889 (line in Coconut source)
    return _coconut_tail_call_of(_foldMap)(func, v)  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #886 (line in Coconut source)


foldMap_ = foldMap  #893 (line in Coconut source)


@_coconut_tco  #896 (line in Coconut source)
def maximumOn(key: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> A:  #896 (line in Coconut source)
    """
    maximumOn :: Ord b => (a -> b) -> Vector a -> a
    -- the element with the greatest key (the first, if several do)
    """  #900 (line in Coconut source)
    if v:  #901 (line in Coconut source)
        return max(v, key=key)  #901 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximumOn")  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOn)  #896 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def minimumOn(key: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> A:  #904 (line in Coconut source)
    """
    minimumOn :: Ord b => (a -> b) -> Vector a -> a
    """  #907 (line in Coconut source)
    if v:  #908 (line in Coconut source)
        return min(v, key=key)  #908 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimumOn")  #908 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOn)  #904 (line in Coconut source)


@_coconut_tco  #911 (line in Coconut source)
def maxIndexBy(cmp: _coconut.typing.Callable[[A, A], Ordering], v: Vector[A]) -> int:  #911 (line in Coconut source)
    """
    maxIndexBy :: (a -> a -> Ordering) -> Vector a -> Int
    -- the first index of a greatest element
    """  #915 (line in Coconut source)
    if v:  #916 (line in Coconut source)
        return reduce(lambda best, i: i if cmp(v[i], v[best]) == gt else best, range(len(v)))  #916 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maxIndexBy")  #916 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndexBy)  #911 (line in Coconut source)


@_coconut_tco  #919 (line in Coconut source)
def minIndexBy(cmp: _coconut.typing.Callable[[A, A], Ordering], v: Vector[A]) -> int:  #919 (line in Coconut source)
    """
    minIndexBy :: (a -> a -> Ordering) -> Vector a -> Int
    """  #922 (line in Coconut source)
    return _coconut_tail_call_of(maxIndexBy)(lambda x, y: cmp(y, x), v)  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndexBy)  #919 (line in Coconut source)


@_coconut_tco  #926 (line in Coconut source)
def ifoldM(func: _coconut.typing.Callable[[B, int, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #926 (line in Coconut source)
    """
    ifoldM :: Monad m => (a -> Int -> b -> m a) -> a -> Vector b -> m a
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(lambda acc, ix: func(acc, *ix), init, indexed(v))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldM)  #926 (line in Coconut source)


@_coconut_tco  #933 (line in Coconut source)
def fold1M(func: _coconut.typing.Callable[[A, A], T.Any], v: Vector[A]) -> T.Any:  #933 (line in Coconut source)
    """
    fold1M :: Monad m => (a -> a -> m a) -> Vector a -> m a
    """  #936 (line in Coconut source)
    if v:  #937 (line in Coconut source)
        return _coconut_tail_call_of(_foldM)(func, v[0], v[1:])  #937 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("fold1M")  #937 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1M)  #933 (line in Coconut source)


@_coconut_tco  #940 (line in Coconut source)
def _void(m: T.Any) -> T.Any:  #940 (line in Coconut source)
    def _coconut_lambda_4(_) -> Unit:  #940 (line in Coconut source)
        return ()  #940 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"Unit": lambda: Unit})  #940 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(_coconut_lambda_4, m)  #940 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_void)  #940 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def foldM_(func: _coconut.typing.Callable[[B, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #943 (line in Coconut source)
    return _coconut_tail_call_of((_void))(foldM(func, init, v))  #943 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #943 (line in Coconut source)


@_coconut_tco  #946 (line in Coconut source)
def ifoldM_(func: _coconut.typing.Callable[[B, int, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #946 (line in Coconut source)
    return _coconut_tail_call_of((_void))(ifoldM(func, init, v))  #946 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldM_)  #946 (line in Coconut source)


@_coconut_tco  #949 (line in Coconut source)
def fold1M_(func: _coconut.typing.Callable[[A, A], T.Any], v: Vector[A]) -> T.Any:  #949 (line in Coconut source)
    return _coconut_tail_call_of((_void))(fold1M(func, v))  #949 (line in Coconut source)


# More scans:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1M_)  #949 (line in Coconut source)


prescanl_ = prescanl  #954 (line in Coconut source)
postscanl_ = postscanl  #955 (line in Coconut source)
scanl_ = scanl  #956 (line in Coconut source)
scanl1_ = scanl1  #957 (line in Coconut source)
iscanl_ = iscanl  #958 (line in Coconut source)
scanr_ = scanr  #959 (line in Coconut source)
scanr1_ = scanr1  #960 (line in Coconut source)


def prescanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #963 (line in Coconut source)
    """
    prescanr :: (a -> b -> b) -> b -> Vector a -> Vector b
    -- prescanl from the right: scanr without its first element
    """  #967 (line in Coconut source)
    return scanr(func, init, v)[1:]  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescanr)  #963 (line in Coconut source)


def postscanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #971 (line in Coconut source)
    """
    postscanr :: (a -> b -> b) -> b -> Vector a -> Vector b
    -- scanr without its last element, init
    """  #975 (line in Coconut source)
    return scanr(func, init, v)[:-1]  #976 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscanr)  #971 (line in Coconut source)


@_coconut_tco  #979 (line in Coconut source)
def iscanr(func: _coconut.typing.Callable[[int, A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #979 (line in Coconut source)
    """
    iscanr :: (Int -> a -> b -> b) -> b -> Vector a -> Vector b
    """  #982 (line in Coconut source)
    return _coconut_tail_call_of(scanr)(lambda ix, acc: func(*ix, acc), init, indexed(v))  #983 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iscanr)  #979 (line in Coconut source)


prescanr_ = prescanr  #986 (line in Coconut source)
postscanr_ = postscanr  #987 (line in Coconut source)
iscanr_ = iscanr  #988 (line in Coconut source)


# Comparisons:


@_coconut_tco  #994 (line in Coconut source)
def eqBy(rel: _coconut.typing.Callable[[A, B], bool], v1: Vector[A], v2: Vector[B]) -> bool:  #994 (line in Coconut source)
    """
    eqBy :: (a -> b -> Bool) -> Vector a -> Vector b -> Bool
    """  #997 (line in Coconut source)
    if TYPE_CHECKING:  #998 (line in Coconut source)
        return len(v1) == len(v2) and _builtins.all(starmap(rel, _builtins.zip(v1, v2)))  #998 (line in Coconut source)
    else:  #998 (line in Coconut source)
        _coconut_tail_operand_0 = len(v1) == len(v2)  #998 (line in Coconut source)
        if not _coconut_tail_operand_0:  #998 (line in Coconut source)
            return _coconut_tail_operand_0  #998 (line in Coconut source)
        return _coconut_tail_call_of(_builtins.all)(starmap(rel, _builtins.zip(v1, v2)))  #998 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqBy)  #994 (line in Coconut source)


def cmpBy(cmp: _coconut.typing.Callable[[A, B], Ordering], v1: Vector[A], v2: Vector[B]) -> Ordering:  #1001 (line in Coconut source)
    """
    cmpBy :: (a -> b -> Ordering) -> Vector a -> Vector b -> Ordering
    """  #1004 (line in Coconut source)
    return next((o for o in starmap(cmp, _builtins.zip(v1, v2)) if o != eq), compare(len(v1), len(v2)))  #1005 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmpBy)  #1001 (line in Coconut source)


__all__ = [  #1008 (line in Coconut source)
    "Vector",  #1009 (line in Coconut source)
    "empty",  #1010 (line in Coconut source)
    "singleton",  #1011 (line in Coconut source)
    "replicate",  #1012 (line in Coconut source)
    "generate",  #1013 (line in Coconut source)
    "iterateN",  #1014 (line in Coconut source)
    "unfoldr",  #1015 (line in Coconut source)
    "unfoldrN",  #1016 (line in Coconut source)
    "unfoldrExactN",  #1017 (line in Coconut source)
    "constructN",  #1018 (line in Coconut source)
    "enumFromN",  #1019 (line in Coconut source)
    "enumFromStepN",  #1020 (line in Coconut source)
    "enumFromTo",  #1021 (line in Coconut source)
    "enumFromThenTo",  #1022 (line in Coconut source)
    "fromList",  #1023 (line in Coconut source)
    "fromListN",  #1024 (line in Coconut source)
    "toList",  #1025 (line in Coconut source)
    "cons",  #1026 (line in Coconut source)
    "snoc",  #1027 (line in Coconut source)
    "append",  #1028 (line in Coconut source)
    "concat",  #1029 (line in Coconut source)
    "force",  #1030 (line in Coconut source)
    "length",  #1031 (line in Coconut source)
    "null",  #1032 (line in Coconut source)
    "index",  #1033 (line in Coconut source)
    "unsafeIndex",  #1034 (line in Coconut source)
    "indexMaybe",  #1035 (line in Coconut source)
    "head",  #1036 (line in Coconut source)
    "last",  #1037 (line in Coconut source)
    "slice",  #1038 (line in Coconut source)
    "init",  #1039 (line in Coconut source)
    "tail",  #1040 (line in Coconut source)
    "take",  #1041 (line in Coconut source)
    "drop",  #1042 (line in Coconut source)
    "splitAt",  #1043 (line in Coconut source)
    "uncons",  #1044 (line in Coconut source)
    "unsnoc",  #1045 (line in Coconut source)
    "update",  #1046 (line in Coconut source)
    "accum",  #1047 (line in Coconut source)
    "accumulate",  #1048 (line in Coconut source)
    "reverse",  #1049 (line in Coconut source)
    "backpermute",  #1050 (line in Coconut source)
    "modify",  #1051 (line in Coconut source)
    "create",  #1052 (line in Coconut source)
    "thaw",  #1053 (line in Coconut source)
    "freeze",  #1054 (line in Coconut source)
    "map",  #1055 (line in Coconut source)
    "imap",  #1056 (line in Coconut source)
    "concatMap",  #1057 (line in Coconut source)
    "indexed",  #1058 (line in Coconut source)
    "mapM",  #1059 (line in Coconut source)
    "imapM",  #1060 (line in Coconut source)
    "forM",  #1061 (line in Coconut source)
    "mapM_",  #1062 (line in Coconut source)
    "forM_",  #1063 (line in Coconut source)
    "zipWith",  #1064 (line in Coconut source)
    "zipWith3",  #1065 (line in Coconut source)
    "izipWith",  #1066 (line in Coconut source)
    "zip",  #1067 (line in Coconut source)
    "zip3",  #1068 (line in Coconut source)
    "unzip",  #1069 (line in Coconut source)
    "unzip3",  #1070 (line in Coconut source)
    "filter",  #1071 (line in Coconut source)
    "ifilter",  #1072 (line in Coconut source)
    "mapMaybe",  #1073 (line in Coconut source)
    "imapMaybe",  #1074 (line in Coconut source)
    "catMaybes",  #1075 (line in Coconut source)
    "takeWhile",  #1076 (line in Coconut source)
    "dropWhile",  #1077 (line in Coconut source)
    "uniq",  #1078 (line in Coconut source)
    "partition",  #1079 (line in Coconut source)
    "span",  #1080 (line in Coconut source)
    "break_",  #1081 (line in Coconut source)
    "elem",  #1082 (line in Coconut source)
    "notElem",  #1083 (line in Coconut source)
    "find",  #1084 (line in Coconut source)
    "findIndex",  #1085 (line in Coconut source)
    "findIndices",  #1086 (line in Coconut source)
    "elemIndex",  #1087 (line in Coconut source)
    "elemIndices",  #1088 (line in Coconut source)
    "foldl",  #1089 (line in Coconut source)
    "foldl_",  #1090 (line in Coconut source)
    "foldl1",  #1091 (line in Coconut source)
    "foldl1_",  #1092 (line in Coconut source)
    "foldr",  #1093 (line in Coconut source)
    "foldr_",  #1094 (line in Coconut source)
    "foldr1",  #1095 (line in Coconut source)
    "ifoldl",  #1096 (line in Coconut source)
    "ifoldl_",  #1097 (line in Coconut source)
    "ifoldr",  #1098 (line in Coconut source)
    "all",  #1099 (line in Coconut source)
    "any",  #1100 (line in Coconut source)
    "and_",  #1101 (line in Coconut source)
    "or_",  #1102 (line in Coconut source)
    "sum",  #1103 (line in Coconut source)
    "product",  #1104 (line in Coconut source)
    "maximum",  #1105 (line in Coconut source)
    "minimum",  #1106 (line in Coconut source)
    "maximumBy",  #1107 (line in Coconut source)
    "minimumBy",  #1108 (line in Coconut source)
    "maxIndex",  #1109 (line in Coconut source)
    "minIndex",  #1110 (line in Coconut source)
    "foldM",  #1111 (line in Coconut source)
    "prescanl",  #1112 (line in Coconut source)
    "postscanl",  #1113 (line in Coconut source)
    "scanl",  #1114 (line in Coconut source)
    "scanl1",  #1115 (line in Coconut source)
    "iscanl",  #1116 (line in Coconut source)
    "scanr",  #1117 (line in Coconut source)
    "scanr1",  #1118 (line in Coconut source)
    "convert",  #1119 (line in Coconut source)
    "unsafeHead",  #1120 (line in Coconut source)
    "unsafeLast",  #1121 (line in Coconut source)
    "unsafeInit",  #1122 (line in Coconut source)
    "unsafeTail",  #1123 (line in Coconut source)
    "unsafeTake",  #1124 (line in Coconut source)
    "unsafeDrop",  #1125 (line in Coconut source)
    "unsafeSlice",  #1126 (line in Coconut source)
    "unsafeUpd",  #1127 (line in Coconut source)
    "unsafeUpdate",  #1128 (line in Coconut source)
    "unsafeAccum",  #1129 (line in Coconut source)
    "unsafeBackpermute",  #1130 (line in Coconut source)
    "unsafeFreeze",  #1131 (line in Coconut source)
    "unsafeThaw",  #1132 (line in Coconut source)
    "indexM",  #1133 (line in Coconut source)
    "headM",  #1134 (line in Coconut source)
    "lastM",  #1135 (line in Coconut source)
    "unsafeIndexM",  #1136 (line in Coconut source)
    "unsafeHeadM",  #1137 (line in Coconut source)
    "unsafeLastM",  #1138 (line in Coconut source)
    "replicateM",  #1139 (line in Coconut source)
    "generateM",  #1140 (line in Coconut source)
    "iterateNM",  #1141 (line in Coconut source)
    "createT",  #1142 (line in Coconut source)
    "unfoldrM",  #1143 (line in Coconut source)
    "unfoldrNM",  #1144 (line in Coconut source)
    "unfoldrExactNM",  #1145 (line in Coconut source)
    "constructrN",  #1146 (line in Coconut source)
    "update_",  #1147 (line in Coconut source)
    "accumulate_",  #1148 (line in Coconut source)
    "unsafeUpdate_",  #1149 (line in Coconut source)
    "unsafeAccumulate",  #1150 (line in Coconut source)
    "unsafeAccumulate_",  #1151 (line in Coconut source)
    "imapM_",  #1152 (line in Coconut source)
    "iforM",  #1153 (line in Coconut source)
    "iforM_",  #1154 (line in Coconut source)
    "zipWith4",  #1155 (line in Coconut source)
    "zipWith5",  #1156 (line in Coconut source)
    "zipWith6",  #1157 (line in Coconut source)
    "izipWith3",  #1158 (line in Coconut source)
    "izipWith4",  #1159 (line in Coconut source)
    "izipWith5",  #1160 (line in Coconut source)
    "izipWith6",  #1161 (line in Coconut source)
    "zip4",  #1162 (line in Coconut source)
    "zip5",  #1163 (line in Coconut source)
    "zip6",  #1164 (line in Coconut source)
    "unzip4",  #1165 (line in Coconut source)
    "unzip5",  #1166 (line in Coconut source)
    "unzip6",  #1167 (line in Coconut source)
    "zipWithM",  #1168 (line in Coconut source)
    "izipWithM",  #1169 (line in Coconut source)
    "zipWithM_",  #1170 (line in Coconut source)
    "izipWithM_",  #1171 (line in Coconut source)
    "filterM",  #1172 (line in Coconut source)
    "mapMaybeM",  #1173 (line in Coconut source)
    "imapMaybeM",  #1174 (line in Coconut source)
    "unstablePartition",  #1175 (line in Coconut source)
    "partitionWith",  #1176 (line in Coconut source)
    "spanR",  #1177 (line in Coconut source)
    "breakR",  #1178 (line in Coconut source)
    "groupBy",  #1179 (line in Coconut source)
    "group",  #1180 (line in Coconut source)
    "findIndexR",  #1181 (line in Coconut source)
    "foldr1_",  #1182 (line in Coconut source)
    "ifoldr_",  #1183 (line in Coconut source)
    "foldMap",  #1184 (line in Coconut source)
    "foldMap_",  #1185 (line in Coconut source)
    "maximumOn",  #1186 (line in Coconut source)
    "minimumOn",  #1187 (line in Coconut source)
    "minIndexBy",  #1188 (line in Coconut source)
    "maxIndexBy",  #1189 (line in Coconut source)
    "ifoldM",  #1190 (line in Coconut source)
    "fold1M",  #1191 (line in Coconut source)
    "foldM_",  #1192 (line in Coconut source)
    "ifoldM_",  #1193 (line in Coconut source)
    "fold1M_",  #1194 (line in Coconut source)
    "sequence",  #1195 (line in Coconut source)
    "sequence_",  #1196 (line in Coconut source)
    "prescanl_",  #1197 (line in Coconut source)
    "postscanl_",  #1198 (line in Coconut source)
    "scanl_",  #1199 (line in Coconut source)
    "scanl1_",  #1200 (line in Coconut source)
    "iscanl_",  #1201 (line in Coconut source)
    "prescanr",  #1202 (line in Coconut source)
    "prescanr_",  #1203 (line in Coconut source)
    "postscanr",  #1204 (line in Coconut source)
    "postscanr_",  #1205 (line in Coconut source)
    "scanr_",  #1206 (line in Coconut source)
    "scanr1_",  #1207 (line in Coconut source)
    "iscanr",  #1208 (line in Coconut source)
    "iscanr_",  #1209 (line in Coconut source)
    "eqBy",  #1210 (line in Coconut source)
    "cmpBy"]  #1211 (line in Coconut source)
