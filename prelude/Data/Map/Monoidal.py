#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1e0260b7

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Map/Monoidal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Map.Monoidal (the monoidal-containers package): maps whose <> combines
the values that have the same key, rather than keeping the first one.

    words = MonoidalMap({"a": Sum(1)}) <> MonoidalMap({"a": Sum(2), "b": Sum(1)})
    words == MonoidalMap({"a": Sum(3), "b": Sum(1)})

So counting, grouping, and the like can be a foldMap, and maps of maps combine
all the way down. A MonoidalMap is a frozendict, so everything that takes a map
takes one, and what's here is Data.Map's functions, except that the maps that
they return are MonoidalMaps.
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
from functools import wraps  #15 (line in Coconut source)

import prelude.Data.Map as _Map  #17 (line in Coconut source)
from prelude.base.classes import fmap  #18 (line in Coconut source)
from prelude.base.classes import mappend  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.Data.Map import assocs  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import elemAt  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import elems  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import findIndex  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import findMax  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import findMin  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import findWithDefault  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldMapWithKey  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldl  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldlWithKey  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldlWithKey_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldl_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldr  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldrWithKey  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldrWithKey_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import foldr_  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import isProperSubmapOf  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import isProperSubmapOfBy  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import isSubmapOf  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import isSubmapOfBy  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import keys  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import keysSet  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import lookup  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import lookupGE  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import lookupGT  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import lookupIndex  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import lookupLE  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import lookupLT  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import lookupMax  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import lookupMin  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import member  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import notMember  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import null  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import size  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import toAscList  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import toDescList  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import toList  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import valid  # NOQA (re-exported)  #20 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21  # NOQA (re-exported)  #60 (line in Coconut source)
from prelude.Data.Map import _coconut_op_U21_U3f  # NOQA (re-exported)  #60 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #63 (line in Coconut source)
class MonoidalMap(frozendict[_coconut_typevar_K_0, _coconut_typevar_V_0], _coconut.typing.Generic[_coconut_typevar_K_0, _coconut_typevar_V_0]):  #63 (line in Coconut source)
    """
    newtype MonoidalMap k a = MonoidalMap {getMonoidalMap :: Map k a}
    -- a Monoid if its values are a Semigroup
    """  #67 (line in Coconut source)

    def __mappend__(self, other: T.Any, /) -> MonoidalMap[_coconut_typevar_K_0, _coconut_typevar_V_0]:  #69 (line in Coconut source)
        return MonoidalMap(  #69 (line in Coconut source)
            _Map.unionWith(mappend, self, other))  #70 (line in Coconut source)


    @staticmethod  #73 (line in Coconut source)
    def __mempty__() -> MonoidalMap[T.Any, T.Any]:  #74 (line in Coconut source)
        return MonoidalMap()  #74 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #74 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #74 (line in Coconut source)

_coconut_typevar_K_1 = _coconut.typing.TypeVar("_coconut_typevar_K_1", infer_variance=True)  #77 (line in Coconut source)
_coconut_typevar_V_1 = _coconut.typing.TypeVar("_coconut_typevar_V_1", infer_variance=True)  #77 (line in Coconut source)

@_coconut_tco  #80 (line in Coconut source)
def getMonoidalMap(m: MonoidalMap[_coconut_typevar_K_1, _coconut_typevar_V_1]) -> T.Mapping[_coconut_typevar_K_1, _coconut_typevar_V_1]:  #77 (line in Coconut source)
    """
    getMonoidalMap :: MonoidalMap k a -> Map k a
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(m)  #81 (line in Coconut source)


# Data.Map's functions, by where the maps are in what they return:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getMonoidalMap)  #77 (line in Coconut source)


_coconut_typevar_P_0 = _coconut.typing.ParamSpec("_coconut_typevar_P_0")  #87 (line in Coconut source)
_coconut_typevar_K_2 = _coconut.typing.TypeVar("_coconut_typevar_K_2", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_V_2 = _coconut.typing.TypeVar("_coconut_typevar_V_2", infer_variance=True)  #87 (line in Coconut source)

def _kept(func: _coconut.typing.Callable[_coconut_typevar_P_0, T.Mapping[_coconut_typevar_K_2, _coconut_typevar_V_2]]) -> _coconut.typing.Callable[_coconut_typevar_P_0, MonoidalMap[_coconut_typevar_K_2, _coconut_typevar_V_2]]:  #87 (line in Coconut source)
    @wraps(func)  #88 (line in Coconut source)
    def with_monoidal(*args: _coconut_typevar_P_0.args, **kwargs: _coconut_typevar_P_0.kwargs) -> MonoidalMap[_coconut_typevar_K_2, _coconut_typevar_V_2]:  #89 (line in Coconut source)
        return (MonoidalMap(func(*args, **kwargs)))  #90 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_0": lambda: _coconut_typevar_P_0, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_2": lambda: _coconut_typevar_K_2, "_coconut_typevar_V_2": lambda: _coconut_typevar_V_2})  #88 (line in Coconut source)


    return with_monoidal  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept)  #87 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.ParamSpec("_coconut_typevar_P_1")  #96 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #96 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #96 (line in Coconut source)

def _kept_both(  #96 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_1, (_coconut.typing.Tuple[T.Mapping[_coconut_typevar_K_3, _coconut_typevar_V_3], T.Mapping[_coconut_typevar_K_3, _coconut_typevar_W_0]])]) -> _coconut.typing.Callable[_coconut_typevar_P_1, (_coconut.typing.Tuple[MonoidalMap[_coconut_typevar_K_3, _coconut_typevar_V_3], MonoidalMap[_coconut_typevar_K_3, _coconut_typevar_W_0]])]:  #97 (line in Coconut source)
    @wraps(func)  #99 (line in Coconut source)
    def with_monoidal(  #100 (line in Coconut source)
        *args: _coconut_typevar_P_1.args,  #101 (line in Coconut source)
        **kwargs: _coconut_typevar_P_1.kwargs) -> (  #102 (line in Coconut source)
        _coconut.typing.Tuple[MonoidalMap[_coconut_typevar_K_3, _coconut_typevar_V_3], MonoidalMap[_coconut_typevar_K_3, _coconut_typevar_W_0]]):  #103 (line in Coconut source)
        m1, m2 = func(*args, **kwargs)  #104 (line in Coconut source)
        return (MonoidalMap(m1), MonoidalMap(m2))  #105 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_1": lambda: _coconut_typevar_P_1, "_coconut": lambda: _coconut, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_3": lambda: _coconut_typevar_K_3, "_coconut_typevar_V_3": lambda: _coconut_typevar_V_3, "_coconut_typevar_W_0": lambda: _coconut_typevar_W_0})  #99 (line in Coconut source)


    return with_monoidal  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_both)  #96 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.ParamSpec("_coconut_typevar_P_2")  #110 (line in Coconut source)
_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #110 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #110 (line in Coconut source)

def _kept_ends(  #110 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_2, (_coconut.typing.Tuple[T.Mapping[_coconut_typevar_K_4, _coconut_typevar_V_4], _coconut_typevar_W_1, T.Mapping[_coconut_typevar_K_4, _coconut_typevar_V_4]])]) -> _coconut.typing.Callable[_coconut_typevar_P_2, (_coconut.typing.Tuple[MonoidalMap[_coconut_typevar_K_4, _coconut_typevar_V_4], _coconut_typevar_W_1, MonoidalMap[_coconut_typevar_K_4, _coconut_typevar_V_4]])]:  #111 (line in Coconut source)
    @wraps(func)  #113 (line in Coconut source)
    def with_monoidal(  #114 (line in Coconut source)
        *args: _coconut_typevar_P_2.args,  #115 (line in Coconut source)
        **kwargs: _coconut_typevar_P_2.kwargs) -> (  #116 (line in Coconut source)
        _coconut.typing.Tuple[MonoidalMap[_coconut_typevar_K_4, _coconut_typevar_V_4], _coconut_typevar_W_1, MonoidalMap[_coconut_typevar_K_4, _coconut_typevar_V_4]]):  #117 (line in Coconut source)
        m1, x, m2 = func(*args, **kwargs)  #118 (line in Coconut source)
        return (MonoidalMap(m1), x, MonoidalMap(m2))  #119 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_2": lambda: _coconut_typevar_P_2, "_coconut": lambda: _coconut, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_4": lambda: _coconut_typevar_K_4, "_coconut_typevar_V_4": lambda: _coconut_typevar_V_4, "_coconut_typevar_W_1": lambda: _coconut_typevar_W_1})  #113 (line in Coconut source)


    return with_monoidal  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_ends)  #110 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.ParamSpec("_coconut_typevar_P_3")  #124 (line in Coconut source)
_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #124 (line in Coconut source)
_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #124 (line in Coconut source)

def _kept_second(  #124 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_3, (_coconut.typing.Tuple[_coconut_typevar_W_2, T.Mapping[_coconut_typevar_K_5, _coconut_typevar_V_5]])]) -> _coconut.typing.Callable[_coconut_typevar_P_3, (_coconut.typing.Tuple[_coconut_typevar_W_2, MonoidalMap[_coconut_typevar_K_5, _coconut_typevar_V_5]])]:  #125 (line in Coconut source)
    @wraps(func)  #127 (line in Coconut source)
    def with_monoidal(*args: _coconut_typevar_P_3.args, **kwargs: _coconut_typevar_P_3.kwargs) -> (_coconut.typing.Tuple[_coconut_typevar_W_2, MonoidalMap[_coconut_typevar_K_5, _coconut_typevar_V_5]]):  #128 (line in Coconut source)
        x, m = func(*args, **kwargs)  #129 (line in Coconut source)
        return (x, MonoidalMap(m))  #130 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_3": lambda: _coconut_typevar_P_3, "_coconut": lambda: _coconut, "_coconut_typevar_W_2": lambda: _coconut_typevar_W_2, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_5": lambda: _coconut_typevar_K_5, "_coconut_typevar_V_5": lambda: _coconut_typevar_V_5})  #127 (line in Coconut source)


    return with_monoidal  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_second)  #124 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.ParamSpec("_coconut_typevar_P_4")  #135 (line in Coconut source)
_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #135 (line in Coconut source)
_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #135 (line in Coconut source)

def _kept_view(  #135 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_4, Maybe[(_coconut.typing.Tuple[_coconut_typevar_W_3, T.Mapping[_coconut_typevar_K_6, _coconut_typevar_V_6]])]]) -> _coconut.typing.Callable[_coconut_typevar_P_4, Maybe[(_coconut.typing.Tuple[_coconut_typevar_W_3, MonoidalMap[_coconut_typevar_K_6, _coconut_typevar_V_6]])]]:  #136 (line in Coconut source)
    @wraps(func)  #138 (line in Coconut source)
    @_coconut_tco  #139 (line in Coconut source)
    def with_monoidal(  #139 (line in Coconut source)
        *args: _coconut_typevar_P_4.args,  #140 (line in Coconut source)
        **kwargs: _coconut_typevar_P_4.kwargs  #141 (line in Coconut source)
        ) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_W_3, MonoidalMap[_coconut_typevar_K_6, _coconut_typevar_V_6]])]:  #142 (line in Coconut source)
        return _coconut_tail_call_of(func(*args, **kwargs).__fmap__)(lambda pair: (pair[0], MonoidalMap(pair[1])))  #143 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_4": lambda: _coconut_typevar_P_4, "Maybe": lambda: Maybe, "_coconut": lambda: _coconut, "_coconut_typevar_W_3": lambda: _coconut_typevar_W_3, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_6": lambda: _coconut_typevar_K_6, "_coconut_typevar_V_6": lambda: _coconut_typevar_V_6})  #138 (line in Coconut source)


    return with_monoidal  #145 (line in Coconut source)


#: empty :: MonoidalMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_view)  #135 (line in Coconut source)


empty: MonoidalMap[T.Any, T.Any] = MonoidalMap()  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #152 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #152 (line in Coconut source)

def singleton(k: _coconut_typevar_K_7, x: _coconut_typevar_V_7) -> MonoidalMap[_coconut_typevar_K_7, _coconut_typevar_V_7]:  #152 (line in Coconut source)
    """
    singleton :: k -> a -> MonoidalMap k a
    """  #155 (line in Coconut source)
    return MonoidalMap({k: x})  #156 (line in Coconut source)


#: adjust :: Ord k => (a -> a) -> k -> MonoidalMap k a -> MonoidalMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #152 (line in Coconut source)


adjust = _kept(_Map.adjust)  #160 (line in Coconut source)
#: adjustWithKey :: Ord k => (k -> a -> a) -> k -> MonoidalMap k a -> MonoidalMap k a
adjustWithKey = _kept(_Map.adjustWithKey)  #162 (line in Coconut source)
#: alter :: Ord k => (Maybe a -> Maybe a) -> k -> MonoidalMap k a -> MonoidalMap k a
alter = _kept(_Map.alter)  #164 (line in Coconut source)
#: delete :: Ord k => k -> MonoidalMap k a -> MonoidalMap k a
delete = _kept(_Map.delete)  #166 (line in Coconut source)
#: deleteAt :: Int -> MonoidalMap k a -> MonoidalMap k a
deleteAt = _kept(_Map.deleteAt)  #168 (line in Coconut source)
#: take :: Int -> MonoidalMap k a -> MonoidalMap k a
take = _kept(_Map.take)  #170 (line in Coconut source)
#: drop :: Int -> MonoidalMap k a -> MonoidalMap k a
drop = _kept(_Map.drop)  #172 (line in Coconut source)
#: splitAt :: Int -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
splitAt = _kept_both(_Map.splitAt)  #174 (line in Coconut source)
#: deleteFindMax :: MonoidalMap k a -> ((k, a), MonoidalMap k a)
deleteFindMax = _kept_second(_Map.deleteFindMax)  #176 (line in Coconut source)
#: deleteFindMin :: MonoidalMap k a -> ((k, a), MonoidalMap k a)
deleteFindMin = _kept_second(_Map.deleteFindMin)  #178 (line in Coconut source)
#: deleteMax :: MonoidalMap k a -> MonoidalMap k a
deleteMax = _kept(_Map.deleteMax)  #180 (line in Coconut source)
#: deleteMin :: MonoidalMap k a -> MonoidalMap k a
deleteMin = _kept(_Map.deleteMin)  #182 (line in Coconut source)
#: difference :: Ord k => MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k a
difference = _kept(_Map.difference)  #184 (line in Coconut source)
#: differenceWith :: Ord k => (a -> b -> Maybe a) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k a
differenceWith = _kept(_Map.differenceWith)  #186 (line in Coconut source)
#: differenceWithKey :: Ord k => (k -> a -> b -> Maybe a) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k a
differenceWithKey = _kept(_Map.differenceWithKey)  #188 (line in Coconut source)
#: filter :: (a -> Bool) -> MonoidalMap k a -> MonoidalMap k a
filter = _kept(_Map.filter)  #190 (line in Coconut source)
#: filterWithKey :: (k -> a -> Bool) -> MonoidalMap k a -> MonoidalMap k a
filterWithKey = _kept(_Map.filterWithKey)  #192 (line in Coconut source)
#: restrictKeys :: Ord k => MonoidalMap k a -> Set k -> MonoidalMap k a
restrictKeys = _kept(_Map.restrictKeys)  #194 (line in Coconut source)
#: withoutKeys :: Ord k => MonoidalMap k a -> Set k -> MonoidalMap k a
withoutKeys = _kept(_Map.withoutKeys)  #196 (line in Coconut source)
#: fromList :: Ord k => [(k, a)] -> MonoidalMap k a
fromList = _kept(_Map.fromList)  #198 (line in Coconut source)
#: fromListWith :: Ord k => (a -> a -> a) -> [(k, a)] -> MonoidalMap k a
fromListWith = _kept(_Map.fromListWith)  #200 (line in Coconut source)
#: fromListWithKey :: Ord k => (k -> a -> a -> a) -> [(k, a)] -> MonoidalMap k a
fromListWithKey = _kept(_Map.fromListWithKey)  #202 (line in Coconut source)
#: fromSet :: (k -> a) -> Set k -> MonoidalMap k a
fromSet = _kept(_Map.fromSet)  #204 (line in Coconut source)
#: insert :: Ord k => k -> a -> MonoidalMap k a -> MonoidalMap k a
insert = _kept(_Map.insert)  #206 (line in Coconut source)
#: insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> MonoidalMap k a -> (Maybe a, MonoidalMap k a)
insertLookupWithKey = _kept_second(_Map.insertLookupWithKey)  #208 (line in Coconut source)
#: insertWith :: Ord k => (a -> a -> a) -> k -> a -> MonoidalMap k a -> MonoidalMap k a
insertWith = _kept(_Map.insertWith)  #210 (line in Coconut source)
#: insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> MonoidalMap k a -> MonoidalMap k a
insertWithKey = _kept(_Map.insertWithKey)  #212 (line in Coconut source)
#: intersectionWith :: Ord k => (a -> b -> c) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k c
intersectionWith = _kept(_Map.intersectionWith)  #214 (line in Coconut source)
#: intersectionWithKey :: Ord k => (k -> a -> b -> c) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k c
intersectionWithKey = _kept(_Map.intersectionWithKey)  #216 (line in Coconut source)
#: map :: (a -> b) -> MonoidalMap k a -> MonoidalMap k b
map = _kept(_Map.map)  #218 (line in Coconut source)
#: mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> MonoidalMap k b -> (a, MonoidalMap k c)
mapAccumRWithKey = _kept_second(_Map.mapAccumRWithKey)  #220 (line in Coconut source)
#: mapAccum :: (a -> b -> (a, c)) -> a -> MonoidalMap k b -> (a, MonoidalMap k c)
mapAccum = _kept_second(_Map.mapAccum)  #222 (line in Coconut source)
#: mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> MonoidalMap k b -> (a, MonoidalMap k c)
mapAccumWithKey = _kept_second(_Map.mapAccumWithKey)  #224 (line in Coconut source)
#: mapEither :: (a -> Either b c) -> MonoidalMap k a -> (MonoidalMap k b, MonoidalMap k c)
mapEither = _kept_both(_Map.mapEither)  #226 (line in Coconut source)
#: mapEitherWithKey :: (k -> a -> Either b c) -> MonoidalMap k a -> (MonoidalMap k b, MonoidalMap k c)
mapEitherWithKey = _kept_both(_Map.mapEitherWithKey)  #228 (line in Coconut source)
#: mapKeys :: Ord k2 => (k1 -> k2) -> MonoidalMap k1 a -> MonoidalMap k2 a
mapKeys = _kept(_Map.mapKeys)  #230 (line in Coconut source)
#: mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> MonoidalMap k1 a -> MonoidalMap k2 a
mapKeysWith = _kept(_Map.mapKeysWith)  #232 (line in Coconut source)
mapMaybe = _kept(_Map.mapMaybe)  #233 (line in Coconut source)
#: mapMaybeWithKey :: (k -> a -> Maybe b) -> MonoidalMap k a -> MonoidalMap k b
mapMaybeWithKey = _kept(_Map.mapMaybeWithKey)  #235 (line in Coconut source)
#: mapWithKey :: (k -> a -> b) -> MonoidalMap k a -> MonoidalMap k b
mapWithKey = _kept(_Map.mapWithKey)  #237 (line in Coconut source)
#: maxView :: MonoidalMap k a -> Maybe (a, MonoidalMap k a)
maxView = _kept_view(_Map.maxView)  #239 (line in Coconut source)
#: maxViewWithKey :: MonoidalMap k a -> Maybe ((k, a), MonoidalMap k a)
maxViewWithKey = _kept_view(_Map.maxViewWithKey)  #241 (line in Coconut source)
#: mergeWithKey :: Ord k => (k -> a -> b -> Maybe c) -> (MonoidalMap k a -> MonoidalMap k c) -> (MonoidalMap k b -> MonoidalMap k c) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k c
mergeWithKey = _kept(_Map.mergeWithKey)  #243 (line in Coconut source)
#: minView :: MonoidalMap k a -> Maybe (a, MonoidalMap k a)
minView = _kept_view(_Map.minView)  #245 (line in Coconut source)
#: minViewWithKey :: MonoidalMap k a -> Maybe ((k, a), MonoidalMap k a)
minViewWithKey = _kept_view(_Map.minViewWithKey)  #247 (line in Coconut source)
#: partition :: (a -> Bool) -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
partition = _kept_both(_Map.partition)  #249 (line in Coconut source)
#: partitionWithKey :: (k -> a -> Bool) -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
partitionWithKey = _kept_both(_Map.partitionWithKey)  #251 (line in Coconut source)
#: takeWhileAntitone :: (k -> Bool) -> MonoidalMap k a -> MonoidalMap k a
takeWhileAntitone = _kept(_Map.takeWhileAntitone)  #253 (line in Coconut source)
#: dropWhileAntitone :: (k -> Bool) -> MonoidalMap k a -> MonoidalMap k a
dropWhileAntitone = _kept(_Map.dropWhileAntitone)  #255 (line in Coconut source)
#: spanAntitone :: (k -> Bool) -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
spanAntitone = _kept_both(_Map.spanAntitone)  #257 (line in Coconut source)
#: split :: Ord k => k -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
split = _kept_both(_Map.split)  #259 (line in Coconut source)
#: splitLookup :: Ord k => k -> MonoidalMap k a -> (MonoidalMap k a, Maybe a, MonoidalMap k a)
splitLookup = _kept_ends(_Map.splitLookup)  #261 (line in Coconut source)
#: unionWith :: Ord k => (a -> a -> a) -> MonoidalMap k a -> MonoidalMap k a -> MonoidalMap k a
unionWith = _kept(_Map.unionWith)  #263 (line in Coconut source)
#: unionWithKey :: Ord k => (k -> a -> a -> a) -> MonoidalMap k a -> MonoidalMap k a -> MonoidalMap k a
unionWithKey = _kept(_Map.unionWithKey)  #265 (line in Coconut source)
#: unionsWith :: (Foldable f, Ord k) => (a -> a -> a) -> f (MonoidalMap k a) -> MonoidalMap k a
unionsWith = _kept(_Map.unionsWith)  #267 (line in Coconut source)
#: update :: Ord k => (a -> Maybe a) -> k -> MonoidalMap k a -> MonoidalMap k a
update = _kept(_Map.update)  #269 (line in Coconut source)
#: updateAt :: (k -> a -> Maybe a) -> Int -> MonoidalMap k a -> MonoidalMap k a
updateAt = _kept(_Map.updateAt)  #271 (line in Coconut source)
#: updateLookupWithKey :: Ord k => (k -> a -> Maybe a) -> k -> MonoidalMap k a -> (Maybe a, MonoidalMap k a)
updateLookupWithKey = _kept_second(_Map.updateLookupWithKey)  #273 (line in Coconut source)
#: updateMax :: (a -> Maybe a) -> MonoidalMap k a -> MonoidalMap k a
updateMax = _kept(_Map.updateMax)  #275 (line in Coconut source)
#: updateMaxWithKey :: (k -> a -> Maybe a) -> MonoidalMap k a -> MonoidalMap k a
updateMaxWithKey = _kept(_Map.updateMaxWithKey)  #277 (line in Coconut source)
#: updateMin :: (a -> Maybe a) -> MonoidalMap k a -> MonoidalMap k a
updateMin = _kept(_Map.updateMin)  #279 (line in Coconut source)
#: updateMinWithKey :: (k -> a -> Maybe a) -> MonoidalMap k a -> MonoidalMap k a
updateMinWithKey = _kept(_Map.updateMinWithKey)  #281 (line in Coconut source)
#: updateWithKey :: Ord k => (k -> a -> Maybe a) -> k -> MonoidalMap k a -> MonoidalMap k a
updateWithKey = _kept(_Map.updateWithKey)  #283 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #286 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #286 (line in Coconut source)

def splitRoot(m: T.Mapping[_coconut_typevar_K_8, _coconut_typevar_V_8]) -> T.List[MonoidalMap[_coconut_typevar_K_8, _coconut_typevar_V_8]]:  #286 (line in Coconut source)
    """
    splitRoot :: MonoidalMap k b -> [MonoidalMap k b]
    """  #289 (line in Coconut source)
    return [MonoidalMap(part) for part in _Map.splitRoot(m)]  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m: T.Mapping[T.Any, T.Any]) -> T.Any:  #293 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> MonoidalMap k a -> t (MonoidalMap k b)
    """  #296 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(MonoidalMap, _Map.traverseWithKey(func, m))  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #293 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def traverseMaybeWithKey(  #300 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #301 (line in Coconut source)
    m: T.Mapping[T.Any, T.Any]  #302 (line in Coconut source)
    ) -> T.Any:  #303 (line in Coconut source)
    """
    traverseMaybeWithKey :: Applicative f => (k -> a -> f (Maybe b)) -> MonoidalMap k a -> f (MonoidalMap k b)
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(MonoidalMap, _Map.traverseMaybeWithKey(func, m))  #307 (line in Coconut source)


#: fromDistinctList, fromAscList, fromDistinctAscList, fromDescList, fromDistinctDescList :: [(k, a)] -> MonoidalMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMaybeWithKey)  #300 (line in Coconut source)


fromDistinctList = fromList  #311 (line in Coconut source)
fromAscList = fromList  #312 (line in Coconut source)
fromDistinctAscList = fromList  #313 (line in Coconut source)
fromDescList = fromList  #314 (line in Coconut source)
fromDistinctDescList = fromList  #315 (line in Coconut source)

#: fromAscListWith, fromDescListWith :: Eq k => (a -> a -> a) -> [(k, a)] -> MonoidalMap k a
fromAscListWith = fromListWith  #318 (line in Coconut source)
fromDescListWith = fromListWith  #319 (line in Coconut source)

#: fromAscListWithKey, fromDescListWithKey :: Eq k => (k -> a -> a -> a) -> [(k, a)] -> MonoidalMap k a
fromAscListWithKey = fromListWithKey  #322 (line in Coconut source)
fromDescListWithKey = fromListWithKey  #323 (line in Coconut source)

#: mapKeysMonotonic :: (k1 -> k2) -> MonoidalMap k1 a -> MonoidalMap k2 a
mapKeysMonotonic = mapKeys  #326 (line in Coconut source)


__all__ = [  #329 (line in Coconut source)
    "assocs",  #330 (line in Coconut source)
    "elemAt",  #331 (line in Coconut source)
    "elems",  #332 (line in Coconut source)
    "findIndex",  #333 (line in Coconut source)
    "findMax",  #334 (line in Coconut source)
    "findMin",  #335 (line in Coconut source)
    "findWithDefault",  #336 (line in Coconut source)
    "foldMapWithKey",  #337 (line in Coconut source)
    "foldl",  #338 (line in Coconut source)
    "foldlWithKey",  #339 (line in Coconut source)
    "foldlWithKey_",  #340 (line in Coconut source)
    "foldl_",  #341 (line in Coconut source)
    "foldr",  #342 (line in Coconut source)
    "foldrWithKey",  #343 (line in Coconut source)
    "foldrWithKey_",  #344 (line in Coconut source)
    "foldr_",  #345 (line in Coconut source)
    "isProperSubmapOf",  #346 (line in Coconut source)
    "isProperSubmapOfBy",  #347 (line in Coconut source)
    "isSubmapOf",  #348 (line in Coconut source)
    "isSubmapOfBy",  #349 (line in Coconut source)
    "keys",  #350 (line in Coconut source)
    "keysSet",  #351 (line in Coconut source)
    "lookup",  #352 (line in Coconut source)
    "lookupGE",  #353 (line in Coconut source)
    "lookupGT",  #354 (line in Coconut source)
    "lookupIndex",  #355 (line in Coconut source)
    "lookupLE",  #356 (line in Coconut source)
    "lookupLT",  #357 (line in Coconut source)
    "lookupMax",  #358 (line in Coconut source)
    "lookupMin",  #359 (line in Coconut source)
    "member",  #360 (line in Coconut source)
    "notMember",  #361 (line in Coconut source)
    "null",  #362 (line in Coconut source)
    "toAscList",  #363 (line in Coconut source)
    "toDescList",  #364 (line in Coconut source)
    "toList",  #365 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f",  #366 (line in Coconut source)
    "size",  #369 (line in Coconut source)
    "MonoidalMap",  #370 (line in Coconut source)
    "getMonoidalMap",  #371 (line in Coconut source)
    "empty",  #372 (line in Coconut source)
    "singleton",  #373 (line in Coconut source)
    "adjust",  #374 (line in Coconut source)
    "adjustWithKey",  #375 (line in Coconut source)
    "alter",  #376 (line in Coconut source)
    "delete",  #377 (line in Coconut source)
    "deleteAt",  #378 (line in Coconut source)
    "take",  #379 (line in Coconut source)
    "drop",  #380 (line in Coconut source)
    "splitAt",  #381 (line in Coconut source)
    "deleteFindMax",  #382 (line in Coconut source)
    "deleteFindMin",  #383 (line in Coconut source)
    "deleteMax",  #384 (line in Coconut source)
    "deleteMin",  #385 (line in Coconut source)
    "difference",  #386 (line in Coconut source)
    "differenceWith",  #387 (line in Coconut source)
    "differenceWithKey",  #388 (line in Coconut source)
    "filter",  #389 (line in Coconut source)
    "filterWithKey",  #390 (line in Coconut source)
    "restrictKeys",  #391 (line in Coconut source)
    "withoutKeys",  #392 (line in Coconut source)
    "fromList",  #393 (line in Coconut source)
    "fromListWith",  #394 (line in Coconut source)
    "fromListWithKey",  #395 (line in Coconut source)
    "fromSet",  #396 (line in Coconut source)
    "insert",  #397 (line in Coconut source)
    "insertLookupWithKey",  #398 (line in Coconut source)
    "insertWith",  #399 (line in Coconut source)
    "insertWithKey",  #400 (line in Coconut source)
    "intersectionWith",  #401 (line in Coconut source)
    "intersectionWithKey",  #402 (line in Coconut source)
    "map",  #403 (line in Coconut source)
    "mapAccumRWithKey",  #404 (line in Coconut source)
    "mapAccum",  #405 (line in Coconut source)
    "mapAccumWithKey",  #406 (line in Coconut source)
    "mapEither",  #407 (line in Coconut source)
    "mapEitherWithKey",  #408 (line in Coconut source)
    "mapKeys",  #409 (line in Coconut source)
    "mapKeysWith",  #410 (line in Coconut source)
    "mapMaybe",  #411 (line in Coconut source)
    "mapMaybeWithKey",  #412 (line in Coconut source)
    "mapWithKey",  #413 (line in Coconut source)
    "maxView",  #414 (line in Coconut source)
    "maxViewWithKey",  #415 (line in Coconut source)
    "mergeWithKey",  #416 (line in Coconut source)
    "minView",  #417 (line in Coconut source)
    "minViewWithKey",  #418 (line in Coconut source)
    "partition",  #419 (line in Coconut source)
    "partitionWithKey",  #420 (line in Coconut source)
    "takeWhileAntitone",  #421 (line in Coconut source)
    "dropWhileAntitone",  #422 (line in Coconut source)
    "spanAntitone",  #423 (line in Coconut source)
    "split",  #424 (line in Coconut source)
    "splitLookup",  #425 (line in Coconut source)
    "unionWith",  #426 (line in Coconut source)
    "unionWithKey",  #427 (line in Coconut source)
    "unionsWith",  #428 (line in Coconut source)
    "update",  #429 (line in Coconut source)
    "updateAt",  #430 (line in Coconut source)
    "updateLookupWithKey",  #431 (line in Coconut source)
    "updateMax",  #432 (line in Coconut source)
    "updateMaxWithKey",  #433 (line in Coconut source)
    "updateMin",  #434 (line in Coconut source)
    "updateMinWithKey",  #435 (line in Coconut source)
    "updateWithKey",  #436 (line in Coconut source)
    "splitRoot",  #437 (line in Coconut source)
    "traverseWithKey",  #438 (line in Coconut source)
    "traverseMaybeWithKey",  #439 (line in Coconut source)
    "fromDistinctList",  #440 (line in Coconut source)
    "fromAscList",  #441 (line in Coconut source)
    "fromDistinctAscList",  #442 (line in Coconut source)
    "fromDescList",  #443 (line in Coconut source)
    "fromDistinctDescList",  #444 (line in Coconut source)
    "fromAscListWith",  #445 (line in Coconut source)
    "fromDescListWith",  #446 (line in Coconut source)
    "fromAscListWithKey",  #447 (line in Coconut source)
    "fromDescListWithKey",  #448 (line in Coconut source)
    "mapKeysMonotonic"]  #449 (line in Coconut source)
