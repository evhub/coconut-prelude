#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xed060df4

# Compiled with Coconut version 3.3.1-post_dev12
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
_coconut_header_info = ('3.3.1-post_dev12', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.base.classes import mempty  #16 (line in Coconut source)
from prelude.base.classes import mappend  #16 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import liftA2  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)


_coconut_typevar_K_0 = _coconut.typing.TypeVar("_coconut_typevar_K_0", infer_variance=True)  #19 (line in Coconut source)
_coconut_typevar_V_0 = _coconut.typing.TypeVar("_coconut_typevar_V_0", infer_variance=True)  #19 (line in Coconut source)
if TYPE_CHECKING:  #19 (line in Coconut source)
    Map: _coconut.typing.TypeAlias = 'T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]'  #19 (line in Coconut source)
else:  #19 (line in Coconut source)
    Map = _coconut_type_alias('Map', 'T.Mapping[_coconut_typevar_K_0, _coconut_typevar_V_0]', _coconut.globals(), None, None, (_coconut_typevar_K_0, _coconut_typevar_V_0,))  #19 (line in Coconut source)


V = T.TypeVar("V")  #21 (line in Coconut source)
W = T.TypeVar("W")  #22 (line in Coconut source)


def _sorted_dict(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #25 (line in Coconut source)
    """A frozendict of items (later items win) in ascending key order."""  #26 (line in Coconut source)
    _coconut_where_d_0 = dict(items)  #28 (line in Coconut source)


    return _coconut_frozendict({k: _coconut_where_d_0[k] for k in sorted(_coconut_where_d_0)})  #27 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sorted_dict)  #25 (line in Coconut source)


def _keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #27 (line in Coconut source)
    return sorted(m)  #31 (line in Coconut source)


# Construction:

#: empty :: Map k a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_keys)  #31 (line in Coconut source)


empty: T.Mapping[T.Any, T.Any] = _coconut_frozendict()  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)


def singleton(k: T.Any, v: V) -> T.Mapping[T.Any, V]:  #40 (line in Coconut source)
    """
    singleton :: k -> a -> Map k a
    """  #43 (line in Coconut source)
    return _coconut_frozendict({k: v})  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(singleton)  #40 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def fromList(items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #47 (line in Coconut source)
    """
    fromList :: Ord k => [(k, a)] -> Map k a
    -- later values win for duplicate keys
    """  #51 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(items)  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromList)  #47 (line in Coconut source)


fromAscList = fromList  #55 (line in Coconut source)
fromDistinctAscList = fromList  #56 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def fromListWith(func: _coconut.typing.Callable[[V, V], V], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #59 (line in Coconut source)
    """
    fromListWith :: Ord k => (a -> a -> a) -> [(k, a)] -> Map k a
    -- func(new, old) combines duplicate keys
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of((_sorted_dict))(((collectby)(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1)), reduce_func=lambda old, new: func(new, old))).items())  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWith)  #59 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def fromListWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], items: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, V])]) -> T.Mapping[T.Any, V]:  #72 (line in Coconut source)
    """
    fromListWithKey :: Ord k => (k -> a -> a -> a) -> [(k, a)] -> Map k a
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((k, reduce(lambda old, new: func(k, new, old), vs)) for k, vs in collectby(_coconut.operator.itemgetter((0)), items, value_func=_coconut.operator.itemgetter((1))).items()))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromListWithKey)  #72 (line in Coconut source)


def fromSet(func: _coconut.typing.Callable[[T.Any], V], keys: _coconut.typing.Iterable[T.Any]) -> T.Mapping[T.Any, V]:  #82 (line in Coconut source)
    """
    fromSet :: (k -> a) -> Set k -> Map k a
    """  #85 (line in Coconut source)
    return _coconut_frozendict({k: func(k) for k in sorted(keys)})  #86 (line in Coconut source)


# Insertion and deletion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromSet)  #82 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def insert(k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #92 (line in Coconut source)
    """
    insert :: Ord k => k -> a -> Map k a -> Map k a
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: m.items(), lambda: [(k, v),]))))  #96 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insert)  #92 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def insertWith(func: _coconut.typing.Callable[[V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #99 (line in Coconut source)
    """
    insertWith :: Ord k => (a -> a -> a) -> k -> a -> Map k a -> Map k a
    -- inserts func(v, old) if k is already present
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(v, m[k]) if k in m else v, m)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWith)  #99 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def insertWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #107 (line in Coconut source)
    """
    insertWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> Map k a
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(insert)(k, func(k, v, m[k]) if k in m else v, m)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertWithKey)  #107 (line in Coconut source)


def delete(k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #114 (line in Coconut source)
    """
    delete :: Ord k => k -> Map k a -> Map k a
    """  #117 (line in Coconut source)
    return _coconut_frozendict({key: v for key, v in m.items() if key != k})  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(delete)  #114 (line in Coconut source)


def adjust(func: _coconut.typing.Callable[[V], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #121 (line in Coconut source)
    """
    adjust :: Ord k => (a -> a) -> k -> Map k a -> Map k a
    """  #124 (line in Coconut source)
    return _coconut_frozendict({key: func(v) if key == k else v for key, v in m.items()})  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjust)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def adjustWithKey(func: _coconut.typing.Callable[[T.Any, V], V], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #128 (line in Coconut source)
    """
    adjustWithKey :: Ord k => (k -> a -> a) -> k -> Map k a -> Map k a
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(adjust)(_coconut_partial(func, k), k, m)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adjustWithKey)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def update(func: _coconut.typing.Callable[[V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #135 (line in Coconut source)
    """
    update :: Ord k => (a -> Maybe a) -> k -> Map k a -> Map k a
    -- deletes k if func returns Nothing
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(alter)(lambda mv: func(mv.x) if (isinstance)(mv, Just) else nothing, k, m)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(update)  #135 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def alter(func: _coconut.typing.Callable[[Maybe[V]], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #143 (line in Coconut source)
    """
    alter :: Ord k => (Maybe a -> Maybe a) -> k -> Map k a -> Map k a
    -- func gets Just(the current value) or Nothing, and returns the new
    --  value or Nothing to delete k
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(_set)(k, m, func(lookup(k, m)))  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alter)  #143 (line in Coconut source)


if TYPE_CHECKING:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def _set(k: T.Any, m: T.Mapping[T.Any, V], mv: Maybe[V]) -> T.Mapping[T.Any, V]:  #152 (line in Coconut source)
        """Sets k to the value in mv, or deletes k if mv is Nothing."""  #152 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #152 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(k: T.Any, m: T.Mapping[T.Any, V], mv: Maybe[V]) -> None:  #152 (line in Coconut source)
        if _coconut.isinstance(mv, Just):  #152 (line in Coconut source)
            pass  #152 (line in Coconut source)
        elif _coconut.isinstance(mv, Nothing):  #152 (line in Coconut source)
            pass  #152 (line in Coconut source)
        else:  #152 (line in Coconut source)
            _coconut.match_must_be_total(mv)  #152 (line in Coconut source)

else:  #152 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    @_coconut_mark_as_match  #153 (line in Coconut source)
    def _set(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #152 (line in Coconut source)
        """Sets k to the value in mv, or deletes k if mv is Nothing."""  #152 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #152 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #152 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #152 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #152 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #152 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #152 (line in Coconut source)
        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #155 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #155 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                k = _coconut_sentinel  #155 (line in Coconut source)
                m = _coconut_sentinel  #155 (line in Coconut source)
                v = _coconut_sentinel  #155 (line in Coconut source)
            if (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #155 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #155 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2]  #155 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_0  #155 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_1  #155 (line in Coconut source)
                _coconut_match_temp_3 = Just  #155 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_2, _coconut_match_temp_3)):  #155 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut.getattr(_coconut_match_temp_3, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_3)  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                _coconut_match_check_0 = False  #155 (line in Coconut source)
                if not _coconut_match_check_0 and not TYPE_CHECKING:  #155 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #155 (line in Coconut source)
                    if _coconut_match_temp_4:  #155 (line in Coconut source)
                        if TYPE_CHECKING:  #155 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_temp_2  #155 (line in Coconut source)
                        else:  #155 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_tuple_getitem(_coconut_match_temp_2, _coconut_all_fields)  #155 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_5) >= 1:  #155 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_5[0]  #155 (line in Coconut source)
                            _coconut_match_temp_6 = (_coconut.len(_coconut_match_temp_5) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_2, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_5) <= _coconut.len(_coconut.getattr(_coconut_match_temp_2, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_2, "_coconut_data_defaults", {}) and _coconut_match_temp_5[i] == _coconut.getattr(_coconut_match_temp_2, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_2, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_2, "__match_args__") else _coconut.len(_coconut_match_temp_5) == 1  #155 (line in Coconut source)
                            if _coconut_match_temp_6:  #155 (line in Coconut source)
                                _coconut_match_check_0 = True  #155 (line in Coconut source)
                    if _coconut_match_check_0:  #155 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #155 (line in Coconut source)
                            v = _coconut_match_set_name_v  #155 (line in Coconut source)

                if not _coconut_match_check_0:  #155 (line in Coconut source)
                    if not _coconut_match_temp_4:  #155 (line in Coconut source)
                        if TYPE_CHECKING:  #155 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_2, Just)  #155 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_match_temp_2)  # type: _coconut.bool  #155 (line in Coconut source)
                        else:  #155 (line in Coconut source)
                            _coconut_match_temp_7 = _coconut_self_match(Just, _coconut_match_temp_2)  # type: _coconut.bool  #155 (line in Coconut source)
                        _coconut_match_check_0 = True  #155 (line in Coconut source)
                    if _coconut_match_check_0:  #155 (line in Coconut source)
                        _coconut_match_check_0 = False  #155 (line in Coconut source)
                        if not _coconut_match_check_0 and not TYPE_CHECKING:  #155 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #155 (line in Coconut source)
                            if _coconut_match_temp_7:  #155 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_2  #155 (line in Coconut source)
                                _coconut_match_check_0 = True  #155 (line in Coconut source)
                            if _coconut_match_check_0:  #155 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #155 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #155 (line in Coconut source)

                        if not _coconut_match_check_0:  #155 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #155 (line in Coconut source)
                            if not _coconut_match_temp_7:  #155 (line in Coconut source)
                                _coconut_match_temp_8 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #155 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_8, _coconut.tuple):  #155 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #155 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_8) < 1:  #155 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_8),))  #155 (line in Coconut source)
                                _coconut_match_temp_9 = _coconut.getattr(_coconut_match_temp_2, _coconut_match_temp_8[0], _coconut_sentinel)  #155 (line in Coconut source)
                                if _coconut_match_temp_9 is not _coconut_sentinel:  #155 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_9  #155 (line in Coconut source)
                                    _coconut_match_check_0 = True  #155 (line in Coconut source)
                            if _coconut_match_check_0:  #155 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #155 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #155 (line in Coconut source)




            if _coconut_match_check_0:  #155 (line in Coconut source)
                if _coconut_match_set_name_k is not _coconut_sentinel:  #155 (line in Coconut source)
                    k = _coconut_match_set_name_k  #155 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #155 (line in Coconut source)
                    m = _coconut_match_set_name_m  #155 (line in Coconut source)

            if _coconut_match_check_0:  #155 (line in Coconut source)

                    return _coconut_tail_call_of(insert)(k, v, m)  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs_store) and ("m" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[2], Nothing)):  #156 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #156 (line in Coconut source)
                if TYPE_CHECKING:  #156 (line in Coconut source)
                    k = _coconut_sentinel  #156 (line in Coconut source)
                    m = _coconut_sentinel  #156 (line in Coconut source)
                if (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #156 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #156 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #156 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[2]  #156 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_10  #156 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_11  #156 (line in Coconut source)
                    _coconut_match_temp_13 = Nothing  #156 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_12, _coconut_match_temp_13)):  #156 (line in Coconut source)
                        _coconut_match_temp_14 = _coconut.getattr(_coconut_match_temp_13, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_13)  #156 (line in Coconut source)
                        if not _coconut_match_kwargs:  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
                if _coconut_match_check_0:  #156 (line in Coconut source)
                    _coconut_match_check_0 = False  #156 (line in Coconut source)
                    if not _coconut_match_check_0 and not TYPE_CHECKING:  #156 (line in Coconut source)
                        if _coconut_match_temp_14:  #156 (line in Coconut source)
                            _coconut_match_temp_15 = (_coconut_tuple_len(_coconut_match_temp_12) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_12) <= _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_12, i) == _coconut.getattr(_coconut_match_temp_12, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_12, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_12, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_12) == 0  #156 (line in Coconut source)
                            if _coconut_match_temp_15:  #156 (line in Coconut source)
                                _coconut_match_check_0 = True  #156 (line in Coconut source)

                    if not _coconut_match_check_0:  #156 (line in Coconut source)
                        if not _coconut_match_temp_14:  #156 (line in Coconut source)
                            if TYPE_CHECKING:  #156 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_12, Nothing)  #156 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_self_match(Nothing, _coconut_match_temp_12)  # type: _coconut.bool  #156 (line in Coconut source)
                            else:  #156 (line in Coconut source)
                                _coconut_match_temp_16 = _coconut_self_match(Nothing, _coconut_match_temp_12)  # type: _coconut.bool  #156 (line in Coconut source)
                            _coconut_match_check_0 = True  #156 (line in Coconut source)
                        if _coconut_match_check_0:  #156 (line in Coconut source)
                            _coconut_match_check_0 = False  #156 (line in Coconut source)
                            if not _coconut_match_check_0 and not TYPE_CHECKING:  #156 (line in Coconut source)
                                if _coconut_match_temp_16:  #156 (line in Coconut source)
                                    _coconut_match_check_0 = True  #156 (line in Coconut source)

                            if not _coconut_match_check_0:  #156 (line in Coconut source)
                                if not _coconut_match_temp_16:  #156 (line in Coconut source)
                                    _coconut_match_temp_17 = _coconut.getattr(Nothing, '__match_args__', ())  # type: _coconut.typing.Any  #156 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_17, _coconut.tuple):  #156 (line in Coconut source)
                                        raise _coconut.TypeError("Nothing.__match_args__ must be a tuple")  #156 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_17) < 0:  #156 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Nothing' only supports %s)" % (_coconut.len(_coconut_match_temp_17),))  #156 (line in Coconut source)
                                    _coconut_match_check_0 = True  #156 (line in Coconut source)




                if _coconut_match_check_0:  #156 (line in Coconut source)
                    if _coconut_match_set_name_k is not _coconut_sentinel:  #156 (line in Coconut source)
                        k = _coconut_match_set_name_k  #156 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #156 (line in Coconut source)
                        m = _coconut_match_set_name_m  #156 (line in Coconut source)

            if _coconut_match_check_0:  #156 (line in Coconut source)

                    return _coconut_tail_call_of(delete)(k, m)  #156 (line in Coconut source)



        if _coconut_match_check_0 is False:  #152 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _set:', _coconut_match_args)  #152 (line in Coconut source)




def alterF(func: _coconut.typing.Callable[[Maybe[V]], T.Any], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #159 (line in Coconut source)
    """
    alterF :: (Ord k, Functor f) => (Maybe a -> f (Maybe a)) -> k -> Map k a -> f (Map k a)
    -- alter with an effect (any Functor), e.g. alterF(mv => [nothing, Just(1)], k, m)
    --  gives the map without k and the map with k set to 1
    """  #164 (line in Coconut source)
    return fmap(_coconut_partial(_set, k, m), func(lookup(k, m)))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(alterF)  #159 (line in Coconut source)


def insertLookupWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], k: T.Any, v: V, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #168 (line in Coconut source)
    """
    insertLookupWithKey :: Ord k => (k -> a -> a -> a) -> k -> a -> Map k a -> (Maybe a, Map k a)
    -- insertWithKey, also returning the old value
    """  #172 (line in Coconut source)
    return (lookup(k, m), insertWithKey(func, k, v, m))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertLookupWithKey)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def updateLookupWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #176 (line in Coconut source)
    """
    updateLookupWithKey :: Ord k => (k -> a -> Maybe a) -> k -> Map k a -> (Maybe a, Map k a)
    -- updateWithKey, also returning the new value if k was updated, or the
    --  old value if it was deleted
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of(_updated)(func, k, m, lookup(k, m))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateLookupWithKey)  #176 (line in Coconut source)


if TYPE_CHECKING:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def _updated(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V], old: Maybe[V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #185 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #185 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V], old: Maybe[V]) -> None:  #185 (line in Coconut source)
        if _coconut.isinstance(old, Just):  #185 (line in Coconut source)
            pass  #185 (line in Coconut source)
        elif _coconut.isinstance(old, Nothing):  #185 (line in Coconut source)
            pass  #185 (line in Coconut source)
        else:  #185 (line in Coconut source)
            _coconut.match_must_be_total(old)  #185 (line in Coconut source)

else:  #185 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    @_coconut_mark_as_match  #186 (line in Coconut source)
    def _updated(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #185 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #185 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #185 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #185 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #185 (line in Coconut source)
        if not _coconut_match_check_1:  #187 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #187 (line in Coconut source)
            _coconut_match_set_name_func = _coconut_sentinel  #187 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #187 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #187 (line in Coconut source)
            if TYPE_CHECKING:  #187 (line in Coconut source)
                func = _coconut_sentinel  #187 (line in Coconut source)
                k = _coconut_sentinel  #187 (line in Coconut source)
                m = _coconut_sentinel  #187 (line in Coconut source)
                v = _coconut_sentinel  #187 (line in Coconut source)
            if (_coconut_match_args_len == 4) and ("func" not in _coconut_match_kwargs) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs):  #187 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #187 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #187 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #187 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[3]  #187 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_18  #187 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_19  #187 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_20  #187 (line in Coconut source)
                _coconut_match_temp_22 = Just  #187 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_21, _coconut_match_temp_22)):  #187 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut.getattr(_coconut_match_temp_22, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_22, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_22)  #187 (line in Coconut source)
                    if not _coconut_match_kwargs:  #187 (line in Coconut source)
                        _coconut_match_check_1 = True  #187 (line in Coconut source)
            if _coconut_match_check_1:  #187 (line in Coconut source)
                _coconut_match_check_1 = False  #187 (line in Coconut source)
                if not _coconut_match_check_1 and not TYPE_CHECKING:  #187 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #187 (line in Coconut source)
                    if _coconut_match_temp_23:  #187 (line in Coconut source)
                        if TYPE_CHECKING:  #187 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_match_temp_21  #187 (line in Coconut source)
                        else:  #187 (line in Coconut source)
                            _coconut_match_temp_24 = _coconut_tuple_getitem(_coconut_match_temp_21, _coconut_all_fields)  #187 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_24) >= 1:  #187 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_24[0]  #187 (line in Coconut source)
                            _coconut_match_temp_25 = (_coconut.len(_coconut_match_temp_24) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_21, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_24) <= _coconut.len(_coconut.getattr(_coconut_match_temp_21, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_21, "_coconut_data_defaults", {}) and _coconut_match_temp_24[i] == _coconut.getattr(_coconut_match_temp_21, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_21, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_21, "__match_args__") else _coconut.len(_coconut_match_temp_24) == 1  #187 (line in Coconut source)
                            if _coconut_match_temp_25:  #187 (line in Coconut source)
                                _coconut_match_check_1 = True  #187 (line in Coconut source)
                    if _coconut_match_check_1:  #187 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #187 (line in Coconut source)
                            v = _coconut_match_set_name_v  #187 (line in Coconut source)

                if not _coconut_match_check_1:  #187 (line in Coconut source)
                    if not _coconut_match_temp_23:  #187 (line in Coconut source)
                        if TYPE_CHECKING:  #187 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_21, Just)  #187 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_self_match(Just, _coconut_match_temp_21)  # type: _coconut.bool  #187 (line in Coconut source)
                        else:  #187 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_self_match(Just, _coconut_match_temp_21)  # type: _coconut.bool  #187 (line in Coconut source)
                        _coconut_match_check_1 = True  #187 (line in Coconut source)
                    if _coconut_match_check_1:  #187 (line in Coconut source)
                        _coconut_match_check_1 = False  #187 (line in Coconut source)
                        if not _coconut_match_check_1 and not TYPE_CHECKING:  #187 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #187 (line in Coconut source)
                            if _coconut_match_temp_26:  #187 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_21  #187 (line in Coconut source)
                                _coconut_match_check_1 = True  #187 (line in Coconut source)
                            if _coconut_match_check_1:  #187 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #187 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #187 (line in Coconut source)

                        if not _coconut_match_check_1:  #187 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #187 (line in Coconut source)
                            if not _coconut_match_temp_26:  #187 (line in Coconut source)
                                _coconut_match_temp_27 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #187 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_27, _coconut.tuple):  #187 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #187 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_27) < 1:  #187 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_27),))  #187 (line in Coconut source)
                                _coconut_match_temp_28 = _coconut.getattr(_coconut_match_temp_21, _coconut_match_temp_27[0], _coconut_sentinel)  #187 (line in Coconut source)
                                if _coconut_match_temp_28 is not _coconut_sentinel:  #187 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_28  #187 (line in Coconut source)
                                    _coconut_match_check_1 = True  #187 (line in Coconut source)
                            if _coconut_match_check_1:  #187 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #187 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #187 (line in Coconut source)




            if _coconut_match_check_1:  #187 (line in Coconut source)
                if _coconut_match_set_name_func is not _coconut_sentinel:  #187 (line in Coconut source)
                    func = _coconut_match_set_name_func  #187 (line in Coconut source)
                if _coconut_match_set_name_k is not _coconut_sentinel:  #187 (line in Coconut source)
                    k = _coconut_match_set_name_k  #187 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #187 (line in Coconut source)
                    m = _coconut_match_set_name_m  #187 (line in Coconut source)

            if _coconut_match_check_1:  #187 (line in Coconut source)

                    return _coconut_tail_call_of(_after_update)(k, m, v, func(k, v))  #187 (line in Coconut source)

        if not _coconut_match_check_1:  #188 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[3], Nothing)):  #188 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #188 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #188 (line in Coconut source)
                if TYPE_CHECKING:  #188 (line in Coconut source)
                    m = _coconut_sentinel  #188 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("m" not in _coconut_match_kwargs):  #188 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("m")  #188 (line in Coconut source)
                    _coconut_match_temp_30 = _coconut_match_args[3]  #188 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_29  #188 (line in Coconut source)
                    _coconut_match_temp_31 = Nothing  #188 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_30, _coconut_match_temp_31)):  #188 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut.getattr(_coconut_match_temp_31, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_31, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_31)  #188 (line in Coconut source)
                        if not _coconut_match_kwargs:  #188 (line in Coconut source)
                            _coconut_match_check_1 = True  #188 (line in Coconut source)
                if _coconut_match_check_1:  #188 (line in Coconut source)
                    _coconut_match_check_1 = False  #188 (line in Coconut source)
                    if not _coconut_match_check_1 and not TYPE_CHECKING:  #188 (line in Coconut source)
                        if _coconut_match_temp_32:  #188 (line in Coconut source)
                            _coconut_match_temp_33 = (_coconut_tuple_len(_coconut_match_temp_30) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_30, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_30) <= _coconut.len(_coconut.getattr(_coconut_match_temp_30, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_30, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_30, i) == _coconut.getattr(_coconut_match_temp_30, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_30, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_30, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_30) == 0  #188 (line in Coconut source)
                            if _coconut_match_temp_33:  #188 (line in Coconut source)
                                _coconut_match_check_1 = True  #188 (line in Coconut source)

                    if not _coconut_match_check_1:  #188 (line in Coconut source)
                        if not _coconut_match_temp_32:  #188 (line in Coconut source)
                            if TYPE_CHECKING:  #188 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_30, Nothing)  #188 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_self_match(Nothing, _coconut_match_temp_30)  # type: _coconut.bool  #188 (line in Coconut source)
                            else:  #188 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_self_match(Nothing, _coconut_match_temp_30)  # type: _coconut.bool  #188 (line in Coconut source)
                            _coconut_match_check_1 = True  #188 (line in Coconut source)
                        if _coconut_match_check_1:  #188 (line in Coconut source)
                            _coconut_match_check_1 = False  #188 (line in Coconut source)
                            if not _coconut_match_check_1 and not TYPE_CHECKING:  #188 (line in Coconut source)
                                if _coconut_match_temp_34:  #188 (line in Coconut source)
                                    _coconut_match_check_1 = True  #188 (line in Coconut source)

                            if not _coconut_match_check_1:  #188 (line in Coconut source)
                                if not _coconut_match_temp_34:  #188 (line in Coconut source)
                                    _coconut_match_temp_35 = _coconut.getattr(Nothing, '__match_args__', ())  # type: _coconut.typing.Any  #188 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_35, _coconut.tuple):  #188 (line in Coconut source)
                                        raise _coconut.TypeError("Nothing.__match_args__ must be a tuple")  #188 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_35) < 0:  #188 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Nothing' only supports %s)" % (_coconut.len(_coconut_match_temp_35),))  #188 (line in Coconut source)
                                    _coconut_match_check_1 = True  #188 (line in Coconut source)




                if _coconut_match_check_1:  #188 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #188 (line in Coconut source)
                        m = _coconut_match_set_name_m  #188 (line in Coconut source)

            if _coconut_match_check_1:  #188 (line in Coconut source)

                    return (nothing, m)  #188 (line in Coconut source)



        if _coconut_match_check_1 is False:  #185 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _updated:', _coconut_match_args)  #185 (line in Coconut source)




if TYPE_CHECKING:  #191 (line in Coconut source)
    def _after_update(k: T.Any, m: T.Mapping[T.Any, V], old: V, new: Maybe[V]) -> (_coconut.typing.Tuple[Maybe[V], T.Mapping[T.Any, V]]):  #191 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #191 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_2(k: T.Any, m: T.Mapping[T.Any, V], old: V, new: Maybe[V]) -> None:  #191 (line in Coconut source)
        if _coconut.isinstance(new, Just):  #191 (line in Coconut source)
            pass  #191 (line in Coconut source)
        elif _coconut.isinstance(new, Nothing):  #191 (line in Coconut source)
            pass  #191 (line in Coconut source)
        else:  #191 (line in Coconut source)
            _coconut.match_must_be_total(new)  #191 (line in Coconut source)

else:  #191 (line in Coconut source)
    @_coconut_mark_as_match  #191 (line in Coconut source)
    def _after_update(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #191 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #191 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #191 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
        if not _coconut_match_check_2:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy()  #193 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #193 (line in Coconut source)
            _coconut_match_set_name_m = _coconut_sentinel  #193 (line in Coconut source)
            _coconut_match_set_name_new = _coconut_sentinel  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                k = _coconut_sentinel  #193 (line in Coconut source)
                m = _coconut_sentinel  #193 (line in Coconut source)
                new = _coconut_sentinel  #193 (line in Coconut source)
                v = _coconut_sentinel  #193 (line in Coconut source)
            if (3 <= _coconut_match_args_len <= 4) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 3) != ("new" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #193 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #193 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("new")  #193 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_36  #193 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_match_temp_37  #193 (line in Coconut source)
                _coconut_match_set_name_new = _coconut_match_temp_38  #193 (line in Coconut source)
                _coconut_match_temp_39 = Just  #193 (line in Coconut source)
                if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_38, _coconut_match_temp_39)):  #193 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut.getattr(_coconut_match_temp_39, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_39, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_39)  #193 (line in Coconut source)
                    if not _coconut_match_kwargs:  #193 (line in Coconut source)
                        _coconut_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                _coconut_match_check_2 = False  #193 (line in Coconut source)
                if not _coconut_match_check_2 and not TYPE_CHECKING:  #193 (line in Coconut source)
                    _coconut_match_set_name_v = _coconut_sentinel  #193 (line in Coconut source)
                    if _coconut_match_temp_40:  #193 (line in Coconut source)
                        if TYPE_CHECKING:  #193 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_match_temp_38  #193 (line in Coconut source)
                        else:  #193 (line in Coconut source)
                            _coconut_match_temp_41 = _coconut_tuple_getitem(_coconut_match_temp_38, _coconut_all_fields)  #193 (line in Coconut source)
                        if _coconut.len(_coconut_match_temp_41) >= 1:  #193 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_match_temp_41[0]  #193 (line in Coconut source)
                            _coconut_match_temp_42 = (_coconut.len(_coconut_match_temp_41) <= 1 if _coconut.len(_coconut.getattr(_coconut_match_temp_38, "__match_args__")) <= 1 else _coconut.len(_coconut_match_temp_41) <= _coconut.len(_coconut.getattr(_coconut_match_temp_38, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_38, "_coconut_data_defaults", {}) and _coconut_match_temp_41[i] == _coconut.getattr(_coconut_match_temp_38, "_coconut_data_defaults", {})[i] for i in _coconut.range(1, _coconut.len(_coconut.getattr(_coconut_match_temp_38, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_38, "__match_args__") else _coconut.len(_coconut_match_temp_41) == 1  #193 (line in Coconut source)
                            if _coconut_match_temp_42:  #193 (line in Coconut source)
                                _coconut_match_check_2 = True  #193 (line in Coconut source)
                    if _coconut_match_check_2:  #193 (line in Coconut source)
                        if _coconut_match_set_name_v is not _coconut_sentinel:  #193 (line in Coconut source)
                            v = _coconut_match_set_name_v  #193 (line in Coconut source)

                if not _coconut_match_check_2:  #193 (line in Coconut source)
                    if not _coconut_match_temp_40:  #193 (line in Coconut source)
                        if TYPE_CHECKING:  #193 (line in Coconut source)
                            assert _coconut.isinstance(_coconut_match_temp_38, Just)  #193 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_self_match(Just, _coconut_match_temp_38)  # type: _coconut.bool  #193 (line in Coconut source)
                        else:  #193 (line in Coconut source)
                            _coconut_match_temp_43 = _coconut_self_match(Just, _coconut_match_temp_38)  # type: _coconut.bool  #193 (line in Coconut source)
                        _coconut_match_check_2 = True  #193 (line in Coconut source)
                    if _coconut_match_check_2:  #193 (line in Coconut source)
                        _coconut_match_check_2 = False  #193 (line in Coconut source)
                        if not _coconut_match_check_2 and not TYPE_CHECKING:  #193 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #193 (line in Coconut source)
                            if _coconut_match_temp_43:  #193 (line in Coconut source)
                                _coconut_match_set_name_v = _coconut_match_temp_38  #193 (line in Coconut source)
                                _coconut_match_check_2 = True  #193 (line in Coconut source)
                            if _coconut_match_check_2:  #193 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #193 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #193 (line in Coconut source)

                        if not _coconut_match_check_2:  #193 (line in Coconut source)
                            _coconut_match_set_name_v = _coconut_sentinel  #193 (line in Coconut source)
                            if not _coconut_match_temp_43:  #193 (line in Coconut source)
                                _coconut_match_temp_44 = _coconut.getattr(Just, '__match_args__', ())  # type: _coconut.typing.Any  #193 (line in Coconut source)
                                if not _coconut.isinstance(_coconut_match_temp_44, _coconut.tuple):  #193 (line in Coconut source)
                                    raise _coconut.TypeError("Just.__match_args__ must be a tuple")  #193 (line in Coconut source)
                                if _coconut.len(_coconut_match_temp_44) < 1:  #193 (line in Coconut source)
                                    raise _coconut.TypeError("too many positional args in class match (pattern requires 1; 'Just' only supports %s)" % (_coconut.len(_coconut_match_temp_44),))  #193 (line in Coconut source)
                                _coconut_match_temp_45 = _coconut.getattr(_coconut_match_temp_38, _coconut_match_temp_44[0], _coconut_sentinel)  #193 (line in Coconut source)
                                if _coconut_match_temp_45 is not _coconut_sentinel:  #193 (line in Coconut source)
                                    _coconut_match_set_name_v = _coconut_match_temp_45  #193 (line in Coconut source)
                                    _coconut_match_check_2 = True  #193 (line in Coconut source)
                            if _coconut_match_check_2:  #193 (line in Coconut source)
                                if _coconut_match_set_name_v is not _coconut_sentinel:  #193 (line in Coconut source)
                                    v = _coconut_match_set_name_v  #193 (line in Coconut source)




            if _coconut_match_check_2:  #193 (line in Coconut source)
                if _coconut_match_set_name_k is not _coconut_sentinel:  #193 (line in Coconut source)
                    k = _coconut_match_set_name_k  #193 (line in Coconut source)
                if _coconut_match_set_name_m is not _coconut_sentinel:  #193 (line in Coconut source)
                    m = _coconut_match_set_name_m  #193 (line in Coconut source)
                if _coconut_match_set_name_new is not _coconut_sentinel:  #193 (line in Coconut source)
                    new = _coconut_match_set_name_new  #193 (line in Coconut source)

            if _coconut_match_check_2:  #193 (line in Coconut source)

                    return (new, insert(k, v, m))  #193 (line in Coconut source)

        if not _coconut_match_check_2:  #194 (line in Coconut source)
            if TYPE_CHECKING or ((_coconut_match_args_len == 4) and ("k" not in _coconut_match_kwargs_store) and ("m" not in _coconut_match_kwargs_store) and ("old" not in _coconut_match_kwargs_store)) and (_coconut.isinstance(_coconut_match_args[3], Nothing)):  #194 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_sentinel  #194 (line in Coconut source)
                if TYPE_CHECKING:  #194 (line in Coconut source)
                    k = _coconut_sentinel  #194 (line in Coconut source)
                    m = _coconut_sentinel  #194 (line in Coconut source)
                    old = _coconut_sentinel  #194 (line in Coconut source)
                if (_coconut_match_args_len == 4) and ("k" not in _coconut_match_kwargs) and ("m" not in _coconut_match_kwargs) and ("old" not in _coconut_match_kwargs):  #194 (line in Coconut source)
                    _coconut_match_temp_46 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("k")  #194 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("m")  #194 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("old")  #194 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[3]  #194 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_46  #194 (line in Coconut source)
                    _coconut_match_set_name_m = _coconut_match_temp_47  #194 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_temp_48  #194 (line in Coconut source)
                    _coconut_match_temp_50 = Nothing  #194 (line in Coconut source)
                    if (TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_49, _coconut_match_temp_50)):  #194 (line in Coconut source)
                        _coconut_match_temp_51 = _coconut.getattr(_coconut_match_temp_50, "_coconut_is_data", False) or not TYPE_CHECKING and _coconut.isinstance(_coconut_match_temp_50, _coconut.tuple) and _coconut.all(_coconut.getattr(_coconut_x, "_coconut_is_data", False) for _coconut_x in _coconut_match_temp_50)  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_2 = True  #194 (line in Coconut source)
                if _coconut_match_check_2:  #194 (line in Coconut source)
                    _coconut_match_check_2 = False  #194 (line in Coconut source)
                    if not _coconut_match_check_2 and not TYPE_CHECKING:  #194 (line in Coconut source)
                        if _coconut_match_temp_51:  #194 (line in Coconut source)
                            _coconut_match_temp_52 = (_coconut_tuple_len(_coconut_match_temp_49) <= 0 if _coconut.len(_coconut.getattr(_coconut_match_temp_49, "__match_args__")) <= 0 else _coconut_tuple_len(_coconut_match_temp_49) <= _coconut.len(_coconut.getattr(_coconut_match_temp_49, "__match_args__")) and _coconut.all(i in _coconut.getattr(_coconut_match_temp_49, "_coconut_data_defaults", {}) and _coconut_tuple_getitem(_coconut_match_temp_49, i) == _coconut.getattr(_coconut_match_temp_49, "_coconut_data_defaults", {})[i] for i in _coconut.range(0, _coconut.len(_coconut.getattr(_coconut_match_temp_49, "__match_args__"))))) if _coconut.hasattr(_coconut_match_temp_49, "__match_args__") else _coconut_tuple_len(_coconut_match_temp_49) == 0  #194 (line in Coconut source)
                            if _coconut_match_temp_52:  #194 (line in Coconut source)
                                _coconut_match_check_2 = True  #194 (line in Coconut source)

                    if not _coconut_match_check_2:  #194 (line in Coconut source)
                        if not _coconut_match_temp_51:  #194 (line in Coconut source)
                            if TYPE_CHECKING:  #194 (line in Coconut source)
                                assert _coconut.isinstance(_coconut_match_temp_49, Nothing)  #194 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_self_match(Nothing, _coconut_match_temp_49)  # type: _coconut.bool  #194 (line in Coconut source)
                            else:  #194 (line in Coconut source)
                                _coconut_match_temp_53 = _coconut_self_match(Nothing, _coconut_match_temp_49)  # type: _coconut.bool  #194 (line in Coconut source)
                            _coconut_match_check_2 = True  #194 (line in Coconut source)
                        if _coconut_match_check_2:  #194 (line in Coconut source)
                            _coconut_match_check_2 = False  #194 (line in Coconut source)
                            if not _coconut_match_check_2 and not TYPE_CHECKING:  #194 (line in Coconut source)
                                if _coconut_match_temp_53:  #194 (line in Coconut source)
                                    _coconut_match_check_2 = True  #194 (line in Coconut source)

                            if not _coconut_match_check_2:  #194 (line in Coconut source)
                                if not _coconut_match_temp_53:  #194 (line in Coconut source)
                                    _coconut_match_temp_54 = _coconut.getattr(Nothing, '__match_args__', ())  # type: _coconut.typing.Any  #194 (line in Coconut source)
                                    if not _coconut.isinstance(_coconut_match_temp_54, _coconut.tuple):  #194 (line in Coconut source)
                                        raise _coconut.TypeError("Nothing.__match_args__ must be a tuple")  #194 (line in Coconut source)
                                    if _coconut.len(_coconut_match_temp_54) < 0:  #194 (line in Coconut source)
                                        raise _coconut.TypeError("too many positional args in class match (pattern requires 0; 'Nothing' only supports %s)" % (_coconut.len(_coconut_match_temp_54),))  #194 (line in Coconut source)
                                    _coconut_match_check_2 = True  #194 (line in Coconut source)




                if _coconut_match_check_2:  #194 (line in Coconut source)
                    if _coconut_match_set_name_k is not _coconut_sentinel:  #194 (line in Coconut source)
                        k = _coconut_match_set_name_k  #194 (line in Coconut source)
                    if _coconut_match_set_name_m is not _coconut_sentinel:  #194 (line in Coconut source)
                        m = _coconut_match_set_name_m  #194 (line in Coconut source)
                    if _coconut_match_set_name_old is not _coconut_sentinel:  #194 (line in Coconut source)
                        old = _coconut_match_set_name_old  #194 (line in Coconut source)

            if _coconut_match_check_2:  #194 (line in Coconut source)

                    return (Just(old), delete(k, m))  #194 (line in Coconut source)


# Query:



        if _coconut_match_check_2 is False:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _after_update:', _coconut_match_args)  #191 (line in Coconut source)




@_coconut_tco  #200 (line in Coconut source)
def lookup(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[V]:  #200 (line in Coconut source)
    """
    lookup :: Ord k => k -> Map k a -> Maybe a
    """  #203 (line in Coconut source)
    if k in m:  #204 (line in Coconut source)
        return _coconut_tail_call_of(Just)(m[k])  #204 (line in Coconut source)
    return nothing  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookup)  #200 (line in Coconut source)


@_coconut_tco  #207 (line in Coconut source)
def index(m: T.Mapping[T.Any, V], k: T.Any) -> V:  #207 (line in Coconut source)
    """
    (!) :: Ord k => Map k a -> k -> a
    -- raises ErrorCall if k isn't present
    """  #211 (line in Coconut source)
    if k in m:  #212 (line in Coconut source)
        return m[k]  #212 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.!: given key is not an element in the map")  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index)  #207 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def findWithDefault(default: V, k: T.Any, m: T.Mapping[T.Any, V]) -> V:  #215 (line in Coconut source)
    """
    findWithDefault :: Ord k => a -> k -> Map k a -> a
    """  #218 (line in Coconut source)
    return _coconut_tail_call_of(m.get)(k, default)  #219 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findWithDefault)  #215 (line in Coconut source)


def member(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #222 (line in Coconut source)
    """
    member :: Ord k => k -> Map k a -> Bool
    """  #225 (line in Coconut source)
    return k in m  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(member)  #222 (line in Coconut source)


def notMember(k: T.Any, m: T.Mapping[T.Any, V]) -> bool:  #229 (line in Coconut source)
    """
    notMember :: Ord k => k -> Map k a -> Bool
    """  #232 (line in Coconut source)
    return k not in m  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notMember)  #229 (line in Coconut source)


def size(m: T.Mapping[T.Any, V]) -> int:  #236 (line in Coconut source)
    """
    size :: Map k a -> Int
    """  #239 (line in Coconut source)
    return len(m)  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(size)  #236 (line in Coconut source)


def null(m: T.Mapping[T.Any, V]) -> bool:  #243 (line in Coconut source)
    """
    null :: Map k a -> Bool
    """  #246 (line in Coconut source)
    return not m  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #243 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _lookup_by(m: T.Mapping[T.Any, V], keys: T.List[T.Any]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #250 (line in Coconut source)
    if keys:  #251 (line in Coconut source)
        return _coconut_tail_call_of(Just)((keys[0], m[keys[0]]))  #251 (line in Coconut source)
    return nothing  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_lookup_by)  #250 (line in Coconut source)


def lookupLT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #254 (line in Coconut source)
    """
    lookupLT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the largest key smaller than k
    """  #258 (line in Coconut source)
    _coconut_where_ks_0 = _keys(m)  #260 (line in Coconut source)


    return _lookup_by(m, _coconut_where_ks_0[:_bisect.bisect_left(_coconut_where_ks_0, k)][-1:])  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLT)  #254 (line in Coconut source)


def lookupGT(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #263 (line in Coconut source)
    """
    lookupGT :: Ord k => k -> Map k v -> Maybe (k, v)
    -- the smallest key larger than k
    """  #267 (line in Coconut source)
    _coconut_where_ks_1 = _keys(m)  #269 (line in Coconut source)


    return _lookup_by(m, _coconut_where_ks_1[_bisect.bisect_right(_coconut_where_ks_1, k):][:1])  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGT)  #263 (line in Coconut source)


def lookupLE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #272 (line in Coconut source)
    """
    lookupLE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #275 (line in Coconut source)
    _coconut_where_ks_2 = _keys(m)  #277 (line in Coconut source)


    return _lookup_by(m, _coconut_where_ks_2[:_bisect.bisect_right(_coconut_where_ks_2, k)][-1:])  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupLE)  #272 (line in Coconut source)


def lookupGE(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #280 (line in Coconut source)
    """
    lookupGE :: Ord k => k -> Map k v -> Maybe (k, v)
    """  #283 (line in Coconut source)
    _coconut_where_ks_3 = _keys(m)  #285 (line in Coconut source)


# Combination:


    return _lookup_by(m, _coconut_where_ks_3[_bisect.bisect_left(_coconut_where_ks_3, k):][:1])  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupGE)  #280 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def union(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #291 (line in Coconut source)
    """
    union :: Ord k => Map k a -> Map k a -> Map k a
    -- left-biased
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)((flatten)(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: m2.items(), lambda: m1.items()))))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(union)  #291 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def unionWith(func: _coconut.typing.Callable[[V, V], V], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #299 (line in Coconut source)
    """
    unionWith :: Ord k => (a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(unionWithKey)(lambda _, x, y: func(x, y), m1, m2)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWith)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def unionWithKey(func: _coconut.typing.Callable[[T.Any, V, V], V], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #306 (line in Coconut source)
    """
    unionWithKey :: Ord k => (k -> a -> a -> a) -> Map k a -> Map k a -> Map k a
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((k, func(k, m1[k], m2[k]) if k in m1 and k in m2 else m1[k] if k in m1 else m2[k]) for k in set(m1) | set(m2)))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionWithKey)  #306 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def unions(ms: _coconut.typing.Iterable[T.Mapping[T.Any, V]]) -> T.Mapping[T.Any, V]:  #316 (line in Coconut source)
    """
    unions :: (Foldable f, Ord k) => f (Map k a) -> Map k a
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))((_coconut_complex_partial(reduce, {0: union, 2: T.cast(T.Mapping[T.Any, V], empty)}, 3, ()))(ms))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unions)  #316 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def unionsWith(func: _coconut.typing.Callable[[V, V], V], ms: _coconut.typing.Iterable[T.Mapping[T.Any, V]]) -> T.Mapping[T.Any, V]:  #327 (line in Coconut source)
    """
    unionsWith :: (Foldable f, Ord k) => (a -> a -> a) -> f (Map k a) -> Map k a
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of((frozendict))((_coconut_complex_partial(reduce, {0: _coconut_partial(unionWith, func), 2: T.cast(T.Mapping[T.Any, V], empty)}, 3, ()))(ms))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unionsWith)  #327 (line in Coconut source)


def difference(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, T.Any]) -> T.Mapping[T.Any, V]:  #338 (line in Coconut source)
    """
    difference :: Ord k => Map k a -> Map k b -> Map k a
    (\\\\) = difference
    """  #342 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m1.items() if k not in m2})  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(difference)  #338 (line in Coconut source)


def differenceWith(func: _coconut.typing.Callable[[V, W], Maybe[V]], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> T.Mapping[T.Any, V]:  #346 (line in Coconut source)
    """
    differenceWith :: Ord k => (a -> b -> Maybe a) -> Map k a -> Map k b -> Map k a
    """  #349 (line in Coconut source)
    return _coconut_frozendict({k: mv.x for k, v in m1.items() for mv in ((func(v, m2[k]) if k in m2 else Just(v)),) if (isinstance)(mv, Just)})  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(differenceWith)  #346 (line in Coconut source)


def intersection(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, T.Any]) -> T.Mapping[T.Any, V]:  #353 (line in Coconut source)
    """
    intersection :: Ord k => Map k a -> Map k b -> Map k a
    """  #356 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m1.items() if k in m2})  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersection)  #353 (line in Coconut source)


def intersectionWith(func: _coconut.typing.Callable[[V, W], T.Any], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> T.Mapping[T.Any, T.Any]:  #360 (line in Coconut source)
    """
    intersectionWith :: Ord k => (a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #365 (line in Coconut source)
    return _coconut_frozendict({k: func(v, m2[k]) for k, v in m1.items() if k in m2})  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWith)  #360 (line in Coconut source)


def withoutKeys(m: T.Mapping[T.Any, V], keys: T.Container[T.Any]) -> T.Mapping[T.Any, V]:  #369 (line in Coconut source)
    """
    withoutKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #372 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if k not in keys})  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withoutKeys)  #369 (line in Coconut source)


def restrictKeys(m: T.Mapping[T.Any, V], keys: T.Container[T.Any]) -> T.Mapping[T.Any, V]:  #376 (line in Coconut source)
    """
    restrictKeys :: Ord k => Map k a -> Set k -> Map k a
    """  #379 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if k in keys})  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(restrictKeys)  #376 (line in Coconut source)


def disjoint(m1: T.Mapping[T.Any, T.Any], m2: T.Mapping[T.Any, T.Any]) -> bool:  #383 (line in Coconut source)
    """
    disjoint :: Ord k => Map k a -> Map k b -> Bool
    """  #386 (line in Coconut source)
    return not any((k in m2 for k in m1))  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(disjoint)  #383 (line in Coconut source)


def isSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #390 (line in Coconut source)
    """
    isSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #393 (line in Coconut source)
    return all((k in m2 and m2[k] == v for k, v in m1.items()))  #394 (line in Coconut source)


# Traversal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOf)  #390 (line in Coconut source)


def map(func: _coconut.typing.Callable[[V], W], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #400 (line in Coconut source)
    """
    map :: (a -> b) -> Map k a -> Map k b
    """  #403 (line in Coconut source)
    return _coconut_frozendict({k: func(v) for k, v in m.items()})  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(map)  #400 (line in Coconut source)


def mapWithKey(func: _coconut.typing.Callable[[T.Any, V], W], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #407 (line in Coconut source)
    """
    mapWithKey :: (k -> a -> b) -> Map k a -> Map k b
    """  #410 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v) for k, v in m.items()})  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWithKey)  #407 (line in Coconut source)


@_coconut_tco  #414 (line in Coconut source)
def mapKeys(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #414 (line in Coconut source)
    """
    mapKeys :: Ord k2 => (k1 -> k2) -> Map k1 a -> Map k2 a
    -- if func maps two keys to the same key, the greater original key wins
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(_sorted_dict)(((func(k), m[k]) for k in _keys(m)))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeys)  #414 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def mapKeysWith(combine: _coconut.typing.Callable[[V, V], V], func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #422 (line in Coconut source)
    """
    mapKeysWith :: Ord k2 => (a -> a -> a) -> (k1 -> k2) -> Map k1 a -> Map k2 a
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(fromListWith)(combine, [(func(k), m[k]) for k in _keys(m)])  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapKeysWith)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def traverseWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #429 (line in Coconut source)
    """
    traverseWithKey :: Applicative t => (k -> a -> t b) -> Map k a -> t (Map k b)
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, k: liftA2(_coconut_partial(_with_key, k), acc, func(k, m[k])), 2: pure(_coconut_frozendict())}, 3, ())))(_keys(m))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseWithKey)  #429 (line in Coconut source)


def _with_key(k: T.Any, d: T.Any, v: T.Any) -> T.Mapping[T.Any, T.Any]:  #440 (line in Coconut source)
    return d | {k: v}  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_key)  #440 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def mapAccum(func: _coconut.typing.Callable[[T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #443 (line in Coconut source)
    """
    mapAccum :: (a -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(mapAccumWithKey)(lambda a, _, v: func(a, v), acc, m)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccum)  #443 (line in Coconut source)


@_coconut_tco  #450 (line in Coconut source)
def mapAccumWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #450 (line in Coconut source)
    """
    mapAccumWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    """  #453 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, _coconut_frozendict())}, 3, ())))(_keys(m))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumWithKey)  #450 (line in Coconut source)


def _accum_step(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], m: T.Mapping[T.Any, V], state: (_coconut.typing.Tuple[T.Any, T.Any]), k: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #457 (line in Coconut source)
    _coconut_where_a_0, _coconut_where_d_1 = state  #459 (line in Coconut source)
    _coconut_where_new_a_0, _coconut_where_w_0 = func(_coconut_where_a_0, k, m[k])  #460 (line in Coconut source)


    return (_coconut_where_new_a_0, _coconut_where_d_1 | {k: _coconut_where_w_0})  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_accum_step)  #457 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def mapMaybe(func: _coconut.typing.Callable[[V], Maybe[W]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #463 (line in Coconut source)
    """
    mapMaybe :: (a -> Maybe b) -> Map k a -> Map k b
    """  #466 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybeWithKey)(lambda _, v: func(v), m)  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybe)  #463 (line in Coconut source)


def mapMaybeWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[W]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, W]:  #470 (line in Coconut source)
    """
    mapMaybeWithKey :: (k -> a -> Maybe b) -> Map k a -> Map k b
    """  #473 (line in Coconut source)
    return _coconut_frozendict({k: mw.x for k, v in m.items() for mw in (func(k, v),) if (isinstance)(mw, Just)})  #474 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeWithKey)  #470 (line in Coconut source)


@_coconut_tco  #477 (line in Coconut source)
def mapEither(func: _coconut.typing.Callable[[V], Either], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, T.Any], T.Mapping[T.Any, T.Any]]):  #477 (line in Coconut source)
    """
    mapEither :: (a -> Either b c) -> Map k a -> (Map k b, Map k c)
    """  #480 (line in Coconut source)
    return _coconut_tail_call_of(mapEitherWithKey)(lambda _, v: func(v), m)  #481 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEither)  #477 (line in Coconut source)


def mapEitherWithKey(func: _coconut.typing.Callable[[T.Any, V], Either], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, T.Any], T.Mapping[T.Any, T.Any]]):  #484 (line in Coconut source)
    """
    mapEitherWithKey :: (k -> a -> Either b c) -> Map k a -> (Map k b, Map k c)
    """  #487 (line in Coconut source)
    _coconut_where_results_0 = [(k, func(k, v)) for k, v in m.items()]  #492 (line in Coconut source)


    return (_coconut_frozendict({k: e.x for k, e in _coconut_where_results_0 if (isinstance)(e, Left)}), _coconut_frozendict({k: e.x for k, e in _coconut_where_results_0 if (isinstance)(e, Right)}))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapEitherWithKey)  #484 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def mergeWithKey(combine: _coconut.typing.Callable[[T.Any, T.Any, T.Any], Maybe], only1: _coconut.typing.Callable[[T.Mapping[T.Any, T.Any]], T.Mapping[T.Any, T.Any]], only2: _coconut.typing.Callable[[T.Mapping[T.Any, T.Any]], T.Mapping[T.Any, T.Any]], m1: T.Mapping[T.Any, T.Any], m2: T.Mapping[T.Any, T.Any],) -> T.Mapping[T.Any, T.Any]:  #495 (line in Coconut source)
    """
    mergeWithKey :: Ord k => (k -> a -> b -> Maybe c) -> (Map k a -> Map k c) -> (Map k b -> Map k c) -> Map k a -> Map k b -> Map k c
    -- combines the keys in both maps with combine (dropping those it gives
    --  Nothing for), and the keys in only one with only1 or only2
    """  #506 (line in Coconut source)
    return _coconut_tail_call_of(unions)([mapMaybeWithKey(lambda k, v: combine(k, v, m2[k]), intersection(m1, m2)), only1(difference(m1, m2)), only2(difference(m2, m1))])  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeWithKey)  #495 (line in Coconut source)


@_coconut_tco  #514 (line in Coconut source)
def compose(bc: T.Mapping[T.Any, V], ab: T.Mapping[T.Any, T.Any]) -> T.Mapping[T.Any, V]:  #514 (line in Coconut source)
    """
    compose :: Ord b => Map b c -> Map a b -> Map a c
    -- the map that looks a key up in ab, then the result in bc
    """  #518 (line in Coconut source)
    return _coconut_tail_call_of(mapMaybe)(_coconut_complex_partial(lookup, {1: bc}, 2, ()), ab)  #519 (line in Coconut source)


# Folds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compose)  #514 (line in Coconut source)


@_coconut_tco  #525 (line in Coconut source)
def foldr(func: _coconut.typing.Callable[[V, T.Any], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #525 (line in Coconut source)
    """
    foldr :: (a -> b -> b) -> b -> Map k a -> b
    """  #528 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, k: func(m[k], acc), 2: z}, 3, ())))(reversed(_keys(m)))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #525 (line in Coconut source)


@_coconut_tco  #532 (line in Coconut source)
def foldl(func: _coconut.typing.Callable[[T.Any, V], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #532 (line in Coconut source)
    """
    foldl :: (a -> b -> a) -> a -> Map k b -> a
    """  #535 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, k: func(acc, m[k]), 2: z}, 3, ())))(_keys(m))  #536 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #532 (line in Coconut source)


@_coconut_tco  #539 (line in Coconut source)
def foldrWithKey(func: _coconut.typing.Callable[[T.Any, V, T.Any], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #539 (line in Coconut source)
    """
    foldrWithKey :: (k -> a -> b -> b) -> b -> Map k a -> b
    """  #542 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, k: func(k, m[k], acc), 2: z}, 3, ())))(reversed(_keys(m)))  #543 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrWithKey)  #539 (line in Coconut source)


@_coconut_tco  #546 (line in Coconut source)
def foldlWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], T.Any], z: T.Any, m: T.Mapping[T.Any, V]) -> T.Any:  #546 (line in Coconut source)
    """
    foldlWithKey :: (a -> k -> b -> a) -> a -> Map k b -> a
    """  #549 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0: lambda acc, k: func(acc, k, m[k]), 2: z}, 3, ())))(_keys(m))  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlWithKey)  #546 (line in Coconut source)


@_coconut_tco  #553 (line in Coconut source)
def foldMapWithKey(func: _coconut.typing.Callable[[T.Any, V], T.Any], m: T.Mapping[T.Any, V]) -> T.Any:  #553 (line in Coconut source)
    """
    foldMapWithKey :: Monoid m => (k -> a -> m) -> Map k a -> m
    """  #556 (line in Coconut source)
    return _coconut_tail_call_of(foldrWithKey)(lambda k, v, acc: mappend(func(k, v), acc), mempty, m)  #557 (line in Coconut source)


# Conversion:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMapWithKey)  #553 (line in Coconut source)


def elems(m: T.Mapping[T.Any, V]) -> T.List[V]:  #563 (line in Coconut source)
    """
    elems :: Map k a -> [a]
    -- in ascending key order
    """  #567 (line in Coconut source)
    return [m[k] for k in _keys(m)]  #568 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elems)  #563 (line in Coconut source)


@_coconut_tco  #571 (line in Coconut source)
def keys(m: T.Mapping[T.Any, V]) -> T.List[T.Any]:  #571 (line in Coconut source)
    """
    keys :: Map k a -> [k]
    -- in ascending order
    """  #575 (line in Coconut source)
    return _coconut_tail_call_of(_keys)(m)  #576 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keys)  #571 (line in Coconut source)


def keysSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #579 (line in Coconut source)
    """
    keysSet :: Map k a -> Set k
    """  #582 (line in Coconut source)
    return frozenset(m)  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keysSet)  #579 (line in Coconut source)


def toList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #586 (line in Coconut source)
    """
    toList :: Map k a -> [(k, a)]
    -- in ascending key order
    """  #590 (line in Coconut source)
    return [(k, m[k]) for k in _keys(m)]  #591 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #586 (line in Coconut source)


assocs = toList  #594 (line in Coconut source)
toAscList = toList  #595 (line in Coconut source)


def toDescList(m: T.Mapping[T.Any, V]) -> T.List[(_coconut.typing.Tuple[T.Any, V])]:  #598 (line in Coconut source)
    """
    toDescList :: Map k a -> [(k, a)]
    """  #601 (line in Coconut source)
    return toList(m)[::-1]  #602 (line in Coconut source)


# Filter:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toDescList)  #598 (line in Coconut source)


def filter(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #608 (line in Coconut source)
    """
    filter :: (a -> Bool) -> Map k a -> Map k a
    """  #611 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(v)})  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filter)  #608 (line in Coconut source)


def filterWithKey(pred: _coconut.typing.Callable[[T.Any, V], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #615 (line in Coconut source)
    """
    filterWithKey :: (k -> a -> Bool) -> Map k a -> Map k a
    """  #618 (line in Coconut source)
    return _coconut_frozendict({k: v for k, v in m.items() if pred(k, v)})  #619 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterWithKey)  #615 (line in Coconut source)


def partition(pred: _coconut.typing.Callable[[V], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #622 (line in Coconut source)
    """
    partition :: (a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #625 (line in Coconut source)
    return (filter(pred, m), filter(lambda v: not pred(v), m))  #626 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partition)  #622 (line in Coconut source)


def partitionWithKey(pred: _coconut.typing.Callable[[T.Any, V], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #629 (line in Coconut source)
    """
    partitionWithKey :: (k -> a -> Bool) -> Map k a -> (Map k a, Map k a)
    """  #632 (line in Coconut source)
    return (filterWithKey(pred, m), filterWithKey(lambda k, v: not pred(k, v), m))  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(partitionWithKey)  #629 (line in Coconut source)


def split(k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #636 (line in Coconut source)
    """
    split :: Ord k => k -> Map k a -> (Map k a, Map k a)
    -- the keys smaller than k, and the keys larger than k
    """  #640 (line in Coconut source)
    return (filterWithKey(lambda key, _: key < k, m), filterWithKey(lambda key, _: key > k, m))  # type: ignore  #641 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(split)  #636 (line in Coconut source)


def splitLookup(k: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], Maybe[V], T.Mapping[T.Any, V]]):  #644 (line in Coconut source)
    """
    splitLookup :: Ord k => k -> Map k a -> (Map k a, Maybe a, Map k a)
    """  #647 (line in Coconut source)
    _coconut_where_lo_0, _coconut_where_hi_0 = split(k, m)  #649 (line in Coconut source)


# Indexed:


    return (_coconut_where_lo_0, lookup(k, m), _coconut_where_hi_0)  #648 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitLookup)  #644 (line in Coconut source)


@_coconut_tco  #648 (line in Coconut source)
def lookupIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> Maybe[int]:  #655 (line in Coconut source)
    """
    lookupIndex :: Ord k => k -> Map k a -> Maybe Int
    """  #658 (line in Coconut source)
    if k in m:  #659 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_keys(m).index(k))  #659 (line in Coconut source)
    return nothing  #659 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupIndex)  #655 (line in Coconut source)


@_coconut_tco  #662 (line in Coconut source)
def findIndex(k: T.Any, m: T.Mapping[T.Any, V]) -> int:  #662 (line in Coconut source)
    """
    findIndex :: Ord k => k -> Map k a -> Int
    """  #665 (line in Coconut source)
    if k in m:  #666 (line in Coconut source)
        return _coconut_tail_call_of(_keys(m).index)(k)  #666 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.findIndex: element is not in the map")  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndex)  #662 (line in Coconut source)


@_coconut_tco  #669 (line in Coconut source)
def elemAt(i: int, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #669 (line in Coconut source)
    """
    elemAt :: Int -> Map k a -> (k, a)
    """  #672 (line in Coconut source)
    if 0 <= i < len(m):  #673 (line in Coconut source)
        return toList(m)[i]  #673 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.elemAt: index out of range")  #673 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemAt)  #669 (line in Coconut source)


@_coconut_tco  #676 (line in Coconut source)
def take(n: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #676 (line in Coconut source)
    """
    take :: Int -> Map k a -> Map k a
    """  #679 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(toList(m)[:max(n, 0)])  #680 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(take)  #676 (line in Coconut source)


@_coconut_tco  #683 (line in Coconut source)
def drop(n: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #683 (line in Coconut source)
    """
    drop :: Int -> Map k a -> Map k a
    """  #686 (line in Coconut source)
    return _coconut_tail_call_of(frozendict)(toList(m)[max(n, 0):])  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(drop)  #683 (line in Coconut source)


def splitAt(n: int, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #690 (line in Coconut source)
    """
    splitAt :: Int -> Map k a -> (Map k a, Map k a)
    """  #693 (line in Coconut source)
    return (take(n, m), drop(n, m))  #694 (line in Coconut source)


# Min/Max:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAt)  #690 (line in Coconut source)


def lookupMin(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #700 (line in Coconut source)
    """
    lookupMin :: Map k a -> Maybe (k, a)
    """  #703 (line in Coconut source)
    _coconut_where_k_0 = min(m) if m else None  #705 (line in Coconut source)


    return Just((_coconut_where_k_0, m[_coconut_where_k_0])) if m else nothing  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMin)  #700 (line in Coconut source)


def lookupMax(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[T.Any, V])]:  #708 (line in Coconut source)
    """
    lookupMax :: Map k a -> Maybe (k, a)
    """  #711 (line in Coconut source)
    _coconut_where_k_1 = max(m) if m else None  #713 (line in Coconut source)


    return Just((_coconut_where_k_1, m[_coconut_where_k_1])) if m else nothing  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupMax)  #708 (line in Coconut source)


def findMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #716 (line in Coconut source)
    """
    findMin :: Map k a -> (k, a)
    """  #719 (line in Coconut source)
    _coconut_where_k_2 = min(m) if m else None  #721 (line in Coconut source)


    return (_coconut_where_k_2, m[_coconut_where_k_2]) if m else error("Map.findMin: empty map has no minimal element")  #720 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMin)  #716 (line in Coconut source)


def findMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, V]):  #724 (line in Coconut source)
    """
    findMax :: Map k a -> (k, a)
    """  #727 (line in Coconut source)
    _coconut_where_k_3 = max(m) if m else None  #729 (line in Coconut source)


    return (_coconut_where_k_3, m[_coconut_where_k_3]) if m else error("Map.findMax: empty map has no maximal element")  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(findMax)  #724 (line in Coconut source)


@_coconut_tco  #728 (line in Coconut source)
def deleteMin(m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #732 (line in Coconut source)
    """
    deleteMin :: Map k a -> Map k a
    """  #735 (line in Coconut source)
    if m:  #736 (line in Coconut source)
        return _coconut_tail_call_of(delete)(min(m), m)  #736 (line in Coconut source)
    return empty  #736 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMin)  #732 (line in Coconut source)


@_coconut_tco  #739 (line in Coconut source)
def deleteMax(m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #739 (line in Coconut source)
    """
    deleteMax :: Map k a -> Map k a
    """  #742 (line in Coconut source)
    if m:  #743 (line in Coconut source)
        return _coconut_tail_call_of(delete)(max(m), m)  #743 (line in Coconut source)
    return empty  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteMax)  #739 (line in Coconut source)


@_coconut_tco  #746 (line in Coconut source)
def minViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]])]:  #746 (line in Coconut source)
    """
    minViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #749 (line in Coconut source)
    if m:  #750 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(m), deleteMin(m)))  #750 (line in Coconut source)
    return nothing  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minViewWithKey)  #746 (line in Coconut source)


@_coconut_tco  #753 (line in Coconut source)
def maxViewWithKey(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]])]:  #753 (line in Coconut source)
    """
    maxViewWithKey :: Map k a -> Maybe ((k, a), Map k a)
    """  #756 (line in Coconut source)
    if m:  #757 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(m), deleteMax(m)))  #757 (line in Coconut source)
    return nothing  #757 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxViewWithKey)  #753 (line in Coconut source)


@_coconut_tco  #760 (line in Coconut source)
def minView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #760 (line in Coconut source)
    """
    minView :: Map k a -> Maybe (a, Map k a)
    """  #763 (line in Coconut source)
    if m:  #764 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMin(m)[1], deleteMin(m)))  #764 (line in Coconut source)
    return nothing  #764 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minView)  #760 (line in Coconut source)


@_coconut_tco  #767 (line in Coconut source)
def maxView(m: T.Mapping[T.Any, V]) -> Maybe[(_coconut.typing.Tuple[V, T.Mapping[T.Any, V]])]:  #767 (line in Coconut source)
    """
    maxView :: Map k a -> Maybe (a, Map k a)
    """  #770 (line in Coconut source)
    if m:  #771 (line in Coconut source)
        return _coconut_tail_call_of(Just)((findMax(m)[1], deleteMax(m)))  #771 (line in Coconut source)
    return nothing  #771 (line in Coconut source)


# More of containers' API:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maxView)  #767 (line in Coconut source)


@_coconut_tco  #777 (line in Coconut source)
def updateWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], k: T.Any, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #777 (line in Coconut source)
    """
    updateWithKey :: Ord k => (k -> a -> Maybe a) -> k -> Map k a -> Map k a
    """  #780 (line in Coconut source)
    return _coconut_tail_call_of(update)(_coconut_partial(func, k), k, m)  #781 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateWithKey)  #777 (line in Coconut source)


def intersectionWithKey(func: _coconut.typing.Callable[[T.Any, V, W], T.Any], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> T.Mapping[T.Any, T.Any]:  #784 (line in Coconut source)
    """
    intersectionWithKey :: Ord k => (k -> a -> b -> c) -> Map k a -> Map k b -> Map k c
    """  #789 (line in Coconut source)
    return _coconut_frozendict({k: func(k, v, m2[k]) for k, v in m1.items() if k in m2})  #790 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(intersectionWithKey)  #784 (line in Coconut source)


@_coconut_tco  #793 (line in Coconut source)
def mapAccumRWithKey(func: _coconut.typing.Callable[[T.Any, T.Any, V], (_coconut.typing.Tuple[T.Any, W])], acc: T.Any, m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Any, T.Mapping[T.Any, W]]):  #793 (line in Coconut source)
    """
    mapAccumRWithKey :: (a -> k -> b -> (a, c)) -> a -> Map k b -> (a, Map k c)
    -- mapAccumWithKey from the largest key down
    """  #797 (line in Coconut source)
    @_coconut_mark_as_match  #798 (line in Coconut source)
    def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #798 (line in Coconut source)
        _coconut_match_check_3 = False  #798 (line in Coconut source)
        _coconut_match_temp_55 = False  #798 (line in Coconut source)
        _coconut_match_set_name_a = _coconut_sentinel  #798 (line in Coconut source)
        _coconut_match_set_name_d = _coconut_sentinel  #798 (line in Coconut source)
        if TYPE_CHECKING:  #798 (line in Coconut source)
            a = _coconut_sentinel  #798 (line in Coconut source)
            d = _coconut_sentinel  #798 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #798 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #798 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #798 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #798 (line in Coconut source)
        if _coconut_match_args_len == 1:  #798 (line in Coconut source)
            _coconut_match_temp_56 = _coconut_match_args[0]  #798 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_56, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_56, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_56) == 2):  #798 (line in Coconut source)
                _coconut_match_temp_55 = _coconut.isinstance(_coconut_match_temp_56, _coconut.str_like_types)  #798 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_match_temp_56[0]  #798 (line in Coconut source)
                _coconut_match_set_name_d = _coconut_match_temp_56[1]  #798 (line in Coconut source)
                if not _coconut_match_kwargs:  #798 (line in Coconut source)
                    _coconut_match_check_3 = True  #798 (line in Coconut source)
        if _coconut_match_check_3:  #798 (line in Coconut source)
            if _coconut_match_set_name_a is not _coconut_sentinel:  #798 (line in Coconut source)
                a = _coconut_match_set_name_a  #798 (line in Coconut source)
            if _coconut_match_set_name_d is not _coconut_sentinel:  #798 (line in Coconut source)
                d = _coconut_match_set_name_d  #798 (line in Coconut source)
        if _coconut_match_check_3 and (_coconut_match_temp_55):  #798 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'reversed(_keys(m)) |> reduce$(_accum_step$(func, m), ?, (acc, fd{})) |> def ((a, d)) => (a, _sorted_dict(d.items()))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #798 (line in Coconut source)
        if _coconut_match_check_3 is False:  #798 (line in Coconut source)
            raise _coconut_FunctionMatchError('reversed(_keys(m)) |> reduce$(_accum_step$(func, m), ?, (acc, fd{})) |> def ((a, d)) => (a, _sorted_dict(d.items()))', _coconut_match_args)  #798 (line in Coconut source)
        return (a, _sorted_dict(d.items()))  #798 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_0))((_coconut_complex_partial(reduce, {0: _coconut_partial(_accum_step, func, m), 2: (acc, _coconut_frozendict())}, 3, ()))(reversed(_keys(m))))  #798 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumRWithKey)  #793 (line in Coconut source)


mapKeysMonotonic = mapKeys  #801 (line in Coconut source)
foldr_ = foldr  # foldr' (evaluation is already strict)  #802 (line in Coconut source)
foldl_ = foldl  # foldl'  #803 (line in Coconut source)
foldrWithKey_ = foldrWithKey  # foldrWithKey'  #804 (line in Coconut source)
foldlWithKey_ = foldlWithKey  # foldlWithKey'  #805 (line in Coconut source)


def isSubmapOfBy(eq: _coconut.typing.Callable[[V, W], bool], m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, W]) -> bool:  #808 (line in Coconut source)
    """
    isSubmapOfBy :: Ord k => (a -> b -> Bool) -> Map k a -> Map k b -> Bool
    """  #811 (line in Coconut source)
    return all((k in m2 and eq(v, m2[k]) for k, v in m1.items()))  #812 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSubmapOfBy)  #808 (line in Coconut source)


def isProperSubmapOf(m1: T.Mapping[T.Any, V], m2: T.Mapping[T.Any, V]) -> bool:  #815 (line in Coconut source)
    """
    isProperSubmapOf :: (Ord k, Eq a) => Map k a -> Map k a -> Bool
    """  #818 (line in Coconut source)
    return len(m1) < len(m2) and isSubmapOf(m1, m2)  #819 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isProperSubmapOf)  #815 (line in Coconut source)


def spanAntitone(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[T.Mapping[T.Any, V], T.Mapping[T.Any, V]]):  #822 (line in Coconut source)
    """
    spanAntitone :: (k -> Bool) -> Map k a -> (Map k a, Map k a)
    -- splits where pred (true for a prefix of the keys) becomes false
    """  #826 (line in Coconut source)
    _coconut_where_n_0 = ((len)((tuple)((takewhile)(pred, _keys(m)))))  #828 (line in Coconut source)


    return (lambda items: (frozendict(items[:_coconut_where_n_0]), frozendict(items[_coconut_where_n_0:])))(toList(m))  #827 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(spanAntitone)  #822 (line in Coconut source)


def takeWhileAntitone(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #836 (line in Coconut source)
    """
    takeWhileAntitone :: (k -> Bool) -> Map k a -> Map k a
    """  #839 (line in Coconut source)
    return spanAntitone(pred, m)[0]  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeWhileAntitone)  #836 (line in Coconut source)


def dropWhileAntitone(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #843 (line in Coconut source)
    """
    dropWhileAntitone :: (k -> Bool) -> Map k a -> Map k a
    """  #846 (line in Coconut source)
    return spanAntitone(pred, m)[1]  #847 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropWhileAntitone)  #843 (line in Coconut source)


def splitRoot(m: T.Mapping[T.Any, V]) -> T.List[T.Mapping[T.Any, V]]:  #850 (line in Coconut source)
    """
    splitRoot :: Map k b -> [Map k b]
    -- the map split around its middle key (no pieces if it's empty)
    """  #854 (line in Coconut source)
    _coconut_where_n_1 = len(m) // 2  #856 (line in Coconut source)


    return [take(_coconut_where_n_1, m), take(1, drop(_coconut_where_n_1, m)), drop(_coconut_where_n_1 + 1, m)] if m else []  #855 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitRoot)  #850 (line in Coconut source)


@_coconut_tco  #855 (line in Coconut source)
def updateAt(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], i: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #859 (line in Coconut source)
    """
    updateAt :: (k -> a -> Maybe a) -> Int -> Map k a -> Map k a
    """  #862 (line in Coconut source)
    @_coconut_tco  #863 (line in Coconut source)
    @_coconut_mark_as_match  #863 (line in Coconut source)
    def _coconut_lambda_1(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #863 (line in Coconut source)
        _coconut_match_check_4 = False  #863 (line in Coconut source)
        _coconut_match_temp_57 = False  #863 (line in Coconut source)
        _coconut_match_set_name_k = _coconut_sentinel  #863 (line in Coconut source)
        _coconut_match_set_name_v = _coconut_sentinel  #863 (line in Coconut source)
        if TYPE_CHECKING:  #863 (line in Coconut source)
            k = _coconut_sentinel  #863 (line in Coconut source)
            v = _coconut_sentinel  #863 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #863 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #863 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #863 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #863 (line in Coconut source)
        if _coconut_match_args_len == 1:  #863 (line in Coconut source)
            _coconut_match_temp_58 = _coconut_match_args[0]  #863 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_58, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2):  #863 (line in Coconut source)
                _coconut_match_temp_57 = _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)  #863 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_58[0]  #863 (line in Coconut source)
                _coconut_match_set_name_v = _coconut_match_temp_58[1]  #863 (line in Coconut source)
                if not _coconut_match_kwargs:  #863 (line in Coconut source)
                    _coconut_match_check_4 = True  #863 (line in Coconut source)
        if _coconut_match_check_4:  #863 (line in Coconut source)
            if _coconut_match_set_name_k is not _coconut_sentinel:  #863 (line in Coconut source)
                k = _coconut_match_set_name_k  #863 (line in Coconut source)
            if _coconut_match_set_name_v is not _coconut_sentinel:  #863 (line in Coconut source)
                v = _coconut_match_set_name_v  #863 (line in Coconut source)
        if _coconut_match_check_4 and (_coconut_match_temp_57):  #863 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'elemAt(i, m) |> def ((k, v)) => _set(k, m, func(k, v))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #863 (line in Coconut source)
        if _coconut_match_check_4 is False:  #863 (line in Coconut source)
            raise _coconut_FunctionMatchError('elemAt(i, m) |> def ((k, v)) => _set(k, m, func(k, v))', _coconut_match_args)  #863 (line in Coconut source)
        return _coconut_tail_call_of(_set)(k, m, func(k, v))  #863 (line in Coconut source)

    return _coconut_tail_call_of((_coconut_lambda_1))(elemAt(i, m))  #863 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateAt)  #859 (line in Coconut source)


@_coconut_tco  #866 (line in Coconut source)
def deleteAt(i: int, m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #866 (line in Coconut source)
    """
    deleteAt :: Int -> Map k a -> Map k a
    """  #869 (line in Coconut source)
    return _coconut_tail_call_of(delete)(elemAt(i, m)[0], m)  #870 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteAt)  #866 (line in Coconut source)


@_coconut_tco  #873 (line in Coconut source)
def deleteFindMin(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]]):  #873 (line in Coconut source)
    """
    deleteFindMin :: Map k a -> ((k, a), Map k a)
    """  #876 (line in Coconut source)
    if m:  #877 (line in Coconut source)
        return (findMin(m), deleteMin(m))  #877 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.deleteFindMin: can not return the minimal element of an empty map")  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMin)  #873 (line in Coconut source)


@_coconut_tco  #880 (line in Coconut source)
def deleteFindMax(m: T.Mapping[T.Any, V]) -> (_coconut.typing.Tuple[(_coconut.typing.Tuple[T.Any, V]), T.Mapping[T.Any, V]]):  #880 (line in Coconut source)
    """
    deleteFindMax :: Map k a -> ((k, a), Map k a)
    """  #883 (line in Coconut source)
    if m:  #884 (line in Coconut source)
        return (findMax(m), deleteMax(m))  #884 (line in Coconut source)
    return _coconut_tail_call_of(error)("Map.deleteFindMax: can not return the maximal element of an empty map")  #884 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteFindMax)  #880 (line in Coconut source)


@_coconut_tco  #887 (line in Coconut source)
def updateMinWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #887 (line in Coconut source)
    """
    updateMinWithKey :: (k -> a -> Maybe a) -> Map k a -> Map k a
    """  #890 (line in Coconut source)
    if m:  #891 (line in Coconut source)
        return _coconut_tail_call_of(updateAt)(func, 0, m)  #891 (line in Coconut source)
    return m  #891 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMinWithKey)  #887 (line in Coconut source)


@_coconut_tco  #894 (line in Coconut source)
def updateMaxWithKey(func: _coconut.typing.Callable[[T.Any, V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #894 (line in Coconut source)
    """
    updateMaxWithKey :: (k -> a -> Maybe a) -> Map k a -> Map k a
    """  #897 (line in Coconut source)
    if m:  #898 (line in Coconut source)
        return _coconut_tail_call_of(updateAt)(func, len(m) - 1, m)  #898 (line in Coconut source)
    return m  #898 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMaxWithKey)  #894 (line in Coconut source)


@_coconut_tco  #901 (line in Coconut source)
def updateMin(func: _coconut.typing.Callable[[V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #901 (line in Coconut source)
    """
    updateMin :: (a -> Maybe a) -> Map k a -> Map k a
    """  #904 (line in Coconut source)
    return _coconut_tail_call_of(updateMinWithKey)(lambda _, v: func(v), m)  #905 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMin)  #901 (line in Coconut source)


@_coconut_tco  #908 (line in Coconut source)
def updateMax(func: _coconut.typing.Callable[[V], Maybe[V]], m: T.Mapping[T.Any, V]) -> T.Mapping[T.Any, V]:  #908 (line in Coconut source)
    """
    updateMax :: (a -> Maybe a) -> Map k a -> Map k a
    """  #911 (line in Coconut source)
    return _coconut_tail_call_of(updateMaxWithKey)(lambda _, v: func(v), m)  #912 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateMax)  #908 (line in Coconut source)


def argSet(m: T.Mapping[T.Any, V]) -> T.FrozenSet[T.Any]:  #915 (line in Coconut source)
    """
    argSet :: Map k a -> Set (Arg k a)
    """  #918 (line in Coconut source)
    from prelude.Data.Semigroup import Arg  #919 (line in Coconut source)
    return frozenset((Arg(k, v) for k, v in m.items()))  #920 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(argSet)  #915 (line in Coconut source)


__all__ = ["Map", "empty", "singleton", "fromList", "fromAscList", "fromDistinctAscList", "fromListWith", "fromListWithKey", "fromSet", "insert", "insertWith", "insertWithKey", "delete", "adjust", "adjustWithKey", "update", "alter", "alterF", "insertLookupWithKey", "updateLookupWithKey", "mapEither", "mapEitherWithKey", "mergeWithKey", "compose", "splitAt", "lookup", "index", "findWithDefault", "member", "notMember", "size", "null", "lookupLT", "lookupGT", "lookupLE", "lookupGE", "union", "unionWith", "unionWithKey", "unions", "unionsWith", "difference", "differenceWith", "intersection", "intersectionWith", "withoutKeys", "restrictKeys", "disjoint", "isSubmapOf", "map", "mapWithKey", "mapKeys", "mapKeysWith", "traverseWithKey", "mapAccum", "mapAccumWithKey", "mapMaybe", "mapMaybeWithKey", "foldr", "foldl", "foldrWithKey", "foldlWithKey", "foldMapWithKey", "elems", "keys", "keysSet", "toList", "assocs", "toAscList", "toDescList", "filter", "filterWithKey", "partition", "partitionWithKey", "split", "splitLookup", "lookupIndex", "findIndex", "elemAt", "take", "drop", "lookupMin", "lookupMax", "findMin", "findMax", "deleteMin", "deleteMax", "minViewWithKey", "maxViewWithKey", "minView", "maxView", "updateWithKey", "intersectionWithKey", "mapAccumRWithKey", "mapKeysMonotonic", "foldr_", "foldl_", "foldrWithKey_", "foldlWithKey_", "isSubmapOfBy", "isProperSubmapOf", "spanAntitone", "takeWhileAntitone", "dropWhileAntitone", "splitRoot", "updateAt", "deleteAt", "deleteFindMin", "deleteFindMax", "updateMinWithKey", "updateMaxWithKey", "updateMin", "updateMax", "argSet"]  #923 (line in Coconut source)
