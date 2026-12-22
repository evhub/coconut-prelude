#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa030f0a2

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../prelude-source/Data/IntMap/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.IntMap: maps from Int keys (Haskell's Data.IntMap.Strict). Since a
Data.Map is a frozendict accepting any ordered keys, an IntMap is just a
Map, and this module re-exports Data.Map.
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



from prelude.Data.Map import Map  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import empty  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import singleton  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import fromList  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import fromAscList  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import fromDistinctAscList  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import fromListWith  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import fromListWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import fromSet  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import insert  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import insertWith  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import insertWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import delete  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import adjust  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import adjustWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import update  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import alter  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import alterF  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import insertLookupWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import updateLookupWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapEither  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapEitherWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mergeWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import compose  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import splitAt  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import lookup  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import index  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import findWithDefault  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import member  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import notMember  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import size  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import null  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import lookupLT  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import lookupGT  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import lookupLE  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import lookupGE  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import union  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import unionWith  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import unionWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import unions  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import unionsWith  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import difference  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import differenceWith  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import intersection  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import intersectionWith  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import withoutKeys  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import restrictKeys  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import disjoint  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import isSubmapOf  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import map  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapKeys  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapKeysWith  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import traverseWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapAccum  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapAccumWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapMaybe  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapMaybeWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldr  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldl  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldrWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldlWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldMapWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import elems  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import keys  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import keysSet  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import toList  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import assocs  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import toAscList  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import toDescList  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import filter  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import filterWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import partition  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import partitionWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import split  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import splitLookup  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import lookupIndex  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import findIndex  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import elemAt  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import take  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import drop  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import lookupMin  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import lookupMax  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import findMin  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import findMax  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import deleteMin  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import deleteMax  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import minViewWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import maxViewWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import minView  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import maxView  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import updateWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import intersectionWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapAccumRWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import mapKeysMonotonic  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldr_  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldl_  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldrWithKey_  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import foldlWithKey_  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import isSubmapOfBy  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import isProperSubmapOf  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import spanAntitone  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import takeWhileAntitone  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import dropWhileAntitone  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import splitRoot  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import updateAt  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import deleteAt  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import deleteFindMin  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import deleteFindMax  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import updateMinWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import updateMaxWithKey  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import updateMin  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import updateMax  # NOQA (re-exported)  #7 (line in Coconut source)
from prelude.Data.Map import argSet  # NOQA (re-exported)  #7 (line in Coconut source)


IntMap = Map  #125 (line in Coconut source)
Key = int  #126 (line in Coconut source)


__all__ = ["IntMap", "Key", "Map", "empty", "singleton", "fromList", "fromAscList", "fromDistinctAscList", "fromListWith", "fromListWithKey", "fromSet", "insert", "insertWith", "insertWithKey", "delete", "adjust", "adjustWithKey", "update", "alter", "alterF", "insertLookupWithKey", "updateLookupWithKey", "mapEither", "mapEitherWithKey", "mergeWithKey", "compose", "splitAt", "lookup", "index", "findWithDefault", "member", "notMember", "size", "null", "lookupLT", "lookupGT", "lookupLE", "lookupGE", "union", "unionWith", "unionWithKey", "unions", "unionsWith", "difference", "differenceWith", "intersection", "intersectionWith", "withoutKeys", "restrictKeys", "disjoint", "isSubmapOf", "map", "mapWithKey", "mapKeys", "mapKeysWith", "traverseWithKey", "mapAccum", "mapAccumWithKey", "mapMaybe", "mapMaybeWithKey", "foldr", "foldl", "foldrWithKey", "foldlWithKey", "foldMapWithKey", "elems", "keys", "keysSet", "toList", "assocs", "toAscList", "toDescList", "filter", "filterWithKey", "partition", "partitionWithKey", "split", "splitLookup", "lookupIndex", "findIndex", "elemAt", "take", "drop", "lookupMin", "lookupMax", "findMin", "findMax", "deleteMin", "deleteMax", "minViewWithKey", "maxViewWithKey", "minView", "maxView", "updateWithKey", "intersectionWithKey", "mapAccumRWithKey", "mapKeysMonotonic", "foldr_", "foldl_", "foldrWithKey_", "foldlWithKey_", "isSubmapOfBy", "isProperSubmapOf", "spanAntitone", "takeWhileAntitone", "dropWhileAntitone", "splitRoot", "updateAt", "deleteAt", "deleteFindMin", "deleteFindMax", "updateMinWithKey", "updateMaxWithKey", "updateMin", "updateMax", "argSet"]  #129 (line in Coconut source)
