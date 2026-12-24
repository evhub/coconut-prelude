#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9521e58a

# Compiled with Coconut version 3.4.0-post_dev44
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
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #14 (line in Coconut source)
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


    return with_monoidal  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept)  #87 (line in Coconut source)


_coconut_typevar_P_1 = _coconut.typing.ParamSpec("_coconut_typevar_P_1")  #95 (line in Coconut source)
_coconut_typevar_K_3 = _coconut.typing.TypeVar("_coconut_typevar_K_3", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_V_3 = _coconut.typing.TypeVar("_coconut_typevar_V_3", infer_variance=True)  #95 (line in Coconut source)
_coconut_typevar_W_0 = _coconut.typing.TypeVar("_coconut_typevar_W_0", infer_variance=True)  #95 (line in Coconut source)

def _kept_both(  #95 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_1, (_coconut.typing.Tuple[T.Mapping[_coconut_typevar_K_3, _coconut_typevar_V_3], T.Mapping[_coconut_typevar_K_3, _coconut_typevar_W_0]])]) -> _coconut.typing.Callable[_coconut_typevar_P_1, (_coconut.typing.Tuple[MonoidalMap[_coconut_typevar_K_3, _coconut_typevar_V_3], MonoidalMap[_coconut_typevar_K_3, _coconut_typevar_W_0]])]:  #96 (line in Coconut source)
    @wraps(func)  #98 (line in Coconut source)
    def with_monoidal(  #99 (line in Coconut source)
        *args: _coconut_typevar_P_1.args,  #100 (line in Coconut source)
        **kwargs: _coconut_typevar_P_1.kwargs) -> (  #101 (line in Coconut source)
        _coconut.typing.Tuple[MonoidalMap[_coconut_typevar_K_3, _coconut_typevar_V_3], MonoidalMap[_coconut_typevar_K_3, _coconut_typevar_W_0]]):  #102 (line in Coconut source)
        m1, m2 = func(*args, **kwargs)  #103 (line in Coconut source)
        return (MonoidalMap(m1), MonoidalMap(m2))  #104 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_1": lambda: _coconut_typevar_P_1, "_coconut": lambda: _coconut, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_3": lambda: _coconut_typevar_K_3, "_coconut_typevar_V_3": lambda: _coconut_typevar_V_3, "_coconut_typevar_W_0": lambda: _coconut_typevar_W_0})  #98 (line in Coconut source)


    return with_monoidal  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_both)  #95 (line in Coconut source)


_coconut_typevar_P_2 = _coconut.typing.ParamSpec("_coconut_typevar_P_2")  #109 (line in Coconut source)
_coconut_typevar_K_4 = _coconut.typing.TypeVar("_coconut_typevar_K_4", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_V_4 = _coconut.typing.TypeVar("_coconut_typevar_V_4", infer_variance=True)  #109 (line in Coconut source)
_coconut_typevar_W_1 = _coconut.typing.TypeVar("_coconut_typevar_W_1", infer_variance=True)  #109 (line in Coconut source)

def _kept_ends(  #109 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_2, (_coconut.typing.Tuple[T.Mapping[_coconut_typevar_K_4, _coconut_typevar_V_4], _coconut_typevar_W_1, T.Mapping[_coconut_typevar_K_4, _coconut_typevar_V_4]])]) -> _coconut.typing.Callable[_coconut_typevar_P_2, (_coconut.typing.Tuple[MonoidalMap[_coconut_typevar_K_4, _coconut_typevar_V_4], _coconut_typevar_W_1, MonoidalMap[_coconut_typevar_K_4, _coconut_typevar_V_4]])]:  #110 (line in Coconut source)
    @wraps(func)  #112 (line in Coconut source)
    def with_monoidal(  #113 (line in Coconut source)
        *args: _coconut_typevar_P_2.args,  #114 (line in Coconut source)
        **kwargs: _coconut_typevar_P_2.kwargs) -> (  #115 (line in Coconut source)
        _coconut.typing.Tuple[MonoidalMap[_coconut_typevar_K_4, _coconut_typevar_V_4], _coconut_typevar_W_1, MonoidalMap[_coconut_typevar_K_4, _coconut_typevar_V_4]]):  #116 (line in Coconut source)
        m1, x, m2 = func(*args, **kwargs)  #117 (line in Coconut source)
        return (MonoidalMap(m1), x, MonoidalMap(m2))  #118 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_2": lambda: _coconut_typevar_P_2, "_coconut": lambda: _coconut, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_4": lambda: _coconut_typevar_K_4, "_coconut_typevar_V_4": lambda: _coconut_typevar_V_4, "_coconut_typevar_W_1": lambda: _coconut_typevar_W_1})  #112 (line in Coconut source)


    return with_monoidal  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_ends)  #109 (line in Coconut source)


_coconut_typevar_P_3 = _coconut.typing.ParamSpec("_coconut_typevar_P_3")  #123 (line in Coconut source)
_coconut_typevar_K_5 = _coconut.typing.TypeVar("_coconut_typevar_K_5", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_V_5 = _coconut.typing.TypeVar("_coconut_typevar_V_5", infer_variance=True)  #123 (line in Coconut source)
_coconut_typevar_W_2 = _coconut.typing.TypeVar("_coconut_typevar_W_2", infer_variance=True)  #123 (line in Coconut source)

def _kept_second(  #123 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_3, (_coconut.typing.Tuple[_coconut_typevar_W_2, T.Mapping[_coconut_typevar_K_5, _coconut_typevar_V_5]])]) -> _coconut.typing.Callable[_coconut_typevar_P_3, (_coconut.typing.Tuple[_coconut_typevar_W_2, MonoidalMap[_coconut_typevar_K_5, _coconut_typevar_V_5]])]:  #124 (line in Coconut source)
    @wraps(func)  #126 (line in Coconut source)
    def with_monoidal(*args: _coconut_typevar_P_3.args, **kwargs: _coconut_typevar_P_3.kwargs) -> (_coconut.typing.Tuple[_coconut_typevar_W_2, MonoidalMap[_coconut_typevar_K_5, _coconut_typevar_V_5]]):  #127 (line in Coconut source)
        x, m = func(*args, **kwargs)  #128 (line in Coconut source)
        return (x, MonoidalMap(m))  #129 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_3": lambda: _coconut_typevar_P_3, "_coconut": lambda: _coconut, "_coconut_typevar_W_2": lambda: _coconut_typevar_W_2, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_5": lambda: _coconut_typevar_K_5, "_coconut_typevar_V_5": lambda: _coconut_typevar_V_5})  #126 (line in Coconut source)


    return with_monoidal  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_second)  #123 (line in Coconut source)


_coconut_typevar_P_4 = _coconut.typing.ParamSpec("_coconut_typevar_P_4")  #134 (line in Coconut source)
_coconut_typevar_K_6 = _coconut.typing.TypeVar("_coconut_typevar_K_6", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_V_6 = _coconut.typing.TypeVar("_coconut_typevar_V_6", infer_variance=True)  #134 (line in Coconut source)
_coconut_typevar_W_3 = _coconut.typing.TypeVar("_coconut_typevar_W_3", infer_variance=True)  #134 (line in Coconut source)

def _kept_view(  #134 (line in Coconut source)
    func: _coconut.typing.Callable[_coconut_typevar_P_4, Maybe[(_coconut.typing.Tuple[_coconut_typevar_W_3, T.Mapping[_coconut_typevar_K_6, _coconut_typevar_V_6]])]]) -> _coconut.typing.Callable[_coconut_typevar_P_4, Maybe[(_coconut.typing.Tuple[_coconut_typevar_W_3, MonoidalMap[_coconut_typevar_K_6, _coconut_typevar_V_6]])]]:  #135 (line in Coconut source)
    @wraps(func)  #137 (line in Coconut source)
    @_coconut_tco  #138 (line in Coconut source)
    def with_monoidal(  #138 (line in Coconut source)
        *args: _coconut_typevar_P_4.args,  #139 (line in Coconut source)
        **kwargs: _coconut_typevar_P_4.kwargs  #140 (line in Coconut source)
        ) -> Maybe[(_coconut.typing.Tuple[_coconut_typevar_W_3, MonoidalMap[_coconut_typevar_K_6, _coconut_typevar_V_6]])]:  #141 (line in Coconut source)
        return _coconut_tail_call_of(func(*args, **kwargs).__fmap__)(lambda pair: (pair[0], MonoidalMap(pair[1])))  #142 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_monoidal, None, lambda: {"_coconut_typevar_P_4": lambda: _coconut_typevar_P_4, "Maybe": lambda: Maybe, "_coconut": lambda: _coconut, "_coconut_typevar_W_3": lambda: _coconut_typevar_W_3, "MonoidalMap": lambda: MonoidalMap, "_coconut_typevar_K_6": lambda: _coconut_typevar_K_6, "_coconut_typevar_V_6": lambda: _coconut_typevar_V_6})  #137 (line in Coconut source)


    return with_monoidal  #144 (line in Coconut source)


#: empty :: MonoidalMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kept_view)  #134 (line in Coconut source)


empty: MonoidalMap[T.Any, T.Any] = MonoidalMap()  #148 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #148 (line in Coconut source)


_coconut_typevar_K_7 = _coconut.typing.TypeVar("_coconut_typevar_K_7", infer_variance=True)  #151 (line in Coconut source)
_coconut_typevar_V_7 = _coconut.typing.TypeVar("_coconut_typevar_V_7", infer_variance=True)  #151 (line in Coconut source)

def singleton(k: _coconut_typevar_K_7, x: _coconut_typevar_V_7) -> MonoidalMap[_coconut_typevar_K_7, _coconut_typevar_V_7]:  #151 (line in Coconut source)
    """
    singleton :: k -> a -> MonoidalMap k a
    """  #154 (line in Coconut source)
    return MonoidalMap({k: x})  #155 (line in Coconut source)


#: adjust :: Ord k => (a -> a) -> k -> MonoidalMap k a -> MonoidalMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #151 (line in Coconut source)


adjust = _kept(_Map.adjust)  #159 (line in Coconut source)
#: adjustWithKey :: Ord k => (k -> a -> a) -> k -> MonoidalMap k a -> MonoidalMap k a
adjustWithKey = _kept(_Map.adjustWithKey)  #161 (line in Coconut source)
#: alter :: Ord k => (Maybe a -> Maybe a) -> k -> MonoidalMap k a -> MonoidalMap k a
alter = _kept(_Map.alter)  #163 (line in Coconut source)
#: delete :: Ord k => k -> MonoidalMap k a -> MonoidalMap k a
delete = _kept(_Map.delete)  #165 (line in Coconut source)
#: deleteAt :: Int -> MonoidalMap k a -> MonoidalMap k a
deleteAt = _kept(_Map.deleteAt)  #167 (line in Coconut source)
#: take :: Int -> MonoidalMap k a -> MonoidalMap k a
take = _kept(_Map.take)  #169 (line in Coconut source)
#: drop :: Int -> MonoidalMap k a -> MonoidalMap k a
drop = _kept(_Map.drop)  #171 (line in Coconut source)
#: splitAt :: Int -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
splitAt = _kept_both(_Map.splitAt)  #173 (line in Coconut source)
#: deleteFindMax :: MonoidalMap k a -> ((k, a), MonoidalMap k a)
deleteFindMax = _kept_second(_Map.deleteFindMax)  #175 (line in Coconut source)
#: deleteFindMin :: MonoidalMap k a -> ((k, a), MonoidalMap k a)
deleteFindMin = _kept_second(_Map.deleteFindMin)  #177 (line in Coconut source)
#: deleteMax :: MonoidalMap k a -> MonoidalMap k a
deleteMax = _kept(_Map.deleteMax)  #179 (line in Coconut source)
#: deleteMin :: MonoidalMap k a -> MonoidalMap k a
deleteMin = _kept(_Map.deleteMin)  #181 (line in Coconut source)
#: difference :: Ord k => MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k a
difference = _kept(_Map.difference)  #183 (line in Coconut source)
#: differenceWith :: Ord k => (a -> b -> Maybe a) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k a
differenceWith = _kept(_Map.differenceWith)  #185 (line in Coconut source)
#: differenceWithKey :: Ord k => (k -> a -> b -> Maybe a) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k a
differenceWithKey = _kept(_Map.differenceWithKey)  #187 (line in Coconut source)
#: filter :: (a -> Bool) -> MonoidalMap k a -> MonoidalMap k a
filter = _kept(_Map.filter)  #189 (line in Coconut source)
#: filterWithKey :: (k -> a -> Bool) -> MonoidalMap k a -> MonoidalMap k a
filterWithKey = _kept(_Map.filterWithKey)  #191 (line in Coconut source)
#: restrictKeys :: Ord k => MonoidalMap k a -> Set k -> MonoidalMap k a
restrictKeys = _kept(_Map.restrictKeys)  #193 (line in Coconut source)
#: withoutKeys :: Ord k => MonoidalMap k a -> Set k -> MonoidalMap k a
withoutKeys = _kept(_Map.withoutKeys)  #195 (line in Coconut source)
#: fromList :: Ord k => [(k, a)] -> MonoidalMap k a
fromList = _kept(_Map.fromList)  #197 (line in Coconut source)
#: fromListWith :: Ord k => (a -> a -> a) -> [(k, a)] -> MonoidalMap k a
fromListWith = _kept(_Map.fromListWith)  #199 (line in Coconut source)
#: fromListWithKey :: Ord k => (k -> a -> a -> a) -> [(k, a)] -> MonoidalMap k a
fromListWithKey = _kept(_Map.fromListWithKey)  #201 (line in Coconut source)
#: fromSet :: (k -> a) -> Set k -> MonoidalMap k a
fromSet = _kept(_Map.fromSet)  #203 (line in Coconut source)
#: insert :: Ord k => k -> a -> MonoidalMap k a -> MonoidalMap k a
insert = _kept(_Map.insert)  #205 (line in Coconut source)
#: insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> MonoidalMap k a -> (Maybe a, MonoidalMap k a)
insertLookupWithKey = _kept_second(_Map.insertLookupWithKey)  #207 (line in Coconut source)
#: insertWith :: Ord k => (a -> a -> a) -> k -> a -> MonoidalMap k a -> MonoidalMap k a
insertWith = _kept(_Map.insertWith)  #209 (line in Coconut source)
#: insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> MonoidalMap k a -> MonoidalMap k a
insertWithKey = _kept(_Map.insertWithKey)  #211 (line in Coconut source)
#: intersectionWith :: Ord k => (a -> b -> c) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k c
intersectionWith = _kept(_Map.intersectionWith)  #213 (line in Coconut source)
#: intersectionWithKey :: Ord k => (k -> a -> b -> c) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k c
intersectionWithKey = _kept(_Map.intersectionWithKey)  #215 (line in Coconut source)
#: map :: (a -> b) -> MonoidalMap k a -> MonoidalMap k b
map = _kept(_Map.map)  #217 (line in Coconut source)
#: mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> MonoidalMap k b -> (a, MonoidalMap k c)
mapAccumRWithKey = _kept_second(_Map.mapAccumRWithKey)  #219 (line in Coconut source)
#: mapAccum :: (a -> b -> (a, c)) -> a -> MonoidalMap k b -> (a, MonoidalMap k c)
mapAccum = _kept_second(_Map.mapAccum)  #221 (line in Coconut source)
#: mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> MonoidalMap k b -> (a, MonoidalMap k c)
mapAccumWithKey = _kept_second(_Map.mapAccumWithKey)  #223 (line in Coconut source)
#: mapEither :: (a -> Either b c) -> MonoidalMap k a -> (MonoidalMap k b, MonoidalMap k c)
mapEither = _kept_both(_Map.mapEither)  #225 (line in Coconut source)
#: mapEitherWithKey :: (k -> a -> Either b c) -> MonoidalMap k a -> (MonoidalMap k b, MonoidalMap k c)
mapEitherWithKey = _kept_both(_Map.mapEitherWithKey)  #227 (line in Coconut source)
#: mapKeys :: Ord k2 => (k1 -> k2) -> MonoidalMap k1 a -> MonoidalMap k2 a
mapKeys = _kept(_Map.mapKeys)  #229 (line in Coconut source)
#: mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> MonoidalMap k1 a -> MonoidalMap k2 a
mapKeysWith = _kept(_Map.mapKeysWith)  #231 (line in Coconut source)
mapMaybe = _kept(_Map.mapMaybe)  #232 (line in Coconut source)
#: mapMaybeWithKey :: (k -> a -> Maybe b) -> MonoidalMap k a -> MonoidalMap k b
mapMaybeWithKey = _kept(_Map.mapMaybeWithKey)  #234 (line in Coconut source)
#: mapWithKey :: (k -> a -> b) -> MonoidalMap k a -> MonoidalMap k b
mapWithKey = _kept(_Map.mapWithKey)  #236 (line in Coconut source)
#: maxView :: MonoidalMap k a -> Maybe (a, MonoidalMap k a)
maxView = _kept_view(_Map.maxView)  #238 (line in Coconut source)
#: maxViewWithKey :: MonoidalMap k a -> Maybe ((k, a), MonoidalMap k a)
maxViewWithKey = _kept_view(_Map.maxViewWithKey)  #240 (line in Coconut source)
#: mergeWithKey :: Ord k => (k -> a -> b -> Maybe c) -> (MonoidalMap k a -> MonoidalMap k c) -> (MonoidalMap k b -> MonoidalMap k c) -> MonoidalMap k a -> MonoidalMap k b -> MonoidalMap k c
mergeWithKey = _kept(_Map.mergeWithKey)  #242 (line in Coconut source)
#: minView :: MonoidalMap k a -> Maybe (a, MonoidalMap k a)
minView = _kept_view(_Map.minView)  #244 (line in Coconut source)
#: minViewWithKey :: MonoidalMap k a -> Maybe ((k, a), MonoidalMap k a)
minViewWithKey = _kept_view(_Map.minViewWithKey)  #246 (line in Coconut source)
#: partition :: (a -> Bool) -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
partition = _kept_both(_Map.partition)  #248 (line in Coconut source)
#: partitionWithKey :: (k -> a -> Bool) -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
partitionWithKey = _kept_both(_Map.partitionWithKey)  #250 (line in Coconut source)
#: takeWhileAntitone :: (k -> Bool) -> MonoidalMap k a -> MonoidalMap k a
takeWhileAntitone = _kept(_Map.takeWhileAntitone)  #252 (line in Coconut source)
#: dropWhileAntitone :: (k -> Bool) -> MonoidalMap k a -> MonoidalMap k a
dropWhileAntitone = _kept(_Map.dropWhileAntitone)  #254 (line in Coconut source)
#: spanAntitone :: (k -> Bool) -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
spanAntitone = _kept_both(_Map.spanAntitone)  #256 (line in Coconut source)
#: split :: Ord k => k -> MonoidalMap k a -> (MonoidalMap k a, MonoidalMap k a)
split = _kept_both(_Map.split)  #258 (line in Coconut source)
#: splitLookup :: Ord k => k -> MonoidalMap k a -> (MonoidalMap k a, Maybe a, MonoidalMap k a)
splitLookup = _kept_ends(_Map.splitLookup)  #260 (line in Coconut source)
#: unionWith :: Ord k => (a -> a -> a) -> MonoidalMap k a -> MonoidalMap k a -> MonoidalMap k a
unionWith = _kept(_Map.unionWith)  #262 (line in Coconut source)
#: unionWithKey :: Ord k => (k -> a -> a -> a) -> MonoidalMap k a -> MonoidalMap k a -> MonoidalMap k a
unionWithKey = _kept(_Map.unionWithKey)  #264 (line in Coconut source)
#: unionsWith :: (Foldable f, Ord k) => (a -> a -> a) -> f (MonoidalMap k a) -> MonoidalMap k a
unionsWith = _kept(_Map.unionsWith)  #266 (line in Coconut source)
#: update :: Ord k => (a -> Maybe a) -> k -> MonoidalMap k a -> MonoidalMap k a
update = _kept(_Map.update)  #268 (line in Coconut source)
#: updateAt :: (k -> a -> Maybe a) -> Int -> MonoidalMap k a -> MonoidalMap k a
updateAt = _kept(_Map.updateAt)  #270 (line in Coconut source)
#: updateLookupWithKey :: Ord k => (k -> a -> Maybe a) -> k -> MonoidalMap k a -> (Maybe a, MonoidalMap k a)
updateLookupWithKey = _kept_second(_Map.updateLookupWithKey)  #272 (line in Coconut source)
#: updateMax :: (a -> Maybe a) -> MonoidalMap k a -> MonoidalMap k a
updateMax = _kept(_Map.updateMax)  #274 (line in Coconut source)
#: updateMaxWithKey :: (k -> a -> Maybe a) -> MonoidalMap k a -> MonoidalMap k a
updateMaxWithKey = _kept(_Map.updateMaxWithKey)  #276 (line in Coconut source)
#: updateMin :: (a -> Maybe a) -> MonoidalMap k a -> MonoidalMap k a
updateMin = _kept(_Map.updateMin)  #278 (line in Coconut source)
#: updateMinWithKey :: (k -> a -> Maybe a) -> MonoidalMap k a -> MonoidalMap k a
updateMinWithKey = _kept(_Map.updateMinWithKey)  #280 (line in Coconut source)
#: updateWithKey :: Ord k => (k -> a -> Maybe a) -> k -> MonoidalMap k a -> MonoidalMap k a
updateWithKey = _kept(_Map.updateWithKey)  #282 (line in Coconut source)


_coconut_typevar_K_8 = _coconut.typing.TypeVar("_coconut_typevar_K_8", infer_variance=True)  #285 (line in Coconut source)
_coconut_typevar_V_8 = _coconut.typing.TypeVar("_coconut_typevar_V_8", infer_variance=True)  #285 (line in Coconut source)

def splitRoot(m: T.Mapping[_coconut_typevar_K_8, _coconut_typevar_V_8]) -> T.List[MonoidalMap[_coconut_typevar_K_8, _coconut_typevar_V_8]]:  #285 (line in Coconut source)
    """
    splitRoot :: MonoidalMap k b -> [MonoidalMap k b]
    """  #288 (line in Coconut source)
    return [MonoidalMap(part) for part in _Map.splitRoot(m)]  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #285 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], m: T.Mapping[T.Any, T.Any]) -> T.Any:  #292 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> MonoidalMap k a -> t (MonoidalMap k b)
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(MonoidalMap, _Map.traverseWithKey(func, m))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def traverseMaybeWithKey(  #299 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #300 (line in Coconut source)
    m: T.Mapping[T.Any, T.Any]  #301 (line in Coconut source)
    ) -> T.Any:  #302 (line in Coconut source)
    """
    traverseMaybeWithKey :: Applicative f => (k -> a -> f (Maybe b)) -> MonoidalMap k a -> f (MonoidalMap k b)
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(MonoidalMap, _Map.traverseMaybeWithKey(func, m))  #306 (line in Coconut source)


#: fromDistinctList, fromAscList, fromDistinctAscList, fromDescList, fromDistinctDescList :: [(k, a)] -> MonoidalMap k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMaybeWithKey)  #299 (line in Coconut source)


fromDistinctList = fromList  #310 (line in Coconut source)
fromAscList = fromList  #311 (line in Coconut source)
fromDistinctAscList = fromList  #312 (line in Coconut source)
fromDescList = fromList  #313 (line in Coconut source)
fromDistinctDescList = fromList  #314 (line in Coconut source)

#: fromAscListWith, fromDescListWith :: Eq k => (a -> a -> a) -> [(k, a)] -> MonoidalMap k a
fromAscListWith = fromListWith  #317 (line in Coconut source)
fromDescListWith = fromListWith  #318 (line in Coconut source)

#: fromAscListWithKey, fromDescListWithKey :: Eq k => (k -> a -> a -> a) -> [(k, a)] -> MonoidalMap k a
fromAscListWithKey = fromListWithKey  #321 (line in Coconut source)
fromDescListWithKey = fromListWithKey  #322 (line in Coconut source)

#: mapKeysMonotonic :: (k1 -> k2) -> MonoidalMap k1 a -> MonoidalMap k2 a
mapKeysMonotonic = mapKeys  #325 (line in Coconut source)


__all__ = [  #328 (line in Coconut source)
    "assocs",  #329 (line in Coconut source)
    "elemAt",  #330 (line in Coconut source)
    "elems",  #331 (line in Coconut source)
    "findIndex",  #332 (line in Coconut source)
    "findMax",  #333 (line in Coconut source)
    "findMin",  #334 (line in Coconut source)
    "findWithDefault",  #335 (line in Coconut source)
    "foldMapWithKey",  #336 (line in Coconut source)
    "foldl",  #337 (line in Coconut source)
    "foldlWithKey",  #338 (line in Coconut source)
    "foldlWithKey_",  #339 (line in Coconut source)
    "foldl_",  #340 (line in Coconut source)
    "foldr",  #341 (line in Coconut source)
    "foldrWithKey",  #342 (line in Coconut source)
    "foldrWithKey_",  #343 (line in Coconut source)
    "foldr_",  #344 (line in Coconut source)
    "isProperSubmapOf",  #345 (line in Coconut source)
    "isProperSubmapOfBy",  #346 (line in Coconut source)
    "isSubmapOf",  #347 (line in Coconut source)
    "isSubmapOfBy",  #348 (line in Coconut source)
    "keys",  #349 (line in Coconut source)
    "keysSet",  #350 (line in Coconut source)
    "lookup",  #351 (line in Coconut source)
    "lookupGE",  #352 (line in Coconut source)
    "lookupGT",  #353 (line in Coconut source)
    "lookupIndex",  #354 (line in Coconut source)
    "lookupLE",  #355 (line in Coconut source)
    "lookupLT",  #356 (line in Coconut source)
    "lookupMax",  #357 (line in Coconut source)
    "lookupMin",  #358 (line in Coconut source)
    "member",  #359 (line in Coconut source)
    "notMember",  #360 (line in Coconut source)
    "null",  #361 (line in Coconut source)
    "toAscList",  #362 (line in Coconut source)
    "toDescList",  #363 (line in Coconut source)
    "toList",  #364 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f",  #365 (line in Coconut source)
    "size",  #368 (line in Coconut source)
    "MonoidalMap",  #369 (line in Coconut source)
    "getMonoidalMap",  #370 (line in Coconut source)
    "empty",  #371 (line in Coconut source)
    "singleton",  #372 (line in Coconut source)
    "adjust",  #373 (line in Coconut source)
    "adjustWithKey",  #374 (line in Coconut source)
    "alter",  #375 (line in Coconut source)
    "delete",  #376 (line in Coconut source)
    "deleteAt",  #377 (line in Coconut source)
    "take",  #378 (line in Coconut source)
    "drop",  #379 (line in Coconut source)
    "splitAt",  #380 (line in Coconut source)
    "deleteFindMax",  #381 (line in Coconut source)
    "deleteFindMin",  #382 (line in Coconut source)
    "deleteMax",  #383 (line in Coconut source)
    "deleteMin",  #384 (line in Coconut source)
    "difference",  #385 (line in Coconut source)
    "differenceWith",  #386 (line in Coconut source)
    "differenceWithKey",  #387 (line in Coconut source)
    "filter",  #388 (line in Coconut source)
    "filterWithKey",  #389 (line in Coconut source)
    "restrictKeys",  #390 (line in Coconut source)
    "withoutKeys",  #391 (line in Coconut source)
    "fromList",  #392 (line in Coconut source)
    "fromListWith",  #393 (line in Coconut source)
    "fromListWithKey",  #394 (line in Coconut source)
    "fromSet",  #395 (line in Coconut source)
    "insert",  #396 (line in Coconut source)
    "insertLookupWithKey",  #397 (line in Coconut source)
    "insertWith",  #398 (line in Coconut source)
    "insertWithKey",  #399 (line in Coconut source)
    "intersectionWith",  #400 (line in Coconut source)
    "intersectionWithKey",  #401 (line in Coconut source)
    "map",  #402 (line in Coconut source)
    "mapAccumRWithKey",  #403 (line in Coconut source)
    "mapAccum",  #404 (line in Coconut source)
    "mapAccumWithKey",  #405 (line in Coconut source)
    "mapEither",  #406 (line in Coconut source)
    "mapEitherWithKey",  #407 (line in Coconut source)
    "mapKeys",  #408 (line in Coconut source)
    "mapKeysWith",  #409 (line in Coconut source)
    "mapMaybe",  #410 (line in Coconut source)
    "mapMaybeWithKey",  #411 (line in Coconut source)
    "mapWithKey",  #412 (line in Coconut source)
    "maxView",  #413 (line in Coconut source)
    "maxViewWithKey",  #414 (line in Coconut source)
    "mergeWithKey",  #415 (line in Coconut source)
    "minView",  #416 (line in Coconut source)
    "minViewWithKey",  #417 (line in Coconut source)
    "partition",  #418 (line in Coconut source)
    "partitionWithKey",  #419 (line in Coconut source)
    "takeWhileAntitone",  #420 (line in Coconut source)
    "dropWhileAntitone",  #421 (line in Coconut source)
    "spanAntitone",  #422 (line in Coconut source)
    "split",  #423 (line in Coconut source)
    "splitLookup",  #424 (line in Coconut source)
    "unionWith",  #425 (line in Coconut source)
    "unionWithKey",  #426 (line in Coconut source)
    "unionsWith",  #427 (line in Coconut source)
    "update",  #428 (line in Coconut source)
    "updateAt",  #429 (line in Coconut source)
    "updateLookupWithKey",  #430 (line in Coconut source)
    "updateMax",  #431 (line in Coconut source)
    "updateMaxWithKey",  #432 (line in Coconut source)
    "updateMin",  #433 (line in Coconut source)
    "updateMinWithKey",  #434 (line in Coconut source)
    "updateWithKey",  #435 (line in Coconut source)
    "splitRoot",  #436 (line in Coconut source)
    "traverseWithKey",  #437 (line in Coconut source)
    "traverseMaybeWithKey",  #438 (line in Coconut source)
    "fromDistinctList",  #439 (line in Coconut source)
    "fromAscList",  #440 (line in Coconut source)
    "fromDistinctAscList",  #441 (line in Coconut source)
    "fromDescList",  #442 (line in Coconut source)
    "fromDistinctDescList",  #443 (line in Coconut source)
    "fromAscListWith",  #444 (line in Coconut source)
    "fromDescListWith",  #445 (line in Coconut source)
    "fromAscListWithKey",  #446 (line in Coconut source)
    "fromDescListWithKey",  #447 (line in Coconut source)
    "mapKeysMonotonic"]  #448 (line in Coconut source)
