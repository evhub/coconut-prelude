#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4eda5848

# Compiled with Coconut version 3.3.1-post_dev3
# This file was compiled from Map.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Map: finite maps from ordered keys to values (Haskell's Data.Map.Strict).

Maps are plain Python dicts (any Mapping is accepted as input) that are
never mutated: every operation returns a new dict, built in ascending key
order so that iteration, toList, keys, elems, and show all follow
Haskell's order. fmap, foldr, traverse, etc. act on a map's values, as
in Haskell.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.3.1-post_dev3', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
_coconut_pop_path = False
if _coconut_cached__coconut__ is None or getattr(_coconut_cached__coconut__, "_coconut_header_info", None) != _coconut_header_info and _coconut_os.path.dirname(_coconut_cached__coconut__.__file__ or "") != _coconut_file_dir:
    if _coconut_cached__coconut__ is not None:
        _coconut_sys.modules['_coconut_cached__coconut__'] = _coconut_cached__coconut__
        del _coconut_sys.modules['__coconut__']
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
from __coconut__ import _coconut_tail_call, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_reiterable, _coconut_self_match_types, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)
from types import MappingProxyType as _MappingProxyType  #12 (line in Coconut source)
import bisect as _bisect  #13 (line in Coconut source)

from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import liftA2  #16 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    Map: _coconut.typing.TypeAlias = 'T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]'  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Map = _coconut_type_alias('Map', 'T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]', _coconut.globals(), None, None, (_coconut_typevar_K_0, _coconut_typevar_V_0,))  #19 (line in Coconut source)


V = T.TypeVar("V")  #21 (line in Coconut source)
W = T.TypeVar("W")  #22 (line in Coconut source)


def _sorted_dict(items: T.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Dict[T.Any, V]:  #25 (line in Coconut source)
    """A dict of items (later items win) in ascending key order."""  #26 (line in Coconut source)
    _coconut_where_d_0 = dict(items)  #28 (line in Coconut source)


    return {k: _coconut_where_d_0[k] for k in sorted(_coconut_where_d_0)}  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_dict)  #26 (line in Coconut source)

@_coconut_tco  #27 (line in Coconut source)
def _keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #27 (line in Coconut source)
    return _coconut_tail_call(sorted, m)  #31 (line in Coconut source)


# Construction:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys)  #: empty :: Map k a  #36 (line in Coconut source)

empty: T.Mapping[T.Any, T.Any] = _MappingProxyType({})  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


def singleton(k: T.Any, v: V) -> T.Dict[T.Any, V]:  #40 (line in Coconut source)
    """
    singleton :: k -> a -> Map k a
    """  #43 (line in Coconut source)
    return {k: v}  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #46 (line in Coconut source)

@_coconut_tco  #47 (line in Coconut source)
def fromList(items: T.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Dict[T.Any, V]:  #47 (line in Coconut source)
    """
    fromList :: Ord k => [(k, a)] -> Map k a
    -- later values win for duplicate keys
    """  #51 (line in Coconut source)
    return _coconut_tail_call(_sorted_dict, items)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #54 (line in Coconut source)

fromAscList = fromList  #55 (line in Coconut source)
fromDistinctAscList = fromList  #56 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def fromListWith(func: _coconut.typing.Callable[[V, V], V], items: T.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Dict[T.Any, V]:  #59 (line in Coconut source)
    """
    fromListWith :: Ord k => (a -> a -> a) -> [(k, a)] -> Map k a
    -- func(new, old) combines duplicate keys
    """  #63 (line in Coconut source)
    return _coconut_tail_call(fromListWithKey, lambda _, new, old: func(new, old), items)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWith)  #66 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def fromListWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], items: T.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Dict[T.Any, V]:  #67 (line in Coconut source)
    """
    fromListWithKey :: Ord k => (k -> a -> a -> a) -> [(k, a)] -> Map k a
    """  #70 (line in Coconut source)
    return _coconut_tail_call((dict), (_coconut_complex_partial(reduce, {0: lambda m, kv: insertWithKey(func, kv[0], kv[1], m), 2: T.cast(T.Mapping[T.Any, V], empty)}, 3, ()))(items))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWithKey)  #77 (line in Coconut source)

def fromSet(func: _coconut.typing.Callable[[T.Any], V], keys: T.Iterable[T.Any]) -> T.Dict[T.Any, V]:  #78 (line in Coconut source)
    """
    fromSet :: (k -> a) -> Set k -> Map k a
    """  #81 (line in Coconut source)
    return {k: func(k) for k in sorted(keys)}  #82 (line in Coconut source)


# Insertion and deletion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #87 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def insert(k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #88 (line in Coconut source)
    """
    insert :: Ord k => k -> a -> Map k a -> Map k a
    """  #91 (line in Coconut source)
    return _coconut_tail_call(_sorted_dict, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: m.items(), lambda: [(k, v),]))))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #94 (line in Coconut source)

@_coconut_tco  #95 (line in Coconut source)
def insertWith(func: _coconut.typing.Callable[[V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #95 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> k -> a -> Map k a -> Map k a
    -- inserts func(v, old) if k is already present
    """  #99 (line in Coconut source)
    return _coconut_tail_call(insert, k, func(v, m[k]) if k in m else v, m)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #102 (line in Coconut source)

@_coconut_tco  #103 (line in Coconut source)
def insertWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #103 (line in Coconut source)
    """
    insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> Map k a
    """  #106 (line in Coconut source)
    return _coconut_tail_call(insert, k, func(k, v, m[k]) if k in m else v, m)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #109 (line in Coconut source)

def delete(k: T.Any, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #110 (line in Coconut source)
    """
    delete :: Ord k => k -> Map k a -> Map k a
    """  #113 (line in Coconut source)
    return {key: v for key, v in m.items() if key != k}  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #116 (line in Coconut source)

def adjust(func: _coconut.typing.Callable[[V], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #117 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> k -> Map k a -> Map k a
    """  #120 (line in Coconut source)
    return {key: func(v) if key == k else v for key, v in m.items()}  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #123 (line in Coconut source)

@_coconut_tco  #124 (line in Coconut source)
def adjustWithKey(func: _coconut.typing.Callable[[T.Any, V], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #124 (line in Coconut source)
    """
    adjustWithKey :: Ord k => (k -> a -> a) -> k -> Map k a -> Map k a
    """  #127 (line in Coconut source)
    return _coconut_tail_call(adjust, _coconut_partial(func, k), k, m)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #130 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def update(func: _coconut.typing.Callable[[V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #131 (line in Coconut source)
    """
    update :: Ord k => (a -> Maybe a) -> k -> Map k a -> Map k a
    -- deletes k if func returns Nothing
    """  #135 (line in Coconut source)
    return _coconut_tail_call(alter, lambda mv: func(mv.x) if (isinstance)(mv, Just) else nothing, k, m)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #138 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def alter(func: _coconut.typing.Callable[[Maybe[V]], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #139 (line in Coconut source)
    """
    alter :: Ord k => (Maybe a -> Maybe a) -> k -> Map k a -> Map k a
    -- func gets Just(the current value) or Nothing, and returns the new
    --  value or Nothing to delete k
    """  #144 (line in Coconut source)
    _coconut_match_to_0 = func(lookup(k, m))  #145 (line in Coconut source)
    _coconut_match_check_0 = False  #145 (line in Coconut source)
    if TYPE_CHECKING:  #145 (line in Coconut source)
        v = _coconut_sentinel  #145 (line in Coconut source)
    _coconut_match_temp_1 = Just  #145 (line in Coconut source)
    _coconut_match_temp_0 = _coconut.getattr(_coconut_match_temp_1, "_coconut_is_data", False) or _coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_1)  #145 (line in Coconut source)
    _coconut_match_check_0 = True  #145 (line in Coconut source)
    if _coconut_match_check_0:  #145 (line in Coconut source)
        _coconut_match_check_0 = False  #145 (line in Coconut source)
        if not _coconut_match_check_0 and not TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #145 (line in Coconut source)
            if (_coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Just)) and (_coconut.len(_coconut_match_to_0) >= 1):  #145 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_to_0[0]  #145 (line in Coconut source)
                _coconut_match_temp_2 = _coconut.len(_coconut_match_to_0) <= _coconut.max(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__"))) and _coconut.all(i in _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {}) and _coconut_match_to_0[i] == _coconut.getattr(_coconut_match_to_0, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_to_0, "__match_args__")))) if _coconut.hasattr(_coconut_match_to_0, "__match_args__") else _coconut.len(_coconut_match_to_0) == 1  #145 (line in Coconut source)
                if _coconut_match_temp_2:  #145 (line in Coconut source)
                    _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                if _coconut_match_set_name_v is not _coconut_sentinel:  #145 (line in Coconut source)
                    v = _coconut_match_set_name_v  #145 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            if (not _coconut_match_temp_0) and (_coconut.isinstance(_coconut_match_to_0, Just)):  #145 (line in Coconut source)
                _coconut_match_check_0 = True  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                _coconut_match_check_0 = False  #145 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #145 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #145 (line in Coconut source)
                    if _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #145 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_to_0  #145 (line in Coconut source)
                        _coconut_match_check_0 = True  #145 (line in Coconut source)
                    if _coconut_match_check_0:  #145 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #145 (line in Coconut source)
                            v = _coconut_match_set_name_v  #145 (line in Coconut source)

                if not _coconut_match_check_0:  #145 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #145 (line in Coconut source)
                    if not _coconut_type(_coconut_match_to_0) in _coconut_self_match_types:  #145 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #145 (line in Coconut source)
                        if not _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple):  #145 (line in Coconut source)
                            raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #145 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_3) < 1:  #145 (line in Coconut source)
                            raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_3),))  #145 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut.getattr(_coconut_match_to_0, _coconut_match_temp_3[0], _coconut_sentinel)  #145 (line in Coconut source)
                        if _coconut_match_temp_4 is not _coconut_sentinel:  #145 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_4  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
                    if _coconut_match_check_0:  #145 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #145 (line in Coconut source)
                            v = _coconut_match_set_name_v  #145 (line in Coconut source)




    if _coconut_match_check_0:  #145 (line in Coconut source)
        return _coconut_tail_call(insert, k, v, m)  #146 (line in Coconut source)
    return _coconut_tail_call(delete, k, m)  #147 (line in Coconut source)


# Query:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #152 (line in Coconut source)

def lookup(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[V]:  #153 (line in Coconut source)
    """
    lookup :: Ord k => k -> Map k a -> Maybe a
    """  #156 (line in Coconut source)
    return Just(m[k]) if k in m else nothing  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #159 (line in Coconut source)

def index(m: T.Mapping[T.Any, V], k: T.Any) -> V:  #160 (line in Coconut source)
    """
    (!) :: Ord k => Map k a -> k -> a
    -- raises ErrorCall if k isn't present
    """  #164 (line in Coconut source)
    return m[k] if k in m else error("Map.!: given key is not an element in the map")  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #167 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def findWithDefault(default: V, k: T.Any, m: T.Mapping[T.Any, V]) -> V:  #168 (line in Coconut source)
    """
    findWithDefault :: Ord k => a -> k -> Map k a -> a
    """  #171 (line in Coconut source)
    return _coconut_tail_call(m.get, k, default)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithDefault)  #174 (line in Coconut source)

def member(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #175 (line in Coconut source)
    """
    member :: Ord k => k -> Map k a -> Bool
    """  #178 (line in Coconut source)
    return k in m  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #181 (line in Coconut source)

def notMember(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #182 (line in Coconut source)
    """
    notMember :: Ord k => k -> Map k a -> Bool
    """  #185 (line in Coconut source)
    return k not in m  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #188 (line in Coconut source)

@_coconut_tco  #189 (line in Coconut source)
def size(m: T.Mapping[T.Any, V]) -> int:  #189 (line in Coconut source)
    """
    size :: Map k a -> Int
    """  #192 (line in Coconut source)
    return _coconut_tail_call(len, m)  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #195 (line in Coconut source)

def null(m: T.Mapping[T.Any, V]) -> bool:  #196 (line in Coconut source)
    """
    null :: Map k a -> Bool
    """  #199 (line in Coconut source)
    return not m  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #202 (line in Coconut source)

def _lookup_by(m: T.Mapping[T.Any, V], keys: T.List[T.Any]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #203 (line in Coconut source)
    return Just((keys[0], m[keys[0]])) if keys else nothing  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_by)  #206 (line in Coconut source)

def lookupLT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #207 (line in Coconut source)
    """
    lookupLT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the largest key smaller than k
    """  #211 (line in Coconut source)
    _coconut_where_ks_0 = _keys(m)  #213 (line in Coconut source)


    return _lookup_by(m, _coconut_where_ks_0[:_bisect.bisect_left(_coconut_where_ks_0, k)][-1:])  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLT)  #211 (line in Coconut source)

def lookupGT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #216 (line in Coconut source)
    """
    lookupGT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the smallest key larger than k
    """  #220 (line in Coconut source)
    _coconut_where_ks_1 = _keys(m)  #222 (line in Coconut source)


    return _lookup_by(m, _coconut_where_ks_1[_bisect.bisect_right(_coconut_where_ks_1, k):][:1])  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGT)  #220 (line in Coconut source)

def lookupLE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #225 (line in Coconut source)
    """
    lookupLE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #228 (line in Coconut source)
    _coconut_where_ks_2 = _keys(m)  #230 (line in Coconut source)


    return _lookup_by(m, _coconut_where_ks_2[:_bisect.bisect_right(_coconut_where_ks_2, k)][-1:])  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLE)  #228 (line in Coconut source)

def lookupGE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #233 (line in Coconut source)
    """
    lookupGE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #236 (line in Coconut source)
    _coconut_where_ks_3 = _keys(m)  #238 (line in Coconut source)


# Combination:


    return _lookup_by(m, _coconut_where_ks_3[_bisect.bisect_left(_coconut_where_ks_3, k):][:1])  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGE)  #236 (line in Coconut source)

@_coconut_tco  #237 (line in Coconut source)
def union(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #244 (line in Coconut source)
    """
    union :: Ord k => Map k a -> Map k a -> Map k a
    -- left-biased
    """  #248 (line in Coconut source)
    return _coconut_tail_call(_sorted_dict, (flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: m2.items(), lambda: m1.items()))))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #251 (line in Coconut source)

@_coconut_tco  #252 (line in Coconut source)
def unionWith(func: _coconut.typing.Callable[[V, V], V], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #252 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #255 (line in Coconut source)
    return _coconut_tail_call(unionWithKey, lambda _, x, y: func(x, y), m1, m2)  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #258 (line in Coconut source)

@_coconut_tco  #259 (line in Coconut source)
def unionWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #259 (line in Coconut source)
    """
    unionWithKey :: Ord k => (k -> a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #262 (line in Coconut source)
    return _coconut_tail_call(_sorted_dict, ((k, func(k, m1[k], m2[k]) if k in m1 and k in m2 else m1[k] if k in m1 else m2[k]) for k in set(m1) | set(m2)))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #268 (line in Coconut source)

@_coconut_tco  #269 (line in Coconut source)
def unions(ms: T.Iterable[T.Mapping[T.Any, V]]) -> T.Dict[T.Any, V]:  #269 (line in Coconut source)
    """
    unions :: (Foldable f, Ord k) => f (Map k a) -> Map k a
    """  #272 (line in Coconut source)
    return _coconut_tail_call((dict), (_coconut_complex_partial(reduce, {0: union, 2: T.cast(T.Mapping[T.Any, V], empty)}, 3, ()))(ms))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #279 (line in Coconut source)

@_coconut_tco  #280 (line in Coconut source)
def unionsWith(func: _coconut.typing.Callable[[V, V], V], ms: T.Iterable[T.Mapping[T.Any, V]]) -> T.Dict[T.Any, V]:  #280 (line in Coconut source)
    """
    unionsWith :: (Foldable f, Ord k) => (a -> a -> a) -> f (Map k a) -> Map k a
    """  #283 (line in Coconut source)
    return _coconut_tail_call((dict), (_coconut_complex_partial(reduce, {0: _coconut_partial(unionWith, func), 2: T.cast(T.Mapping[T.Any, V], empty)}, 3, ()))(ms))  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #290 (line in Coconut source)

def difference(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, T.Any]) -> T.Dict[T.Any, V]:  #291 (line in Coconut source)
    """
    difference :: Ord k => Map k a -> Map k b -> Map k a
    (\\\\) = difference
    """  #295 (line in Coconut source)
    return {k: v for k, v in m1.items() if k not in m2}  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #298 (line in Coconut source)

def differenceWith(func: _coconut.typing.Callable[[V, W], Maybe[V]], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> T.Dict[T.Any, V]:  #299 (line in Coconut source)
    """
    differenceWith :: Ord k => (a -> b -> Maybe a) -> Map k a -> Map k b -> Map k a
    """  #302 (line in Coconut source)
    return {k: mv.x for k, v in m1.items() for mv in ((func(v, m2[k]) if k in m2 else Just(v)),) if (isinstance)(mv, Just)}  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWith)  #305 (line in Coconut source)

def intersection(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, T.Any]) -> T.Dict[T.Any, V]:  #306 (line in Coconut source)
    """
    intersection :: Ord k => Map k a -> Map k b -> Map k a
    """  #309 (line in Coconut source)
    return {k: v for k, v in m1.items() if k in m2}  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #312 (line in Coconut source)

def intersectionWith(func: _coconut.typing.Callable[[V, W], T.Any], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> T.Dict[T.Any, T.Any]:  #313 (line in Coconut source)
    """
    intersectionWith :: Ord k => (a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #316 (line in Coconut source)
    return {k: func(v, m2[k]) for k, v in m1.items() if k in m2}  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #319 (line in Coconut source)

def withoutKeys(m: T.Mapping[T.Any, V], keys: T.Container[T.Any]) -> T.Dict[T.Any, V]:  #320 (line in Coconut source)
    """
    withoutKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #323 (line in Coconut source)
    return {k: v for k, v in m.items() if k not in keys}  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutKeys)  #326 (line in Coconut source)

def restrictKeys(m: T.Mapping[T.Any, V], keys: T.Container[T.Any]) -> T.Dict[T.Any, V]:  #327 (line in Coconut source)
    """
    restrictKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #330 (line in Coconut source)
    return {k: v for k, v in m.items() if k in keys}  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrictKeys)  #333 (line in Coconut source)

def disjoint(m1: T.Mapping[T.Any, T.Any], m2: T.Mapping[T.Any, T.Any]) -> bool:  #334 (line in Coconut source)
    """
    disjoint :: Ord k => Map k a -> Map k b -> Bool
    """  #337 (line in Coconut source)
    return not any((k in m2 for k in m1))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #340 (line in Coconut source)

@_coconut_tco  #341 (line in Coconut source)
def isSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #341 (line in Coconut source)
    """
    isSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #344 (line in Coconut source)
    return _coconut_tail_call(all, (k in m2 and m2[k] == v for k, v in m1.items()))  #345 (line in Coconut source)


# Traversal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOf)  #350 (line in Coconut source)

def map(func: _coconut.typing.Callable[[V], W], m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, W]:  #351 (line in Coconut source)
    """
    map :: (a -> b) -> Map k a -> Map k b
    """  #354 (line in Coconut source)
    return {k: func(v) for k, v in m.items()}  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #357 (line in Coconut source)

def mapWithKey(func: _coconut.typing.Callable[[T.Any, V], W], m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, W]:  #358 (line in Coconut source)
    """
    mapWithKey :: (k -> a -> b) -> Map k a -> Map k b
    """  #361 (line in Coconut source)
    return {k: func(k, v) for k, v in m.items()}  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #364 (line in Coconut source)

@_coconut_tco  #365 (line in Coconut source)
def mapKeys(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #365 (line in Coconut source)
    """
    mapKeys :: Ord k2 => (k1 -> k2) -> Map k1 a -> Map k2 a
    -- if func maps two keys to the same key, the greater original key wins
    """  #369 (line in Coconut source)
    return _coconut_tail_call(_sorted_dict, ((func(k), m[k]) for k in _keys(m)))  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeys)  #372 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def mapKeysWith(combine: _coconut.typing.Callable[[V, V], V], func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #373 (line in Coconut source)
    """
    mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> Map k1 a -> Map k2 a
    """  #376 (line in Coconut source)
    return _coconut_tail_call(fromListWith, combine, [(func(k), m[k]) for k in _keys(m)])  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysWith)  #379 (line in Coconut source)

@_coconut_tco  #380 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #380 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> Map k a -> t (Map k b)
    """  #383 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, k: liftA2(_coconut_partial(_with_key, k), acc, func(k, m[k])), 2: pure({})}, 3, ())), _keys(m))  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #390 (line in Coconut source)

def _with_key(k: T.Any, d: T.Dict[T.Any, T.Any], v: T.Any) -> T.Dict[T.Any, T.Any]:  #391 (line in Coconut source)
    return {**d, k: v}  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #393 (line in Coconut source)

@_coconut_tco  #394 (line in Coconut source)
def mapAccum(func: _coconut.typing.Callable[[T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Dict[T.Any, W]]):  #394 (line in Coconut source)
    """
    mapAccum :: (a -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #397 (line in Coconut source)
    return _coconut_tail_call(mapAccumWithKey, lambda a, _, v: func(a, v), acc, m)  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #400 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def mapAccumWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Dict[T.Any, W]]):  #401 (line in Coconut source)
    """
    mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #404 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, {})}, 3, ())), _keys(m))  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWithKey)  #407 (line in Coconut source)

def _accum_step(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], m: T.Mapping[T.Any, V], state: (_coconut.typing.Tuple[T.Any, T.Dict[T.Any, W]]), k: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Dict[T.Any, W]]):  #408 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_d_1 = state  #410 (line in Coconut source)
    _coconut_where_new_a_0, _coconut_where_w_0 = func(_coconut_where_a_0, k, m[k])  #411 (line in Coconut source)


    return (_coconut_where_new_a_0, {**_coconut_where_d_1, k: _coconut_where_w_0})  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accum_step)  #408 (line in Coconut source)

@_coconut_tco  #409 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[V], Maybe[W]], m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, W]:  #414 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Map k a -> Map k b
    """  #417 (line in Coconut source)
    return _coconut_tail_call(mapMaybeWithKey, lambda _, v: func(v), m)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #420 (line in Coconut source)

def mapMaybeWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[W]], m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, W]:  #421 (line in Coconut source)
    """
    mapMaybeWithKey :: (k -> a -> Maybe b) -> Map k a -> Map k b
    """  #424 (line in Coconut source)
    return {k: mw.x for k, v in m.items() for mw in (func(k, v),) if (isinstance)(mw, Just)}  #425 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeWithKey)  #430 (line in Coconut source)

@_coconut_tco  #431 (line in Coconut source)
def foldr(func: _coconut.typing.Callable[[V, T.Any], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #431 (line in Coconut source)
    """
    foldr :: (a -> b -> b) -> b -> Map k a -> b
    """  #434 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, k: func(m[k], acc), 2: z}, 3, ())), reversed(_keys(m)))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #437 (line in Coconut source)

@_coconut_tco  #438 (line in Coconut source)
def foldl(func: _coconut.typing.Callable[[T.Any, V], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #438 (line in Coconut source)
    """
    foldl :: (a -> b -> a) -> a -> Map k b -> a
    """  #441 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, k: func(acc, m[k]), 2: z}, 3, ())), _keys(m))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #444 (line in Coconut source)

@_coconut_tco  #445 (line in Coconut source)
def foldrWithKey(func: _coconut.typing.Callable[[T.Any, V, T.Any], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #445 (line in Coconut source)
    """
    foldrWithKey :: (k -> a -> b -> b) -> b -> Map k a -> b
    """  #448 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, k: func(k, m[k], acc), 2: z}, 3, ())), reversed(_keys(m)))  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithKey)  #451 (line in Coconut source)

@_coconut_tco  #452 (line in Coconut source)
def foldlWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #452 (line in Coconut source)
    """
    foldlWithKey :: (a -> k -> b -> a) -> a -> Map k b -> a
    """  #455 (line in Coconut source)
    return _coconut_tail_call((_coconut_complex_partial(reduce, {0: lambda acc, k: func(acc, k, m[k]), 2: z}, 3, ())), _keys(m))  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKey)  #458 (line in Coconut source)

@_coconut_tco  #459 (line in Coconut source)
def foldMapWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #459 (line in Coconut source)
    """
    foldMapWithKey :: Monoid m => (k -> a -> m) -> Map k a -> m
    """  #462 (line in Coconut source)
    return _coconut_tail_call(foldrWithKey, lambda k, v, acc: mappend(func(k, v), acc), mempty, m)  #463 (line in Coconut source)


# Conversion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithKey)  #468 (line in Coconut source)

def elems(m: T.Mapping[T.Any, V]) -> T.List[V]:  #469 (line in Coconut source)
    """
    elems :: Map k a -> [a]
    -- in ascending key order
    """  #473 (line in Coconut source)
    return [m[k] for k in _keys(m)]  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #476 (line in Coconut source)

@_coconut_tco  #477 (line in Coconut source)
def keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #477 (line in Coconut source)
    """
    keys :: Map k a -> [k]
    -- in ascending order
    """  #481 (line in Coconut source)
    return _coconut_tail_call(_keys, m)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #484 (line in Coconut source)

@_coconut_tco  #485 (line in Coconut source)
def keysSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #485 (line in Coconut source)
    """
    keysSet :: Map k a -> Set k
    """  #488 (line in Coconut source)
    return _coconut_tail_call(frozenset, m)  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #491 (line in Coconut source)

def toList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #492 (line in Coconut source)
    """
    toList :: Map k a -> [(k, a)]
    -- in ascending key order
    """  #496 (line in Coconut source)
    return [(k, m[k]) for k in _keys(m)]  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #499 (line in Coconut source)

assocs = toList  #500 (line in Coconut source)
toAscList = toList  #501 (line in Coconut source)


def toDescList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #504 (line in Coconut source)
    """
    toDescList :: Map k a -> [(k, a)]
    """  #507 (line in Coconut source)
    return toList(m)[::-1]  #508 (line in Coconut source)


# Filter:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #513 (line in Coconut source)

def filter(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #514 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Map k a -> Map k a
    """  #517 (line in Coconut source)
    return {k: v for k, v in m.items() if pred(v)}  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #520 (line in Coconut source)

def filterWithKey(pred: _coconut.typing.Callable[[T.Any, V], bool], m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #521 (line in Coconut source)
    """
    filterWithKey :: (k -> a -> Bool) -> Map k a -> Map k a
    """  #524 (line in Coconut source)
    return {k: v for k, v in m.items() if pred(k, v)}  #525 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #527 (line in Coconut source)

def partition(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Dict[T.Any, V], T.Dict[T.Any, V]]):  #528 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #531 (line in Coconut source)
    return (filter(pred, m), filter(lambda v: not pred(v), m))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #534 (line in Coconut source)

def partitionWithKey(pred: _coconut.typing.Callable[[T.Any, V], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Dict[T.Any, V], T.Dict[T.Any, V]]):  #535 (line in Coconut source)
    """
    partitionWithKey :: (k -> a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #538 (line in Coconut source)
    return (filterWithKey(pred, m), filterWithKey(lambda k, v: not pred(k, v), m))  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWithKey)  #541 (line in Coconut source)

def split(k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Dict[T.Any, V], T.Dict[T.Any, V]]):  #542 (line in Coconut source)
    """
    split :: Ord k => k -> Map k a -> (Map k a, Map k a)
    -- the keys smaller than k, and the keys larger than k
    """  #546 (line in Coconut source)
    return (filterWithKey(lambda key, _: key < k, m), filterWithKey(lambda key, _: key > k, m))  # type: ignore  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #549 (line in Coconut source)

def splitLookup(k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Dict[T.Any, V], Maybe[V], T.Dict[T.Any, V]]):  #550 (line in Coconut source)
    """
    splitLookup :: Ord k => k -> Map k a -> (Map k a, Maybe a, Map k a)
    """  #553 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = split(k, m)  #555 (line in Coconut source)


# Indexed:


    return (_coconut_where_lo_0, lookup(k, m), _coconut_where_hi_0)  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLookup)  #553 (line in Coconut source)

def lookupIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[int]:  #561 (line in Coconut source)
    """
    lookupIndex :: Ord k => k -> Map k a -> Maybe Int
    """  #564 (line in Coconut source)
    return Just(_keys(m).index(k)) if k in m else nothing  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupIndex)  #567 (line in Coconut source)

def findIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> int:  #568 (line in Coconut source)
    """
    findIndex :: Ord k => k -> Map k a -> Int
    """  #571 (line in Coconut source)
    return _keys(m).index(k) if k in m else error("Map.findIndex: element is not in the map")  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #574 (line in Coconut source)

def elemAt(i: int, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #575 (line in Coconut source)
    """
    elemAt :: Int -> Map k a -> (k, a)
    """  #578 (line in Coconut source)
    return toList(m)[i] if 0 <= i < len(m) else error("Map.elemAt: index out of range")  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #581 (line in Coconut source)

@_coconut_tco  #582 (line in Coconut source)
def take(n: int, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #582 (line in Coconut source)
    """
    take :: Int -> Map k a -> Map k a
    """  #585 (line in Coconut source)
    return _coconut_tail_call(dict, toList(m)[:max(n, 0)])  #586 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #588 (line in Coconut source)

@_coconut_tco  #589 (line in Coconut source)
def drop(n: int, m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #589 (line in Coconut source)
    """
    drop :: Int -> Map k a -> Map k a
    """  #592 (line in Coconut source)
    return _coconut_tail_call(dict, toList(m)[max(n, 0):])  #593 (line in Coconut source)


# Min/Max:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #598 (line in Coconut source)

def lookupMin(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #599 (line in Coconut source)
    """
    lookupMin :: Map k a -> Maybe (k, a)
    """  #602 (line in Coconut source)
    _coconut_where_k_0 = min(m) if m else None  #604 (line in Coconut source)


    return Just((_coconut_where_k_0, m[_coconut_where_k_0])) if m else nothing  #603 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMin)  #602 (line in Coconut source)

def lookupMax(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #607 (line in Coconut source)
    """
    lookupMax :: Map k a -> Maybe (k, a)
    """  #610 (line in Coconut source)
    _coconut_where_k_1 = max(m) if m else None  #612 (line in Coconut source)


    return Just((_coconut_where_k_1, m[_coconut_where_k_1])) if m else nothing  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMax)  #610 (line in Coconut source)

def findMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #615 (line in Coconut source)
    """
    findMin :: Map k a -> (k, a)
    """  #618 (line in Coconut source)
    _coconut_where_k_2 = min(m) if m else None  #620 (line in Coconut source)


    return (_coconut_where_k_2, m[_coconut_where_k_2]) if m else error("Map.findMin: empty map has no minimal element")  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #618 (line in Coconut source)

def findMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #623 (line in Coconut source)
    """
    findMax :: Map k a -> (k, a)
    """  #626 (line in Coconut source)
    _coconut_where_k_3 = max(m) if m else None  #628 (line in Coconut source)


    return (_coconut_where_k_3, m[_coconut_where_k_3]) if m else error("Map.findMax: empty map has no maximal element")  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #626 (line in Coconut source)

def deleteMin(m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #631 (line in Coconut source)
    """
    deleteMin :: Map k a -> Map k a
    """  #634 (line in Coconut source)
    return delete(min(m), m) if m else {}  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #637 (line in Coconut source)

def deleteMax(m: T.Mapping[T.Any, V]) -> T.Dict[T.Any, V]:  #638 (line in Coconut source)
    """
    deleteMax :: Map k a -> Map k a
    """  #641 (line in Coconut source)
    return delete(max(m), m) if m else {}  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #644 (line in Coconut source)

def minViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Dict[T.Any, V]])]:  #645 (line in Coconut source)
    """
    minViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #648 (line in Coconut source)
    return Just((findMin(m), deleteMin(m))) if m else nothing  #649 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minViewWithKey)  #651 (line in Coconut source)

def maxViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Dict[T.Any, V]])]:  #652 (line in Coconut source)
    """
    maxViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #655 (line in Coconut source)
    return Just((findMax(m), deleteMax(m))) if m else nothing  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxViewWithKey)  #658 (line in Coconut source)

def minView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Dict[T.Any, V]])]:  #659 (line in Coconut source)
    """
    minView :: Map k a -> Maybe (a, Map k a)
    """  #662 (line in Coconut source)
    return Just((findMin(m)[1], deleteMin(m))) if m else nothing  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #665 (line in Coconut source)

def maxView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Dict[T.Any, V]])]:  #666 (line in Coconut source)
    """
    maxView :: Map k a -> Maybe (a, Map k a)
    """  #669 (line in Coconut source)
    return Just((findMax(m)[1], deleteMax(m))) if m else nothing  #670 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #672 (line in Coconut source)

__all__ = ["Map", "empty", "singleton", "fromList", "fromAscList", "fromDistinctAscList", "fromListWith", "fromListWithKey", "fromSet", "insert", "insertWith", "insertWithKey", "delete", "adjust", "adjustWithKey", "update", "alter", "lookup", "index", "findWithDefault", "member", "notMember", "size", "null", "lookupLT", "lookupGT", "lookupLE", "lookupGE", "union", "unionWith", "unionWithKey", "unions", "unionsWith", "difference", "differenceWith", "intersection", "intersectionWith", "withoutKeys", "restrictKeys", "disjoint", "isSubmapOf", "map", "mapWithKey", "mapKeys", "mapKeysWith", "traverseWithKey", "mapAccum", "mapAccumWithKey", "mapMaybe", "mapMaybeWithKey", "foldr", "foldl", "foldrWithKey", "foldlWithKey", "foldMapWithKey", "elems", "keys", "keysSet", "toList", "assocs", "toAscList", "toDescList", "filter", "filterWithKey", "partition", "partitionWithKey", "split", "splitLookup", "lookupIndex", "findIndex", "elemAt", "take", "drop", "lookupMin", "lookupMax", "findMin", "findMax", "deleteMin", "deleteMax", "minViewWithKey", "maxViewWithKey", "minView", "maxView"]  #673 (line in Coconut source)
