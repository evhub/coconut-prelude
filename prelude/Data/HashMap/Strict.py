#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9aa1860d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/HashMap/Strict.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.HashMap.Strict (the unordered-containers package): hash maps. A
Data.Map is already a frozendict, which is a hash map, so this module
re-exports Data.Map under unordered-containers' API (HashMap is Map),
adding the few functions Data.Map lacks.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.Data.Map import Map  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import empty  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import singleton  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import null  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import size  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import member  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import lookup  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import findWithDefault  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import insert  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import insertWith  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import delete  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import adjust  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import update  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import alter  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import isSubmapOf  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import union  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import unionWith  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import unionWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import unions  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import map  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import mapWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import traverseWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import mapKeys  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import difference  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import differenceWith  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import intersection  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import intersectionWith  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import foldMapWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import foldr  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import foldl  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import foldrWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import foldlWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import filter  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import filterWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import mapMaybe  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import mapMaybeWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import keys  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import elems  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import toList  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import fromList  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import fromListWith  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import fromListWithKey  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import keysSet  # NOQA (re-exported)  #11 (line in Coconut source)
from prelude.Data.Map import disjoint  # NOQA (re-exported)  #11 (line in Coconut source)

HashMap = Map  #58 (line in Coconut source)

#: lookupDefault :: (Eq k, Hashable k) => v -> k -> HashMap k v -> v
lookupDefault = findWithDefault  #61 (line in Coconut source)

foldr_ = foldr  #63 (line in Coconut source)
foldl_ = foldl  #64 (line in Coconut source)
foldrWithKey_ = foldrWithKey  #65 (line in Coconut source)
foldlWithKey_ = foldlWithKey  #66 (line in Coconut source)


def alterF(func: _coconut.typing.Callable[[T.Any], T.Any], k: T.Any, m: T.Mapping[T.Any, T.Any]) -> T.Any:  #69 (line in Coconut source)
    """
    alterF :: (Functor f, Eq k, Hashable k) => (Maybe v -> f (Maybe v)) -> k -> HashMap k v -> f (HashMap k v)
    """  #72 (line in Coconut source)
    return fmap(_coconut_partial(maybe, delete(k, m), _coconut_complex_partial(insert, {0: k, 2: m}, 3, ())), func(lookup(k, m)))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF)  #69 (line in Coconut source)


def isSubmapOfBy(  #76 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], bool],  #77 (line in Coconut source)
    m1: T.Mapping[T.Any, T.Any],  #78 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #79 (line in Coconut source)
    ) -> bool:  #80 (line in Coconut source)
    """
    isSubmapOfBy :: (Eq k, Hashable k) => (v1 -> v2 -> Bool) -> HashMap k v1 -> HashMap k v2 -> Bool
    """  #83 (line in Coconut source)
    return all((k in m2 and func(v, m2[k]) for k, v in m1.items()))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOfBy)  #76 (line in Coconut source)


def compose(  #87 (line in Coconut source)
    bc: T.Mapping[T.Any, T.Any],  #88 (line in Coconut source)
    ab: T.Mapping[T.Any, T.Any]  #89 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #90 (line in Coconut source)
    """
    compose :: (Eq b, Hashable b) => HashMap b c -> HashMap a b -> HashMap a c
    -- the composition of two maps: a key of ab maps to bc[ab[key]], if that exists
    """  #94 (line in Coconut source)
    return _coconut_frozendict({a: bc[b] for a, b in ab.items() if b in bc})  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #87 (line in Coconut source)


def intersectionWithKey(  #98 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #99 (line in Coconut source)
    m1: T.Mapping[T.Any, T.Any],  #100 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #101 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #102 (line in Coconut source)
    """
    intersectionWithKey :: (Eq k, Hashable k) => (k -> v1 -> v2 -> v3) -> HashMap k v1 -> HashMap k v2 -> HashMap k v3
    """  #105 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v, m2[k]) for k, v in m1.items() if k in m2})  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWithKey)  #98 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def differenceWithKey(  #109 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], Maybe[T.Any]],  #110 (line in Coconut source)
    m1: T.Mapping[T.Any, T.Any],  #111 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #112 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #113 (line in Coconut source)
    """
    differenceWithKey :: Eq k => (k -> v -> w -> Maybe v) -> HashMap k v -> HashMap k w -> HashMap k v
    -- m1, with func deciding what happens to the keys that m2 has too
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybeWithKey)(lambda k, x: func(k, x, m2[k]) if k in m2 else Just(x), m1)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWithKey)  #109 (line in Coconut source)


def lookupKey(k: T.Any, m: T.Mapping[T.Any, T.Any]) -> Maybe[T.Any]:  #121 (line in Coconut source)
    """
    lookupKey :: Hashable k => k -> HashMap k v -> Maybe k
    -- m's own copy of a key that's equal to k
    """  #125 (line in Coconut source)
    return next((Just(key) for key in m if key == k), nothing) if k in m else nothing  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupKey)  #121 (line in Coconut source)


__all__ = [  #129 (line in Coconut source)
    "lookupDefault",  #130 (line in Coconut source)
    "alterF",  #131 (line in Coconut source)
    "isSubmapOfBy",  #132 (line in Coconut source)
    "compose",  #133 (line in Coconut source)
    "intersectionWithKey",  #134 (line in Coconut source)
    "foldr_",  #135 (line in Coconut source)
    "foldl_",  #136 (line in Coconut source)
    "foldrWithKey_",  #137 (line in Coconut source)
    "foldlWithKey_",  #138 (line in Coconut source)
    "HashMap",  #139 (line in Coconut source)
    "empty",  #140 (line in Coconut source)
    "singleton",  #141 (line in Coconut source)
    "null",  #142 (line in Coconut source)
    "size",  #143 (line in Coconut source)
    "member",  #144 (line in Coconut source)
    "lookup",  #145 (line in Coconut source)
    "findWithDefault",  #146 (line in Coconut source)
    "insert",  #147 (line in Coconut source)
    "insertWith",  #148 (line in Coconut source)
    "delete",  #149 (line in Coconut source)
    "adjust",  #150 (line in Coconut source)
    "update",  #151 (line in Coconut source)
    "alter",  #152 (line in Coconut source)
    "isSubmapOf",  #153 (line in Coconut source)
    "union",  #154 (line in Coconut source)
    "unionWith",  #155 (line in Coconut source)
    "unionWithKey",  #156 (line in Coconut source)
    "unions",  #157 (line in Coconut source)
    "map",  #158 (line in Coconut source)
    "mapWithKey",  #159 (line in Coconut source)
    "traverseWithKey",  #160 (line in Coconut source)
    "mapKeys",  #161 (line in Coconut source)
    "difference",  #162 (line in Coconut source)
    "differenceWith",  #163 (line in Coconut source)
    "intersection",  #164 (line in Coconut source)
    "intersectionWith",  #165 (line in Coconut source)
    "foldMapWithKey",  #166 (line in Coconut source)
    "foldr",  #167 (line in Coconut source)
    "foldl",  #168 (line in Coconut source)
    "foldrWithKey",  #169 (line in Coconut source)
    "foldlWithKey",  #170 (line in Coconut source)
    "filter",  #171 (line in Coconut source)
    "filterWithKey",  #172 (line in Coconut source)
    "mapMaybe",  #173 (line in Coconut source)
    "mapMaybeWithKey",  #174 (line in Coconut source)
    "keys",  #175 (line in Coconut source)
    "elems",  #176 (line in Coconut source)
    "toList",  #177 (line in Coconut source)
    "fromList",  #178 (line in Coconut source)
    "fromListWith",  #179 (line in Coconut source)
    "fromListWithKey",  #180 (line in Coconut source)
    "keysSet",  #181 (line in Coconut source)
    "lookupKey",  #182 (line in Coconut source)
    "differenceWithKey",  #183 (line in Coconut source)
    "disjoint"]  #184 (line in Coconut source)
