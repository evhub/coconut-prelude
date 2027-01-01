#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3ec174c1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Data/Map/NonEmpty.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Map.NonEmpty (from the nonempty-containers package): maps that have
something in them.

An NEMap is a frozendict that can't be empty, so everything that takes a map
takes one, Data.Map's functions included. What's here is what's different: a
function that keeps a map from being empty returns an NEMap, one that always
finds something returns it rather than a Maybe, and those that split a map in
two return a These of the parts that aren't empty. The rest, such as delete,
are Data.Map's.

    counts = fromListWith((+), [("a", 1), ("b", 2), ("a", 3)])
    findMin(counts) == ("a", 4)
    partition((.>3), counts) == These(NEMap({"a": 4}), NEMap({"b": 2}))
    delete("a", counts) == {"b": 2}
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

import prelude.Data.Map as _Map  #20 (line in Coconut source)

from prelude.base.classes import fmap  #22 (line in Coconut source)
from prelude.base.foldable import foldl1  #23 (line in Coconut source)
from prelude.base.foldable import foldr1  #23 (line in Coconut source)
from prelude.base.foldable import toList as _toList  #23 (line in Coconut source)
from prelude.base.types import Either  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import error  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #25 (line in Coconut source)
from prelude.Data.List.NonEmpty import fromList as _nonempty  #25 (line in Coconut source)
from prelude.Data.Map import alterF  #26 (line in Coconut source)
from prelude.Data.Map import lookup  #26 (line in Coconut source)
from prelude.Data.Map import findWithDefault  #26 (line in Coconut source)
from prelude.Data.Map import member  #26 (line in Coconut source)
from prelude.Data.Map import notMember  #26 (line in Coconut source)
from prelude.Data.Map import lookupLT  #26 (line in Coconut source)
from prelude.Data.Map import lookupGT  #26 (line in Coconut source)
from prelude.Data.Map import lookupLE  #26 (line in Coconut source)
from prelude.Data.Map import lookupGE  #26 (line in Coconut source)
from prelude.Data.Map import size  #26 (line in Coconut source)
from prelude.Data.Map import difference  #26 (line in Coconut source)
from prelude.Data.Map import differenceWith  #26 (line in Coconut source)
from prelude.Data.Map import differenceWithKey  #26 (line in Coconut source)
from prelude.Data.Map import intersection  #26 (line in Coconut source)
from prelude.Data.Map import intersectionWith  #26 (line in Coconut source)
from prelude.Data.Map import intersectionWithKey  #26 (line in Coconut source)
from prelude.Data.Map import traverseMaybeWithKey  #26 (line in Coconut source)
from prelude.Data.Map import foldr  #26 (line in Coconut source)
from prelude.Data.Map import foldl  #26 (line in Coconut source)
from prelude.Data.Map import foldr_  #26 (line in Coconut source)
from prelude.Data.Map import foldl_  #26 (line in Coconut source)
from prelude.Data.Map import foldrWithKey  #26 (line in Coconut source)
from prelude.Data.Map import foldlWithKey  #26 (line in Coconut source)
from prelude.Data.Map import foldrWithKey_  #26 (line in Coconut source)
from prelude.Data.Map import foldlWithKey_  #26 (line in Coconut source)
from prelude.Data.Map import foldMapWithKey  #26 (line in Coconut source)
from prelude.Data.Map import delete  #26 (line in Coconut source)
from prelude.Data.Map import update  #26 (line in Coconut source)
from prelude.Data.Map import updateWithKey  #26 (line in Coconut source)
from prelude.Data.Map import updateLookupWithKey  #26 (line in Coconut source)
from prelude.Data.Map import alter  #26 (line in Coconut source)
from prelude.Data.Map import filter  #26 (line in Coconut source)
from prelude.Data.Map import filterWithKey  #26 (line in Coconut source)
from prelude.Data.Map import restrictKeys  #26 (line in Coconut source)
from prelude.Data.Map import withoutKeys  #26 (line in Coconut source)
from prelude.Data.Map import takeWhileAntitone  #26 (line in Coconut source)
from prelude.Data.Map import dropWhileAntitone  #26 (line in Coconut source)
from prelude.Data.Map import mapMaybe  #26 (line in Coconut source)
from prelude.Data.Map import mapMaybeWithKey  #26 (line in Coconut source)
from prelude.Data.Map import isSubmapOf  #26 (line in Coconut source)
from prelude.Data.Map import isSubmapOfBy  #26 (line in Coconut source)
from prelude.Data.Map import isProperSubmapOf  #26 (line in Coconut source)
from prelude.Data.Map import isProperSubmapOfBy  #26 (line in Coconut source)
from prelude.Data.Map import lookupIndex  #26 (line in Coconut source)
from prelude.Data.Map import findIndex  #26 (line in Coconut source)
from prelude.Data.Map import elemAt  #26 (line in Coconut source)
from prelude.Data.Map import updateAt  #26 (line in Coconut source)
from prelude.Data.Map import deleteAt  #26 (line in Coconut source)
from prelude.Data.Map import take  #26 (line in Coconut source)
from prelude.Data.Map import drop  #26 (line in Coconut source)
from prelude.Data.Map import findMin  #26 (line in Coconut source)
from prelude.Data.Map import findMax  #26 (line in Coconut source)
from prelude.Data.Map import deleteMin  #26 (line in Coconut source)
from prelude.Data.Map import deleteMax  #26 (line in Coconut source)
from prelude.Data.Map import deleteFindMin  #26 (line in Coconut source)
from prelude.Data.Map import deleteFindMax  #26 (line in Coconut source)
from prelude.Data.Map import updateMin  #26 (line in Coconut source)
from prelude.Data.Map import updateMax  #26 (line in Coconut source)
from prelude.Data.Map import updateMinWithKey  #26 (line in Coconut source)
from prelude.Data.Map import updateMaxWithKey  #26 (line in Coconut source)
from prelude.Data.Map import valid  #26 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21  #89 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21_U3f  #89 (line in Coconut source)
from prelude.Data.Set.NonEmpty import NESet  #90 (line in Coconut source)
from prelude.Data.These import That  #91 (line in Coconut source)
from prelude.Data.These import These  #91 (line in Coconut source)
from prelude.Data.These import These_  #91 (line in Coconut source)
from prelude.Data.These import This  #91 (line in Coconut source)

V = T.TypeVar("V")  #93 (line in Coconut source)
W = T.TypeVar("W")  #94 (line in Coconut source)

# (of a NonEmpty or a list, which are too alike for pyright to tell apart)
_elements: _coconut.typing.Callable[[T.Any], T.Any] = _toList  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #100 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #100 (line in Coconut source)
class NEMap(frozendict[_coconut_typevar_K_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #100 (line in Coconut source)
    """
    data NEMap k a
    -- NEMap(m) throws an error if m is empty; see nonEmptyMap
    """  #104 (line in Coconut source)

    @_coconut_tco  #106 (line in Coconut source)
    def __new__(cls, *args: T.Any) -> T.Self:  #106 (line in Coconut source)
        m = super().__new__(cls, *args)  #107 (line in Coconut source)
        if m:  #108 (line in Coconut source)
            return m  #108 (line in Coconut source)
        return _coconut_tail_call_of(error)("NEMap: empty map")  #108 (line in Coconut source)


    # From and to maps:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #108 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #108 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def nonEmptyMap(m: T.Mapping[T.Any, V]) -> Maybe[NEMap[T.Any, V]]:  #114 (line in Coconut source)
    """
    nonEmptyMap :: Map k a -> Maybe (NEMap k a)
    """  #117 (line in Coconut source)
    if m:  #118 (line in Coconut source)
        return _coconut_tail_call_of(Just)(NEMap(m))  #118 (line in Coconut source)
    return nothing  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonEmptyMap)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def toMap(m: NEMap[T.Any, V]) -> T.Mapping[T.Any, V]:  #121 (line in Coconut source)
    """
    toMap :: NEMap k a -> Map k a
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(m)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toMap)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def withNonEmpty(default: W, func: _coconut.typing.Callable[[NEMap[T.Any, V]], W], m: T.Mapping[T.Any, V]) -> W:  #128 (line in Coconut source)
    """
    withNonEmpty :: r -> (NEMap k a -> r) -> Map k a -> r
    """  #131 (line in Coconut source)
    if m:  #132 (line in Coconut source)
        return _coconut_tail_call_of(func)(NEMap(m))  #132 (line in Coconut source)
    return default  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withNonEmpty)  #128 (line in Coconut source)


def unsafeFromMap(m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #135 (line in Coconut source)
    """
    unsafeFromMap :: Map k a -> NEMap k a
    -- an error if it's empty
    """  #139 (line in Coconut source)
    return NEMap(m)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unsafeFromMap)  #135 (line in Coconut source)


def insertMap(k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #143 (line in Coconut source)
    """
    insertMap :: Ord k => k -> a -> Map k a -> NEMap k a
    """  #146 (line in Coconut source)
    return NEMap(_Map.insert(k, v, m))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMap)  #143 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def insert(k: T.Any, v: V, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #150 (line in Coconut source)
    """
    insert :: Ord k => k -> a -> NEMap k a -> NEMap k a
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(insertMap)(k, v, m)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #150 (line in Coconut source)


def insertMapWith(  #157 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #158 (line in Coconut source)
    k: T.Any,  #159 (line in Coconut source)
    v: V,  #160 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #161 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #162 (line in Coconut source)
    """
    insertMapWith :: Ord k => (a -> a -> a) -> k -> a -> Map k a -> NEMap k a
    """  #165 (line in Coconut source)
    return NEMap(_Map.insertWith(func, k, v, m))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMapWith)  #157 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def insertWith(  #169 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #170 (line in Coconut source)
    k: T.Any,  #171 (line in Coconut source)
    v: V,  #172 (line in Coconut source)
    m: NEMap[T.Any, V]  #173 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #174 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> k -> a -> NEMap k a -> NEMap k a
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(insertMapWith)(func, k, v, m)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #169 (line in Coconut source)


def insertMapWithKey(  #181 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #182 (line in Coconut source)
    k: T.Any,  #183 (line in Coconut source)
    v: V,  #184 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #185 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #186 (line in Coconut source)
    """
    insertMapWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> NEMap k a
    """  #189 (line in Coconut source)
    return NEMap(_Map.insertWithKey(func, k, v, m))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertMapWithKey)  #181 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def insertWithKey(  #193 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #194 (line in Coconut source)
    k: T.Any,  #195 (line in Coconut source)
    v: V,  #196 (line in Coconut source)
    m: NEMap[T.Any, V]  #197 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #198 (line in Coconut source)
    """
    insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> NEMap k a -> NEMap k a
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(insertMapWithKey)(func, k, v, m)  #202 (line in Coconut source)


#: insertMapMin, insertMapMax :: k -> a -> Map k a -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #193 (line in Coconut source)


insertMapMin = insertMap  #206 (line in Coconut source)
insertMapMax = insertMap  #207 (line in Coconut source)


def insertLookupWithKey(  #210 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #211 (line in Coconut source)
    k: T.Any,  #212 (line in Coconut source)
    v: V,  #213 (line in Coconut source)
    m: NEMap[T.Any, V]) -> (  #214 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[V], NEMap[T.Any, V]]):  #215 (line in Coconut source)
    """
    insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> NEMap k a -> (Maybe a, NEMap k a)
    """  #218 (line in Coconut source)
    return (_Map.lookup(k, m), insertWithKey(func, k, v, m))  #219 (line in Coconut source)


# Construction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLookupWithKey)  #210 (line in Coconut source)


def singleton(k: T.Any, v: V) -> NEMap[T.Any, V]:  #225 (line in Coconut source)
    """
    singleton :: k -> a -> NEMap k a
    """  #228 (line in Coconut source)
    return NEMap({k: v})  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #225 (line in Coconut source)


def fromSet(func: _coconut.typing.Callable[[T.Any], V], keys: NESet[T.Any]) -> NEMap[T.Any, V]:  #232 (line in Coconut source)
    """
    fromSet :: (k -> a) -> NESet k -> NEMap k a
    """  #235 (line in Coconut source)
    return NEMap(_Map.fromSet(func, keys))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #232 (line in Coconut source)


def fromList(items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]) -> NEMap[T.Any, V]:  #239 (line in Coconut source)
    """
    fromList :: Ord k => NonEmpty (k, a) -> NEMap k a
    -- items can also be a list, if it isn't empty
    """  #243 (line in Coconut source)
    return NEMap(_Map.fromList(_elements(items)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #239 (line in Coconut source)


def fromListWith(  #247 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #248 (line in Coconut source)
    items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]  #249 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #250 (line in Coconut source)
    """
    fromListWith :: Ord k => (a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
    """  #253 (line in Coconut source)
    return NEMap(_Map.fromListWith(func, _elements(items)))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWith)  #247 (line in Coconut source)


def fromListWithKey(  #257 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #258 (line in Coconut source)
    items: _coconut.typing.Union[NonEmpty[(_coconut.typing.Tuple[T.Any, V])], _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]]  #259 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #260 (line in Coconut source)
    """
    fromListWithKey :: Ord k => (k -> a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
    """  #263 (line in Coconut source)
    return NEMap(_Map.fromListWithKey(func, _elements(items)))  #264 (line in Coconut source)


#: fromAscList, fromDistinctAscList, fromDescList, fromDistinctDescList :: NonEmpty (k, a) -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWithKey)  #257 (line in Coconut source)


fromAscList = fromList  #268 (line in Coconut source)
fromDistinctAscList = fromList  #269 (line in Coconut source)
fromDescList = fromList  #270 (line in Coconut source)
fromDistinctDescList = fromList  #271 (line in Coconut source)

#: fromAscListWith, fromDescListWith :: Eq k => (a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
fromAscListWith = fromListWith  #274 (line in Coconut source)
fromDescListWith = fromListWith  #275 (line in Coconut source)

#: fromAscListWithKey, fromDescListWithKey :: Eq k => (k -> a -> a -> a) -> NonEmpty (k, a) -> NEMap k a
fromAscListWithKey = fromListWithKey  #278 (line in Coconut source)
fromDescListWithKey = fromListWithKey  #279 (line in Coconut source)


# Changing and combining:


def adjust(func: _coconut.typing.Callable[[V], V], k: T.Any, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #285 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> k -> NEMap k a -> NEMap k a
    """  #288 (line in Coconut source)
    return NEMap(_Map.adjust(func, k, m))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #285 (line in Coconut source)


def adjustWithKey(  #292 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], V],  #293 (line in Coconut source)
    k: T.Any,  #294 (line in Coconut source)
    m: NEMap[T.Any, V]  #295 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #296 (line in Coconut source)
    """
    adjustWithKey :: Ord k => (k -> a -> a) -> k -> NEMap k a -> NEMap k a
    """  #299 (line in Coconut source)
    return NEMap(_Map.adjustWithKey(func, k, m))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #292 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def adjustAt(func: _coconut.typing.Callable[[T.Any, V], V], i: int, m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #303 (line in Coconut source)
    """
    adjustAt :: (k -> a -> a) -> Int -> NEMap k a -> NEMap k a
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.elemAt(i, m)[0], m)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustAt)  #303 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def adjustMin(func: _coconut.typing.Callable[[V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #310 (line in Coconut source)
    """
    adjustMin :: (a -> a) -> NEMap k a -> NEMap k a
    """  #313 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(func, _Map.findMin(m)[0], m)  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMin)  #310 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def adjustMinWithKey(func: _coconut.typing.Callable[[T.Any, V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #317 (line in Coconut source)
    """
    adjustMinWithKey :: (k -> a -> a) -> NEMap k a -> NEMap k a
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.findMin(m)[0], m)  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMinWithKey)  #317 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def adjustMax(func: _coconut.typing.Callable[[V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #324 (line in Coconut source)
    """
    adjustMax :: (a -> a) -> NEMap k a -> NEMap k a
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(func, _Map.findMax(m)[0], m)  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMax)  #324 (line in Coconut source)


@_coconut_tco  #331 (line in Coconut source)
def adjustMaxWithKey(func: _coconut.typing.Callable[[T.Any, V], V], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #331 (line in Coconut source)
    """
    adjustMaxWithKey :: (k -> a -> a) -> NEMap k a -> NEMap k a
    """  #334 (line in Coconut source)
    return _coconut_tail_call_of(adjustWithKey)(func, _Map.findMax(m)[0], m)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustMaxWithKey)  #331 (line in Coconut source)


def upsert(func: _coconut.typing.Callable[[Maybe[V]], V], k: T.Any, m: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #338 (line in Coconut source)
    """
    alter' :: Ord k => (Maybe a -> a) -> k -> NEMap k a -> NEMap k a
    -- alter, for a function that always keeps something
    """  #342 (line in Coconut source)
    return NEMap(_Map.upsert(func, k, m))  #343 (line in Coconut source)


#: alter' :: Ord k => (Maybe a -> a) -> k -> NEMap k a -> NEMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #338 (line in Coconut source)


alter_ = upsert  #347 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def alterF_(func: _coconut.typing.Callable[[Maybe[V]], T.Any], k: T.Any, m: NEMap[T.Any, V]) -> T.Any:  #350 (line in Coconut source)
    """
    alterF' :: (Ord k, Functor f) => (Maybe a -> f a) -> k -> NEMap k a -> f (NEMap k a)
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(lambda v: insert(k, v, m), func(_Map.lookup(k, m)))  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF_)  #350 (line in Coconut source)


def union(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> NEMap[T.Any, V]:  #357 (line in Coconut source)
    """
    union :: Ord k => NEMap k a -> NEMap k a -> NEMap k a
    -- only one of them has to be an NEMap
    """  #361 (line in Coconut source)
    return NEMap(_Map.union(m1, m2))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #357 (line in Coconut source)


def unionWith(  #365 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #366 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #367 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #368 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #369 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> NEMap k a -> NEMap k a -> NEMap k a
    """  #372 (line in Coconut source)
    return NEMap(_Map.unionWith(func, m1, m2))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #365 (line in Coconut source)


def unionWithKey(  #376 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #377 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #378 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #379 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #380 (line in Coconut source)
    """
    unionWithKey :: Ord k => (k -> a -> a -> a) -> NEMap k a -> NEMap k a -> NEMap k a
    """  #383 (line in Coconut source)
    return NEMap(_Map.unionWithKey(func, m1, m2))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #376 (line in Coconut source)


def unions(ms: _coconut.typing.Union[NonEmpty[NEMap[T.Any, V]], _coconut.typing.Iterable[NEMap[T.Any, V]]]) -> NEMap[T.Any, V]:  #387 (line in Coconut source)
    """
    unions :: (Foldable1 f, Ord k) => f (NEMap k a) -> NEMap k a
    """  #390 (line in Coconut source)
    return NEMap(_Map.unions(_elements(ms)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #387 (line in Coconut source)


def unionsWith(  #394 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #395 (line in Coconut source)
    ms: _coconut.typing.Union[NonEmpty[NEMap[T.Any, V]], _coconut.typing.Iterable[NEMap[T.Any, V]]]  #396 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #397 (line in Coconut source)
    """
    unionsWith :: (Foldable1 f, Ord k) => (a -> a -> a) -> f (NEMap k a) -> NEMap k a
    """  #400 (line in Coconut source)
    return NEMap(_Map.unionsWith(func, _elements(ms)))  #401 (line in Coconut source)


# Traversal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #394 (line in Coconut source)


def map(func: _coconut.typing.Callable[[V], W], m: NEMap[T.Any, V]) -> NEMap[T.Any, W]:  #407 (line in Coconut source)
    """
    map :: (a -> b) -> NEMap k a -> NEMap k b
    """  #410 (line in Coconut source)
    return NEMap(_Map.map(func, m))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #407 (line in Coconut source)


def mapWithKey(func: _coconut.typing.Callable[[T.Any, V], W], m: NEMap[T.Any, V]) -> NEMap[T.Any, W]:  #414 (line in Coconut source)
    """
    mapWithKey :: (k -> a -> b) -> NEMap k a -> NEMap k b
    """  #417 (line in Coconut source)
    return NEMap(_Map.mapWithKey(func, m))  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #414 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: NEMap[T.Any, V]) -> T.Any:  #421 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> NEMap k a -> t (NEMap k b)
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(NEMap, _Map.traverseWithKey(func, m))  #425 (line in Coconut source)


#: traverseWithKey1 :: Apply t => (k -> a -> t b) -> NEMap k a -> t (NEMap k b)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #421 (line in Coconut source)


traverseWithKey1 = traverseWithKey  #429 (line in Coconut source)


def mapAccum(  #432 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V],  #433 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any, W])],  #436 (line in Coconut source)
    acc: T.Any,  #434 (line in Coconut source)
    m: NEMap[T.Any, V]) -> (  #435 (line in Coconut source)
    _coconut.typing.Tuple[T.Any,  #433 (line in Coconut source)
    NEMap[T.Any, W]]):  #436 (line in Coconut source)
    """
    mapAccum :: (a -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #439 (line in Coconut source)
    _coconut_where_end_0, _coconut_where_mapped_0 = _Map.mapAccum(func, acc, m)  #441 (line in Coconut source)


    return (_coconut_where_end_0, NEMap(_coconut_where_mapped_0))  #440 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #432 (line in Coconut source)


def mapAccumWithKey(  #444 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, V],  #445 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any, W])],  #448 (line in Coconut source)
    acc: T.Any,  #446 (line in Coconut source)
    m: NEMap[T.Any, V]) -> (  #447 (line in Coconut source)
    _coconut.typing.Tuple[T.Any,  #445 (line in Coconut source)
    NEMap[T.Any, W]]):  #448 (line in Coconut source)
    """
    mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #451 (line in Coconut source)
    _coconut_where_end_1, _coconut_where_mapped_1 = _Map.mapAccumWithKey(func, acc, m)  #453 (line in Coconut source)


    return (_coconut_where_end_1, NEMap(_coconut_where_mapped_1))  #452 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWithKey)  #444 (line in Coconut source)


def mapAccumRWithKey(  #456 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, V],  #457 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any, W])],  #460 (line in Coconut source)
    acc: T.Any,  #458 (line in Coconut source)
    m: NEMap[T.Any, V]) -> (  #459 (line in Coconut source)
    _coconut.typing.Tuple[T.Any,  #457 (line in Coconut source)
    NEMap[T.Any, W]]):  #460 (line in Coconut source)
    """
    mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> NEMap k b -> (a, NEMap k c)
    """  #463 (line in Coconut source)
    _coconut_where_end_2, _coconut_where_mapped_2 = _Map.mapAccumRWithKey(func, acc, m)  #465 (line in Coconut source)


    return (_coconut_where_end_2, NEMap(_coconut_where_mapped_2))  #464 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumRWithKey)  #456 (line in Coconut source)


def mapKeys(func: _coconut.typing.Callable[[T.Any], T.Any], m: NEMap[T.Any, V]) -> NEMap[T.Any, V]:  #468 (line in Coconut source)
    """
    mapKeys :: Ord k2 => (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
    """  #471 (line in Coconut source)
    return NEMap(_Map.mapKeys(func, m))  #472 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeys)  #468 (line in Coconut source)


def mapKeysWith(  #475 (line in Coconut source)
    combine: _coconut.typing.Callable[[V, V], V],  #476 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #477 (line in Coconut source)
    m: NEMap[T.Any, V]  #478 (line in Coconut source)
    ) -> NEMap[T.Any, V]:  #479 (line in Coconut source)
    """
    mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
    """  #482 (line in Coconut source)
    return NEMap(_Map.mapKeysWith(combine, func, m))  #483 (line in Coconut source)


#: mapKeysMonotonic :: (k1 -> k2) -> NEMap k1 a -> NEMap k2 a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysWith)  #475 (line in Coconut source)


mapKeysMonotonic = mapKeys  #487 (line in Coconut source)


# As lists:


@_coconut_tco  #493 (line in Coconut source)
def elems(m: NEMap[T.Any, V]) -> NonEmpty[V]:  #493 (line in Coconut source)
    """
    elems :: NEMap k a -> NonEmpty a
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.elems(m))  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #493 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def keys(m: NEMap[T.Any, V]) -> NonEmpty[T.Any]:  #500 (line in Coconut source)
    """
    keys :: NEMap k a -> NonEmpty k
    """  #503 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.keys(m))  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #500 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def keysSet(m: NEMap[T.Any, V]) -> NESet[T.Any]:  #507 (line in Coconut source)
    """
    keysSet :: NEMap k a -> NESet k
    """  #510 (line in Coconut source)
    return _coconut_tail_call_of(NESet)(m)  #511 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #507 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def toList(m: NEMap[T.Any, V]) -> NonEmpty[(_coconut.typing.Tuple[T.Any, V])]:  #514 (line in Coconut source)
    """
    toList :: NEMap k a -> NonEmpty (k, a)
    """  #517 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.toList(m))  #518 (line in Coconut source)


#: assocs, toAscList :: NEMap k a -> NonEmpty (k, a)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #514 (line in Coconut source)


assocs = toList  #522 (line in Coconut source)
toAscList = toList  #523 (line in Coconut source)


@_coconut_tco  #526 (line in Coconut source)
def toDescList(m: NEMap[T.Any, V]) -> NonEmpty[(_coconut.typing.Tuple[T.Any, V])]:  #526 (line in Coconut source)
    """
    toDescList :: NEMap k a -> NonEmpty (k, a)
    """  #529 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_Map.toDescList(m))  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #526 (line in Coconut source)


def minView(m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[V, T.Mapping[T.Any, V]]):  #533 (line in Coconut source)
    """
    minView :: NEMap k a -> (a, Map k a)
    """  #536 (line in Coconut source)
    ((_coconut_where___0, _coconut_where_v_0), _coconut_where_rest_0) = _Map.deleteFindMin(m)  #538 (line in Coconut source)


    return (_coconut_where_v_0, _coconut_where_rest_0)  #537 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #533 (line in Coconut source)


def maxView(m: NEMap[T.Any, V]) -> (_coconut.typing.Tuple[V, T.Mapping[T.Any, V]]):  #541 (line in Coconut source)
    """
    maxView :: NEMap k a -> (a, Map k a)
    """  #544 (line in Coconut source)
    ((_coconut_where___1, _coconut_where_v_1), _coconut_where_rest_1) = _Map.deleteFindMax(m)  #546 (line in Coconut source)


    # Splitting:


    return (_coconut_where_v_1, _coconut_where_rest_1)  #545 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #541 (line in Coconut source)


if TYPE_CHECKING:  #552 (line in Coconut source)
    @_coconut_tco  #552 (line in Coconut source)
    def _these(parts: (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, W]])) -> These_[NEMap[T.Any, V], NEMap[T.Any, W]]:  #552 (line in Coconut source)
        """The parts that aren't empty, of which there has to be one."""  #552 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #552 (line in Coconut source)
            if _coconut.isinstance(parts, _coconut.tuple) and _coconut.len(parts) == 2:  #552 (line in Coconut source)
                pass  #552 (line in Coconut source)
            else:  #552 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(parts, parts if not _coconut.isinstance(parts, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #552 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #557 (line in Coconut source)
        _coconut_case_item_0 = parts  #557 (line in Coconut source)
        if _coconut.bool():  #557 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence)  #557 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #557 (line in Coconut source)
            _coconut_case_left_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #557 (line in Coconut source)
            _coconut_case_right_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #557 (line in Coconut source)
            if not _coconut_case_right_0:  #557 (line in Coconut source)
                return This(NEMap(_coconut_case_left_0))  #557 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #558 (line in Coconut source)
        _coconut_case_item_1 = parts  #558 (line in Coconut source)
        if _coconut.bool():  #558 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #558 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #558 (line in Coconut source)
            _coconut_case_left_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #558 (line in Coconut source)
            _coconut_case_right_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #558 (line in Coconut source)
            if not _coconut_case_left_1:  #558 (line in Coconut source)
                return That(NEMap(_coconut_case_right_1))  #558 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((parts,)))  #559 (line in Coconut source)
        if _coconut.isinstance(parts, _coconut.abc.Sequence) and _coconut.len(parts) == 2:  #559 (line in Coconut source)
            _coconut_case_left_2 = parts[0]  # pyright: ignore[reportGeneralTypeIssues]  #559 (line in Coconut source)
            _coconut_case_right_2 = parts[1]  # pyright: ignore[reportGeneralTypeIssues]  #559 (line in Coconut source)
            return These(NEMap(_coconut_case_left_2), NEMap(_coconut_case_right_2))  #559 (line in Coconut source)


        raise _coconut.NotImplementedError  #552 (line in Coconut source)
else:  #552 (line in Coconut source)
    @_coconut_tco  #552 (line in Coconut source)
    @_coconut_match_params('1 parts', {"parts": '(_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, W]])', "return": 'These_[NEMap[T.Any, V], NEMap[T.Any, W]]'})  #552 (line in Coconut source)
    def _these(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #552 (line in Coconut source)
        """The parts that aren't empty, of which there has to be one."""  #552 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #552 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #552 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #552 (line in Coconut source)
        if not _coconut_match_check_0:  #557 (line in Coconut source)
            if not TYPE_CHECKING:  #557 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #557 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #557 (line in Coconut source)
                if _coconut_match_args_len == 1:  #557 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #557 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2):  #557 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_0[0]  #557 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_0[1]  #557 (line in Coconut source)
                        if not _coconut_match_kwargs:  #557 (line in Coconut source)
                            _coconut_match_check_0 = True  #557 (line in Coconut source)
                if _coconut_match_check_0:  #557 (line in Coconut source)
                    left = _coconut_match_set_name_left  #557 (line in Coconut source)
                    right = _coconut_match_set_name_right  #557 (line in Coconut source)
                    if not right:  #557 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #557 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((left, right) if not right)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #557 (line in Coconut source)

                        return _coconut_tail_call_of(This)(NEMap(left))  #557 (line in Coconut source)
                    else:  #557 (line in Coconut source)
                        _coconut_match_check_0 = False  #557 (line in Coconut source)
                        if not TYPE_CHECKING:  #557 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #557 (line in Coconut source)

        if not _coconut_match_check_0:  #558 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #558 (line in Coconut source)
                if _coconut_match_args_len == 1:  #558 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[0]  #558 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #558 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_1[0]  #558 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_1[1]  #558 (line in Coconut source)
                        if not _coconut_match_kwargs:  #558 (line in Coconut source)
                            _coconut_match_check_0 = True  #558 (line in Coconut source)
                if _coconut_match_check_0:  #558 (line in Coconut source)
                    left = _coconut_match_set_name_left  #558 (line in Coconut source)
                    right = _coconut_match_set_name_right  #558 (line in Coconut source)
                    if not left:  #558 (line in Coconut source)
                        if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #558 (line in Coconut source)
                            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((left, right) if not left)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #558 (line in Coconut source)

                        return _coconut_tail_call_of(That)(NEMap(right))  #558 (line in Coconut source)
                    else:  #558 (line in Coconut source)
                        _coconut_match_check_0 = False  #558 (line in Coconut source)
                        if not TYPE_CHECKING:  #558 (line in Coconut source)
                            _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #558 (line in Coconut source)

        if not _coconut_match_check_0:  #559 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #559 (line in Coconut source)
                if _coconut_match_args_len == 1:  #559 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0]  #559 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #559 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_2[0]  #559 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_2[1]  #559 (line in Coconut source)
                        if not _coconut_match_kwargs:  #559 (line in Coconut source)
                            _coconut_match_check_0 = True  #559 (line in Coconut source)
                if _coconut_match_check_0:  #559 (line in Coconut source)
                    left = _coconut_match_set_name_left  #559 (line in Coconut source)
                    right = _coconut_match_set_name_right  #559 (line in Coconut source)
                    if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #559 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((left, right))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #559 (line in Coconut source)

                    return _coconut_tail_call_of(These)(NEMap(left), NEMap(right))  #559 (line in Coconut source)



        if _coconut_match_check_0 is False:  #552 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _these', _coconut_match_args, _coconut_match_kwargs)  #552 (line in Coconut source)




@_coconut_tco  #562 (line in Coconut source)
def partition(  #562 (line in Coconut source)
    pred: _coconut.typing.Callable[[V], bool],  #563 (line in Coconut source)
    m: NEMap[T.Any, V]  #564 (line in Coconut source)
    ) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #565 (line in Coconut source)
    """
    partition :: (a -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #568 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.partition(pred, m))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #562 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def partitionWithKey(  #572 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any, V], bool],  #573 (line in Coconut source)
    m: NEMap[T.Any, V]  #574 (line in Coconut source)
    ) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #575 (line in Coconut source)
    """
    partitionWithKey :: (k -> a -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.partitionWithKey(pred, m))  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWithKey)  #572 (line in Coconut source)


@_coconut_tco  #582 (line in Coconut source)
def spanAntitone(  #582 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #583 (line in Coconut source)
    m: NEMap[T.Any, V]  #584 (line in Coconut source)
    ) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #585 (line in Coconut source)
    """
    spanAntitone :: (k -> Bool) -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #588 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.spanAntitone(pred, m))  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #582 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def splitAt(n: int, m: NEMap[T.Any, V]) -> These_[NEMap[T.Any, V], NEMap[T.Any, V]]:  #592 (line in Coconut source)
    """
    splitAt :: Int -> NEMap k a -> These (NEMap k a) (NEMap k a)
    """  #595 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.splitAt(n, m))  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #592 (line in Coconut source)


@_coconut_tco  #599 (line in Coconut source)
def mapEither(  #599 (line in Coconut source)
    func: _coconut.typing.Callable[[V], Either[T.Any, T.Any]],  #600 (line in Coconut source)
    m: NEMap[T.Any, V]  #601 (line in Coconut source)
    ) -> These_[NEMap[T.Any, T.Any], NEMap[T.Any, T.Any]]:  #602 (line in Coconut source)
    """
    mapEither :: (a -> Either b c) -> NEMap k a -> These (NEMap k b) (NEMap k c)
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.mapEither(func, m))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #599 (line in Coconut source)


@_coconut_tco  #609 (line in Coconut source)
def mapEitherWithKey(  #609 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Either[T.Any, T.Any]],  #610 (line in Coconut source)
    m: NEMap[T.Any, V]  #611 (line in Coconut source)
    ) -> These_[NEMap[T.Any, T.Any], NEMap[T.Any, T.Any]]:  #612 (line in Coconut source)
    """
    mapEitherWithKey :: (k -> a -> Either b c) -> NEMap k a -> These (NEMap k b) (NEMap k c)
    """  #615 (line in Coconut source)
    return _coconut_tail_call_of(_these)(_Map.mapEitherWithKey(func, m))  #616 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEitherWithKey)  #609 (line in Coconut source)


@_coconut_tco  #619 (line in Coconut source)
def split(  #619 (line in Coconut source)
    k: T.Any,  #620 (line in Coconut source)
    m: NEMap[T.Any, V]  #621 (line in Coconut source)
    ) -> Maybe[These_[NEMap[T.Any, V], NEMap[T.Any, V]]]:  #622 (line in Coconut source)
    """
    split :: Ord k => k -> NEMap k a -> Maybe (These (NEMap k a) (NEMap k a))
    -- what's before k, and what's after it
    """  #626 (line in Coconut source)
    _coconut_where_parts_0 = _Map.split(k, m)  #628 (line in Coconut source)


    if any(_coconut_where_parts_0):  #627 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_these(_coconut_where_parts_0))  #627 (line in Coconut source)
    return nothing  #627 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #619 (line in Coconut source)


@_coconut_tco  #631 (line in Coconut source)
def splitLookup(  #631 (line in Coconut source)
    k: T.Any,  #632 (line in Coconut source)
    m: NEMap[T.Any, V]  #633 (line in Coconut source)
    ) -> These_[V, These_[NEMap[T.Any, V], NEMap[T.Any, V]]]:  #634 (line in Coconut source)
    """
    splitLookup :: Ord k => k -> NEMap k a -> These a (These (NEMap k a) (NEMap k a))
    -- what k has, and what split gives
    """  #638 (line in Coconut source)
    _coconut_case_match_to_0 = (_Map.lookup(k, m), split(k, m))  #639 (line in Coconut source)
    if not TYPE_CHECKING:  #640 (line in Coconut source)
        _coconut_match_temp_3 = _coconut_match_temp_4 = _coconut_sentinel  #640 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #640 (line in Coconut source)
    if not TYPE_CHECKING:  #640 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #640 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #640 (line in Coconut source)
        if TYPE_CHECKING:  #640 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #640 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #640 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #640 (line in Coconut source)
            _coconut_match_set_name_parts = _coconut.unmatched  #640 (line in Coconut source)
            v = _coconut.unmatched  #640 (line in Coconut source)
            parts = _coconut.unmatched  #640 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #640 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_0[0]  #640 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_case_match_to_0[1]  #640 (line in Coconut source)
            if (_coconut.isinstance(_coconut_match_temp_5, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #640 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_5, Just, 'Just', 1)  # type: _coconut_matched_fields  #640 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #640 (line in Coconut source)
                if (_coconut_match_temp_3 is not None) and (_coconut_match_temp_4 is not None):  #640 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_match_temp_3[0]  #640 (line in Coconut source)
                    _coconut_match_set_name_parts = _coconut_match_temp_4[0]  #640 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #640 (line in Coconut source)
        if _coconut_case_match_check_0:  #640 (line in Coconut source)
            v = _coconut_match_set_name_v  #640 (line in Coconut source)
            parts = _coconut_match_set_name_parts  #640 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #640 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(v), Just(parts))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #640 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #640 (line in Coconut source)
        return _coconut_tail_call_of(These)(v, parts)  #641 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #642 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #642 (line in Coconut source)
            if TYPE_CHECKING:  #642 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #642 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #642 (line in Coconut source)
                _coconut_match_set_name_v = _coconut.unmatched  #642 (line in Coconut source)
                v = _coconut.unmatched  #642 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #642 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_case_match_to_0[0]  #642 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_3 is _coconut_match_temp_7 or _coconut.isinstance(_coconut_match_temp_7, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #642 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_3 is not _coconut_match_temp_7 else _coconut_match_temp_7  # type: _coconut_matched_fields  #642 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #642 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_8[0]  #642 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #642 (line in Coconut source)
            if _coconut_case_match_check_0:  #642 (line in Coconut source)
                v = _coconut_match_set_name_v  #642 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #642 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(v), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #642 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #642 (line in Coconut source)
            return _coconut_tail_call_of(This)(v)  #643 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #644 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #644 (line in Coconut source)
            if TYPE_CHECKING:  #644 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #644 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_0[0], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #644 (line in Coconut source)
                _coconut_case_match_to_0 = (_coconut_case_match_to_0[0], _coconut_case_match_to_0[1])  #644 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #644 (line in Coconut source)
                _coconut_match_set_name_parts = _coconut.unmatched  #644 (line in Coconut source)
                parts = _coconut.unmatched  #644 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #644 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_case_match_to_0[1]  #644 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_4 is _coconut_match_temp_9 or _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #644 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_4 is not _coconut_match_temp_9 else _coconut_match_temp_9  # type: _coconut_matched_fields  #644 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #644 (line in Coconut source)
                        _coconut_match_set_name_parts = _coconut_match_temp_10[0]  #644 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #644 (line in Coconut source)
            if _coconut_case_match_check_0:  #644 (line in Coconut source)
                parts = _coconut_match_set_name_parts  #644 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #644 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, Just(parts))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #644 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #644 (line in Coconut source)
            return _coconut_tail_call_of(That)(parts)  #645 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #646 (line in Coconut source)
        return _coconut_tail_call_of(error)("NEMap: empty map")  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLookup)  #631 (line in Coconut source)


def splitRoot(m: NEMap[T.Any, V]) -> T.List[NEMap[T.Any, V]]:  #650 (line in Coconut source)
    """
    splitRoot :: NEMap k a -> NonEmpty (NEMap k a)
    """  #653 (line in Coconut source)
    return [NEMap(part) for part in _Map.splitRoot(m) if part]  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #650 (line in Coconut source)


__all__ = [  #657 (line in Coconut source)
    "NEMap",  #658 (line in Coconut source)
    "nonEmptyMap",  #659 (line in Coconut source)
    "toMap",  #660 (line in Coconut source)
    "withNonEmpty",  #661 (line in Coconut source)
    "unsafeFromMap",  #662 (line in Coconut source)
    "insertMap",  #663 (line in Coconut source)
    "insert",  #664 (line in Coconut source)
    "insertMapWith",  #665 (line in Coconut source)
    "insertWith",  #666 (line in Coconut source)
    "insertMapWithKey",  #667 (line in Coconut source)
    "insertWithKey",  #668 (line in Coconut source)
    "insertMapMin",  #669 (line in Coconut source)
    "insertMapMax",  #670 (line in Coconut source)
    "insertLookupWithKey",  #671 (line in Coconut source)
    "singleton",  #672 (line in Coconut source)
    "fromSet",  #673 (line in Coconut source)
    "fromList",  #674 (line in Coconut source)
    "fromListWith",  #675 (line in Coconut source)
    "fromListWithKey",  #676 (line in Coconut source)
    "fromAscList",  #677 (line in Coconut source)
    "foldr1",  #678 (line in Coconut source)
    "foldl1",  #679 (line in Coconut source)
    "fromDistinctAscList",  #680 (line in Coconut source)
    "fromDescList",  #681 (line in Coconut source)
    "fromDistinctDescList",  #682 (line in Coconut source)
    "fromAscListWith",  #683 (line in Coconut source)
    "fromDescListWith",  #684 (line in Coconut source)
    "fromAscListWithKey",  #685 (line in Coconut source)
    "fromDescListWithKey",  #686 (line in Coconut source)
    "adjust",  #687 (line in Coconut source)
    "adjustWithKey",  #688 (line in Coconut source)
    "adjustAt",  #689 (line in Coconut source)
    "adjustMin",  #690 (line in Coconut source)
    "adjustMinWithKey",  #691 (line in Coconut source)
    "adjustMax",  #692 (line in Coconut source)
    "adjustMaxWithKey",  #693 (line in Coconut source)
    "upsert",  #694 (line in Coconut source)
    "alter_",  #695 (line in Coconut source)
    "alterF_",  #696 (line in Coconut source)
    "union",  #697 (line in Coconut source)
    "unionWith",  #698 (line in Coconut source)
    "unionWithKey",  #699 (line in Coconut source)
    "unions",  #700 (line in Coconut source)
    "unionsWith",  #701 (line in Coconut source)
    "map",  #702 (line in Coconut source)
    "mapWithKey",  #703 (line in Coconut source)
    "traverseWithKey",  #704 (line in Coconut source)
    "traverseWithKey1",  #705 (line in Coconut source)
    "mapAccum",  #706 (line in Coconut source)
    "mapAccumWithKey",  #707 (line in Coconut source)
    "mapAccumRWithKey",  #708 (line in Coconut source)
    "mapKeys",  #709 (line in Coconut source)
    "mapKeysWith",  #710 (line in Coconut source)
    "mapKeysMonotonic",  #711 (line in Coconut source)
    "elems",  #712 (line in Coconut source)
    "keys",  #713 (line in Coconut source)
    "keysSet",  #714 (line in Coconut source)
    "toList",  #715 (line in Coconut source)
    "assocs",  #716 (line in Coconut source)
    "toAscList",  #717 (line in Coconut source)
    "toDescList",  #718 (line in Coconut source)
    "minView",  #719 (line in Coconut source)
    "maxView",  #720 (line in Coconut source)
    "partition",  #721 (line in Coconut source)
    "partitionWithKey",  #722 (line in Coconut source)
    "spanAntitone",  #723 (line in Coconut source)
    "splitAt",  #724 (line in Coconut source)
    "mapEither",  #725 (line in Coconut source)
    "mapEitherWithKey",  #726 (line in Coconut source)
    "split",  #727 (line in Coconut source)
    "splitLookup",  #728 (line in Coconut source)
    "splitRoot",  #729 (line in Coconut source)
    "alterF",  #730 (line in Coconut source)
    "lookup",  #731 (line in Coconut source)
    "findWithDefault",  #732 (line in Coconut source)
    "member",  #733 (line in Coconut source)
    "notMember",  #734 (line in Coconut source)
    "lookupLT",  #735 (line in Coconut source)
    "lookupGT",  #736 (line in Coconut source)
    "lookupLE",  #737 (line in Coconut source)
    "lookupGE",  #738 (line in Coconut source)
    "size",  #739 (line in Coconut source)
    "difference",  #740 (line in Coconut source)
    "differenceWith",  #741 (line in Coconut source)
    "differenceWithKey",  #742 (line in Coconut source)
    "intersection",  #743 (line in Coconut source)
    "intersectionWith",  #744 (line in Coconut source)
    "intersectionWithKey",  #745 (line in Coconut source)
    "traverseMaybeWithKey",  #746 (line in Coconut source)
    "foldr",  #747 (line in Coconut source)
    "foldl",  #748 (line in Coconut source)
    "foldr_",  #749 (line in Coconut source)
    "foldl_",  #750 (line in Coconut source)
    "foldrWithKey",  #751 (line in Coconut source)
    "foldlWithKey",  #752 (line in Coconut source)
    "foldrWithKey_",  #753 (line in Coconut source)
    "foldlWithKey_",  #754 (line in Coconut source)
    "foldMapWithKey",  #755 (line in Coconut source)
    "delete",  #756 (line in Coconut source)
    "update",  #757 (line in Coconut source)
    "updateWithKey",  #758 (line in Coconut source)
    "updateLookupWithKey",  #759 (line in Coconut source)
    "alter",  #760 (line in Coconut source)
    "filter",  #761 (line in Coconut source)
    "filterWithKey",  #762 (line in Coconut source)
    "restrictKeys",  #763 (line in Coconut source)
    "withoutKeys",  #764 (line in Coconut source)
    "takeWhileAntitone",  #765 (line in Coconut source)
    "dropWhileAntitone",  #766 (line in Coconut source)
    "mapMaybe",  #767 (line in Coconut source)
    "mapMaybeWithKey",  #768 (line in Coconut source)
    "isSubmapOf",  #769 (line in Coconut source)
    "isSubmapOfBy",  #770 (line in Coconut source)
    "isProperSubmapOf",  #771 (line in Coconut source)
    "isProperSubmapOfBy",  #772 (line in Coconut source)
    "lookupIndex",  #773 (line in Coconut source)
    "findIndex",  #774 (line in Coconut source)
    "elemAt",  #775 (line in Coconut source)
    "updateAt",  #776 (line in Coconut source)
    "deleteAt",  #777 (line in Coconut source)
    "take",  #778 (line in Coconut source)
    "drop",  #779 (line in Coconut source)
    "findMin",  #780 (line in Coconut source)
    "findMax",  #781 (line in Coconut source)
    "deleteMin",  #782 (line in Coconut source)
    "deleteMax",  #783 (line in Coconut source)
    "deleteFindMin",  #784 (line in Coconut source)
    "deleteFindMax",  #785 (line in Coconut source)
    "updateMin",  #786 (line in Coconut source)
    "updateMax",  #787 (line in Coconut source)
    "updateMinWithKey",  #788 (line in Coconut source)
    "updateMaxWithKey",  #789 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f"]  #790 (line in Coconut source)
