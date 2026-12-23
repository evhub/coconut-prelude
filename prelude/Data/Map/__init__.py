#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4a48f6d3

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Data/Map/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Map: finite maps from ordered keys to values (Haskell's Data.Map.Strict).

Maps are Coconut frozendicts (any Mapping is accepted as input): like
Haskell's, they're immutable and hashable (so they can be Set elements
or Map keys), and every operation returns a new frozendict, built in
ascending key order so that iteration, toList, keys, elems, and show all
follow Haskell's order. fmap, foldr, traverse, etc. act on a map's values, as
in Haskell.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #12 (line in Coconut source)
import bisect as _bisect  #13 (line in Coconut source)

from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Nothing  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.types import error  #15 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Ordering  #15 (line in Coconut source)
from prelude.base.types import compare  #15 (line in Coconut source)
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import liftA2  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)
from prelude.base.indexing import index  #18 (line in Coconut source)
from prelude.base.indexing import atMaybe  #18 (line in Coconut source)


_coconut_op_U21 = index  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_op_U21_U3f = atMaybe  # NOQA (re-exported)  #24 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #27 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #27 (line in Coconut source)
if TYPE_CHECKING:  #27 (line in Coconut source)
    Map = _coconut.TypeAliasType("Map", 'T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]', type_params=(_coconut_typevar_K_0, _coconut_typevar_V_0,))  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    Map = _coconut_type_alias('Map', 'T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]', _coconut.globals(), None, None, (_coconut_typevar_K_0, _coconut_typevar_V_0,))  #27 (line in Coconut source)


V = T.TypeVar("V")  #29 (line in Coconut source)
W = T.TypeVar("W")  #30 (line in Coconut source)


def _sorted_dict(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #33 (line in Coconut source)
    """A frozendict of items (later items win) in ascending key order."""  #34 (line in Coconut source)
    _coconut_where_d_0 = dict(items)  #36 (line in Coconut source)


    return _coconut_frozendict({k: _coconut_where_d_0[k] for k in sorted(_coconut_where_d_0)})  #35 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_dict)  #33 (line in Coconut source)


def _keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #39 (line in Coconut source)
    return sorted(m)  #39 (line in Coconut source)


# Construction:

#: empty :: Map k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys)  #39 (line in Coconut source)


empty: T.Mapping[T.Any, T.Any] = _coconut_frozendict()  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


def singleton(k: T.Any, v: V) -> T.Mapping[T.Any, V]:  #48 (line in Coconut source)
    """
    singleton :: k -> a -> Map k a
    """  #51 (line in Coconut source)
    return _coconut_frozendict({k: v})  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #48 (line in Coconut source)


@_coconut_tco  #55 (line in Coconut source)
def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #55 (line in Coconut source)
    """
    fromList :: Ord k => [(k, a)] -> Map k a
    -- later values win for duplicate keys
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(items)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #55 (line in Coconut source)


fromAscList = fromList  #63 (line in Coconut source)
fromDistinctAscList = fromList  #64 (line in Coconut source)
fromDescList = fromList  #65 (line in Coconut source)
fromDistinctDescList = fromList  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def fromListWith(func: _coconut.typing.Callable[[V, V], V], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #69 (line in Coconut source)
    """
    fromListWith :: Ord k => (a -> a -> a) -> [(k, a)] -> Map k a
    -- func(new, old) combines duplicate keys
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of((_sorted_dict))(  #74 (line in Coconut source)
        ((collectby)(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1)), reduce_func=lambda old, new: func(new, old)))  #76 (line in Coconut source)
        .items())  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWith)  #69 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def fromListWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #82 (line in Coconut source)
    """
    fromListWithKey :: Ord k => (k -> a -> a -> a) -> [(k, a)] -> Map k a
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(  #86 (line in Coconut source)
        ((k, reduce(lambda old, new: func(k, new, old), vs))  #87 (line in Coconut source)
        for k, vs in collectby(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1))).items()))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWithKey)  #82 (line in Coconut source)


fromAscListWith = fromListWith  #92 (line in Coconut source)
fromDescListWith = fromListWith  #93 (line in Coconut source)
fromAscListWithKey = fromListWithKey  #94 (line in Coconut source)
fromDescListWithKey = fromListWithKey  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def fromListUpsert(func: _coconut.typing.Callable[[W, Maybe[V]], V], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, W])]) -> T.Mapping[T.Any, V]:  #98 (line in Coconut source)
    """
    fromListUpsert :: Ord k => (a -> Maybe b -> b) -> [(k, a)] -> Map k b
    -- upserts func$(x) at k for each (k, x), e.g. (_, n) => maybe(1, (.+1), n)
    --  counts the keys
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(  #104 (line in Coconut source)
        ((k, T.cast(Just, reduce(lambda old, x: Just(func(x, old)), xs, T.cast(T.Any, nothing))).x)  #105 (line in Coconut source)
        for k, xs in collectby(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1))).items()))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListUpsert)  #98 (line in Coconut source)


fromAscListUpsert = fromListUpsert  #110 (line in Coconut source)
fromDescListUpsert = fromListUpsert  #111 (line in Coconut source)


def fromSet(func: _coconut.typing.Callable[[T.Any], V], keys: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, V]:  #114 (line in Coconut source)
    """
    fromSet :: (k -> a) -> Set k -> Map k a
    """  #117 (line in Coconut source)
    return _coconut_frozendict({k: func(k) for k in sorted(keys)})  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #114 (line in Coconut source)


def fromSetMaybe(func: _coconut.typing.Callable[[T.Any], Maybe[V]], keys: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, V]:  #121 (line in Coconut source)
    """
    fromSetMaybe :: (k -> Maybe a) -> Set k -> Map k a
    -- leaves out the keys func gives Nothing for
    """  #125 (line in Coconut source)
    return _coconut_frozendict({k: mv.x for k in sorted(keys) for mv in (func(k),) if (isinstance)(mv, Just)})  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetMaybe)  #121 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def fromSetA(func: _coconut.typing.Callable[[T.Any], T.Any], keys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #129 (line in Coconut source)
    """
    fromSetA :: Applicative f => (k -> f a) -> Set k -> f (Map k a)
    -- in ascending order of the keys
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(frozendict, traverse(lambda k: fmap(lambda v: (k, v), func(k)), sorted(keys)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetA)  #129 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def _justs(m: T.Mapping[T.Any, Maybe[V]]) -> T.Mapping[T.Any, V]:  #137 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)((lambda x: x), m)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_justs)  #137 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def fromSetMaybeA(func: _coconut.typing.Callable[[T.Any], T.Any], keys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #140 (line in Coconut source)
    """
    fromSetMaybeA :: Applicative f => (k -> f (Maybe a)) -> Set k -> f (Map k a)
    """  #143 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_justs, fromSetA(func, keys))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetMaybeA)  #140 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def fromArgSet(args: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, T.Any]:  #147 (line in Coconut source)
    """
    fromArgSet :: Set (Arg k a) -> Map k a
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((arg.arg, arg.value) for arg in args))  #151 (line in Coconut source)


# Insertion and deletion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArgSet)  #147 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def insert(k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #157 (line in Coconut source)
    """
    insert :: Ord k => k -> a -> Map k a -> Map k a
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: m.items(), lambda: [(k, v),]))))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #157 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def insertWith(func: _coconut.typing.Callable[[V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #164 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> k -> a -> Map k a -> Map k a
    -- inserts func(v, old) if k is already present
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(v, m[k]) if k in m else v, m)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def insertWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #172 (line in Coconut source)
    """
    insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> Map k a
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(k, v, m[k]) if k in m else v, m)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #172 (line in Coconut source)


def delete(k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #179 (line in Coconut source)
    """
    delete :: Ord k => k -> Map k a -> Map k a
    """  #182 (line in Coconut source)
    return _coconut_frozendict({key: v for key, v in m.items() if key != k})  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #179 (line in Coconut source)


def adjust(func: _coconut.typing.Callable[[V], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #186 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> k -> Map k a -> Map k a
    """  #189 (line in Coconut source)
    return _coconut_frozendict({key: func(v) if key == k else v for key, v in m.items()})  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def adjustWithKey(func: _coconut.typing.Callable[[T.Any, V], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #193 (line in Coconut source)
    """
    adjustWithKey :: Ord k => (k -> a -> a) -> k -> Map k a -> Map k a
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(_coconut_partial(func, k), k, m)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def update(func: _coconut.typing.Callable[[V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #200 (line in Coconut source)
    """
    update :: Ord k => (a -> Maybe a) -> k -> Map k a -> Map k a
    -- deletes k if func returns Nothing
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(alter)(lambda mv: func(mv.x) if (isinstance)(mv, Just) else nothing, k, m)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #200 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def alter(func: _coconut.typing.Callable[[Maybe[V]], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #208 (line in Coconut source)
    """
    alter :: Ord k => (Maybe a -> Maybe a) -> k -> Map k a -> Map k a
    -- func gets Just(the current value) or Nothing, and returns the new
    --  value or Nothing to delete k
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(_set)(k, m, func(lookup(k, m)))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #208 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def upsert(func: _coconut.typing.Callable[[Maybe[V]], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #217 (line in Coconut source)
    """
    upsert :: Ord k => (Maybe a -> a) -> k -> Map k a -> Map k a
    -- sets k to func(Just(its current value)), or to func(Nothing)
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(lookup(k, m)), m)  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #217 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def pop(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #225 (line in Coconut source)
    """
    pop :: Ord k => k -> Map k a -> Maybe (a, Map k a)
    -- k's value and the map without it, if k is present
    """  #229 (line in Coconut source)
    if k in m:  #230 (line in Coconut source)
        return _coconut_tail_call_of(Just)((m[k], delete(k, m)))  #230 (line in Coconut source)
    return nothing  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #225 (line in Coconut source)


if TYPE_CHECKING:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    def _set(k: T.Any, m: T.Mapping[T.Any, V], mv: Maybe[V]) -> T.Mapping[T.Any, V]:  #233 (line in Coconut source)
        """Sets k to the value in mv, or deletes k if mv is Nothing."""  #233 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #233 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(k: T.Any, m: T.Mapping[T.Any, V], mv: Maybe[V]) -> None:  #233 (line in Coconut source)
        if _coconut.isinstance(mv, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(mv, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #233 (line in Coconut source)
            pass  #233 (line in Coconut source)
        else:  #233 (line in Coconut source)
            _coconut.match_must_be_total(mv)  #233 (line in Coconut source)

else:  #233 (line in Coconut source)
    @_coconut_tco  #233 (line in Coconut source)
    @_coconut_match_params('3 k, m, mv', {"k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "mv": 'Maybe[V]', "return": 'T.Mapping[T.Any, V]'})  #234 (line in Coconut source)
    def _set(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #233 (line in Coconut source)
        """Sets k to the value in mv, or deletes k if mv is Nothing."""  #233 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #233 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #233 (line in Coconut source)

        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #233 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #233 (line in Coconut source)
        if not _coconut_match_check_0:  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #236 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #236 (line in Coconut source)
                k = _coconut_sentinel  #236 (line in Coconut source)
                m = _coconut_sentinel  #236 (line in Coconut source)
                v = _coconut_sentinel  #236 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #236 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #236 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #236 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #236 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just):  #236 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #236 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[0]  #236 (line in Coconut source)
                        if not _coconut_match_kwargs:  #236 (line in Coconut source)
                            _coconut_match_check_0 = True  #236 (line in Coconut source)
            if _coconut_match_check_0:  #236 (line in Coconut source)
                k = _coconut_match_set_name_k  #236 (line in Coconut source)
                m = _coconut_match_set_name_m  #236 (line in Coconut source)
                v = _coconut_match_set_name_v  #236 (line in Coconut source)

                return _coconut_tail_call_of(insert)(k, v, m)  #236 (line in Coconut source)

        if not _coconut_match_check_0:  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #237 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #237 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #237 (line in Coconut source)
                k = _coconut_sentinel  #237 (line in Coconut source)
                m = _coconut_sentinel  #237 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #237 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #237 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #237 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #237 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #237 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #237 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #237 (line in Coconut source)
                        if not _coconut_match_kwargs:  #237 (line in Coconut source)
                            _coconut_match_check_0 = True  #237 (line in Coconut source)
            if _coconut_match_check_0:  #237 (line in Coconut source)
                k = _coconut_match_set_name_k  #237 (line in Coconut source)
                m = _coconut_match_set_name_m  #237 (line in Coconut source)

                return _coconut_tail_call_of(delete)(k, m)  #237 (line in Coconut source)



        if _coconut_match_check_0 is False:  #233 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set:', _coconut_match_args, _coconut_match_kwargs)  #233 (line in Coconut source)




@_coconut_tco  #240 (line in Coconut source)
def alterF(func: _coconut.typing.Callable[[Maybe[V]], T.Any], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #240 (line in Coconut source)
    """
    alterF :: (Ord k, Functor f) => (Maybe a -> f (Maybe a)) -> k -> Map k a -> f (Map k a)
    -- alter with an effect (any Functor), e.g. alterF(mv => [nothing, Just(1)], k, m)
    --  gives the map without k and the map with k set to 1
    """  #245 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_set, k, m), func(lookup(k, m)))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF)  #240 (line in Coconut source)


def insertLookupWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #249 (line in Coconut source)
    """
    insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> (Maybe a, Map k a)
    -- insertWithKey, also returning the old value
    """  #253 (line in Coconut source)
    return (lookup(k, m), insertWithKey(func, k, v, m))  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLookupWithKey)  #249 (line in Coconut source)


@_coconut_tco  #257 (line in Coconut source)
def updateLookupWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #257 (line in Coconut source)
    """
    updateLookupWithKey :: Ord k => (k -> a -> Maybe a) -> k -> Map k a -> (Maybe a, Map k a)
    -- updateWithKey, also returning the new value if k was updated, or the
    --  old value if it was deleted
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(func, k, m, lookup(k, m))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateLookupWithKey)  #257 (line in Coconut source)


if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def _updated(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V], old: Maybe[V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #266 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #266 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V], old: Maybe[V]) -> None:  #266 (line in Coconut source)
        if _coconut.isinstance(old, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(old, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #266 (line in Coconut source)
            pass  #266 (line in Coconut source)
        else:  #266 (line in Coconut source)
            _coconut.match_must_be_total(old)  #266 (line in Coconut source)

else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('4 func, k, m, old', {"func": '_coconut.typing.Callable[[T.Any, V], Maybe[V]]', "k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "old": 'Maybe[V]', "return": '(_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]])'})  #267 (line in Coconut source)
    def _updated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #266 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

        if TYPE_CHECKING:  #266 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #266 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
        if not _coconut_match_check_1:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #268 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #268 (line in Coconut source)
                func = _coconut_sentinel  #268 (line in Coconut source)
                k = _coconut_sentinel  #268 (line in Coconut source)
                m = _coconut_sentinel  #268 (line in Coconut source)
                v = _coconut_sentinel  #268 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("func" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #268 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #268 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[1]  #268 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[2]  #268 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #268 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just):  #268 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_5[0]  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_1 = True  #268 (line in Coconut source)
            if _coconut_match_check_1:  #268 (line in Coconut source)
                func = _coconut_match_set_name_func  #268 (line in Coconut source)
                k = _coconut_match_set_name_k  #268 (line in Coconut source)
                m = _coconut_match_set_name_m  #268 (line in Coconut source)
                v = _coconut_match_set_name_v  #268 (line in Coconut source)

                return _coconut_tail_call_of(_after_update)(k, m, v, func(k, v))  #268 (line in Coconut source)

        if not _coconut_match_check_1:  #269 (line in Coconut source)
            if TYPE_CHECKING:  #269 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #269 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #269 (line in Coconut source)
                m = _coconut_sentinel  #269 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs):  #269 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[2]  #269 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3]  #269 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing):  #269 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_1 = True  #269 (line in Coconut source)
            if _coconut_match_check_1:  #269 (line in Coconut source)
                m = _coconut_match_set_name_m  #269 (line in Coconut source)

                return (nothing, m)  #269 (line in Coconut source)



        if _coconut_match_check_1 is False:  #266 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _updated:', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)




if TYPE_CHECKING:  #272 (line in Coconut source)
    def _after_update(k: T.Any, m: T.Mapping[T.Any, V], old: V, new: Maybe[V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #272 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #272 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(k: T.Any, m: T.Mapping[T.Any, V], old: V, new: Maybe[V]) -> None:  #272 (line in Coconut source)
        if _coconut.isinstance(new, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(new, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #272 (line in Coconut source)
            pass  #272 (line in Coconut source)
        else:  #272 (line in Coconut source)
            _coconut.match_must_be_total(new)  #272 (line in Coconut source)

else:  #272 (line in Coconut source)
    @_coconut_match_params('0 k, m, old, new', {"k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "old": 'V', "new": 'Maybe[V]', "return": '(_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]])'})  #272 (line in Coconut source)
    def _after_update(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        if TYPE_CHECKING:  #272 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #272 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_2:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_sentinel  #274 (line in Coconut source)
                k = _coconut_sentinel  #274 (line in Coconut source)
                m = _coconut_sentinel  #274 (line in Coconut source)
                new = _coconut_sentinel  #274 (line in Coconut source)
                v = _coconut_sentinel  #274 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("new" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #274 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #274 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("new")  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #274 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_8  #274 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #274 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_9[0]  #274 (line in Coconut source)
                        if not _coconut_match_kwargs:  #274 (line in Coconut source)
                            _coconut_match_check_2 = True  #274 (line in Coconut source)
            if _coconut_match_check_2:  #274 (line in Coconut source)
                k = _coconut_match_set_name_k  #274 (line in Coconut source)
                m = _coconut_match_set_name_m  #274 (line in Coconut source)
                new = _coconut_match_set_name_new  #274 (line in Coconut source)
                v = _coconut_match_set_name_v  #274 (line in Coconut source)

                return (new, insert(k, v, m))  #274 (line in Coconut source)

        if not _coconut_match_check_2:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #275 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #275 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #275 (line in Coconut source)
                k = _coconut_sentinel  #275 (line in Coconut source)
                m = _coconut_sentinel  #275 (line in Coconut source)
                old = _coconut_sentinel  #275 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #275 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[2]  #275 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing):  #275 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_2 = True  #275 (line in Coconut source)
            if _coconut_match_check_2:  #275 (line in Coconut source)
                k = _coconut_match_set_name_k  #275 (line in Coconut source)
                m = _coconut_match_set_name_m  #275 (line in Coconut source)
                old = _coconut_match_set_name_old  #275 (line in Coconut source)

                return (Just(old), delete(k, m))  #275 (line in Coconut source)


# Query:



        if _coconut_match_check_2 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_update:', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)




@_coconut_tco  #281 (line in Coconut source)
def lookup(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[V]:  #281 (line in Coconut source)
    """
    lookup :: Ord k => k -> Map k a -> Maybe a
    """  #284 (line in Coconut source)
    if k in m:  #285 (line in Coconut source)
        return _coconut_tail_call_of(Just)(m[k])  #285 (line in Coconut source)
    return nothing  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #281 (line in Coconut source)


@_coconut_tco  #288 (line in Coconut source)
def findWithDefault(default: V, k: T.Any, m: T.Mapping[T.Any, V]) -> V:  #288 (line in Coconut source)
    """
    findWithDefault :: Ord k => a -> k -> Map k a -> a
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(m.get)(k, default)  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithDefault)  #288 (line in Coconut source)


def member(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #295 (line in Coconut source)
    """
    member :: Ord k => k -> Map k a -> Bool
    """  #298 (line in Coconut source)
    return k in m  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #295 (line in Coconut source)


def notMember(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #302 (line in Coconut source)
    """
    notMember :: Ord k => k -> Map k a -> Bool
    """  #305 (line in Coconut source)
    return k not in m  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #302 (line in Coconut source)


def size(m: T.Mapping[T.Any, V]) -> int:  #309 (line in Coconut source)
    """
    size :: Map k a -> Int
    """  #312 (line in Coconut source)
    return len(m)  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #309 (line in Coconut source)


def null(m: T.Mapping[T.Any, V]) -> bool:  #316 (line in Coconut source)
    """
    null :: Map k a -> Bool
    """  #319 (line in Coconut source)
    return not m  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def _lookup_by(m: T.Mapping[T.Any, V], keys: T.List[T.Any]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #323 (line in Coconut source)
    if keys:  #324 (line in Coconut source)
        return _coconut_tail_call_of(Just)((keys[0], m[keys[0]]))  #324 (line in Coconut source)
    return nothing  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_by)  #323 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def lookupLT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #327 (line in Coconut source)
    """
    lookupLT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the largest key smaller than k
    """  #331 (line in Coconut source)
    _coconut_where_ks_0 = _keys(m)  #333 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_0[:_bisect.bisect_left(_coconut_where_ks_0, k)][-1:])  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLT)  #327 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def lookupGT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #336 (line in Coconut source)
    """
    lookupGT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the smallest key larger than k
    """  #340 (line in Coconut source)
    _coconut_where_ks_1 = _keys(m)  #342 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_1[_bisect.bisect_right(_coconut_where_ks_1, k):][:1])  #341 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGT)  #336 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def lookupLE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #345 (line in Coconut source)
    """
    lookupLE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #348 (line in Coconut source)
    _coconut_where_ks_2 = _keys(m)  #350 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_2[:_bisect.bisect_right(_coconut_where_ks_2, k)][-1:])  #349 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLE)  #345 (line in Coconut source)


@_coconut_tco  #353 (line in Coconut source)
def lookupGE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #353 (line in Coconut source)
    """
    lookupGE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #356 (line in Coconut source)
    _coconut_where_ks_3 = _keys(m)  #358 (line in Coconut source)


# Combination:


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_3[_bisect.bisect_left(_coconut_where_ks_3, k):][:1])  #357 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGE)  #353 (line in Coconut source)


@_coconut_tco  #364 (line in Coconut source)
def union(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #364 (line in Coconut source)
    """
    union :: Ord k => Map k a -> Map k a -> Map k a
    -- left-biased
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: m2.items(), lambda: m1.items()))))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #364 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def unionWith(func: _coconut.typing.Callable[[V, V], V], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #372 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(unionWithKey)(lambda _, x, y: func(x, y), m1, m2)  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #372 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def unionWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #379 (line in Coconut source)
    """
    unionWithKey :: Ord k => (k -> a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(  #383 (line in Coconut source)
        ((k, func(k, m1[k], m2[k]) if k in m1 and k in m2 else m1[k] if k in m1 else m2[k])  #384 (line in Coconut source)
        for k in set(m1) | set(m2)))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #379 (line in Coconut source)


@_coconut_tco  #389 (line in Coconut source)
def unions(ms: _coconut.typing.Iterable[T.Mapping[T.Any, V]]) -> T.Mapping[T.Any, V]:  #389 (line in Coconut source)
    """
    unions :: (Foldable f, Ord k) => f (Map k a) -> Map k a
    """  #392 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))(  #393 (line in Coconut source)
        (reduce)(union, ms, T.cast(T.Mapping[T.Any, V], empty)))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #389 (line in Coconut source)


@_coconut_tco  #400 (line in Coconut source)
def unionsWith(func: _coconut.typing.Callable[[V, V], V], ms: _coconut.typing.Iterable[T.Mapping[T.Any, V]]) -> T.Mapping[T.Any, V]:  #400 (line in Coconut source)
    """
    unionsWith :: (Foldable f, Ord k) => (a -> a -> a) -> f (Map k a) -> Map k a
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))(  #404 (line in Coconut source)
        (reduce)(_coconut_partial(unionWith, func), ms, T.cast(T.Mapping[T.Any, V], empty)))  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #400 (line in Coconut source)


def difference(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, T.Any]) -> T.Mapping[T.Any, V]:  #411 (line in Coconut source)
    """
    difference :: Ord k => Map k a -> Map k b -> Map k a
    (\\\\) = difference
    """  #415 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m1.items() if k not in m2})  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #411 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def differenceWith(func: _coconut.typing.Callable[[V, W], Maybe[V]], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> T.Mapping[T.Any, V]:  #419 (line in Coconut source)
    """
    differenceWith :: Ord k => (a -> b -> Maybe a) -> Map k a -> Map k b -> Map k a
    """  #422 (line in Coconut source)
    return _coconut_tail_call_of(differenceWithKey)(lambda _, v, w: func(v, w), m1, m2)  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWith)  #419 (line in Coconut source)


@_coconut_tco  #426 (line in Coconut source)
def differenceWithKey(  #426 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, W], Maybe[V]], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]  #427 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #428 (line in Coconut source)
    """
    differenceWithKey :: Ord k => (k -> a -> b -> Maybe a) -> Map k a -> Map k b -> Map k a
    -- the keys in both maps get the value func gives, or are dropped
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybeWithKey)(lambda k, v: func(k, v, m2[k]) if k in m2 else Just(v), m1)  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWithKey)  #426 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def symmetricDifference(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #436 (line in Coconut source)
    """
    symmetricDifference :: Ord k => Map k a -> Map k a -> Map k a
    -- the entries whose keys are in exactly one of the maps
    """  #440 (line in Coconut source)
    return _coconut_tail_call_of(union)(difference(m1, m2), difference(m2, m1))  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricDifference)  #436 (line in Coconut source)


def intersection(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, T.Any]) -> T.Mapping[T.Any, V]:  #444 (line in Coconut source)
    """
    intersection :: Ord k => Map k a -> Map k b -> Map k a
    """  #447 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m1.items() if k in m2})  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #444 (line in Coconut source)


def intersectionWith(  #451 (line in Coconut source)
    func: _coconut.typing.Callable[[V, W], T.Any], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]  #452 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #453 (line in Coconut source)
    """
    intersectionWith :: Ord k => (a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #456 (line in Coconut source)
    return _coconut_frozendict({k: func(v, m2[k]) for k, v in m1.items() if k in m2})  #457 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #451 (line in Coconut source)


def withoutKeys(m: T.Mapping[T.Any, V], keys: T.Container[T.Any]) -> T.Mapping[T.Any, V]:  #460 (line in Coconut source)
    """
    withoutKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #463 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if k not in keys})  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutKeys)  #460 (line in Coconut source)


def restrictKeys(m: T.Mapping[T.Any, V], keys: T.Container[T.Any]) -> T.Mapping[T.Any, V]:  #467 (line in Coconut source)
    """
    restrictKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #470 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if k in keys})  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrictKeys)  #467 (line in Coconut source)


def disjoint(m1: T.Mapping[T.Any, T.Any], m2: T.Mapping[T.Any, T.Any]) -> bool:  #474 (line in Coconut source)
    """
    disjoint :: Ord k => Map k a -> Map k b -> Bool
    """  #477 (line in Coconut source)
    return not any((k in m2 for k in m1))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #474 (line in Coconut source)


def isSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #481 (line in Coconut source)
    """
    isSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #484 (line in Coconut source)
    return all((k in m2 and m2[k] == v for k, v in m1.items()))  #485 (line in Coconut source)


# Traversal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOf)  #481 (line in Coconut source)


def map(func: _coconut.typing.Callable[[V], W], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #491 (line in Coconut source)
    """
    map :: (a -> b) -> Map k a -> Map k b
    """  #494 (line in Coconut source)
    return _coconut_frozendict({k: func(v) for k, v in m.items()})  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #491 (line in Coconut source)


def mapWithKey(func: _coconut.typing.Callable[[T.Any, V], W], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #498 (line in Coconut source)
    """
    mapWithKey :: (k -> a -> b) -> Map k a -> Map k b
    """  #501 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v) for k, v in m.items()})  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #498 (line in Coconut source)


@_coconut_tco  #505 (line in Coconut source)
def mapKeys(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #505 (line in Coconut source)
    """
    mapKeys :: Ord k2 => (k1 -> k2) -> Map k1 a -> Map k2 a
    -- if func maps two keys to the same key, the greater original key wins
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((func(k), m[k]) for k in _keys(m)))  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeys)  #505 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def mapKeysWith(combine: _coconut.typing.Callable[[V, V], V], func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #513 (line in Coconut source)
    """
    mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> Map k1 a -> Map k2 a
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(fromListWith)(combine, [(func(k), m[k]) for k in _keys(m)])  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysWith)  #513 (line in Coconut source)


@_coconut_tco  #520 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #520 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> Map k a -> t (Map k b)
    """  #523 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0:  #524 (line in Coconut source)
        lambda acc, k: liftA2(_coconut_partial(_with_key, k), acc, func(k, m[k])), 2:  #525 (line in Coconut source)
        pure(_coconut_frozendict())}, 3, ())))(  #527 (line in Coconut source)
        _keys(m))  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #520 (line in Coconut source)


@_coconut_tco  #531 (line in Coconut source)
def traverseMaybeWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #531 (line in Coconut source)
    """
    traverseMaybeWithKey :: Applicative f => (k -> a -> f (Maybe b)) -> Map k a -> f (Map k b)
    """  #534 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_justs, traverseWithKey(func, m))  #535 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMaybeWithKey)  #531 (line in Coconut source)


def _with_key(k: T.Any, d: T.Any, v: T.Any) -> T.Mapping[T.Any, T.Any]:  #538 (line in Coconut source)
    return d | {k: v}  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #538 (line in Coconut source)


@_coconut_tco  #541 (line in Coconut source)
def mapAccum(func: _coconut.typing.Callable[[T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #541 (line in Coconut source)
    """
    mapAccum :: (a -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #544 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumWithKey)(lambda a, _, v: func(a, v), acc, m)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #541 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def mapAccumWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #548 (line in Coconut source)
    """
    mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #551 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, _coconut_frozendict())}, 3, ())))(_keys(m))  #552 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWithKey)  #548 (line in Coconut source)


def _accum_step(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], m: T.Mapping[T.Any, V], state: (_coconut.typing.Tuple[T.Any, T.Any]), k: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #555 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_d_1 = state  #557 (line in Coconut source)
    _coconut_where_new_a_0, _coconut_where_w_0 = func(_coconut_where_a_0, k, m[k])  #558 (line in Coconut source)


    return (_coconut_where_new_a_0, _coconut_where_d_1 | {k: _coconut_where_w_0})  #556 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accum_step)  #555 (line in Coconut source)


@_coconut_tco  #561 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[V], Maybe[W]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #561 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Map k a -> Map k b
    """  #564 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybeWithKey)(lambda _, v: func(v), m)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #561 (line in Coconut source)


def mapMaybeWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[W]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #568 (line in Coconut source)
    """
    mapMaybeWithKey :: (k -> a -> Maybe b) -> Map k a -> Map k b
    """  #571 (line in Coconut source)
    return _coconut_frozendict({k: mw.x for k, v in m.items() for mw in (func(k, v),) if (isinstance)(mw, Just)})  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeWithKey)  #568 (line in Coconut source)


@_coconut_tco  #575 (line in Coconut source)
def mapEither(func: _coconut.typing.Callable[[V], Either], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, T.Any], T.Mapping[T.Any, T.Any]]):  #575 (line in Coconut source)
    """
    mapEither :: (a -> Either b c) -> Map k a -> (Map k b, Map k c)
    """  #578 (line in Coconut source)
    return _coconut_tail_call_of(mapEitherWithKey)(lambda _, v: func(v), m)  #579 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #575 (line in Coconut source)


def mapEitherWithKey(func: _coconut.typing.Callable[[T.Any, V], Either], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, T.Any], T.Mapping[T.Any, T.Any]]):  #582 (line in Coconut source)
    """
    mapEitherWithKey :: (k -> a -> Either b c) -> Map k a -> (Map k b, Map k c)
    """  #585 (line in Coconut source)
    _coconut_where_results_0 = [(k, func(k, v)) for k, v in m.items()]  #590 (line in Coconut source)


    return (  #586 (line in Coconut source)
        _coconut_frozendict({k: e.x for k, e in _coconut_where_results_0 if (isinstance)(e, Left)}),  #587 (line in Coconut source)
        _coconut_frozendict({k: e.x for k, e in _coconut_where_results_0 if (isinstance)(e, Right)}))  #588 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEitherWithKey)  #582 (line in Coconut source)


@_coconut_tco  #593 (line in Coconut source)
def mergeWithKey(  #593 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any, T.Any], Maybe],  #594 (line in Coconut source)
    only1: _coconut.typing.Callable[[T.Mapping[T.Any, T.Any]], T.Mapping[T.Any, T.Any]],  #595 (line in Coconut source)
    only2: _coconut.typing.Callable[[T.Mapping[T.Any, T.Any]], T.Mapping[T.Any, T.Any]],  #596 (line in Coconut source)
    m1: T.Mapping[T.Any, T.Any],  #597 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any],  #598 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #599 (line in Coconut source)
    """
    mergeWithKey :: Ord k => (k -> a -> b -> Maybe c) -> (Map k a -> Map k c) -> (Map k b -> Map k c) -> Map k a -> Map k b -> Map k c
    -- combines the keys in both maps with combine (dropping those it gives
    --  Nothing for), and the keys in only one with only1 or only2
    """  #604 (line in Coconut source)
    return _coconut_tail_call_of(unions)([  #605 (line in Coconut source)
        mapMaybeWithKey(lambda k, v: combine(k, v, m2[k]), intersection(m1, m2)),  #606 (line in Coconut source)
        only1(difference(m1, m2)),  #607 (line in Coconut source)
        only2(difference(m2, m1))])  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeWithKey)  #593 (line in Coconut source)


@_coconut_tco  #612 (line in Coconut source)
def compose(bc: T.Mapping[T.Any, V], ab: T.Mapping[T.Any, T.Any]) -> T.Mapping[T.Any, V]:  #612 (line in Coconut source)
    """
    compose :: Ord b => Map b c -> Map a b -> Map a c
    -- the map that looks a key up in ab, then the result in bc
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(_coconut_complex_partial(lookup, {1: bc}, 2, ()), ab)  #617 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #612 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[V, T.Any], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #623 (line in Coconut source)
    """
    foldr :: (a -> b -> b) -> b -> Map k a -> b
    """  #626 (line in Coconut source)
    return (reduce)(lambda acc, k: func(m[k], acc), reversed(_keys(m)), z)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #623 (line in Coconut source)


def foldl(func: _coconut.typing.Callable[[T.Any, V], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #630 (line in Coconut source)
    """
    foldl :: (a -> b -> a) -> a -> Map k b -> a
    """  #633 (line in Coconut source)
    return (reduce)(lambda acc, k: func(acc, m[k]), _keys(m), z)  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #630 (line in Coconut source)


def foldrWithKey(func: _coconut.typing.Callable[[T.Any, V, T.Any], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #637 (line in Coconut source)
    """
    foldrWithKey :: (k -> a -> b -> b) -> b -> Map k a -> b
    """  #640 (line in Coconut source)
    return (reduce)(lambda acc, k: func(k, m[k], acc), reversed(_keys(m)), z)  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithKey)  #637 (line in Coconut source)


def foldlWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #644 (line in Coconut source)
    """
    foldlWithKey :: (a -> k -> b -> a) -> a -> Map k b -> a
    """  #647 (line in Coconut source)
    return (reduce)(lambda acc, k: func(acc, k, m[k]), _keys(m), z)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKey)  #644 (line in Coconut source)


@_coconut_tco  #651 (line in Coconut source)
def foldMapWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #651 (line in Coconut source)
    """
    foldMapWithKey :: Monoid m => (k -> a -> m) -> Map k a -> m
    """  #654 (line in Coconut source)
    return _coconut_tail_call_of(foldrWithKey)(lambda k, v, acc: mappend(func(k, v), acc), mempty, m)  #655 (line in Coconut source)


# Conversion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithKey)  #651 (line in Coconut source)


def elems(m: T.Mapping[T.Any, V]) -> T.List[V]:  #661 (line in Coconut source)
    """
    elems :: Map k a -> [a]
    -- in ascending key order
    """  #665 (line in Coconut source)
    return [m[k] for k in _keys(m)]  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #661 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #669 (line in Coconut source)
    """
    keys :: Map k a -> [k]
    -- in ascending order
    """  #673 (line in Coconut source)
    return _coconut_tail_call_of(_keys)(m)  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #669 (line in Coconut source)


def keysSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #677 (line in Coconut source)
    """
    keysSet :: Map k a -> Set k
    """  #680 (line in Coconut source)
    return frozenset(m)  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #677 (line in Coconut source)


def toList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #684 (line in Coconut source)
    """
    toList :: Map k a -> [(k, a)]
    -- in ascending key order
    """  #688 (line in Coconut source)
    return [(k, m[k]) for k in _keys(m)]  #689 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #684 (line in Coconut source)


assocs = toList  #692 (line in Coconut source)
toAscList = toList  #693 (line in Coconut source)


def toDescList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #696 (line in Coconut source)
    """
    toDescList :: Map k a -> [(k, a)]
    """  #699 (line in Coconut source)
    return toList(m)[::-1]  #700 (line in Coconut source)


# Filter:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #696 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #706 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Map k a -> Map k a
    """  #709 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(v)})  #710 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #706 (line in Coconut source)


def filterWithKey(pred: _coconut.typing.Callable[[T.Any, V], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #713 (line in Coconut source)
    """
    filterWithKey :: (k -> a -> Bool) -> Map k a -> Map k a
    """  #716 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(k, v)})  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #713 (line in Coconut source)


def filterKeys(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #720 (line in Coconut source)
    """
    filterKeys :: (k -> Bool) -> Map k a -> Map k a
    """  #723 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(k)})  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterKeys)  #720 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #727 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #730 (line in Coconut source)
    return (filter(pred, m), filter(lambda v: not pred(v), m))  #731 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #727 (line in Coconut source)


def partitionWithKey(pred: _coconut.typing.Callable[[T.Any, V], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #734 (line in Coconut source)
    """
    partitionWithKey :: (k -> a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #737 (line in Coconut source)
    return (filterWithKey(pred, m), filterWithKey(lambda k, v: not pred(k, v), m))  #738 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWithKey)  #734 (line in Coconut source)


def split(k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #741 (line in Coconut source)
    """
    split :: Ord k => k -> Map k a -> (Map k a, Map k a)
    -- the keys smaller than k, and the keys larger than k
    """  #745 (line in Coconut source)
    return (filterWithKey(lambda key, _: key < k, m), filterWithKey(lambda key, _: key > k, m))  # type: ignore  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #741 (line in Coconut source)


def splitLookup(k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], Maybe[V], T.Mapping[T.Any, V]]):  #749 (line in Coconut source)
    """
    splitLookup :: Ord k => k -> Map k a -> (Map k a, Maybe a, Map k a)
    """  #752 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = split(k, m)  #754 (line in Coconut source)


# Indexed:


    return (_coconut_where_lo_0, lookup(k, m), _coconut_where_hi_0)  #753 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLookup)  #749 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def lookupIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[int]:  #760 (line in Coconut source)
    """
    lookupIndex :: Ord k => k -> Map k a -> Maybe Int
    """  #763 (line in Coconut source)
    if k in m:  #764 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_keys(m).index(k))  #764 (line in Coconut source)
    return nothing  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupIndex)  #760 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def findIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> int:  #767 (line in Coconut source)
    """
    findIndex :: Ord k => k -> Map k a -> Int
    """  #770 (line in Coconut source)
    if k in m:  #771 (line in Coconut source)
        return _coconut_tail_call_of(_keys(m).index)(k)  #771 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findIndex: element is not in the map")  #771 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #767 (line in Coconut source)


@_coconut_tco  #774 (line in Coconut source)
def elemAt(i: int, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #774 (line in Coconut source)
    """
    elemAt :: Int -> Map k a -> (k, a)
    """  #777 (line in Coconut source)
    if 0 <= i < len(m):  #778 (line in Coconut source)
        return toList(m)[i]  #778 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.elemAt: index out of range")  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #774 (line in Coconut source)


@_coconut_tco  #781 (line in Coconut source)
def take(n: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #781 (line in Coconut source)
    """
    take :: Int -> Map k a -> Map k a
    """  #784 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(toList(m)[:max(n, 0)])  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #781 (line in Coconut source)


@_coconut_tco  #788 (line in Coconut source)
def drop(n: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #788 (line in Coconut source)
    """
    drop :: Int -> Map k a -> Map k a
    """  #791 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(toList(m)[max(n, 0):])  #792 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #788 (line in Coconut source)


def splitAt(n: int, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #795 (line in Coconut source)
    """
    splitAt :: Int -> Map k a -> (Map k a, Map k a)
    """  #798 (line in Coconut source)
    return (take(n, m), drop(n, m))  #799 (line in Coconut source)


# Min/Max:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #795 (line in Coconut source)


@_coconut_tco  #805 (line in Coconut source)
def lookupMin(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #805 (line in Coconut source)
    """
    lookupMin :: Map k a -> Maybe (k, a)
    """  #808 (line in Coconut source)
    _coconut_where_k_0 = min(m) if m else None  #810 (line in Coconut source)


    if m:  #809 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_k_0, m[_coconut_where_k_0]))  #809 (line in Coconut source)
    return nothing  #809 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMin)  #805 (line in Coconut source)


@_coconut_tco  #813 (line in Coconut source)
def lookupMax(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #813 (line in Coconut source)
    """
    lookupMax :: Map k a -> Maybe (k, a)
    """  #816 (line in Coconut source)
    _coconut_where_k_1 = max(m) if m else None  #818 (line in Coconut source)


    if m:  #817 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_k_1, m[_coconut_where_k_1]))  #817 (line in Coconut source)
    return nothing  #817 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMax)  #813 (line in Coconut source)


@_coconut_tco  #821 (line in Coconut source)
def findMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #821 (line in Coconut source)
    """
    findMin :: Map k a -> (k, a)
    """  #824 (line in Coconut source)
    _coconut_where_k_2 = min(m) if m else None  #826 (line in Coconut source)


    if m:  #825 (line in Coconut source)
        return (_coconut_where_k_2, m[_coconut_where_k_2])  #825 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findMin: empty map has no minimal element")  #825 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #821 (line in Coconut source)


@_coconut_tco  #829 (line in Coconut source)
def findMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #829 (line in Coconut source)
    """
    findMax :: Map k a -> (k, a)
    """  #832 (line in Coconut source)
    _coconut_where_k_3 = max(m) if m else None  #834 (line in Coconut source)


    if m:  #833 (line in Coconut source)
        return (_coconut_where_k_3, m[_coconut_where_k_3])  #833 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findMax: empty map has no maximal element")  #833 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #829 (line in Coconut source)


@_coconut_tco  #837 (line in Coconut source)
def deleteMin(m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #837 (line in Coconut source)
    """
    deleteMin :: Map k a -> Map k a
    """  #840 (line in Coconut source)
    if m:  #841 (line in Coconut source)
        return _coconut_tail_call_of(delete)(min(m), m)  #841 (line in Coconut source)
    return empty  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #837 (line in Coconut source)


@_coconut_tco  #844 (line in Coconut source)
def deleteMax(m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #844 (line in Coconut source)
    """
    deleteMax :: Map k a -> Map k a
    """  #847 (line in Coconut source)
    if m:  #848 (line in Coconut source)
        return _coconut_tail_call_of(delete)(max(m), m)  #848 (line in Coconut source)
    return empty  #848 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #844 (line in Coconut source)


@_coconut_tco  #851 (line in Coconut source)
def minViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]])]:  #851 (line in Coconut source)
    """
    minViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #854 (line in Coconut source)
    if m:  #855 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(m), deleteMin(m)))  #855 (line in Coconut source)
    return nothing  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minViewWithKey)  #851 (line in Coconut source)


@_coconut_tco  #858 (line in Coconut source)
def maxViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]])]:  #858 (line in Coconut source)
    """
    maxViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #861 (line in Coconut source)
    if m:  #862 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(m), deleteMax(m)))  #862 (line in Coconut source)
    return nothing  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxViewWithKey)  #858 (line in Coconut source)


@_coconut_tco  #865 (line in Coconut source)
def minView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #865 (line in Coconut source)
    """
    minView :: Map k a -> Maybe (a, Map k a)
    """  #868 (line in Coconut source)
    if m:  #869 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(m)[1], deleteMin(m)))  #869 (line in Coconut source)
    return nothing  #869 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #865 (line in Coconut source)


@_coconut_tco  #872 (line in Coconut source)
def maxView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #872 (line in Coconut source)
    """
    maxView :: Map k a -> Maybe (a, Map k a)
    """  #875 (line in Coconut source)
    if m:  #876 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(m)[1], deleteMax(m)))  #876 (line in Coconut source)
    return nothing  #876 (line in Coconut source)


# More of containers' API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #872 (line in Coconut source)


@_coconut_tco  #882 (line in Coconut source)
def updateWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #882 (line in Coconut source)
    """
    updateWithKey :: Ord k => (k -> a -> Maybe a) -> k -> Map k a -> Map k a
    """  #885 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(func, k), k, m)  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKey)  #882 (line in Coconut source)


def intersectionWithKey(  #889 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, W], T.Any], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]  #890 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #891 (line in Coconut source)
    """
    intersectionWithKey :: Ord k => (k -> a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #894 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v, m2[k]) for k, v in m1.items() if k in m2})  #895 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWithKey)  #889 (line in Coconut source)


@_coconut_tco  #898 (line in Coconut source)
def mapAccumRWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #898 (line in Coconut source)
    """
    mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    -- mapAccumWithKey from the largest key down
    """  #902 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #903 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #903 (line in Coconut source)
        _coconut_match_check_3 = False  #903 (line in Coconut source)
        if TYPE_CHECKING:  #903 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #903 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #903 (line in Coconut source)
            a = _coconut_sentinel  #903 (line in Coconut source)
            d = _coconut_sentinel  #903 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #903 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #903 (line in Coconut source)
        if _coconut_match_args_len == 1:  #903 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #903 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #903 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_12[0]  #903 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_12[1]  #903 (line in Coconut source)
                if not _coconut_match_kwargs:  #903 (line in Coconut source)
                    _coconut_match_check_3 = True  #903 (line in Coconut source)
        if _coconut_match_check_3:  #903 (line in Coconut source)
            a = _coconut_match_set_name_a  #903 (line in Coconut source)
            d = _coconut_match_set_name_d  #903 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #903 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reversed(_keys(m)) |> reduce$(_accum_step$(func, m), ?, (acc, fd{})) |> def ((a, d)) => (a, _sorted_dict(d.items()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #903 (line in Coconut source)
        if _coconut_match_check_3 is False:  #903 (line in Coconut source)
            raise _coconut_FunctionMatchError('reversed(_keys(m)) |> reduce$(_accum_step$(func, m), ?, (acc, fd{})) |> def ((a, d)) => (a, _sorted_dict(d.items()))', _coconut_match_args, _coconut_match_kwargs)  #903 (line in Coconut source)
        return (a, _sorted_dict(d.items()))  #903 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))((_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, _coconut_frozendict())}, 3, ()))(reversed(_keys(m))))  #903 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumRWithKey)  #898 (line in Coconut source)


mapKeysMonotonic = mapKeys  #906 (line in Coconut source)


@_coconut_tco  #909 (line in Coconut source)
def mapAssocsMonotonic(func: _coconut.typing.Callable[[T.Any, V], (_coconut.typing.Tuple[T.Any, W])], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #909 (line in Coconut source)
    """
    mapAssocsMonotonic :: (k1 -> a1 -> (k2, a2)) -> Map k1 a1 -> Map k2 a2
    -- (func doesn't need to be monotonic here)
    """  #913 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((func(k, v) for k, v in toList(m)))  #914 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAssocsMonotonic)  #909 (line in Coconut source)


foldr_ = foldr  # foldr' (evaluation is already strict)  #917 (line in Coconut source)
foldl_ = foldl  # foldl'  #918 (line in Coconut source)
foldrWithKey_ = foldrWithKey  # foldrWithKey'  #919 (line in Coconut source)
foldlWithKey_ = foldlWithKey  # foldlWithKey'  #920 (line in Coconut source)


def isSubmapOfBy(eq: _coconut.typing.Callable[[V, W], bool], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> bool:  #923 (line in Coconut source)
    """
    isSubmapOfBy :: Ord k => (a -> b -> Bool) -> Map k a -> Map k b -> Bool
    """  #926 (line in Coconut source)
    return all((k in m2 and eq(v, m2[k]) for k, v in m1.items()))  #927 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOfBy)  #923 (line in Coconut source)


@_coconut_tco  #930 (line in Coconut source)
def isProperSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #930 (line in Coconut source)
    """
    isProperSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #933 (line in Coconut source)
    if TYPE_CHECKING:  #934 (line in Coconut source)
        return len(m1) < len(m2) and isSubmapOf(m1, m2)  #934 (line in Coconut source)
    else:  #934 (line in Coconut source)
        _coconut_tail_operand_0 = len(m1) < len(m2)  #934 (line in Coconut source)
        if not _coconut_tail_operand_0:  #934 (line in Coconut source)
            return _coconut_tail_operand_0  #934 (line in Coconut source)
        return _coconut_tail_call_of(isSubmapOf)(m1, m2)  #934 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOf)  #930 (line in Coconut source)


@_coconut_tco  #937 (line in Coconut source)
def isProperSubmapOfBy(eq: _coconut.typing.Callable[[V, W], bool], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> bool:  #937 (line in Coconut source)
    """
    isProperSubmapOfBy :: Ord k => (a -> b -> Bool) -> Map k a -> Map k b -> Bool
    """  #940 (line in Coconut source)
    if TYPE_CHECKING:  #941 (line in Coconut source)
        return len(m1) < len(m2) and isSubmapOfBy(eq, m1, m2)  #941 (line in Coconut source)
    else:  #941 (line in Coconut source)
        _coconut_tail_operand_1 = len(m1) < len(m2)  #941 (line in Coconut source)
        if not _coconut_tail_operand_1:  #941 (line in Coconut source)
            return _coconut_tail_operand_1  #941 (line in Coconut source)
        return _coconut_tail_call_of(isSubmapOfBy)(eq, m1, m2)  #941 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOfBy)  #937 (line in Coconut source)


@_coconut_tco  #944 (line in Coconut source)
def compareSize(m: T.Mapping[T.Any, T.Any], n: int) -> Ordering:  #944 (line in Coconut source)
    """
    compareSize :: Map k a -> Int -> Ordering
    """  #947 (line in Coconut source)
    return _coconut_tail_call_of(compare)(len(m), n)  #948 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareSize)  #944 (line in Coconut source)


def valid(m: T.Mapping[T.Any, T.Any]) -> bool:  #951 (line in Coconut source)
    """
    valid :: Ord k => Map k a -> Bool
    -- whether the keys are in ascending order, as they are in every map
    --  made by this module
    """  #956 (line in Coconut source)
    return list(m) == _keys(m)  #957 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #951 (line in Coconut source)


def spanAntitone(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #960 (line in Coconut source)
    """
    spanAntitone :: (k -> Bool) -> Map k a -> (Map k a, Map k a)
    -- splits where pred (true for a prefix of the keys) becomes false
    """  #964 (line in Coconut source)
    _coconut_where_n_0 = (  #966 (line in Coconut source)
        (len)(  #970 (line in Coconut source)
        (tuple)(  #969 (line in Coconut source)
        (takewhile)(pred,  #968 (line in Coconut source)
        _keys(m)))))  #967 (line in Coconut source)


    return (lambda items: (frozendict(items[:_coconut_where_n_0]), frozendict(items[_coconut_where_n_0:])))(toList(m))  #965 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #960 (line in Coconut source)


def takeWhileAntitone(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #974 (line in Coconut source)
    """
    takeWhileAntitone :: (k -> Bool) -> Map k a -> Map k a
    """  #977 (line in Coconut source)
    return spanAntitone(pred, m)[0]  #978 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileAntitone)  #974 (line in Coconut source)


def dropWhileAntitone(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #981 (line in Coconut source)
    """
    dropWhileAntitone :: (k -> Bool) -> Map k a -> Map k a
    """  #984 (line in Coconut source)
    return spanAntitone(pred, m)[1]  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileAntitone)  #981 (line in Coconut source)


def splitRoot(m: T.Mapping[T.Any, V]) -> T.List[T.Mapping[T.Any, V]]:  #988 (line in Coconut source)
    """
    splitRoot :: Map k b -> [Map k b]
    -- the map split around its middle key (no pieces if it's empty)
    """  #992 (line in Coconut source)
    _coconut_where_n_1 = len(m) // 2  #994 (line in Coconut source)


    return [take(_coconut_where_n_1, m), take(1, drop(_coconut_where_n_1, m)), drop(_coconut_where_n_1 + 1, m)] if m else []  #993 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #988 (line in Coconut source)


@_coconut_tco  #997 (line in Coconut source)
def updateAt(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], i: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #997 (line in Coconut source)
    """
    updateAt :: (k -> a -> Maybe a) -> Int -> Map k a -> Map k a
    """  #1000 (line in Coconut source)
    @_coconut_tco  #1001 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #1001 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1001 (line in Coconut source)
        _coconut_match_check_4 = False  #1001 (line in Coconut source)
        if TYPE_CHECKING:  #1001 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #1001 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #1001 (line in Coconut source)
            k = _coconut_sentinel  #1001 (line in Coconut source)
            v = _coconut_sentinel  #1001 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1001 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1001 (line in Coconut source)
        if _coconut_match_args_len == 1:  #1001 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #1001 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #1001 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_13[0]  #1001 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_13[1]  #1001 (line in Coconut source)
                if not _coconut_match_kwargs:  #1001 (line in Coconut source)
                    _coconut_match_check_4 = True  #1001 (line in Coconut source)
        if _coconut_match_check_4:  #1001 (line in Coconut source)
            k = _coconut_match_set_name_k  #1001 (line in Coconut source)
            v = _coconut_match_set_name_v  #1001 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #1001 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'elemAt(i, m) |> def ((k, v)) => _set(k, m, func(k, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1001 (line in Coconut source)
        if _coconut_match_check_4 is False:  #1001 (line in Coconut source)
            raise _coconut_FunctionMatchError('elemAt(i, m) |> def ((k, v)) => _set(k, m, func(k, v))', _coconut_match_args, _coconut_match_kwargs)  #1001 (line in Coconut source)
        return _coconut_tail_call_of(_set)(k, m, func(k, v))  #1001 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_1))(elemAt(i, m))  #1001 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateAt)  #997 (line in Coconut source)


@_coconut_tco  #1004 (line in Coconut source)
def deleteAt(i: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1004 (line in Coconut source)
    """
    deleteAt :: Int -> Map k a -> Map k a
    """  #1007 (line in Coconut source)
    return _coconut_tail_call_of(delete)(elemAt(i, m)[0], m)  #1008 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #1004 (line in Coconut source)


@_coconut_tco  #1011 (line in Coconut source)
def deleteFindMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]]):  #1011 (line in Coconut source)
    """
    deleteFindMin :: Map k a -> ((k, a), Map k a)
    """  #1014 (line in Coconut source)
    if m:  #1015 (line in Coconut source)
        return (findMin(m), deleteMin(m))  #1015 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.deleteFindMin: can not return the minimal element of an empty map")  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #1011 (line in Coconut source)


@_coconut_tco  #1018 (line in Coconut source)
def deleteFindMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]]):  #1018 (line in Coconut source)
    """
    deleteFindMax :: Map k a -> ((k, a), Map k a)
    """  #1021 (line in Coconut source)
    if m:  #1022 (line in Coconut source)
        return (findMax(m), deleteMax(m))  #1022 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.deleteFindMax: can not return the maximal element of an empty map")  #1022 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #1018 (line in Coconut source)


@_coconut_tco  #1025 (line in Coconut source)
def updateMinWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1025 (line in Coconut source)
    """
    updateMinWithKey :: (k -> a -> Maybe a) -> Map k a -> Map k a
    """  #1028 (line in Coconut source)
    if m:  #1029 (line in Coconut source)
        return _coconut_tail_call_of(updateAt)(func, 0, m)  #1029 (line in Coconut source)
    return m  #1029 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMinWithKey)  #1025 (line in Coconut source)


@_coconut_tco  #1032 (line in Coconut source)
def updateMaxWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1032 (line in Coconut source)
    """
    updateMaxWithKey :: (k -> a -> Maybe a) -> Map k a -> Map k a
    """  #1035 (line in Coconut source)
    if m:  #1036 (line in Coconut source)
        return _coconut_tail_call_of(updateAt)(func, len(m) - 1, m)  #1036 (line in Coconut source)
    return m  #1036 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMaxWithKey)  #1032 (line in Coconut source)


@_coconut_tco  #1039 (line in Coconut source)
def updateMin(func: _coconut.typing.Callable[[V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1039 (line in Coconut source)
    """
    updateMin :: (a -> Maybe a) -> Map k a -> Map k a
    """  #1042 (line in Coconut source)
    return _coconut_tail_call_of(updateMinWithKey)(lambda _, v: func(v), m)  #1043 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMin)  #1039 (line in Coconut source)


@_coconut_tco  #1046 (line in Coconut source)
def updateMax(func: _coconut.typing.Callable[[V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1046 (line in Coconut source)
    """
    updateMax :: (a -> Maybe a) -> Map k a -> Map k a
    """  #1049 (line in Coconut source)
    return _coconut_tail_call_of(updateMaxWithKey)(lambda _, v: func(v), m)  #1050 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMax)  #1046 (line in Coconut source)


def argSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #1053 (line in Coconut source)
    """
    argSet :: Map k a -> Set (Arg k a)
    """  #1056 (line in Coconut source)
    from prelude.Data.Semigroup import Arg  #1057 (line in Coconut source)
    return frozenset((Arg(k, v) for k, v in m.items()))  #1058 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argSet)  #1053 (line in Coconut source)


__all__ = [  #1061 (line in Coconut source)
    "Map",  #1062 (line in Coconut source)
    "empty",  #1063 (line in Coconut source)
    "singleton",  #1064 (line in Coconut source)
    "fromList",  #1065 (line in Coconut source)
    "fromAscList",  #1066 (line in Coconut source)
    "fromDistinctAscList",  #1067 (line in Coconut source)
    "fromListWith",  #1068 (line in Coconut source)
    "fromListWithKey",  #1069 (line in Coconut source)
    "fromSet",  #1070 (line in Coconut source)
    "insert",  #1071 (line in Coconut source)
    "insertWith",  #1072 (line in Coconut source)
    "insertWithKey",  #1073 (line in Coconut source)
    "delete",  #1074 (line in Coconut source)
    "adjust",  #1075 (line in Coconut source)
    "adjustWithKey",  #1076 (line in Coconut source)
    "update",  #1077 (line in Coconut source)
    "alter",  #1078 (line in Coconut source)
    "alterF",  #1079 (line in Coconut source)
    "insertLookupWithKey",  #1080 (line in Coconut source)
    "updateLookupWithKey",  #1081 (line in Coconut source)
    "mapEither",  #1082 (line in Coconut source)
    "mapEitherWithKey",  #1083 (line in Coconut source)
    "mergeWithKey",  #1084 (line in Coconut source)
    "compose",  #1085 (line in Coconut source)
    "splitAt",  #1086 (line in Coconut source)
    "lookup",  #1087 (line in Coconut source)
    "index",  #1088 (line in Coconut source)
    "findWithDefault",  #1089 (line in Coconut source)
    "member",  #1090 (line in Coconut source)
    "notMember",  #1091 (line in Coconut source)
    "size",  #1092 (line in Coconut source)
    "null",  #1093 (line in Coconut source)
    "lookupLT",  #1094 (line in Coconut source)
    "lookupGT",  #1095 (line in Coconut source)
    "lookupLE",  #1096 (line in Coconut source)
    "lookupGE",  #1097 (line in Coconut source)
    "union",  #1098 (line in Coconut source)
    "unionWith",  #1099 (line in Coconut source)
    "unionWithKey",  #1100 (line in Coconut source)
    "unions",  #1101 (line in Coconut source)
    "unionsWith",  #1102 (line in Coconut source)
    "difference",  #1103 (line in Coconut source)
    "differenceWith",  #1104 (line in Coconut source)
    "intersection",  #1105 (line in Coconut source)
    "intersectionWith",  #1106 (line in Coconut source)
    "withoutKeys",  #1107 (line in Coconut source)
    "restrictKeys",  #1108 (line in Coconut source)
    "disjoint",  #1109 (line in Coconut source)
    "isSubmapOf",  #1110 (line in Coconut source)
    "map",  #1111 (line in Coconut source)
    "mapWithKey",  #1112 (line in Coconut source)
    "mapKeys",  #1113 (line in Coconut source)
    "mapKeysWith",  #1114 (line in Coconut source)
    "traverseWithKey",  #1115 (line in Coconut source)
    "mapAccum",  #1116 (line in Coconut source)
    "mapAccumWithKey",  #1117 (line in Coconut source)
    "mapMaybe",  #1118 (line in Coconut source)
    "mapMaybeWithKey",  #1119 (line in Coconut source)
    "foldr",  #1120 (line in Coconut source)
    "foldl",  #1121 (line in Coconut source)
    "foldrWithKey",  #1122 (line in Coconut source)
    "foldlWithKey",  #1123 (line in Coconut source)
    "foldMapWithKey",  #1124 (line in Coconut source)
    "elems",  #1125 (line in Coconut source)
    "keys",  #1126 (line in Coconut source)
    "keysSet",  #1127 (line in Coconut source)
    "toList",  #1128 (line in Coconut source)
    "assocs",  #1129 (line in Coconut source)
    "toAscList",  #1130 (line in Coconut source)
    "toDescList",  #1131 (line in Coconut source)
    "filter",  #1132 (line in Coconut source)
    "filterWithKey",  #1133 (line in Coconut source)
    "partition",  #1134 (line in Coconut source)
    "partitionWithKey",  #1135 (line in Coconut source)
    "split",  #1136 (line in Coconut source)
    "splitLookup",  #1137 (line in Coconut source)
    "lookupIndex",  #1138 (line in Coconut source)
    "findIndex",  #1139 (line in Coconut source)
    "elemAt",  #1140 (line in Coconut source)
    "take",  #1141 (line in Coconut source)
    "drop",  #1142 (line in Coconut source)
    "lookupMin",  #1143 (line in Coconut source)
    "lookupMax",  #1144 (line in Coconut source)
    "findMin",  #1145 (line in Coconut source)
    "findMax",  #1146 (line in Coconut source)
    "deleteMin",  #1147 (line in Coconut source)
    "deleteMax",  #1148 (line in Coconut source)
    "minViewWithKey",  #1149 (line in Coconut source)
    "maxViewWithKey",  #1150 (line in Coconut source)
    "minView",  #1151 (line in Coconut source)
    "maxView",  #1152 (line in Coconut source)
    "updateWithKey",  #1153 (line in Coconut source)
    "intersectionWithKey",  #1154 (line in Coconut source)
    "mapAccumRWithKey",  #1155 (line in Coconut source)
    "mapKeysMonotonic",  #1156 (line in Coconut source)
    "foldr_",  #1157 (line in Coconut source)
    "foldl_",  #1158 (line in Coconut source)
    "foldrWithKey_",  #1159 (line in Coconut source)
    "foldlWithKey_",  #1160 (line in Coconut source)
    "isSubmapOfBy",  #1161 (line in Coconut source)
    "isProperSubmapOf",  #1162 (line in Coconut source)
    "spanAntitone",  #1163 (line in Coconut source)
    "takeWhileAntitone",  #1164 (line in Coconut source)
    "dropWhileAntitone",  #1165 (line in Coconut source)
    "splitRoot",  #1166 (line in Coconut source)
    "updateAt",  #1167 (line in Coconut source)
    "deleteAt",  #1168 (line in Coconut source)
    "deleteFindMin",  #1169 (line in Coconut source)
    "deleteFindMax",  #1170 (line in Coconut source)
    "updateMinWithKey",  #1171 (line in Coconut source)
    "updateMaxWithKey",  #1172 (line in Coconut source)
    "updateMin",  #1173 (line in Coconut source)
    "updateMax",  #1174 (line in Coconut source)
    "argSet",  #1175 (line in Coconut source)
    "fromDescList",  #1176 (line in Coconut source)
    "fromDistinctDescList",  #1177 (line in Coconut source)
    "fromAscListWith",  #1178 (line in Coconut source)
    "fromDescListWith",  #1179 (line in Coconut source)
    "fromAscListWithKey",  #1180 (line in Coconut source)
    "fromDescListWithKey",  #1181 (line in Coconut source)
    "fromListUpsert",  #1182 (line in Coconut source)
    "fromAscListUpsert",  #1183 (line in Coconut source)
    "fromDescListUpsert",  #1184 (line in Coconut source)
    "fromSetMaybe",  #1185 (line in Coconut source)
    "fromSetA",  #1186 (line in Coconut source)
    "fromSetMaybeA",  #1187 (line in Coconut source)
    "fromArgSet",  #1188 (line in Coconut source)
    "upsert",  #1189 (line in Coconut source)
    "pop",  #1190 (line in Coconut source)
    "differenceWithKey",  #1191 (line in Coconut source)
    "symmetricDifference",  #1192 (line in Coconut source)
    "traverseMaybeWithKey",  #1193 (line in Coconut source)
    "filterKeys",  #1194 (line in Coconut source)
    "mapAssocsMonotonic",  #1195 (line in Coconut source)
    "isProperSubmapOfBy",  #1196 (line in Coconut source)
    "compareSize",  #1197 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f"]  #1198 (line in Coconut source)
