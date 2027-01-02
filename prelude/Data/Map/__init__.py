#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa4d63aa9

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #12 (line in Coconut source)
    import typing as T  #12 (line in Coconut source)
else:  #12 (line in Coconut source)
    try:  #12 (line in Coconut source)
        T = _coconut.typing  #12 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #12 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #12 (line in Coconut source)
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


_coconut_op_U21 = index  #34 (line in Coconut source)
_coconut_op_U21_U3f = atMaybe  #35 (line in Coconut source)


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
def fromListWithKey(  #93 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #94 (line in Coconut source)
    items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]  #95 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #96 (line in Coconut source)
    """
    fromListWithKey :: Ord k => (k -> a -> a -> a) -> [(k, a)] -> Map k a
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(  #100 (line in Coconut source)
        ((k, reduce(lambda old, new: func(k, new, old), vs))  #101 (line in Coconut source)
        for k, vs in collectby(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1))).items()))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWithKey)  #93 (line in Coconut source)


fromAscListWith = fromListWith  #106 (line in Coconut source)
fromDescListWith = fromListWith  #107 (line in Coconut source)
fromAscListWithKey = fromListWithKey  #108 (line in Coconut source)
fromDescListWithKey = fromListWithKey  #109 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def fromListUpsert(  #112 (line in Coconut source)
    func: _coconut.typing.Callable[[W, Maybe[V]], V],  #113 (line in Coconut source)
    items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, W])]  #114 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #115 (line in Coconut source)
    """
    fromListUpsert :: Ord k => (a -> Maybe b -> b) -> [(k, a)] -> Map k b
    -- upserts func$(x) at k for each (k, x), e.g. (_, n) => maybe(1, (.+1), n)
    --  counts the keys
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((  #121 (line in Coconut source)
            k,  #123 (line in Coconut source)
            T.cast(  #124 (line in Coconut source)
                Just, reduce(lambda old, x: Just(func(x, old)), xs, T.cast(T.Any, nothing))  #125 (line in Coconut source)
            ).x)  #126 (line in Coconut source)
        for k, xs in collectby(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1))).items()))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListUpsert)  #112 (line in Coconut source)


fromAscListUpsert = fromListUpsert  #132 (line in Coconut source)
fromDescListUpsert = fromListUpsert  #133 (line in Coconut source)


def fromSet(func: _coconut.typing.Callable[[T.Any], V], keys: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, V]:  #136 (line in Coconut source)
    """
    fromSet :: (k -> a) -> Set k -> Map k a
    """  #139 (line in Coconut source)
    return _coconut_frozendict({k: func(k) for k in sorted(keys)})  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #136 (line in Coconut source)


def fromSetMaybe(func: _coconut.typing.Callable[[T.Any], Maybe[V]], keys: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, V]:  #143 (line in Coconut source)
    """
    fromSetMaybe :: (k -> Maybe a) -> Set k -> Map k a
    -- leaves out the keys func gives Nothing for
    """  #147 (line in Coconut source)
    return _coconut_frozendict({k: mv.x for k in sorted(keys) for mv in (func(k),) if (isinstance)(mv, Just)})  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetMaybe)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def fromSetA(func: _coconut.typing.Callable[[T.Any], T.Any], keys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #151 (line in Coconut source)
    """
    fromSetA :: Applicative f => (k -> f a) -> Set k -> f (Map k a)
    -- in ascending order of the keys
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(frozendict, traverse(lambda k: fmap(lambda v: (k, v), func(k)), sorted(keys)))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetA)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _justs(m: T.Mapping[T.Any, Maybe[V]]) -> T.Mapping[T.Any, V]:  #159 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)((lambda x: x), m)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_justs)  #159 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def fromSetMaybeA(func: _coconut.typing.Callable[[T.Any], T.Any], keys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #162 (line in Coconut source)
    """
    fromSetMaybeA :: Applicative f => (k -> f (Maybe a)) -> Set k -> f (Map k a)
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_justs, fromSetA(func, keys))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSetMaybeA)  #162 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def fromArgSet(args: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, T.Any]:  #169 (line in Coconut source)
    """
    fromArgSet :: Set (Arg k a) -> Map k a
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((arg.arg, arg.value) for arg in args))  #173 (line in Coconut source)


# Insertion and deletion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromArgSet)  #169 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def insert(k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #179 (line in Coconut source)
    """
    insert :: Ord k => k -> a -> Map k a -> Map k a
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((flatten)(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: m.items(), lambda: [(k, v),]))))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def insertWith(  #186 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #187 (line in Coconut source)
    k: T.Any,  #188 (line in Coconut source)
    v: V,  #189 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #190 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #191 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> k -> a -> Map k a -> Map k a
    -- inserts func(v, old) if k is already present
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(v, m[k]) if k in m else v, m)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #186 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def insertWithKey(  #199 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #200 (line in Coconut source)
    k: T.Any,  #201 (line in Coconut source)
    v: V,  #202 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #203 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #204 (line in Coconut source)
    """
    insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> Map k a
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(k, v, m[k]) if k in m else v, m)  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #199 (line in Coconut source)


def delete(k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #211 (line in Coconut source)
    """
    delete :: Ord k => k -> Map k a -> Map k a
    """  #214 (line in Coconut source)
    return _coconut_frozendict({key: v for key, v in m.items() if key != k})  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #211 (line in Coconut source)


def adjust(func: _coconut.typing.Callable[[V], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #218 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> k -> Map k a -> Map k a
    """  #221 (line in Coconut source)
    return _coconut_frozendict({key: func(v) if key == k else v for key, v in m.items()})  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #218 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def adjustWithKey(  #225 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], V],  #226 (line in Coconut source)
    k: T.Any,  #227 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #228 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #229 (line in Coconut source)
    """
    adjustWithKey :: Ord k => (k -> a -> a) -> k -> Map k a -> Map k a
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(_coconut_partial(func, k), k, m)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #225 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def update(  #236 (line in Coconut source)
    func: _coconut.typing.Callable[[V], Maybe[V]],  #237 (line in Coconut source)
    k: T.Any,  #238 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #239 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #240 (line in Coconut source)
    """
    update :: Ord k => (a -> Maybe a) -> k -> Map k a -> Map k a
    -- deletes k if func returns Nothing
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(alter)(lambda mv: func(mv.x) if (isinstance)(mv, Just) else nothing, k, m)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #236 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def alter(  #248 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[V]], Maybe[V]],  #249 (line in Coconut source)
    k: T.Any,  #250 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #251 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #252 (line in Coconut source)
    """
    alter :: Ord k => (Maybe a -> Maybe a) -> k -> Map k a -> Map k a
    -- func gets Just(the current value) or Nothing, and returns the new
    --  value or Nothing to delete k
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_set)(k, m, func(lookup(k, m)))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #248 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def upsert(  #261 (line in Coconut source)
    func: _coconut.typing.Callable[[Maybe[V]], V],  #262 (line in Coconut source)
    k: T.Any,  #263 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #264 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #265 (line in Coconut source)
    """
    upsert :: Ord k => (Maybe a -> a) -> k -> Map k a -> Map k a
    -- sets k to func(Just(its current value)), or to func(Nothing)
    """  #269 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(lookup(k, m)), m)  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(upsert)  #261 (line in Coconut source)


@_coconut_tco  #273 (line in Coconut source)
def pop(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #273 (line in Coconut source)
    """
    pop :: Ord k => k -> Map k a -> Maybe (a, Map k a)
    -- k's value and the map without it, if k is present
    """  #277 (line in Coconut source)
    if k in m:  #278 (line in Coconut source)
        return _coconut_tail_call_of(Just)((m[k], delete(k, m)))  #278 (line in Coconut source)
    return nothing  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pop)  #273 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def _set(k: T.Any, m: T.Mapping[T.Any, V], mv: Maybe[V]) -> T.Mapping[T.Any, V]:  #281 (line in Coconut source)
        """Sets k to the value in mv, or deletes k if mv is Nothing."""  #281 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #281 (line in Coconut source)
            if _coconut.isinstance(mv, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(mv, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #281 (line in Coconut source)
                pass  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                _coconut.match_must_be_total(mv)  #281 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #284 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        if _coconut.isinstance(mv, Just):  #284 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(Just)(mv))[0]  #284 (line in Coconut source)
            return insert(k, v, m)  #284 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #285 (line in Coconut source)
        if _coconut.is_instance(mv, _coconut_case_instance_0):  #285 (line in Coconut source)
            return delete(k, m)  #285 (line in Coconut source)


        raise _coconut.NotImplementedError  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('3 k, m, mv', {"k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "mv": 'Maybe[V]', "return": 'T.Mapping[T.Any, V]'})  #281 (line in Coconut source)
    def _set(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """Sets k to the value in mv, or deletes k if mv is Nothing."""  #281 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_0:  #284 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #284 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #284 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #284 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #284 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #284 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #284 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_1[0]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_0 = True  #284 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #284 (line in Coconut source)
                        _coconut_match_check_0 = None  #284 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #284 (line in Coconut source)
            if _coconut_match_check_0:  #284 (line in Coconut source)
                k = _coconut_match_set_name_k  #284 (line in Coconut source)
                m = _coconut_match_set_name_m  #284 (line in Coconut source)
                v = _coconut_match_set_name_v  #284 (line in Coconut source)

                return _coconut_tail_call_of(insert)(k, v, m)  #284 (line in Coconut source)

        if not _coconut_match_check_0:  #285 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #285 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #285 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #285 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #285 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #285 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #285 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #285 (line in Coconut source)
                        if not _coconut_match_kwargs:  #285 (line in Coconut source)
                            _coconut_match_check_0 = True  #285 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #285 (line in Coconut source)
                        _coconut_match_check_0 = None  #285 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Nothing, 'Nothing', 0, ())  #285 (line in Coconut source)
            if _coconut_match_check_0:  #285 (line in Coconut source)
                k = _coconut_match_set_name_k  #285 (line in Coconut source)
                m = _coconut_match_set_name_m  #285 (line in Coconut source)

                return _coconut_tail_call_of(delete)(k, m)  #285 (line in Coconut source)



        if not _coconut_match_check_0:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #281 (line in Coconut source)




@_coconut_tco  #288 (line in Coconut source)
def alterF(func: _coconut.typing.Callable[[Maybe[V]], T.Any], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #288 (line in Coconut source)
    """
    alterF :: (Ord k, Functor f) => (Maybe a -> f (Maybe a)) -> k -> Map k a -> f (Map k a)
    -- alter with an effect (any Functor), e.g. alterF(mv => [nothing, Just(1)], k, m)
    --  gives the map without k and the map with k set to 1
    """  #293 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_partial(_set, k, m), func(lookup(k, m)))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF)  #288 (line in Coconut source)


def insertLookupWithKey(  #297 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #298 (line in Coconut source)
    k: T.Any,  #299 (line in Coconut source)
    v: V,  #300 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #301 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #302 (line in Coconut source)
    """
    insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> (Maybe a, Map k a)
    -- insertWithKey, also returning the old value
    """  #306 (line in Coconut source)
    return (lookup(k, m), insertWithKey(func, k, v, m))  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLookupWithKey)  #297 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def updateLookupWithKey(  #310 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #311 (line in Coconut source)
    k: T.Any,  #312 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #313 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #314 (line in Coconut source)
    """
    updateLookupWithKey :: Ord k => (k -> a -> Maybe a) -> k -> Map k a -> (Maybe a, Map k a)
    -- updateWithKey, also returning the new value if k was updated, or the
    --  old value if it was deleted
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(func, k, m, lookup(k, m))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateLookupWithKey)  #310 (line in Coconut source)


if TYPE_CHECKING:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    def _updated(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V], old: Maybe[V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #323 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #323 (line in Coconut source)
            if _coconut.isinstance(old, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(old, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #323 (line in Coconut source)
                pass  #323 (line in Coconut source)
            else:  #323 (line in Coconut source)
                _coconut.match_must_be_total(old)  #323 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #331 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #330 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(Just)(old))[0]  #330 (line in Coconut source)
            return _after_update(k, m, v, func(k, v))  #330 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #331 (line in Coconut source)
        if _coconut.is_instance(old, _coconut_case_instance_1):  #331 (line in Coconut source)
            return (nothing, m)  #331 (line in Coconut source)


        raise _coconut.NotImplementedError  #323 (line in Coconut source)
else:  #323 (line in Coconut source)
    @_coconut_tco  #323 (line in Coconut source)
    @_coconut_match_params('4 func, k, m, old', {"func": '_coconut.typing.Callable[[T.Any, V], Maybe[V]]', "k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "old": 'Maybe[V]', "return": '(_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]])'})  #323 (line in Coconut source)
    def _updated(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #323 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #323 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #323 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #323 (line in Coconut source)
        if not _coconut_match_check_1:  #330 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("func" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #330 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #330 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[1]  #330 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[2]  #330 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[3]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #330 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #330 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_5[0]  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_1 = True  #330 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #330 (line in Coconut source)
                        _coconut_match_check_1 = None  #330 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #330 (line in Coconut source)
            if _coconut_match_check_1:  #330 (line in Coconut source)
                func = _coconut_match_set_name_func  #330 (line in Coconut source)
                k = _coconut_match_set_name_k  #330 (line in Coconut source)
                m = _coconut_match_set_name_m  #330 (line in Coconut source)
                v = _coconut_match_set_name_v  #330 (line in Coconut source)

                return _coconut_tail_call_of(_after_update)(k, m, v, func(k, v))  #330 (line in Coconut source)

        if not _coconut_match_check_1:  #331 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs):  #331 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[2]  #331 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[3]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #331 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #331 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_1 = True  #331 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #331 (line in Coconut source)
                        _coconut_match_check_1 = None  #331 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #331 (line in Coconut source)
            if _coconut_match_check_1:  #331 (line in Coconut source)
                m = _coconut_match_set_name_m  #331 (line in Coconut source)

                return (nothing, m)  #331 (line in Coconut source)



        if not _coconut_match_check_1:  #323 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _updated', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #323 (line in Coconut source)




if TYPE_CHECKING:  #334 (line in Coconut source)
    def _after_update(k: T.Any, m: T.Mapping[T.Any, V], old: V, new: Maybe[V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #334 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #334 (line in Coconut source)
            if _coconut.isinstance(new, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(new, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #334 (line in Coconut source)
                pass  #334 (line in Coconut source)
            else:  #334 (line in Coconut source)
                _coconut.match_must_be_total(new)  #334 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        if _coconut.isinstance(new, Just):  #341 (line in Coconut source)
            v = _coconut.data_fields_tuple(_coconut.fields_of(Just)(new))[0]  #341 (line in Coconut source)
            _coconut_case_new_0 = new  #341 (line in Coconut source)
            return (_coconut_case_new_0, insert(k, v, m))  #341 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #342 (line in Coconut source)
        if _coconut.is_instance(new, _coconut_case_instance_2):  #342 (line in Coconut source)
            return (Just(old), delete(k, m))  #342 (line in Coconut source)


        # Query:


        raise _coconut.NotImplementedError  #334 (line in Coconut source)
else:  #334 (line in Coconut source)
    @_coconut_match_params('0 k, m, old, new', {"k": 'T.Any', "m": 'T.Mapping[T.Any, V]', "old": 'V', "new": 'Maybe[V]', "return": '(_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]])'})  #334 (line in Coconut source)
    def _after_update(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #334 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #334 (line in Coconut source)
        if not _coconut_match_check_2:  #341 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #341 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (3 <= _coconut_match_args_len <= 4) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("new" in _coconut_match_kwargs)):  #341 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #341 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("new")  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #341 (line in Coconut source)
                    _coconut_match_set_name_new = _coconut_match_temp_8  #341 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, Just, 'Just', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_v = _coconut_match_temp_9[0]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_2 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #341 (line in Coconut source)
                        _coconut_match_check_2 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_8, Just, 'Just', 1, ())  #341 (line in Coconut source)
            if _coconut_match_check_2:  #341 (line in Coconut source)
                k = _coconut_match_set_name_k  #341 (line in Coconut source)
                m = _coconut_match_set_name_m  #341 (line in Coconut source)
                new = _coconut_match_set_name_new  #341 (line in Coconut source)
                v = _coconut_match_set_name_v  #341 (line in Coconut source)

                return (new, insert(k, v, m))  #341 (line in Coconut source)

        if not _coconut_match_check_2:  #342 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #342 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_args[0]  #342 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_args[1]  #342 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_args[2]  #342 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[3]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #342 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #342 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_2 = True  #342 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #342 (line in Coconut source)
                        _coconut_match_check_2 = None  #342 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_10, Nothing, 'Nothing', 0, ())  #342 (line in Coconut source)
            if _coconut_match_check_2:  #342 (line in Coconut source)
                k = _coconut_match_set_name_k  #342 (line in Coconut source)
                m = _coconut_match_set_name_m  #342 (line in Coconut source)
                old = _coconut_match_set_name_old  #342 (line in Coconut source)

                return (Just(old), delete(k, m))  #342 (line in Coconut source)






        if not _coconut_match_check_2:  #334 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_update', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #334 (line in Coconut source)




@_coconut_tco  #348 (line in Coconut source)
def lookup(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[V]:  #348 (line in Coconut source)
    """
    lookup :: Ord k => k -> Map k a -> Maybe a
    """  #351 (line in Coconut source)
    if k in m:  #352 (line in Coconut source)
        return _coconut_tail_call_of(Just)(m[k])  #352 (line in Coconut source)
    return nothing  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #348 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def findWithDefault(default: V, k: T.Any, m: T.Mapping[T.Any, V]) -> V:  #355 (line in Coconut source)
    """
    findWithDefault :: Ord k => a -> k -> Map k a -> a
    """  #358 (line in Coconut source)
    return _coconut_tail_call_of(m.get)(k, default)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithDefault)  #355 (line in Coconut source)


def member(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #362 (line in Coconut source)
    """
    member :: Ord k => k -> Map k a -> Bool
    """  #365 (line in Coconut source)
    return k in m  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #362 (line in Coconut source)


def notMember(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #369 (line in Coconut source)
    """
    notMember :: Ord k => k -> Map k a -> Bool
    """  #372 (line in Coconut source)
    return k not in m  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #369 (line in Coconut source)


def size(m: T.Mapping[T.Any, V]) -> int:  #376 (line in Coconut source)
    """
    size :: Map k a -> Int
    """  #379 (line in Coconut source)
    return len(m)  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #376 (line in Coconut source)


def null(m: T.Mapping[T.Any, V]) -> bool:  #383 (line in Coconut source)
    """
    null :: Map k a -> Bool
    """  #386 (line in Coconut source)
    return not m  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #383 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _lookup_by(m: T.Mapping[T.Any, V], keys: T.List[T.Any]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #390 (line in Coconut source)
    if keys:  #391 (line in Coconut source)
        return _coconut_tail_call_of(Just)((keys[0], m[keys[0]]))  #391 (line in Coconut source)
    return nothing  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_by)  #390 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def lookupLT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #394 (line in Coconut source)
    """
    lookupLT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the largest key smaller than k
    """  #398 (line in Coconut source)
    _coconut_where_ks_0 = _keys(m)  #400 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_0[:_bisect.bisect_left(_coconut_where_ks_0, k)][-1:])  #399 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLT)  #394 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def lookupGT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #403 (line in Coconut source)
    """
    lookupGT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the smallest key larger than k
    """  #407 (line in Coconut source)
    _coconut_where_ks_1 = _keys(m)  #409 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_1[_bisect.bisect_right(_coconut_where_ks_1, k):][:1])  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGT)  #403 (line in Coconut source)


@_coconut_tco  #412 (line in Coconut source)
def lookupLE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #412 (line in Coconut source)
    """
    lookupLE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #415 (line in Coconut source)
    _coconut_where_ks_2 = _keys(m)  #417 (line in Coconut source)


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_2[:_bisect.bisect_right(_coconut_where_ks_2, k)][-1:])  #416 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLE)  #412 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def lookupGE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #420 (line in Coconut source)
    """
    lookupGE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #423 (line in Coconut source)
    _coconut_where_ks_3 = _keys(m)  #425 (line in Coconut source)


    # Combination:


    return _coconut_tail_call_of(_lookup_by)(m, _coconut_where_ks_3[_bisect.bisect_left(_coconut_where_ks_3, k):][:1])  #424 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGE)  #420 (line in Coconut source)


@_coconut_tco  #431 (line in Coconut source)
def union(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #431 (line in Coconut source)
    """
    union :: Ord k => Map k a -> Map k a -> Map k a
    -- left-biased
    """  #435 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((flatten)(_coconut_lazy_list(_coconut_func() for _coconut_func in (lambda: m2.items(), lambda: m1.items()))))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #431 (line in Coconut source)


@_coconut_tco  #439 (line in Coconut source)
def unionWith(  #439 (line in Coconut source)
    func: _coconut.typing.Callable[[V, V], V],  #440 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #441 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #442 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #443 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(unionWithKey)(lambda _, x, y: func(x, y), m1, m2)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #439 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def unionWithKey(  #450 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, V], V],  #451 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #452 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #453 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #454 (line in Coconut source)
    """
    unionWithKey :: Ord k => (k -> a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #457 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((  #458 (line in Coconut source)
            k,  #460 (line in Coconut source)
            func(k, m1[k], m2[k]) if k in m1 and k in m2 else m1[k] if k in m1 else m2[  #461 (line in Coconut source)
                k])  #462 (line in Coconut source)
        for k in set(m1) | set(m2)))  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #450 (line in Coconut source)


@_coconut_tco  #469 (line in Coconut source)
def unions(ms: _coconut.typing.Iterable[T.Mapping[T.Any, V]]) -> T.Mapping[T.Any, V]:  #469 (line in Coconut source)
    """
    unions :: (Foldable f, Ord k) => f (Map k a) -> Map k a
    """  #472 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))(  #473 (line in Coconut source)
        (reduce)(union, ms, T.cast(T.Mapping[T.Any, V], empty)))  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #469 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def unionsWith(func: _coconut.typing.Callable[[V, V], V], ms: _coconut.typing.Iterable[T.Mapping[T.Any, V]]) -> T.Mapping[T.Any, V]:  #480 (line in Coconut source)
    """
    unionsWith :: (Foldable f, Ord k) => (a -> a -> a) -> f (Map k a) -> Map k a
    """  #483 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))(  #484 (line in Coconut source)
        (reduce)(_coconut_partial(unionWith, func), ms, T.cast(T.Mapping[T.Any, V], empty)))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #480 (line in Coconut source)


def difference(  #491 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #492 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #493 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #494 (line in Coconut source)
    """
    difference :: Ord k => Map k a -> Map k b -> Map k a
    (\\\\) = difference
    """  #498 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m1.items() if k not in m2})  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #491 (line in Coconut source)


@_coconut_tco  #502 (line in Coconut source)
def differenceWith(  #502 (line in Coconut source)
    func: _coconut.typing.Callable[[V, W], Maybe[V]],  #503 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #504 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #505 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #506 (line in Coconut source)
    """
    differenceWith :: Ord k => (a -> b -> Maybe a) -> Map k a -> Map k b -> Map k a
    """  #509 (line in Coconut source)
    return _coconut_tail_call_of(differenceWithKey)(lambda _, v, w: func(v, w), m1, m2)  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWith)  #502 (line in Coconut source)


@_coconut_tco  #513 (line in Coconut source)
def differenceWithKey(  #513 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, W], Maybe[V]],  #514 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #515 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #516 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #517 (line in Coconut source)
    """
    differenceWithKey :: Ord k => (k -> a -> b -> Maybe a) -> Map k a -> Map k b -> Map k a
    -- the keys in both maps get the value func gives, or are dropped
    """  #521 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybeWithKey)(lambda k, v: func(k, v, m2[k]) if k in m2 else Just(v), m1)  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWithKey)  #513 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def symmetricDifference(  #525 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #526 (line in Coconut source)
    m2: T.Mapping[T.Any, V]  #527 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #528 (line in Coconut source)
    """
    symmetricDifference :: Ord k => Map k a -> Map k a -> Map k a
    -- the entries whose keys are in exactly one of the maps
    """  #532 (line in Coconut source)
    return _coconut_tail_call_of(union)(difference(m1, m2), difference(m2, m1))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(symmetricDifference)  #525 (line in Coconut source)


def intersection(  #536 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #537 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #538 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #539 (line in Coconut source)
    """
    intersection :: Ord k => Map k a -> Map k b -> Map k a
    """  #542 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m1.items() if k in m2})  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #536 (line in Coconut source)


def intersectionWith(  #546 (line in Coconut source)
    func: _coconut.typing.Callable[[V, W], T.Any],  #547 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #548 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #549 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #550 (line in Coconut source)
    """
    intersectionWith :: Ord k => (a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #553 (line in Coconut source)
    return _coconut_frozendict({k: func(v, m2[k]) for k, v in m1.items() if k in m2})  #554 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #546 (line in Coconut source)


def withoutKeys(  #557 (line in Coconut source)
    m: T.Mapping[T.Any, V],  #558 (line in Coconut source)
    keys: T.Container[T.Any]  #559 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #560 (line in Coconut source)
    """
    withoutKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #563 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if k not in keys})  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutKeys)  #557 (line in Coconut source)


def restrictKeys(  #567 (line in Coconut source)
    m: T.Mapping[T.Any, V],  #568 (line in Coconut source)
    keys: T.Container[T.Any]  #569 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #570 (line in Coconut source)
    """
    restrictKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #573 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if k in keys})  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrictKeys)  #567 (line in Coconut source)


def disjoint(m1: T.Mapping[T.Any, T.Any], m2: T.Mapping[T.Any, T.Any]) -> bool:  #577 (line in Coconut source)
    """
    disjoint :: Ord k => Map k a -> Map k b -> Bool
    """  #580 (line in Coconut source)
    return not any((k in m2 for k in m1))  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #577 (line in Coconut source)


def isSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #584 (line in Coconut source)
    """
    isSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #587 (line in Coconut source)
    return all((k in m2 and m2[k] == v for k, v in m1.items()))  #588 (line in Coconut source)


# Traversal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOf)  #584 (line in Coconut source)


def map(func: _coconut.typing.Callable[[V], W], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #594 (line in Coconut source)
    """
    map :: (a -> b) -> Map k a -> Map k b
    """  #597 (line in Coconut source)
    return _coconut_frozendict({k: func(v) for k, v in m.items()})  #598 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #594 (line in Coconut source)


def mapWithKey(func: _coconut.typing.Callable[[T.Any, V], W], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #601 (line in Coconut source)
    """
    mapWithKey :: (k -> a -> b) -> Map k a -> Map k b
    """  #604 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v) for k, v in m.items()})  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #601 (line in Coconut source)


@_coconut_tco  #608 (line in Coconut source)
def mapKeys(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #608 (line in Coconut source)
    """
    mapKeys :: Ord k2 => (k1 -> k2) -> Map k1 a -> Map k2 a
    -- if func maps two keys to the same key, the greater original key wins
    """  #612 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((func(k), m[k]) for k in _keys(m)))  #613 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeys)  #608 (line in Coconut source)


@_coconut_tco  #616 (line in Coconut source)
def mapKeysWith(  #616 (line in Coconut source)
    combine: _coconut.typing.Callable[[V, V], V],  #617 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #618 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #619 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #620 (line in Coconut source)
    """
    mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> Map k1 a -> Map k2 a
    """  #623 (line in Coconut source)
    return _coconut_tail_call_of(fromListWith)(combine, [(func(k), m[k]) for k in _keys(m)])  #624 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysWith)  #616 (line in Coconut source)


@_coconut_tco  #627 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #627 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> Map k a -> t (Map k b)
    """  #630 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0:  #631 (line in Coconut source)
        lambda acc, k: liftA2(_coconut_partial(_with_key, k), acc, func(k, m[k])), 2:  #632 (line in Coconut source)
        pure(_coconut_frozendict())}, 3, ())))(  #634 (line in Coconut source)
        _keys(m))  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #627 (line in Coconut source)


@_coconut_tco  #638 (line in Coconut source)
def traverseMaybeWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #638 (line in Coconut source)
    """
    traverseMaybeWithKey :: Applicative f => (k -> a -> f (Maybe b)) -> Map k a -> f (Map k b)
    """  #641 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_justs, traverseWithKey(func, m))  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMaybeWithKey)  #638 (line in Coconut source)


def _with_key(k: T.Any, d: T.Any, v: T.Any) -> T.Mapping[T.Any, T.Any]:  #645 (line in Coconut source)
    return d | {k: v}  #645 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #645 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def mapAccum(  #648 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V],  #649 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any, W])],  #652 (line in Coconut source)
    acc: T.Any,  #650 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #651 (line in Coconut source)
    _coconut.typing.Tuple[T.Any,  #649 (line in Coconut source)
    T.Mapping[T.Any, W]]):  #652 (line in Coconut source)
    """
    mapAccum :: (a -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #655 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumWithKey)(lambda a, _, v: func(a, v), acc, m)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #648 (line in Coconut source)


@_coconut_tco  #659 (line in Coconut source)
def mapAccumWithKey(  #659 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, V],  #660 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any, W])],  #663 (line in Coconut source)
    acc: T.Any,  #661 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #662 (line in Coconut source)
    _coconut.typing.Tuple[T.Any,  #660 (line in Coconut source)
    T.Mapping[T.Any, W]]):  #663 (line in Coconut source)
    """
    mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #666 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, _coconut_frozendict())}, 3, ())))(_keys(m))  #667 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWithKey)  #659 (line in Coconut source)


def _accum_step(  #670 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, V],  #671 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any, W])],  #675 (line in Coconut source)
    m: T.Mapping[T.Any, V],  #672 (line in Coconut source)
    state: (_coconut.typing.Tuple[T.Any, T.Any]),  #673 (line in Coconut source)
    k: T.Any) -> (  #674 (line in Coconut source)
    _coconut.typing.Tuple[T.Any,  #671 (line in Coconut source)
    T.Mapping[T.Any, W]]):  #675 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_d_1 = state  #677 (line in Coconut source)
    _coconut_where_new_a_0, _coconut_where_w_0 = func(_coconut_where_a_0, k, m[k])  #678 (line in Coconut source)


    return (_coconut_where_new_a_0, _coconut_where_d_1 | {k: _coconut_where_w_0})  #676 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accum_step)  #670 (line in Coconut source)


@_coconut_tco  #681 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[V], Maybe[W]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #681 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Map k a -> Map k b
    """  #684 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybeWithKey)(lambda _, v: func(v), m)  #685 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #681 (line in Coconut source)


def mapMaybeWithKey(  #688 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[W]],  #689 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #690 (line in Coconut source)
    ) -> T.Mapping[T.Any, W]:  #691 (line in Coconut source)
    """
    mapMaybeWithKey :: (k -> a -> Maybe b) -> Map k a -> Map k b
    """  #694 (line in Coconut source)
    return _coconut_frozendict({k: mw.x for k, v in m.items() for mw in (func(k, v),) if (isinstance)(mw, Just)})  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeWithKey)  #688 (line in Coconut source)


@_coconut_tco  #698 (line in Coconut source)
def mapEither(  #698 (line in Coconut source)
    func: _coconut.typing.Callable[[V], Either],  #699 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #700 (line in Coconut source)
    _coconut.typing.Tuple[T.Mapping[T.Any, T.Any], T.Mapping[T.Any, T.Any]]):  #701 (line in Coconut source)
    """
    mapEither :: (a -> Either b c) -> Map k a -> (Map k b, Map k c)
    """  #704 (line in Coconut source)
    return _coconut_tail_call_of(mapEitherWithKey)(lambda _, v: func(v), m)  #705 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #698 (line in Coconut source)


def mapEitherWithKey(  #708 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Either],  #709 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #710 (line in Coconut source)
    _coconut.typing.Tuple[T.Mapping[T.Any, T.Any], T.Mapping[T.Any, T.Any]]):  #711 (line in Coconut source)
    """
    mapEitherWithKey :: (k -> a -> Either b c) -> Map k a -> (Map k b, Map k c)
    """  #714 (line in Coconut source)
    _coconut_where_results_0 = [(k, func(k, v)) for k, v in m.items()]  #719 (line in Coconut source)


    return (  #715 (line in Coconut source)
        _coconut_frozendict({k: e.x for k, e in _coconut_where_results_0 if (isinstance)(e, Left)}),  #716 (line in Coconut source)
        _coconut_frozendict({k: e.x for k, e in _coconut_where_results_0 if (isinstance)(e, Right)}))  #717 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEitherWithKey)  #708 (line in Coconut source)


@_coconut_tco  #722 (line in Coconut source)
def mergeWithKey(  #722 (line in Coconut source)
    combine: _coconut.typing.Callable[[T.Any, T.Any, T.Any], Maybe],  #723 (line in Coconut source)
    only1: _coconut.typing.Callable[[T.Mapping[T.Any, T.Any]], T.Mapping[T.Any, T.Any]],  #724 (line in Coconut source)
    only2: _coconut.typing.Callable[[T.Mapping[T.Any, T.Any]], T.Mapping[T.Any, T.Any]],  #725 (line in Coconut source)
    m1: T.Mapping[T.Any, T.Any],  #726 (line in Coconut source)
    m2: T.Mapping[T.Any, T.Any]  #727 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #728 (line in Coconut source)
    """
    mergeWithKey :: Ord k => (k -> a -> b -> Maybe c) -> (Map k a -> Map k c) -> (Map k b -> Map k c) -> Map k a -> Map k b -> Map k c
    -- combines the keys in both maps with combine (dropping those it gives
    --  Nothing for), and the keys in only one with only1 or only2
    """  #733 (line in Coconut source)
    return _coconut_tail_call_of(unions)([  #734 (line in Coconut source)
        mapMaybeWithKey(lambda k, v: combine(k, v, m2[k]), intersection(m1, m2)),  #735 (line in Coconut source)
        only1(difference(m1, m2)),  #736 (line in Coconut source)
        only2(difference(m2, m1))])  #737 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeWithKey)  #722 (line in Coconut source)


@_coconut_tco  #741 (line in Coconut source)
def compose(  #741 (line in Coconut source)
    bc: T.Mapping[T.Any, V],  #742 (line in Coconut source)
    ab: T.Mapping[T.Any, T.Any]  #743 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #744 (line in Coconut source)
    """
    compose :: Ord b => Map b c -> Map a b -> Map a c
    -- the map that looks a key up in ab, then the result in bc
    """  #748 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(_coconut_complex_partial(lookup, {1: bc}, 2, ()), ab)  #749 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #741 (line in Coconut source)


def foldr(func: _coconut.typing.Callable[[V, T.Any], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #755 (line in Coconut source)
    """
    foldr :: (a -> b -> b) -> b -> Map k a -> b
    """  #758 (line in Coconut source)
    return (reduce)(lambda acc, k: func(m[k], acc), reversed(_keys(m)), z)  #759 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #755 (line in Coconut source)


def foldl(func: _coconut.typing.Callable[[T.Any, V], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #762 (line in Coconut source)
    """
    foldl :: (a -> b -> a) -> a -> Map k b -> a
    """  #765 (line in Coconut source)
    return (reduce)(lambda acc, k: func(acc, m[k]), _keys(m), z)  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #762 (line in Coconut source)


def foldrWithKey(  #769 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, T.Any], T.Any],  #770 (line in Coconut source)
    z: T.Any,  #771 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #772 (line in Coconut source)
    ) -> T.Any:  #773 (line in Coconut source)
    """
    foldrWithKey :: (k -> a -> b -> b) -> b -> Map k a -> b
    """  #776 (line in Coconut source)
    return (reduce)(lambda acc, k: func(k, m[k], acc), reversed(_keys(m)), z)  #777 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithKey)  #769 (line in Coconut source)


def foldlWithKey(  #780 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, V], T.Any],  #781 (line in Coconut source)
    z: T.Any,  #782 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #783 (line in Coconut source)
    ) -> T.Any:  #784 (line in Coconut source)
    """
    foldlWithKey :: (a -> k -> b -> a) -> a -> Map k b -> a
    """  #787 (line in Coconut source)
    return (reduce)(lambda acc, k: func(acc, k, m[k]), _keys(m), z)  #788 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKey)  #780 (line in Coconut source)


@_coconut_tco  #791 (line in Coconut source)
def foldMapWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #791 (line in Coconut source)
    """
    foldMapWithKey :: Monoid m => (k -> a -> m) -> Map k a -> m
    """  #794 (line in Coconut source)
    return _coconut_tail_call_of(foldrWithKey)(lambda k, v, acc: mappend(func(k, v), acc), mempty, m)  #795 (line in Coconut source)


# Conversion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithKey)  #791 (line in Coconut source)


def elems(m: T.Mapping[T.Any, V]) -> T.List[V]:  #801 (line in Coconut source)
    """
    elems :: Map k a -> [a]
    -- in ascending key order
    """  #805 (line in Coconut source)
    return [m[k] for k in _keys(m)]  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #801 (line in Coconut source)


@_coconut_tco  #809 (line in Coconut source)
def keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #809 (line in Coconut source)
    """
    keys :: Map k a -> [k]
    -- in ascending order
    """  #813 (line in Coconut source)
    return _coconut_tail_call_of(_keys)(m)  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #809 (line in Coconut source)


def keysSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #817 (line in Coconut source)
    """
    keysSet :: Map k a -> Set k
    """  #820 (line in Coconut source)
    return frozenset(m)  #821 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #817 (line in Coconut source)


def toList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #824 (line in Coconut source)
    """
    toList :: Map k a -> [(k, a)]
    -- in ascending key order
    """  #828 (line in Coconut source)
    return [(k, m[k]) for k in _keys(m)]  #829 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #824 (line in Coconut source)


assocs = toList  #832 (line in Coconut source)
toAscList = toList  #833 (line in Coconut source)


def toDescList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #836 (line in Coconut source)
    """
    toDescList :: Map k a -> [(k, a)]
    """  #839 (line in Coconut source)
    return toList(m)[::-1]  #840 (line in Coconut source)


# Filter:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #836 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #846 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Map k a -> Map k a
    """  #849 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(v)})  #850 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #846 (line in Coconut source)


def filterWithKey(  #853 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any, V], bool],  #854 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #855 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #856 (line in Coconut source)
    """
    filterWithKey :: (k -> a -> Bool) -> Map k a -> Map k a
    """  #859 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(k, v)})  #860 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #853 (line in Coconut source)


def filterKeys(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #863 (line in Coconut source)
    """
    filterKeys :: (k -> Bool) -> Map k a -> Map k a
    """  #866 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(k)})  #867 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterKeys)  #863 (line in Coconut source)


def partition(  #870 (line in Coconut source)
    pred: _coconut.typing.Callable[[V], bool],  #871 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #872 (line in Coconut source)
    _coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #873 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #876 (line in Coconut source)
    return (filter(pred, m), filter(lambda v: not pred(v), m))  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #870 (line in Coconut source)


def partitionWithKey(  #880 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any, V], bool],  #881 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #882 (line in Coconut source)
    _coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #883 (line in Coconut source)
    """
    partitionWithKey :: (k -> a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #886 (line in Coconut source)
    return (filterWithKey(pred, m), filterWithKey(lambda k, v: not pred(k, v), m))  #887 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWithKey)  #880 (line in Coconut source)


def split(  #890 (line in Coconut source)
    k: T.Any,  #891 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #892 (line in Coconut source)
    _coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #893 (line in Coconut source)
    """
    split :: Ord k => k -> Map k a -> (Map k a, Map k a)
    -- the keys smaller than k, and the keys larger than k
    """  #897 (line in Coconut source)
    return (filterWithKey(lambda key, _: key < k, m), filterWithKey(lambda key, _: key > k, m))  # type: ignore  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #890 (line in Coconut source)


def splitLookup(  #901 (line in Coconut source)
    k: T.Any,  #902 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #903 (line in Coconut source)
    _coconut.typing.Tuple[T.Mapping[T.Any, V], Maybe[V], T.Mapping[T.Any, V]]):  #904 (line in Coconut source)
    """
    splitLookup :: Ord k => k -> Map k a -> (Map k a, Maybe a, Map k a)
    """  #907 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = split(k, m)  #909 (line in Coconut source)


    # Indexed:


    return (_coconut_where_lo_0, lookup(k, m), _coconut_where_hi_0)  #908 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLookup)  #901 (line in Coconut source)


@_coconut_tco  #915 (line in Coconut source)
def lookupIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[int]:  #915 (line in Coconut source)
    """
    lookupIndex :: Ord k => k -> Map k a -> Maybe Int
    """  #918 (line in Coconut source)
    if k in m:  #919 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_keys(m).index(k))  #919 (line in Coconut source)
    return nothing  #919 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupIndex)  #915 (line in Coconut source)


@_coconut_tco  #922 (line in Coconut source)
def findIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> int:  #922 (line in Coconut source)
    """
    findIndex :: Ord k => k -> Map k a -> Int
    """  #925 (line in Coconut source)
    if k in m:  #926 (line in Coconut source)
        return _coconut_tail_call_of(_keys(m).index)(k)  #926 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findIndex: element is not in the map")  #926 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #922 (line in Coconut source)


@_coconut_tco  #929 (line in Coconut source)
def elemAt(i: int, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #929 (line in Coconut source)
    """
    elemAt :: Int -> Map k a -> (k, a)
    """  #932 (line in Coconut source)
    if 0 <= i < len(m):  #933 (line in Coconut source)
        return toList(m)[i]  #933 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.elemAt: index out of range")  #933 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #929 (line in Coconut source)


@_coconut_tco  #936 (line in Coconut source)
def take(n: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #936 (line in Coconut source)
    """
    take :: Int -> Map k a -> Map k a
    """  #939 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(toList(m)[:max(n, 0)])  #940 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #936 (line in Coconut source)


@_coconut_tco  #943 (line in Coconut source)
def drop(n: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #943 (line in Coconut source)
    """
    drop :: Int -> Map k a -> Map k a
    """  #946 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(toList(m)[max(n, 0):])  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #943 (line in Coconut source)


def splitAt(  #950 (line in Coconut source)
    n: int,  #951 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #952 (line in Coconut source)
    _coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #953 (line in Coconut source)
    """
    splitAt :: Int -> Map k a -> (Map k a, Map k a)
    """  #956 (line in Coconut source)
    return (take(n, m), drop(n, m))  #957 (line in Coconut source)


# Min/Max:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #950 (line in Coconut source)


@_coconut_tco  #963 (line in Coconut source)
def lookupMin(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #963 (line in Coconut source)
    """
    lookupMin :: Map k a -> Maybe (k, a)
    """  #966 (line in Coconut source)
    _coconut_where_k_0 = min(m) if m else None  #968 (line in Coconut source)


    if m:  #967 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_k_0, m[_coconut_where_k_0]))  #967 (line in Coconut source)
    return nothing  #967 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMin)  #963 (line in Coconut source)


@_coconut_tco  #971 (line in Coconut source)
def lookupMax(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #971 (line in Coconut source)
    """
    lookupMax :: Map k a -> Maybe (k, a)
    """  #974 (line in Coconut source)
    _coconut_where_k_1 = max(m) if m else None  #976 (line in Coconut source)


    if m:  #975 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_k_1, m[_coconut_where_k_1]))  #975 (line in Coconut source)
    return nothing  #975 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMax)  #971 (line in Coconut source)


@_coconut_tco  #979 (line in Coconut source)
def findMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #979 (line in Coconut source)
    """
    findMin :: Map k a -> (k, a)
    """  #982 (line in Coconut source)
    _coconut_where_k_2 = min(m) if m else None  #984 (line in Coconut source)


    if m:  #983 (line in Coconut source)
        return (_coconut_where_k_2, m[_coconut_where_k_2])  #983 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findMin: empty map has no minimal element")  #983 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #979 (line in Coconut source)


@_coconut_tco  #987 (line in Coconut source)
def findMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #987 (line in Coconut source)
    """
    findMax :: Map k a -> (k, a)
    """  #990 (line in Coconut source)
    _coconut_where_k_3 = max(m) if m else None  #992 (line in Coconut source)


    if m:  #991 (line in Coconut source)
        return (_coconut_where_k_3, m[_coconut_where_k_3])  #991 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findMax: empty map has no maximal element")  #991 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #987 (line in Coconut source)


@_coconut_tco  #995 (line in Coconut source)
def deleteMin(m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #995 (line in Coconut source)
    """
    deleteMin :: Map k a -> Map k a
    """  #998 (line in Coconut source)
    if m:  #999 (line in Coconut source)
        return _coconut_tail_call_of(delete)(min(m), m)  #999 (line in Coconut source)
    return empty  #999 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #995 (line in Coconut source)


@_coconut_tco  #1002 (line in Coconut source)
def deleteMax(m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1002 (line in Coconut source)
    """
    deleteMax :: Map k a -> Map k a
    """  #1005 (line in Coconut source)
    if m:  #1006 (line in Coconut source)
        return _coconut_tail_call_of(delete)(max(m), m)  #1006 (line in Coconut source)
    return empty  #1006 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #1002 (line in Coconut source)


@_coconut_tco  #1009 (line in Coconut source)
def minViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]])]:  #1009 (line in Coconut source)
    """
    minViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #1012 (line in Coconut source)
    if m:  #1013 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(m), deleteMin(m)))  #1013 (line in Coconut source)
    return nothing  #1013 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minViewWithKey)  #1009 (line in Coconut source)


@_coconut_tco  #1016 (line in Coconut source)
def maxViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]])]:  #1016 (line in Coconut source)
    """
    maxViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #1019 (line in Coconut source)
    if m:  #1020 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(m), deleteMax(m)))  #1020 (line in Coconut source)
    return nothing  #1020 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxViewWithKey)  #1016 (line in Coconut source)


@_coconut_tco  #1023 (line in Coconut source)
def minView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #1023 (line in Coconut source)
    """
    minView :: Map k a -> Maybe (a, Map k a)
    """  #1026 (line in Coconut source)
    if m:  #1027 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(m)[1], deleteMin(m)))  #1027 (line in Coconut source)
    return nothing  #1027 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #1023 (line in Coconut source)


@_coconut_tco  #1030 (line in Coconut source)
def maxView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #1030 (line in Coconut source)
    """
    maxView :: Map k a -> Maybe (a, Map k a)
    """  #1033 (line in Coconut source)
    if m:  #1034 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(m)[1], deleteMax(m)))  #1034 (line in Coconut source)
    return nothing  #1034 (line in Coconut source)


# More of containers' API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #1030 (line in Coconut source)


@_coconut_tco  #1040 (line in Coconut source)
def updateWithKey(  #1040 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #1041 (line in Coconut source)
    k: T.Any,  #1042 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1043 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1044 (line in Coconut source)
    """
    updateWithKey :: Ord k => (k -> a -> Maybe a) -> k -> Map k a -> Map k a
    """  #1047 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(func, k), k, m)  #1048 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKey)  #1040 (line in Coconut source)


def intersectionWithKey(  #1051 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V, W], T.Any],  #1052 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #1053 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #1054 (line in Coconut source)
    ) -> T.Mapping[T.Any, T.Any]:  #1055 (line in Coconut source)
    """
    intersectionWithKey :: Ord k => (k -> a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #1058 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v, m2[k]) for k, v in m1.items() if k in m2})  #1059 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWithKey)  #1051 (line in Coconut source)


@_coconut_tco  #1062 (line in Coconut source)
def mapAccumRWithKey(  #1062 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, V],  #1063 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any, W])],  #1066 (line in Coconut source)
    acc: T.Any,  #1064 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #1065 (line in Coconut source)
    _coconut.typing.Tuple[T.Any,  #1063 (line in Coconut source)
    T.Mapping[T.Any, W]]):  #1066 (line in Coconut source)
    """
    mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    -- mapAccumWithKey from the largest key down
    """  #1070 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #1071 (line in Coconut source)
    def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1071 (line in Coconut source)
        if TYPE_CHECKING:  #1071 (line in Coconut source)
            _coconut_match_set_name_a = _coconut.unmatched  #1071 (line in Coconut source)
            _coconut_match_set_name_d = _coconut.unmatched  #1071 (line in Coconut source)
            a = _coconut.unmatched  #1074 (line in Coconut source)
            d = _coconut.unmatched  #1074 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1074 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1071 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #1071 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, d))', _coconut_match_args, _coconut_match_kwargs)  #1071 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_match_args[0]  #1071 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_12, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_12) == 2)):  #1071 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, d))', _coconut_match_args, _coconut_match_kwargs)  #1071 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_match_temp_12[0]  #1071 (line in Coconut source)
        _coconut_match_set_name_d = _coconut_match_temp_12[1]  #1071 (line in Coconut source)
        if _coconut_match_kwargs:  #1071 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((a, d))', _coconut_match_args, _coconut_match_kwargs)  #1071 (line in Coconut source)
        a = _coconut_match_set_name_a  #1071 (line in Coconut source)
        d = _coconut_match_set_name_d  #1071 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_12, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_12, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)):  #1071 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, d))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1071 (line in Coconut source)
        return (a, _sorted_dict(d.items()))  #1074 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))(  #1071 (line in Coconut source)
        (_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, _coconut_frozendict())}, 3, ()))(  #1073 (line in Coconut source)
        reversed(_keys(m))))  #1072 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumRWithKey)  #1062 (line in Coconut source)


mapKeysMonotonic = mapKeys  #1078 (line in Coconut source)


@_coconut_tco  #1081 (line in Coconut source)
def mapAssocsMonotonic(  #1081 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V],  #1082 (line in Coconut source)
    (_coconut.typing.Tuple[T.Any, W])],  #1084 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1083 (line in Coconut source)
    ) -> T.Mapping[T.Any, W]:  #1084 (line in Coconut source)
    """
    mapAssocsMonotonic :: (k1 -> a1 -> (k2, a2)) -> Map k1 a1 -> Map k2 a2
    -- (func doesn't need to be monotonic here)
    """  #1088 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((func(k, v) for k, v in toList(m)))  #1089 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAssocsMonotonic)  #1081 (line in Coconut source)


foldr_ = foldr  # foldr' (evaluation is already strict)  #1092 (line in Coconut source)
foldl_ = foldl  # foldl'  #1093 (line in Coconut source)
foldrWithKey_ = foldrWithKey  # foldrWithKey'  #1094 (line in Coconut source)
foldlWithKey_ = foldlWithKey  # foldlWithKey'  #1095 (line in Coconut source)


def isSubmapOfBy(  #1098 (line in Coconut source)
    eq: _coconut.typing.Callable[[V, W], bool],  #1099 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #1100 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #1101 (line in Coconut source)
    ) -> bool:  #1102 (line in Coconut source)
    """
    isSubmapOfBy :: Ord k => (a -> b -> Bool) -> Map k a -> Map k b -> Bool
    """  #1105 (line in Coconut source)
    return all((k in m2 and eq(v, m2[k]) for k, v in m1.items()))  #1106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOfBy)  #1098 (line in Coconut source)


@_coconut_tco  #1109 (line in Coconut source)
def isProperSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #1109 (line in Coconut source)
    """
    isProperSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #1112 (line in Coconut source)
    if TYPE_CHECKING:  #1113 (line in Coconut source)
        return len(m1) < len(m2) and isSubmapOf(m1, m2)  #1113 (line in Coconut source)
    else:  #1113 (line in Coconut source)
        _coconut_tail_operand_0 = len(m1) < len(m2)  #1113 (line in Coconut source)
        if not _coconut_tail_operand_0:  #1113 (line in Coconut source)
            return _coconut_tail_operand_0  #1113 (line in Coconut source)
        return _coconut_tail_call_of(isSubmapOf)(m1, m2)  #1113 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOf)  #1109 (line in Coconut source)


@_coconut_tco  #1116 (line in Coconut source)
def isProperSubmapOfBy(  #1116 (line in Coconut source)
    eq: _coconut.typing.Callable[[V, W], bool],  #1117 (line in Coconut source)
    m1: T.Mapping[T.Any, V],  #1118 (line in Coconut source)
    m2: T.Mapping[T.Any, W]  #1119 (line in Coconut source)
    ) -> bool:  #1120 (line in Coconut source)
    """
    isProperSubmapOfBy :: Ord k => (a -> b -> Bool) -> Map k a -> Map k b -> Bool
    """  #1123 (line in Coconut source)
    if TYPE_CHECKING:  #1124 (line in Coconut source)
        return len(m1) < len(m2) and isSubmapOfBy(eq, m1, m2)  #1124 (line in Coconut source)
    else:  #1124 (line in Coconut source)
        _coconut_tail_operand_1 = len(m1) < len(m2)  #1124 (line in Coconut source)
        if not _coconut_tail_operand_1:  #1124 (line in Coconut source)
            return _coconut_tail_operand_1  #1124 (line in Coconut source)
        return _coconut_tail_call_of(isSubmapOfBy)(eq, m1, m2)  #1124 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOfBy)  #1116 (line in Coconut source)


@_coconut_tco  #1127 (line in Coconut source)
def compareSize(m: T.Mapping[T.Any, T.Any], n: int) -> Ordering:  #1127 (line in Coconut source)
    """
    compareSize :: Map k a -> Int -> Ordering
    """  #1130 (line in Coconut source)
    return _coconut_tail_call_of(compare)(len(m), n)  #1131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareSize)  #1127 (line in Coconut source)


def valid(m: T.Mapping[T.Any, T.Any]) -> bool:  #1134 (line in Coconut source)
    """
    valid :: Ord k => Map k a -> Bool
    -- whether the keys are in ascending order, as they are in every map
    --  made by this module
    """  #1139 (line in Coconut source)
    return list(m) == _keys(m)  #1140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(valid)  #1134 (line in Coconut source)


def spanAntitone(  #1143 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #1144 (line in Coconut source)
    m: T.Mapping[T.Any, V]) -> (  #1145 (line in Coconut source)
    _coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #1146 (line in Coconut source)
    """
    spanAntitone :: (k -> Bool) -> Map k a -> (Map k a, Map k a)
    -- splits where pred (true for a prefix of the keys) becomes false
    """  #1150 (line in Coconut source)
    _coconut_where_n_0 = (  #1152 (line in Coconut source)
        (len)(  #1156 (line in Coconut source)
        (tuple)(  #1155 (line in Coconut source)
        (takewhile)(pred,  #1154 (line in Coconut source)
        _keys(m)))))  #1153 (line in Coconut source)


    return (lambda items: (frozendict(items[:_coconut_where_n_0]), frozendict(items[_coconut_where_n_0:])))(toList(m))  #1151 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #1143 (line in Coconut source)


def takeWhileAntitone(  #1160 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #1161 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1162 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1163 (line in Coconut source)
    """
    takeWhileAntitone :: (k -> Bool) -> Map k a -> Map k a
    """  #1166 (line in Coconut source)
    return spanAntitone(pred, m)[0]  #1167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileAntitone)  #1160 (line in Coconut source)


def dropWhileAntitone(  #1170 (line in Coconut source)
    pred: _coconut.typing.Callable[[T.Any], bool],  #1171 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1172 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1173 (line in Coconut source)
    """
    dropWhileAntitone :: (k -> Bool) -> Map k a -> Map k a
    """  #1176 (line in Coconut source)
    return spanAntitone(pred, m)[1]  #1177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileAntitone)  #1170 (line in Coconut source)


def splitRoot(m: T.Mapping[T.Any, V]) -> T.List[T.Mapping[T.Any, V]]:  #1180 (line in Coconut source)
    """
    splitRoot :: Map k b -> [Map k b]
    -- the map split around its middle key (no pieces if it's empty)
    """  #1184 (line in Coconut source)
    _coconut_where_n_1 = len(m) // 2  #1186 (line in Coconut source)


    return [take(_coconut_where_n_1, m), take(1, drop(_coconut_where_n_1, m)), drop(_coconut_where_n_1 + 1, m)] if m else []  #1185 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #1180 (line in Coconut source)


@_coconut_tco  #1189 (line in Coconut source)
def updateAt(  #1189 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #1190 (line in Coconut source)
    i: int,  #1191 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1192 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1193 (line in Coconut source)
    """
    updateAt :: (k -> a -> Maybe a) -> Int -> Map k a -> Map k a
    """  #1196 (line in Coconut source)
    @_coconut_tco  #1197 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0')  #1197 (line in Coconut source)
    def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #1197 (line in Coconut source)
        if TYPE_CHECKING:  #1197 (line in Coconut source)
            _coconut_match_set_name_k = _coconut.unmatched  #1197 (line in Coconut source)
            _coconut_match_set_name_v = _coconut.unmatched  #1197 (line in Coconut source)
            k = _coconut.unmatched  #1197 (line in Coconut source)
            v = _coconut.unmatched  #1197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #1197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #1197 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #1197 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #1197 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_args[0]  #1197 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2)):  #1197 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #1197 (line in Coconut source)
        _coconut_match_set_name_k = _coconut_match_temp_13[0]  #1197 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_match_temp_13[1]  #1197 (line in Coconut source)
        if _coconut_match_kwargs:  #1197 (line in Coconut source)
            raise _coconut_FunctionMatchError('def ((k, v))', _coconut_match_args, _coconut_match_kwargs)  #1197 (line in Coconut source)
        k = _coconut_match_set_name_k  #1197 (line in Coconut source)
        v = _coconut_match_set_name_v  #1197 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #1197 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((k, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #1197 (line in Coconut source)
        return _coconut_tail_call_of(_set)(k, m, func(k, v))  #1197 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_1))(elemAt(i, m))  #1197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateAt)  #1189 (line in Coconut source)


@_coconut_tco  #1200 (line in Coconut source)
def deleteAt(i: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1200 (line in Coconut source)
    """
    deleteAt :: Int -> Map k a -> Map k a
    """  #1203 (line in Coconut source)
    return _coconut_tail_call_of(delete)(elemAt(i, m)[0], m)  #1204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #1200 (line in Coconut source)


@_coconut_tco  #1207 (line in Coconut source)
def deleteFindMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]]):  #1207 (line in Coconut source)
    """
    deleteFindMin :: Map k a -> ((k, a), Map k a)
    """  #1210 (line in Coconut source)
    if m:  #1213 (line in Coconut source)
        return (findMin(m), deleteMin(m))  #1212 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #1214 (line in Coconut source)
            "Map.deleteFindMin: can not return the minimal element of an empty map")  #1215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #1207 (line in Coconut source)


@_coconut_tco  #1220 (line in Coconut source)
def deleteFindMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]]):  #1220 (line in Coconut source)
    """
    deleteFindMax :: Map k a -> ((k, a), Map k a)
    """  #1223 (line in Coconut source)
    if m:  #1226 (line in Coconut source)
        return (findMax(m), deleteMax(m))  #1225 (line in Coconut source)
    return _coconut_tail_call_of(error)(  #1227 (line in Coconut source)
            "Map.deleteFindMax: can not return the maximal element of an empty map")  #1228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #1220 (line in Coconut source)


@_coconut_tco  #1233 (line in Coconut source)
def updateMinWithKey(  #1233 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #1234 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1235 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1236 (line in Coconut source)
    """
    updateMinWithKey :: (k -> a -> Maybe a) -> Map k a -> Map k a
    """  #1239 (line in Coconut source)
    if m:  #1240 (line in Coconut source)
        return _coconut_tail_call_of(updateAt)(func, 0, m)  #1240 (line in Coconut source)
    return m  #1240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMinWithKey)  #1233 (line in Coconut source)


@_coconut_tco  #1243 (line in Coconut source)
def updateMaxWithKey(  #1243 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, V], Maybe[V]],  #1244 (line in Coconut source)
    m: T.Mapping[T.Any, V]  #1245 (line in Coconut source)
    ) -> T.Mapping[T.Any, V]:  #1246 (line in Coconut source)
    """
    updateMaxWithKey :: (k -> a -> Maybe a) -> Map k a -> Map k a
    """  #1249 (line in Coconut source)
    if m:  #1250 (line in Coconut source)
        return _coconut_tail_call_of(updateAt)(func, len(m) - 1, m)  #1250 (line in Coconut source)
    return m  #1250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMaxWithKey)  #1243 (line in Coconut source)


@_coconut_tco  #1253 (line in Coconut source)
def updateMin(func: _coconut.typing.Callable[[V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1253 (line in Coconut source)
    """
    updateMin :: (a -> Maybe a) -> Map k a -> Map k a
    """  #1256 (line in Coconut source)
    return _coconut_tail_call_of(updateMinWithKey)(lambda _, v: func(v), m)  #1257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMin)  #1253 (line in Coconut source)


@_coconut_tco  #1260 (line in Coconut source)
def updateMax(func: _coconut.typing.Callable[[V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #1260 (line in Coconut source)
    """
    updateMax :: (a -> Maybe a) -> Map k a -> Map k a
    """  #1263 (line in Coconut source)
    return _coconut_tail_call_of(updateMaxWithKey)(lambda _, v: func(v), m)  #1264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMax)  #1260 (line in Coconut source)


def argSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #1267 (line in Coconut source)
    """
    argSet :: Map k a -> Set (Arg k a)
    """  #1270 (line in Coconut source)
    from prelude.Data.Semigroup import Arg  #1271 (line in Coconut source)
    return frozenset((Arg(k, v) for k, v in m.items()))  #1272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argSet)  #1267 (line in Coconut source)


__all__ = [  #1275 (line in Coconut source)
    "Map",  #1276 (line in Coconut source)
    "empty",  #1277 (line in Coconut source)
    "singleton",  #1278 (line in Coconut source)
    "fromList",  #1279 (line in Coconut source)
    "fromAscList",  #1280 (line in Coconut source)
    "fromDistinctAscList",  #1281 (line in Coconut source)
    "fromListWith",  #1282 (line in Coconut source)
    "fromListWithKey",  #1283 (line in Coconut source)
    "fromSet",  #1284 (line in Coconut source)
    "insert",  #1285 (line in Coconut source)
    "insertWith",  #1286 (line in Coconut source)
    "insertWithKey",  #1287 (line in Coconut source)
    "delete",  #1288 (line in Coconut source)
    "adjust",  #1289 (line in Coconut source)
    "adjustWithKey",  #1290 (line in Coconut source)
    "update",  #1291 (line in Coconut source)
    "alter",  #1292 (line in Coconut source)
    "alterF",  #1293 (line in Coconut source)
    "insertLookupWithKey",  #1294 (line in Coconut source)
    "updateLookupWithKey",  #1295 (line in Coconut source)
    "mapEither",  #1296 (line in Coconut source)
    "mapEitherWithKey",  #1297 (line in Coconut source)
    "mergeWithKey",  #1298 (line in Coconut source)
    "compose",  #1299 (line in Coconut source)
    "splitAt",  #1300 (line in Coconut source)
    "lookup",  #1301 (line in Coconut source)
    "index",  #1302 (line in Coconut source)
    "findWithDefault",  #1303 (line in Coconut source)
    "member",  #1304 (line in Coconut source)
    "notMember",  #1305 (line in Coconut source)
    "size",  #1306 (line in Coconut source)
    "null",  #1307 (line in Coconut source)
    "lookupLT",  #1308 (line in Coconut source)
    "lookupGT",  #1309 (line in Coconut source)
    "lookupLE",  #1310 (line in Coconut source)
    "lookupGE",  #1311 (line in Coconut source)
    "union",  #1312 (line in Coconut source)
    "unionWith",  #1313 (line in Coconut source)
    "unionWithKey",  #1314 (line in Coconut source)
    "unions",  #1315 (line in Coconut source)
    "unionsWith",  #1316 (line in Coconut source)
    "difference",  #1317 (line in Coconut source)
    "differenceWith",  #1318 (line in Coconut source)
    "intersection",  #1319 (line in Coconut source)
    "intersectionWith",  #1320 (line in Coconut source)
    "withoutKeys",  #1321 (line in Coconut source)
    "restrictKeys",  #1322 (line in Coconut source)
    "disjoint",  #1323 (line in Coconut source)
    "isSubmapOf",  #1324 (line in Coconut source)
    "map",  #1325 (line in Coconut source)
    "mapWithKey",  #1326 (line in Coconut source)
    "mapKeys",  #1327 (line in Coconut source)
    "mapKeysWith",  #1328 (line in Coconut source)
    "traverseWithKey",  #1329 (line in Coconut source)
    "mapAccum",  #1330 (line in Coconut source)
    "mapAccumWithKey",  #1331 (line in Coconut source)
    "mapMaybe",  #1332 (line in Coconut source)
    "mapMaybeWithKey",  #1333 (line in Coconut source)
    "foldr",  #1334 (line in Coconut source)
    "foldl",  #1335 (line in Coconut source)
    "foldrWithKey",  #1336 (line in Coconut source)
    "foldlWithKey",  #1337 (line in Coconut source)
    "foldMapWithKey",  #1338 (line in Coconut source)
    "elems",  #1339 (line in Coconut source)
    "keys",  #1340 (line in Coconut source)
    "keysSet",  #1341 (line in Coconut source)
    "toList",  #1342 (line in Coconut source)
    "assocs",  #1343 (line in Coconut source)
    "toAscList",  #1344 (line in Coconut source)
    "toDescList",  #1345 (line in Coconut source)
    "filter",  #1346 (line in Coconut source)
    "filterWithKey",  #1347 (line in Coconut source)
    "partition",  #1348 (line in Coconut source)
    "partitionWithKey",  #1349 (line in Coconut source)
    "split",  #1350 (line in Coconut source)
    "splitLookup",  #1351 (line in Coconut source)
    "lookupIndex",  #1352 (line in Coconut source)
    "findIndex",  #1353 (line in Coconut source)
    "elemAt",  #1354 (line in Coconut source)
    "take",  #1355 (line in Coconut source)
    "drop",  #1356 (line in Coconut source)
    "lookupMin",  #1357 (line in Coconut source)
    "lookupMax",  #1358 (line in Coconut source)
    "findMin",  #1359 (line in Coconut source)
    "findMax",  #1360 (line in Coconut source)
    "deleteMin",  #1361 (line in Coconut source)
    "deleteMax",  #1362 (line in Coconut source)
    "minViewWithKey",  #1363 (line in Coconut source)
    "maxViewWithKey",  #1364 (line in Coconut source)
    "minView",  #1365 (line in Coconut source)
    "maxView",  #1366 (line in Coconut source)
    "updateWithKey",  #1367 (line in Coconut source)
    "intersectionWithKey",  #1368 (line in Coconut source)
    "mapAccumRWithKey",  #1369 (line in Coconut source)
    "mapKeysMonotonic",  #1370 (line in Coconut source)
    "foldr_",  #1371 (line in Coconut source)
    "foldl_",  #1372 (line in Coconut source)
    "foldrWithKey_",  #1373 (line in Coconut source)
    "foldlWithKey_",  #1374 (line in Coconut source)
    "isSubmapOfBy",  #1375 (line in Coconut source)
    "isProperSubmapOf",  #1376 (line in Coconut source)
    "spanAntitone",  #1377 (line in Coconut source)
    "takeWhileAntitone",  #1378 (line in Coconut source)
    "dropWhileAntitone",  #1379 (line in Coconut source)
    "splitRoot",  #1380 (line in Coconut source)
    "updateAt",  #1381 (line in Coconut source)
    "deleteAt",  #1382 (line in Coconut source)
    "deleteFindMin",  #1383 (line in Coconut source)
    "deleteFindMax",  #1384 (line in Coconut source)
    "updateMinWithKey",  #1385 (line in Coconut source)
    "updateMaxWithKey",  #1386 (line in Coconut source)
    "updateMin",  #1387 (line in Coconut source)
    "updateMax",  #1388 (line in Coconut source)
    "argSet",  #1389 (line in Coconut source)
    "fromDescList",  #1390 (line in Coconut source)
    "fromDistinctDescList",  #1391 (line in Coconut source)
    "fromAscListWith",  #1392 (line in Coconut source)
    "fromDescListWith",  #1393 (line in Coconut source)
    "fromAscListWithKey",  #1394 (line in Coconut source)
    "fromDescListWithKey",  #1395 (line in Coconut source)
    "fromListUpsert",  #1396 (line in Coconut source)
    "fromAscListUpsert",  #1397 (line in Coconut source)
    "fromDescListUpsert",  #1398 (line in Coconut source)
    "fromSetMaybe",  #1399 (line in Coconut source)
    "fromSetA",  #1400 (line in Coconut source)
    "fromSetMaybeA",  #1401 (line in Coconut source)
    "fromArgSet",  #1402 (line in Coconut source)
    "upsert",  #1403 (line in Coconut source)
    "pop",  #1404 (line in Coconut source)
    "differenceWithKey",  #1405 (line in Coconut source)
    "symmetricDifference",  #1406 (line in Coconut source)
    "traverseMaybeWithKey",  #1407 (line in Coconut source)
    "filterKeys",  #1408 (line in Coconut source)
    "mapAssocsMonotonic",  #1409 (line in Coconut source)
    "isProperSubmapOfBy",  #1410 (line in Coconut source)
    "compareSize",  #1411 (line in Coconut source)
    "valid", "_coconut_op_U21", "_coconut_op_U21_U3f"]  #1412 (line in Coconut source)
