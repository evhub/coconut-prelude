#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x502dbd99

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Aeson/KeyMap.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Aeson.KeyMap (the aeson package): the contents of an Object, a
frozendict from strs, with the functions of Data.Map.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.foldable import traverse  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.Data.Map import alterF  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import delete  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import difference  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import elems  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import empty  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import filter  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import filterWithKey  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import foldMapWithKey  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import foldl  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import foldl_  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import foldr  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import foldr_  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import foldrWithKey  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import fromList  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import fromListWith  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import insert  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import insertWith  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import intersection  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import intersectionWith  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import intersectionWithKey  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import keys  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import lookup  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import map  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import mapMaybe  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import mapMaybeWithKey  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import mapWithKey  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import member  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import null  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import singleton  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import size  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import toAscList  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import toList  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import traverseWithKey  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import union  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import unionWith  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Map import unionWithKey  # NOQA (re-exported)  #9 (line in Coconut source)
from prelude.Data.Semialign import alignWith  # NOQA (re-exported)  #47 (line in Coconut source)


_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    KeyMap = _coconut.TypeAliasType("KeyMap", 'T.Mapping[str, _coconut_typevar_V_0]', type_params=(_coconut_typevar_V_0,))  # type: _coconut.typing.TypeAlias  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    KeyMap = _coconut_type_alias('KeyMap', 'T.Mapping[str, _coconut_typevar_V_0]', _coconut.globals(), None, None, (_coconut_typevar_V_0,))  #50 (line in Coconut source)



_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #53 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #53 (line in Coconut source)

def mapKeyVal(  #53 (line in Coconut source)
    func_key: _coconut.typing.Callable[[_coconut_typevar_K_0], _coconut_typevar_W_0],  #54 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_V_1], T.Any],  #55 (line in Coconut source)
    m: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_1]  #56 (line in Coconut source)
    ) -> T.Mapping[_coconut_typevar_W_0, T.Any]:  #57 (line in Coconut source)
    """
    mapKeyVal :: (Text -> Key) -> (v1 -> v2) -> Map Text v1 -> KeyMap v2
    """  #60 (line in Coconut source)
    return _coconut_frozendict({func_key(k): func(v) for k, v in m.items()})  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeyVal)  #53 (line in Coconut source)


_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #64 (line in Coconut source)

def fromMap(m: T.Mapping[str, _coconut_typevar_V_2]) -> KeyMap[_coconut_typevar_V_2]:  #64 (line in Coconut source)
    """
    fromMap :: Map Key v -> KeyMap v
    """  #67 (line in Coconut source)
    return _coconut_frozendict({**m})  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromMap)  #64 (line in Coconut source)


toMap = fromMap  #71 (line in Coconut source)
fromHashMap = fromMap  #72 (line in Coconut source)
toHashMap = fromMap  #73 (line in Coconut source)
fromMapText = fromMap  #74 (line in Coconut source)
toMapText = fromMap  #75 (line in Coconut source)
fromHashMapText = fromMap  #76 (line in Coconut source)
toHashMapText = fromMap  #77 (line in Coconut source)


__all__ = [  #80 (line in Coconut source)
    "KeyMap",  #81 (line in Coconut source)
    "alterF",  #82 (line in Coconut source)
    "delete",  #83 (line in Coconut source)
    "difference",  #84 (line in Coconut source)
    "elems",  #85 (line in Coconut source)
    "empty",  #86 (line in Coconut source)
    "filter",  #87 (line in Coconut source)
    "filterWithKey",  #88 (line in Coconut source)
    "foldMapWithKey",  #89 (line in Coconut source)
    "foldl",  #90 (line in Coconut source)
    "foldl_",  #91 (line in Coconut source)
    "foldr",  #92 (line in Coconut source)
    "foldr_",  #93 (line in Coconut source)
    "foldrWithKey",  #94 (line in Coconut source)
    "fromList",  #95 (line in Coconut source)
    "fromListWith",  #96 (line in Coconut source)
    "insert",  #97 (line in Coconut source)
    "insertWith",  #98 (line in Coconut source)
    "intersection",  #99 (line in Coconut source)
    "intersectionWith",  #100 (line in Coconut source)
    "intersectionWithKey",  #101 (line in Coconut source)
    "keys",  #102 (line in Coconut source)
    "lookup",  #103 (line in Coconut source)
    "map",  #104 (line in Coconut source)
    "mapMaybe",  #105 (line in Coconut source)
    "mapMaybeWithKey",  #106 (line in Coconut source)
    "mapWithKey",  #107 (line in Coconut source)
    "member",  #108 (line in Coconut source)
    "null",  #109 (line in Coconut source)
    "singleton",  #110 (line in Coconut source)
    "size",  #111 (line in Coconut source)
    "toAscList",  #112 (line in Coconut source)
    "toList",  #113 (line in Coconut source)
    "traverse",  #114 (line in Coconut source)
    "traverseWithKey",  #115 (line in Coconut source)
    "union",  #116 (line in Coconut source)
    "unionWith",  #117 (line in Coconut source)
    "unionWithKey",  #118 (line in Coconut source)
    "alignWith",  #119 (line in Coconut source)
    "mapKeyVal",  #120 (line in Coconut source)
    "fromMap",  #121 (line in Coconut source)
    "toMap",  #122 (line in Coconut source)
    "fromHashMap",  #123 (line in Coconut source)
    "toHashMap",  #124 (line in Coconut source)
    "fromMapText",  #125 (line in Coconut source)
    "toMapText",  #126 (line in Coconut source)
    "fromHashMapText",  #127 (line in Coconut source)
    "toHashMapText"]  #128 (line in Coconut source)
