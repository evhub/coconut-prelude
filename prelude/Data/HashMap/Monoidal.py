#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xdf26f8d0

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/HashMap/Monoidal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.HashMap.Monoidal: Data.Map.Monoidal's maps (a HashMap is a Map here), with
a function to change what's at a key as if there were a mempty wherever there
isn't anything.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import mempty_as  #9 (line in Coconut source)
from prelude.Data.Map.Monoidal import delete  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import elems  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import filterWithKey  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import fromList  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import fromListWith  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import getMonoidalMap  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import insert  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import insertWith  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import keys  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import lookup  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import map  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import mapKeys  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import member  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import MonoidalMap  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import notMember  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import singleton  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import size  # NOQA (re-exported)  #10 (line in Coconut source)
from prelude.Data.Map.Monoidal import toList  # NOQA (re-exported)  #10 (line in Coconut source)

MonoidalHashMap = MonoidalMap  #31 (line in Coconut source)
getMonoidalHashMap = getMonoidalMap  #32 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #35 (line in Coconut source)

def lookupM(k: _coconut_typevar_K_0, m: T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]) -> _coconut_typevar_V_0:  #35 (line in Coconut source)
    """
    lookupM :: (Eq k, Hashable k, Monoid v) => k -> MonoidalHashMap k v -> v
    -- what's at a key, or mempty (Mempty, if there's nothing in the map to
    --  tell its type from)
    """  #40 (line in Coconut source)
    return m[k] if k in m else T.cast(_coconut_typevar_V_0, mempty_as(next(iter(m.values()))) if m else mempty)  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupM)  #35 (line in Coconut source)


_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #44 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #44 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def modify(func: _coconut.typing.Callable[[_coconut_typevar_V_1], _coconut_typevar_V_1], k: _coconut_typevar_K_1, m: T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]) -> MonoidalMap[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #44 (line in Coconut source)
    """
    modify :: (Monoid a, Hashable k, Eq k) => (a -> a) -> k -> MonoidalHashMap k a -> MonoidalHashMap k a
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(lookupM(k, m)), m)  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modify)  #44 (line in Coconut source)


_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #51 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #51 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def modifyDef(  #51 (line in Coconut source)
    default: _coconut_typevar_V_2,  #52 (line in Coconut source)
    func: _coconut.typing.Callable[[_coconut_typevar_V_2], _coconut_typevar_V_2],  #53 (line in Coconut source)
    k: _coconut_typevar_K_2,  #54 (line in Coconut source)
    m: T.Mapping[_coconut_typevar_K_2, _coconut_typevar_V_2]  #55 (line in Coconut source)
    ) -> MonoidalMap[_coconut_typevar_K_2, _coconut_typevar_V_2]:  #56 (line in Coconut source)
    """
    modifyDef :: (Hashable k, Eq k) => a -> (a -> a) -> k -> MonoidalHashMap k a -> MonoidalHashMap k a
    -- default is what's put there if there's nothing yet
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(m[k]) if k in m else default, m)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyDef)  #51 (line in Coconut source)


__all__ = [  #64 (line in Coconut source)
    "delete",  #65 (line in Coconut source)
    "elems",  #66 (line in Coconut source)
    "filterWithKey",  #67 (line in Coconut source)
    "fromList",  #68 (line in Coconut source)
    "fromListWith",  #69 (line in Coconut source)
    "insert",  #70 (line in Coconut source)
    "insertWith",  #71 (line in Coconut source)
    "keys",  #72 (line in Coconut source)
    "lookup",  #73 (line in Coconut source)
    "map",  #74 (line in Coconut source)
    "mapKeys",  #75 (line in Coconut source)
    "member",  #76 (line in Coconut source)
    "notMember",  #77 (line in Coconut source)
    "singleton",  #78 (line in Coconut source)
    "size",  #79 (line in Coconut source)
    "toList",  #80 (line in Coconut source)
    "MonoidalHashMap",  #81 (line in Coconut source)
    "getMonoidalHashMap",  #82 (line in Coconut source)
    "lookupM",  #83 (line in Coconut source)
    "modify",  #84 (line in Coconut source)
    "modifyDef"]  #85 (line in Coconut source)
