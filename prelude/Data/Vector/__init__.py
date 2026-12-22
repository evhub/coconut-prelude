#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x706bcec6

# Compiled with Coconut version 3.4.0-post_dev11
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
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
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



import builtins as _builtins  #18 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    import typing as T  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    try:  #19 (line in Coconut source)
        T = _coconut.typing  #19 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #19 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #19 (line in Coconut source)

from prelude.base.types import Maybe  #21 (line in Coconut source)
from prelude.base.types import Just  #21 (line in Coconut source)
from prelude.base.types import nothing  #21 (line in Coconut source)
from prelude.base.types import gt  #21 (line in Coconut source)
from prelude.base.foldable import traverse  #22 (line in Coconut source)
from prelude.base.foldable import mapM_ as _mapM_  #22 (line in Coconut source)
from prelude.Control.Monad import foldM as _foldM  #23 (line in Coconut source)
from prelude.base.classes import bind  #24 (line in Coconut source)
from prelude.Control.Monad.ST import runST  #25 (line in Coconut source)
from prelude.Data.Vector.Mutable import thaw  #26 (line in Coconut source)
from prelude.Data.Vector.Mutable import freeze  #26 (line in Coconut source)
from prelude.Data.Vector.Mutable import MVector  #26 (line in Coconut source)


A = T.TypeVar("A")  #29 (line in Coconut source)
B = T.TypeVar("B")  #30 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #32 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    Vector: _coconut.typing.TypeAlias = 'T.Tuple[_coconut_typevar_A_0, ...]'  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    Vector = _coconut_type_alias('Vector', 'T.Tuple[_coconut_typevar_A_0, ...]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #32 (line in Coconut source)



# Construction:

#: empty :: Vector a
empty: Vector[T.Any] = ()  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


def singleton(x: A) -> Vector[A]:  #41 (line in Coconut source)
    return (x,)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #41 (line in Coconut source)


def replicate(n: int, x: A) -> Vector[A]:  #44 (line in Coconut source)
    return (x,) * max(0, n)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicate)  #44 (line in Coconut source)


def generate(n: int, func: _coconut.typing.Callable[[int], A]) -> Vector[A]:  #47 (line in Coconut source)
    """
    generate :: Int -> (Int -> a) -> Vector a
    """  #50 (line in Coconut source)
    return ((tuple)((_builtins.map)(func, range(n))))  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #47 (line in Coconut source)


def iterateN(n: int, func: _coconut.typing.Callable[[A], A], x: A) -> Vector[A]:  #58 (line in Coconut source)
    """
    iterateN :: Int -> (a -> a) -> a -> Vector a
    -- x, func(x), func(func(x)), ... (n of them)
    """  #62 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(iterate(func, x), _coconut.slice(None, max(0, n))))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iterateN)  #58 (line in Coconut source)


def unfoldr(func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Vector[A]:  #66 (line in Coconut source)
    """
    unfoldr :: (b -> Maybe (a, b)) -> b -> Vector a
    """  #69 (line in Coconut source)
    return (tuple)(unfold(lambda b: (_from_maybe)(func(b)), seed))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldr)  #66 (line in Coconut source)


def unfoldrN(n: int, func: _coconut.typing.Callable[[B], Maybe[(_coconut.typing.Tuple[A, B])]], seed: B) -> Vector[A]:  #73 (line in Coconut source)
    """
    unfoldrN :: Int -> (b -> Maybe (a, b)) -> b -> Vector a
    -- at most n elements
    """  #77 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(unfold(lambda b: (_from_maybe)(func(b)), seed), _coconut.slice(None, max(0, n))))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrN)  #73 (line in Coconut source)


def _from_maybe(m: Maybe[T.Any]) -> T.Any:  #81 (line in Coconut source)
    return m.x if (isinstance)(m, Just) else None  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_maybe)  #81 (line in Coconut source)


def unfoldrExactN(n: int, func: _coconut.typing.Callable[[B], (_coconut.typing.Tuple[A, B])], seed: B) -> Vector[A]:  #84 (line in Coconut source)
    """
    unfoldrExactN :: Int -> (b -> (a, b)) -> b -> Vector a
    """  #87 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(unfold(func, seed), _coconut.slice(None, max(0, n))))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unfoldrExactN)  #84 (line in Coconut source)


def constructN(n: int, func: _coconut.typing.Callable[[Vector[A]], A]) -> Vector[A]:  #91 (line in Coconut source)
    """
    constructN :: Int -> (Vector a -> a) -> Vector a
    -- each element computed from the ones before it
    """  #95 (line in Coconut source)
    def _coconut_lambda_0(v: Vector[A]):  #96 (line in Coconut source)
        return v + (func(v),)  #96 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, {"Vector": lambda: Vector, "A": lambda: A})  #96 (line in Coconut source)



    return _coconut_iter_getitem(iterate((_coconut_lambda_0), ()), max(0, n))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(constructN)  #91 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def enumFromN(x: T.Any, n: int) -> Vector[T.Any]:  #99 (line in Coconut source)
    """
    enumFromN :: Num a => a -> Int -> Vector a
    -- x, x + 1, ... (n of them)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(enumFromStepN)(x, 1, n)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromN)  #99 (line in Coconut source)


def enumFromStepN(x: T.Any, step: T.Any, n: int) -> Vector[T.Any]:  #107 (line in Coconut source)
    """
    enumFromStepN :: Num a => a -> a -> Int -> Vector a
    """  #110 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(iterate((_coconut_complex_partial(_coconut.operator.add, {1: step}, 2, ())), x), _coconut.slice(None, max(0, n))))  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromStepN)  #107 (line in Coconut source)


def enumFromTo(x: int, y: int) -> Vector[int]:  #114 (line in Coconut source)
    return (tuple)(range(x, y + 1))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enumFromTo)  #114 (line in Coconut source)


if TYPE_CHECKING:  #117 (line in Coconut source)
    def enumFromThenTo(x: int, x2: int, y: int) -> Vector[int]:  #117 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #117 (line in Coconut source)
else:  #117 (line in Coconut source)
    @_coconut_match_params('0 x, x2, y', {"x": 'int', "x2": 'int', "y": 'int', "return": 'Vector[int]'})  #117 (line in Coconut source)
    def enumFromThenTo(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #117 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #117 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #117 (line in Coconut source)
        if TYPE_CHECKING:  #117 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #117 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #117 (line in Coconut source)
        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_match_set_name_x2 = _coconut_sentinel  #119 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #119 (line in Coconut source)
            if TYPE_CHECKING:  #119 (line in Coconut source)
                x = _coconut_sentinel  #119 (line in Coconut source)
                x2 = _coconut_sentinel  #119 (line in Coconut source)
                y = _coconut_sentinel  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("x2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #119 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("x2")  #119 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #119 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0  #119 (line in Coconut source)
                _coconut_match_set_name_x2 = _coconut_match_temp_1  #119 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_2  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #119 (line in Coconut source)
                    x = _coconut_match_set_name_x  #119 (line in Coconut source)
                if _coconut_match_set_name_x2 is not _coconut_sentinel:  #119 (line in Coconut source)
                    x2 = _coconut_match_set_name_x2  #119 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #119 (line in Coconut source)
                    y = _coconut_match_set_name_y  #119 (line in Coconut source)
            if _coconut_match_check_0 and not (x2 != x):  #119 (line in Coconut source)
                _coconut_match_check_0 = False  #119 (line in Coconut source)

            if _coconut_match_check_0:  #119 (line in Coconut source)

                    if TYPE_CHECKING:  #119 (line in Coconut source)
                        assert x2 != x  #119 (line in Coconut source)
                    return (tuple)(range(x, y + (1 if x2 > x else -1), x2 - x))  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #120 (line in Coconut source)
            _coconut_match_set_name_y = _coconut_sentinel  #120 (line in Coconut source)
            if TYPE_CHECKING:  #120 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #120 (line in Coconut source)
                x = _coconut_sentinel  #120 (line in Coconut source)
                y = _coconut_sentinel  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("x" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("y" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_args[0]  #120 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("y")  #120 (line in Coconut source)
                _coconut_match_set_name_y = _coconut_match_temp_3  #120 (line in Coconut source)
                if not _coconut_match_kwargs:  #120 (line in Coconut source)
                    _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #120 (line in Coconut source)
                    x = _coconut_match_set_name_x  #120 (line in Coconut source)
                if _coconut_match_set_name_y is not _coconut_sentinel:  #120 (line in Coconut source)
                    y = _coconut_match_set_name_y  #120 (line in Coconut source)
            if _coconut_match_check_0 and not (y < x):  #120 (line in Coconut source)
                _coconut_match_check_0 = False  #120 (line in Coconut source)

            if _coconut_match_check_0:  #120 (line in Coconut source)

                    if TYPE_CHECKING:  #120 (line in Coconut source)
                        assert y < x  #120 (line in Coconut source)
                    return ()  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #121 (line in Coconut source)
            if TYPE_CHECKING:  #121 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #121 (line in Coconut source)
            if _coconut_match_args_len == 3:  #121 (line in Coconut source)
                if not _coconut_match_kwargs:  #121 (line in Coconut source)
                    _coconut_match_check_0 = True  #121 (line in Coconut source)

            if _coconut_match_check_0:  #121 (line in Coconut source)

                    raise ValueError("enumFromThenTo: infinite vector")  #122 (line in Coconut source)



        if _coconut_match_check_0 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def enumFromThenTo:', _coconut_match_args)  #117 (line in Coconut source)




def fromList(xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #125 (line in Coconut source)
    return tuple(xs)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #125 (line in Coconut source)


def fromListN(n: int, xs: _coconut.typing.Iterable[A]) -> Vector[A]:  #128 (line in Coconut source)
    return (tuple)(_coconut_iter_getitem(xs, _coconut.slice(None, max(0, n))))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListN)  #128 (line in Coconut source)


def toList(v: Vector[A]) -> T.List[A]:  #131 (line in Coconut source)
    return list(v)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #131 (line in Coconut source)


def cons(x: A, v: Vector[A]) -> Vector[A]:  #134 (line in Coconut source)
    return (x,) + tuple(v)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #134 (line in Coconut source)


def snoc(v: Vector[A], x: A) -> Vector[A]:  #137 (line in Coconut source)
    return tuple(v) + (x,)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #137 (line in Coconut source)


def append(v1: Vector[A], v2: Vector[A]) -> Vector[A]:  #140 (line in Coconut source)
    """
    (++) :: Vector a -> Vector a -> Vector a
    """  #143 (line in Coconut source)
    return tuple(v1) + tuple(v2)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #140 (line in Coconut source)


def concat(vs: _coconut.typing.Iterable[Vector[A]]) -> Vector[A]:  #147 (line in Coconut source)
    return ((tuple)((flatten)(vs)))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #147 (line in Coconut source)


def force(v: Vector[A]) -> Vector[A]:  #154 (line in Coconut source)
    return tuple(v)  #154 (line in Coconut source)


# Accessors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(force)  #154 (line in Coconut source)


def length(v: Vector[T.Any]) -> int:  #160 (line in Coconut source)
    return len(v)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #160 (line in Coconut source)


def null(v: Vector[T.Any]) -> bool:  #163 (line in Coconut source)
    return not v  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #163 (line in Coconut source)


def index(v: Vector[A], i: int) -> A:  #166 (line in Coconut source)
    """
    (!) :: Vector a -> Int -> a
    """  #169 (line in Coconut source)
    if not 0 <= i < len(v):  #170 (line in Coconut source)
        raise IndexError("index out of bounds {_coconut_format_0}".format(_coconut_format_0=((i, len(v)))))  #171 (line in Coconut source)
    return v[i]  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #166 (line in Coconut source)


unsafeIndex = index  #175 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def indexMaybe(v: Vector[A], i: int) -> Maybe[A]:  #178 (line in Coconut source)
    """
    (!?) :: Vector a -> Int -> Maybe a
    """  #181 (line in Coconut source)
    if 0 <= i < len(v):  #182 (line in Coconut source)
        return _coconut_tail_call_of(Just)(v[i])  #182 (line in Coconut source)
    return nothing  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMaybe)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def head(v: Vector[A]) -> A:  #185 (line in Coconut source)
    return _coconut_tail_call_of(index)(v, 0)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(head)  #185 (line in Coconut source)


@_coconut_tco  #188 (line in Coconut source)
def last(v: Vector[A]) -> A:  #188 (line in Coconut source)
    return _coconut_tail_call_of(index)(v, len(v) - 1)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(last)  #188 (line in Coconut source)


def slice(i: int, n: int, v: Vector[A]) -> Vector[A]:  #191 (line in Coconut source)
    """
    slice :: Int -> Int -> Vector a -> Vector a
    -- the n elements starting at index i
    """  #195 (line in Coconut source)
    if i < 0 or n < 0 or i + n > len(v):  #196 (line in Coconut source)
        raise IndexError("slice: invalid slice {_coconut_format_0}".format(_coconut_format_0=((i, n, len(v)))))  #197 (line in Coconut source)
    return tuple(v[i:i + n])  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #191 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def init(v: Vector[A]) -> Vector[A]:  #201 (line in Coconut source)
    if v:  #201 (line in Coconut source)
        return _coconut_tail_call_of(slice)(0, len(v) - 1, v)  #201 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("init")  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #201 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def tail(v: Vector[A]) -> Vector[A]:  #204 (line in Coconut source)
    if v:  #204 (line in Coconut source)
        return _coconut_tail_call_of(slice)(1, len(v) - 1, v)  #204 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("tail")  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #204 (line in Coconut source)


def _empty_error(name: str) -> T.NoReturn:  #207 (line in Coconut source)
    raise IndexError("{_coconut_format_0}: empty vector".format(_coconut_format_0=(name)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty_error)  #207 (line in Coconut source)


def take(n: int, v: Vector[A]) -> Vector[A]:  #211 (line in Coconut source)
    return tuple(v[:max(0, n)])  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #211 (line in Coconut source)


def drop(n: int, v: Vector[A]) -> Vector[A]:  #214 (line in Coconut source)
    return tuple(v[max(0, n):])  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #214 (line in Coconut source)


def splitAt(n: int, v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #217 (line in Coconut source)
    return (take(n, v), drop(n, v))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #217 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def uncons(v: Vector[A]) -> Maybe[(_coconut.typing.Tuple[A, Vector[A]])]:  #220 (line in Coconut source)
    if v:  #220 (line in Coconut source)
        return _coconut_tail_call_of(Just)((v[0], tuple(v[1:])))  #220 (line in Coconut source)
    return nothing  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons)  #220 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def unsnoc(v: Vector[A]) -> Maybe[(_coconut.typing.Tuple[Vector[A], A])]:  #223 (line in Coconut source)
    if v:  #223 (line in Coconut source)
        return _coconut_tail_call_of(Just)((tuple(v[:-1]), v[-1]))  #223 (line in Coconut source)
    return nothing  #223 (line in Coconut source)


# Updates:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc)  #223 (line in Coconut source)


def update(v: Vector[A], updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, A])]) -> Vector[A]:  #229 (line in Coconut source)
    """
    (//) :: Vector a -> [(Int, a)] -> Vector a
    -- v with the elements at the given indices replaced (later ones win)
    """  #233 (line in Coconut source)
    _coconut_where_new_0 = dict(_checked(len(v), updates))  #235 (line in Coconut source)


    return tuple((_coconut_where_new_0.get(i, x) for i, x in enumerate(v)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #229 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def _checked(n: int, updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, T.Any])]) -> T.Iterator[(_coconut.typing.Tuple[int, T.Any])]:  #238 (line in Coconut source)
    return _coconut_tail_call_of((_builtins.map))(_coconut_partial(_check_index, n), updates)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #238 (line in Coconut source)


def _check_index(n: int, update: (_coconut.typing.Tuple[int, T.Any])) -> (_coconut.typing.Tuple[int, T.Any]):  #242 (line in Coconut source)
    if not 0 <= update[0] < n:  #243 (line in Coconut source)
        raise IndexError("index out of bounds {_coconut_format_0}".format(_coconut_format_0=((update[0], n))))  #244 (line in Coconut source)
    return update  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_index)  #242 (line in Coconut source)


def accum(func: _coconut.typing.Callable[[A, B], A], v: Vector[A], updates: _coconut.typing.Iterable[(_coconut.typing.Tuple[int, B])]) -> Vector[A]:  #248 (line in Coconut source)
    """
    accum :: (a -> b -> a) -> Vector a -> [(Int, b)] -> Vector a
    -- each element combined with the values given for its index, in order
    """  #252 (line in Coconut source)
    _coconut_where_by_index_0 = (collectby)(_coconut.operator.itemgetter((0)), _checked(len(v), updates), value_func=_coconut.operator.itemgetter((1)))  #254 (line in Coconut source)


    return tuple((reduce(func, _coconut_where_by_index_0.get(i, ()), x) for i, x in enumerate(v)))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(accum)  #248 (line in Coconut source)


accumulate = accum  #257 (line in Coconut source)


def reverse(v: Vector[A]) -> Vector[A]:  #260 (line in Coconut source)
    return tuple(v[::-1])  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reverse)  #260 (line in Coconut source)


def backpermute(v: Vector[A], indices: _coconut.typing.Iterable[int]) -> Vector[A]:  #263 (line in Coconut source)
    """
    backpermute :: Vector a -> Vector Int -> Vector a
    -- the elements of v at the indices, in order
    """  #267 (line in Coconut source)
    return ((tuple)((_builtins.map)(_coconut_partial(index, v), indices)))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(backpermute)  #263 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def modify(action: _coconut.typing.Callable[[MVector], T.Any], v: Vector[A]) -> Vector[A]:  #275 (line in Coconut source)
    """
    modify :: (forall s. MVector s a -> ST s ()) -> Vector a -> Vector a
    -- runs action on a mutable copy of v
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(thaw(v), (lambda mv: (bind)(action(mv), (lambda _: freeze(mv))))))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #275 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def create(st: T.Any) -> Vector[T.Any]:  #283 (line in Coconut source)
    """
    create :: (forall s. ST s (MVector s a)) -> Vector a
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(runST)((bind)(st, freeze))  #287 (line in Coconut source)


# Elementwise operations:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #283 (line in Coconut source)


def map(func: _coconut.typing.Callable[[A], B], v: Vector[A]) -> Vector[B]:  #293 (line in Coconut source)
    return ((tuple)((_builtins.map)(func, v)))  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #293 (line in Coconut source)


def imap(func: _coconut.typing.Callable[[int, A], B], v: Vector[A]) -> Vector[B]:  #300 (line in Coconut source)
    """
    imap :: (Int -> a -> b) -> Vector a -> Vector b
    """  #303 (line in Coconut source)
    return ((tuple)((starmap)(func, (enumerate)(v))))  #304 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imap)  #300 (line in Coconut source)


def concatMap(func: _coconut.typing.Callable[[A], Vector[B]], v: Vector[A]) -> Vector[B]:  #312 (line in Coconut source)
    return ((tuple)((flatten)((_builtins.map)(func, v))))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #312 (line in Coconut source)


def indexed(v: Vector[A]) -> Vector[(_coconut.typing.Tuple[int, A])]:  #320 (line in Coconut source)
    return ((tuple)((enumerate)(v)))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexed)  #320 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def mapM(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #327 (line in Coconut source)
    """
    mapM :: Monad m => (a -> m b) -> Vector a -> m (Vector b)
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, tuple(v))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def imapM(func: _coconut.typing.Callable[[int, A], T.Any], v: Vector[A]) -> T.Any:  #334 (line in Coconut source)
    if TYPE_CHECKING:  #334 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #334 (line in Coconut source)
    else:  #334 (line in Coconut source)
        @_coconut_tco  #334 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #334 (line in Coconut source)
        def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
            _coconut_match_check_1 = False  #334 (line in Coconut source)
            _coconut_match_temp_4 = False  #334 (line in Coconut source)
            _coconut_match_set_name_i = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #334 (line in Coconut source)
            if TYPE_CHECKING:  #334 (line in Coconut source)
                i = _coconut_sentinel  #334 (line in Coconut source)
                x = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #334 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #334 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #334 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
            if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #334 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_5, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_5, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_5) == 2):  #334 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.isinstance(_coconut_match_temp_5, _coconut.str_like_types)  #334 (line in Coconut source)
                    _coconut_match_set_name_i = _coconut_match_temp_5[0]  #334 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_5[1]  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_1 = True  #334 (line in Coconut source)
            if _coconut_match_check_1:  #334 (line in Coconut source)
                if _coconut_match_set_name_i is not _coconut_sentinel:  #334 (line in Coconut source)
                    i = _coconut_match_set_name_i  #334 (line in Coconut source)
                if _coconut_match_set_name_x is not _coconut_sentinel:  #334 (line in Coconut source)
                    x = _coconut_match_set_name_x  #334 (line in Coconut source)
            if _coconut_match_check_1 and (_coconut_match_temp_4):  #334 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def imapM(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = traverse((def ((i, x)) => func(i, x)), indexed(v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #334 (line in Coconut source)
            if _coconut_match_check_1 is False:  #334 (line in Coconut source)
                raise _coconut_FunctionMatchError('def imapM(func: (int, A) -> T.Any, v: Vector[A]) -> T.Any = traverse((def ((i, x)) => func(i, x)), indexed(v))', _coconut_match_args)  #334 (line in Coconut source)
            return _coconut_tail_call_of(func)(i, x)  #334 (line in Coconut source)

    return _coconut_tail_call_of(traverse)((((lambda _coconut_lambda_arg_0: ([(func(i, x)) for [i, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), indexed(v))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapM)  #334 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def forM(v: Vector[A], func: _coconut.typing.Callable[[A], T.Any]) -> T.Any:  #337 (line in Coconut source)
    return _coconut_tail_call_of(mapM)(func, v)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #337 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def mapM_(func: _coconut.typing.Callable[[A], T.Any], v: Vector[A]) -> T.Any:  #340 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, v)  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #340 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def forM_(v: Vector[A], func: _coconut.typing.Callable[[A], T.Any]) -> T.Any:  #343 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, v)  #343 (line in Coconut source)


# Zipping:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #343 (line in Coconut source)


def zipWith(func: _coconut.typing.Callable[[A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> Vector[T.Any]:  #349 (line in Coconut source)
    return (tuple)(_builtins.map(func, v1, v2))  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #349 (line in Coconut source)


def zipWith3(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], v1: Vector[T.Any], v2: Vector[T.Any], v3: Vector[T.Any]) -> Vector[T.Any]:  #354 (line in Coconut source)
    return (tuple)(_builtins.map(func, v1, v2, v3))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #354 (line in Coconut source)


def izipWith(func: _coconut.typing.Callable[[int, A, B], T.Any], v1: Vector[A], v2: Vector[B]) -> Vector[T.Any]:  #360 (line in Coconut source)
    return (tuple)(_builtins.map(func, count(), v1, v2))  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith)  #360 (line in Coconut source)


def zip(v1: Vector[A], v2: Vector[B]) -> Vector[(_coconut.typing.Tuple[A, B])]:  #364 (line in Coconut source)
    return (tuple)(_builtins.zip(v1, v2))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #364 (line in Coconut source)


def zip3(v1: Vector[T.Any], v2: Vector[T.Any], v3: Vector[T.Any]) -> Vector[T.Any]:  #367 (line in Coconut source)
    return (tuple)(_builtins.zip(v1, v2, v3))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #367 (line in Coconut source)


def unzip(v: Vector[(_coconut.typing.Tuple[A, B])]) -> (_coconut.typing.Tuple[Vector[A], Vector[B]]):  #370 (line in Coconut source)
    return (tuple((p[0] for p in v)), tuple((p[1] for p in v)))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #370 (line in Coconut source)


def unzip3(v: Vector[T.Any]) -> (_coconut.typing.Tuple[Vector[T.Any], Vector[T.Any], Vector[T.Any]]):  #374 (line in Coconut source)
    return (tuple((p[0] for p in v)), tuple((p[1] for p in v)), tuple((p[2] for p in v)))  #375 (line in Coconut source)


# Filtering:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #374 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #381 (line in Coconut source)
    return ((tuple)((_builtins.filter)(pred, v)))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #381 (line in Coconut source)


def ifilter(pred: _coconut.typing.Callable[[int, A], bool], v: Vector[A]) -> Vector[A]:  #388 (line in Coconut source)
    return tuple((x for i, x in enumerate(v) if pred(i, x)))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifilter)  #388 (line in Coconut source)


def mapMaybe(func: _coconut.typing.Callable[[A], Maybe[B]], v: Vector[A]) -> Vector[B]:  #391 (line in Coconut source)
    return tuple((m.x for m in _builtins.map(func, v) if (isinstance)(m, Just)))  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #391 (line in Coconut source)


def imapMaybe(func: _coconut.typing.Callable[[int, A], Maybe[B]], v: Vector[A]) -> Vector[B]:  #395 (line in Coconut source)
    return tuple((m.x for m in starmap(func, enumerate(v)) if (isinstance)(m, Just)))  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapMaybe)  #395 (line in Coconut source)


def catMaybes(v: Vector[Maybe[A]]) -> Vector[A]:  #399 (line in Coconut source)
    return tuple((m.x for m in v if (isinstance)(m, Just)))  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(catMaybes)  #399 (line in Coconut source)


def takeWhile(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #402 (line in Coconut source)
    return ((tuple)((takewhile)(pred, v)))  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #402 (line in Coconut source)


def dropWhile(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[A]:  #409 (line in Coconut source)
    return ((tuple)((dropwhile)(pred, v)))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #409 (line in Coconut source)


def uniq(v: Vector[A]) -> Vector[A]:  #416 (line in Coconut source)
    """
    uniq :: Eq a => Vector a -> Vector a
    -- v without adjacent duplicates
    """  #420 (line in Coconut source)
    return tuple((x for i, x in enumerate(v) if i == 0 or x != v[i - 1]))  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uniq)  #416 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #424 (line in Coconut source)
    return (tuple((x for x in v if pred(x))), tuple((x for x in v if not pred(x))))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #424 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def span(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #428 (line in Coconut source)
    return _coconut_tail_call_of(splitAt)(len(takeWhile(pred, v)), v)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(span)  #428 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def break_(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> (_coconut.typing.Tuple[Vector[A], Vector[A]]):  #431 (line in Coconut source)
    return _coconut_tail_call_of(span)(_coconut_base_compose(pred, ((_coconut.operator.not_), 0, False)), v)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(break_)  #431 (line in Coconut source)


def elem(x: A, v: Vector[A]) -> bool:  #434 (line in Coconut source)
    return x in v  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #434 (line in Coconut source)


def notElem(x: A, v: Vector[A]) -> bool:  #437 (line in Coconut source)
    return x not in v  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #437 (line in Coconut source)


def find(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[A]:  #440 (line in Coconut source)
    return next((Just(x) for x in v if pred(x)), nothing)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #440 (line in Coconut source)


def findIndex(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Maybe[int]:  #443 (line in Coconut source)
    return next((Just(i) for i, x in enumerate(v) if pred(x)), nothing)  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #443 (line in Coconut source)


def findIndices(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> Vector[int]:  #448 (line in Coconut source)
    return tuple((i for i, x in enumerate(v) if pred(x)))  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndices)  #448 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def elemIndex(x: A, v: Vector[A]) -> Maybe[int]:  #451 (line in Coconut source)
    return _coconut_tail_call_of(findIndex)(_coconut_partial((_coconut.operator.eq), x), v)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndex)  #451 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def elemIndices(x: A, v: Vector[A]) -> Vector[int]:  #454 (line in Coconut source)
    return _coconut_tail_call_of(findIndices)(_coconut_partial((_coconut.operator.eq), x), v)  #454 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndices)  #454 (line in Coconut source)


def foldl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> B:  #460 (line in Coconut source)
    return reduce(func, v, init)  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #460 (line in Coconut source)


foldl_ = foldl  #463 (line in Coconut source)


@_coconut_tco  #466 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> A:  #466 (line in Coconut source)
    if v:  #466 (line in Coconut source)
        return reduce(func, v)  #466 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("foldl1")  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #466 (line in Coconut source)


foldl1_ = foldl1  #469 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> B:  #472 (line in Coconut source)
    return reduce(lambda acc, x: func(x, acc), v[::-1], init)  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #472 (line in Coconut source)


foldr_ = foldr  #475 (line in Coconut source)


@_coconut_tco  #478 (line in Coconut source)
def foldr1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> A:  #478 (line in Coconut source)
    if v:  #478 (line in Coconut source)
        return reduce(lambda acc, x: func(x, acc), v[::-1])  #478 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("foldr1")  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #478 (line in Coconut source)


def ifoldl(func: _coconut.typing.Callable[[B, int, A], B], init: B, v: Vector[A]) -> B:  #483 (line in Coconut source)
    """
    ifoldl :: (a -> Int -> b -> a) -> a -> Vector b -> a
    """  #486 (line in Coconut source)
    return reduce(lambda acc, ix: func(acc, ix[0], ix[1]), enumerate(v), init)  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldl)  #483 (line in Coconut source)


ifoldl_ = ifoldl  #490 (line in Coconut source)


def ifoldr(func: _coconut.typing.Callable[[int, A, B], B], init: B, v: Vector[A]) -> B:  #493 (line in Coconut source)
    """
    ifoldr :: (Int -> a -> b -> b) -> b -> Vector a -> b
    """  #496 (line in Coconut source)
    return reduce(lambda acc, ix: func(ix[0], ix[1], acc), tuple(enumerate(v))[::-1], init)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifoldr)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def all(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> bool:  #500 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(_builtins.map(pred, v))  #500 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(all)  #500 (line in Coconut source)


@_coconut_tco  #503 (line in Coconut source)
def any(pred: _coconut.typing.Callable[[A], bool], v: Vector[A]) -> bool:  #503 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(_builtins.map(pred, v))  #503 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(any)  #503 (line in Coconut source)


@_coconut_tco  #506 (line in Coconut source)
def and_(v: Vector[bool]) -> bool:  #506 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(v)  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #506 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def or_(v: Vector[bool]) -> bool:  #509 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(v)  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #509 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def sum(v: Vector[T.Any]) -> T.Any:  #512 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.sum)(v)  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sum)  #512 (line in Coconut source)


def product(v: Vector[T.Any]) -> T.Any:  #515 (line in Coconut source)
    return reduce((_coconut.operator.mul), v, 1)  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #515 (line in Coconut source)


@_coconut_tco  #518 (line in Coconut source)
def maximum(v: Vector[T.Any]) -> T.Any:  #518 (line in Coconut source)
    if v:  #518 (line in Coconut source)
        return max(v)  #518 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximum")  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #518 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def minimum(v: Vector[T.Any]) -> T.Any:  #521 (line in Coconut source)
    if v:  #521 (line in Coconut source)
        return min(v)  #521 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimum")  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #521 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def maximumBy(cmp: T.Any, v: Vector[A]) -> A:  #524 (line in Coconut source)
    """
    maximumBy :: (a -> a -> Ordering) -> Vector a -> a
    -- the first of the maximal elements
    """  #528 (line in Coconut source)
    if v:  #529 (line in Coconut source)
        return reduce(lambda best, x: x if cmp(x, best) == gt else best, v)  #529 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maximumBy")  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #524 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def minimumBy(cmp: T.Any, v: Vector[A]) -> A:  #532 (line in Coconut source)
    if v:  #533 (line in Coconut source)
        return reduce(lambda best, x: x if cmp(best, x) == gt else best, v)  #533 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minimumBy")  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #532 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def maxIndex(v: Vector[T.Any]) -> int:  #536 (line in Coconut source)
    if v:  #536 (line in Coconut source)
        return max(range(len(v)), key=v.__getitem__)  #536 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("maxIndex")  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxIndex)  #536 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def minIndex(v: Vector[T.Any]) -> int:  #539 (line in Coconut source)
    if v:  #539 (line in Coconut source)
        return min(range(len(v)), key=v.__getitem__)  #539 (line in Coconut source)
    return _coconut_tail_call_of(_empty_error)("minIndex")  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minIndex)  #539 (line in Coconut source)


@_coconut_tco  #542 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[B, A], T.Any], init: B, v: Vector[A]) -> T.Any:  #542 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(func, init, v)  #542 (line in Coconut source)


# Scans:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #542 (line in Coconut source)


def prescanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #548 (line in Coconut source)
    """
    prescanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    -- the accumulator before each element: init, then the partial results
    --  except the last
    """  #553 (line in Coconut source)
    return scanl(func, init, v)[:-1]  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(prescanl)  #548 (line in Coconut source)


def postscanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #557 (line in Coconut source)
    """
    postscanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    -- the accumulator after each element
    """  #561 (line in Coconut source)
    return scanl(func, init, v)[1:]  #562 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postscanl)  #557 (line in Coconut source)


def scanl(func: _coconut.typing.Callable[[B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #565 (line in Coconut source)
    """
    scanl :: (a -> b -> a) -> a -> Vector b -> Vector a
    """  #568 (line in Coconut source)
    return (tuple)(scan(func, v, init))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl)  #565 (line in Coconut source)


def scanl1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> Vector[A]:  #572 (line in Coconut source)
    return (tuple)(scan(func, v))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1)  #572 (line in Coconut source)


def iscanl(func: _coconut.typing.Callable[[int, B, A], B], init: B, v: Vector[A]) -> Vector[B]:  #575 (line in Coconut source)
    """
    iscanl :: (Int -> a -> b -> a) -> a -> Vector b -> Vector a
    """  #578 (line in Coconut source)
    return (tuple)(scan(lambda acc, ix: func(ix[0], acc, ix[1]), enumerate(v), init))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iscanl)  #575 (line in Coconut source)


def scanr(func: _coconut.typing.Callable[[A, B], B], init: B, v: Vector[A]) -> Vector[B]:  #582 (line in Coconut source)
    return (((tuple)(scan(lambda acc, x: func(x, acc), v[::-1], init)))[_coconut.slice(None, None, -1)])  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr)  #582 (line in Coconut source)


def scanr1(func: _coconut.typing.Callable[[A, A], A], v: Vector[A]) -> Vector[A]:  #590 (line in Coconut source)
    return (((tuple)(scan(lambda acc, x: func(x, acc), v[::-1])))[_coconut.slice(None, None, -1)])  #591 (line in Coconut source)


# Conversions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1)  #590 (line in Coconut source)


def convert(v: _coconut.typing.Iterable[A]) -> Vector[A]:  #601 (line in Coconut source)
    return tuple(v)  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(convert)  #601 (line in Coconut source)


__all__ = ["Vector", "empty", "singleton", "replicate", "generate", "iterateN", "unfoldr", "unfoldrN", "unfoldrExactN", "constructN", "enumFromN", "enumFromStepN", "enumFromTo", "enumFromThenTo", "fromList", "fromListN", "toList", "cons", "snoc", "append", "concat", "force", "length", "null", "index", "unsafeIndex", "indexMaybe", "head", "last", "slice", "init", "tail", "take", "drop", "splitAt", "uncons", "unsnoc", "update", "accum", "accumulate", "reverse", "backpermute", "modify", "create", "thaw", "freeze", "map", "imap", "concatMap", "indexed", "mapM", "imapM", "forM", "mapM_", "forM_", "zipWith", "zipWith3", "izipWith", "zip", "zip3", "unzip", "unzip3", "filter", "ifilter", "mapMaybe", "imapMaybe", "catMaybes", "takeWhile", "dropWhile", "uniq", "partition", "span", "break_", "elem", "notElem", "find", "findIndex", "findIndices", "elemIndex", "elemIndices", "foldl", "foldl_", "foldl1", "foldl1_", "foldr", "foldr_", "foldr1", "ifoldl", "ifoldl_", "ifoldr", "all", "any", "and_", "or_", "sum", "product", "maximum", "minimum", "maximumBy", "minimumBy", "maxIndex", "minIndex", "foldM", "prescanl", "postscanl", "scanl", "scanl1", "iscanl", "scanr", "scanr1", "convert"]  #604 (line in Coconut source)
