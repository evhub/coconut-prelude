#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbf105e1d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Massiv/Vector.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Massiv.Vector: functions of vectors, and streams.

The functions whose names start with s give a stream (DS), which calculates each element when it's
needed. That's what functions have to give whose result's size isn't known, such as sfilter, and
there are also infinite ones:

    stake(5, sfilter(x => x % 3 == 0, siterate((. + 1), 1)))    # 3, 6, 9, 12, 15

They take any array, whose elements they go through in order.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import builtins as _builtins  #13 (line in Coconut source)
import prelude.Data.Massiv.Core as _Core  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.classes import seqM  #17 (line in Coconut source)
from prelude.base.foldable import mapM_  #18 (line in Coconut source)
from prelude.base.foldable import traverse  #18 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Nothing  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import empty  #20 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import enumFromN  #20 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import enumFromStepN  #20 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import singleton  #20 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import range  #20 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import rangeInclusive  #20 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Construct import replicate  #20 (line in Coconut source)
from prelude.Data.Massiv.Array.Manifest import findIndex  #23 (line in Coconut source)
from prelude.Data.Massiv.Array.Manifest import fromList  #23 (line in Coconut source)
from prelude.Data.Massiv.Array.Ops.Fold import _foldM  #24 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Data.Massiv.Core")  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.Massiv.Core import *  # NOQA (re-exported)  #25 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.Massiv.Core import Array  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import Comp  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import DS  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import indices  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import manifest  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import pulled  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import pushed  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeEmptyException  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import SizeSubregionException  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import streamed  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import Sz  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import throwing  #26 (line in Coconut source)
from prelude.Data.Massiv.Core import Vector  #26 (line in Coconut source)


if TYPE_CHECKING:  #43 (line in Coconut source)
    _Any = _coconut.TypeAliasType("_Any", 'Array[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #43 (line in Coconut source)
else:  #43 (line in Coconut source)
    _Any = _coconut_type_alias('_Any', 'Array[T.Any, T.Any]', _coconut.globals())  #43 (line in Coconut source)



_zip: T.Any = zip  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def slength(arr: _Any) -> Maybe[Sz]:  #49 (line in Coconut source)
    """
    slength :: Stream r ix e => Array r ix e -> Maybe Sz1
    -- Nothing if it isn't known yet
    """  #53 (line in Coconut source)
    if arr._sz is None:  #54 (line in Coconut source)
        return nothing  #54 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Sz(arr._sz.totalElem))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slength)  #49 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _indexed(arr: _Any) -> _coconut.typing.Iterable[T.Any]:  #57 (line in Coconut source)
    """The elements with their indices."""  #58 (line in Coconut source)
    return _coconut_tail_call_of(_zip)(count() if arr.representation == DS else indices(arr.size), arr.elements())  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indexed)  #57 (line in Coconut source)


def _done(x: T.Any, arr: T.Any) -> T.Any:  #62 (line in Coconut source)
    return x  #62 (line in Coconut source)


# Parts:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_done)  #62 (line in Coconut source)


_coconut_typevar_E_0 = _coconut.typing.TypeVar("_coconut_typevar_E_0", infer_variance=True)  #68 (line in Coconut source)

@_coconut_tco  #69 (line in Coconut source)
def _part(start: int, n: int, v: Vector[_coconut_typevar_E_0]) -> Vector[_coconut_typevar_E_0]:  #68 (line in Coconut source)
    """n elements from a place, which have to be there."""  #69 (line in Coconut source)
    if v.isManifest:  #72 (line in Coconut source)
        return _coconut_tail_call_of(manifest)(v.representation, v.comp, n, v.values[start:start + n])  #71 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(v.comp, n, lambda i: v.at(i + start))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_part)  #68 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _nonempty(v: _Any) -> int:  #77 (line in Coconut source)
    if len(v) == 0:  #78 (line in Coconut source)
        raise SizeEmptyException(v.size)  #79 (line in Coconut source)
    return _coconut_tail_call_of(len)(v)  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #77 (line in Coconut source)


_coconut_typevar_E_1 = _coconut.typing.TypeVar("_coconut_typevar_E_1", infer_variance=True)  #83 (line in Coconut source)

def head_(v: Vector[_coconut_typevar_E_1]) -> _coconut_typevar_E_1:  #83 (line in Coconut source)
    return v[_nonempty(v) and 0]  #83 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(head_)  #83 (line in Coconut source)


_coconut_typevar_E_2 = _coconut.typing.TypeVar("_coconut_typevar_E_2", infer_variance=True)  #84 (line in Coconut source)

def last_(v: Vector[_coconut_typevar_E_2]) -> _coconut_typevar_E_2:  #84 (line in Coconut source)
    return v[_nonempty(v) - 1]  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(last_)  #84 (line in Coconut source)


_coconut_typevar_E_3 = _coconut.typing.TypeVar("_coconut_typevar_E_3", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #85 (line in Coconut source)
def init_(v: Vector[_coconut_typevar_E_3]) -> Vector[_coconut_typevar_E_3]:  #85 (line in Coconut source)
    return _coconut_tail_call_of(_part)(0, _nonempty(v) - 1, v)  #85 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(init_)  #85 (line in Coconut source)


_coconut_typevar_E_4 = _coconut.typing.TypeVar("_coconut_typevar_E_4", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #86 (line in Coconut source)
def tail_(v: Vector[_coconut_typevar_E_4]) -> Vector[_coconut_typevar_E_4]:  #86 (line in Coconut source)
    return _coconut_tail_call_of(_part)(1, _nonempty(v) - 1, v)  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail_)  #86 (line in Coconut source)


_coconut_typevar_E_5 = _coconut.typing.TypeVar("_coconut_typevar_E_5", infer_variance=True)  #87 (line in Coconut source)

def uncons_(v: Vector[_coconut_typevar_E_5]) -> (_coconut.typing.Tuple[_coconut_typevar_E_5, Vector[_coconut_typevar_E_5]]):  #87 (line in Coconut source)
    return (head_(v), tail_(v))  #87 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(uncons_)  #87 (line in Coconut source)


_coconut_typevar_E_6 = _coconut.typing.TypeVar("_coconut_typevar_E_6", infer_variance=True)  #88 (line in Coconut source)

def unsnoc_(v: Vector[_coconut_typevar_E_6]) -> (_coconut.typing.Tuple[Vector[_coconut_typevar_E_6], _coconut_typevar_E_6]):  #88 (line in Coconut source)
    return (init_(v), last_(v))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsnoc_)  #88 (line in Coconut source)


_coconut_typevar_E_7 = _coconut.typing.TypeVar("_coconut_typevar_E_7", infer_variance=True)  #91 (line in Coconut source)

def shead_(arr: Array[T.Any, _coconut_typevar_E_7]) -> _coconut_typevar_E_7:  #91 (line in Coconut source)
    """
    shead' :: Stream r Ix1 e => Vector r e -> e
    """  #94 (line in Coconut source)
    found = tuple(_coconut_iter_getitem(arr.elements(), _coconut.slice(None, 1)))  #95 (line in Coconut source)
    if not found:  #96 (line in Coconut source)
        raise SizeEmptyException(Sz(0))  #97 (line in Coconut source)
    return found[0]  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(shead_)  #91 (line in Coconut source)


headM = throwing(head_)  #101 (line in Coconut source)
lastM = throwing(last_)  #102 (line in Coconut source)
initM = throwing(init_)  #103 (line in Coconut source)
tailM = throwing(tail_)  #104 (line in Coconut source)
unconsM = throwing(uncons_)  #105 (line in Coconut source)
unsnocM = throwing(unsnoc_)  #106 (line in Coconut source)
sheadM = throwing(shead_)  #107 (line in Coconut source)


_coconut_typevar_E_8 = _coconut.typing.TypeVar("_coconut_typevar_E_8", infer_variance=True)  #110 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def init(v: Vector[_coconut_typevar_E_8]) -> Vector[_coconut_typevar_E_8]:  #110 (line in Coconut source)
    """
    init :: Source r e => Vector r e -> Vector r e
    -- also of an empty one
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_part)(0, max(0, len(v) - 1), v)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(init)  #110 (line in Coconut source)


_coconut_typevar_E_9 = _coconut.typing.TypeVar("_coconut_typevar_E_9", infer_variance=True)  #118 (line in Coconut source)

@_coconut_tco  #118 (line in Coconut source)
def tail(v: Vector[_coconut_typevar_E_9]) -> Vector[_coconut_typevar_E_9]:  #118 (line in Coconut source)
    return _coconut_tail_call_of(drop)(1, v)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tail)  #118 (line in Coconut source)


_coconut_typevar_E_10 = _coconut.typing.TypeVar("_coconut_typevar_E_10", infer_variance=True)  #121 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def slice_(start: int, n: int, v: Vector[_coconut_typevar_E_10]) -> Vector[_coconut_typevar_E_10]:  #121 (line in Coconut source)
    """
    slice' :: Source r e => Ix1 -> Sz1 -> Vector r e -> Vector r e
    """  #124 (line in Coconut source)
    if not 0 <= start <= start + n <= len(v):  #125 (line in Coconut source)
        raise SizeSubregionException(v.size, start, Sz(n))  #126 (line in Coconut source)
    return _coconut_tail_call_of(_part)(start, n, v)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice_)  #121 (line in Coconut source)


sliceM = throwing(slice_)  #130 (line in Coconut source)


_coconut_typevar_E_11 = _coconut.typing.TypeVar("_coconut_typevar_E_11", infer_variance=True)  #133 (line in Coconut source)

@_coconut_tco  #137 (line in Coconut source)
def slice(start: int, n: int, v: Vector[_coconut_typevar_E_11]) -> Vector[_coconut_typevar_E_11]:  #133 (line in Coconut source)
    """
    slice :: Source r e => Ix1 -> Sz1 -> Vector r e -> Vector r e
    -- as much of it as there is
    """  #137 (line in Coconut source)
    _coconut_where_first_0 = min(max(0, start), len(v))  #139 (line in Coconut source)


    return _coconut_tail_call_of(_part)(_coconut_where_first_0, max(0, min(n, len(v) - _coconut_where_first_0)), v)  #138 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(slice)  #133 (line in Coconut source)


_coconut_typevar_E_12 = _coconut.typing.TypeVar("_coconut_typevar_E_12", infer_variance=True)  #142 (line in Coconut source)

def take(n: int, v: Vector[_coconut_typevar_E_12]) -> Vector[_coconut_typevar_E_12]:  #142 (line in Coconut source)
    """
    take :: Source r e => Sz1 -> Vector r e -> Vector r e
    """  #145 (line in Coconut source)
    return sliceAt(n, v)[0]  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #142 (line in Coconut source)


_coconut_typevar_E_13 = _coconut.typing.TypeVar("_coconut_typevar_E_13", infer_variance=True)  #149 (line in Coconut source)

def drop(n: int, v: Vector[_coconut_typevar_E_13]) -> Vector[_coconut_typevar_E_13]:  #149 (line in Coconut source)
    """
    drop :: Source r e => Sz1 -> Vector r e -> Vector r e
    """  #152 (line in Coconut source)
    return sliceAt(n, v)[1]  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #149 (line in Coconut source)


_coconut_typevar_E_14 = _coconut.typing.TypeVar("_coconut_typevar_E_14", infer_variance=True)  #156 (line in Coconut source)

@_coconut_tco  #159 (line in Coconut source)
def sliceAt(n: int, v: Vector[_coconut_typevar_E_14]) -> (_coconut.typing.Tuple[Vector[_coconut_typevar_E_14], Vector[_coconut_typevar_E_14]]):  #156 (line in Coconut source)
    """
    sliceAt :: Source r e => Sz1 -> Vector r e -> (Vector r e, Vector r e)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(sliceAt_)(min(max(0, n), len(v)), v)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sliceAt)  #156 (line in Coconut source)


_coconut_typevar_E_15 = _coconut.typing.TypeVar("_coconut_typevar_E_15", infer_variance=True)  #163 (line in Coconut source)

def sliceAt_(n: int, v: Vector[_coconut_typevar_E_15]) -> (_coconut.typing.Tuple[Vector[_coconut_typevar_E_15], Vector[_coconut_typevar_E_15]]):  #163 (line in Coconut source)
    """
    sliceAt' :: Source r e => Sz1 -> Vector r e -> (Vector r e, Vector r e)
    """  #166 (line in Coconut source)
    return (slice_(0, n, v), slice_(n, len(v) - n, v))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sliceAt_)  #163 (line in Coconut source)


_coconut_typevar_E_16 = _coconut.typing.TypeVar("_coconut_typevar_E_16", infer_variance=True)  #170 (line in Coconut source)

@_coconut_tco  #170 (line in Coconut source)
def take_(n: int, v: Vector[_coconut_typevar_E_16]) -> Vector[_coconut_typevar_E_16]:  #170 (line in Coconut source)
    return _coconut_tail_call_of(slice_)(0, n, v)  #170 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(take_)  #170 (line in Coconut source)


_coconut_typevar_E_17 = _coconut.typing.TypeVar("_coconut_typevar_E_17", infer_variance=True)  #171 (line in Coconut source)

@_coconut_tco  #171 (line in Coconut source)
def drop_(n: int, v: Vector[_coconut_typevar_E_17]) -> Vector[_coconut_typevar_E_17]:  #171 (line in Coconut source)
    return _coconut_tail_call_of(slice_)(n, len(v) - n, v)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop_)  #171 (line in Coconut source)


takeM = throwing(take_)  #174 (line in Coconut source)
dropM = throwing(drop_)  #175 (line in Coconut source)
sliceAtM = throwing(sliceAt_)  #176 (line in Coconut source)


_coconut_typevar_E_18 = _coconut.typing.TypeVar("_coconut_typevar_E_18", infer_variance=True)  #179 (line in Coconut source)

@_coconut_tco  #182 (line in Coconut source)
def takeWhile(pred: _coconut.typing.Callable[[_coconut_typevar_E_18], bool], v: Vector[_coconut_typevar_E_18]) -> Vector[_coconut_typevar_E_18]:  #179 (line in Coconut source)
    """
    takeWhile :: Manifest r e => (e -> Bool) -> Vector r e -> Vector r e
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(take)(_how_many(pred, v), v)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhile)  #179 (line in Coconut source)


_coconut_typevar_E_19 = _coconut.typing.TypeVar("_coconut_typevar_E_19", infer_variance=True)  #186 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def dropWhile(pred: _coconut.typing.Callable[[_coconut_typevar_E_19], bool], v: Vector[_coconut_typevar_E_19]) -> Vector[_coconut_typevar_E_19]:  #186 (line in Coconut source)
    """
    dropWhile :: Manifest r e => (e -> Bool) -> Vector r e -> Vector r e
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(drop)(_how_many(pred, v), v)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhile)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _how_many(pred: _coconut.typing.Callable[[T.Any], bool], v: _Any) -> int:  #193 (line in Coconut source)
    """How many elements at the start a condition holds for."""  #194 (line in Coconut source)
    return _coconut_tail_call_of(next)((i for i, x in enumerate(v.elements()) if not pred(x)), len(v))  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_how_many)  #193 (line in Coconut source)


_coconut_typevar_E_20 = _coconut.typing.TypeVar("_coconut_typevar_E_20", infer_variance=True)  #198 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def sslice(start: int, n: int, arr: Array[T.Any, _coconut_typevar_E_20]) -> Vector[_coconut_typevar_E_20]:  #198 (line in Coconut source)
    """
    sslice :: Stream r Ix1 e => Ix1 -> Sz1 -> Vector r e -> Vector DS e
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(stake)(n, sdrop(start, arr))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sslice)  #198 (line in Coconut source)


_coconut_typevar_E_21 = _coconut.typing.TypeVar("_coconut_typevar_E_21", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #208 (line in Coconut source)
def stake(n: int, arr: Array[T.Any, _coconut_typevar_E_21]) -> Vector[_coconut_typevar_E_21]:  #205 (line in Coconut source)
    """
    stake :: Stream r Ix1 e => Sz1 -> Vector r e -> Vector DS e
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: _coconut_iter_getitem(arr.elements(), _coconut.slice(None, max(0, n))))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stake)  #205 (line in Coconut source)


_coconut_typevar_E_22 = _coconut.typing.TypeVar("_coconut_typevar_E_22", infer_variance=True)  #212 (line in Coconut source)

@_coconut_tco  #215 (line in Coconut source)
def sdrop(n: int, arr: Array[T.Any, _coconut_typevar_E_22]) -> Vector[_coconut_typevar_E_22]:  #212 (line in Coconut source)
    """
    sdrop :: Stream r Ix1 e => Sz1 -> Vector r e -> Vector DS e
    """  #215 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: _coconut_iter_getitem(arr.elements(), _coconut.slice(max(0, n), None)))  #216 (line in Coconut source)


# Making vectors:


#: sempty :: Vector DS e
if not TYPE_CHECKING: _coconut_lazy_annotate_def(sdrop)  #212 (line in Coconut source)


sempty: Vector[T.Any] = streamed(lambda: ())  #223 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #223 (line in Coconut source)


_coconut_typevar_E_23 = _coconut.typing.TypeVar("_coconut_typevar_E_23", infer_variance=True)  #226 (line in Coconut source)

@_coconut_tco  #226 (line in Coconut source)
def ssingleton(x: _coconut_typevar_E_23) -> Vector[_coconut_typevar_E_23]:  #226 (line in Coconut source)
    return _coconut_tail_call_of(sfromList)((x,))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ssingleton)  #226 (line in Coconut source)


_coconut_typevar_E_24 = _coconut.typing.TypeVar("_coconut_typevar_E_24", infer_variance=True)  #229 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def cons(x: _coconut_typevar_E_24, v: Vector[_coconut_typevar_E_24]) -> Vector[_coconut_typevar_E_24]:  #229 (line in Coconut source)
    """
    cons :: (Size r, Load r Ix1 e) => e -> Vector r e -> Vector DL e
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(v.comp, len(v) + 1, lambda: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: (x,), lambda: v.elements()))))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cons)  #229 (line in Coconut source)


_coconut_typevar_E_25 = _coconut.typing.TypeVar("_coconut_typevar_E_25", infer_variance=True)  #236 (line in Coconut source)

@_coconut_tco  #239 (line in Coconut source)
def snoc(v: Vector[_coconut_typevar_E_25], x: _coconut_typevar_E_25) -> Vector[_coconut_typevar_E_25]:  #236 (line in Coconut source)
    """
    snoc :: (Size r, Load r Ix1 e) => Vector r e -> e -> Vector DL e
    """  #239 (line in Coconut source)
    return _coconut_tail_call_of(pushed)(v.comp, len(v) + 1, lambda: _coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: v.elements(), lambda: (x,)))))  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(snoc)  #236 (line in Coconut source)


_coconut_typevar_E_26 = _coconut.typing.TypeVar("_coconut_typevar_E_26", infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def sreplicate(n: int, x: _coconut_typevar_E_26) -> Vector[_coconut_typevar_E_26]:  #243 (line in Coconut source)
    return _coconut_tail_call_of(sgenerate)(n, const(x))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sreplicate)  #243 (line in Coconut source)


_coconut_typevar_E_27 = _coconut.typing.TypeVar("_coconut_typevar_E_27", infer_variance=True)  #246 (line in Coconut source)

@_coconut_tco  #249 (line in Coconut source)
def generate(comp: Comp, n: int, func: _coconut.typing.Callable[[int], _coconut_typevar_E_27]) -> Vector[_coconut_typevar_E_27]:  #246 (line in Coconut source)
    """
    generate :: Comp -> Sz1 -> (Ix1 -> e) -> Vector D e
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(pulled)(comp, n, func)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generate)  #246 (line in Coconut source)


_coconut_typevar_E_28 = _coconut.typing.TypeVar("_coconut_typevar_E_28", infer_variance=True)  #253 (line in Coconut source)

@_coconut_tco  #256 (line in Coconut source)
def sgenerate(n: int, func: _coconut.typing.Callable[[int], _coconut_typevar_E_28]) -> Vector[_coconut_typevar_E_28]:  #253 (line in Coconut source)
    """
    sgenerate :: Sz1 -> (Ix1 -> e) -> Vector DS e
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: map(func, _builtins.range(n)), sz=Sz(max(0, n)))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sgenerate)  #253 (line in Coconut source)


_coconut_typevar_E_29 = _coconut.typing.TypeVar("_coconut_typevar_E_29", infer_variance=True)  #260 (line in Coconut source)

@_coconut_tco  #264 (line in Coconut source)
def siterate(func: _coconut.typing.Callable[[_coconut_typevar_E_29], _coconut_typevar_E_29], x: _coconut_typevar_E_29) -> Vector[_coconut_typevar_E_29]:  #260 (line in Coconut source)
    """
    siterate :: (e -> e) -> e -> Vector DS e
    -- x, func(x), func(func(x)), and so on, without an end
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: iterate(func, x))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(siterate)  #260 (line in Coconut source)


_coconut_typevar_E_30 = _coconut.typing.TypeVar("_coconut_typevar_E_30", infer_variance=True)  #268 (line in Coconut source)

@_coconut_tco  #268 (line in Coconut source)
def siterateN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_E_30], _coconut_typevar_E_30], x: _coconut_typevar_E_30) -> Vector[_coconut_typevar_E_30]:  #268 (line in Coconut source)
    return _coconut_tail_call_of(stake)(n, siterate(func, x))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(siterateN)  #268 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #271 (line in Coconut source)
_coconut_typevar_E_31 = _coconut.typing.TypeVar("_coconut_typevar_E_31", infer_variance=True)  #271 (line in Coconut source)

@_coconut_tco  #274 (line in Coconut source)
def sunfoldr(func: _coconut.typing.Callable[[_coconut_typevar_S_0], Maybe[(_coconut.typing.Tuple[_coconut_typevar_E_31, _coconut_typevar_S_0])]], state: _coconut_typevar_S_0) -> Vector[_coconut_typevar_E_31]:  #271 (line in Coconut source)
    """
    sunfoldr :: (s -> Maybe (e, s)) -> s -> Vector DS e
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: unfold(lambda s: _pair(func(s)), state))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sunfoldr)  #271 (line in Coconut source)


if TYPE_CHECKING:  #278 (line in Coconut source)
    def _pair(step: Maybe[T.Any]) -> T.Any:  #278 (line in Coconut source)
        """unfold stops at None, rather than at Nothing."""  #278 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #278 (line in Coconut source)
            if _coconut.isinstance(step, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(step, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #278 (line in Coconut source)
                pass  #278 (line in Coconut source)
            else:  #278 (line in Coconut source)
                _coconut.match_must_be_total(step)  #278 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #282 (line in Coconut source)
        if _coconut.isinstance(step, Just):  #281 (line in Coconut source)
            pair = _coconut.data_fields_tuple(_coconut.fields_of(Just)(step))[0]  #281 (line in Coconut source)
            return pair  #281 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #282 (line in Coconut source)
        if _coconut.is_instance(step, _coconut_case_instance_0):  #282 (line in Coconut source)
            return None  #282 (line in Coconut source)


        raise _coconut.NotImplementedError  #278 (line in Coconut source)
else:  #278 (line in Coconut source)
    @_coconut_match_params('1 step', {"step": 'Maybe[T.Any]', "return": 'T.Any'})  #278 (line in Coconut source)
    def _pair(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #278 (line in Coconut source)
        """unfold stops at None, rather than at Nothing."""  #278 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #278 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #278 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #278 (line in Coconut source)
        if not _coconut_match_check_0:  #281 (line in Coconut source)
            if _coconut_match_args_len == 1:  #281 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #281 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #281 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #281 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #281 (line in Coconut source)
                        _coconut_match_set_name_pair = _coconut_match_temp_1[0]  #281 (line in Coconut source)
                        if not _coconut_match_kwargs:  #281 (line in Coconut source)
                            _coconut_match_check_0 = True  #281 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #281 (line in Coconut source)
                        _coconut_match_check_0 = None  #281 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #281 (line in Coconut source)
            if _coconut_match_check_0:  #281 (line in Coconut source)
                pair = _coconut_match_set_name_pair  #281 (line in Coconut source)

                return pair  #281 (line in Coconut source)

        if not _coconut_match_check_0:  #282 (line in Coconut source)
            if _coconut_match_args_len == 1:  #282 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #282 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #282 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #282 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #282 (line in Coconut source)
                        if not _coconut_match_kwargs:  #282 (line in Coconut source)
                            _coconut_match_check_0 = True  #282 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #282 (line in Coconut source)
                        _coconut_match_check_0 = None  #282 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #282 (line in Coconut source)
            if _coconut_match_check_0:  #282 (line in Coconut source)

                return None  #282 (line in Coconut source)



        if not _coconut_match_check_0:  #278 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _pair', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #278 (line in Coconut source)




_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #285 (line in Coconut source)
_coconut_typevar_E_32 = _coconut.typing.TypeVar("_coconut_typevar_E_32", infer_variance=True)  #285 (line in Coconut source)

@_coconut_tco  #289 (line in Coconut source)
def sunfoldrN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_S_1], Maybe[(_coconut.typing.Tuple[_coconut_typevar_E_32, _coconut_typevar_S_1])]], state: _coconut_typevar_S_1) -> Vector[_coconut_typevar_E_32]:  #285 (line in Coconut source)
    """
    sunfoldrN :: Sz1 -> (s -> Maybe (e, s)) -> s -> Vector DS e
    -- at most n elements
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(stake)(n, sunfoldr(func, state))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sunfoldrN)  #285 (line in Coconut source)


_coconut_typevar_S_2 = _coconut.typing.TypeVar("_coconut_typevar_S_2", infer_variance=True)  #293 (line in Coconut source)
_coconut_typevar_E_33 = _coconut.typing.TypeVar("_coconut_typevar_E_33", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #296 (line in Coconut source)
def sunfoldrExactN(n: int, func: _coconut.typing.Callable[[_coconut_typevar_S_2], (_coconut.typing.Tuple[_coconut_typevar_E_33, _coconut_typevar_S_2])], state: _coconut_typevar_S_2) -> Vector[_coconut_typevar_E_33]:  #293 (line in Coconut source)
    """
    sunfoldrExactN :: Sz1 -> (s -> (e, s)) -> s -> Vector DS e
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(sunfoldrN(n, lambda s: Just(func(s)), state).elements, sz=Sz(max(0, n)))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sunfoldrExactN)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def senumFromN(x: T.Any, n: int) -> Vector[T.Any]:  #300 (line in Coconut source)
    return _coconut_tail_call_of(senumFromStepN)(x, 1, n)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(senumFromN)  #300 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def senumFromStepN(x: T.Any, step: T.Any, n: int) -> Vector[T.Any]:  #303 (line in Coconut source)
    """
    senumFromStepN :: Num e => e -> e -> Sz1 -> Vector DS e
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(sgenerate)(n, lambda i: x + i * step)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(senumFromStepN)  #303 (line in Coconut source)


_coconut_typevar_E_34 = _coconut.typing.TypeVar("_coconut_typevar_E_34", infer_variance=True)  #310 (line in Coconut source)

@_coconut_tco  #310 (line in Coconut source)
def sappend(a: Vector[_coconut_typevar_E_34], b: Vector[_coconut_typevar_E_34]) -> Vector[_coconut_typevar_E_34]:  #310 (line in Coconut source)
    return _coconut_tail_call_of(sconcat)([a, b])  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sappend)  #310 (line in Coconut source)


_coconut_typevar_E_35 = _coconut.typing.TypeVar("_coconut_typevar_E_35", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #316 (line in Coconut source)
def sconcat(vs: _coconut.typing.Iterable[Vector[_coconut_typevar_E_35]]) -> Vector[_coconut_typevar_E_35]:  #313 (line in Coconut source)
    """
    sconcat :: Stream r Ix1 e => [Vector r e] -> Vector DS e
    """  #316 (line in Coconut source)
    _coconut_where_all__0 = reiterable(vs)  #318 (line in Coconut source)


    return _coconut_tail_call_of(streamed)(lambda: flatten((v.elements() for v in _coconut_where_all__0)))  #317 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sconcat)  #313 (line in Coconut source)


_coconut_typevar_E_36 = _coconut.typing.TypeVar("_coconut_typevar_E_36", infer_variance=True)  #321 (line in Coconut source)

@_coconut_tco  #324 (line in Coconut source)
def sfromList(xs: _coconut.typing.Iterable[_coconut_typevar_E_36]) -> Vector[_coconut_typevar_E_36]:  #321 (line in Coconut source)
    """
    sfromList :: [e] -> Vector DS e
    """  #324 (line in Coconut source)
    _coconut_where_again_0 = reiterable(xs)  #326 (line in Coconut source)


    return _coconut_tail_call_of(streamed)(lambda: _coconut_where_again_0)  #325 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfromList)  #321 (line in Coconut source)


_coconut_typevar_E_37 = _coconut.typing.TypeVar("_coconut_typevar_E_37", infer_variance=True)  #329 (line in Coconut source)

@_coconut_tco  #329 (line in Coconut source)
def sfromListN(n: int, xs: _coconut.typing.Iterable[_coconut_typevar_E_37]) -> Vector[_coconut_typevar_E_37]:  #329 (line in Coconut source)
    return _coconut_tail_call_of(stake)(n, sfromList(xs))  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfromListN)  #329 (line in Coconut source)


_coconut_typevar_E_38 = _coconut.typing.TypeVar("_coconut_typevar_E_38", infer_variance=True)  #332 (line in Coconut source)

@_coconut_tco  #335 (line in Coconut source)
def stoList(arr: Array[T.Any, _coconut_typevar_E_38]) -> T.List[_coconut_typevar_E_38]:  #332 (line in Coconut source)
    """
    stoList :: Stream r ix e => Array r ix e -> [e]
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(list)(arr.elements())  #336 (line in Coconut source)


# Making them with actions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(stoList)  #332 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _gathered(actions: T.Any) -> T.Any:  #342 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sfromList, traverse(ident, actions))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_gathered)  #342 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def sreplicateM(n: int, action: T.Any) -> T.Any:  #345 (line in Coconut source)
    """
    sreplicateM :: Monad m => Sz1 -> m e -> m (Vector DS e)
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_gathered)([action,] * n)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sreplicateM)  #345 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def sgenerateM(n: int, func: _coconut.typing.Callable[[int], T.Any]) -> T.Any:  #352 (line in Coconut source)
    """
    sgenerateM :: Monad m => Sz1 -> (Ix1 -> m e) -> m (Vector DS e)
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sfromList, traverse(func, list(_builtins.range(n))))  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sgenerateM)  #352 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def siterateNM(n: int, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #359 (line in Coconut source)
    """
    siterateNM :: Monad m => Sz1 -> (e -> m e) -> e -> m (Vector DS e)
    -- starts with what the action gives for x
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(sunfoldrExactNM)(n, lambda x: (fmap)(lambda y: (y, y), func(x)), x)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(siterateNM)  #359 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def sunfoldrM(func: _coconut.typing.Callable[[T.Any], T.Any], state: T.Any) -> T.Any:  #367 (line in Coconut source)
    """
    sunfoldrM :: Monad m => (s -> m (Maybe (e, s))) -> s -> m (Vector DS e)
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(_unfolded)(None, func, state, None)  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sunfoldrM)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def sunfoldrNM(n: int, func: _coconut.typing.Callable[[T.Any], T.Any], state: T.Any) -> T.Any:  #374 (line in Coconut source)
    """
    sunfoldrNM :: Monad m => Sz1 -> (s -> m (Maybe (e, s))) -> s -> m (Vector DS e)
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(_unfolded)(n, func, state, None)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sunfoldrNM)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def sunfoldrExactNM(n: int, func: _coconut.typing.Callable[[T.Any], T.Any], state: T.Any) -> T.Any:  #381 (line in Coconut source)
    """
    sunfoldrExactNM :: Monad m => Sz1 -> (s -> m (e, s)) -> s -> m (Vector DS e)
    """  #384 (line in Coconut source)
    return _coconut_tail_call_of(_unfolded)(n, lambda s: (fmap)(Just, func(s)), state, None)  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sunfoldrExactNM)  #381 (line in Coconut source)


if TYPE_CHECKING:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def _unfolded(left: _coconut.typing.Optional[int], func: _coconut.typing.Callable[[T.Any], T.Any], state: T.Any, found: T.Any) -> T.Any:  #388 (line in Coconut source)
        """found holds the elements so far, the last one first, as pairs."""  #388 (line in Coconut source)

        if left == 0:  #391 (line in Coconut source)
            return pure(_reversed(found))  #391 (line in Coconut source)
        return (bind)(func(state), (lambda step: (  #392 (line in Coconut source)
            pure(_reversed(found)) if step == nothing  #393 (line in Coconut source)
            else _unfolded(left and left - 1, func, step.x[1], (step.x[0], found)))))  #394 (line in Coconut source)


else:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    @_coconut_match_params('0 left, func, state, found', {"left": '_coconut.typing.Optional[int]', "func": '_coconut.typing.Callable[[T.Any], T.Any]', "state": 'T.Any', "found": 'T.Any', "return": 'T.Any'})  #388 (line in Coconut source)
    def _unfolded(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
        """found holds the elements so far, the last one first, as pairs."""  #388 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #388 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #388 (line in Coconut source)
        if not _coconut_match_check_1:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ((_coconut_match_args_len > 3) != ("found" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                if _coconut_match_args[0] == 0:  #391 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found")  #391 (line in Coconut source)
                    _coconut_match_set_name_found = _coconut_match_temp_4  #391 (line in Coconut source)
                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                        _coconut_match_check_1 = True  #391 (line in Coconut source)
            if _coconut_match_check_1:  #391 (line in Coconut source)
                found = _coconut_match_set_name_found  #391 (line in Coconut source)

                return _coconut_tail_call_of(pure)(_reversed(found))  #391 (line in Coconut source)

        if not _coconut_match_check_1:  #392 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #392 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("left" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("found" in _coconut_match_kwargs)):  #392 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("left")  #392 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("func")  #392 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("state")  #392 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("found")  #392 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_match_temp_5  #392 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_6  #392 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_temp_7  #392 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_8  #392 (line in Coconut source)
                if not _coconut_match_kwargs:  #392 (line in Coconut source)
                    _coconut_match_check_1 = True  #392 (line in Coconut source)
            if _coconut_match_check_1:  #392 (line in Coconut source)
                left = _coconut_match_set_name_left  #392 (line in Coconut source)
                func = _coconut_match_set_name_func  #392 (line in Coconut source)
                state = _coconut_match_set_name_state  #392 (line in Coconut source)
                found = _coconut_match_set_name_found  #392 (line in Coconut source)

                return _coconut_tail_call_of((bind))(func(state), (lambda step: (  #392 (line in Coconut source)
                    pure(_reversed(found)) if step == nothing  #393 (line in Coconut source)
                    else _unfolded(left and left - 1, func, step.x[1], (step.x[0], found)))))  #394 (line in Coconut source)



        if _coconut_match_check_1 is False:  #388 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unfolded', _coconut_match_args, _coconut_match_kwargs)  #388 (line in Coconut source)




@_coconut_tco  #398 (line in Coconut source)
def _reversed(found: T.Any) -> Vector[T.Any]:  #398 (line in Coconut source)
    return _coconut_tail_call_of(sfromList)(tuple(unfold(ident, found))[::-1])  #399 (line in Coconut source)


# Going through them:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reversed)  #398 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #405 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #405 (line in Coconut source)

@_coconut_tco  #408 (line in Coconut source)
def smap(func: _coconut.typing.Callable[[_coconut_typevar_A_0], _coconut_typevar_B_0], arr: Array[T.Any, _coconut_typevar_A_0]) -> Vector[_coconut_typevar_B_0]:  #405 (line in Coconut source)
    """
    smap :: Stream r ix a => (a -> b) -> Array r ix a -> Vector DS b
    """  #408 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: map(func, arr.elements()), sz=_known(arr))  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smap)  #405 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def _known(arr: _Any) -> _coconut.typing.Optional[Sz]:  #412 (line in Coconut source)
    if TYPE_CHECKING:  #412 (line in Coconut source)
        return arr._sz and Sz(arr._sz.totalElem)  #412 (line in Coconut source)
    else:  #412 (line in Coconut source)
        _coconut_tail_operand_0 = arr._sz  #412 (line in Coconut source)
        if not _coconut_tail_operand_0:  #412 (line in Coconut source)
            return _coconut_tail_operand_0  #412 (line in Coconut source)
        return _coconut_tail_call_of(Sz)(arr._sz.totalElem)  #412 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_known)  #412 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #415 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #415 (line in Coconut source)

@_coconut_tco  #418 (line in Coconut source)
def simap(func: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_1], _coconut_typevar_B_1], arr: Array[T.Any, _coconut_typevar_A_1]) -> Vector[_coconut_typevar_B_1]:  #415 (line in Coconut source)
    """
    simap :: Stream r ix a => (ix -> a -> b) -> Array r ix a -> Vector DS b
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: starmap(func, _indexed(arr)), sz=_known(arr))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simap)  #415 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def straverse(func: _coconut.typing.Callable[[T.Any], T.Any], arr: _Any) -> T.Any:  #422 (line in Coconut source)
    """
    straverse :: (Stream r ix a, Applicative f) => (a -> f b) -> Array r ix a -> f (Vector DS b)
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(sfromList, traverse(func, stoList(arr)))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(straverse)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def sitraverse(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arr: _Any) -> T.Any:  #429 (line in Coconut source)
    """
    sitraverse :: (Stream r ix a, Applicative f) => (ix -> a -> f b) -> Array r ix a -> f (Vector DS b)
    """  #432 (line in Coconut source)
    if TYPE_CHECKING:  #433 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(func(ix, x)) for [ix, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #433 (line in Coconut source)
    else:  #433 (line in Coconut source)
        @_coconut_tco  #433 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #433 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #433 (line in Coconut source)
            if TYPE_CHECKING:  #433 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut.unmatched  #433 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #433 (line in Coconut source)
                ix = _coconut.unmatched  #433 (line in Coconut source)
                x = _coconut.unmatched  #433 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #433 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #433 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #433 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #433 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #433 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
            _coconut_match_set_name_ix = _coconut_match_temp_9[0]  #433 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_9[1]  #433 (line in Coconut source)
            if _coconut_match_kwargs:  #433 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #433 (line in Coconut source)
            ix = _coconut_match_set_name_ix  #433 (line in Coconut source)
            x = _coconut_match_set_name_x  #433 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #433 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ix, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #433 (line in Coconut source)
            return _coconut_tail_call_of(func)(ix, x)  #433 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(sfromList, traverse((((lambda _coconut_lambda_arg_0: ([(func(ix, x)) for [ix, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), list(_indexed(arr))))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sitraverse)  #429 (line in Coconut source)


smapM = straverse  #436 (line in Coconut source)
simapM = sitraverse  #437 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def smapM_(func: _coconut.typing.Callable[[T.Any], T.Any], arr: _Any) -> T.Any:  #440 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, stoList(arr))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smapM_)  #440 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def simapM_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arr: _Any) -> T.Any:  #443 (line in Coconut source)
    if TYPE_CHECKING:  #444 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(ix, x)) for [ix, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #444 (line in Coconut source)
    else:  #444 (line in Coconut source)
        @_coconut_tco  #444 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #444 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #444 (line in Coconut source)
            if TYPE_CHECKING:  #444 (line in Coconut source)
                _coconut_match_set_name_ix = _coconut.unmatched  #444 (line in Coconut source)
                _coconut_match_set_name_x = _coconut.unmatched  #444 (line in Coconut source)
                ix = _coconut.unmatched  #444 (line in Coconut source)
                x = _coconut.unmatched  #444 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #444 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #444 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #444 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #444 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_args[0]  #444 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #444 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #444 (line in Coconut source)
            _coconut_match_set_name_ix = _coconut_match_temp_10[0]  #444 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_10[1]  #444 (line in Coconut source)
            if _coconut_match_kwargs:  #444 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((ix, x))', _coconut_match_args, _coconut_match_kwargs)  #444 (line in Coconut source)
            ix = _coconut_match_set_name_ix  #444 (line in Coconut source)
            x = _coconut_match_set_name_x  #444 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #444 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((ix, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)
            return _coconut_tail_call_of(func)(ix, x)  #444 (line in Coconut source)

    return _coconut_tail_call_of(mapM_)((((lambda _coconut_lambda_arg_0: ([(func(ix, x)) for [ix, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1)), list(_indexed(arr)))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simapM_)  #443 (line in Coconut source)


@_coconut_tco  #447 (line in Coconut source)
def sforM(arr: _Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #447 (line in Coconut source)
    return _coconut_tail_call_of(smapM)(func, arr)  #447 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sforM)  #447 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def siforM(arr: _Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #448 (line in Coconut source)
    return _coconut_tail_call_of(simapM)(func, arr)  #448 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(siforM)  #448 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def sforM_(arr: _Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #449 (line in Coconut source)
    return _coconut_tail_call_of(smapM_)(func, arr)  #449 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sforM_)  #449 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def siforM_(arr: _Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #450 (line in Coconut source)
    return _coconut_tail_call_of(simapM_)(func, arr)  #450 (line in Coconut source)


# Several at once, as far as all of them go:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(siforM_)  #450 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def szip(a: _Any, b: _Any) -> Vector[T.Any]:  #456 (line in Coconut source)
    """
    szip :: Vector r1 a -> Vector r2 b -> Vector DS (a, b)
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: _zip(a.elements(), b.elements()))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szip)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def szip3(a: _Any, b: _Any, c: _Any) -> Vector[T.Any]:  #463 (line in Coconut source)
    """
    szip3 :: Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector DS (a, b, c)
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: _zip(a.elements(), b.elements(), c.elements()))  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szip3)  #463 (line in Coconut source)


@_coconut_tco  #470 (line in Coconut source)
def szip4(a: _Any, b: _Any, c: _Any, d: _Any) -> Vector[T.Any]:  #470 (line in Coconut source)
    """
    szip4 :: Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> Vector DS (a, b, c, d)
    """  #473 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: _zip(a.elements(), b.elements(), c.elements(), d.elements()))  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szip4)  #470 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def szip5(a: _Any, b: _Any, c: _Any, d: _Any, e: _Any) -> Vector[T.Any]:  #477 (line in Coconut source)
    """
    szip5 :: Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> Vector r5 e -> Vector DS (a, b, c, d, e)
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(  #481 (line in Coconut source)
        lambda: _zip(a.elements(), b.elements(), c.elements(), d.elements(), e.elements()))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szip5)  #477 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def szip6(a: _Any, b: _Any, c: _Any, d: _Any, e: _Any, f: _Any) -> Vector[T.Any]:  #486 (line in Coconut source)
    """
    szip6 :: Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> Vector r5 e -> Vector r6 f -> Vector DS (a, b, c, d, e, f)
    """  #489 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(  #490 (line in Coconut source)
        lambda: _zip(  #491 (line in Coconut source)
            a.elements(),  #492 (line in Coconut source)
            b.elements(),  #493 (line in Coconut source)
            c.elements(),  #494 (line in Coconut source)
            d.elements(),  #495 (line in Coconut source)
            e.elements(),  #496 (line in Coconut source)
            f.elements()))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szip6)  #486 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def szipWith(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any) -> Vector[T.Any]:  #502 (line in Coconut source)
    """
    szipWith :: (a -> b -> z) -> Vector r1 a -> Vector r2 b -> Vector DS z
    """  #505 (line in Coconut source)
    return _coconut_tail_call_of(smap)(lambda xs: func(*xs), szip(a, b))  #506 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith)  #502 (line in Coconut source)


@_coconut_tco  #509 (line in Coconut source)
def sizipWith(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any) -> Vector[T.Any]:  #509 (line in Coconut source)
    return _coconut_tail_call_of(simap)(lambda i, xs: func(i, *xs), szip(a, b))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith)  #509 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def szipWithM(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any) -> T.Any:  #513 (line in Coconut source)
    """
    szipWithM :: Monad m => (a -> b -> m z) -> Vector r1 a -> Vector r2 b -> m (Vector DS z)
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(smapM)(lambda xs: func(*xs), szip(a, b))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWithM)  #513 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def sizipWithM(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any) -> T.Any:  #520 (line in Coconut source)
    return _coconut_tail_call_of(simapM)(lambda i, xs: func(i, *xs), szip(a, b))  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWithM)  #520 (line in Coconut source)


@_coconut_tco  #524 (line in Coconut source)
def szipWithM_(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any) -> T.Any:  #524 (line in Coconut source)
    return _coconut_tail_call_of(smapM_)(lambda xs: func(*xs), szip(a, b))  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWithM_)  #524 (line in Coconut source)


@_coconut_tco  #528 (line in Coconut source)
def sizipWithM_(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any) -> T.Any:  #528 (line in Coconut source)
    return _coconut_tail_call_of(simapM_)(lambda i, xs: func(i, *xs), szip(a, b))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWithM_)  #528 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def szipWith3(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any) -> Vector[T.Any]:  #532 (line in Coconut source)
    """
    szipWith3 :: (a -> b -> c -> z) -> Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector DS z
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of(smap)(lambda xs: func(*xs), szip3(a, b, c))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith3)  #532 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def sizipWith3(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any) -> Vector[T.Any]:  #539 (line in Coconut source)
    return _coconut_tail_call_of(simap)(lambda i, xs: func(i, *xs), szip3(a, b, c))  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith3)  #539 (line in Coconut source)


@_coconut_tco  #543 (line in Coconut source)
def szipWith3M(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any) -> T.Any:  #543 (line in Coconut source)
    """
    szipWith3M :: Monad m => (a -> b -> c -> m z) -> Vector r1 a -> Vector r2 b -> Vector r3 c -> m (Vector DS z)
    """  #546 (line in Coconut source)
    return _coconut_tail_call_of(smapM)(lambda xs: func(*xs), szip3(a, b, c))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith3M)  #543 (line in Coconut source)


@_coconut_tco  #550 (line in Coconut source)
def sizipWith3M(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any) -> T.Any:  #550 (line in Coconut source)
    return _coconut_tail_call_of(simapM)(lambda i, xs: func(i, *xs), szip3(a, b, c))  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith3M)  #550 (line in Coconut source)


@_coconut_tco  #554 (line in Coconut source)
def szipWith3M_(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any) -> T.Any:  #554 (line in Coconut source)
    return _coconut_tail_call_of(smapM_)(lambda xs: func(*xs), szip3(a, b, c))  #555 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith3M_)  #554 (line in Coconut source)


@_coconut_tco  #558 (line in Coconut source)
def sizipWith3M_(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any) -> T.Any:  #558 (line in Coconut source)
    return _coconut_tail_call_of(simapM_)(lambda i, xs: func(i, *xs), szip3(a, b, c))  #559 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith3M_)  #558 (line in Coconut source)


@_coconut_tco  #562 (line in Coconut source)
def szipWith4(  #562 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #563 (line in Coconut source)
    a: _Any,  #564 (line in Coconut source)
    b: _Any,  #565 (line in Coconut source)
    c: _Any,  #566 (line in Coconut source)
    d: _Any  #567 (line in Coconut source)
    ) -> Vector[T.Any]:  #568 (line in Coconut source)
    """
    szipWith4 :: (a -> b -> c -> d -> z) -> Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> Vector DS z
    """  #571 (line in Coconut source)
    return _coconut_tail_call_of(smap)(lambda xs: func(*xs), szip4(a, b, c, d))  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith4)  #562 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def sizipWith4(  #575 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #576 (line in Coconut source)
    a: _Any,  #577 (line in Coconut source)
    b: _Any,  #578 (line in Coconut source)
    c: _Any,  #579 (line in Coconut source)
    d: _Any  #580 (line in Coconut source)
    ) -> Vector[T.Any]:  #581 (line in Coconut source)
    return _coconut_tail_call_of(simap)(lambda i, xs: func(i, *xs), szip4(a, b, c, d))  #582 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith4)  #575 (line in Coconut source)


@_coconut_tco  #585 (line in Coconut source)
def szipWith4M(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any, d: _Any) -> T.Any:  #585 (line in Coconut source)
    """
    szipWith4M :: Monad m => (a -> b -> c -> d -> m z) -> Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> m (Vector DS z)
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(smapM)(lambda xs: func(*xs), szip4(a, b, c, d))  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith4M)  #585 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def sizipWith4M(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any, d: _Any) -> T.Any:  #592 (line in Coconut source)
    return _coconut_tail_call_of(simapM)(lambda i, xs: func(i, *xs), szip4(a, b, c, d))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith4M)  #592 (line in Coconut source)


@_coconut_tco  #596 (line in Coconut source)
def szipWith4M_(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any, d: _Any) -> T.Any:  #596 (line in Coconut source)
    return _coconut_tail_call_of(smapM_)(lambda xs: func(*xs), szip4(a, b, c, d))  #597 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith4M_)  #596 (line in Coconut source)


@_coconut_tco  #600 (line in Coconut source)
def sizipWith4M_(func: _coconut.typing.Callable[..., T.Any], a: _Any, b: _Any, c: _Any, d: _Any) -> T.Any:  #600 (line in Coconut source)
    return _coconut_tail_call_of(simapM_)(lambda i, xs: func(i, *xs), szip4(a, b, c, d))  #601 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith4M_)  #600 (line in Coconut source)


@_coconut_tco  #604 (line in Coconut source)
def szipWith5(  #604 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #605 (line in Coconut source)
    a: _Any,  #606 (line in Coconut source)
    b: _Any,  #607 (line in Coconut source)
    c: _Any,  #608 (line in Coconut source)
    d: _Any,  #609 (line in Coconut source)
    e: _Any  #610 (line in Coconut source)
    ) -> Vector[T.Any]:  #611 (line in Coconut source)
    """
    szipWith5 :: (a -> b -> c -> d -> e -> z) -> Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> Vector r5 e -> Vector DS z
    """  #614 (line in Coconut source)
    return _coconut_tail_call_of(smap)(lambda xs: func(*xs), szip5(a, b, c, d, e))  #615 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith5)  #604 (line in Coconut source)


@_coconut_tco  #618 (line in Coconut source)
def sizipWith5(  #618 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #619 (line in Coconut source)
    a: _Any,  #620 (line in Coconut source)
    b: _Any,  #621 (line in Coconut source)
    c: _Any,  #622 (line in Coconut source)
    d: _Any,  #623 (line in Coconut source)
    e: _Any  #624 (line in Coconut source)
    ) -> Vector[T.Any]:  #625 (line in Coconut source)
    return _coconut_tail_call_of(simap)(lambda i, xs: func(i, *xs), szip5(a, b, c, d, e))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith5)  #618 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def szipWith5M(  #629 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #630 (line in Coconut source)
    a: _Any,  #631 (line in Coconut source)
    b: _Any,  #632 (line in Coconut source)
    c: _Any,  #633 (line in Coconut source)
    d: _Any,  #634 (line in Coconut source)
    e: _Any  #635 (line in Coconut source)
    ) -> T.Any:  #636 (line in Coconut source)
    """
    szipWith5M :: Monad m => (a -> b -> c -> d -> e -> m z) -> Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> Vector r5 e -> m (Vector DS z)
    """  #639 (line in Coconut source)
    return _coconut_tail_call_of(smapM)(lambda xs: func(*xs), szip5(a, b, c, d, e))  #640 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith5M)  #629 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def sizipWith5M(  #643 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #644 (line in Coconut source)
    a: _Any,  #645 (line in Coconut source)
    b: _Any,  #646 (line in Coconut source)
    c: _Any,  #647 (line in Coconut source)
    d: _Any,  #648 (line in Coconut source)
    e: _Any  #649 (line in Coconut source)
    ) -> T.Any:  #650 (line in Coconut source)
    return _coconut_tail_call_of(simapM)(lambda i, xs: func(i, *xs), szip5(a, b, c, d, e))  #651 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith5M)  #643 (line in Coconut source)


@_coconut_tco  #654 (line in Coconut source)
def szipWith5M_(  #654 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #655 (line in Coconut source)
    a: _Any,  #656 (line in Coconut source)
    b: _Any,  #657 (line in Coconut source)
    c: _Any,  #658 (line in Coconut source)
    d: _Any,  #659 (line in Coconut source)
    e: _Any  #660 (line in Coconut source)
    ) -> T.Any:  #661 (line in Coconut source)
    return _coconut_tail_call_of(smapM_)(lambda xs: func(*xs), szip5(a, b, c, d, e))  #662 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith5M_)  #654 (line in Coconut source)


@_coconut_tco  #665 (line in Coconut source)
def sizipWith5M_(  #665 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #666 (line in Coconut source)
    a: _Any,  #667 (line in Coconut source)
    b: _Any,  #668 (line in Coconut source)
    c: _Any,  #669 (line in Coconut source)
    d: _Any,  #670 (line in Coconut source)
    e: _Any  #671 (line in Coconut source)
    ) -> T.Any:  #672 (line in Coconut source)
    return _coconut_tail_call_of(simapM_)(lambda i, xs: func(i, *xs), szip5(a, b, c, d, e))  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith5M_)  #665 (line in Coconut source)


@_coconut_tco  #676 (line in Coconut source)
def szipWith6(  #676 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #677 (line in Coconut source)
    a: _Any,  #678 (line in Coconut source)
    b: _Any,  #679 (line in Coconut source)
    c: _Any,  #680 (line in Coconut source)
    d: _Any,  #681 (line in Coconut source)
    e: _Any,  #682 (line in Coconut source)
    f: _Any  #683 (line in Coconut source)
    ) -> Vector[T.Any]:  #684 (line in Coconut source)
    """
    szipWith6 :: (a -> b -> c -> d -> e -> f -> z) -> Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> Vector r5 e -> Vector r6 f -> Vector DS z
    """  #687 (line in Coconut source)
    return _coconut_tail_call_of(smap)(lambda xs: func(*xs), szip6(a, b, c, d, e, f))  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith6)  #676 (line in Coconut source)


@_coconut_tco  #691 (line in Coconut source)
def sizipWith6(  #691 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #692 (line in Coconut source)
    a: _Any,  #693 (line in Coconut source)
    b: _Any,  #694 (line in Coconut source)
    c: _Any,  #695 (line in Coconut source)
    d: _Any,  #696 (line in Coconut source)
    e: _Any,  #697 (line in Coconut source)
    f: _Any  #698 (line in Coconut source)
    ) -> Vector[T.Any]:  #699 (line in Coconut source)
    return _coconut_tail_call_of(simap)(lambda i, xs: func(i, *xs), szip6(a, b, c, d, e, f))  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith6)  #691 (line in Coconut source)


@_coconut_tco  #703 (line in Coconut source)
def szipWith6M(  #703 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #704 (line in Coconut source)
    a: _Any,  #705 (line in Coconut source)
    b: _Any,  #706 (line in Coconut source)
    c: _Any,  #707 (line in Coconut source)
    d: _Any,  #708 (line in Coconut source)
    e: _Any,  #709 (line in Coconut source)
    f: _Any  #710 (line in Coconut source)
    ) -> T.Any:  #711 (line in Coconut source)
    """
    szipWith6M :: Monad m => (a -> b -> c -> d -> e -> f -> m z) -> Vector r1 a -> Vector r2 b -> Vector r3 c -> Vector r4 d -> Vector r5 e -> Vector r6 f -> m (Vector DS z)
    """  #714 (line in Coconut source)
    return _coconut_tail_call_of(smapM)(lambda xs: func(*xs), szip6(a, b, c, d, e, f))  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith6M)  #703 (line in Coconut source)


@_coconut_tco  #718 (line in Coconut source)
def sizipWith6M(  #718 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #719 (line in Coconut source)
    a: _Any,  #720 (line in Coconut source)
    b: _Any,  #721 (line in Coconut source)
    c: _Any,  #722 (line in Coconut source)
    d: _Any,  #723 (line in Coconut source)
    e: _Any,  #724 (line in Coconut source)
    f: _Any  #725 (line in Coconut source)
    ) -> T.Any:  #726 (line in Coconut source)
    return _coconut_tail_call_of(simapM)(lambda i, xs: func(i, *xs), szip6(a, b, c, d, e, f))  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith6M)  #718 (line in Coconut source)


@_coconut_tco  #730 (line in Coconut source)
def szipWith6M_(  #730 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #731 (line in Coconut source)
    a: _Any,  #732 (line in Coconut source)
    b: _Any,  #733 (line in Coconut source)
    c: _Any,  #734 (line in Coconut source)
    d: _Any,  #735 (line in Coconut source)
    e: _Any,  #736 (line in Coconut source)
    f: _Any  #737 (line in Coconut source)
    ) -> T.Any:  #738 (line in Coconut source)
    return _coconut_tail_call_of(smapM_)(lambda xs: func(*xs), szip6(a, b, c, d, e, f))  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(szipWith6M_)  #730 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def sizipWith6M_(  #742 (line in Coconut source)
    func: _coconut.typing.Callable[..., T.Any],  #743 (line in Coconut source)
    a: _Any,  #744 (line in Coconut source)
    b: _Any,  #745 (line in Coconut source)
    c: _Any,  #746 (line in Coconut source)
    d: _Any,  #747 (line in Coconut source)
    e: _Any,  #748 (line in Coconut source)
    f: _Any  #749 (line in Coconut source)
    ) -> T.Any:  #750 (line in Coconut source)
    return _coconut_tail_call_of(simapM_)(lambda i, xs: func(i, *xs), szip6(a, b, c, d, e, f))  #751 (line in Coconut source)


# Leaving some out:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizipWith6M_)  #742 (line in Coconut source)


_coconut_typevar_E_39 = _coconut.typing.TypeVar("_coconut_typevar_E_39", infer_variance=True)  #757 (line in Coconut source)

@_coconut_tco  #760 (line in Coconut source)
def sfilter(pred: _coconut.typing.Callable[[_coconut_typevar_E_39], bool], arr: Array[T.Any, _coconut_typevar_E_39]) -> Vector[_coconut_typevar_E_39]:  #757 (line in Coconut source)
    """
    sfilter :: Stream r ix e => (e -> Bool) -> Array r ix e -> Vector DS e
    """  #760 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: filter(pred, arr.elements()))  #761 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfilter)  #757 (line in Coconut source)


_coconut_typevar_E_40 = _coconut.typing.TypeVar("_coconut_typevar_E_40", infer_variance=True)  #764 (line in Coconut source)

@_coconut_tco  #767 (line in Coconut source)
def sifilter(pred: _coconut.typing.Callable[[T.Any, _coconut_typevar_E_40], bool], arr: Array[T.Any, _coconut_typevar_E_40]) -> Vector[_coconut_typevar_E_40]:  #764 (line in Coconut source)
    """
    sifilter :: Stream r ix e => (ix -> e -> Bool) -> Array r ix e -> Vector DS e
    """  #767 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: (x for ix, x in _indexed(arr) if pred(ix, x)))  #768 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sifilter)  #764 (line in Coconut source)


@_coconut_tco  #771 (line in Coconut source)
def sfilterM(pred: _coconut.typing.Callable[[T.Any], T.Any], arr: _Any) -> T.Any:  #771 (line in Coconut source)
    """
    sfilterM :: (Stream r ix e, Applicative f) => (e -> f Bool) -> Array r ix e -> f (Vector DS e)
    """  #774 (line in Coconut source)
    return _coconut_tail_call_of(sifilterM)(lambda _, x: pred(x), arr)  #775 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfilterM)  #771 (line in Coconut source)


@_coconut_tco  #778 (line in Coconut source)
def sifilterM(pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arr: _Any) -> T.Any:  #778 (line in Coconut source)
    """
    sifilterM :: (Stream r ix e, Applicative f) => (ix -> e -> f Bool) -> Array r ix e -> f (Vector DS e)
    """  #781 (line in Coconut source)
    return _coconut_tail_call_of(simapMaybeM)(  #782 (line in Coconut source)
        lambda ix, x: (fmap)(lambda kept: Just(x) if kept else nothing, pred(ix, x)), arr)  #783 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sifilterM)  #778 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #787 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #787 (line in Coconut source)

@_coconut_tco  #790 (line in Coconut source)
def smapMaybe(func: _coconut.typing.Callable[[_coconut_typevar_A_2], Maybe[_coconut_typevar_B_2]], arr: Array[T.Any, _coconut_typevar_A_2]) -> Vector[_coconut_typevar_B_2]:  #787 (line in Coconut source)
    """
    smapMaybe :: Stream r ix a => (a -> Maybe b) -> Array r ix a -> Vector DS b
    """  #790 (line in Coconut source)
    return _coconut_tail_call_of(scatMaybes)(smap(func, arr))  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smapMaybe)  #787 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #794 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #794 (line in Coconut source)

@_coconut_tco  #797 (line in Coconut source)
def simapMaybe(func: _coconut.typing.Callable[[T.Any, _coconut_typevar_A_3], Maybe[_coconut_typevar_B_3]], arr: Array[T.Any, _coconut_typevar_A_3]) -> Vector[_coconut_typevar_B_3]:  #794 (line in Coconut source)
    """
    simapMaybe :: Stream r ix a => (ix -> a -> Maybe b) -> Array r ix a -> Vector DS b
    """  #797 (line in Coconut source)
    return _coconut_tail_call_of(scatMaybes)(simap(func, arr))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simapMaybe)  #794 (line in Coconut source)


_coconut_typevar_E_41 = _coconut.typing.TypeVar("_coconut_typevar_E_41", infer_variance=True)  #801 (line in Coconut source)

@_coconut_tco  #804 (line in Coconut source)
def scatMaybes(arr: Array[T.Any, Maybe[_coconut_typevar_E_41]]) -> Vector[_coconut_typevar_E_41]:  #801 (line in Coconut source)
    """
    scatMaybes :: Stream r ix (Maybe a) => Array r ix (Maybe a) -> Vector DS a
    """  #804 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: (T.cast(T.Any, x).x for x in arr.elements() if x != nothing))  #805 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scatMaybes)  #801 (line in Coconut source)


@_coconut_tco  #808 (line in Coconut source)
def smapMaybeM(func: _coconut.typing.Callable[[T.Any], T.Any], arr: _Any) -> T.Any:  #808 (line in Coconut source)
    """
    smapMaybeM :: (Stream r ix a, Applicative f) => (a -> f (Maybe b)) -> Array r ix a -> f (Vector DS b)
    """  #811 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(scatMaybes, straverse(func, arr))  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(smapMaybeM)  #808 (line in Coconut source)


@_coconut_tco  #815 (line in Coconut source)
def simapMaybeM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arr: _Any) -> T.Any:  #815 (line in Coconut source)
    """
    simapMaybeM :: (Stream r ix a, Applicative f) => (ix -> a -> f (Maybe b)) -> Array r ix a -> f (Vector DS b)
    """  #818 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(scatMaybes, sitraverse(func, arr))  #819 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(simapMaybeM)  #815 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #825 (line in Coconut source)
_coconut_typevar_E_42 = _coconut.typing.TypeVar("_coconut_typevar_E_42", infer_variance=True)  #825 (line in Coconut source)

@_coconut_tco  #828 (line in Coconut source)
def sfoldl(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_E_42], _coconut_typevar_A_4], acc: _coconut_typevar_A_4, arr: Array[T.Any, _coconut_typevar_E_42]) -> _coconut_typevar_A_4:  #825 (line in Coconut source)
    """
    sfoldl :: Stream r ix e => (a -> e -> a) -> a -> Array r ix e -> a
    """  #828 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(func, arr.elements(), acc)  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfoldl)  #825 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #832 (line in Coconut source)
_coconut_typevar_E_43 = _coconut.typing.TypeVar("_coconut_typevar_E_43", infer_variance=True)  #832 (line in Coconut source)

@_coconut_tco  #835 (line in Coconut source)
def sifoldl(func: _coconut.typing.Callable[[_coconut_typevar_A_5, T.Any, _coconut_typevar_E_43], _coconut_typevar_A_5], acc: _coconut_typevar_A_5, arr: Array[T.Any, _coconut_typevar_E_43]) -> _coconut_typevar_A_5:  #832 (line in Coconut source)
    """
    sifoldl :: Stream r ix e => (a -> ix -> e -> a) -> a -> Array r ix e -> a
    """  #835 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(lambda x, found: func(x, *T.cast(T.Any, found)), _indexed(arr), acc)  #836 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sifoldl)  #832 (line in Coconut source)


@_coconut_tco  #839 (line in Coconut source)
def sfoldlM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, arr: _Any) -> T.Any:  #839 (line in Coconut source)
    """
    sfoldlM :: (Stream r ix e, Monad m) => (a -> e -> m a) -> a -> Array r ix e -> m a
    """  #842 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(func, acc, stoList(arr))  #843 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfoldlM)  #839 (line in Coconut source)


@_coconut_tco  #846 (line in Coconut source)
def sifoldlM(func: _coconut.typing.Callable[..., T.Any], acc: T.Any, arr: _Any) -> T.Any:  #846 (line in Coconut source)
    """
    sifoldlM :: (Stream r ix e, Monad m) => (a -> ix -> e -> m a) -> a -> Array r ix e -> m a
    """  #849 (line in Coconut source)
    return _coconut_tail_call_of(_foldM)(lambda x, found: func(x, *T.cast(T.Any, found)), acc, list(_indexed(arr)))  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sifoldlM)  #846 (line in Coconut source)


@_coconut_tco  #853 (line in Coconut source)
def sfoldlM_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], acc: T.Any, arr: _Any) -> T.Any:  #853 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(sfoldlM(func, acc, arr), pure(()))  #854 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfoldlM_)  #853 (line in Coconut source)


@_coconut_tco  #857 (line in Coconut source)
def sifoldlM_(func: _coconut.typing.Callable[..., T.Any], acc: T.Any, arr: _Any) -> T.Any:  #857 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(sifoldlM(func, acc, arr), pure(()))  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sifoldlM_)  #857 (line in Coconut source)


def _some(arr: _Any) -> T.List[T.Any]:  #861 (line in Coconut source)
    found = stoList(arr)  #862 (line in Coconut source)
    if not found:  #863 (line in Coconut source)
        raise SizeEmptyException(Sz(0))  #864 (line in Coconut source)
    return found  #865 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some)  #861 (line in Coconut source)


_coconut_typevar_E_44 = _coconut.typing.TypeVar("_coconut_typevar_E_44", infer_variance=True)  #868 (line in Coconut source)

@_coconut_tco  #871 (line in Coconut source)
def sfoldl1_(func: _coconut.typing.Callable[[_coconut_typevar_E_44, _coconut_typevar_E_44], _coconut_typevar_E_44], arr: Array[T.Any, _coconut_typevar_E_44]) -> _coconut_typevar_E_44:  #868 (line in Coconut source)
    """
    sfoldl1' :: Stream r ix e => (e -> e -> e) -> Array r ix e -> e
    """  #871 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(func, _some(arr))  #872 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfoldl1_)  #868 (line in Coconut source)


@_coconut_tco  #875 (line in Coconut source)
def sfoldl1M(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arr: _Any) -> T.Any:  #875 (line in Coconut source)
    """
    sfoldl1M :: (Stream r ix e, MonadThrow m) => (e -> e -> m e) -> Array r ix e -> m e
    """  #878 (line in Coconut source)
    return _coconut_tail_call_of((bind))(throwing(_some)(arr), (lambda xs: _foldM(func, xs[0], xs[1:])))  #879 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfoldl1M)  #875 (line in Coconut source)


@_coconut_tco  #882 (line in Coconut source)
def sfoldl1M_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], arr: _Any) -> T.Any:  #882 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(sfoldl1M(func, arr), pure(()))  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sfoldl1M_)  #882 (line in Coconut source)


@_coconut_tco  #886 (line in Coconut source)
def sor(arr: Array[T.Any, bool]) -> bool:  #886 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(arr.elements())  #886 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sor)  #886 (line in Coconut source)


@_coconut_tco  #887 (line in Coconut source)
def sand(arr: Array[T.Any, bool]) -> bool:  #887 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(arr.elements())  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sand)  #887 (line in Coconut source)


_coconut_typevar_E_45 = _coconut.typing.TypeVar("_coconut_typevar_E_45", infer_variance=True)  #890 (line in Coconut source)

@_coconut_tco  #893 (line in Coconut source)
def sany(pred: _coconut.typing.Callable[[_coconut_typevar_E_45], bool], arr: Array[T.Any, _coconut_typevar_E_45]) -> bool:  #890 (line in Coconut source)
    """
    sany :: Stream r ix e => (e -> Bool) -> Array r ix e -> Bool
    """  #893 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.any)(map(pred, arr.elements()))  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sany)  #890 (line in Coconut source)


_coconut_typevar_E_46 = _coconut.typing.TypeVar("_coconut_typevar_E_46", infer_variance=True)  #897 (line in Coconut source)

@_coconut_tco  #900 (line in Coconut source)
def sall(pred: _coconut.typing.Callable[[_coconut_typevar_E_46], bool], arr: Array[T.Any, _coconut_typevar_E_46]) -> bool:  #897 (line in Coconut source)
    """
    sall :: Stream r ix e => (e -> Bool) -> Array r ix e -> Bool
    """  #900 (line in Coconut source)
    return _coconut_tail_call_of(_builtins.all)(map(pred, arr.elements()))  #901 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sall)  #897 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def ssum(arr: _Any) -> T.Any:  #904 (line in Coconut source)
    return _coconut_tail_call_of(sfoldl)((_coconut.operator.add), 0, arr)  #904 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ssum)  #904 (line in Coconut source)


@_coconut_tco  #905 (line in Coconut source)
def sproduct(arr: _Any) -> T.Any:  #905 (line in Coconut source)
    return _coconut_tail_call_of(sfoldl)((_coconut.operator.mul), 1, arr)  #905 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(sproduct)  #905 (line in Coconut source)


@_coconut_tco  #906 (line in Coconut source)
def smaximum_(arr: _Any) -> T.Any:  #906 (line in Coconut source)
    return _coconut_tail_call_of(max)(_some(arr))  #906 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(smaximum_)  #906 (line in Coconut source)


@_coconut_tco  #907 (line in Coconut source)
def sminimum_(arr: _Any) -> T.Any:  #907 (line in Coconut source)
    return _coconut_tail_call_of(min)(_some(arr))  #907 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sminimum_)  #907 (line in Coconut source)


smaximumM = throwing(smaximum_)  #910 (line in Coconut source)
sminimumM = throwing(sminimum_)  #911 (line in Coconut source)


# Scans:


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #917 (line in Coconut source)
_coconut_typevar_E_47 = _coconut.typing.TypeVar("_coconut_typevar_E_47", infer_variance=True)  #917 (line in Coconut source)

@_coconut_tco  #921 (line in Coconut source)
def sprescanl(func: _coconut.typing.Callable[[_coconut_typevar_A_6, _coconut_typevar_E_47], _coconut_typevar_A_6], acc: _coconut_typevar_A_6, arr: Array[T.Any, _coconut_typevar_E_47]) -> Vector[_coconut_typevar_A_6]:  #917 (line in Coconut source)
    """
    sprescanl :: Stream r ix e => (a -> e -> a) -> a -> Array r ix e -> Vector DS a
    -- without the last result
    """  #921 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: map(_done, scan(func, arr.elements(), acc), arr.elements()))  #922 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sprescanl)  #917 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #925 (line in Coconut source)
_coconut_typevar_E_48 = _coconut.typing.TypeVar("_coconut_typevar_E_48", infer_variance=True)  #925 (line in Coconut source)

@_coconut_tco  #929 (line in Coconut source)
def spostscanl(func: _coconut.typing.Callable[[_coconut_typevar_A_7, _coconut_typevar_E_48], _coconut_typevar_A_7], acc: _coconut_typevar_A_7, arr: Array[T.Any, _coconut_typevar_E_48]) -> Vector[_coconut_typevar_A_7]:  #925 (line in Coconut source)
    """
    spostscanl :: Stream r ix e => (a -> e -> a) -> a -> Array r ix e -> Vector DS a
    -- without what it starts with
    """  #929 (line in Coconut source)
    return _coconut_tail_call_of(sdrop)(1, sscanl(func, acc, arr))  #930 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spostscanl)  #925 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #933 (line in Coconut source)
_coconut_typevar_C_0 = _coconut.typing.TypeVar("_coconut_typevar_C_0", infer_variance=True)  #933 (line in Coconut source)
_coconut_typevar_E_49 = _coconut.typing.TypeVar("_coconut_typevar_E_49", infer_variance=True)  #933 (line in Coconut source)

@_coconut_tco  #940 (line in Coconut source)
def spostscanlAcc(  #933 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_C_0, _coconut_typevar_E_49], (_coconut.typing.Tuple[_coconut_typevar_A_8, _coconut_typevar_C_0])],  #934 (line in Coconut source)
    acc: _coconut_typevar_C_0,  #935 (line in Coconut source)
    arr: Array[T.Any, _coconut_typevar_E_49]  #936 (line in Coconut source)
    ) -> Vector[_coconut_typevar_A_8]:  #937 (line in Coconut source)
    """
    spostscanlAcc :: Stream r ix e => (c -> e -> (a, c)) -> c -> Array r ix e -> Vector DS a
    """  #940 (line in Coconut source)
    return _coconut_tail_call_of(smap)(_coconut.operator.itemgetter((0)), spostscanl(  #941 (line in Coconut source)
        (lambda last, x: func(last[1], x)), T.cast(T.Any, (None, acc)), arr))  #942 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spostscanlAcc)  #933 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #946 (line in Coconut source)
_coconut_typevar_E_50 = _coconut.typing.TypeVar("_coconut_typevar_E_50", infer_variance=True)  #946 (line in Coconut source)

@_coconut_tco  #949 (line in Coconut source)
def sscanl(func: _coconut.typing.Callable[[_coconut_typevar_A_9, _coconut_typevar_E_50], _coconut_typevar_A_9], acc: _coconut_typevar_A_9, arr: Array[T.Any, _coconut_typevar_E_50]) -> Vector[_coconut_typevar_A_9]:  #946 (line in Coconut source)
    """
    sscanl :: Stream r ix e => (a -> e -> a) -> a -> Array r ix e -> Vector DS a
    """  #949 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: scan(func, arr.elements(), acc))  #950 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sscanl)  #946 (line in Coconut source)


_coconut_typevar_E_51 = _coconut.typing.TypeVar("_coconut_typevar_E_51", infer_variance=True)  #953 (line in Coconut source)

@_coconut_tco  #956 (line in Coconut source)
def sscanl1(func: _coconut.typing.Callable[[_coconut_typevar_E_51, _coconut_typevar_E_51], _coconut_typevar_E_51], arr: Array[T.Any, _coconut_typevar_E_51]) -> Vector[_coconut_typevar_E_51]:  #953 (line in Coconut source)
    """
    sscanl1 :: Stream r ix e => (e -> e -> e) -> Array r ix e -> Vector DS e
    """  #956 (line in Coconut source)
    return _coconut_tail_call_of(streamed)(lambda: scan(func, arr.elements()))  #957 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sscanl1)  #953 (line in Coconut source)


__all__ = [  #960 (line in Coconut source)
    "cons",  #961 (line in Coconut source)
    "drop",  #962 (line in Coconut source)
    "drop_",  #963 (line in Coconut source)
    "dropM",  #964 (line in Coconut source)
    "dropWhile",  #965 (line in Coconut source)
    "empty",  #966 (line in Coconut source)
    "enumFromN",  #967 (line in Coconut source)
    "enumFromStepN",  #968 (line in Coconut source)
    "findIndex",  #969 (line in Coconut source)
    "fromList",  #970 (line in Coconut source)
    "generate",  #971 (line in Coconut source)
    "head_",  #972 (line in Coconut source)
    "headM",  #973 (line in Coconut source)
    "init",  #974 (line in Coconut source)
    "init_",  #975 (line in Coconut source)
    "initM",  #976 (line in Coconut source)
    "last_",  #977 (line in Coconut source)
    "lastM",  #978 (line in Coconut source)
    "range",  #979 (line in Coconut source)
    "rangeInclusive",  #980 (line in Coconut source)
    "replicate",  #981 (line in Coconut source)
    "sall",  #982 (line in Coconut source)
    "sand",  #983 (line in Coconut source)
    "sany",  #984 (line in Coconut source)
    "sappend",  #985 (line in Coconut source)
    "scatMaybes",  #986 (line in Coconut source)
    "sconcat",  #987 (line in Coconut source)
    "sdrop",  #988 (line in Coconut source)
    "sempty",  #989 (line in Coconut source)
    "senumFromN",  #990 (line in Coconut source)
    "senumFromStepN",  #991 (line in Coconut source)
    "sfilter",  #992 (line in Coconut source)
    "sfilterM",  #993 (line in Coconut source)
    "sfoldl",  #994 (line in Coconut source)
    "sfoldl1_",  #995 (line in Coconut source)
    "sfoldl1M",  #996 (line in Coconut source)
    "sfoldl1M_",  #997 (line in Coconut source)
    "sfoldlM",  #998 (line in Coconut source)
    "sfoldlM_",  #999 (line in Coconut source)
    "sforM",  #1000 (line in Coconut source)
    "sforM_",  #1001 (line in Coconut source)
    "sfromList",  #1002 (line in Coconut source)
    "sfromListN",  #1003 (line in Coconut source)
    "sgenerate",  #1004 (line in Coconut source)
    "sgenerateM",  #1005 (line in Coconut source)
    "shead_",  #1006 (line in Coconut source)
    "sheadM",  #1007 (line in Coconut source)
    "sifilter",  #1008 (line in Coconut source)
    "sifilterM",  #1009 (line in Coconut source)
    "sifoldl",  #1010 (line in Coconut source)
    "sifoldlM",  #1011 (line in Coconut source)
    "sifoldlM_",  #1012 (line in Coconut source)
    "siforM",  #1013 (line in Coconut source)
    "siforM_",  #1014 (line in Coconut source)
    "simap",  #1015 (line in Coconut source)
    "simapM",  #1016 (line in Coconut source)
    "simapM_",  #1017 (line in Coconut source)
    "simapMaybe",  #1018 (line in Coconut source)
    "simapMaybeM",  #1019 (line in Coconut source)
    "singleton",  #1020 (line in Coconut source)
    "siterate",  #1021 (line in Coconut source)
    "siterateN",  #1022 (line in Coconut source)
    "siterateNM",  #1023 (line in Coconut source)
    "sitraverse",  #1024 (line in Coconut source)
    "sizipWith",  #1025 (line in Coconut source)
    "sizipWith3",  #1026 (line in Coconut source)
    "sizipWith3M",  #1027 (line in Coconut source)
    "sizipWith3M_",  #1028 (line in Coconut source)
    "sizipWith4",  #1029 (line in Coconut source)
    "sizipWith4M",  #1030 (line in Coconut source)
    "sizipWith4M_",  #1031 (line in Coconut source)
    "sizipWith5",  #1032 (line in Coconut source)
    "sizipWith5M",  #1033 (line in Coconut source)
    "sizipWith5M_",  #1034 (line in Coconut source)
    "sizipWith6",  #1035 (line in Coconut source)
    "sizipWith6M",  #1036 (line in Coconut source)
    "sizipWith6M_",  #1037 (line in Coconut source)
    "sizipWithM",  #1038 (line in Coconut source)
    "sizipWithM_",  #1039 (line in Coconut source)
    "slength",  #1040 (line in Coconut source)
    "slice",  #1041 (line in Coconut source)
    "slice_",  #1042 (line in Coconut source)
    "sliceAt",  #1043 (line in Coconut source)
    "sliceAt_",  #1044 (line in Coconut source)
    "sliceAtM",  #1045 (line in Coconut source)
    "sliceM",  #1046 (line in Coconut source)
    "smap",  #1047 (line in Coconut source)
    "smapM",  #1048 (line in Coconut source)
    "smapM_",  #1049 (line in Coconut source)
    "smapMaybe",  #1050 (line in Coconut source)
    "smapMaybeM",  #1051 (line in Coconut source)
    "smaximum_",  #1052 (line in Coconut source)
    "smaximumM",  #1053 (line in Coconut source)
    "sminimum_",  #1054 (line in Coconut source)
    "sminimumM",  #1055 (line in Coconut source)
    "snoc",  #1056 (line in Coconut source)
    "sor",  #1057 (line in Coconut source)
    "spostscanl",  #1058 (line in Coconut source)
    "spostscanlAcc",  #1059 (line in Coconut source)
    "sprescanl",  #1060 (line in Coconut source)
    "sproduct",  #1061 (line in Coconut source)
    "sreplicate",  #1062 (line in Coconut source)
    "sreplicateM",  #1063 (line in Coconut source)
    "sscanl",  #1064 (line in Coconut source)
    "sscanl1",  #1065 (line in Coconut source)
    "ssingleton",  #1066 (line in Coconut source)
    "sslice",  #1067 (line in Coconut source)
    "ssum",  #1068 (line in Coconut source)
    "stake",  #1069 (line in Coconut source)
    "stoList",  #1070 (line in Coconut source)
    "straverse",  #1071 (line in Coconut source)
    "sunfoldr",  #1072 (line in Coconut source)
    "sunfoldrExactN",  #1073 (line in Coconut source)
    "sunfoldrExactNM",  #1074 (line in Coconut source)
    "sunfoldrM",  #1075 (line in Coconut source)
    "sunfoldrN",  #1076 (line in Coconut source)
    "sunfoldrNM",  #1077 (line in Coconut source)
    "szip",  #1078 (line in Coconut source)
    "szip3",  #1079 (line in Coconut source)
    "szip4",  #1080 (line in Coconut source)
    "szip5",  #1081 (line in Coconut source)
    "szip6",  #1082 (line in Coconut source)
    "szipWith",  #1083 (line in Coconut source)
    "szipWith3",  #1084 (line in Coconut source)
    "szipWith3M",  #1085 (line in Coconut source)
    "szipWith3M_",  #1086 (line in Coconut source)
    "szipWith4",  #1087 (line in Coconut source)
    "szipWith4M",  #1088 (line in Coconut source)
    "szipWith4M_",  #1089 (line in Coconut source)
    "szipWith5",  #1090 (line in Coconut source)
    "szipWith5M",  #1091 (line in Coconut source)
    "szipWith5M_",  #1092 (line in Coconut source)
    "szipWith6",  #1093 (line in Coconut source)
    "szipWith6M",  #1094 (line in Coconut source)
    "szipWith6M_",  #1095 (line in Coconut source)
    "szipWithM",  #1096 (line in Coconut source)
    "szipWithM_",  #1097 (line in Coconut source)
    "tail",  #1098 (line in Coconut source)
    "tail_",  #1099 (line in Coconut source)
    "tailM",  #1100 (line in Coconut source)
    "take",  #1101 (line in Coconut source)
    "take_",  #1102 (line in Coconut source)
    "takeM",  #1103 (line in Coconut source)
    "takeWhile",  #1104 (line in Coconut source)
    "uncons_",  #1105 (line in Coconut source)
    "unconsM",  #1106 (line in Coconut source)
    "unsnoc_",  #1107 (line in Coconut source)
    "unsnocM"]  #1108 (line in Coconut source)

__all__.extend(_Core.__all__)  # NOQA (re-exported; pyright reads this form)  #1111 (line in Coconut source)
