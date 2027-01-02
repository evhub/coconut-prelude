#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x16be24ed

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Data/Massiv/Array/Ops/Map.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Array.Ops.Map: functions and actions for each element.

What goes over a whole array without an action gives a delayed one: nothing is calculated before
it's computed (or folded, or shown), and then only once for a chain of maps. The functions whose
names start with i also get the index.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
    from __coconut__ import MYPY, _coconut_after_mypy
    if MYPY:
        from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
        _coconut_after_mypy()
    else:
        from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_unionable, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_lazy_list, _coconut_isinstance, _coconut_checkable, _coconut_matched_class, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_chain, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.foldable import traverse  #12 (line in Coconut source)
from prelude.base.foldable import mapM_ as _mapM_  #12 (line in Coconut source)
from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import B  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import computeAs  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import indices  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import manifest  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import mapped  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import numWorkers  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import Representation  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import Seq  #15 (line in Coconut source)
from prelude.Data.Massiv.Core import zippedWith  #15 (line in Coconut source)


_map: T.Any = map  #30 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #30 (line in Coconut source)
_zip: T.Any = zip  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)


_coconut_typevar_Ix_0 = _coconut.typing.TypeVar("_coconut_typevar_Ix_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
_coconut_typevar_B__0 = _coconut.typing.TypeVar("_coconut_typevar_B__0", infer_variance=True)  #34 (line in Coconut source)

@_coconut_tco  #37 (line in Coconut source)
def map(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B__0], arr: Array[_coconut_typevar_Ix_0, _coconut_typevar_A_0]) -> Array[_coconut_typevar_Ix_0, _coconut_typevar_B__0]:  #34 (line in Coconut source)
    """
    map :: (Index ix, Source r e') => (e' -> e) -> Array r ix e' -> Array D ix e
    """  #37 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(func, arr)  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #34 (line in Coconut source)


_coconut_typevar_Ix_1 = _coconut.typing.TypeVar("_coconut_typevar_Ix_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #41 (line in Coconut source)
_coconut_typevar_B__1 = _coconut.typing.TypeVar("_coconut_typevar_B__1", infer_variance=True)  #41 (line in Coconut source)

@_coconut_tco  #44 (line in Coconut source)
def imap(func: _coconut.typing.Callable[[_coconut_typevar_Ix_1, _coconut_typevar_A_1], _coconut_typevar_B__1], arr: Array[_coconut_typevar_Ix_1, _coconut_typevar_A_1]) -> Array[_coconut_typevar_Ix_1, _coconut_typevar_B__1]:  #41 (line in Coconut source)
    """
    imap :: (Index ix, Source r e) => (ix -> e -> a) -> Array r ix e -> Array D ix a
    """  #44 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(  #45 (line in Coconut source)
        arr.comp,  #46 (line in Coconut source)
        arr.size,  #47 (line in Coconut source)
        lambda ix: func(ix, arr.at(ix)),  #48 (line in Coconut source)
        lambda: _map(func, indices(arr.size), arr.elements()))  #49 (line in Coconut source)


# Several arrays at once, as far as all of them go:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imap)  #41 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def zip(a: Array[T.Any, T.Any], b: Array[T.Any, T.Any]) -> Array[T.Any, T.Any]:  #56 (line in Coconut source)
    """
    zip :: (Index ix, Source r1 e1, Source r2 e2) => Array r1 ix e1 -> Array r2 ix e2 -> Array D ix (e1, e2)
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(zippedWith)((_coconut_comma_op), a, b)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def zip3(  #63 (line in Coconut source)
    a: Array[T.Any, T.Any],  #64 (line in Coconut source)
    b: Array[T.Any, T.Any],  #65 (line in Coconut source)
    c: Array[T.Any, T.Any]  #66 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #67 (line in Coconut source)
    return _coconut_tail_call_of(zippedWith)(lambda *xs: xs, a, b, c)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def zip4(  #70 (line in Coconut source)
    a: Array[T.Any, T.Any],  #71 (line in Coconut source)
    b: Array[T.Any, T.Any],  #72 (line in Coconut source)
    c: Array[T.Any, T.Any],  #73 (line in Coconut source)
    d: Array[T.Any, T.Any]  #74 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #75 (line in Coconut source)
    return _coconut_tail_call_of(zippedWith)(lambda *xs: xs, a, b, c, d)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip4)  #70 (line in Coconut source)


def unzip(arr: Array[T.Any, T.Any]) -> (_coconut.typing.Tuple[Array[T.Any, T.Any], Array[T.Any, T.Any]]):  #78 (line in Coconut source)
    """
    unzip :: (Index ix, Source r (e1, e2)) => Array r ix (e1, e2) -> (Array D ix e1, Array D ix e2)
    """  #81 (line in Coconut source)
    return (mapped(_coconut.operator.itemgetter((0)), arr), mapped(_coconut.operator.itemgetter((1)), arr))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip)  #78 (line in Coconut source)


def unzip3(  #85 (line in Coconut source)
    arr: Array[T.Any, T.Any]) -> (  #86 (line in Coconut source)
    _coconut.typing.Tuple[Array[T.Any, T.Any], Array[T.Any, T.Any], Array[T.Any, T.Any]]):  #87 (line in Coconut source)
    return (mapped(_coconut.operator.itemgetter((0)), arr), mapped(_coconut.operator.itemgetter((1)), arr), mapped(_coconut.operator.itemgetter((2)), arr))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unzip3)  #85 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_B__2 = _coconut.typing.TypeVar("_coconut_typevar_B__2", infer_variance=True)  #91 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #91 (line in Coconut source)

@_coconut_tco  #98 (line in Coconut source)
def zipWith(  #91 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B__2], _coconut_typevar_C_0],  #92 (line in Coconut source)
    a: Array[T.Any, _coconut_typevar_A_2],  #93 (line in Coconut source)
    b: Array[T.Any, _coconut_typevar_B__2]  #94 (line in Coconut source)
    ) -> Array[T.Any, _coconut_typevar_C_0]:  #95 (line in Coconut source)
    """
    zipWith :: (Index ix, Source r1 e1, Source r2 e2) => (e1 -> e2 -> e) -> Array r1 ix e1 -> Array r2 ix e2 -> Array D ix e
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(zippedWith)(func, a, b)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith)  #91 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def zipWith3(  #102 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #103 (line in Coconut source)
    a: Array[T.Any, T.Any],  #104 (line in Coconut source)
    b: Array[T.Any, T.Any],  #105 (line in Coconut source)
    c: Array[T.Any, T.Any]  #106 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #107 (line in Coconut source)
    return _coconut_tail_call_of(zippedWith)(func, a, b, c)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3)  #102 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def zipWith4(  #110 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #111 (line in Coconut source)
    a: Array[T.Any, T.Any],  #112 (line in Coconut source)
    b: Array[T.Any, T.Any],  #113 (line in Coconut source)
    c: Array[T.Any, T.Any],  #114 (line in Coconut source)
    d: Array[T.Any, T.Any]  #115 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #116 (line in Coconut source)
    return _coconut_tail_call_of(zippedWith)(func, a, b, c, d)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith4)  #110 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def izipWith(  #119 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #120 (line in Coconut source)
    a: Array[T.Any, T.Any],  #121 (line in Coconut source)
    b: Array[T.Any, T.Any]  #122 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #123 (line in Coconut source)
    """
    izipWith :: (Index ix, Source r1 e1, Source r2 e2) => (ix -> e1 -> e2 -> e) -> Array r1 ix e1 -> Array r2 ix e2 -> Array D ix e
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of(imap)((lambda ix, xs: func(ix, *xs)), zip(a, b))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith)  #119 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def izipWith3(  #130 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #131 (line in Coconut source)
    a: Array[T.Any, T.Any],  #132 (line in Coconut source)
    b: Array[T.Any, T.Any],  #133 (line in Coconut source)
    c: Array[T.Any, T.Any]  #134 (line in Coconut source)
    ) -> Array[T.Any, T.Any]:  #135 (line in Coconut source)
    return _coconut_tail_call_of(imap)((lambda ix, xs: func(ix, *xs)), zip3(a, b, c))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWith3)  #130 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def zipWithA(  #138 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #139 (line in Coconut source)
    a: Array[T.Any, T.Any],  #140 (line in Coconut source)
    b: Array[T.Any, T.Any]  #141 (line in Coconut source)
    ) -> T.Any:  #142 (line in Coconut source)
    """
    zipWithA :: (Source r1 e1, Source r2 e2, Applicative f, Manifest r e, Index ix) => (e1 -> e2 -> f e) -> Array r1 ix e1 -> Array r2 ix e2 -> f (Array r ix e)
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(traverseA)(ident, zippedWith(func, a, b))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithA)  #138 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def izipWithA(  #149 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #150 (line in Coconut source)
    a: Array[T.Any, T.Any],  #151 (line in Coconut source)
    b: Array[T.Any, T.Any]  #152 (line in Coconut source)
    ) -> T.Any:  #153 (line in Coconut source)
    return _coconut_tail_call_of(traverseA)(ident, izipWith(func, a, b))  #153 (line in Coconut source)


# Actions, one after another:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(izipWithA)  #149 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def itraverseAR(  #159 (line in Coconut source)
    rep: Representation,  #160 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #161 (line in Coconut source)
    arr: Array[T.Any, T.Any]  #162 (line in Coconut source)
    ) -> T.Any:  #163 (line in Coconut source)
    """traverseA, but the function gets the index too, and the result's representation is given."""  #164 (line in Coconut source)
    if TYPE_CHECKING:  #165 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(ix, x)) for [ix, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #167 (line in Coconut source)
    else:  #165 (line in Coconut source)
        @_coconut_tco  #165 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #165 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
            if TYPE_CHECKING:  #165 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut.unmatched  #165 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #165 (line in Coconut source)
                ix = _coconut.unmatched  #167 (line in Coconut source)
                x = _coconut.unmatched  #167 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #167 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #165 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #165 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #165 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
            _coconut_match_set_name_ix = _coconut_match_temp_0[0]  #165 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[1]  #165 (line in Coconut source)
            if _coconut_match_kwargs:  #165 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #165 (line in Coconut source)
            ix = _coconut_match_set_name_ix  #165 (line in Coconut source)
            x = _coconut_match_set_name_x  #165 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #165 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ix, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #165 (line in Coconut source)
            return _coconut_tail_call_of(func)(ix, x)  #167 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(_coconut_partial(manifest, rep, arr.comp, arr.size),  #169 (line in Coconut source)
        traverse(  #166 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(func(ix, x)) for [ix, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(_zip(indices(arr.size), arr.elements()))))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseAR)  #159 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def traverseA(func: _coconut.typing.Callable[[T.Any], T.Any], arr: Array[T.Any, T.Any]) -> T.Any:  #173 (line in Coconut source)
    """
    traverseA :: (Source r' a, Manifest r b, Index ix, Applicative f) => (a -> f b) -> Array r' ix a -> f (Array r ix b)
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(itraverseAR)(B, lambda _, x: func(x), arr)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseA)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def itraverseA(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arr: Array[T.Any, T.Any]) -> T.Any:  #180 (line in Coconut source)
    """
    itraverseA :: (Source r' a, Manifest r b, Index ix, Applicative f) => (ix -> a -> f b) -> Array r' ix a -> f (Array r ix b)
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(itraverseAR)(B, func, arr)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseA)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def traverseA_(func: _coconut.typing.Callable[[T.Any], T.Any], arr: Array[T.Any, T.Any]) -> T.Any:  #187 (line in Coconut source)
    """
    traverseA_ :: (Index ix, Source r a, Applicative f) => (a -> f b) -> Array r ix a -> f ()
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(_mapM_)(func, list(arr.elements()))  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseA_)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def itraverseA_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arr: Array[T.Any, T.Any]) -> T.Any:  #194 (line in Coconut source)
    """
    itraverseA_ :: (Index ix, Source r a, Applicative f) => (ix -> a -> f b) -> Array r ix a -> f ()
    """  #197 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(ix, x)) for [ix, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #199 (line in Coconut source)
    else:  #198 (line in Coconut source)
        @_coconut_tco  #198 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #198 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut.unmatched  #198 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #198 (line in Coconut source)
                ix = _coconut.unmatched  #199 (line in Coconut source)
                x = _coconut.unmatched  #199 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #198 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #198 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #198 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)
            _coconut_match_set_name_ix = _coconut_match_temp_1[0]  #198 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_1[1]  #198 (line in Coconut source)
            if _coconut_match_kwargs:  #198 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #198 (line in Coconut source)
            ix = _coconut_match_set_name_ix  #198 (line in Coconut source)
            x = _coconut_match_set_name_x  #198 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #198 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ix, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #198 (line in Coconut source)
            return _coconut_tail_call_of(func)(ix, x)  #199 (line in Coconut source)

    return _coconut_tail_call_of(_mapM_)(  #198 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(func(ix, x)) for [ix, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(_zip(indices(arr.size), arr.elements())))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(itraverseA_)  #194 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def sequenceA(arr: Array[T.Any, T.Any]) -> T.Any:  #203 (line in Coconut source)
    return _coconut_tail_call_of(traverseA)(ident, arr)  #203 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA)  #203 (line in Coconut source)


@_coconut_tco  #204 (line in Coconut source)
def sequenceA_(arr: Array[T.Any, T.Any]) -> T.Any:  #204 (line in Coconut source)
    return _coconut_tail_call_of(traverseA_)(ident, arr)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA_)  #204 (line in Coconut source)


mapM = traverseA  #207 (line in Coconut source)
mapM_ = traverseA_  #208 (line in Coconut source)
imapM = itraverseA  #209 (line in Coconut source)
imapM_ = itraverseA_  #210 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def forM(arr: Array[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #213 (line in Coconut source)
    return _coconut_tail_call_of(traverseA)(func, arr)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #213 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def forM_(  #216 (line in Coconut source)
    arr: Array[T.Any, T.Any],  #217 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any]  #218 (line in Coconut source)
    ) -> T.Any:  #219 (line in Coconut source)
    return _coconut_tail_call_of(traverseA_)(func, arr)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #216 (line in Coconut source)


@_coconut_tco  #222 (line in Coconut source)
def iforM(  #222 (line in Coconut source)
    arr: Array[T.Any, T.Any],  #223 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]  #224 (line in Coconut source)
    ) -> T.Any:  #225 (line in Coconut source)
    return _coconut_tail_call_of(itraverseA)(func, arr)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM)  #222 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def iforM_(arr: Array[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #228 (line in Coconut source)
    return _coconut_tail_call_of(itraverseA_)(func, arr)  #229 (line in Coconut source)


# Actions in IO, several at a time if the array's computation isn't Seq():


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforM_)  #228 (line in Coconut source)


_coconut_typevar_Ix_2 = _coconut.typing.TypeVar("_coconut_typevar_Ix_2", infer_variance=True)  #235 (line in Coconut source)
_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #235 (line in Coconut source)
_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #235 (line in Coconut source)

@_coconut_tco  #238 (line in Coconut source)
def imapIO(func: _coconut.typing.Callable[[_coconut_typevar_Ix_2, _coconut_typevar_A_3], IO[_coconut_typevar_E_0]], arr: Array[_coconut_typevar_Ix_2, _coconut_typevar_A_3]) -> IO[Array[_coconut_typevar_Ix_2, _coconut_typevar_E_0]]:  #235 (line in Coconut source)
    """
    imapIO :: (Source r a, Manifest r' b, MonadUnliftIO m, PrimMonad m) => (ix -> a -> m b) -> Array r ix a -> m (Array r' ix b)
    """  #238 (line in Coconut source)
    if arr.comp == Seq():  #239 (line in Coconut source)
        return _coconut_tail_call_of(itraverseA)(func, arr)  #239 (line in Coconut source)
    if numWorkers(arr.comp) > 1 and arr.isPull:  #241 (line in Coconut source)
        return _coconut_tail_call_of(IO)(  #239 (line in Coconut source)
            lambda: computeAs(B, imap(lambda ix, x: unIO(func(ix, x)), arr)))  #240 (line in Coconut source)
    return _coconut_tail_call_of(itraverseA)(func, arr)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapIO)  #235 (line in Coconut source)


_coconut_typevar_Ix_3 = _coconut.typing.TypeVar("_coconut_typevar_Ix_3", infer_variance=True)  #244 (line in Coconut source)
_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #244 (line in Coconut source)
_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #244 (line in Coconut source)

@_coconut_tco  #247 (line in Coconut source)
def mapIO(func: _coconut.typing.Callable[[_coconut_typevar_A_4], IO[_coconut_typevar_E_1]], arr: Array[_coconut_typevar_Ix_3, _coconut_typevar_A_4]) -> IO[Array[_coconut_typevar_Ix_3, _coconut_typevar_E_1]]:  #244 (line in Coconut source)
    """
    mapIO :: (Source r a, Manifest r' b, MonadUnliftIO m, PrimMonad m) => (a -> m b) -> Array r ix a -> m (Array r' ix b)
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(imapIO)(lambda _, x: func(x), arr)  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapIO)  #244 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def imapIO_(func: _coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]], arr: Array[T.Any, T.Any]) -> IO[Unit]:  #251 (line in Coconut source)
    """
    imapIO_ :: (Load r ix e, MonadUnliftIO m) => (ix -> e -> m a) -> Array r ix e -> m ()
    """  #254 (line in Coconut source)
    return _coconut_tail_call_of(imapIO(func, arr).__fmap__)(const(()))  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(imapIO_)  #251 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def mapIO_(func: _coconut.typing.Callable[[T.Any], IO[T.Any]], arr: Array[T.Any, T.Any]) -> IO[Unit]:  #258 (line in Coconut source)
    """
    mapIO_ :: (Load r ix e, MonadUnliftIO m) => (e -> m b) -> Array r ix e -> m ()
    """  #261 (line in Coconut source)
    return _coconut_tail_call_of(mapIO(func, arr).__fmap__)(const(()))  #262 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapIO_)  #258 (line in Coconut source)


_coconut_typevar_Ix_4 = _coconut.typing.TypeVar("_coconut_typevar_Ix_4", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #265 (line in Coconut source)
_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #265 (line in Coconut source)

@_coconut_tco  #265 (line in Coconut source)
def forIO(  #265 (line in Coconut source)
    arr: Array[_coconut_typevar_Ix_4, _coconut_typevar_A_5],  #266 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_A_5], IO[_coconut_typevar_E_2]]  #267 (line in Coconut source)
    ) -> IO[Array[_coconut_typevar_Ix_4, _coconut_typevar_E_2]]:  #268 (line in Coconut source)
    return _coconut_tail_call_of(mapIO)(func, arr)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forIO)  #265 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def forIO_(  #271 (line in Coconut source)
    arr: Array[T.Any, T.Any],  #272 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], IO[T.Any]]  #273 (line in Coconut source)
    ) -> IO[Unit]:  #274 (line in Coconut source)
    return _coconut_tail_call_of(mapIO_)(func, arr)  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forIO_)  #271 (line in Coconut source)


_coconut_typevar_Ix_5 = _coconut.typing.TypeVar("_coconut_typevar_Ix_5", infer_variance=True)  #277 (line in Coconut source)
_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #277 (line in Coconut source)
_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #277 (line in Coconut source)

@_coconut_tco  #278 (line in Coconut source)
def iforIO(arr: Array[_coconut_typevar_Ix_5, _coconut_typevar_A_6], func: _coconut.typing.Callable[[_coconut_typevar_Ix_5, _coconut_typevar_A_6], IO[_coconut_typevar_E_3]]) -> IO[Array[_coconut_typevar_Ix_5, _coconut_typevar_E_3]]:  #277 (line in Coconut source)
    return _coconut_tail_call_of(imapIO)(func, arr)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforIO)  #277 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def iforIO_(arr: Array[T.Any, T.Any], func: _coconut.typing.Callable[[T.Any, T.Any], IO[T.Any]]) -> IO[Unit]:  #281 (line in Coconut source)
    return _coconut_tail_call_of(imapIO_)(func, arr)  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iforIO_)  #281 (line in Coconut source)


__all__ = [  #285 (line in Coconut source)
    "forIO",  #286 (line in Coconut source)
    "forIO_",  #287 (line in Coconut source)
    "forM",  #288 (line in Coconut source)
    "forM_",  #289 (line in Coconut source)
    "iforIO",  #290 (line in Coconut source)
    "iforIO_",  #291 (line in Coconut source)
    "iforM",  #292 (line in Coconut source)
    "iforM_",  #293 (line in Coconut source)
    "imap",  #294 (line in Coconut source)
    "imapIO",  #295 (line in Coconut source)
    "imapIO_",  #296 (line in Coconut source)
    "imapM",  #297 (line in Coconut source)
    "imapM_",  #298 (line in Coconut source)
    "itraverseA",  #299 (line in Coconut source)
    "itraverseA_",  #300 (line in Coconut source)
    "itraverseAR",  #301 (line in Coconut source)
    "izipWith",  #302 (line in Coconut source)
    "izipWith3",  #303 (line in Coconut source)
    "izipWithA",  #304 (line in Coconut source)
    "map",  #305 (line in Coconut source)
    "mapIO",  #306 (line in Coconut source)
    "mapIO_",  #307 (line in Coconut source)
    "mapM",  #308 (line in Coconut source)
    "mapM_",  #309 (line in Coconut source)
    "sequenceA",  #310 (line in Coconut source)
    "sequenceA_",  #311 (line in Coconut source)
    "traverseA",  #312 (line in Coconut source)
    "traverseA_",  #313 (line in Coconut source)
    "unzip",  #314 (line in Coconut source)
    "unzip3",  #315 (line in Coconut source)
    "zip",  #316 (line in Coconut source)
    "zip3",  #317 (line in Coconut source)
    "zip4",  #318 (line in Coconut source)
    "zipWith",  #319 (line in Coconut source)
    "zipWith3",  #320 (line in Coconut source)
    "zipWith4",  #321 (line in Coconut source)
    "zipWithA"]  #322 (line in Coconut source)
