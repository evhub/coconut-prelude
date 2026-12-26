#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd4b4d0cc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Tuple/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Tuple.Extra (the extra package): more functions on pairs and triples,
along with everything in Data.Tuple.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.Control.Arrow import first  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Control.Arrow import second  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U2a_U2a_U2a  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Control.Arrow import _coconut_op_U26_U26_U26  # NOQA (re-exported)  #9 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Tuple")  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Tuple import *  # NOQA (re-exported)  #10 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #10 (line in Coconut source)
import prelude.Data.Tuple as _Tuple  #11 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #14 (line in Coconut source)

def dupe(x: _coconut_typevar_A_0) -> (_coconut.typing.Tuple[_coconut_typevar_A_0, _coconut_typevar_A_0]):  #14 (line in Coconut source)
    """
    dupe :: a -> (a, a)
    """  #17 (line in Coconut source)
    return (x, x)  #18 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dupe)  #14 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #21 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #21 (line in Coconut source)

def both(func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0], pair: (_coconut.typing.Tuple[_coconut_typevar_A_1, _coconut_typevar_A_1])) -> (_coconut.typing.Tuple[_coconut_typevar_B_0, _coconut_typevar_B_0]):  #21 (line in Coconut source)
    """
    both :: (a -> b) -> (a, a) -> (b, b)
    """  #24 (line in Coconut source)
    return (func(pair[0]), func(pair[1]))  #25 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(both)  #21 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def firstM(func: _coconut.typing.Callable[[T.Any], T.Any], pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #28 (line in Coconut source)
    """
    firstM :: Functor m => (a -> m a') -> (a, b) -> m (a', b)
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda x: (x, pair[1]), func(pair[0]))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firstM)  #28 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def secondM(func: _coconut.typing.Callable[[T.Any], T.Any], pair: (_coconut.typing.Tuple[T.Any, T.Any])) -> T.Any:  #35 (line in Coconut source)
    """
    secondM :: Functor m => (b -> m b') -> (a, b) -> m (a, b')
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda y: (pair[0], y), func(pair[1]))  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(secondM)  #35 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #42 (line in Coconut source)

def fst3(t: (_coconut.typing.Tuple[_coconut_typevar_A_2, T.Any, T.Any])) -> _coconut_typevar_A_2:  #42 (line in Coconut source)
    """
    fst3 :: (a, b, c) -> a
    """  #45 (line in Coconut source)
    return t[0]  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fst3)  #42 (line in Coconut source)


_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #49 (line in Coconut source)

def snd3(t: (_coconut.typing.Tuple[T.Any, _coconut_typevar_B_1, T.Any])) -> _coconut_typevar_B_1:  #49 (line in Coconut source)
    """
    snd3 :: (a, b, c) -> b
    """  #52 (line in Coconut source)
    return t[1]  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snd3)  #49 (line in Coconut source)


_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #56 (line in Coconut source)

def thd3(t: (_coconut.typing.Tuple[T.Any, T.Any, _coconut_typevar_C_0])) -> _coconut_typevar_C_0:  #56 (line in Coconut source)
    """
    thd3 :: (a, b, c) -> c
    """  #59 (line in Coconut source)
    return t[2]  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(thd3)  #56 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_C_1 = _coconut.typing.TypeVar("_coconut_typevar_C_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_D_0 = _coconut.typing.TypeVar("_coconut_typevar_D_0", infer_variance=True)  #63 (line in Coconut source)

def first3(func: _coconut.typing.Callable[[_coconut_typevar_A_3], _coconut_typevar_D_0], t: (_coconut.typing.Tuple[_coconut_typevar_A_3, _coconut_typevar_B_2, _coconut_typevar_C_1])) -> (_coconut.typing.Tuple[_coconut_typevar_D_0, _coconut_typevar_B_2, _coconut_typevar_C_1]):  #63 (line in Coconut source)
    """
    first3 :: (a -> a') -> (a, b, c) -> (a', b, c)
    """  #66 (line in Coconut source)
    return (func(t[0]), t[1], t[2])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(first3)  #63 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_C_2 = _coconut.typing.TypeVar("_coconut_typevar_C_2", infer_variance=True)  #70 (line in Coconut source)
_coconut_typevar_D_1 = _coconut.typing.TypeVar("_coconut_typevar_D_1", infer_variance=True)  #70 (line in Coconut source)

def second3(func: _coconut.typing.Callable[[_coconut_typevar_B_3], _coconut_typevar_D_1], t: (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_B_3, _coconut_typevar_C_2])) -> (_coconut.typing.Tuple[_coconut_typevar_A_4, _coconut_typevar_D_1, _coconut_typevar_C_2]):  #70 (line in Coconut source)
    """
    second3 :: (b -> b') -> (a, b, c) -> (a, b', c)
    """  #73 (line in Coconut source)
    return (t[0], func(t[1]), t[2])  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(second3)  #70 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_C_3 = _coconut.typing.TypeVar("_coconut_typevar_C_3", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_D_2 = _coconut.typing.TypeVar("_coconut_typevar_D_2", infer_variance=True)  #77 (line in Coconut source)

def third3(func: _coconut.typing.Callable[[_coconut_typevar_C_3], _coconut_typevar_D_2], t: (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_4, _coconut_typevar_C_3])) -> (_coconut.typing.Tuple[_coconut_typevar_A_5, _coconut_typevar_B_4, _coconut_typevar_D_2]):  #77 (line in Coconut source)
    """
    third3 :: (c -> c') -> (a, b, c) -> (a, b, c')
    """  #80 (line in Coconut source)
    return (t[0], t[1], func(t[2]))  #81 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(third3)  #77 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_C_4 = _coconut.typing.TypeVar("_coconut_typevar_C_4", infer_variance=True)  #84 (line in Coconut source)
_coconut_typevar_D_3 = _coconut.typing.TypeVar("_coconut_typevar_D_3", infer_variance=True)  #84 (line in Coconut source)

def curry3(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_6, _coconut_typevar_B_5, _coconut_typevar_C_4])], _coconut_typevar_D_3]) -> _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_B_5, _coconut_typevar_C_4], _coconut_typevar_D_3]:  #84 (line in Coconut source)
    """
    curry3 :: ((a, b, c) -> d) -> a -> b -> c -> d
    """  #87 (line in Coconut source)
    return lambda x, y, z: func((x, y, z))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(curry3)  #84 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_C_5 = _coconut.typing.TypeVar("_coconut_typevar_C_5", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_D_4 = _coconut.typing.TypeVar("_coconut_typevar_D_4", infer_variance=True)  #91 (line in Coconut source)

def uncurry3(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_B_6, _coconut_typevar_C_5], _coconut_typevar_D_4]) -> _coconut.typing.Callable[[(_coconut.typing.Tuple[_coconut_typevar_A_7, _coconut_typevar_B_6, _coconut_typevar_C_5])], _coconut_typevar_D_4]:  #91 (line in Coconut source)
    """
    uncurry3 :: (a -> b -> c -> d) -> (a, b, c) -> d
    """  #94 (line in Coconut source)
    return lambda t: func(*t)  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncurry3)  #91 (line in Coconut source)


__all__ = [  #98 (line in Coconut source)
    "first",  #99 (line in Coconut source)
    "second",  #100 (line in Coconut source)
    "dupe",  #101 (line in Coconut source)
    "both",  #102 (line in Coconut source)
    "firstM",  #103 (line in Coconut source)
    "secondM",  #104 (line in Coconut source)
    "fst3",  #105 (line in Coconut source)
    "snd3",  #106 (line in Coconut source)
    "thd3",  #107 (line in Coconut source)
    "first3",  #108 (line in Coconut source)
    "second3",  #109 (line in Coconut source)
    "third3",  #110 (line in Coconut source)
    "curry3",  #111 (line in Coconut source)
    "uncurry3"]  #112 (line in Coconut source)
__all__.extend(_Tuple.__all__)  # NOQA (re-exported; pyright reads this form)  #114 (line in Coconut source)
