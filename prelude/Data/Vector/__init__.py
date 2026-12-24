#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf3d632e6

# Compiled with Coconut version 3.4.0-post_dev38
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.base.foldable import traverse  #32 (line in Coconut source)
from prelude.base.foldable import mapM_ as _mapM_  #32 (line in Coconut source)
from prelude.base.foldable import foldMap as _foldMap  #32 (line in Coconut source)
from prelude.base.foldable import sequenceA  #32 (line in Coconut source)
from prelude.base.foldable import sequence_ as _sequence_  #32 (line in Coconut source)
from prelude.Control.Monad import foldM as _foldM  #39 (line in Coconut source)
from prelude.base.classes import fmap  #40 (line in Coconut source)
from prelude.base.classes import pure  #40 (line in Coconut source)
from prelude.base.classes import bind  #40 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #41 (line in Coconut source)
from prelude.Data.Either import partitionEithers  #42 (line in Coconut source)
from prelude.Data.List import groupBy as _groupBy  #43 (line in Coconut source)
from prelude.Data.Vector.Mutable import thaw  #44 (line in Coconut source)
from prelude.Data.Vector.Mutable import freeze  #44 (line in Coconut source)
from prelude.Data.Vector.Mutable import MVector  #44 (line in Coconut source)


A = T.TypeVar("A")  #47 (line in Coconut source)
B = T.TypeVar("B")  #48 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    Vector = _coconut.TypeAliasType("Vector", 'T.Tuple[_coconut_typevar_A_0, ...]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    Vector = _coconut_type_alias('Vector', 'T.Tuple[_coconut_typevar_A_0, ...]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #50 (line in Coconut source)



# Construction:

#: empty :: Vector a
empty: Vector[T.Any] = ()  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


def singleton(x: A) -> Vector[A]:  #59 (line in Coconut source)
    return (x,)  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #59 (line in Coconut source)


def replicate(n: int, x: A) -> Vector[A]:  #62 (line in Coconut source)
    return (x,) * max(0, n)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #62 (line in Coconut source)


def generate(n: int, func: _coconut.typing.Callable[[int], A]) -> Vector[A]:  #65 (line in Coconut source)
    """
    generate :: Int -> (Int -> a) -> Vector a
    """  #68 (line in Coconut source)
    return (  #69 (line in Coconut source)
        (tuple)(  #72 (line in Coconut source)
        (_builtins.map)(func,  #71 (line in Coconut source)
        range(n))))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #65 (line in Coconut source)


def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> Vector[A]:  #76 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> Vector a
    -- x, func(x), func(func(x)), ... (n of them)
    """  #80 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(iterate(func, x), _coconut.slice(None, max(0, n))))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #76 (line in Coconut source)


def unfoldr(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Vector[A]:  #84 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> Vector a
    """  #87 (line in Coconut source)
    return (tuple)(unfold(lambda b: (_from_maybe)(func(b)), seed))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #84 (line in Coconut source)


def unfoldrN(n: int, func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Vector[A]:  #91 (line in Coconut source)
    """
    unfoldrN :: Int -> (b -> Maybe (a, b)) -> b -> Vector a
    -- at most n elements
    """  #95 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(unfold(lambda b: (_from_maybe)(func(b)), seed), _coconut.slice(None, max(0, n))))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #91 (line in Coconut source)


def _from_maybe(m: Maybe[T.Any]) -> T.Any:  #99 (line in Coconut source)
    return m.x if (isinstance)(m, Just) else None  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #99 (line in Coconut source)


def unfoldrExactN(n: int, func: _coconut.typing.Callable[[B], (_coconut.typing.Tuple[A, B])], seed: B) -> Vector[A]:  #102 (line in Coconut source)
    """
    unfoldrExactN :: Int -> (b -> (a, b)) -> b -> Vector a
    """  #105 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(unfold(func, seed), _coconut.slice(None, max(0, n))))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrExactN)  #102 (line in Coconut source)


def constructN(n: int, func: _coconut.typing.Callable[[Vector[A]], A]) -> Vector[A]:  #109 (line in Coconut source)
    """
    constructN :: Int -> (Vector a -> a) -> Vector a
    -- each element computed from the ones before it
    """  #113 (line in Coconut source)
    def _coconut_lambda_0(v: Vector[A]):  #114 (line in Coconut source)
        return v + (func(v),)  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Vector": lambda: Vector, "A": lambda: A})  #114 (line in Coconut source)



    return _coconut_iter_getitem(iterate((_coconut_lambda_0), ()), max(0, n))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructN)  #109 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def enumFromN(x: T.Any, n: int) -> Vector[T.Any]:  #117 (line in Coconut source)
    """
    enumFromN :: Num a => a -> Int -> Vector a
    -- x, x + 1, ... (n of them)
    """  #121 (line in Coconut source)
    return _coconut_tail_call_of(enumFromStepN)(x, 1, n)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromN)  #117 (line in Coconut source)


def enumFromStepN(x: T.Any, step: T.Any, n: int) -> Vector[T.Any]:  #125 (line in Coconut source)
    """
    enumFromStepN :: Num a => a -> a -> Int -> Vector a
    """  #128 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(iterate((_coconut_complex_partial(_coconut.operator.add, {1: step}, 2, ())), x), _coconut.slice(None, max(0, n))))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromStepN)  #125 (line in Coconut source)


def enumFromTo(x: int, y: int) -> Vector[int]:  #132 (line in Coconut source)
    return (tuple)(range(x, y + 1))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromTo)  #132 (line in Coconut source)


if TYPE_CHECKING:  #135 (line in Coconut source)
    def enumFromThenTo(x: int, x2: int, y: int) -> Vector[int]:  #135 (line in Coconut source)

        if x2 != x:  #137 (line in Coconut source)
            return (tuple)(range(x, y + (1 if x2 > x else -1), x2 - x))  #137 (line in Coconut source)
        if y < x:  #138 (line in Coconut source)
            return ()  #138 (line in Coconut source)
        raise ValueError("enumFromThenTo: infinite vector")  #140 (line in Coconut source)


else:  #135 (line in Coconut source)
    @_coconut_match_params('0 x, x2, y', {"x": 'int', "x2": 'int', "y": 'int', "return": 'Vector[int]'})  #135 (line in Coconut source)
    def enumFromThenTo(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #135 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #135 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #135 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #135 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #135 (line in Coconut source)
        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #137 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #137 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #137 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_1  #137 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)
                x2 = _coconut_match_set_name_x2  #137 (line in Coconut source)
                y = _coconut_match_set_name_y  #137 (line in Coconut source)
                if x2 != x:  #137 (line in Coconut source)

                    return (tuple)(range(x, y + (1 if x2 > x else -1), x2 - x))  #137 (line in Coconut source)
                else:  #137 (line in Coconut source)
                    _coconut_match_check_0 = False  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #138 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #138 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #138 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #138 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #138 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #138 (line in Coconut source)
                if not _coconut_match_kwargs:  #138 (line in Coconut source)
                    _coconut_match_check_0 = True  #138 (line in Coconut source)
            if _coconut_match_check_0:  #138 (line in Coconut source)
                x = _coconut_match_set_name_x  #138 (line in Coconut source)
                y = _coconut_match_set_name_y  #138 (line in Coconut source)
                if y < x:  #138 (line in Coconut source)

                    return ()  #138 (line in Coconut source)
                else:  #138 (line in Coconut source)
                    _coconut_match_check_0 = False  #138 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 3:  #139 (line in Coconut source)
                if not _coconut_match_kwargs:  #139 (line in Coconut source)
                    _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)

                raise ValueError("enumFromThenTo: infinite vector")  #140 (line in Coconut source)



        if _coconut_match_check_0 is False:  #135 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThenTo:', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




def fromList(xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #143 (line in Coconut source)
    return tuple(xs)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #143 (line in Coconut source)


def fromListN(n: int, xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #146 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(xs, _coconut.slice(None, max(0, n))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListN)  #146 (line in Coconut source)


def toList(v: Vector[A]) -> T.List[A]:  #149 (line in Coconut source)
    return list(v)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #149 (line in Coconut source)


def cons(x: A, v: Vector[A]) -> Vector[A]:  #152 (line in Coconut source)
    return (x,) + tuple(v)  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #152 (line in Coconut source)


def snoc(v: Vector[A], x: A) -> Vector[A]:  #155 (line in Coconut source)
    return tuple(v) + (x,)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #155 (line in Coconut source)


def append(v1: Vector[A], v2: Vector[A]) -> Vector[A]:  #158 (line in Coconut source)
    """
    (++) :: Vector a -> Vector a -> Vector a
    """  #161 (line in Coconut source)
    return tuple(v1) + tuple(v2)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #158 (line in Coconut source)


def concat(vs: _coconut.typing.Iterable[Vector[A]]) -> Vector[A]:  #165 (line in Coconut source)
    return ((tuple)(  #168 (line in Coconut source)
        (flatten)(vs)))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #165 (line in Coconut source)


def force(v: Vector[A]) -> Vector[A]:  #172 (line in Coconut source)
    return tuple(v)  #172 (line in Coconut source)


# Accessors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #172 (line in Coconut source)


def length(v: Vector[T.Any]) -> int:  #178 (line in Coconut source)
    return len(v)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #178 (line in Coconut source)


def null(v: Vector[T.Any]) -> bool:  #181 (line in Coconut source)
    return not v  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #181 (line in Coconut source)


def index(v: Vector[A], i: int) -> A:  #184 (line in Coconut source)
    """
    (!) :: Vector a -> Int -> a
    """  #187 (line in Coconut source)
    if not 0 <= i < len(v):  #188 (line in Coconut source)
        raise IndexError(f"index out of bounds {(i, len(v))}")  #189 (line in Coconut source)
    return v[i]  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #184 (line in Coconut source)


unsafeIndex = index  #193 (line in Coconut source)


@_coconut_tco  #196 (line in Coconut source)
def indexMaybe(v: Vector[A], i: int) -> Maybe[A]:  #196 (line in Coconut source)
    """
    (!?) :: Vector a -> Int -> Maybe a
    """  #199 (line in Coconut source)
    if 0 <= i < len(v):  #200 (line in Coconut source)
        return _coconut_tail_call_of(Just)(v[i])  #200 (line in Coconut source)
    return nothing  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #196 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def head(v: Vector[A]) -> A:  #203 (line in Coconut source)
    return _coconut_tail_call_of(index)(v, 0)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #203 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def last(v: Vector[A]) -> A:  #206 (line in Coconut source)
    return _coconut_tail_call_of(index)(v, len(v) - 1)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #206 (line in Coconut source)


def slice(i: int, n: int, v: Vector[A]) -> Vector[A]:  #209 (line in Coconut source)
    """
    slice :: Int -> Int -> Vector a -> Vector a
    -- the n elements starting at index i
    """  #213 (line in Coconut source)
    if i < 0 or n < 0 or i + n > len(v):  #214 (line in Coconut source)
        raise IndexError(f"slice: invalid slice {(i, n, len(v))}")  #215 (line in Coconut source)
    return tuple(v[i:i + n])  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #209 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def init(v: Vector[A]) -> Vector[A]:  #219 (line in Coconut source)
    if v:  #220 (line in Coconut source)
        return _coconut_tail_call_of(slice)(0, len(v) - 1, v)  #220 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("init")  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #219 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def tail(v: Vector[A]) -> Vector[A]:  #224 (line in Coconut source)
    if v:  #225 (line in Coconut source)
        return _coconut_tail_call_of(slice)(1, len(v) - 1, v)  #225 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("tail")  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #224 (line in Coconut source)


def _empty_error(name: str) -> T.NoReturn:  #229 (line in Coconut source)
    raise IndexError(f"{name}: empty vector")  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty_error)  #229 (line in Coconut source)


def take(n: int, v: Vector[A]) -> Vector[A]:  #233 (line in Coconut source)
    return tuple(v[:max(0, n)])  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #233 (line in Coconut source)


def drop(n: int, v: Vector[A]) -> Vector[A]:  #236 (line in Coconut source)
    return tuple(v[max(0, n):])  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #236 (line in Coconut source)


def splitAt(n: int, v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #239 (line in Coconut source)
    return (take(n, v), drop(n, v))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #239 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def uncons(v: Vector[A]) -> Maybe[(_coconut.typing.Tuple[A, Vector[A]])]:  #242 (line in Coconut source)
    if v:  #242 (line in Coconut source)
        return _coconut_tail_call_of(Just)((v[0], tuple(v[1:])))  #242 (line in Coconut source)
    return nothing  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #242 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def unsnoc(v: Vector[A]) -> Maybe[(_coconut.typing.Tuple[Vector[A], A])]:  #245 (line in Coconut source)
    if v:  #245 (line in Coconut source)
        return _coconut_tail_call_of(Just)((tuple(v[:-1]), v[-1]))  #245 (line in Coconut source)
    return nothing  #245 (line in Coconut source)


# Updates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #245 (line in Coconut source)


def update(v: Vector[A], updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, A])]) -> Vector[A]:  #251 (line in Coconut source)
    """
    (//) :: Vector a -> [(Int, a)] -> Vector a
    -- v with the elements at the given indices replaced (later ones win)
    """  #255 (line in Coconut source)
    _coconut_where_new_0 = dict(_checked(len(v), updates))  #257 (line in Coconut source)


    return tuple((_coconut_where_new_0.get(i, x) for i, x in enumerate(v)))  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #251 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _checked(n: int, updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, T.Any])]) -> T.Iterator[(_coconut.typing.Tuple[int, T.Any])]:  #260 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(_coconut_partial(_check_index, n), updates)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #260 (line in Coconut source)


def _check_index(n: int, update: (_coconut.typing.Tuple[int, T.Any])) -> (_coconut.typing.Tuple[int, T.Any]):  #264 (line in Coconut source)
    if not 0 <= update[0] < n:  #265 (line in Coconut source)
        raise IndexError(f"index out of bounds {(update[0], n)}")  #266 (line in Coconut source)
    return update  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_index)  #264 (line in Coconut source)


def accum(func: _coconut.typing.Callable[[A, B], A], v: Vector[A], updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, B])]) -> Vector[A]:  #270 (line in Coconut source)
    """
    accum :: (a -> b -> a) -> Vector a -> [(Int, b)] -> Vector a
    -- each element combined with the values given for its index, in order
    """  #274 (line in Coconut source)
    _coconut_where_by_index_0 = (collectby)(_coconut.operator.itemgetter((0)), _checked(len(v), updates), value_func=_coconut.operator.itemgetter((1)))  #276 (line in Coconut source)


    return tuple((reduce(func, _coconut_where_by_index_0.get(i, ()), x) for i, x in enumerate(v)))  #275 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #270 (line in Coconut source)


accumulate = accum  #279 (line in Coconut source)


def reverse(v: Vector[A]) -> Vector[A]:  #282 (line in Coconut source)
    return tuple(v[::-1])  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #282 (line in Coconut source)


def backpermute(v: Vector[A], indices: _coconut.typing.Iterable[int]) -> Vector[A]:  #285 (line in Coconut source)
    """
    backpermute :: Vector a -> Vector Int -> Vector a
    -- the elements of v at the indices, in order
    """  #289 (line in Coconut source)
    return (  #290 (line in Coconut source)
        (tuple)(  #293 (line in Coconut source)
        (_builtins.map)(_coconut_partial(index, v), indices)))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpermute)  #285 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def modify(action: _coconut.typing.Callable[[MVector], T.Any], v: Vector[A]) -> Vector[A]:  #297 (line in Coconut source)
    """
    modify :: (forall s. MVector s a -> ST s ()) -> Vector a -> Vector a
    -- runs action on a mutable copy of v
    """  #301 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(thaw(v), (lambda mv: (bind)(action(mv), (lambda _: freeze(mv))))))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #297 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def create(st: T.Any) -> Vector[T.Any]:  #305 (line in Coconut source)
    """
    create :: (forall s. ST s (MVector s a)) -> Vector a
    """  #308 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(st, freeze))  #309 (line in Coconut source)


# Elementwise operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #305 (line in Coconut source)


def map(func: _coconut.typing.Callable[[A], B], v: Vector[A]) -> Vector[B]:  #315 (line in Coconut source)
    return ((tuple)(  #318 (line in Coconut source)
        (_builtins.map)(func, v)))  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #315 (line in Coconut source)


def imap(func: _coconut.typing.Callable[[int, A], B], v: Vector[A]) -> Vector[B]:  #322 (line in Coconut source)
    """
    imap :: (Int -> a -> b) -> Vector a -> Vector b
    """  #325 (line in Coconut source)
    return (  #326 (line in Coconut source)
        (tuple)(  #330 (line in Coconut source)
        (starmap)(func,  #329 (line in Coconut source)
        (enumerate)(v))))  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imap)  #322 (line in Coconut source)


def concatMap(func: _coconut.typing.Callable[[A], Vector[B]], v: Vector[A]) -> Vector[B]:  #334 (line in Coconut source)
    return ((tuple)(  #338 (line in Coconut source)
        (flatten)(  #337 (line in Coconut source)
        (_builtins.map)(func, v))))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #334 (line in Coconut source)


def indexed(v: Vector[A]) -> Vector[(_coconut.typing.Tuple[int, A])]:  #342 (line in Coconut source)
    return ((tuple)(  #345 (line in Coconut source)
        (enumerate)(v)))  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexed)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #349 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Vector a -> m (Vector b)
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, tuple(v))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #349 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def imapM(func: _coconut.typing.Callable[[int, A], T.Any], v: Vector[A]) -> T.Any:  #356 (line in Coconut source)
    if TYPE_CHECKING:  #356 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #356 (line in Coconut source)
    else:  #356 (line in Coconut source)
        @_coconut_tco  #356 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #356 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #356 (line in Coconut source)
            _coconut_match_check_1 = False  #356 (line in Coconut source)
            if TYPE_CHECKING:  #356 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #356 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #356 (line in Coconut source)
                i = _coconut_sentinel  #356 (line in Coconut source)
                x = _coconut_sentinel  #356 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #356 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #356 (line in Coconut source)
            if _coconut_match_args_len == 1:  #356 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #356 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2):  #356 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_4[0]  #356 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_4[1]  #356 (line in Coconut source)
                    if not _coconut_match_kwargs:  #356 (line in Coconut source)
                        _coconut_match_check_1 = True  #356 (line in Coconut source)
            if _coconut_match_check_1:  #356 (line in Coconut source)
                i = _coconut_match_set_name_i  #356 (line in Coconut source)
                x = _coconut_match_set_name_x  #356 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #356 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def imapM(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = traverse((def ((i, x)) => func(i, x)), indexed(v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #356 (line in Coconut source)
            if _coconut_match_check_1 is False:  #356 (line in Coconut source)
                raise _coconut_FunctionMatchError('def imapM(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = traverse((def ((i, x)) => func(i, x)), indexed(v))', _coconut_match_args, _coconut_match_kwargs)  #356 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #356 (line in Coconut source)

    return _coconut_tail_call_of(traverse)((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), indexed(v))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM)  #356 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def forM(v: Vector[A], func: _coconut.typing.Callable[[A], T.Any]) -> T.Any:  #359 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(func, v)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #359 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #362 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, v)  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #362 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def forM_(v: Vector[A], func: _coconut.typing.Callable[[A], T.Any]) -> T.Any:  #365 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, v)  #365 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #365 (line in Coconut source)


def zipWith(  #371 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B], T.Any],  #372 (line in Coconut source)
    v1: Vector[A],  #373 (line in Coconut source)
    v2: Vector[B]  #374 (line in Coconut source)
    ) -> Vector[T.Any]:  #375 (line in Coconut source)
    return (tuple)(_builtins.map(func, v1, v2))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #371 (line in Coconut source)


def zipWith3(  #378 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #379 (line in Coconut source)
    v1: Vector[T.Any],  #380 (line in Coconut source)
    v2: Vector[T.Any],  #381 (line in Coconut source)
    v3: Vector[T.Any]  #382 (line in Coconut source)
    ) -> Vector[T.Any]:  #383 (line in Coconut source)
    return (tuple)(_builtins.map(func, v1, v2, v3))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #378 (line in Coconut source)


def izipWith(func: _coconut.typing.Callable[[int, A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> Vector[T.Any]:  #387 (line in Coconut source)
    return (tuple)(_builtins.map(func, count(), v1, v2))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith)  #387 (line in Coconut source)


def zip(v1: Vector[A], v2: Vector[B]) -> Vector[(_coconut.typing.Tuple[A, B])]:  #391 (line in Coconut source)
    return (tuple)(_builtins.zip(v1, v2))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #391 (line in Coconut source)


def zip3(  #394 (line in Coconut source)
    v1: Vector[T.Any],  #395 (line in Coconut source)
    v2: Vector[T.Any],  #396 (line in Coconut source)
    v3: Vector[T.Any]  #397 (line in Coconut source)
    ) -> Vector[T.Any]:  #398 (line in Coconut source)
    return (tuple)(_builtins.zip(v1, v2, v3))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #394 (line in Coconut source)


def unzip(v: Vector[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Vector[A], Vector[B]]):  #401 (line in Coconut source)
    return (tuple((p[0] for p in v)), tuple((p[1] for p in v)))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #401 (line in Coconut source)


def unzip3(v: Vector[T.Any]) -> (_coconut.typing.Tuple[Vector[T.Any], Vector[T.Any], Vector[T.Any]]):  #405 (line in Coconut source)
    return (tuple((p[0] for p in v)), tuple((p[1] for p in v)), tuple((p[2] for p in v)))  #406 (line in Coconut source)


# Filtering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #405 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #412 (line in Coconut source)
    return ((tuple)(  #415 (line in Coconut source)
        (_builtins.filter)(pred, v)))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #412 (line in Coconut source)


def ifilter(pred: _coconut.typing.Callable[[int, A], bool], v: Vector[A]) -> Vector[A]:  #419 (line in Coconut source)
    return tuple(  #419 (line in Coconut source)
        (x for i, x in enumerate(v) if pred(i, x)))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifilter)  #419 (line in Coconut source)


def mapMaybe(func: _coconut.typing.Callable[[A], Maybe[B]], v: Vector[A]) -> Vector[B]:  #424 (line in Coconut source)
    return tuple((m.x for m in _builtins.map(func, v) if (isinstance)(m, Just)))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #424 (line in Coconut source)


def imapMaybe(func: _coconut.typing.Callable[[int, A], Maybe[B]], v: Vector[A]) -> Vector[B]:  #428 (line in Coconut source)
    return tuple((m.x for m in starmap(func, enumerate(v)) if (isinstance)(m, Just)))  #429 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybe)  #428 (line in Coconut source)


def catMaybes(v: Vector[Maybe[A]]) -> Vector[A]:  #432 (line in Coconut source)
    return tuple(  #432 (line in Coconut source)
        (m.x for m in v if (isinstance)(m, Just)))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #432 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #437 (line in Coconut source)
    return ((tuple)(  #440 (line in Coconut source)
        (takewhile)(pred, v)))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #437 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #444 (line in Coconut source)
    return ((tuple)(  #447 (line in Coconut source)
        (dropwhile)(pred, v)))  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #444 (line in Coconut source)


def uniq(v: Vector[A]) -> Vector[A]:  #451 (line in Coconut source)
    """
    uniq :: Eq a => Vector a -> Vector a
    -- v without adjacent duplicates
    """  #455 (line in Coconut source)
    return tuple((x for i, x in enumerate(v) if i == 0 or x != v[i - 1]))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniq)  #451 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #459 (line in Coconut source)
    return (tuple((x for x in v if pred(x))), tuple((x for x in v if not pred(x))))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #459 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #463 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(takeWhile(pred, v)), v)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #463 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #466 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), v)  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #466 (line in Coconut source)


def elem(x: A, v: Vector[A]) -> bool:  #469 (line in Coconut source)
    return x in v  #469 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #469 (line in Coconut source)


def notElem(x: A, v: Vector[A]) -> bool:  #472 (line in Coconut source)
    return x not in v  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #472 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[A]:  #475 (line in Coconut source)
    return next(  #475 (line in Coconut source)
        (Just(x) for x in v if pred(x)), nothing)  #476 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #475 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[int]:  #480 (line in Coconut source)
    return next(  #480 (line in Coconut source)
        (Just(i) for i, x in enumerate(v) if pred(x)), nothing)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #480 (line in Coconut source)


def findIndices(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[int]:  #485 (line in Coconut source)
    return tuple(  #485 (line in Coconut source)
        (i for i, x in enumerate(v) if pred(x)))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #485 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def elemIndex(x: A, v: Vector[A]) -> Maybe[int]:  #490 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(_coconut_partial((_coconut.operator.eq), x), v)  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #490 (line in Coconut source)


@_coconut_tco  #493 (line in Coconut source)
def elemIndices(x: A, v: Vector[A]) -> Vector[int]:  #493 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(_coconut_partial((_coconut.operator.eq), x), v)  #493 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #493 (line in Coconut source)


def foldl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> B:  #499 (line in Coconut source)
    return reduce(func, v, init)  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #499 (line in Coconut source)


foldl_ = foldl  #502 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> A:  #505 (line in Coconut source)
    if v:  #506 (line in Coconut source)
        return reduce(func, v)  #506 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("foldl1")  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #505 (line in Coconut source)


foldl1_ = foldl1  #510 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> B:  #513 (line in Coconut source)
    return reduce(  #513 (line in Coconut source)
        lambda acc, x: func(x, acc), v[::-1], init)  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #513 (line in Coconut source)


foldr_ = foldr  #518 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def foldr1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> A:  #521 (line in Coconut source)
    if v:  #522 (line in Coconut source)
        return reduce(lambda acc, x: func(x, acc), v[::-1])  #522 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("foldr1")  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #521 (line in Coconut source)


def ifoldl(func: _coconut.typing.Callable[[B, int, A], B], init: B, v: Vector[A]) -> B:  #526 (line in Coconut source)
    """
    ifoldl :: (a -> Int -> b -> a) -> a -> Vector b -> a
    """  #529 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(v), init)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldl)  #526 (line in Coconut source)


ifoldl_ = ifoldl  #533 (line in Coconut source)


def ifoldr(func: _coconut.typing.Callable[[int, A, B], B], init: B, v: Vector[A]) -> B:  #536 (line in Coconut source)
    """
    ifoldr :: (Int -> a -> b -> b) -> b -> Vector a -> b
    """  #539 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), tuple(enumerate(v))[::-1], init)  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldr)  #536 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> bool:  #543 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(_builtins.map(pred, v))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #543 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> bool:  #546 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(_builtins.map(pred, v))  #546 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #546 (line in Coconut source)


@_coconut_tco  #549 (line in Coconut source)
def and_(v: Vector[bool]) -> bool:  #549 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(v)  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #549 (line in Coconut source)


@_coconut_tco  #552 (line in Coconut source)
def or_(v: Vector[bool]) -> bool:  #552 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(v)  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #552 (line in Coconut source)


@_coconut_tco  #555 (line in Coconut source)
def sum(v: Vector[T.Any]) -> T.Any:  #555 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.sum)(v)  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #555 (line in Coconut source)


def product(v: Vector[T.Any]) -> T.Any:  #558 (line in Coconut source)
    return reduce((_coconut.operator.mul), v, 1)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #558 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def maximum(v: Vector[T.Any]) -> T.Any:  #561 (line in Coconut source)
    if v:  #561 (line in Coconut source)
        return max(v)  #561 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximum")  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #561 (line in Coconut source)


@_coconut_tco  #564 (line in Coconut source)
def minimum(v: Vector[T.Any]) -> T.Any:  #564 (line in Coconut source)
    if v:  #564 (line in Coconut source)
        return min(v)  #564 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimum")  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #564 (line in Coconut source)


@_coconut_tco  #567 (line in Coconut source)
def maximumBy(cmp: T.Any, v: Vector[A]) -> A:  #567 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Vector a -> a
    -- the first of the maximal elements
    """  #571 (line in Coconut source)
    if v:  #574 (line in Coconut source)
        return reduce(lambda best, x: x if cmp(x, best) == gt else best, v)  #573 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximumBy")  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #567 (line in Coconut source)


@_coconut_tco  #579 (line in Coconut source)
def minimumBy(cmp: T.Any, v: Vector[A]) -> A:  #579 (line in Coconut source)
    if v:  #582 (line in Coconut source)
        return reduce(lambda best, x: x if cmp(best, x) == gt else best, v)  #581 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimumBy")  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #579 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def maxIndex(v: Vector[T.Any]) -> int:  #587 (line in Coconut source)
    if v:  #588 (line in Coconut source)
        return max(range(len(v)), key=v.__getitem__)  #588 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maxIndex")  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndex)  #587 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def minIndex(v: Vector[T.Any]) -> int:  #592 (line in Coconut source)
    if v:  #593 (line in Coconut source)
        return min(range(len(v)), key=v.__getitem__)  #593 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minIndex")  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndex)  #592 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[B, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #597 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(func, init, v)  #597 (line in Coconut source)


# Scans:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #597 (line in Coconut source)


def prescanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #603 (line in Coconut source)
    """
    prescanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    -- the accumulator before each element: init, then the partial results
    --  except the last
    """  #608 (line in Coconut source)
    return scanl(func, init, v)[:-1]  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescanl)  #603 (line in Coconut source)


def postscanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #612 (line in Coconut source)
    """
    postscanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    -- the accumulator after each element
    """  #616 (line in Coconut source)
    return scanl(func, init, v)[1:]  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscanl)  #612 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #620 (line in Coconut source)
    """
    scanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    """  #623 (line in Coconut source)
    return (tuple)(scan(func, v, init))  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #620 (line in Coconut source)


def scanl1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> Vector[A]:  #627 (line in Coconut source)
    return (tuple)(scan(func, v))  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #627 (line in Coconut source)


def iscanl(func: _coconut.typing.Callable[[int, B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #630 (line in Coconut source)
    """
    iscanl :: (Int -> a -> b -> a) -> a -> Vector b -> Vector a
    """  #633 (line in Coconut source)
    return (tuple)(scan(lambda acc, ix: func(ix[0], acc, ix[1]), enumerate(v), init))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iscanl)  #630 (line in Coconut source)


def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #637 (line in Coconut source)
    return (  #638 (line in Coconut source)
        ((tuple)(  #640 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), v[::-1], init)))[_coconut.slice(None, None,  #639 (line in Coconut source)
        -1)])  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #637 (line in Coconut source)


def scanr1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> Vector[A]:  #645 (line in Coconut source)
    return (  #646 (line in Coconut source)
        ((tuple)(  #648 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), v[::-1])))[_coconut.slice(None, None,  #647 (line in Coconut source)
        -1)])  #649 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #645 (line in Coconut source)


def convert(v: _coconut.typing.Iterable[A]) -> Vector[A]:  #656 (line in Coconut source)
    return tuple(v)  #656 (line in Coconut source)


# Functions that skip the bounds checks in Haskell (they're still made here):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert)  #656 (line in Coconut source)


unsafeHead = head  #661 (line in Coconut source)
unsafeLast = last  #662 (line in Coconut source)
unsafeInit = init  #663 (line in Coconut source)
unsafeTail = tail  #664 (line in Coconut source)
unsafeTake = take  #665 (line in Coconut source)
unsafeDrop = drop  #666 (line in Coconut source)
unsafeSlice = slice  #667 (line in Coconut source)
unsafeUpd = unsafeUpdate = update  #668 (line in Coconut source)
unsafeAccum = unsafeAccumulate = accum  #669 (line in Coconut source)
unsafeBackpermute = backpermute  #670 (line in Coconut source)
unsafeFreeze = freeze  #671 (line in Coconut source)
unsafeThaw = thaw  #672 (line in Coconut source)


# Monadic construction and indexing:


@_coconut_tco  #678 (line in Coconut source)
def indexM(v: Vector[A], i: int) -> T.Any:  #678 (line in Coconut source)
    """
    indexM :: Monad m => Vector a -> Int -> m a
    """  #681 (line in Coconut source)
    return _coconut_tail_call_of(pure)(index(v, i))  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexM)  #678 (line in Coconut source)


@_coconut_tco  #685 (line in Coconut source)
def headM(v: Vector[A]) -> T.Any:  #685 (line in Coconut source)
    return _coconut_tail_call_of(pure)(head(v))  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headM)  #685 (line in Coconut source)


@_coconut_tco  #688 (line in Coconut source)
def lastM(v: Vector[A]) -> T.Any:  #688 (line in Coconut source)
    return _coconut_tail_call_of(pure)(last(v))  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastM)  #688 (line in Coconut source)


unsafeIndexM = indexM  #691 (line in Coconut source)
unsafeHeadM = headM  #692 (line in Coconut source)
unsafeLastM = lastM  #693 (line in Coconut source)


@_coconut_tco  #696 (line in Coconut source)
def replicateM(n: int, action: T.Any) -> T.Any:  #696 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> m (Vector a)
    """  #699 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(replicate(n, action))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #696 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def generateM(n: int, func: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #703 (line in Coconut source)
    """
    generateM :: Monad m => Int -> (Int -> m a) -> m (Vector a)
    """  #706 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(func, tuple(range(n)))  #707 (line in Coconut source)


#: a vector built from the left, as (all but the last element, the last element), or None if it's empty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateM)  #703 (line in Coconut source)


if TYPE_CHECKING:  #711 (line in Coconut source)
    _Cells = _coconut.TypeAliasType("_Cells", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #711 (line in Coconut source)
else:  #711 (line in Coconut source)
    _Cells = _coconut_type_alias('_Cells', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #711 (line in Coconut source)



def _from_cells(cells: _Cells) -> Vector[T.Any]:  #714 (line in Coconut source)
    return tuple(unfold(_uncell, cells))[::-1]  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_cells)  #714 (line in Coconut source)


def _uncell(cells: _Cells) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Cells])]:  #718 (line in Coconut source)
    return (cells[1], cells[0]) if cells is not None else None  #718 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncell)  #718 (line in Coconut source)


@_coconut_tco  #721 (line in Coconut source)
def _unfold_m(n: _coconut.typing.Optional[int], func: _coconut.typing.Callable[[T.Any], T.Any], cells: _Cells, seed: T.Any) -> T.Any:  #721 (line in Coconut source)
    """The elements that func gives, at most n (if there's a limit), after cells."""  #722 (line in Coconut source)
    if n is not None and n <= 0:  #723 (line in Coconut source)
        return _coconut_tail_call_of(pure)(_from_cells(cells))  #723 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(seed),  #723 (line in Coconut source)
        (lambda step: (  #724 (line in Coconut source)
            _unfold_m(  #725 (line in Coconut source)
                n - 1 if n is not None else None, func, (cells, step.x[0]), step.x[1])  #726 (line in Coconut source)
            if (isinstance)(step, Just)  #728 (line in Coconut source)
            else pure(_from_cells(cells)))))  #729 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfold_m)  #721 (line in Coconut source)


@_coconut_tco  #734 (line in Coconut source)
def unfoldrM(func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #734 (line in Coconut source)
    """
    unfoldrM :: Monad m => (b -> m (Maybe (a, b))) -> b -> m (Vector a)
    """  #737 (line in Coconut source)
    return _coconut_tail_call_of(_unfold_m)(None, func, None, seed)  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrM)  #734 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def unfoldrNM(n: int, func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #741 (line in Coconut source)
    """
    unfoldrNM :: Monad m => Int -> (b -> m (Maybe (a, b))) -> b -> m (Vector a)
    """  #744 (line in Coconut source)
    return _coconut_tail_call_of(_unfold_m)(n, func, None, seed)  #745 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrNM)  #741 (line in Coconut source)


@_coconut_tco  #748 (line in Coconut source)
def unfoldrExactNM(n: int, func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #748 (line in Coconut source)
    """
    unfoldrExactNM :: Monad m => Int -> (b -> m (a, b)) -> b -> m (Vector a)
    """  #751 (line in Coconut source)
    return _coconut_tail_call_of(unfoldrNM)(n, _coconut_base_compose(func, (_coconut_partial(fmap, Just), 0, False)), seed)  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrExactNM)  #748 (line in Coconut source)


@_coconut_tco  #755 (line in Coconut source)
def iterateNM(n: int, func: _coconut.typing.Callable[[A], T.Any], x: A) -> T.Any:  #755 (line in Coconut source)
    """
    iterateNM :: Monad m => Int -> (a -> m a) -> a -> m (Vector a)
    """  #758 (line in Coconut source)
    if n <= 0:  #759 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #759 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_cells,  #761 (line in Coconut source)
        _foldM(  #759 (line in Coconut source)
        lambda cells, _: (fmap)(lambda y: (cells, y), func(cells[1])), (None, x), range(n - 1)))  #760 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateNM)  #755 (line in Coconut source)


@_coconut_tco  #764 (line in Coconut source)
def createT(st: T.Any) -> T.Any:  #764 (line in Coconut source)
    """
    createT :: Traversable f => (forall s. ST s (f (MVector s a))) -> f (Vector a)
    """  #767 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(st, _coconut_partial(traverse, freeze)))  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createT)  #764 (line in Coconut source)


def constructrN(n: int, func: _coconut.typing.Callable[[Vector[A]], A]) -> Vector[A]:  #771 (line in Coconut source)
    """
    constructrN :: Int -> (Vector a -> a) -> Vector a
    -- constructN from the right
    """  #775 (line in Coconut source)
    def _coconut_lambda_2(v: Vector[A]):  #776 (line in Coconut source)
        return (func(v),) + v  #776 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Vector": lambda: Vector, "A": lambda: A})  #776 (line in Coconut source)



    return _coconut_iter_getitem(iterate((_coconut_lambda_2), ()), max(0, n))  #776 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructrN)  #771 (line in Coconut source)


@_coconut_tco  #779 (line in Coconut source)
def update_(v: Vector[A], indices: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #779 (line in Coconut source)
    """
    update_ :: Vector a -> Vector Int -> Vector a -> Vector a
    """  #782 (line in Coconut source)
    return _coconut_tail_call_of(update)(v, _builtins.zip(indices, xs))  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update_)  #779 (line in Coconut source)


@_coconut_tco  #786 (line in Coconut source)
def accumulate_(  #786 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B], A],  #787 (line in Coconut source)
    v: Vector[A],  #788 (line in Coconut source)
    indices: _coconut.typing.Iterable[int],  #789 (line in Coconut source)
    xs: _coconut.typing.Iterable[B]  #790 (line in Coconut source)
    ) -> Vector[A]:  #791 (line in Coconut source)
    """
    accumulate_ :: (a -> b -> a) -> Vector a -> Vector Int -> Vector b -> Vector a
    """  #794 (line in Coconut source)
    return _coconut_tail_call_of(accum)(func, v, _builtins.zip(indices, xs))  #795 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumulate_)  #786 (line in Coconut source)


unsafeUpdate_ = update_  #798 (line in Coconut source)
unsafeAccumulate_ = accumulate_  #799 (line in Coconut source)


# More maps and zips:


@_coconut_tco  #805 (line in Coconut source)
def imapM_(func: _coconut.typing.Callable[[int, A], T.Any], v: Vector[A]) -> T.Any:  #805 (line in Coconut source)
    if TYPE_CHECKING:  #805 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #805 (line in Coconut source)
    else:  #805 (line in Coconut source)
        @_coconut_tco  #805 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #805 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #805 (line in Coconut source)
            _coconut_match_check_2 = False  #805 (line in Coconut source)
            if TYPE_CHECKING:  #805 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #805 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #805 (line in Coconut source)
                i = _coconut_sentinel  #805 (line in Coconut source)
                x = _coconut_sentinel  #805 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #805 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #805 (line in Coconut source)
            if _coconut_match_args_len == 1:  #805 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #805 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #805 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_5[0]  #805 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[1]  #805 (line in Coconut source)
                    if not _coconut_match_kwargs:  #805 (line in Coconut source)
                        _coconut_match_check_2 = True  #805 (line in Coconut source)
            if _coconut_match_check_2:  #805 (line in Coconut source)
                i = _coconut_match_set_name_i  #805 (line in Coconut source)
                x = _coconut_match_set_name_x  #805 (line in Coconut source)
            if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #805 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def imapM_(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = _mapM_((def ((i, x)) => func(i, x)), indexed(v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #805 (line in Coconut source)
            if _coconut_match_check_2 is False:  #805 (line in Coconut source)
                raise _coconut_FunctionMatchError('def imapM_(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = _mapM_((def ((i, x)) => func(i, x)), indexed(v))', _coconut_match_args, _coconut_match_kwargs)  #805 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #805 (line in Coconut source)

    return _coconut_tail_call_of(_mapM_)((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), indexed(v))  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM_)  #805 (line in Coconut source)


@_coconut_tco  #808 (line in Coconut source)
def iforM(v: Vector[A], func: _coconut.typing.Callable[[int, A], T.Any]) -> T.Any:  #808 (line in Coconut source)
    return _coconut_tail_call_of(imapM)(func, v)  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM)  #808 (line in Coconut source)


@_coconut_tco  #811 (line in Coconut source)
def iforM_(v: Vector[A], func: _coconut.typing.Callable[[int, A], T.Any]) -> T.Any:  #811 (line in Coconut source)
    return _coconut_tail_call_of(imapM_)(func, v)  #811 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM_)  #811 (line in Coconut source)


def zipWith4(func: _coconut.typing.Callable[..., T.Any], *vs: Vector[T.Any]) -> Vector[T.Any]:  #814 (line in Coconut source)
    """
    zipWith4 :: (a -> b -> c -> d -> e) -> Vector a -> Vector b -> Vector c -> Vector d -> Vector e
    -- (any number of vectors)
    """  #818 (line in Coconut source)
    return (tuple)(starmap(func, _builtins.zip(*vs)))  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith4)  #814 (line in Coconut source)


zipWith5 = zipWith6 = zipWith4  #822 (line in Coconut source)


def izipWith3(func: _coconut.typing.Callable[..., T.Any], *vs: Vector[T.Any]) -> Vector[T.Any]:  #825 (line in Coconut source)
    """
    izipWith3 :: (Int -> a -> b -> c -> d) -> Vector a -> Vector b -> Vector c -> Vector d
    -- (any number of vectors)
    """  #829 (line in Coconut source)
    return (tuple)(starmap(func, _builtins.zip(count(), *vs)))  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith3)  #825 (line in Coconut source)


izipWith4 = izipWith5 = izipWith6 = izipWith3  #833 (line in Coconut source)


def zip4(*vs: Vector[T.Any]) -> Vector[T.Any]:  #836 (line in Coconut source)
    """
    zip4 :: Vector a -> Vector b -> Vector c -> Vector d -> Vector (a, b, c, d)
    -- (any number of vectors)
    """  #840 (line in Coconut source)
    return (tuple)(_builtins.zip(*vs))  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip4)  #836 (line in Coconut source)


zip5 = zip6 = zip4  #844 (line in Coconut source)


def _unzip_n(n: int, v: Vector[T.Any]) -> T.Any:  #847 (line in Coconut source)
    return tuple(  #847 (line in Coconut source)
        (tuple((xs[i] for xs in v)) for i in range(n)))  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unzip_n)  #847 (line in Coconut source)


unzip4 = _coconut_partial(_unzip_n, 4)  #852 (line in Coconut source)
unzip5 = _coconut_partial(_unzip_n, 5)  #853 (line in Coconut source)
unzip6 = _coconut_partial(_unzip_n, 6)  #854 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def zipWithM(func: _coconut.typing.Callable[[A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> T.Any:  #857 (line in Coconut source)
    """
    zipWithM :: Monad m => (a -> b -> m c) -> Vector a -> Vector b -> m (Vector c)
    """  #860 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(zipWith(func, v1, v2))  #861 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM)  #857 (line in Coconut source)


@_coconut_tco  #864 (line in Coconut source)
def izipWithM(  #864 (line in Coconut source)
    func: _coconut.typing.Callable[[int, A, B], T.Any],  #865 (line in Coconut source)
    v1: Vector[A],  #866 (line in Coconut source)
    v2: Vector[B]  #867 (line in Coconut source)
    ) -> T.Any:  #868 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(izipWith(func, v1, v2))  #868 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWithM)  #864 (line in Coconut source)


@_coconut_tco  #871 (line in Coconut source)
def zipWithM_(  #871 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B], T.Any],  #872 (line in Coconut source)
    v1: Vector[A],  #873 (line in Coconut source)
    v2: Vector[B]  #874 (line in Coconut source)
    ) -> T.Any:  #875 (line in Coconut source)
    return _coconut_tail_call_of(_sequence_)(zipWith(func, v1, v2))  #875 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM_)  #871 (line in Coconut source)


@_coconut_tco  #878 (line in Coconut source)
def izipWithM_(  #878 (line in Coconut source)
    func: _coconut.typing.Callable[[int, A, B], T.Any],  #879 (line in Coconut source)
    v1: Vector[A],  #880 (line in Coconut source)
    v2: Vector[B]  #881 (line in Coconut source)
    ) -> T.Any:  #882 (line in Coconut source)
    return _coconut_tail_call_of(_sequence_)(izipWith(func, v1, v2))  #882 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWithM_)  #878 (line in Coconut source)


sequence = sequenceA  #885 (line in Coconut source)
sequence_ = _sequence_  #886 (line in Coconut source)


# More filters:


@_coconut_tco  #892 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #892 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Vector a -> m (Vector a)
    """  #895 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda keep: tuple((x for x, ok in _builtins.zip(v, keep) if ok)), mapM(pred, v))  #896 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #892 (line in Coconut source)


@_coconut_tco  #899 (line in Coconut source)
def mapMaybeM(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #899 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #899 (line in Coconut source)
        catMaybes,  #900 (line in Coconut source)
        mapM(func, v))  #899 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeM)  #899 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def imapMaybeM(  #904 (line in Coconut source)
    func: _coconut.typing.Callable[[int, A], T.Any],  #905 (line in Coconut source)
    v: Vector[A]  #906 (line in Coconut source)
    ) -> T.Any:  #907 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(catMaybes, imapM(func, v))  #907 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybeM)  #904 (line in Coconut source)


unstablePartition = partition  #910 (line in Coconut source)


def partitionWith(func: _coconut.typing.Callable[[A], Either[T.Any, T.Any]], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[T.Any], Vector[T.Any]]):  #913 (line in Coconut source)
    """
    partitionWith :: (a -> Either b c) -> Vector a -> (Vector b, Vector c)
    """  #916 (line in Coconut source)
    _coconut_where_lefts_0, _coconut_where_rights_0 = partitionEithers(map(func, v))  #918 (line in Coconut source)


    return (tuple(_coconut_where_lefts_0), tuple(_coconut_where_rights_0))  #917 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWith)  #913 (line in Coconut source)


def spanR(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #921 (line in Coconut source)
    """
    spanR :: (a -> Bool) -> Vector a -> (Vector a, Vector a)
    -- the longest suffix that satisfies pred, and what's before it
    """  #925 (line in Coconut source)
    _coconut_where_split_0 = len(v) - len(takeWhile(pred, v[::-1]))  #927 (line in Coconut source)


    return (drop(_coconut_where_split_0, v), take(_coconut_where_split_0, v))  #926 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanR)  #921 (line in Coconut source)


@_coconut_tco  #930 (line in Coconut source)
def breakR(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #930 (line in Coconut source)
    return _coconut_tail_call_of(spanR)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), v)  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakR)  #930 (line in Coconut source)


def groupBy(rel: _coconut.typing.Callable[[A, A], bool], v: Vector[A]) -> T.List[Vector[A]]:  #933 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> Vector a -> [Vector a]
    -- runs of elements that rel relates to the first one in the run
    """  #937 (line in Coconut source)
    return (  #938 (line in Coconut source)
        (list)(  #941 (line in Coconut source)
        (_builtins.map)(tuple,  #940 (line in Coconut source)
        _groupBy(rel, v))))  #939 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #933 (line in Coconut source)


@_coconut_tco  #945 (line in Coconut source)
def group(v: Vector[A]) -> T.List[Vector[A]]:  #945 (line in Coconut source)
    """
    group :: Eq a => Vector a -> [Vector a]
    """  #948 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), v)  #949 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #945 (line in Coconut source)


@_coconut_tco  #952 (line in Coconut source)
def findIndexR(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[int]:  #952 (line in Coconut source)
    """
    findIndexR :: (a -> Bool) -> Vector a -> Maybe Int
    -- the index of the last element that satisfies pred
    """  #956 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda i: len(v) - 1 - i, findIndex(pred, v[::-1]))  #957 (line in Coconut source)


# More folds:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexR)  #952 (line in Coconut source)


foldr1_ = foldr1  #962 (line in Coconut source)
ifoldr_ = ifoldr  #963 (line in Coconut source)


@_coconut_tco  #966 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #966 (line in Coconut source)
    """
    foldMap :: Monoid m => (a -> m) -> Vector a -> m
    """  #969 (line in Coconut source)
    return _coconut_tail_call_of(_foldMap)(func, v)  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #966 (line in Coconut source)


foldMap_ = foldMap  #973 (line in Coconut source)


@_coconut_tco  #976 (line in Coconut source)
def maximumOn(key: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> A:  #976 (line in Coconut source)
    """
    maximumOn :: Ord b => (a -> b) -> Vector a -> a
    -- the element with the greatest key (the first, if several do)
    """  #980 (line in Coconut source)
    if v:  #981 (line in Coconut source)
        return max(v, key=key)  #981 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximumOn")  #981 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOn)  #976 (line in Coconut source)


@_coconut_tco  #984 (line in Coconut source)
def minimumOn(key: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> A:  #984 (line in Coconut source)
    """
    minimumOn :: Ord b => (a -> b) -> Vector a -> a
    """  #987 (line in Coconut source)
    if v:  #988 (line in Coconut source)
        return min(v, key=key)  #988 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimumOn")  #988 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOn)  #984 (line in Coconut source)


@_coconut_tco  #991 (line in Coconut source)
def maxIndexBy(cmp: _coconut.typing.Callable[[A, A], Ordering], v: Vector[A]) -> int:  #991 (line in Coconut source)
    """
    maxIndexBy :: (a -> a -> Ordering) -> Vector a -> Int
    -- the first index of a greatest element
    """  #995 (line in Coconut source)
    if v:  #998 (line in Coconut source)
        return reduce(lambda best, i: i if cmp(v[i], v[best]) == gt else best, range(len(v)))  #997 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maxIndexBy")  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndexBy)  #991 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def minIndexBy(cmp: _coconut.typing.Callable[[A, A], Ordering], v: Vector[A]) -> int:  #1003 (line in Coconut source)
    """
    minIndexBy :: (a -> a -> Ordering) -> Vector a -> Int
    """  #1006 (line in Coconut source)
    return _coconut_tail_call_of(maxIndexBy)(lambda x, y: cmp(y, x), v)  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndexBy)  #1003 (line in Coconut source)


@_coconut_tco  #1010 (line in Coconut source)
def ifoldM(func: _coconut.typing.Callable[[B, int, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #1010 (line in Coconut source)
    """
    ifoldM :: Monad m => (a -> Int -> b -> m a) -> a -> Vector b -> m a
    """  #1013 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(lambda acc, ix: func(acc, *ix), init, indexed(v))  #1014 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldM)  #1010 (line in Coconut source)


@_coconut_tco  #1017 (line in Coconut source)
def fold1M(func: _coconut.typing.Callable[[A, A], T.Any], v: Vector[A]) -> T.Any:  #1017 (line in Coconut source)
    """
    fold1M :: Monad m => (a -> a -> m a) -> Vector a -> m a
    """  #1020 (line in Coconut source)
    if v:  #1021 (line in Coconut source)
        return _coconut_tail_call_of(_foldM)(func, v[0], v[1:])  #1021 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("fold1M")  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1M)  #1017 (line in Coconut source)


@_coconut_tco  #1024 (line in Coconut source)
def _void(m: T.Any) -> T.Any:  #1024 (line in Coconut source)
    def _coconut_lambda_4(_) -> Unit:  #1024 (line in Coconut source)
        return ()  #1024 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"Unit": lambda: Unit})  #1024 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(_coconut_lambda_4, m)  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_void)  #1024 (line in Coconut source)


@_coconut_tco  #1027 (line in Coconut source)
def foldM_(  #1027 (line in Coconut source)
    func: _coconut.typing.Callable[[B, A], T.Any],  #1028 (line in Coconut source)
    init: B,  #1029 (line in Coconut source)
    v: Vector[A]  #1030 (line in Coconut source)
    ) -> T.Any:  #1031 (line in Coconut source)
    return _coconut_tail_call_of((_void))(foldM(func, init, v))  #1031 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #1027 (line in Coconut source)


@_coconut_tco  #1034 (line in Coconut source)
def ifoldM_(  #1034 (line in Coconut source)
    func: _coconut.typing.Callable[[B, int, A], T.Any],  #1035 (line in Coconut source)
    init: B,  #1036 (line in Coconut source)
    v: Vector[A]  #1037 (line in Coconut source)
    ) -> T.Any:  #1038 (line in Coconut source)
    return _coconut_tail_call_of((_void))(ifoldM(func, init, v))  #1038 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldM_)  #1034 (line in Coconut source)


@_coconut_tco  #1041 (line in Coconut source)
def fold1M_(func: _coconut.typing.Callable[[A, A], T.Any], v: Vector[A]) -> T.Any:  #1041 (line in Coconut source)
    return _coconut_tail_call_of((_void))(fold1M(func, v))  #1041 (line in Coconut source)


# More scans:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1M_)  #1041 (line in Coconut source)


prescanl_ = prescanl  #1046 (line in Coconut source)
postscanl_ = postscanl  #1047 (line in Coconut source)
scanl_ = scanl  #1048 (line in Coconut source)
scanl1_ = scanl1  #1049 (line in Coconut source)
iscanl_ = iscanl  #1050 (line in Coconut source)
scanr_ = scanr  #1051 (line in Coconut source)
scanr1_ = scanr1  #1052 (line in Coconut source)


def prescanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #1055 (line in Coconut source)
    """
    prescanr :: (a -> b -> b) -> b -> Vector a -> Vector b
    -- prescanl from the right: scanr without its first element
    """  #1059 (line in Coconut source)
    return scanr(func, init, v)[1:]  #1060 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescanr)  #1055 (line in Coconut source)


def postscanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #1063 (line in Coconut source)
    """
    postscanr :: (a -> b -> b) -> b -> Vector a -> Vector b
    -- scanr without its last element, init
    """  #1067 (line in Coconut source)
    return scanr(func, init, v)[:-1]  #1068 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscanr)  #1063 (line in Coconut source)


@_coconut_tco  #1071 (line in Coconut source)
def iscanr(func: _coconut.typing.Callable[[int, A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #1071 (line in Coconut source)
    """
    iscanr :: (Int -> a -> b -> b) -> b -> Vector a -> Vector b
    """  #1074 (line in Coconut source)
    return _coconut_tail_call_of(scanr)(lambda ix, acc: func(*ix, acc), init, indexed(v))  #1075 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iscanr)  #1071 (line in Coconut source)


prescanr_ = prescanr  #1078 (line in Coconut source)
postscanr_ = postscanr  #1079 (line in Coconut source)
iscanr_ = iscanr  #1080 (line in Coconut source)


# Comparisons:


@_coconut_tco  #1086 (line in Coconut source)
def eqBy(rel: _coconut.typing.Callable[[A, B], bool], v1: Vector[A], v2: Vector[B]) -> bool:  #1086 (line in Coconut source)
    """
    eqBy :: (a -> b -> Bool) -> Vector a -> Vector b -> Bool
    """  #1089 (line in Coconut source)
    if TYPE_CHECKING:  #1090 (line in Coconut source)
        return len(v1) == len(v2) and _builtins.all(starmap(rel, _builtins.zip(v1, v2)))  #1090 (line in Coconut source)
    else:  #1090 (line in Coconut source)
        _coconut_tail_operand_0 = len(v1) == len(v2)  #1090 (line in Coconut source)
        if not _coconut_tail_operand_0:  #1090 (line in Coconut source)
            return _coconut_tail_operand_0  #1090 (line in Coconut source)
        return _coconut_tail_call_of(_builtins.all)(starmap(rel, _builtins.zip(v1, v2)))  #1090 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqBy)  #1086 (line in Coconut source)


def cmpBy(cmp: _coconut.typing.Callable[[A, B], Ordering], v1: Vector[A], v2: Vector[B]) -> Ordering:  #1093 (line in Coconut source)
    """
    cmpBy :: (a -> b -> Ordering) -> Vector a -> Vector b -> Ordering
    """  #1096 (line in Coconut source)
    return next(  #1097 (line in Coconut source)
        (o for o in starmap(cmp, _builtins.zip(v1, v2)) if o != eq),  #1098 (line in Coconut source)
        compare(len(v1), len(v2)))  #1099 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmpBy)  #1093 (line in Coconut source)


__all__ = [  #1103 (line in Coconut source)
    "Vector",  #1104 (line in Coconut source)
    "empty",  #1105 (line in Coconut source)
    "singleton",  #1106 (line in Coconut source)
    "replicate",  #1107 (line in Coconut source)
    "generate",  #1108 (line in Coconut source)
    "iterateN",  #1109 (line in Coconut source)
    "unfoldr",  #1110 (line in Coconut source)
    "unfoldrN",  #1111 (line in Coconut source)
    "unfoldrExactN",  #1112 (line in Coconut source)
    "constructN",  #1113 (line in Coconut source)
    "enumFromN",  #1114 (line in Coconut source)
    "enumFromStepN",  #1115 (line in Coconut source)
    "enumFromTo",  #1116 (line in Coconut source)
    "enumFromThenTo",  #1117 (line in Coconut source)
    "fromList",  #1118 (line in Coconut source)
    "fromListN",  #1119 (line in Coconut source)
    "toList",  #1120 (line in Coconut source)
    "cons",  #1121 (line in Coconut source)
    "snoc",  #1122 (line in Coconut source)
    "append",  #1123 (line in Coconut source)
    "concat",  #1124 (line in Coconut source)
    "force",  #1125 (line in Coconut source)
    "length",  #1126 (line in Coconut source)
    "null",  #1127 (line in Coconut source)
    "index",  #1128 (line in Coconut source)
    "unsafeIndex",  #1129 (line in Coconut source)
    "indexMaybe",  #1130 (line in Coconut source)
    "head",  #1131 (line in Coconut source)
    "last",  #1132 (line in Coconut source)
    "slice",  #1133 (line in Coconut source)
    "init",  #1134 (line in Coconut source)
    "tail",  #1135 (line in Coconut source)
    "take",  #1136 (line in Coconut source)
    "drop",  #1137 (line in Coconut source)
    "splitAt",  #1138 (line in Coconut source)
    "uncons",  #1139 (line in Coconut source)
    "unsnoc",  #1140 (line in Coconut source)
    "update",  #1141 (line in Coconut source)
    "accum",  #1142 (line in Coconut source)
    "accumulate",  #1143 (line in Coconut source)
    "reverse",  #1144 (line in Coconut source)
    "backpermute",  #1145 (line in Coconut source)
    "modify",  #1146 (line in Coconut source)
    "create",  #1147 (line in Coconut source)
    "thaw",  #1148 (line in Coconut source)
    "freeze",  #1149 (line in Coconut source)
    "map",  #1150 (line in Coconut source)
    "imap",  #1151 (line in Coconut source)
    "concatMap",  #1152 (line in Coconut source)
    "indexed",  #1153 (line in Coconut source)
    "mapM",  #1154 (line in Coconut source)
    "imapM",  #1155 (line in Coconut source)
    "forM",  #1156 (line in Coconut source)
    "mapM_",  #1157 (line in Coconut source)
    "forM_",  #1158 (line in Coconut source)
    "zipWith",  #1159 (line in Coconut source)
    "zipWith3",  #1160 (line in Coconut source)
    "izipWith",  #1161 (line in Coconut source)
    "zip",  #1162 (line in Coconut source)
    "zip3",  #1163 (line in Coconut source)
    "unzip",  #1164 (line in Coconut source)
    "unzip3",  #1165 (line in Coconut source)
    "filter",  #1166 (line in Coconut source)
    "ifilter",  #1167 (line in Coconut source)
    "mapMaybe",  #1168 (line in Coconut source)
    "imapMaybe",  #1169 (line in Coconut source)
    "catMaybes",  #1170 (line in Coconut source)
    "takeWhile",  #1171 (line in Coconut source)
    "dropWhile",  #1172 (line in Coconut source)
    "uniq",  #1173 (line in Coconut source)
    "partition",  #1174 (line in Coconut source)
    "span",  #1175 (line in Coconut source)
    "break_",  #1176 (line in Coconut source)
    "elem",  #1177 (line in Coconut source)
    "notElem",  #1178 (line in Coconut source)
    "find",  #1179 (line in Coconut source)
    "findIndex",  #1180 (line in Coconut source)
    "findIndices",  #1181 (line in Coconut source)
    "elemIndex",  #1182 (line in Coconut source)
    "elemIndices",  #1183 (line in Coconut source)
    "foldl",  #1184 (line in Coconut source)
    "foldl_",  #1185 (line in Coconut source)
    "foldl1",  #1186 (line in Coconut source)
    "foldl1_",  #1187 (line in Coconut source)
    "foldr",  #1188 (line in Coconut source)
    "foldr_",  #1189 (line in Coconut source)
    "foldr1",  #1190 (line in Coconut source)
    "ifoldl",  #1191 (line in Coconut source)
    "ifoldl_",  #1192 (line in Coconut source)
    "ifoldr",  #1193 (line in Coconut source)
    "all",  #1194 (line in Coconut source)
    "any",  #1195 (line in Coconut source)
    "and_",  #1196 (line in Coconut source)
    "or_",  #1197 (line in Coconut source)
    "sum",  #1198 (line in Coconut source)
    "product",  #1199 (line in Coconut source)
    "maximum",  #1200 (line in Coconut source)
    "minimum",  #1201 (line in Coconut source)
    "maximumBy",  #1202 (line in Coconut source)
    "minimumBy",  #1203 (line in Coconut source)
    "maxIndex",  #1204 (line in Coconut source)
    "minIndex",  #1205 (line in Coconut source)
    "foldM",  #1206 (line in Coconut source)
    "prescanl",  #1207 (line in Coconut source)
    "postscanl",  #1208 (line in Coconut source)
    "scanl",  #1209 (line in Coconut source)
    "scanl1",  #1210 (line in Coconut source)
    "iscanl",  #1211 (line in Coconut source)
    "scanr",  #1212 (line in Coconut source)
    "scanr1",  #1213 (line in Coconut source)
    "convert",  #1214 (line in Coconut source)
    "unsafeHead",  #1215 (line in Coconut source)
    "unsafeLast",  #1216 (line in Coconut source)
    "unsafeInit",  #1217 (line in Coconut source)
    "unsafeTail",  #1218 (line in Coconut source)
    "unsafeTake",  #1219 (line in Coconut source)
    "unsafeDrop",  #1220 (line in Coconut source)
    "unsafeSlice",  #1221 (line in Coconut source)
    "unsafeUpd",  #1222 (line in Coconut source)
    "unsafeUpdate",  #1223 (line in Coconut source)
    "unsafeAccum",  #1224 (line in Coconut source)
    "unsafeBackpermute",  #1225 (line in Coconut source)
    "unsafeFreeze",  #1226 (line in Coconut source)
    "unsafeThaw",  #1227 (line in Coconut source)
    "indexM",  #1228 (line in Coconut source)
    "headM",  #1229 (line in Coconut source)
    "lastM",  #1230 (line in Coconut source)
    "unsafeIndexM",  #1231 (line in Coconut source)
    "unsafeHeadM",  #1232 (line in Coconut source)
    "unsafeLastM",  #1233 (line in Coconut source)
    "replicateM",  #1234 (line in Coconut source)
    "generateM",  #1235 (line in Coconut source)
    "iterateNM",  #1236 (line in Coconut source)
    "createT",  #1237 (line in Coconut source)
    "unfoldrM",  #1238 (line in Coconut source)
    "unfoldrNM",  #1239 (line in Coconut source)
    "unfoldrExactNM",  #1240 (line in Coconut source)
    "constructrN",  #1241 (line in Coconut source)
    "update_",  #1242 (line in Coconut source)
    "accumulate_",  #1243 (line in Coconut source)
    "unsafeUpdate_",  #1244 (line in Coconut source)
    "unsafeAccumulate",  #1245 (line in Coconut source)
    "unsafeAccumulate_",  #1246 (line in Coconut source)
    "imapM_",  #1247 (line in Coconut source)
    "iforM",  #1248 (line in Coconut source)
    "iforM_",  #1249 (line in Coconut source)
    "zipWith4",  #1250 (line in Coconut source)
    "zipWith5",  #1251 (line in Coconut source)
    "zipWith6",  #1252 (line in Coconut source)
    "izipWith3",  #1253 (line in Coconut source)
    "izipWith4",  #1254 (line in Coconut source)
    "izipWith5",  #1255 (line in Coconut source)
    "izipWith6",  #1256 (line in Coconut source)
    "zip4",  #1257 (line in Coconut source)
    "zip5",  #1258 (line in Coconut source)
    "zip6",  #1259 (line in Coconut source)
    "unzip4",  #1260 (line in Coconut source)
    "unzip5",  #1261 (line in Coconut source)
    "unzip6",  #1262 (line in Coconut source)
    "zipWithM",  #1263 (line in Coconut source)
    "izipWithM",  #1264 (line in Coconut source)
    "zipWithM_",  #1265 (line in Coconut source)
    "izipWithM_",  #1266 (line in Coconut source)
    "filterM",  #1267 (line in Coconut source)
    "mapMaybeM",  #1268 (line in Coconut source)
    "imapMaybeM",  #1269 (line in Coconut source)
    "unstablePartition",  #1270 (line in Coconut source)
    "partitionWith",  #1271 (line in Coconut source)
    "spanR",  #1272 (line in Coconut source)
    "breakR",  #1273 (line in Coconut source)
    "groupBy",  #1274 (line in Coconut source)
    "group",  #1275 (line in Coconut source)
    "findIndexR",  #1276 (line in Coconut source)
    "foldr1_",  #1277 (line in Coconut source)
    "ifoldr_",  #1278 (line in Coconut source)
    "foldMap",  #1279 (line in Coconut source)
    "foldMap_",  #1280 (line in Coconut source)
    "maximumOn",  #1281 (line in Coconut source)
    "minimumOn",  #1282 (line in Coconut source)
    "minIndexBy",  #1283 (line in Coconut source)
    "maxIndexBy",  #1284 (line in Coconut source)
    "ifoldM",  #1285 (line in Coconut source)
    "fold1M",  #1286 (line in Coconut source)
    "foldM_",  #1287 (line in Coconut source)
    "ifoldM_",  #1288 (line in Coconut source)
    "fold1M_",  #1289 (line in Coconut source)
    "sequence",  #1290 (line in Coconut source)
    "sequence_",  #1291 (line in Coconut source)
    "prescanl_",  #1292 (line in Coconut source)
    "postscanl_",  #1293 (line in Coconut source)
    "scanl_",  #1294 (line in Coconut source)
    "scanl1_",  #1295 (line in Coconut source)
    "iscanl_",  #1296 (line in Coconut source)
    "prescanr",  #1297 (line in Coconut source)
    "prescanr_",  #1298 (line in Coconut source)
    "postscanr",  #1299 (line in Coconut source)
    "postscanr_",  #1300 (line in Coconut source)
    "scanr_",  #1301 (line in Coconut source)
    "scanr1_",  #1302 (line in Coconut source)
    "iscanr",  #1303 (line in Coconut source)
    "iscanr_",  #1304 (line in Coconut source)
    "eqBy",  #1305 (line in Coconut source)
    "cmpBy"]  #1306 (line in Coconut source)
