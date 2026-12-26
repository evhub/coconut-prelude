#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa6b22012

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #19 (line in Coconut source)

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
            raise _coconut_FunctionMatchError('case def enumFromThenTo', _coconut_match_args, _coconut_match_kwargs)  #135 (line in Coconut source)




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
    if v:  #243 (line in Coconut source)
        return _coconut_tail_call_of(Just)((v[0], tuple(v[1:])))  #243 (line in Coconut source)
    return nothing  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #242 (line in Coconut source)


@_coconut_tco  #247 (line in Coconut source)
def unsnoc(v: Vector[A]) -> Maybe[(_coconut.typing.Tuple[Vector[A], A])]:  #247 (line in Coconut source)
    if v:  #248 (line in Coconut source)
        return _coconut_tail_call_of(Just)((tuple(v[:-1]), v[-1]))  #248 (line in Coconut source)
    return nothing  #248 (line in Coconut source)


# Updates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #247 (line in Coconut source)


def update(v: Vector[A], updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, A])]) -> Vector[A]:  #255 (line in Coconut source)
    """
    (//) :: Vector a -> [(Int, a)] -> Vector a
    -- v with the elements at the given indices replaced (later ones win)
    """  #259 (line in Coconut source)
    _coconut_where_new_0 = dict(_checked(len(v), updates))  #261 (line in Coconut source)


    return tuple((_coconut_where_new_0.get(i, x) for i, x in enumerate(v)))  #260 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #255 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _checked(n: int, updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, T.Any])]) -> T.Iterator[(_coconut.typing.Tuple[int, T.Any])]:  #264 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(_coconut_partial(_check_index, n), updates)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #264 (line in Coconut source)


def _check_index(n: int, update: (_coconut.typing.Tuple[int, T.Any])) -> (_coconut.typing.Tuple[int, T.Any]):  #268 (line in Coconut source)
    if not 0 <= update[0] < n:  #269 (line in Coconut source)
        raise IndexError(f"index out of bounds {(update[0], n)}")  #270 (line in Coconut source)
    return update  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_index)  #268 (line in Coconut source)


def accum(func: _coconut.typing.Callable[[A, B], A], v: Vector[A], updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, B])]) -> Vector[A]:  #274 (line in Coconut source)
    """
    accum :: (a -> b -> a) -> Vector a -> [(Int, b)] -> Vector a
    -- each element combined with the values given for its index, in order
    """  #278 (line in Coconut source)
    _coconut_where_by_index_0 = (collectby)(_coconut.operator.itemgetter((0)), _checked(len(v), updates), value_func=_coconut.operator.itemgetter((1)))  #280 (line in Coconut source)


    return tuple((reduce(func, _coconut_where_by_index_0.get(i, ()), x) for i, x in enumerate(v)))  #279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #274 (line in Coconut source)


accumulate = accum  #283 (line in Coconut source)


def reverse(v: Vector[A]) -> Vector[A]:  #286 (line in Coconut source)
    return tuple(v[::-1])  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #286 (line in Coconut source)


def backpermute(v: Vector[A], indices: _coconut.typing.Iterable[int]) -> Vector[A]:  #289 (line in Coconut source)
    """
    backpermute :: Vector a -> Vector Int -> Vector a
    -- the elements of v at the indices, in order
    """  #293 (line in Coconut source)
    return (  #294 (line in Coconut source)
        (tuple)(  #297 (line in Coconut source)
        (_builtins.map)(_coconut_partial(index, v), indices)))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpermute)  #289 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def modify(action: _coconut.typing.Callable[[MVector], T.Any], v: Vector[A]) -> Vector[A]:  #301 (line in Coconut source)
    """
    modify :: (forall s. MVector s a -> ST s ()) -> Vector a -> Vector a
    -- runs action on a mutable copy of v
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(thaw(v), (lambda mv: (bind)(action(mv), (lambda _: freeze(mv))))))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #301 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def create(st: T.Any) -> Vector[T.Any]:  #309 (line in Coconut source)
    """
    create :: (forall s. ST s (MVector s a)) -> Vector a
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(st, freeze))  #313 (line in Coconut source)


# Elementwise operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #309 (line in Coconut source)


def map(func: _coconut.typing.Callable[[A], B], v: Vector[A]) -> Vector[B]:  #319 (line in Coconut source)
    return ((tuple)(  #322 (line in Coconut source)
        (_builtins.map)(func, v)))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #319 (line in Coconut source)


def imap(func: _coconut.typing.Callable[[int, A], B], v: Vector[A]) -> Vector[B]:  #326 (line in Coconut source)
    """
    imap :: (Int -> a -> b) -> Vector a -> Vector b
    """  #329 (line in Coconut source)
    return (  #330 (line in Coconut source)
        (tuple)(  #334 (line in Coconut source)
        (starmap)(func,  #333 (line in Coconut source)
        (enumerate)(v))))  #332 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imap)  #326 (line in Coconut source)


def concatMap(func: _coconut.typing.Callable[[A], Vector[B]], v: Vector[A]) -> Vector[B]:  #338 (line in Coconut source)
    return ((tuple)(  #342 (line in Coconut source)
        (flatten)(  #341 (line in Coconut source)
        (_builtins.map)(func, v))))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #338 (line in Coconut source)


def indexed(v: Vector[A]) -> Vector[(_coconut.typing.Tuple[int, A])]:  #346 (line in Coconut source)
    return ((tuple)(  #349 (line in Coconut source)
        (enumerate)(v)))  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexed)  #346 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #353 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Vector a -> m (Vector b)
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, tuple(v))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #353 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def imapM(func: _coconut.typing.Callable[[int, A], T.Any], v: Vector[A]) -> T.Any:  #360 (line in Coconut source)
    if TYPE_CHECKING:  #360 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #361 (line in Coconut source)
    else:  #360 (line in Coconut source)
        @_coconut_tco  #360 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #360 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #360 (line in Coconut source)
            if TYPE_CHECKING:  #360 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #360 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #360 (line in Coconut source)
                i = _coconut_sentinel  #360 (line in Coconut source)
                x = _coconut_sentinel  #360 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #361 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #360 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #360 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #360 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #360 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_4[0]  #360 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_4[1]  #360 (line in Coconut source)
            if _coconut_match_kwargs:  #360 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #360 (line in Coconut source)
            i = _coconut_match_set_name_i  #360 (line in Coconut source)
            x = _coconut_match_set_name_x  #360 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #360 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #360 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #361 (line in Coconut source)

    return _coconut_tail_call_of(traverse)(  #360 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), indexed(v))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM)  #360 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def forM(v: Vector[A], func: _coconut.typing.Callable[[A], T.Any]) -> T.Any:  #365 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(func, v)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #365 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #368 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, v)  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #368 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def forM_(v: Vector[A], func: _coconut.typing.Callable[[A], T.Any]) -> T.Any:  #371 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, v)  #371 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #371 (line in Coconut source)


def zipWith(  #377 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B], T.Any],  #378 (line in Coconut source)
    v1: Vector[A],  #379 (line in Coconut source)
    v2: Vector[B]  #380 (line in Coconut source)
    ) -> Vector[T.Any]:  #381 (line in Coconut source)
    return (tuple)(_builtins.map(func, v1, v2))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #377 (line in Coconut source)


def zipWith3(  #384 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #385 (line in Coconut source)
    v1: Vector[T.Any],  #386 (line in Coconut source)
    v2: Vector[T.Any],  #387 (line in Coconut source)
    v3: Vector[T.Any]  #388 (line in Coconut source)
    ) -> Vector[T.Any]:  #389 (line in Coconut source)
    return (tuple)(_builtins.map(func, v1, v2, v3))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #384 (line in Coconut source)


def izipWith(func: _coconut.typing.Callable[[int, A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> Vector[T.Any]:  #393 (line in Coconut source)
    return (tuple)(_builtins.map(func, count(), v1, v2))  #394 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith)  #393 (line in Coconut source)


def zip(v1: Vector[A], v2: Vector[B]) -> Vector[(_coconut.typing.Tuple[A, B])]:  #397 (line in Coconut source)
    return (tuple)(_builtins.zip(v1, v2))  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #397 (line in Coconut source)


def zip3(  #400 (line in Coconut source)
    v1: Vector[T.Any],  #401 (line in Coconut source)
    v2: Vector[T.Any],  #402 (line in Coconut source)
    v3: Vector[T.Any]  #403 (line in Coconut source)
    ) -> Vector[T.Any]:  #404 (line in Coconut source)
    return (tuple)(_builtins.zip(v1, v2, v3))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #400 (line in Coconut source)


def unzip(v: Vector[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Vector[A], Vector[B]]):  #407 (line in Coconut source)
    return (tuple((p[0] for p in v)), tuple((p[1] for p in v)))  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #407 (line in Coconut source)


def unzip3(v: Vector[T.Any]) -> (_coconut.typing.Tuple[Vector[T.Any], Vector[T.Any], Vector[T.Any]]):  #411 (line in Coconut source)
    return (tuple((p[0] for p in v)), tuple((p[1] for p in v)), tuple((p[2] for p in v)))  #412 (line in Coconut source)


# Filtering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #411 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #418 (line in Coconut source)
    return ((tuple)(  #421 (line in Coconut source)
        (_builtins.filter)(pred, v)))  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #418 (line in Coconut source)


def ifilter(pred: _coconut.typing.Callable[[int, A], bool], v: Vector[A]) -> Vector[A]:  #425 (line in Coconut source)
    return tuple(  #425 (line in Coconut source)
        (x for i, x in enumerate(v) if pred(i, x)))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifilter)  #425 (line in Coconut source)


def mapMaybe(func: _coconut.typing.Callable[[A], Maybe[B]], v: Vector[A]) -> Vector[B]:  #430 (line in Coconut source)
    return tuple((m.x for m in _builtins.map(func, v) if (isinstance)(m, Just)))  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #430 (line in Coconut source)


def imapMaybe(func: _coconut.typing.Callable[[int, A], Maybe[B]], v: Vector[A]) -> Vector[B]:  #434 (line in Coconut source)
    return tuple((m.x for m in starmap(func, enumerate(v)) if (isinstance)(m, Just)))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybe)  #434 (line in Coconut source)


def catMaybes(v: Vector[Maybe[A]]) -> Vector[A]:  #438 (line in Coconut source)
    return tuple(  #438 (line in Coconut source)
        (m.x for m in v if (isinstance)(m, Just)))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #438 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #443 (line in Coconut source)
    return ((tuple)(  #446 (line in Coconut source)
        (takewhile)(pred, v)))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #443 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #450 (line in Coconut source)
    return ((tuple)(  #453 (line in Coconut source)
        (dropwhile)(pred, v)))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #450 (line in Coconut source)


def uniq(v: Vector[A]) -> Vector[A]:  #457 (line in Coconut source)
    """
    uniq :: Eq a => Vector a -> Vector a
    -- v without adjacent duplicates
    """  #461 (line in Coconut source)
    return tuple((x for i, x in enumerate(v) if i == 0 or x != v[i - 1]))  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniq)  #457 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #465 (line in Coconut source)
    return (tuple((x for x in v if pred(x))), tuple((x for x in v if not pred(x))))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #465 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #469 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(  #469 (line in Coconut source)
        len(takeWhile(pred, v)), v)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #469 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def break_(  #474 (line in Coconut source)
    pred: _coconut.typing.Callable[[A], bool],  #475 (line in Coconut source)
    v: Vector[A]) -> (  #476 (line in Coconut source)
    _coconut.typing.Tuple[Vector[A], Vector[A]]):  #477 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), v)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #474 (line in Coconut source)


def elem(x: A, v: Vector[A]) -> bool:  #480 (line in Coconut source)
    return x in v  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #480 (line in Coconut source)


def notElem(x: A, v: Vector[A]) -> bool:  #483 (line in Coconut source)
    return x not in v  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #483 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[A]:  #486 (line in Coconut source)
    return next(  #486 (line in Coconut source)
        (Just(x) for x in v if pred(x)), nothing)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #486 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[int]:  #491 (line in Coconut source)
    return next(  #491 (line in Coconut source)
        (Just(i) for i, x in enumerate(v) if pred(x)), nothing)  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #491 (line in Coconut source)


def findIndices(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[int]:  #496 (line in Coconut source)
    return tuple(  #496 (line in Coconut source)
        (i for i, x in enumerate(v) if pred(x)))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #496 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def elemIndex(x: A, v: Vector[A]) -> Maybe[int]:  #501 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(_coconut_partial((_coconut.operator.eq), x), v)  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #501 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def elemIndices(x: A, v: Vector[A]) -> Vector[int]:  #504 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(_coconut_partial((_coconut.operator.eq), x), v)  #504 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #504 (line in Coconut source)


def foldl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> B:  #510 (line in Coconut source)
    return reduce(func, v, init)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #510 (line in Coconut source)


foldl_ = foldl  #513 (line in Coconut source)


@_coconut_tco  #516 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> A:  #516 (line in Coconut source)
    if v:  #517 (line in Coconut source)
        return reduce(func, v)  #517 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("foldl1")  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #516 (line in Coconut source)


foldl1_ = foldl1  #521 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> B:  #524 (line in Coconut source)
    return reduce(  #524 (line in Coconut source)
        lambda acc, x: func(x, acc), v[::-1], init)  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #524 (line in Coconut source)


foldr_ = foldr  #529 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def foldr1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> A:  #532 (line in Coconut source)
    if v:  #533 (line in Coconut source)
        return reduce(lambda acc, x: func(x, acc), v[::-1])  #533 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("foldr1")  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #532 (line in Coconut source)


def ifoldl(func: _coconut.typing.Callable[[B, int, A], B], init: B, v: Vector[A]) -> B:  #537 (line in Coconut source)
    """
    ifoldl :: (a -> Int -> b -> a) -> a -> Vector b -> a
    """  #540 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(v), init)  #541 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldl)  #537 (line in Coconut source)


ifoldl_ = ifoldl  #544 (line in Coconut source)


def ifoldr(func: _coconut.typing.Callable[[int, A, B], B], init: B, v: Vector[A]) -> B:  #547 (line in Coconut source)
    """
    ifoldr :: (Int -> a -> b -> b) -> b -> Vector a -> b
    """  #550 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), tuple(enumerate(v))[::-1], init)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldr)  #547 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> bool:  #554 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(_builtins.map(pred, v))  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #554 (line in Coconut source)


@_coconut_tco  #557 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> bool:  #557 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(_builtins.map(pred, v))  #557 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #557 (line in Coconut source)


@_coconut_tco  #560 (line in Coconut source)
def and_(v: Vector[bool]) -> bool:  #560 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(v)  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #560 (line in Coconut source)


@_coconut_tco  #563 (line in Coconut source)
def or_(v: Vector[bool]) -> bool:  #563 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(v)  #563 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #563 (line in Coconut source)


@_coconut_tco  #566 (line in Coconut source)
def sum(v: Vector[T.Any]) -> T.Any:  #566 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.sum)(v)  #566 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #566 (line in Coconut source)


def product(v: Vector[T.Any]) -> T.Any:  #569 (line in Coconut source)
    return reduce((_coconut.operator.mul), v, 1)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #569 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def maximum(v: Vector[T.Any]) -> T.Any:  #572 (line in Coconut source)
    if v:  #572 (line in Coconut source)
        return max(v)  #572 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximum")  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #572 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def minimum(v: Vector[T.Any]) -> T.Any:  #575 (line in Coconut source)
    if v:  #575 (line in Coconut source)
        return min(v)  #575 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimum")  #575 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #575 (line in Coconut source)


@_coconut_tco  #578 (line in Coconut source)
def maximumBy(cmp: T.Any, v: Vector[A]) -> A:  #578 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Vector a -> a
    -- the first of the maximal elements
    """  #582 (line in Coconut source)
    if v:  #585 (line in Coconut source)
        return reduce(lambda best, x: x if cmp(x, best) == gt else best, v)  #584 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximumBy")  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #578 (line in Coconut source)


@_coconut_tco  #590 (line in Coconut source)
def minimumBy(cmp: T.Any, v: Vector[A]) -> A:  #590 (line in Coconut source)
    if v:  #593 (line in Coconut source)
        return reduce(lambda best, x: x if cmp(best, x) == gt else best, v)  #592 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimumBy")  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #590 (line in Coconut source)


@_coconut_tco  #598 (line in Coconut source)
def maxIndex(v: Vector[T.Any]) -> int:  #598 (line in Coconut source)
    if v:  #599 (line in Coconut source)
        return max(range(len(v)), key=v.__getitem__)  #599 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maxIndex")  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndex)  #598 (line in Coconut source)


@_coconut_tco  #603 (line in Coconut source)
def minIndex(v: Vector[T.Any]) -> int:  #603 (line in Coconut source)
    if v:  #604 (line in Coconut source)
        return min(range(len(v)), key=v.__getitem__)  #604 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minIndex")  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndex)  #603 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[B, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #608 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(func, init, v)  #608 (line in Coconut source)


# Scans:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #608 (line in Coconut source)


def prescanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #614 (line in Coconut source)
    """
    prescanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    -- the accumulator before each element: init, then the partial results
    --  except the last
    """  #619 (line in Coconut source)
    return scanl(func, init, v)[:-1]  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescanl)  #614 (line in Coconut source)


def postscanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #623 (line in Coconut source)
    """
    postscanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    -- the accumulator after each element
    """  #627 (line in Coconut source)
    return scanl(func, init, v)[1:]  #628 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscanl)  #623 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #631 (line in Coconut source)
    """
    scanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    """  #634 (line in Coconut source)
    return (tuple)(scan(func, v, init))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #631 (line in Coconut source)


def scanl1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> Vector[A]:  #638 (line in Coconut source)
    return (tuple)(scan(func, v))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #638 (line in Coconut source)


def iscanl(func: _coconut.typing.Callable[[int, B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #641 (line in Coconut source)
    """
    iscanl :: (Int -> a -> b -> a) -> a -> Vector b -> Vector a
    """  #644 (line in Coconut source)
    return (tuple)(scan(lambda acc, ix: func(ix[0], acc, ix[1]), enumerate(v), init))  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iscanl)  #641 (line in Coconut source)


def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #648 (line in Coconut source)
    return (  #649 (line in Coconut source)
        ((tuple)(  #651 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), v[::-1], init)))[_coconut.slice(None, None,  #650 (line in Coconut source)
        -1)])  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #648 (line in Coconut source)


def scanr1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> Vector[A]:  #656 (line in Coconut source)
    return (  #657 (line in Coconut source)
        ((tuple)(  #659 (line in Coconut source)
        scan(lambda acc, x: func(x, acc), v[::-1])))[_coconut.slice(None, None,  #658 (line in Coconut source)
        -1)])  #660 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #656 (line in Coconut source)


def convert(v: _coconut.typing.Iterable[A]) -> Vector[A]:  #667 (line in Coconut source)
    return tuple(v)  #667 (line in Coconut source)


# Functions that skip the bounds checks in Haskell (they're still made here):

if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert)  #667 (line in Coconut source)


unsafeHead = head  #672 (line in Coconut source)
unsafeLast = last  #673 (line in Coconut source)
unsafeInit = init  #674 (line in Coconut source)
unsafeTail = tail  #675 (line in Coconut source)
unsafeTake = take  #676 (line in Coconut source)
unsafeDrop = drop  #677 (line in Coconut source)
unsafeSlice = slice  #678 (line in Coconut source)
unsafeUpd = unsafeUpdate = update  #679 (line in Coconut source)
unsafeAccum = unsafeAccumulate = accum  #680 (line in Coconut source)
unsafeBackpermute = backpermute  #681 (line in Coconut source)
unsafeFreeze = freeze  #682 (line in Coconut source)
unsafeThaw = thaw  #683 (line in Coconut source)


# Monadic construction and indexing:


@_coconut_tco  #689 (line in Coconut source)
def indexM(v: Vector[A], i: int) -> T.Any:  #689 (line in Coconut source)
    """
    indexM :: Monad m => Vector a -> Int -> m a
    """  #692 (line in Coconut source)
    return _coconut_tail_call_of(pure)(index(v, i))  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexM)  #689 (line in Coconut source)


@_coconut_tco  #696 (line in Coconut source)
def headM(v: Vector[A]) -> T.Any:  #696 (line in Coconut source)
    return _coconut_tail_call_of(pure)(head(v))  #696 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headM)  #696 (line in Coconut source)


@_coconut_tco  #699 (line in Coconut source)
def lastM(v: Vector[A]) -> T.Any:  #699 (line in Coconut source)
    return _coconut_tail_call_of(pure)(last(v))  #699 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastM)  #699 (line in Coconut source)


unsafeIndexM = indexM  #702 (line in Coconut source)
unsafeHeadM = headM  #703 (line in Coconut source)
unsafeLastM = lastM  #704 (line in Coconut source)


@_coconut_tco  #707 (line in Coconut source)
def replicateM(n: int, action: T.Any) -> T.Any:  #707 (line in Coconut source)
    """
    replicateM :: Monad m => Int -> m a -> m (Vector a)
    """  #710 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(replicate(n, action))  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #707 (line in Coconut source)


@_coconut_tco  #714 (line in Coconut source)
def generateM(n: int, func: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #714 (line in Coconut source)
    """
    generateM :: Monad m => Int -> (Int -> m a) -> m (Vector a)
    """  #717 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(func, tuple(range(n)))  #718 (line in Coconut source)


#: a vector built from the left, as (all but the last element, the last element), or None if it's empty
if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateM)  #714 (line in Coconut source)


if TYPE_CHECKING:  #722 (line in Coconut source)
    _Cells = _coconut.TypeAliasType("_Cells", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]')  # type: _coconut.typing.TypeAlias  #722 (line in Coconut source)
else:  #722 (line in Coconut source)
    _Cells = _coconut_type_alias('_Cells', '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, T.Any])]', _coconut.globals())  #722 (line in Coconut source)



def _from_cells(cells: _Cells) -> Vector[T.Any]:  #725 (line in Coconut source)
    return tuple(unfold(_uncell, cells))[::-1]  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_cells)  #725 (line in Coconut source)


def _uncell(cells: _Cells) -> _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, _Cells])]:  #729 (line in Coconut source)
    return ((cells[1], cells[0]) if cells is not None else None)  #730 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uncell)  #729 (line in Coconut source)


@_coconut_tco  #734 (line in Coconut source)
def _unfold_m(n: _coconut.typing.Optional[int], func: _coconut.typing.Callable[[T.Any], T.Any], cells: _Cells, seed: T.Any) -> T.Any:  #734 (line in Coconut source)
    """The elements that func gives, at most n (if there's a limit), after cells."""  #735 (line in Coconut source)
    if n is not None and n <= 0:  #736 (line in Coconut source)
        return _coconut_tail_call_of(pure)(_from_cells(cells))  #736 (line in Coconut source)
    return _coconut_tail_call_of((bind))(func(seed),  #736 (line in Coconut source)
        (lambda step: (  #737 (line in Coconut source)
            _unfold_m(  #738 (line in Coconut source)
                n - 1 if n is not None else None, func, (cells, step.x[0]), step.x[1])  #739 (line in Coconut source)
            if (isinstance)(step, Just)  #741 (line in Coconut source)
            else pure(_from_cells(cells)))))  #742 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unfold_m)  #734 (line in Coconut source)


@_coconut_tco  #747 (line in Coconut source)
def unfoldrM(func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #747 (line in Coconut source)
    """
    unfoldrM :: Monad m => (b -> m (Maybe (a, b))) -> b -> m (Vector a)
    """  #750 (line in Coconut source)
    return _coconut_tail_call_of(_unfold_m)(None, func, None, seed)  #751 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrM)  #747 (line in Coconut source)


@_coconut_tco  #754 (line in Coconut source)
def unfoldrNM(n: int, func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #754 (line in Coconut source)
    """
    unfoldrNM :: Monad m => Int -> (b -> m (Maybe (a, b))) -> b -> m (Vector a)
    """  #757 (line in Coconut source)
    return _coconut_tail_call_of(_unfold_m)(n, func, None, seed)  #758 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrNM)  #754 (line in Coconut source)


@_coconut_tco  #761 (line in Coconut source)
def unfoldrExactNM(n: int, func: _coconut.typing.Callable[[B], T.Any], seed: B) -> T.Any:  #761 (line in Coconut source)
    """
    unfoldrExactNM :: Monad m => Int -> (b -> m (a, b)) -> b -> m (Vector a)
    """  #764 (line in Coconut source)
    return _coconut_tail_call_of(unfoldrNM)(n, _coconut_base_compose(func, (_coconut_partial(fmap, Just), 0, False)), seed)  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrExactNM)  #761 (line in Coconut source)


@_coconut_tco  #768 (line in Coconut source)
def iterateNM(n: int, func: _coconut.typing.Callable[[A], T.Any], x: A) -> T.Any:  #768 (line in Coconut source)
    """
    iterateNM :: Monad m => Int -> (a -> m a) -> a -> m (Vector a)
    """  #771 (line in Coconut source)
    if n <= 0:  #772 (line in Coconut source)
        return _coconut_tail_call_of(pure)(())  #772 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_from_cells,  #774 (line in Coconut source)
        _foldM(  #772 (line in Coconut source)
        lambda cells, _: (fmap)(lambda y: (cells, y), func(cells[1])), (None, x), range(n - 1)))  #773 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateNM)  #768 (line in Coconut source)


@_coconut_tco  #777 (line in Coconut source)
def createT(st: T.Any) -> T.Any:  #777 (line in Coconut source)
    """
    createT :: Traversable f => (forall s. ST s (f (MVector s a))) -> f (Vector a)
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(st, _coconut_partial(traverse, freeze)))  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createT)  #777 (line in Coconut source)


def constructrN(n: int, func: _coconut.typing.Callable[[Vector[A]], A]) -> Vector[A]:  #784 (line in Coconut source)
    """
    constructrN :: Int -> (Vector a -> a) -> Vector a
    -- constructN from the right
    """  #788 (line in Coconut source)
    def _coconut_lambda_2(v: Vector[A]):  #789 (line in Coconut source)
        return (func(v),) + v  #789 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Vector": lambda: Vector, "A": lambda: A})  #789 (line in Coconut source)



    return _coconut_iter_getitem(iterate((_coconut_lambda_2), ()), max(0, n))  #789 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructrN)  #784 (line in Coconut source)


@_coconut_tco  #792 (line in Coconut source)
def update_(v: Vector[A], indices: _coconut.typing.Iterable[int], xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #792 (line in Coconut source)
    """
    update_ :: Vector a -> Vector Int -> Vector a -> Vector a
    """  #795 (line in Coconut source)
    return _coconut_tail_call_of(update)(v, _builtins.zip(indices, xs))  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update_)  #792 (line in Coconut source)


@_coconut_tco  #799 (line in Coconut source)
def accumulate_(  #799 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B], A],  #800 (line in Coconut source)
    v: Vector[A],  #801 (line in Coconut source)
    indices: _coconut.typing.Iterable[int],  #802 (line in Coconut source)
    xs: _coconut.typing.Iterable[B]  #803 (line in Coconut source)
    ) -> Vector[A]:  #804 (line in Coconut source)
    """
    accumulate_ :: (a -> b -> a) -> Vector a -> Vector Int -> Vector b -> Vector a
    """  #807 (line in Coconut source)
    return _coconut_tail_call_of(accum)(func, v, _builtins.zip(indices, xs))  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accumulate_)  #799 (line in Coconut source)


unsafeUpdate_ = update_  #811 (line in Coconut source)
unsafeAccumulate_ = accumulate_  #812 (line in Coconut source)


# More maps and zips:


@_coconut_tco  #818 (line in Coconut source)
def imapM_(func: _coconut.typing.Callable[[int, A], T.Any], v: Vector[A]) -> T.Any:  #818 (line in Coconut source)
    if TYPE_CHECKING:  #818 (line in Coconut source)
        _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #819 (line in Coconut source)
    else:  #818 (line in Coconut source)
        @_coconut_tco  #818 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #818 (line in Coconut source)
        def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #818 (line in Coconut source)
            if TYPE_CHECKING:  #818 (line in Coconut source)
                _coconut_match_set_name_i = _coconut_sentinel  #818 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #818 (line in Coconut source)
                i = _coconut_sentinel  #818 (line in Coconut source)
                x = _coconut_sentinel  #818 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #819 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #818 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #818 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #818 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_match_args[0]  #818 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2)):  #818 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #818 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_match_temp_5[0]  #818 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_5[1]  #818 (line in Coconut source)
            if _coconut_match_kwargs:  #818 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((i, x))', _coconut_match_args, _coconut_match_kwargs)  #818 (line in Coconut source)
            i = _coconut_match_set_name_i  #818 (line in Coconut source)
            x = _coconut_match_set_name_x  #818 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_5, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_5, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)):  #818 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((i, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #818 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #819 (line in Coconut source)

    return _coconut_tail_call_of(_mapM_)(  #818 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_3)), indexed(v))  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM_)  #818 (line in Coconut source)


@_coconut_tco  #823 (line in Coconut source)
def iforM(v: Vector[A], func: _coconut.typing.Callable[[int, A], T.Any]) -> T.Any:  #823 (line in Coconut source)
    return _coconut_tail_call_of(imapM)(func, v)  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM)  #823 (line in Coconut source)


@_coconut_tco  #826 (line in Coconut source)
def iforM_(v: Vector[A], func: _coconut.typing.Callable[[int, A], T.Any]) -> T.Any:  #826 (line in Coconut source)
    return _coconut_tail_call_of(imapM_)(func, v)  #826 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM_)  #826 (line in Coconut source)


def zipWith4(func: _coconut.typing.Callable[..., T.Any], *vs: Vector[T.Any]) -> Vector[T.Any]:  #829 (line in Coconut source)
    """
    zipWith4 :: (a -> b -> c -> d -> e) -> Vector a -> Vector b -> Vector c -> Vector d -> Vector e
    -- (any number of vectors)
    """  #833 (line in Coconut source)
    return (tuple)(starmap(func, _builtins.zip(*vs)))  #834 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith4)  #829 (line in Coconut source)


zipWith5 = zipWith6 = zipWith4  #837 (line in Coconut source)


def izipWith3(func: _coconut.typing.Callable[..., T.Any], *vs: Vector[T.Any]) -> Vector[T.Any]:  #840 (line in Coconut source)
    """
    izipWith3 :: (Int -> a -> b -> c -> d) -> Vector a -> Vector b -> Vector c -> Vector d
    -- (any number of vectors)
    """  #844 (line in Coconut source)
    return (tuple)(starmap(func, _builtins.zip(count(), *vs)))  #845 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith3)  #840 (line in Coconut source)


izipWith4 = izipWith5 = izipWith6 = izipWith3  #848 (line in Coconut source)


def zip4(*vs: Vector[T.Any]) -> Vector[T.Any]:  #851 (line in Coconut source)
    """
    zip4 :: Vector a -> Vector b -> Vector c -> Vector d -> Vector (a, b, c, d)
    -- (any number of vectors)
    """  #855 (line in Coconut source)
    return (tuple)(_builtins.zip(*vs))  #856 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip4)  #851 (line in Coconut source)


zip5 = zip6 = zip4  #859 (line in Coconut source)


def _unzip_n(n: int, v: Vector[T.Any]) -> T.Any:  #862 (line in Coconut source)
    return tuple(  #862 (line in Coconut source)
        (tuple((xs[i] for xs in v)) for i in range(n)))  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unzip_n)  #862 (line in Coconut source)


unzip4 = _coconut_partial(_unzip_n, 4)  #867 (line in Coconut source)
unzip5 = _coconut_partial(_unzip_n, 5)  #868 (line in Coconut source)
unzip6 = _coconut_partial(_unzip_n, 6)  #869 (line in Coconut source)


@_coconut_tco  #872 (line in Coconut source)
def zipWithM(func: _coconut.typing.Callable[[A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> T.Any:  #872 (line in Coconut source)
    """
    zipWithM :: Monad m => (a -> b -> m c) -> Vector a -> Vector b -> m (Vector c)
    """  #875 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(zipWith(func, v1, v2))  #876 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM)  #872 (line in Coconut source)


@_coconut_tco  #879 (line in Coconut source)
def izipWithM(  #879 (line in Coconut source)
    func: _coconut.typing.Callable[[int, A, B], T.Any],  #880 (line in Coconut source)
    v1: Vector[A],  #881 (line in Coconut source)
    v2: Vector[B]  #882 (line in Coconut source)
    ) -> T.Any:  #883 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)(izipWith(func, v1, v2))  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWithM)  #879 (line in Coconut source)


@_coconut_tco  #886 (line in Coconut source)
def zipWithM_(  #886 (line in Coconut source)
    func: _coconut.typing.Callable[[A, B], T.Any],  #887 (line in Coconut source)
    v1: Vector[A],  #888 (line in Coconut source)
    v2: Vector[B]  #889 (line in Coconut source)
    ) -> T.Any:  #890 (line in Coconut source)
    return _coconut_tail_call_of(_sequence_)(zipWith(func, v1, v2))  #890 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM_)  #886 (line in Coconut source)


@_coconut_tco  #893 (line in Coconut source)
def izipWithM_(  #893 (line in Coconut source)
    func: _coconut.typing.Callable[[int, A, B], T.Any],  #894 (line in Coconut source)
    v1: Vector[A],  #895 (line in Coconut source)
    v2: Vector[B]  #896 (line in Coconut source)
    ) -> T.Any:  #897 (line in Coconut source)
    return _coconut_tail_call_of(_sequence_)(izipWith(func, v1, v2))  #897 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWithM_)  #893 (line in Coconut source)


sequence = sequenceA  #900 (line in Coconut source)
sequence_ = _sequence_  #901 (line in Coconut source)


# More filters:


@_coconut_tco  #907 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #907 (line in Coconut source)
    """
    filterM :: Monad m => (a -> m Bool) -> Vector a -> m (Vector a)
    """  #910 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda keep: tuple((x for x, ok in _builtins.zip(v, keep) if ok)), mapM(pred, v))  #911 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #907 (line in Coconut source)


@_coconut_tco  #914 (line in Coconut source)
def mapMaybeM(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #914 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #914 (line in Coconut source)
        catMaybes,  #915 (line in Coconut source)
        mapM(func, v))  #914 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeM)  #914 (line in Coconut source)


@_coconut_tco  #919 (line in Coconut source)
def imapMaybeM(  #919 (line in Coconut source)
    func: _coconut.typing.Callable[[int, A], T.Any],  #920 (line in Coconut source)
    v: Vector[A]  #921 (line in Coconut source)
    ) -> T.Any:  #922 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(catMaybes, imapM(func, v))  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybeM)  #919 (line in Coconut source)


unstablePartition = partition  #925 (line in Coconut source)


def partitionWith(  #928 (line in Coconut source)
    func: _coconut.typing.Callable[[A], Either[T.Any, T.Any]],  #929 (line in Coconut source)
    v: Vector[A]) -> (  #930 (line in Coconut source)
    _coconut.typing.Tuple[Vector[T.Any], Vector[T.Any]]):  #931 (line in Coconut source)
    """
    partitionWith :: (a -> Either b c) -> Vector a -> (Vector b, Vector c)
    """  #934 (line in Coconut source)
    _coconut_where_lefts_0, _coconut_where_rights_0 = partitionEithers(map(func, v))  #936 (line in Coconut source)


    return (tuple(_coconut_where_lefts_0), tuple(_coconut_where_rights_0))  #935 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWith)  #928 (line in Coconut source)


def spanR(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #939 (line in Coconut source)
    """
    spanR :: (a -> Bool) -> Vector a -> (Vector a, Vector a)
    -- the longest suffix that satisfies pred, and what's before it
    """  #943 (line in Coconut source)
    _coconut_where_split_0 = len(v) - len(takeWhile(pred, v[::-1]))  #945 (line in Coconut source)


    return (drop(_coconut_where_split_0, v), take(_coconut_where_split_0, v))  #944 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanR)  #939 (line in Coconut source)


@_coconut_tco  #948 (line in Coconut source)
def breakR(  #948 (line in Coconut source)
    pred: _coconut.typing.Callable[[A], bool],  #949 (line in Coconut source)
    v: Vector[A]) -> (  #950 (line in Coconut source)
    _coconut.typing.Tuple[Vector[A], Vector[A]]):  #951 (line in Coconut source)
    return _coconut_tail_call_of(spanR)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), v)  #951 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(breakR)  #948 (line in Coconut source)


def groupBy(rel: _coconut.typing.Callable[[A, A], bool], v: Vector[A]) -> T.List[Vector[A]]:  #954 (line in Coconut source)
    """
    groupBy :: (a -> a -> Bool) -> Vector a -> [Vector a]
    -- runs of elements that rel relates to the first one in the run
    """  #958 (line in Coconut source)
    return (  #959 (line in Coconut source)
        (list)(  #962 (line in Coconut source)
        (_builtins.map)(tuple,  #961 (line in Coconut source)
        _groupBy(rel, v))))  #960 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(groupBy)  #954 (line in Coconut source)


@_coconut_tco  #966 (line in Coconut source)
def group(v: Vector[A]) -> T.List[Vector[A]]:  #966 (line in Coconut source)
    """
    group :: Eq a => Vector a -> [Vector a]
    """  #969 (line in Coconut source)
    return _coconut_tail_call_of(groupBy)((_coconut.operator.eq), v)  #970 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(group)  #966 (line in Coconut source)


@_coconut_tco  #973 (line in Coconut source)
def findIndexR(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[int]:  #973 (line in Coconut source)
    """
    findIndexR :: (a -> Bool) -> Vector a -> Maybe Int
    -- the index of the last element that satisfies pred
    """  #977 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda i: len(v) - 1 - i, findIndex(pred, v[::-1]))  #978 (line in Coconut source)


# More folds:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexR)  #973 (line in Coconut source)


foldr1_ = foldr1  #983 (line in Coconut source)
ifoldr_ = ifoldr  #984 (line in Coconut source)


@_coconut_tco  #987 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #987 (line in Coconut source)
    """
    foldMap :: Monoid m => (a -> m) -> Vector a -> m
    """  #990 (line in Coconut source)
    return _coconut_tail_call_of(_foldMap)(func, v)  #991 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #987 (line in Coconut source)


foldMap_ = foldMap  #994 (line in Coconut source)


@_coconut_tco  #997 (line in Coconut source)
def maximumOn(key: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> A:  #997 (line in Coconut source)
    """
    maximumOn :: Ord b => (a -> b) -> Vector a -> a
    -- the element with the greatest key (the first, if several do)
    """  #1001 (line in Coconut source)
    if v:  #1002 (line in Coconut source)
        return max(v, key=key)  #1002 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximumOn")  #1002 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumOn)  #997 (line in Coconut source)


@_coconut_tco  #1005 (line in Coconut source)
def minimumOn(key: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> A:  #1005 (line in Coconut source)
    """
    minimumOn :: Ord b => (a -> b) -> Vector a -> a
    """  #1008 (line in Coconut source)
    if v:  #1009 (line in Coconut source)
        return min(v, key=key)  #1009 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimumOn")  #1009 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumOn)  #1005 (line in Coconut source)


@_coconut_tco  #1012 (line in Coconut source)
def maxIndexBy(cmp: _coconut.typing.Callable[[A, A], Ordering], v: Vector[A]) -> int:  #1012 (line in Coconut source)
    """
    maxIndexBy :: (a -> a -> Ordering) -> Vector a -> Int
    -- the first index of a greatest element
    """  #1016 (line in Coconut source)
    if v:  #1019 (line in Coconut source)
        return reduce(lambda best, i: i if cmp(v[i], v[best]) == gt else best, range(len(v)))  #1018 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maxIndexBy")  #1020 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndexBy)  #1012 (line in Coconut source)


@_coconut_tco  #1024 (line in Coconut source)
def minIndexBy(cmp: _coconut.typing.Callable[[A, A], Ordering], v: Vector[A]) -> int:  #1024 (line in Coconut source)
    """
    minIndexBy :: (a -> a -> Ordering) -> Vector a -> Int
    """  #1027 (line in Coconut source)
    return _coconut_tail_call_of(maxIndexBy)(lambda x, y: cmp(y, x), v)  #1028 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndexBy)  #1024 (line in Coconut source)


@_coconut_tco  #1031 (line in Coconut source)
def ifoldM(func: _coconut.typing.Callable[[B, int, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #1031 (line in Coconut source)
    """
    ifoldM :: Monad m => (a -> Int -> b -> m a) -> a -> Vector b -> m a
    """  #1034 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(lambda acc, ix: func(acc, *ix), init, indexed(v))  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldM)  #1031 (line in Coconut source)


@_coconut_tco  #1038 (line in Coconut source)
def fold1M(func: _coconut.typing.Callable[[A, A], T.Any], v: Vector[A]) -> T.Any:  #1038 (line in Coconut source)
    """
    fold1M :: Monad m => (a -> a -> m a) -> Vector a -> m a
    """  #1041 (line in Coconut source)
    if v:  #1042 (line in Coconut source)
        return _coconut_tail_call_of(_foldM)(func, v[0], v[1:])  #1042 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("fold1M")  #1042 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1M)  #1038 (line in Coconut source)


@_coconut_tco  #1045 (line in Coconut source)
def _void(m: T.Any) -> T.Any:  #1045 (line in Coconut source)
    def _coconut_lambda_4(_) -> Unit:  #1045 (line in Coconut source)
        return ()  #1045 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"Unit": lambda: Unit})  #1045 (line in Coconut source)



    return _coconut_tail_call_of((fmap))(_coconut_lambda_4, m)  #1045 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_void)  #1045 (line in Coconut source)


@_coconut_tco  #1048 (line in Coconut source)
def foldM_(  #1048 (line in Coconut source)
    func: _coconut.typing.Callable[[B, A], T.Any],  #1049 (line in Coconut source)
    init: B,  #1050 (line in Coconut source)
    v: Vector[A]  #1051 (line in Coconut source)
    ) -> T.Any:  #1052 (line in Coconut source)
    return _coconut_tail_call_of((_void))(foldM(func, init, v))  #1052 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #1048 (line in Coconut source)


@_coconut_tco  #1055 (line in Coconut source)
def ifoldM_(  #1055 (line in Coconut source)
    func: _coconut.typing.Callable[[B, int, A], T.Any],  #1056 (line in Coconut source)
    init: B,  #1057 (line in Coconut source)
    v: Vector[A]  #1058 (line in Coconut source)
    ) -> T.Any:  #1059 (line in Coconut source)
    return _coconut_tail_call_of((_void))(ifoldM(func, init, v))  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldM_)  #1055 (line in Coconut source)


@_coconut_tco  #1062 (line in Coconut source)
def fold1M_(func: _coconut.typing.Callable[[A, A], T.Any], v: Vector[A]) -> T.Any:  #1062 (line in Coconut source)
    return _coconut_tail_call_of((_void))(fold1M(func, v))  #1062 (line in Coconut source)


# More scans:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold1M_)  #1062 (line in Coconut source)


prescanl_ = prescanl  #1067 (line in Coconut source)
postscanl_ = postscanl  #1068 (line in Coconut source)
scanl_ = scanl  #1069 (line in Coconut source)
scanl1_ = scanl1  #1070 (line in Coconut source)
iscanl_ = iscanl  #1071 (line in Coconut source)
scanr_ = scanr  #1072 (line in Coconut source)
scanr1_ = scanr1  #1073 (line in Coconut source)


def prescanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #1076 (line in Coconut source)
    """
    prescanr :: (a -> b -> b) -> b -> Vector a -> Vector b
    -- prescanl from the right: scanr without its first element
    """  #1080 (line in Coconut source)
    return scanr(func, init, v)[1:]  #1081 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescanr)  #1076 (line in Coconut source)


def postscanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #1084 (line in Coconut source)
    """
    postscanr :: (a -> b -> b) -> b -> Vector a -> Vector b
    -- scanr without its last element, init
    """  #1088 (line in Coconut source)
    return scanr(func, init, v)[:-1]  #1089 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscanr)  #1084 (line in Coconut source)


@_coconut_tco  #1092 (line in Coconut source)
def iscanr(func: _coconut.typing.Callable[[int, A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #1092 (line in Coconut source)
    """
    iscanr :: (Int -> a -> b -> b) -> b -> Vector a -> Vector b
    """  #1095 (line in Coconut source)
    return _coconut_tail_call_of(scanr)(lambda ix, acc: func(*ix, acc), init, indexed(v))  #1096 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iscanr)  #1092 (line in Coconut source)


prescanr_ = prescanr  #1099 (line in Coconut source)
postscanr_ = postscanr  #1100 (line in Coconut source)
iscanr_ = iscanr  #1101 (line in Coconut source)


# Comparisons:


@_coconut_tco  #1107 (line in Coconut source)
def eqBy(rel: _coconut.typing.Callable[[A, B], bool], v1: Vector[A], v2: Vector[B]) -> bool:  #1107 (line in Coconut source)
    """
    eqBy :: (a -> b -> Bool) -> Vector a -> Vector b -> Bool
    """  #1110 (line in Coconut source)
    if TYPE_CHECKING:  #1111 (line in Coconut source)
        return len(v1) == len(v2) and _builtins.all(starmap(rel, _builtins.zip(v1, v2)))  #1111 (line in Coconut source)
    else:  #1111 (line in Coconut source)
        _coconut_tail_operand_0 = len(v1) == len(v2)  #1111 (line in Coconut source)
        if not _coconut_tail_operand_0:  #1111 (line in Coconut source)
            return _coconut_tail_operand_0  #1111 (line in Coconut source)
        return _coconut_tail_call_of(_builtins.all)(starmap(rel, _builtins.zip(v1, v2)))  #1111 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(eqBy)  #1107 (line in Coconut source)


def cmpBy(cmp: _coconut.typing.Callable[[A, B], Ordering], v1: Vector[A], v2: Vector[B]) -> Ordering:  #1114 (line in Coconut source)
    """
    cmpBy :: (a -> b -> Ordering) -> Vector a -> Vector b -> Ordering
    """  #1117 (line in Coconut source)
    return next(  #1118 (line in Coconut source)
        (o for o in starmap(cmp, _builtins.zip(v1, v2)) if o != eq),  #1119 (line in Coconut source)
        compare(len(v1), len(v2)))  #1120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cmpBy)  #1114 (line in Coconut source)


__all__ = [  #1124 (line in Coconut source)
    "Vector",  #1125 (line in Coconut source)
    "empty",  #1126 (line in Coconut source)
    "singleton",  #1127 (line in Coconut source)
    "replicate",  #1128 (line in Coconut source)
    "generate",  #1129 (line in Coconut source)
    "iterateN",  #1130 (line in Coconut source)
    "unfoldr",  #1131 (line in Coconut source)
    "unfoldrN",  #1132 (line in Coconut source)
    "unfoldrExactN",  #1133 (line in Coconut source)
    "constructN",  #1134 (line in Coconut source)
    "enumFromN",  #1135 (line in Coconut source)
    "enumFromStepN",  #1136 (line in Coconut source)
    "enumFromTo",  #1137 (line in Coconut source)
    "enumFromThenTo",  #1138 (line in Coconut source)
    "fromList",  #1139 (line in Coconut source)
    "fromListN",  #1140 (line in Coconut source)
    "toList",  #1141 (line in Coconut source)
    "cons",  #1142 (line in Coconut source)
    "snoc",  #1143 (line in Coconut source)
    "append",  #1144 (line in Coconut source)
    "concat",  #1145 (line in Coconut source)
    "force",  #1146 (line in Coconut source)
    "length",  #1147 (line in Coconut source)
    "null",  #1148 (line in Coconut source)
    "index",  #1149 (line in Coconut source)
    "unsafeIndex",  #1150 (line in Coconut source)
    "indexMaybe",  #1151 (line in Coconut source)
    "head",  #1152 (line in Coconut source)
    "last",  #1153 (line in Coconut source)
    "slice",  #1154 (line in Coconut source)
    "init",  #1155 (line in Coconut source)
    "tail",  #1156 (line in Coconut source)
    "take",  #1157 (line in Coconut source)
    "drop",  #1158 (line in Coconut source)
    "splitAt",  #1159 (line in Coconut source)
    "uncons",  #1160 (line in Coconut source)
    "unsnoc",  #1161 (line in Coconut source)
    "update",  #1162 (line in Coconut source)
    "accum",  #1163 (line in Coconut source)
    "accumulate",  #1164 (line in Coconut source)
    "reverse",  #1165 (line in Coconut source)
    "backpermute",  #1166 (line in Coconut source)
    "modify",  #1167 (line in Coconut source)
    "create",  #1168 (line in Coconut source)
    "thaw",  #1169 (line in Coconut source)
    "freeze",  #1170 (line in Coconut source)
    "map",  #1171 (line in Coconut source)
    "imap",  #1172 (line in Coconut source)
    "concatMap",  #1173 (line in Coconut source)
    "indexed",  #1174 (line in Coconut source)
    "mapM",  #1175 (line in Coconut source)
    "imapM",  #1176 (line in Coconut source)
    "forM",  #1177 (line in Coconut source)
    "mapM_",  #1178 (line in Coconut source)
    "forM_",  #1179 (line in Coconut source)
    "zipWith",  #1180 (line in Coconut source)
    "zipWith3",  #1181 (line in Coconut source)
    "izipWith",  #1182 (line in Coconut source)
    "zip",  #1183 (line in Coconut source)
    "zip3",  #1184 (line in Coconut source)
    "unzip",  #1185 (line in Coconut source)
    "unzip3",  #1186 (line in Coconut source)
    "filter",  #1187 (line in Coconut source)
    "ifilter",  #1188 (line in Coconut source)
    "mapMaybe",  #1189 (line in Coconut source)
    "imapMaybe",  #1190 (line in Coconut source)
    "catMaybes",  #1191 (line in Coconut source)
    "takeWhile",  #1192 (line in Coconut source)
    "dropWhile",  #1193 (line in Coconut source)
    "uniq",  #1194 (line in Coconut source)
    "partition",  #1195 (line in Coconut source)
    "span",  #1196 (line in Coconut source)
    "break_",  #1197 (line in Coconut source)
    "elem",  #1198 (line in Coconut source)
    "notElem",  #1199 (line in Coconut source)
    "find",  #1200 (line in Coconut source)
    "findIndex",  #1201 (line in Coconut source)
    "findIndices",  #1202 (line in Coconut source)
    "elemIndex",  #1203 (line in Coconut source)
    "elemIndices",  #1204 (line in Coconut source)
    "foldl",  #1205 (line in Coconut source)
    "foldl_",  #1206 (line in Coconut source)
    "foldl1",  #1207 (line in Coconut source)
    "foldl1_",  #1208 (line in Coconut source)
    "foldr",  #1209 (line in Coconut source)
    "foldr_",  #1210 (line in Coconut source)
    "foldr1",  #1211 (line in Coconut source)
    "ifoldl",  #1212 (line in Coconut source)
    "ifoldl_",  #1213 (line in Coconut source)
    "ifoldr",  #1214 (line in Coconut source)
    "all",  #1215 (line in Coconut source)
    "any",  #1216 (line in Coconut source)
    "and_",  #1217 (line in Coconut source)
    "or_",  #1218 (line in Coconut source)
    "sum",  #1219 (line in Coconut source)
    "product",  #1220 (line in Coconut source)
    "maximum",  #1221 (line in Coconut source)
    "minimum",  #1222 (line in Coconut source)
    "maximumBy",  #1223 (line in Coconut source)
    "minimumBy",  #1224 (line in Coconut source)
    "maxIndex",  #1225 (line in Coconut source)
    "minIndex",  #1226 (line in Coconut source)
    "foldM",  #1227 (line in Coconut source)
    "prescanl",  #1228 (line in Coconut source)
    "postscanl",  #1229 (line in Coconut source)
    "scanl",  #1230 (line in Coconut source)
    "scanl1",  #1231 (line in Coconut source)
    "iscanl",  #1232 (line in Coconut source)
    "scanr",  #1233 (line in Coconut source)
    "scanr1",  #1234 (line in Coconut source)
    "convert",  #1235 (line in Coconut source)
    "unsafeHead",  #1236 (line in Coconut source)
    "unsafeLast",  #1237 (line in Coconut source)
    "unsafeInit",  #1238 (line in Coconut source)
    "unsafeTail",  #1239 (line in Coconut source)
    "unsafeTake",  #1240 (line in Coconut source)
    "unsafeDrop",  #1241 (line in Coconut source)
    "unsafeSlice",  #1242 (line in Coconut source)
    "unsafeUpd",  #1243 (line in Coconut source)
    "unsafeUpdate",  #1244 (line in Coconut source)
    "unsafeAccum",  #1245 (line in Coconut source)
    "unsafeBackpermute",  #1246 (line in Coconut source)
    "unsafeFreeze",  #1247 (line in Coconut source)
    "unsafeThaw",  #1248 (line in Coconut source)
    "indexM",  #1249 (line in Coconut source)
    "headM",  #1250 (line in Coconut source)
    "lastM",  #1251 (line in Coconut source)
    "unsafeIndexM",  #1252 (line in Coconut source)
    "unsafeHeadM",  #1253 (line in Coconut source)
    "unsafeLastM",  #1254 (line in Coconut source)
    "replicateM",  #1255 (line in Coconut source)
    "generateM",  #1256 (line in Coconut source)
    "iterateNM",  #1257 (line in Coconut source)
    "createT",  #1258 (line in Coconut source)
    "unfoldrM",  #1259 (line in Coconut source)
    "unfoldrNM",  #1260 (line in Coconut source)
    "unfoldrExactNM",  #1261 (line in Coconut source)
    "constructrN",  #1262 (line in Coconut source)
    "update_",  #1263 (line in Coconut source)
    "accumulate_",  #1264 (line in Coconut source)
    "unsafeUpdate_",  #1265 (line in Coconut source)
    "unsafeAccumulate",  #1266 (line in Coconut source)
    "unsafeAccumulate_",  #1267 (line in Coconut source)
    "imapM_",  #1268 (line in Coconut source)
    "iforM",  #1269 (line in Coconut source)
    "iforM_",  #1270 (line in Coconut source)
    "zipWith4",  #1271 (line in Coconut source)
    "zipWith5",  #1272 (line in Coconut source)
    "zipWith6",  #1273 (line in Coconut source)
    "izipWith3",  #1274 (line in Coconut source)
    "izipWith4",  #1275 (line in Coconut source)
    "izipWith5",  #1276 (line in Coconut source)
    "izipWith6",  #1277 (line in Coconut source)
    "zip4",  #1278 (line in Coconut source)
    "zip5",  #1279 (line in Coconut source)
    "zip6",  #1280 (line in Coconut source)
    "unzip4",  #1281 (line in Coconut source)
    "unzip5",  #1282 (line in Coconut source)
    "unzip6",  #1283 (line in Coconut source)
    "zipWithM",  #1284 (line in Coconut source)
    "izipWithM",  #1285 (line in Coconut source)
    "zipWithM_",  #1286 (line in Coconut source)
    "izipWithM_",  #1287 (line in Coconut source)
    "filterM",  #1288 (line in Coconut source)
    "mapMaybeM",  #1289 (line in Coconut source)
    "imapMaybeM",  #1290 (line in Coconut source)
    "unstablePartition",  #1291 (line in Coconut source)
    "partitionWith",  #1292 (line in Coconut source)
    "spanR",  #1293 (line in Coconut source)
    "breakR",  #1294 (line in Coconut source)
    "groupBy",  #1295 (line in Coconut source)
    "group",  #1296 (line in Coconut source)
    "findIndexR",  #1297 (line in Coconut source)
    "foldr1_",  #1298 (line in Coconut source)
    "ifoldr_",  #1299 (line in Coconut source)
    "foldMap",  #1300 (line in Coconut source)
    "foldMap_",  #1301 (line in Coconut source)
    "maximumOn",  #1302 (line in Coconut source)
    "minimumOn",  #1303 (line in Coconut source)
    "minIndexBy",  #1304 (line in Coconut source)
    "maxIndexBy",  #1305 (line in Coconut source)
    "ifoldM",  #1306 (line in Coconut source)
    "fold1M",  #1307 (line in Coconut source)
    "foldM_",  #1308 (line in Coconut source)
    "ifoldM_",  #1309 (line in Coconut source)
    "fold1M_",  #1310 (line in Coconut source)
    "sequence",  #1311 (line in Coconut source)
    "sequence_",  #1312 (line in Coconut source)
    "prescanl_",  #1313 (line in Coconut source)
    "postscanl_",  #1314 (line in Coconut source)
    "scanl_",  #1315 (line in Coconut source)
    "scanl1_",  #1316 (line in Coconut source)
    "iscanl_",  #1317 (line in Coconut source)
    "prescanr",  #1318 (line in Coconut source)
    "prescanr_",  #1319 (line in Coconut source)
    "postscanr",  #1320 (line in Coconut source)
    "postscanr_",  #1321 (line in Coconut source)
    "scanr_",  #1322 (line in Coconut source)
    "scanr1_",  #1323 (line in Coconut source)
    "iscanr",  #1324 (line in Coconut source)
    "iscanr_",  #1325 (line in Coconut source)
    "eqBy",  #1326 (line in Coconut source)
    "cmpBy"]  #1327 (line in Coconut source)
