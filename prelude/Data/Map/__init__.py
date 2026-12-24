#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfe76a0b3

# Compiled with Coconut version 3.4.0-post_dev38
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
from prelude.base.classes import mempty  #27 (line in Coconut source)
from prelude.base.classes import mappend  #27 (line in Coconut source)
from prelude.base.classes import pure  #27 (line in Coconut source)
from prelude.base.classes import liftA2  #27 (line in Coconut source)
from prelude.base.classes import fmap  #27 (line in Coconut source)
from prelude.base.foldable import traverse  #28 (line in Coconut source)
from prelude.base.indexing import index  #29 (line in Coconut source)
from prelude.base.indexing import atMaybe  #29 (line in Coconut source)


_coconut_op_U21 = index  # NOQA (re-exported)  #34 (line in Coconut source)
_coconut_op_U21_U3f = atMaybe  # NOQA (re-exported)  #35 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #38 (line in Coconut source)
if TYPE_CHECKING:  #38 (line in Coconut source)
    Map = _coconut.TypeAliasType("Map", 'T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]', type_params=(_coconut_typevar_K_0, _coconut_typevar_V_0,))  # type: _coconut.typing.TypeAlias  #38 (line in Coconut source)
else:  #38 (line in Coconut source)
    Map = _coconut_type_alias('Map', 'T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]', _coconut.globals(), None, None, (_coconut_typevar_K_0, _coconut_typevar_V_0,))  #38 (line in Coconut source)


V = T.TypeVar("V")  #40 (line in Coconut source)
W = T.TypeVar("W")  #41 (line in Coconut source)


def _sorted_dict(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #44 (line in Coconut source)
    """A frozendict of items (later items win) in ascending key order."""  #45 (line in Coconut source)
    _coconut_where_d_0 = dict(items)  #47 (line in Coconut source)


    return _coconut_frozendict({k: _coconut_where_d_0[k] for k in sorted(_coconut_where_d_0)})  #46 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_dict)  #44 (line in Coconut source)


def _keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #50 (line in Coconut source)
    return sorted(m)  #50 (line in Coconut source)


# Construction:

#: empty :: Map k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys)  #50 (line in Coconut source)


empty: T.Mapping[T.Any, T.Any] = _coconut_frozendict()  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)


def singleton(k: T.Any, v: V) -> T.Mapping[T.Any, V]:  #59 (line in Coconut source)
    """
    singleton :: k -> a -> Map k a
    """  #62 (line in Coconut source)
    return _coconut_frozendict({k: v})  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #66 (line in Coconut source)
    """
    fromList :: Ord k => [(k, a)] -> Map k a
    -- later values win for duplicate keys
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(items)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #66 (line in Coconut source)


fromAscList = fromList  #74 (line in Coconut source)
fromDistinctAscList = fromList  #75 (line in Coconut source)
fromDescList = fromList  #76 (line in Coconut source)
fromDistinctDescList = fromList  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def fromListWith(func: _coconut.typing.Callable[[V, V], V], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #80 (line in Coconut source)
    """
    fromListWith :: Ord k => (a -> a -> a) -> [(k, a)] -> Map k a
    -- func(new, old) combines duplicate keys
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of((_sorted_dict))(  #85 (line in Coconut source)
        ((collectby)(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1)), reduce_func=lambda old, new: func(new, old)))  #87 (line in Coconut source)
        .items())  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWith)  #80 (line in Coconut source)


@_coconut_tco  #93 (line in Coconut source)
def fromListWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #93 (line in Coconut source)
    """
    fromListWithKey :: Ord k => (k -> a -> a -> a) -> [(k, a)] -> Map k a
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(  #97 (line in Coconut source)
        ((k, reduce(lambda old, new: func(k, new, old), vs))  #98 (line in Coconut source)
        for k, vs in collectby(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1))).items()))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWithKey)  #93 (line in Coconut source)


fromAscListWith = fromListWith  #103 (line in Coconut source)
fromDescListWith = fromListWith  #104 (line in Coconut source)
fromAscListWithKey = fromListWithKey  #105 (line in Coconut source)
fromDescListWithKey = fromListWithKey  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def fromListUpsert(func: _coconut.typing.Callable[[W, Maybe[V]], V], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, W])]) -> T.Mapping[T.Any, V]:  #109 (line in Coconut source)
    """
    fromListUpsert :: Ord k => (a -> Maybe b -> b) -> [(k, a)] -> Map k b
    -- upserts func$(x) at k for each (k, x), e.g. (_, n) => maybe(1, (.+1), n)
    --  counts the keys
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((  #115 (line in Coconut source)
            k,  #117 (line in Coconut source)
            T.cast(  #118 (line in Coconut source)
                Just, reduce(lambda old, x: Just(func(x, old)), xs, T.cast(T.Any, nothing))  #119 (line in Coconut source)
            ).x)  #120 (line in Coconut source)
        for k, xs in collectby(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1))).items()))  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListUpsert)  #109 (line in Coconut source)


fromAscListUpsert = fromListUpsert  #126 (line in Coconut source)
fromDescListUpsert = fromListUpsert  #127 (line in Coconut source)


def fromSet(func: _coconut.typing.Callable[[T.Any], V], keys: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, V]:  #130 (line in Coconut source)
    """
    fromSet :: (k -> a) -> Set k -> Map k a
    """  #133 (line in Coconut source)
    return _coconut_frozendict({k: func(k) for k in sorted(keys)})  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #130 (line in Coconut source)


def fromSetMaybe(func: _coconut.typing.Callable[[T.Any], Maybe[V]], keys: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, V]:  #137 (line in Coconut source)
    """
    fromSetMaybe :: (k -> Maybe a) -> Set k -> Map k a
    -- leaves out the keys func gives Nothing for
    """  #141 (line in Coconut source)
    return _coconut_frozendict({k: mv.x for k in sorted(keys) for mv in (func(k),) if (isinstance)(mv, Just)})  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetMaybe)  #137 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def fromSetA(func: _coconut.typing.Callable[[T.Any], T.Any], keys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #145 (line in Coconut source)
    """
    fromSetA :: Applicative f => (k -> f a) -> Set k -> f (Map k a)
    -- in ascending order of the keys
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(frozendict, traverse(lambda k: fmap(lambda v: (k, v), func(k)), sorted(keys)))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetA)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _justs(m: T.Mapping[T.Any, Maybe[V]]) -> T.Mapping[T.Any, V]:  #153 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)((lambda x: x), m)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_justs)  #153 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def fromSetMaybeA(func: _coconut.typing.Callable[[T.Any], T.Any], keys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #156 (line in Coconut source)
    """
    fromSetMaybeA :: Applicative f => (k -> f (Maybe a)) -> Set k -> f (Map k a)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_justs, fromSetA(func, keys))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetMaybeA)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def fromArgSet(args: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, T.Any]:  #163 (line in Coconut source)
    """
    fromArgSet :: Set (Arg k a) -> Map k a
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((arg.arg, arg.value) for arg in args))  #167 (line in Coconut source)


# Insertion and deletion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArgSet)  #163 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def insert(k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #173 (line in Coconut source)
    """
    insert :: Ord k => k -> a -> Map k a -> Map k a
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: m.items(), lambda: [(k, v),]))))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def insertWith(  #180 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #181 (line in Coconut source)
    k: T.Any,  #182 (line in Coconut source)
    v: V,  #183 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #184 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #185 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> k -> a -> Map k a -> Map k a
    -- inserts func(v, old) if k is already present
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(v, m[k]) if k in m else v, m)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #180 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def insertWithKey(  #193 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #194 (line in Coconut source)
    k: T.Any,  #195 (line in Coconut source)
    v: V,  #196 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #197 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #198 (line in Coconut source)
    """
    insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> Map k a
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(k, v, m[k]) if k in m else v, m)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #193 (line in Coconut source)


def delete(k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #205 (line in Coconut source)
    """
    delete :: Ord k => k -> Map k a -> Map k a
    """  #208 (line in Coconut source)
    return _coconut_frozendict({key: v for key, v in m.items() if key != k})  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #205 (line in Coconut source)


def adjust(func: _coconut.typing.Callable[[V], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #212 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> k -> Map k a -> Map k a
    """  #215 (line in Coconut source)
    return _coconut_frozendict({key: func(v) if key == k else v for key, v in m.items()})  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #212 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def adjustWithKey(  #219 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], V],  #220 (line in Coconut source)
    k: T.Any,  #221 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #222 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #223 (line in Coconut source)
    """
    adjustWithKey :: Ord k => (k -> a -> a) -> k -> Map k a -> Map k a
    """  #226 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(_coconut_partial(func, k), k, m)  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #219 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def update(  #230 (line in Coconut source)
    func: _coconut.typing.Callable[[V], Maybe[V]],  #231 (line in Coconut source)
    k: T.Any,  #232 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #233 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #234 (line in Coconut source)
    """
    update :: Ord k => (a -> Maybe a) -> k -> Map k a -> Map k a
    -- deletes k if func returns Nothing
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(alter)(lambda mv: func(mv.x) if (isinstance)(mv, Just) else nothing, k, m)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #230 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def alter(  #242 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[V]], Maybe[V]],  #243 (line in Coconut source)
    k: T.Any,  #244 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #245 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #246 (line in Coconut source)
    """
    alter :: Ord k => (Maybe a -> Maybe a) -> k -> Map k a -> Map k a
    -- func gets Just(the current value) or Nothing, and returns the new
    --  value or Nothing to delete k
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_set)(k, m, func(lookup(k, m)))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #242 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def upsert(  #255 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[V]], V],  #256 (line in Coconut source)
    k: T.Any,  #257 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #258 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #259 (line in Coconut source)
    """
    upsert :: Ord k => (Maybe a -> a) -> k -> Map k a -> Map k a
    -- sets k to func(Just(its current value)), or to func(Nothing)
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(lookup(k, m)), m)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #255 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def pop(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #267 (line in Coconut source)
    """
    pop :: Ord k => k -> Map k a -> Maybe (a, Map k a)
    -- k's value and the map without it, if k is present
    """  #271 (line in Coconut source)
    if k in m:  #272 (line in Coconut source)
        return _coconut_tail_call_of(Just)((m[k], delete(k, m)))  #272 (line in Coconut source)
    return nothing  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #267 (line in Coconut source)


if TYPE_CHECKING:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    def _set(k: T.Any, m: T.Mapping[T.Any, V], mv: Maybe[V]) -> T.Mapping[T.Any, V]:  #275 (line in Coconut source)
        """Sets k to the value in mv, or deletes k if mv is Nothing."""  #275 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #275 (line in Coconut source)
            if _coconut.isinstance(mv, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(mv, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #275 (line in Coconut source)
                pass  #275 (line in Coconut source)
            else:  #275 (line in Coconut source)
                _coconut.match_must_be_total(mv)  #275 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        if _coconut.isinstance(mv, Just):  #278 (line in Coconut source)
            v = _coconut.fields_of(Just)(mv)[0]  #278 (line in Coconut source)
            return insert(k, v, m)  #278 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #279 (line in Coconut source)
        if _coconut.is_instance(mv, _coconut_case_instance_0):  #279 (line in Coconut source)
            return delete(k, m)  #279 (line in Coconut source)


        raise _coconut.NotImplementedError  #275 (line in Coconut source)
else:  #275 (line in Coconut source)
    @_coconut_tco  #275 (line in Coconut source)
    @_coconut_match_params('3 k, m, mv', {"k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "mv": 'Maybe[V]', "return": 'T.Mapping[T.Any, V]'})  #276 (line in Coconut source)
    def _set(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)
        """Sets k to the value in mv, or deletes k if mv is Nothing."""  #275 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        if not _coconut_match_check_0:  #278 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #278 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just):  #278 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[0]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_match_check_0:  #278 (line in Coconut source)
                k = _coconut_match_set_name_k  #278 (line in Coconut source)
                m = _coconut_match_set_name_m  #278 (line in Coconut source)
                v = _coconut_match_set_name_v  #278 (line in Coconut source)

                return _coconut_tail_call_of(insert)(k, v, m)  #278 (line in Coconut source)

        if not _coconut_match_check_0:  #279 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #279 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #279 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #279 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #279 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing):  #279 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #279 (line in Coconut source)
                        if not _coconut_match_kwargs:  #279 (line in Coconut source)
                            _coconut_match_check_0 = True  #279 (line in Coconut source)
            if _coconut_match_check_0:  #279 (line in Coconut source)
                k = _coconut_match_set_name_k  #279 (line in Coconut source)
                m = _coconut_match_set_name_m  #279 (line in Coconut source)

                return _coconut_tail_call_of(delete)(k, m)  #279 (line in Coconut source)



        if _coconut_match_check_0 is False:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set:', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)




@_coconut_tco  #282 (line in Coconut source)
def alterF(func: _coconut.typing.Callable[[Maybe[V]], T.Any], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #282 (line in Coconut source)
    """
    alterF :: (Ord k, Functor f) => (Maybe a -> f (Maybe a)) -> k -> Map k a -> f (Map k a)
    -- alter with an effect (any Functor), e.g. alterF(mv => [nothing, Just(1)], k, m)
    --  gives the map without k and the map with k set to 1
    """  #287 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_set, k, m), func(lookup(k, m)))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF)  #282 (line in Coconut source)


def insertLookupWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #291 (line in Coconut source)
    """
    insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> (Maybe a, Map k a)
    -- insertWithKey, also returning the old value
    """  #295 (line in Coconut source)
    return (lookup(k, m), insertWithKey(func, k, v, m))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLookupWithKey)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def updateLookupWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #299 (line in Coconut source)
    """
    updateLookupWithKey :: Ord k => (k -> a -> Maybe a) -> k -> Map k a -> (Maybe a, Map k a)
    -- updateWithKey, also returning the new value if k was updated, or the
    --  old value if it was deleted
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(func, k, m, lookup(k, m))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateLookupWithKey)  #299 (line in Coconut source)


if TYPE_CHECKING:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    def _updated(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V], old: Maybe[V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #308 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #308 (line in Coconut source)
            if _coconut.isinstance(old, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(old, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #308 (line in Coconut source)
                pass  #308 (line in Coconut source)
            else:  #308 (line in Coconut source)
                _coconut.match_must_be_total(old)  #308 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #310 (line in Coconut source)
            v = _coconut.fields_of(Just)(old)[0]  #310 (line in Coconut source)
            return _after_update(k, m, v, func(k, v))  #310 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #311 (line in Coconut source)
        if _coconut.is_instance(old, _coconut_case_instance_1):  #311 (line in Coconut source)
            return (nothing, m)  #311 (line in Coconut source)


        raise _coconut.NotImplementedError  #308 (line in Coconut source)
else:  #308 (line in Coconut source)
    @_coconut_tco  #308 (line in Coconut source)
    @_coconut_match_params('4 func, k, m, old', {"func": '_coconut.typing.Callable[[T.Any, V], Maybe[V]]', "k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "old": 'Maybe[V]', "return": '(_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]])'})  #309 (line in Coconut source)
    def _updated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #308 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #308 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #308 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #308 (line in Coconut source)
        if not _coconut_match_check_1:  #310 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("func" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #310 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #310 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[1]  #310 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[2]  #310 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just):  #310 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #310 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_5[0]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_1 = True  #310 (line in Coconut source)
            if _coconut_match_check_1:  #310 (line in Coconut source)
                func = _coconut_match_set_name_func  #310 (line in Coconut source)
                k = _coconut_match_set_name_k  #310 (line in Coconut source)
                m = _coconut_match_set_name_m  #310 (line in Coconut source)
                v = _coconut_match_set_name_v  #310 (line in Coconut source)

                return _coconut_tail_call_of(_after_update)(k, m, v, func(k, v))  #310 (line in Coconut source)

        if not _coconut_match_check_1:  #311 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[2]  #311 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing):  #311 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #311 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_1 = True  #311 (line in Coconut source)
            if _coconut_match_check_1:  #311 (line in Coconut source)
                m = _coconut_match_set_name_m  #311 (line in Coconut source)

                return (nothing, m)  #311 (line in Coconut source)



        if _coconut_match_check_1 is False:  #308 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _updated:', _coconut_match_args, _coconut_match_kwargs)  #308 (line in Coconut source)




if TYPE_CHECKING:  #314 (line in Coconut source)
    def _after_update(k: T.Any, m: T.Mapping[T.Any, V], old: V, new: Maybe[V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #314 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #314 (line in Coconut source)
            if _coconut.isinstance(new, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(new, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #314 (line in Coconut source)
                pass  #314 (line in Coconut source)
            else:  #314 (line in Coconut source)
                _coconut.match_must_be_total(new)  #314 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
        if _coconut.isinstance(new, Just):  #316 (line in Coconut source)
            v = _coconut.fields_of(Just)(new)[0]  #316 (line in Coconut source)
            _coconut_case_new_0 = new  #316 (line in Coconut source)
            return (_coconut_case_new_0, insert(k, v, m))  #316 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #317 (line in Coconut source)
        if _coconut.is_instance(new, _coconut_case_instance_2):  #317 (line in Coconut source)
            return (Just(old), delete(k, m))  #317 (line in Coconut source)


# Query:


        raise _coconut.NotImplementedError  #314 (line in Coconut source)
else:  #314 (line in Coconut source)
    @_coconut_match_params('0 k, m, old, new', {"k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "old": 'V', "new": 'Maybe[V]', "return": '(_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]])'})  #314 (line in Coconut source)
    def _after_update(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #314 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #314 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #314 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #314 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #314 (line in Coconut source)
        if not _coconut_match_check_2:  #316 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #316 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("new" in _coconut_match_kwargs)):  #316 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #316 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("new")  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just):  #316 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_8  #316 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #316 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_9[0]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_2 = True  #316 (line in Coconut source)
            if _coconut_match_check_2:  #316 (line in Coconut source)
                k = _coconut_match_set_name_k  #316 (line in Coconut source)
                m = _coconut_match_set_name_m  #316 (line in Coconut source)
                new = _coconut_match_set_name_new  #316 (line in Coconut source)
                v = _coconut_match_set_name_v  #316 (line in Coconut source)

                return (new, insert(k, v, m))  #316 (line in Coconut source)

        if not _coconut_match_check_2:  #317 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #317 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #317 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #317 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #317 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[2]  #317 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3]  #317 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing):  #317 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #317 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #317 (line in Coconut source)
                        if not _coconut_match_kwargs:  #317 (line in Coconut source)
                            _coconut_match_check_2 = True  #317 (line in Coconut source)
            if _coconut_match_check_2:  #317 (line in Coconut source)
                k = _coconut_match_set_name_k  #317 (line in Coconut source)
                m = _coconut_match_set_name_m  #317 (line in Coconut source)
                old = _coconut_match_set_name_old  #317 (line in Coconut source)

                return (Just(old), delete(k, m))  #317 (line in Coconut source)






        if _coconut_match_check_2 is False:  #314 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_update:', _coconut_match_args, _coconut_match_kwargs)  #314 (line in Coconut source)




@_coconut_tco  #323 (line in Coconut source)
def lookup(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[V]:  #323 (line in Coconut source)
    """
    lookup :: Ord k => k -> Map k a -> Maybe a
    """  #326 (line in Coconut source)
    if k in m:  #327 (line in Coconut source)
        return _coconut_tail_call_of(Just)(m[k])  #327 (line in Coconut source)
    return nothing  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def findWithDefault(default: V, k: T.Any, m: T.Mapping[T.Any, V]) -> V:  #330 (line in Coconut source)
    """
    findWithDefault :: Ord k => a -> k -> Map k a -> a
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(m.get)(k, default)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithDefault)  #330 (line in Coconut source)


def member(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #337 (line in Coconut source)
    """
    member :: Ord k => k -> Map k a -> Bool
    """  #340 (line in Coconut source)
    return k in m  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #337 (line in Coconut source)


def notMember(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #344 (line in Coconut source)
    """
    notMember :: Ord k => k -> Map k a -> Bool
    """  #347 (line in Coconut source)
    return k not in m  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #344 (line in Coconut source)


def size(m: T.Mapping[T.Any, V]) -> int:  #351 (line in Coconut source)
    """
    size :: Map k a -> Int
    """  #354 (line in Coconut source)
    return len(m)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #351 (line in Coconut source)


def null(m: T.Mapping[T.Any, V]) -> bool:  #358 (line in Coconut source)
    """
    null :: Map k a -> Bool
    """  #361 (line in Coconut source)
    return not m  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #358 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def _lookup_by(m: T.Mapping[T.Any, V], keys: T.List[T.Any]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #365 (line in Coconut source)
    if keys:  #366 (line in Coconut source)
        return _coconut_tail_call_of(Just)((keys[0], m[keys[0]]))  #366 (line in Coconut source)
    return nothing  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_by)  #365 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def lookupLT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #369 (line in Coconut source)
    """
    lookupLT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the largest key smaller than k
    """  #373 (line in Coconut source)
    _coconut_where_ks_0 = _keys(m)  #375 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_0[:_bisect.bisect_left(_coconut_where_ks_0, k)][-1:])  #374 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLT)  #369 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def lookupGT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #378 (line in Coconut source)
    """
    lookupGT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the smallest key larger than k
    """  #382 (line in Coconut source)
    _coconut_where_ks_1 = _keys(m)  #384 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_1[_bisect.bisect_right(_coconut_where_ks_1, k):][:1])  #383 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGT)  #378 (line in Coconut source)


@_coconut_tco  #387 (line in Coconut source)
def lookupLE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #387 (line in Coconut source)
    """
    lookupLE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #390 (line in Coconut source)
    _coconut_where_ks_2 = _keys(m)  #392 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_2[:_bisect.bisect_right(_coconut_where_ks_2, k)][-1:])  #391 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLE)  #387 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def lookupGE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #395 (line in Coconut source)
    """
    lookupGE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #398 (line in Coconut source)
    _coconut_where_ks_3 = _keys(m)  #400 (line in Coconut source)


# Combination:


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_3[_bisect.bisect_left(_coconut_where_ks_3, k):][:1])  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGE)  #395 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def union(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #406 (line in Coconut source)
    """
    union :: Ord k => Map k a -> Map k a -> Map k a
    -- left-biased
    """  #410 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: m2.items(), lambda: m1.items()))))  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #406 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def unionWith(  #414 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #415 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #416 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #417 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #418 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #421 (line in Coconut source)
    return _coconut_tail_call_of(unionWithKey)(lambda _, x, y: func(x, y), m1, m2)  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #414 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def unionWithKey(  #425 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #426 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #427 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #428 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #429 (line in Coconut source)
    """
    unionWithKey :: Ord k => (k -> a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((  #433 (line in Coconut source)
            k,  #435 (line in Coconut source)
            func(k, m1[k], m2[k]) if k in m1 and k in m2 else m1[k] if k in m1 else m2[  #436 (line in Coconut source)
                k])  #437 (line in Coconut source)
        for k in set(m1) | set(m2)))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #425 (line in Coconut source)


@_coconut_tco  #444 (line in Coconut source)
def unions(ms: _coconut.typing.Iterable[T.Mapping[T.Any, V]]) -> T.Mapping[T.Any, V]:  #444 (line in Coconut source)
    """
    unions :: (Foldable f, Ord k) => f (Map k a) -> Map k a
    """  #447 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))(  #448 (line in Coconut source)
        (reduce)(union, ms, T.cast(T.Mapping[T.Any, V], empty)))  #450 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #444 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def unionsWith(func: _coconut.typing.Callable[[V, V], V], ms: _coconut.typing.Iterable[T.Mapping[T.Any, V]]) -> T.Mapping[T.Any, V]:  #455 (line in Coconut source)
    """
    unionsWith :: (Foldable f, Ord k) => (a -> a -> a) -> f (Map k a) -> Map k a
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))(  #459 (line in Coconut source)
        (reduce)(_coconut_partial(unionWith, func), ms, T.cast(T.Mapping[T.Any, V], empty)))  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #455 (line in Coconut source)


def difference(  #466 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #467 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #468 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #469 (line in Coconut source)
    """
    difference :: Ord k => Map k a -> Map k b -> Map k a
    (\\\\) = difference
    """  #473 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m1.items() if k not in m2})  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #466 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def differenceWith(  #477 (line in Coconut source)
    func: _coconut.typing.Callable[[V, W], Maybe[V]],  #478 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #479 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #480 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #481 (line in Coconut source)
    """
    differenceWith :: Ord k => (a -> b -> Maybe a) -> Map k a -> Map k b -> Map k a
    """  #484 (line in Coconut source)
    return _coconut_tail_call_of(differenceWithKey)(lambda _, v, w: func(v, w), m1, m2)  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWith)  #477 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def differenceWithKey(  #488 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, W], Maybe[V]],  #489 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #490 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #491 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #492 (line in Coconut source)
    """
    differenceWithKey :: Ord k => (k -> a -> b -> Maybe a) -> Map k a -> Map k b -> Map k a
    -- the keys in both maps get the value func gives, or are dropped
    """  #496 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybeWithKey)(lambda k, v: func(k, v, m2[k]) if k in m2 else Just(v), m1)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWithKey)  #488 (line in Coconut source)


@_coconut_tco  #500 (line in Coconut source)
def symmetricDifference(  #500 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #501 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #502 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #503 (line in Coconut source)
    """
    symmetricDifference :: Ord k => Map k a -> Map k a -> Map k a
    -- the entries whose keys are in exactly one of the maps
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(union)(difference(m1, m2), difference(m2, m1))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricDifference)  #500 (line in Coconut source)


def intersection(  #511 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #512 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #513 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #514 (line in Coconut source)
    """
    intersection :: Ord k => Map k a -> Map k b -> Map k a
    """  #517 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m1.items() if k in m2})  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #511 (line in Coconut source)


def intersectionWith(  #521 (line in Coconut source)
    func: _coconut.typing.Callable[[V, W], T.Any],  #522 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #523 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #524 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #525 (line in Coconut source)
    """
    intersectionWith :: Ord k => (a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #528 (line in Coconut source)
    return _coconut_frozendict({k: func(v, m2[k]) for k, v in m1.items() if k in m2})  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #521 (line in Coconut source)


def withoutKeys(  #532 (line in Coconut source)
    m: T.Mapping[T.Any, V],  #533 (line in Coconut source)
    keys: T.Container[T.Any]  #534 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #535 (line in Coconut source)
    """
    withoutKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #538 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if k not in keys})  #539 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutKeys)  #532 (line in Coconut source)


def restrictKeys(  #542 (line in Coconut source)
    m: T.Mapping[T.Any, V],  #543 (line in Coconut source)
    keys: T.Container[T.Any]  #544 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #545 (line in Coconut source)
    """
    restrictKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #548 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if k in keys})  #549 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrictKeys)  #542 (line in Coconut source)


def disjoint(m1: T.Mapping[T.Any, T.Any], m2: T.Mapping[T.Any, T.Any]) -> bool:  #552 (line in Coconut source)
    """
    disjoint :: Ord k => Map k a -> Map k b -> Bool
    """  #555 (line in Coconut source)
    return not any((k in m2 for k in m1))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #552 (line in Coconut source)


def isSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #559 (line in Coconut source)
    """
    isSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #562 (line in Coconut source)
    return all((k in m2 and m2[k] == v for k, v in m1.items()))  #563 (line in Coconut source)


# Traversal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOf)  #559 (line in Coconut source)


def map(func: _coconut.typing.Callable[[V], W], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #569 (line in Coconut source)
    """
    map :: (a -> b) -> Map k a -> Map k b
    """  #572 (line in Coconut source)
    return _coconut_frozendict({k: func(v) for k, v in m.items()})  #573 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #569 (line in Coconut source)


def mapWithKey(func: _coconut.typing.Callable[[T.Any, V], W], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #576 (line in Coconut source)
    """
    mapWithKey :: (k -> a -> b) -> Map k a -> Map k b
    """  #579 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v) for k, v in m.items()})  #580 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #576 (line in Coconut source)


@_coconut_tco  #583 (line in Coconut source)
def mapKeys(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #583 (line in Coconut source)
    """
    mapKeys :: Ord k2 => (k1 -> k2) -> Map k1 a -> Map k2 a
    -- if func maps two keys to the same key, the greater original key wins
    """  #587 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((func(k), m[k]) for k in _keys(m)))  #588 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeys)  #583 (line in Coconut source)


@_coconut_tco  #591 (line in Coconut source)
def mapKeysWith(  #591 (line in Coconut source)
    combine: _coconut.typing.Callable[[V, V], V],  #592 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #593 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #594 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #595 (line in Coconut source)
    """
    mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> Map k1 a -> Map k2 a
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of(fromListWith)(combine, [(func(k), m[k]) for k in _keys(m)])  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysWith)  #591 (line in Coconut source)


@_coconut_tco  #602 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #602 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> Map k a -> t (Map k b)
    """  #605 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0:  #606 (line in Coconut source)
        lambda acc, k: liftA2(_coconut_partial(_with_key, k), acc, func(k, m[k])), 2:  #607 (line in Coconut source)
        pure(_coconut_frozendict())}, 3, ())))(  #609 (line in Coconut source)
        _keys(m))  #606 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #602 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def traverseMaybeWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #613 (line in Coconut source)
    """
    traverseMaybeWithKey :: Applicative f => (k -> a -> f (Maybe b)) -> Map k a -> f (Map k b)
    """  #616 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_justs, traverseWithKey(func, m))  #617 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMaybeWithKey)  #613 (line in Coconut source)


def _with_key(k: T.Any, d: T.Any, v: T.Any) -> T.Mapping[T.Any, T.Any]:  #620 (line in Coconut source)
    return d | {k: v}  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #620 (line in Coconut source)


@_coconut_tco  #623 (line in Coconut source)
def mapAccum(func: _coconut.typing.Callable[[T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #623 (line in Coconut source)
    """
    mapAccum :: (a -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #626 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumWithKey)(lambda a, _, v: func(a, v), acc, m)  #627 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #623 (line in Coconut source)


@_coconut_tco  #630 (line in Coconut source)
def mapAccumWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #630 (line in Coconut source)
    """
    mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #633 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, _coconut_frozendict())}, 3, ())))(_keys(m))  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWithKey)  #630 (line in Coconut source)


def _accum_step(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], m: T.Mapping[T.Any, V], state: (_coconut.typing.Tuple[T.Any, T.Any]), k: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #637 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_d_1 = state  #639 (line in Coconut source)
    _coconut_where_new_a_0, _coconut_where_w_0 = func(_coconut_where_a_0, k, m[k])  #640 (line in Coconut source)


    return (_coconut_where_new_a_0, _coconut_where_d_1 | {k: _coconut_where_w_0})  #638 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accum_step)  #637 (line in Coconut source)


@_coconut_tco  #643 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[V], Maybe[W]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #643 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Map k a -> Map k b
    """  #646 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybeWithKey)(lambda _, v: func(v), m)  #647 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #643 (line in Coconut source)


def mapMaybeWithKey(  #650 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[W]],  #651 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #652 (line in Coconut source)
    ) -> T.Mapping[T.Any, W]:  #653 (line in Coconut source)
    """
    mapMaybeWithKey :: (k -> a -> Maybe b) -> Map k a -> Map k b
    """  #656 (line in Coconut source)
    return _coconut_frozendict({k: mw.x for k, v in m.items() for mw in (func(k, v),) if (isinstance)(mw, Just)})  #657 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeWithKey)  #650 (line in Coconut source)


@_coconut_tco  #660 (line in Coconut source)
def mapEither(func: _coconut.typing.Callable[[V], Either], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, T.Any], T.Mapping[T.Any, T.Any]]):  #660 (line in Coconut source)
    """
    mapEither :: (a -> Either b c) -> Map k a -> (Map k b, Map k c)
    """  #663 (line in Coconut source)
    return _coconut_tail_call_of(mapEitherWithKey)(lambda _, v: func(v), m)  #664 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #660 (line in Coconut source)


def mapEitherWithKey(func: _coconut.typing.Callable[[T.Any, V], Either], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, T.Any], T.Mapping[T.Any, T.Any]]):  #667 (line in Coconut source)
    """
    mapEitherWithKey :: (k -> a -> Either b c) -> Map k a -> (Map k b, Map k c)
    """  #670 (line in Coconut source)
    _coconut_where_results_0 = [(k, func(k, v)) for k, v in m.items()]  #675 (line in Coconut source)


    return (  #671 (line in Coconut source)
        _coconut_frozendict({k: e.x for k, e in _coconut_where_results_0 if (isinstance)(e, Left)}),  #672 (line in Coconut source)
        _coconut_frozendict({k: e.x for k, e in _coconut_where_results_0 if (isinstance)(e, Right)}))  #673 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEitherWithKey)  #667 (line in Coconut source)


@_coconut_tco  #678 (line in Coconut source)
def mergeWithKey(  #678 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any, T.Any], Maybe],  #679 (line in Coconut source)
    only1: _coconut.typing.Callable[[T.Mapping[T.Any, T.Any]], T.Mapping[T.Any, T.Any]],  #680 (line in Coconut source)
    only2: _coconut.typing.Callable[[T.Mapping[T.Any, T.Any]], T.Mapping[T.Any, T.Any]],  #681 (line in Coconut source)
    m1: T.Mapping[T.Any, T.Any],  #682 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #683 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #684 (line in Coconut source)
    """
    mergeWithKey :: Ord k => (k -> a -> b -> Maybe c) -> (Map k a -> Map k c) -> (Map k b -> Map k c) -> Map k a -> Map k b -> Map k c
    -- combines the keys in both maps with combine (dropping those it gives
    --  Nothing for), and the keys in only one with only1 or only2
    """  #689 (line in Coconut source)
    return _coconut_tail_call_of(unions)([  #690 (line in Coconut source)
        mapMaybeWithKey(lambda k, v: combine(k, v, m2[k]), intersection(m1, m2)),  #691 (line in Coconut source)
        only1(difference(m1, m2)),  #692 (line in Coconut source)
        only2(difference(m2, m1))])  #693 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeWithKey)  #678 (line in Coconut source)


@_coconut_tco  #697 (line in Coconut source)
def compose(  #697 (line in Coconut source)
    bc: T.Mapping[T.Any, V],  #698 (line in Coconut source)
    ab: T.Mapping[T.Any, T.Any]  #699 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #700 (line in Coconut source)
    """
    compose :: Ord b => Map b c -> Map a b -> Map a c
    -- the map that looks a key up in ab, then the result in bc
    """  #704 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(_coconut_complex_partial(lookup, {1: bc}, 2, ()), ab)  #705 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #697 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[V, T.Any], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #711 (line in Coconut source)
    """
    foldr :: (a -> b -> b) -> b -> Map k a -> b
    """  #714 (line in Coconut source)
    return (reduce)(lambda acc, k: func(m[k], acc), reversed(_keys(m)), z)  #715 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #711 (line in Coconut source)


def foldl(func: _coconut.typing.Callable[[T.Any, V], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #718 (line in Coconut source)
    """
    foldl :: (a -> b -> a) -> a -> Map k b -> a
    """  #721 (line in Coconut source)
    return (reduce)(lambda acc, k: func(acc, m[k]), _keys(m), z)  #722 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #718 (line in Coconut source)


def foldrWithKey(  #725 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, T.Any], T.Any],  #726 (line in Coconut source)
    z: T.Any,  #727 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #728 (line in Coconut source)
    ) -> T.Any:  #729 (line in Coconut source)
    """
    foldrWithKey :: (k -> a -> b -> b) -> b -> Map k a -> b
    """  #732 (line in Coconut source)
    return (reduce)(lambda acc, k: func(k, m[k], acc), reversed(_keys(m)), z)  #733 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithKey)  #725 (line in Coconut source)


def foldlWithKey(  #736 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, V], T.Any],  #737 (line in Coconut source)
    z: T.Any,  #738 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #739 (line in Coconut source)
    ) -> T.Any:  #740 (line in Coconut source)
    """
    foldlWithKey :: (a -> k -> b -> a) -> a -> Map k b -> a
    """  #743 (line in Coconut source)
    return (reduce)(lambda acc, k: func(acc, k, m[k]), _keys(m), z)  #744 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKey)  #736 (line in Coconut source)


@_coconut_tco  #747 (line in Coconut source)
def foldMapWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #747 (line in Coconut source)
    """
    foldMapWithKey :: Monoid m => (k -> a -> m) -> Map k a -> m
    """  #750 (line in Coconut source)
    return _coconut_tail_call_of(foldrWithKey)(lambda k, v, acc: mappend(func(k, v), acc), mempty, m)  #751 (line in Coconut source)


# Conversion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithKey)  #747 (line in Coconut source)


def elems(m: T.Mapping[T.Any, V]) -> T.List[V]:  #757 (line in Coconut source)
    """
    elems :: Map k a -> [a]
    -- in ascending key order
    """  #761 (line in Coconut source)
    return [m[k] for k in _keys(m)]  #762 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #757 (line in Coconut source)


@_coconut_tco  #765 (line in Coconut source)
def keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #765 (line in Coconut source)
    """
    keys :: Map k a -> [k]
    -- in ascending order
    """  #769 (line in Coconut source)
    return _coconut_tail_call_of(_keys)(m)  #770 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #765 (line in Coconut source)


def keysSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #773 (line in Coconut source)
    """
    keysSet :: Map k a -> Set k
    """  #776 (line in Coconut source)
    return frozenset(m)  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #773 (line in Coconut source)


def toList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #780 (line in Coconut source)
    """
    toList :: Map k a -> [(k, a)]
    -- in ascending key order
    """  #784 (line in Coconut source)
    return [(k, m[k]) for k in _keys(m)]  #785 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #780 (line in Coconut source)


assocs = toList  #788 (line in Coconut source)
toAscList = toList  #789 (line in Coconut source)


def toDescList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #792 (line in Coconut source)
    """
    toDescList :: Map k a -> [(k, a)]
    """  #795 (line in Coconut source)
    return toList(m)[::-1]  #796 (line in Coconut source)


# Filter:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #792 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #802 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Map k a -> Map k a
    """  #805 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(v)})  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #802 (line in Coconut source)


def filterWithKey(  #809 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any, V], bool],  #810 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #811 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #812 (line in Coconut source)
    """
    filterWithKey :: (k -> a -> Bool) -> Map k a -> Map k a
    """  #815 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(k, v)})  #816 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #809 (line in Coconut source)


def filterKeys(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #819 (line in Coconut source)
    """
    filterKeys :: (k -> Bool) -> Map k a -> Map k a
    """  #822 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(k)})  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterKeys)  #819 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #826 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #829 (line in Coconut source)
    return (filter(pred, m), filter(lambda v: not pred(v), m))  #830 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #826 (line in Coconut source)


def partitionWithKey(pred: _coconut.typing.Callable[[T.Any, V], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #833 (line in Coconut source)
    """
    partitionWithKey :: (k -> a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #836 (line in Coconut source)
    return (filterWithKey(pred, m), filterWithKey(lambda k, v: not pred(k, v), m))  #837 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWithKey)  #833 (line in Coconut source)


def split(k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #840 (line in Coconut source)
    """
    split :: Ord k => k -> Map k a -> (Map k a, Map k a)
    -- the keys smaller than k, and the keys larger than k
    """  #844 (line in Coconut source)
    return (filterWithKey(lambda key, _: key < k, m), filterWithKey(lambda key, _: key > k, m))  # type: ignore  #845 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #840 (line in Coconut source)


def splitLookup(k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], Maybe[V], T.Mapping[T.Any, V]]):  #848 (line in Coconut source)
    """
    splitLookup :: Ord k => k -> Map k a -> (Map k a, Maybe a, Map k a)
    """  #851 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = split(k, m)  #853 (line in Coconut source)


# Indexed:


    return (_coconut_where_lo_0, lookup(k, m), _coconut_where_hi_0)  #852 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLookup)  #848 (line in Coconut source)


@_coconut_tco  #859 (line in Coconut source)
def lookupIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[int]:  #859 (line in Coconut source)
    """
    lookupIndex :: Ord k => k -> Map k a -> Maybe Int
    """  #862 (line in Coconut source)
    if k in m:  #863 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_keys(m).index(k))  #863 (line in Coconut source)
    return nothing  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupIndex)  #859 (line in Coconut source)


@_coconut_tco  #866 (line in Coconut source)
def findIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> int:  #866 (line in Coconut source)
    """
    findIndex :: Ord k => k -> Map k a -> Int
    """  #869 (line in Coconut source)
    if k in m:  #870 (line in Coconut source)
        return _coconut_tail_call_of(_keys(m).index)(k)  #870 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findIndex: element is not in the map")  #870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #866 (line in Coconut source)


@_coconut_tco  #873 (line in Coconut source)
def elemAt(i: int, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #873 (line in Coconut source)
    """
    elemAt :: Int -> Map k a -> (k, a)
    """  #876 (line in Coconut source)
    if 0 <= i < len(m):  #877 (line in Coconut source)
        return toList(m)[i]  #877 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.elemAt: index out of range")  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #873 (line in Coconut source)


@_coconut_tco  #880 (line in Coconut source)
def take(n: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #880 (line in Coconut source)
    """
    take :: Int -> Map k a -> Map k a
    """  #883 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(toList(m)[:max(n, 0)])  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #880 (line in Coconut source)


@_coconut_tco  #887 (line in Coconut source)
def drop(n: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #887 (line in Coconut source)
    """
    drop :: Int -> Map k a -> Map k a
    """  #890 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(toList(m)[max(n, 0):])  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #887 (line in Coconut source)


def splitAt(n: int, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #894 (line in Coconut source)
    """
    splitAt :: Int -> Map k a -> (Map k a, Map k a)
    """  #897 (line in Coconut source)
    return (take(n, m), drop(n, m))  #898 (line in Coconut source)


# Min/Max:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #894 (line in Coconut source)


@_coconut_tco  #904 (line in Coconut source)
def lookupMin(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #904 (line in Coconut source)
    """
    lookupMin :: Map k a -> Maybe (k, a)
    """  #907 (line in Coconut source)
    _coconut_where_k_0 = min(m) if m else None  #909 (line in Coconut source)


    if m:  #908 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_k_0, m[_coconut_where_k_0]))  #908 (line in Coconut source)
    return nothing  #908 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMin)  #904 (line in Coconut source)


@_coconut_tco  #912 (line in Coconut source)
def lookupMax(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #912 (line in Coconut source)
    """
    lookupMax :: Map k a -> Maybe (k, a)
    """  #915 (line in Coconut source)
    _coconut_where_k_1 = max(m) if m else None  #917 (line in Coconut source)


    if m:  #916 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_k_1, m[_coconut_where_k_1]))  #916 (line in Coconut source)
    return nothing  #916 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMax)  #912 (line in Coconut source)


@_coconut_tco  #920 (line in Coconut source)
def findMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #920 (line in Coconut source)
    """
    findMin :: Map k a -> (k, a)
    """  #923 (line in Coconut source)
    _coconut_where_k_2 = min(m) if m else None  #925 (line in Coconut source)


    if m:  #924 (line in Coconut source)
        return (_coconut_where_k_2, m[_coconut_where_k_2])  #924 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findMin: empty map has no minimal element")  #924 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #920 (line in Coconut source)


@_coconut_tco  #928 (line in Coconut source)
def findMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #928 (line in Coconut source)
    """
    findMax :: Map k a -> (k, a)
    """  #931 (line in Coconut source)
    _coconut_where_k_3 = max(m) if m else None  #933 (line in Coconut source)


    if m:  #932 (line in Coconut source)
        return (_coconut_where_k_3, m[_coconut_where_k_3])  #932 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findMax: empty map has no maximal element")  #932 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #928 (line in Coconut source)


@_coconut_tco  #936 (line in Coconut source)
def deleteMin(m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #936 (line in Coconut source)
    """
    deleteMin :: Map k a -> Map k a
    """  #939 (line in Coconut source)
    if m:  #940 (line in Coconut source)
        return _coconut_tail_call_of(delete)(min(m), m)  #940 (line in Coconut source)
    return empty  #940 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #936 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def deleteMax(m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #943 (line in Coconut source)
    """
    deleteMax :: Map k a -> Map k a
    """  #946 (line in Coconut source)
    if m:  #947 (line in Coconut source)
        return _coconut_tail_call_of(delete)(max(m), m)  #947 (line in Coconut source)
    return empty  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #943 (line in Coconut source)


@_coconut_tco  #950 (line in Coconut source)
def minViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]])]:  #950 (line in Coconut source)
    """
    minViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #953 (line in Coconut source)
    if m:  #954 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(m), deleteMin(m)))  #954 (line in Coconut source)
    return nothing  #954 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minViewWithKey)  #950 (line in Coconut source)


@_coconut_tco  #957 (line in Coconut source)
def maxViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]])]:  #957 (line in Coconut source)
    """
    maxViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #960 (line in Coconut source)
    if m:  #961 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(m), deleteMax(m)))  #961 (line in Coconut source)
    return nothing  #961 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxViewWithKey)  #957 (line in Coconut source)


@_coconut_tco  #964 (line in Coconut source)
def minView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #964 (line in Coconut source)
    """
    minView :: Map k a -> Maybe (a, Map k a)
    """  #967 (line in Coconut source)
    if m:  #968 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(m)[1], deleteMin(m)))  #968 (line in Coconut source)
    return nothing  #968 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #964 (line in Coconut source)


@_coconut_tco  #971 (line in Coconut source)
def maxView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #971 (line in Coconut source)
    """
    maxView :: Map k a -> Maybe (a, Map k a)
    """  #974 (line in Coconut source)
    if m:  #975 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(m)[1], deleteMax(m)))  #975 (line in Coconut source)
    return nothing  #975 (line in Coconut source)


# More of containers' API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #971 (line in Coconut source)


@_coconut_tco  #981 (line in Coconut source)
def updateWithKey(  #981 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #982 (line in Coconut source)
    k: T.Any,  #983 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #984 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #985 (line in Coconut source)
    """
    updateWithKey :: Ord k => (k -> a -> Maybe a) -> k -> Map k a -> Map k a
    """  #988 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(func, k), k, m)  #989 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKey)  #981 (line in Coconut source)


def intersectionWithKey(  #992 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, W], T.Any],  #993 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #994 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #995 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #996 (line in Coconut source)
    """
    intersectionWithKey :: Ord k => (k -> a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #999 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v, m2[k]) for k, v in m1.items() if k in m2})  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWithKey)  #992 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def mapAccumRWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #1003 (line in Coconut source)
    """
    mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    -- mapAccumWithKey from the largest key down
    """  #1007 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #1008 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1008 (line in Coconut source)
        _coconut_match_check_3 = False  #1008 (line in Coconut source)
        if TYPE_CHECKING:  #1008 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_sentinel  #1008 (line in Coconut source)
            _coconut_match_set_name_d = _coconut_sentinel  #1008 (line in Coconut source)
            a = _coconut_sentinel  #1008 (line in Coconut source)
            d = _coconut_sentinel  #1008 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1008 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1008 (line in Coconut source)
        if _coconut_match_args_len == 1:  #1008 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_args[0]  #1008 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #1008 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_12[0]  #1008 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_12[1]  #1008 (line in Coconut source)
                if not _coconut_match_kwargs:  #1008 (line in Coconut source)
                    _coconut_match_check_3 = True  #1008 (line in Coconut source)
        if _coconut_match_check_3:  #1008 (line in Coconut source)
            a = _coconut_match_set_name_a  #1008 (line in Coconut source)
            d = _coconut_match_set_name_d  #1008 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #1008 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reversed(_keys(m)) |> reduce$(_accum_step$(func, m), ?, (acc, fd{})) |> def ((a, d)) => (a, _sorted_dict(d.items()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1008 (line in Coconut source)
        if _coconut_match_check_3 is False:  #1008 (line in Coconut source)
            raise _coconut_FunctionMatchError('reversed(_keys(m)) |> reduce$(_accum_step$(func, m), ?, (acc, fd{})) |> def ((a, d)) => (a, _sorted_dict(d.items()))', _coconut_match_args, _coconut_match_kwargs)  #1008 (line in Coconut source)
        return (a, _sorted_dict(d.items()))  #1008 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))((_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, _coconut_frozendict())}, 3, ()))(reversed(_keys(m))))  #1008 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumRWithKey)  #1003 (line in Coconut source)


mapKeysMonotonic = mapKeys  #1011 (line in Coconut source)


@_coconut_tco  #1014 (line in Coconut source)
def mapAssocsMonotonic(func: _coconut.typing.Callable[[T.Any, V], (_coconut.typing.Tuple[T.Any, W])], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #1014 (line in Coconut source)
    """
    mapAssocsMonotonic :: (k1 -> a1 -> (k2, a2)) -> Map k1 a1 -> Map k2 a2
    -- (func doesn't need to be monotonic here)
    """  #1018 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((func(k, v) for k, v in toList(m)))  #1019 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAssocsMonotonic)  #1014 (line in Coconut source)


foldr_ = foldr  # foldr' (evaluation is already strict)  #1022 (line in Coconut source)
foldl_ = foldl  # foldl'  #1023 (line in Coconut source)
foldrWithKey_ = foldrWithKey  # foldrWithKey'  #1024 (line in Coconut source)
foldlWithKey_ = foldlWithKey  # foldlWithKey'  #1025 (line in Coconut source)


def isSubmapOfBy(  #1028 (line in Coconut source)
    eq: _coconut.typing.Callable[[V, W], bool],  #1029 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #1030 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #1031 (line in Coconut source)
    ) -> bool:  #1032 (line in Coconut source)
    """
    isSubmapOfBy :: Ord k => (a -> b -> Bool) -> Map k a -> Map k b -> Bool
    """  #1035 (line in Coconut source)
    return all((k in m2 and eq(v, m2[k]) for k, v in m1.items()))  #1036 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOfBy)  #1028 (line in Coconut source)


@_coconut_tco  #1039 (line in Coconut source)
def isProperSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #1039 (line in Coconut source)
    """
    isProperSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #1042 (line in Coconut source)
    if TYPE_CHECKING:  #1043 (line in Coconut source)
        return len(m1) < len(m2) and isSubmapOf(m1, m2)  #1043 (line in Coconut source)
    else:  #1043 (line in Coconut source)
        _coconut_tail_operand_0 = len(m1) < len(m2)  #1043 (line in Coconut source)
        if not _coconut_tail_operand_0:  #1043 (line in Coconut source)
            return _coconut_tail_operand_0  #1043 (line in Coconut source)
        return _coconut_tail_call_of(isSubmapOf)(m1, m2)  #1043 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOf)  #1039 (line in Coconut source)


@_coconut_tco  #1046 (line in Coconut source)
def isProperSubmapOfBy(  #1046 (line in Coconut source)
    eq: _coconut.typing.Callable[[V, W], bool],  #1047 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #1048 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #1049 (line in Coconut source)
    ) -> bool:  #1050 (line in Coconut source)
    """
    isProperSubmapOfBy :: Ord k => (a -> b -> Bool) -> Map k a -> Map k b -> Bool
    """  #1053 (line in Coconut source)
    if TYPE_CHECKING:  #1054 (line in Coconut source)
        return len(m1) < len(m2) and isSubmapOfBy(eq, m1, m2)  #1054 (line in Coconut source)
    else:  #1054 (line in Coconut source)
        _coconut_tail_operand_1 = len(m1) < len(m2)  #1054 (line in Coconut source)
        if not _coconut_tail_operand_1:  #1054 (line in Coconut source)
            return _coconut_tail_operand_1  #1054 (line in Coconut source)
        return _coconut_tail_call_of(isSubmapOfBy)(eq, m1, m2)  #1054 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOfBy)  #1046 (line in Coconut source)


@_coconut_tco  #1057 (line in Coconut source)
def compareSize(m: T.Mapping[T.Any, T.Any], n: int) -> Ordering:  #1057 (line in Coconut source)
    """
    compareSize :: Map k a -> Int -> Ordering
    """  #1060 (line in Coconut source)
    return _coconut_tail_call_of(compare)(len(m), n)  #1061 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareSize)  #1057 (line in Coconut source)


def valid(m: T.Mapping[T.Any, T.Any]) -> bool:  #1064 (line in Coconut source)
    """
    valid :: Ord k => Map k a -> Bool
    -- whether the keys are in ascending order, as they are in every map
    --  made by this module
    """  #1069 (line in Coconut source)
    return list(m) == _keys(m)  #1070 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #1064 (line in Coconut source)


def spanAntitone(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #1073 (line in Coconut source)
    """
    spanAntitone :: (k -> Bool) -> Map k a -> (Map k a, Map k a)
    -- splits where pred (true for a prefix of the keys) becomes false
    """  #1077 (line in Coconut source)
    _coconut_where_n_0 = (  #1079 (line in Coconut source)
        (len)(  #1083 (line in Coconut source)
        (tuple)(  #1082 (line in Coconut source)
        (takewhile)(pred,  #1081 (line in Coconut source)
        _keys(m)))))  #1080 (line in Coconut source)


    return (lambda items: (frozendict(items[:_coconut_where_n_0]), frozendict(items[_coconut_where_n_0:])))(toList(m))  #1078 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #1073 (line in Coconut source)


def takeWhileAntitone(  #1087 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #1088 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1089 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1090 (line in Coconut source)
    """
    takeWhileAntitone :: (k -> Bool) -> Map k a -> Map k a
    """  #1093 (line in Coconut source)
    return spanAntitone(pred, m)[0]  #1094 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileAntitone)  #1087 (line in Coconut source)


def dropWhileAntitone(  #1097 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #1098 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1099 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1100 (line in Coconut source)
    """
    dropWhileAntitone :: (k -> Bool) -> Map k a -> Map k a
    """  #1103 (line in Coconut source)
    return spanAntitone(pred, m)[1]  #1104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileAntitone)  #1097 (line in Coconut source)


def splitRoot(m: T.Mapping[T.Any, V]) -> T.List[T.Mapping[T.Any, V]]:  #1107 (line in Coconut source)
    """
    splitRoot :: Map k b -> [Map k b]
    -- the map split around its middle key (no pieces if it's empty)
    """  #1111 (line in Coconut source)
    _coconut_where_n_1 = len(m) // 2  #1113 (line in Coconut source)


    return [take(_coconut_where_n_1, m), take(1, drop(_coconut_where_n_1, m)), drop(_coconut_where_n_1 + 1, m)] if m else []  #1112 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #1107 (line in Coconut source)


@_coconut_tco  #1116 (line in Coconut source)
def updateAt(  #1116 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #1117 (line in Coconut source)
    i: int,  #1118 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1119 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1120 (line in Coconut source)
    """
    updateAt :: (k -> a -> Maybe a) -> Int -> Map k a -> Map k a
    """  #1123 (line in Coconut source)
    @_coconut_tco  #1124 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #1124 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1124 (line in Coconut source)
        _coconut_match_check_4 = False  #1124 (line in Coconut source)
        if TYPE_CHECKING:  #1124 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #1124 (line in Coconut source)
            _coconut_match_set_name_v = _coconut_sentinel  #1124 (line in Coconut source)
            k = _coconut_sentinel  #1124 (line in Coconut source)
            v = _coconut_sentinel  #1124 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1124 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1124 (line in Coconut source)
        if _coconut_match_args_len == 1:  #1124 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_args[0]  #1124 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 2):  #1124 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_13[0]  #1124 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_13[1]  #1124 (line in Coconut source)
                if not _coconut_match_kwargs:  #1124 (line in Coconut source)
                    _coconut_match_check_4 = True  #1124 (line in Coconut source)
        if _coconut_match_check_4:  #1124 (line in Coconut source)
            k = _coconut_match_set_name_k  #1124 (line in Coconut source)
            v = _coconut_match_set_name_v  #1124 (line in Coconut source)
        if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #1124 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'elemAt(i, m) |> def ((k, v)) => _set(k, m, func(k, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1124 (line in Coconut source)
        if _coconut_match_check_4 is False:  #1124 (line in Coconut source)
            raise _coconut_FunctionMatchError('elemAt(i, m) |> def ((k, v)) => _set(k, m, func(k, v))', _coconut_match_args, _coconut_match_kwargs)  #1124 (line in Coconut source)
        return _coconut_tail_call_of(_set)(k, m, func(k, v))  #1124 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_1))(elemAt(i, m))  #1124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateAt)  #1116 (line in Coconut source)


@_coconut_tco  #1127 (line in Coconut source)
def deleteAt(i: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1127 (line in Coconut source)
    """
    deleteAt :: Int -> Map k a -> Map k a
    """  #1130 (line in Coconut source)
    return _coconut_tail_call_of(delete)(elemAt(i, m)[0], m)  #1131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #1127 (line in Coconut source)


@_coconut_tco  #1134 (line in Coconut source)
def deleteFindMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]]):  #1134 (line in Coconut source)
    """
    deleteFindMin :: Map k a -> ((k, a), Map k a)
    """  #1137 (line in Coconut source)
    if m:  #1140 (line in Coconut source)
        return (findMin(m), deleteMin(m))  #1139 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #1141 (line in Coconut source)
            "Map.deleteFindMin: can not return the minimal element of an empty map")  #1142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #1134 (line in Coconut source)


@_coconut_tco  #1147 (line in Coconut source)
def deleteFindMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]]):  #1147 (line in Coconut source)
    """
    deleteFindMax :: Map k a -> ((k, a), Map k a)
    """  #1150 (line in Coconut source)
    if m:  #1153 (line in Coconut source)
        return (findMax(m), deleteMax(m))  #1152 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #1154 (line in Coconut source)
            "Map.deleteFindMax: can not return the maximal element of an empty map")  #1155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #1147 (line in Coconut source)


@_coconut_tco  #1160 (line in Coconut source)
def updateMinWithKey(  #1160 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #1161 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1162 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1163 (line in Coconut source)
    """
    updateMinWithKey :: (k -> a -> Maybe a) -> Map k a -> Map k a
    """  #1166 (line in Coconut source)
    if m:  #1167 (line in Coconut source)
        return _coconut_tail_call_of(updateAt)(func, 0, m)  #1167 (line in Coconut source)
    return m  #1167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMinWithKey)  #1160 (line in Coconut source)


@_coconut_tco  #1170 (line in Coconut source)
def updateMaxWithKey(  #1170 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #1171 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1172 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1173 (line in Coconut source)
    """
    updateMaxWithKey :: (k -> a -> Maybe a) -> Map k a -> Map k a
    """  #1176 (line in Coconut source)
    if m:  #1177 (line in Coconut source)
        return _coconut_tail_call_of(updateAt)(func, len(m) - 1, m)  #1177 (line in Coconut source)
    return m  #1177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMaxWithKey)  #1170 (line in Coconut source)


@_coconut_tco  #1180 (line in Coconut source)
def updateMin(func: _coconut.typing.Callable[[V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1180 (line in Coconut source)
    """
    updateMin :: (a -> Maybe a) -> Map k a -> Map k a
    """  #1183 (line in Coconut source)
    return _coconut_tail_call_of(updateMinWithKey)(lambda _, v: func(v), m)  #1184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMin)  #1180 (line in Coconut source)


@_coconut_tco  #1187 (line in Coconut source)
def updateMax(func: _coconut.typing.Callable[[V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1187 (line in Coconut source)
    """
    updateMax :: (a -> Maybe a) -> Map k a -> Map k a
    """  #1190 (line in Coconut source)
    return _coconut_tail_call_of(updateMaxWithKey)(lambda _, v: func(v), m)  #1191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMax)  #1187 (line in Coconut source)


def argSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #1194 (line in Coconut source)
    """
    argSet :: Map k a -> Set (Arg k a)
    """  #1197 (line in Coconut source)
    from prelude.Data.Semigroup import Arg  #1198 (line in Coconut source)
    return frozenset((Arg(k, v) for k, v in m.items()))  #1199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argSet)  #1194 (line in Coconut source)


__all__ = [  #1202 (line in Coconut source)
    "Map",  #1203 (line in Coconut source)
    "empty",  #1204 (line in Coconut source)
    "singleton",  #1205 (line in Coconut source)
    "fromList",  #1206 (line in Coconut source)
    "fromAscList",  #1207 (line in Coconut source)
    "fromDistinctAscList",  #1208 (line in Coconut source)
    "fromListWith",  #1209 (line in Coconut source)
    "fromListWithKey",  #1210 (line in Coconut source)
    "fromSet",  #1211 (line in Coconut source)
    "insert",  #1212 (line in Coconut source)
    "insertWith",  #1213 (line in Coconut source)
    "insertWithKey",  #1214 (line in Coconut source)
    "delete",  #1215 (line in Coconut source)
    "adjust",  #1216 (line in Coconut source)
    "adjustWithKey",  #1217 (line in Coconut source)
    "update",  #1218 (line in Coconut source)
    "alter",  #1219 (line in Coconut source)
    "alterF",  #1220 (line in Coconut source)
    "insertLookupWithKey",  #1221 (line in Coconut source)
    "updateLookupWithKey",  #1222 (line in Coconut source)
    "mapEither",  #1223 (line in Coconut source)
    "mapEitherWithKey",  #1224 (line in Coconut source)
    "mergeWithKey",  #1225 (line in Coconut source)
    "compose",  #1226 (line in Coconut source)
    "splitAt",  #1227 (line in Coconut source)
    "lookup",  #1228 (line in Coconut source)
    "index",  #1229 (line in Coconut source)
    "findWithDefault",  #1230 (line in Coconut source)
    "member",  #1231 (line in Coconut source)
    "notMember",  #1232 (line in Coconut source)
    "size",  #1233 (line in Coconut source)
    "null",  #1234 (line in Coconut source)
    "lookupLT",  #1235 (line in Coconut source)
    "lookupGT",  #1236 (line in Coconut source)
    "lookupLE",  #1237 (line in Coconut source)
    "lookupGE",  #1238 (line in Coconut source)
    "union",  #1239 (line in Coconut source)
    "unionWith",  #1240 (line in Coconut source)
    "unionWithKey",  #1241 (line in Coconut source)
    "unions",  #1242 (line in Coconut source)
    "unionsWith",  #1243 (line in Coconut source)
    "difference",  #1244 (line in Coconut source)
    "differenceWith",  #1245 (line in Coconut source)
    "intersection",  #1246 (line in Coconut source)
    "intersectionWith",  #1247 (line in Coconut source)
    "withoutKeys",  #1248 (line in Coconut source)
    "restrictKeys",  #1249 (line in Coconut source)
    "disjoint",  #1250 (line in Coconut source)
    "isSubmapOf",  #1251 (line in Coconut source)
    "map",  #1252 (line in Coconut source)
    "mapWithKey",  #1253 (line in Coconut source)
    "mapKeys",  #1254 (line in Coconut source)
    "mapKeysWith",  #1255 (line in Coconut source)
    "traverseWithKey",  #1256 (line in Coconut source)
    "mapAccum",  #1257 (line in Coconut source)
    "mapAccumWithKey",  #1258 (line in Coconut source)
    "mapMaybe",  #1259 (line in Coconut source)
    "mapMaybeWithKey",  #1260 (line in Coconut source)
    "foldr",  #1261 (line in Coconut source)
    "foldl",  #1262 (line in Coconut source)
    "foldrWithKey",  #1263 (line in Coconut source)
    "foldlWithKey",  #1264 (line in Coconut source)
    "foldMapWithKey",  #1265 (line in Coconut source)
    "elems",  #1266 (line in Coconut source)
    "keys",  #1267 (line in Coconut source)
    "keysSet",  #1268 (line in Coconut source)
    "toList",  #1269 (line in Coconut source)
    "assocs",  #1270 (line in Coconut source)
    "toAscList",  #1271 (line in Coconut source)
    "toDescList",  #1272 (line in Coconut source)
    "filter",  #1273 (line in Coconut source)
    "filterWithKey",  #1274 (line in Coconut source)
    "partition",  #1275 (line in Coconut source)
    "partitionWithKey",  #1276 (line in Coconut source)
    "split",  #1277 (line in Coconut source)
    "splitLookup",  #1278 (line in Coconut source)
    "lookupIndex",  #1279 (line in Coconut source)
    "findIndex",  #1280 (line in Coconut source)
    "elemAt",  #1281 (line in Coconut source)
    "take",  #1282 (line in Coconut source)
    "drop",  #1283 (line in Coconut source)
    "lookupMin",  #1284 (line in Coconut source)
    "lookupMax",  #1285 (line in Coconut source)
    "findMin",  #1286 (line in Coconut source)
    "findMax",  #1287 (line in Coconut source)
    "deleteMin",  #1288 (line in Coconut source)
    "deleteMax",  #1289 (line in Coconut source)
    "minViewWithKey",  #1290 (line in Coconut source)
    "maxViewWithKey",  #1291 (line in Coconut source)
    "minView",  #1292 (line in Coconut source)
    "maxView",  #1293 (line in Coconut source)
    "updateWithKey",  #1294 (line in Coconut source)
    "intersectionWithKey",  #1295 (line in Coconut source)
    "mapAccumRWithKey",  #1296 (line in Coconut source)
    "mapKeysMonotonic",  #1297 (line in Coconut source)
    "foldr_",  #1298 (line in Coconut source)
    "foldl_",  #1299 (line in Coconut source)
    "foldrWithKey_",  #1300 (line in Coconut source)
    "foldlWithKey_",  #1301 (line in Coconut source)
    "isSubmapOfBy",  #1302 (line in Coconut source)
    "isProperSubmapOf",  #1303 (line in Coconut source)
    "spanAntitone",  #1304 (line in Coconut source)
    "takeWhileAntitone",  #1305 (line in Coconut source)
    "dropWhileAntitone",  #1306 (line in Coconut source)
    "splitRoot",  #1307 (line in Coconut source)
    "updateAt",  #1308 (line in Coconut source)
    "deleteAt",  #1309 (line in Coconut source)
    "deleteFindMin",  #1310 (line in Coconut source)
    "deleteFindMax",  #1311 (line in Coconut source)
    "updateMinWithKey",  #1312 (line in Coconut source)
    "updateMaxWithKey",  #1313 (line in Coconut source)
    "updateMin",  #1314 (line in Coconut source)
    "updateMax",  #1315 (line in Coconut source)
    "argSet",  #1316 (line in Coconut source)
    "fromDescList",  #1317 (line in Coconut source)
    "fromDistinctDescList",  #1318 (line in Coconut source)
    "fromAscListWith",  #1319 (line in Coconut source)
    "fromDescListWith",  #1320 (line in Coconut source)
    "fromAscListWithKey",  #1321 (line in Coconut source)
    "fromDescListWithKey",  #1322 (line in Coconut source)
    "fromListUpsert",  #1323 (line in Coconut source)
    "fromAscListUpsert",  #1324 (line in Coconut source)
    "fromDescListUpsert",  #1325 (line in Coconut source)
    "fromSetMaybe",  #1326 (line in Coconut source)
    "fromSetA",  #1327 (line in Coconut source)
    "fromSetMaybeA",  #1328 (line in Coconut source)
    "fromArgSet",  #1329 (line in Coconut source)
    "upsert",  #1330 (line in Coconut source)
    "pop",  #1331 (line in Coconut source)
    "differenceWithKey",  #1332 (line in Coconut source)
    "symmetricDifference",  #1333 (line in Coconut source)
    "traverseMaybeWithKey",  #1334 (line in Coconut source)
    "filterKeys",  #1335 (line in Coconut source)
    "mapAssocsMonotonic",  #1336 (line in Coconut source)
    "isProperSubmapOfBy",  #1337 (line in Coconut source)
    "compareSize",  #1338 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f"]  #1339 (line in Coconut source)
