#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94e55ef0

# Compiled with Coconut version 3.4.0-post_dev11
# This file was compiled from ../../../../prelude-source/Data/Map/Merge/Strict.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Map.Merge.Strict: merging two maps key by key with "tactics" for
the keys only in the first map, only in the second, and in both (the
containers package's merge API).

    merge(preserveMissing, dropMissing, zipWithMatched((k, x, y) => x + y), m1, m2)

is unionWith((+), ...) restricted to m1's keys. mergeA runs Applicative
tactics (traverseMissing, zipWithAMatched, ...), with their effects in
ascending key order.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev11', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)

from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)

#: a Map, as in Data.Map
if TYPE_CHECKING:  #20 (line in Coconut source)
    _Map: _coconut.typing.TypeAlias = 'T.Mapping[T.Any, T.Any]'  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _Map = _coconut_type_alias('_Map', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #20 (line in Coconut source)



class WhenMissing(_coconut.typing.NamedTuple("WhenMissing", [("run", '_coconut.typing.Callable[..., T.Any]'), ("applicative", 'bool')])):  #23 (line in Coconut source)
    """
    data WhenMissing f k x y
    -- what to do with a key that's only in one map: run(k, x) gives Maybe y
    --  (an f (Maybe y) when applicative), Nothing dropping the key
    """  #28 (line in Coconut source)
    __slots__ = ()  #23 (line in Coconut source)
    _coconut_is_data = True  #23 (line in Coconut source)
    __match_args__ = ('run', 'applicative')  #23 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #23 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #23 (line in Coconut source)
    def __eq__(self, other):  #23 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #23 (line in Coconut source)
    if not TYPE_CHECKING:  #23 (line in Coconut source)
        run: _coconut.typing.Callable[..., T.Any]  #23 (line in Coconut source)
        applicative: bool  #23 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #23 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #23 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #23 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #23 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, applicative,) = _coconut.data_field_getters(2)  #23 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #23 (line in Coconut source)

    @_coconut_tco  #29 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> WhenMissing:  #29 (line in Coconut source)
        return _coconut_tail_call_of(mapWhenMissing)(func, self)  #29 (line in Coconut source)


    def __repr__(self) -> str:  #31 (line in Coconut source)
        return "<WhenMissing>"  #31 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'applicative'))  #31 (line in Coconut source)

class WhenMatched(_coconut.typing.NamedTuple("WhenMatched", [("run", '_coconut.typing.Callable[..., T.Any]'), ("applicative", 'bool')])):  #34 (line in Coconut source)
    """
    data WhenMatched f k x y z
    -- what to do with a key that's in both maps: run(k, x, y) gives Maybe z
    --  (an f (Maybe z) when applicative), Nothing dropping the key
    """  #39 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ('run', 'applicative')  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        run: _coconut.typing.Callable[..., T.Any]  #34 (line in Coconut source)
        applicative: bool  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (run, applicative,) = _coconut.data_field_getters(2)  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

    @_coconut_tco  #40 (line in Coconut source)
    def __fmap__(self, func: T.Any) -> WhenMatched:  #40 (line in Coconut source)
        return _coconut_tail_call_of(mapWhenMatched)(func, self)  #40 (line in Coconut source)


    def __repr__(self) -> str:  #42 (line in Coconut source)
        return "<WhenMatched>"  #42 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('run', 'applicative'))  #42 (line in Coconut source)

if TYPE_CHECKING:  #45 (line in Coconut source)
    SimpleWhenMissing: _coconut.typing.TypeAlias = 'WhenMissing'  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    SimpleWhenMissing = _coconut_type_alias('SimpleWhenMissing', 'WhenMissing', _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    SimpleWhenMatched: _coconut.typing.TypeAlias = 'WhenMatched'  #46 (line in Coconut source)
else:  #46 (line in Coconut source)
    SimpleWhenMatched = _coconut_type_alias('SimpleWhenMatched', 'WhenMatched', _coconut.globals())  #46 (line in Coconut source)



# Tactics for keys in only one map:

#: dropMissing :: Applicative f => WhenMissing f k x y
dropMissing: WhenMissing = WhenMissing(lambda k, x: nothing, False)  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)

#: preserveMissing :: Applicative f => WhenMissing f k x x
preserveMissing: WhenMissing = WhenMissing(lambda k, x: Just(x), False)  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)

preserveMissing_ = preserveMissing  #57 (line in Coconut source)


def mapMissing(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> WhenMissing:  #60 (line in Coconut source)
    """
    mapMissing :: Applicative f => (k -> x -> y) -> WhenMissing f k x y
    """  #63 (line in Coconut source)
    return WhenMissing(lambda k, x: Just(func(k, x)), False)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMissing)  #60 (line in Coconut source)


def mapMaybeMissing(func: _coconut.typing.Callable[[T.Any, T.Any], Maybe]) -> WhenMissing:  #67 (line in Coconut source)
    """
    mapMaybeMissing :: Applicative f => (k -> x -> Maybe y) -> WhenMissing f k x y
    """  #70 (line in Coconut source)
    return WhenMissing(func, False)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeMissing)  #67 (line in Coconut source)


def filterMissing(pred: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> WhenMissing:  #74 (line in Coconut source)
    """
    filterMissing :: Applicative f => (k -> x -> Bool) -> WhenMissing f k x x
    """  #77 (line in Coconut source)
    return WhenMissing(lambda k, x: Just(x) if pred(k, x) else nothing, False)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterMissing)  #74 (line in Coconut source)


def traverseMissing(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> WhenMissing:  #81 (line in Coconut source)
    """
    traverseMissing :: Applicative f => (k -> x -> f y) -> WhenMissing f k x y
    """  #84 (line in Coconut source)
    return WhenMissing(lambda k, x: fmap(Just, func(k, x)), True)  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMissing)  #81 (line in Coconut source)


def traverseMaybeMissing(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> WhenMissing:  #88 (line in Coconut source)
    """
    traverseMaybeMissing :: Applicative f => (k -> x -> f (Maybe y)) -> WhenMissing f k x y
    """  #91 (line in Coconut source)
    return WhenMissing(func, True)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMaybeMissing)  #88 (line in Coconut source)


def filterAMissing(pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> WhenMissing:  #95 (line in Coconut source)
    """
    filterAMissing :: Applicative f => (k -> x -> f Bool) -> WhenMissing f k x x
    """  #98 (line in Coconut source)
    return WhenMissing(lambda k, x: fmap(lambda keep: Just(x) if keep else nothing, pred(k, x)), True)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterAMissing)  #95 (line in Coconut source)


def whenMissing(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], func_all: _coconut.typing.Callable[[_Map], T.Any]=ident) -> WhenMissing:  #102 (line in Coconut source)
    """
    whenMissing :: (k -> x -> f (Maybe y)) -> (Map k x -> f (Map k y)) -> WhenMissing f k x y
    -- traverseMaybeMissing(func) (func_all is supposed to be a faster way
    --  to run func on a whole map, but isn't used here)
    """  #107 (line in Coconut source)
    return WhenMissing(func, True)  #108 (line in Coconut source)


# Tactics for keys in both maps:

#: dropMatched :: Applicative f => WhenMatched f k x y z
if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenMissing)  #102 (line in Coconut source)


dropMatched: WhenMatched = WhenMatched(lambda k, x, y: nothing, False)  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


def zipWithMatched(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]) -> WhenMatched:  #117 (line in Coconut source)
    """
    zipWithMatched :: Applicative f => (k -> x -> y -> z) -> WhenMatched f k x y z
    """  #120 (line in Coconut source)
    return WhenMatched(lambda k, x, y: Just(func(k, x, y)), False)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithMatched)  #117 (line in Coconut source)


def zipWithMaybeMatched(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], Maybe]) -> WhenMatched:  #124 (line in Coconut source)
    """
    zipWithMaybeMatched :: Applicative f => (k -> x -> y -> Maybe z) -> WhenMatched f k x y z
    """  #127 (line in Coconut source)
    return WhenMatched(func, False)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithMaybeMatched)  #124 (line in Coconut source)


def zipWithAMatched(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]) -> WhenMatched:  #131 (line in Coconut source)
    """
    zipWithAMatched :: Applicative f => (k -> x -> y -> f z) -> WhenMatched f k x y z
    """  #134 (line in Coconut source)
    return WhenMatched(lambda k, x, y: fmap(Just, func(k, x, y)), True)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithAMatched)  #131 (line in Coconut source)


def zipWithMaybeAMatched(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]) -> WhenMatched:  #138 (line in Coconut source)
    """
    zipWithMaybeAMatched :: (k -> x -> y -> f (Maybe z)) -> WhenMatched f k x y z
    """  #141 (line in Coconut source)
    return WhenMatched(func, True)  #142 (line in Coconut source)


# Mapping over what tactics take and give:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithMaybeAMatched)  #138 (line in Coconut source)


def _mapping(func: _coconut.typing.Callable[[T.Any], T.Any], applicative: bool) -> _coconut.typing.Callable[[T.Any], T.Any]:  #148 (line in Coconut source)
    """Maps func over a tactic's results."""  #149 (line in Coconut source)
    return _coconut_partial(fmap, _coconut_partial(fmap, func)) if applicative else _coconut_partial(fmap, func)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping)  #148 (line in Coconut source)


def mapWhenMissing(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMissing) -> WhenMissing:  #153 (line in Coconut source)
    """
    mapWhenMissing :: Monad f => (a -> b) -> WhenMissing f k x a -> WhenMissing f k x b
    """  #156 (line in Coconut source)
    return WhenMissing(_coconut_base_compose(tactic.run, (_mapping(func, tactic.applicative), 0, False)), tactic.applicative)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWhenMissing)  #153 (line in Coconut source)


def mapWhenMatched(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMatched) -> WhenMatched:  #160 (line in Coconut source)
    """
    mapWhenMatched :: Functor f => (a -> b) -> WhenMatched f k x y a -> WhenMatched f k x y b
    """  #163 (line in Coconut source)
    return WhenMatched(_coconut_base_compose(tactic.run, (_mapping(func, tactic.applicative), 0, False)), tactic.applicative)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWhenMatched)  #160 (line in Coconut source)


def lmapWhenMissing(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMissing) -> WhenMissing:  #167 (line in Coconut source)
    """
    lmapWhenMissing :: (b -> a) -> WhenMissing f k a x -> WhenMissing f k b x
    """  #170 (line in Coconut source)
    return WhenMissing(lambda k, x: tactic.run(k, func(x)), tactic.applicative)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmapWhenMissing)  #167 (line in Coconut source)


def contramapFirstWhenMatched(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMatched) -> WhenMatched:  #174 (line in Coconut source)
    """
    contramapFirstWhenMatched :: (b -> a) -> WhenMatched f k a y z -> WhenMatched f k b y z
    """  #177 (line in Coconut source)
    return WhenMatched(lambda k, x, y: tactic.run(k, func(x), y), tactic.applicative)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapFirstWhenMatched)  #174 (line in Coconut source)


def contramapSecondWhenMatched(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMatched) -> WhenMatched:  #181 (line in Coconut source)
    """
    contramapSecondWhenMatched :: (b -> a) -> WhenMatched f k x a z -> WhenMatched f k x b z
    """  #184 (line in Coconut source)
    return WhenMatched(lambda k, x, y: tactic.run(k, x, func(y)), tactic.applicative)  #185 (line in Coconut source)


# Running merges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapSecondWhenMatched)  #181 (line in Coconut source)


def _steps(only1: WhenMissing, only2: WhenMissing, both: WhenMatched, m1: _Map, m2: _Map) -> T.List[T.Any]:  #191 (line in Coconut source)
    """Each key, in ascending order, with its tactic and the arguments to run it on."""  #192 (line in Coconut source)
    return [(k, _step(only1, only2, both, m1, m2, k)) for k in sorted({*m1, *m2})]  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_steps)  #191 (line in Coconut source)


if TYPE_CHECKING:  #196 (line in Coconut source)
    def _step(only1: WhenMissing, only2: WhenMissing, both: WhenMatched, m1: _Map, m2: _Map, k: T.Any) -> T.Any:  #196 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    @_coconut_match_params('0 only1, only2, both, m1, m2, k', {"only1": 'WhenMissing', "only2": 'WhenMissing', "both": 'WhenMatched', "m1": '_Map', "m2": '_Map', "k": 'T.Any', "return": 'T.Any'})  #196 (line in Coconut source)
    def _step(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #196 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #196 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #196 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #196 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #196 (line in Coconut source)
        if TYPE_CHECKING:  #196 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #196 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #196 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #196 (line in Coconut source)
        if not _coconut_match_check_0:  #198 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #198 (line in Coconut source)
            _coconut_match_set_name_both = _coconut_sentinel  #198 (line in Coconut source)
            _coconut_match_set_name_m1 = _coconut_sentinel  #198 (line in Coconut source)
            _coconut_match_set_name_m2 = _coconut_sentinel  #198 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #198 (line in Coconut source)
            if TYPE_CHECKING:  #198 (line in Coconut source)
                both = _coconut_sentinel  #198 (line in Coconut source)
                m1 = _coconut_sentinel  #198 (line in Coconut source)
                m2 = _coconut_sentinel  #198 (line in Coconut source)
                k = _coconut_sentinel  #198 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 2) != ("both" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("m1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("m2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("k" in _coconut_match_kwargs)):  #198 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("both")  #198 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m1")  #198 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("m2")  #198 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("k")  #198 (line in Coconut source)
                _coconut_match_set_name_both = _coconut_match_temp_0  #198 (line in Coconut source)
                _coconut_match_set_name_m1 = _coconut_match_temp_1  #198 (line in Coconut source)
                _coconut_match_set_name_m2 = _coconut_match_temp_2  #198 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_3  #198 (line in Coconut source)
                if not _coconut_match_kwargs:  #198 (line in Coconut source)
                    _coconut_match_check_0 = True  #198 (line in Coconut source)
            if _coconut_match_check_0:  #198 (line in Coconut source)
                if _coconut_match_set_name_both is not _coconut_sentinel:  #198 (line in Coconut source)
                    both = _coconut_match_set_name_both  #198 (line in Coconut source)
                if _coconut_match_set_name_m1 is not _coconut_sentinel:  #198 (line in Coconut source)
                    m1 = _coconut_match_set_name_m1  #198 (line in Coconut source)
                if _coconut_match_set_name_m2 is not _coconut_sentinel:  #198 (line in Coconut source)
                    m2 = _coconut_match_set_name_m2  #198 (line in Coconut source)
                if _coconut_match_set_name_k is not _coconut_sentinel:  #198 (line in Coconut source)
                    k = _coconut_match_set_name_k  #198 (line in Coconut source)
            if _coconut_match_check_0 and not (k in m1 and k in m2):  #198 (line in Coconut source)
                _coconut_match_check_0 = False  #198 (line in Coconut source)

            if _coconut_match_check_0:  #198 (line in Coconut source)

                    if TYPE_CHECKING:  #198 (line in Coconut source)
                        assert k in m1 and k in m2  #198 (line in Coconut source)
                    return (both, (k, m1[k], m2[k]))  #198 (line in Coconut source)

        if not _coconut_match_check_0:  #199 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #199 (line in Coconut source)
            _coconut_match_set_name_only1 = _coconut_sentinel  #199 (line in Coconut source)
            _coconut_match_set_name_m1 = _coconut_sentinel  #199 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #199 (line in Coconut source)
            if TYPE_CHECKING:  #199 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #199 (line in Coconut source)
                only1 = _coconut_sentinel  #199 (line in Coconut source)
                m1 = _coconut_sentinel  #199 (line in Coconut source)
                k = _coconut_sentinel  #199 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("only1" not in _coconut_match_kwargs) and ("m1" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("k" in _coconut_match_kwargs)):  #199 (line in Coconut source)
                _coconut_match_set_name_only1 = _coconut_match_args[0]  #199 (line in Coconut source)
                _coconut_match_set_name_m1 = _coconut_match_args[3]  #199 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("k")  #199 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_4  #199 (line in Coconut source)
                if not _coconut_match_kwargs:  #199 (line in Coconut source)
                    _coconut_match_check_0 = True  #199 (line in Coconut source)
            if _coconut_match_check_0:  #199 (line in Coconut source)
                if _coconut_match_set_name_only1 is not _coconut_sentinel:  #199 (line in Coconut source)
                    only1 = _coconut_match_set_name_only1  #199 (line in Coconut source)
                if _coconut_match_set_name_m1 is not _coconut_sentinel:  #199 (line in Coconut source)
                    m1 = _coconut_match_set_name_m1  #199 (line in Coconut source)
                if _coconut_match_set_name_k is not _coconut_sentinel:  #199 (line in Coconut source)
                    k = _coconut_match_set_name_k  #199 (line in Coconut source)
            if _coconut_match_check_0 and not (k in m1):  #199 (line in Coconut source)
                _coconut_match_check_0 = False  #199 (line in Coconut source)

            if _coconut_match_check_0:  #199 (line in Coconut source)

                    if TYPE_CHECKING:  #199 (line in Coconut source)
                        assert k in m1  #199 (line in Coconut source)
                    return (only1, (k, m1[k]))  #199 (line in Coconut source)

        if not _coconut_match_check_0:  #200 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #200 (line in Coconut source)
            _coconut_match_set_name_only2 = _coconut_sentinel  #200 (line in Coconut source)
            _coconut_match_set_name_m2 = _coconut_sentinel  #200 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #200 (line in Coconut source)
            if TYPE_CHECKING:  #200 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #200 (line in Coconut source)
                only2 = _coconut_sentinel  #200 (line in Coconut source)
                m2 = _coconut_sentinel  #200 (line in Coconut source)
                k = _coconut_sentinel  #200 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ("only2" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("m2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("k" in _coconut_match_kwargs)):  #200 (line in Coconut source)
                _coconut_match_set_name_only2 = _coconut_match_args[1]  #200 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("m2")  #200 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("k")  #200 (line in Coconut source)
                _coconut_match_set_name_m2 = _coconut_match_temp_5  #200 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_6  #200 (line in Coconut source)
                if not _coconut_match_kwargs:  #200 (line in Coconut source)
                    _coconut_match_check_0 = True  #200 (line in Coconut source)
            if _coconut_match_check_0:  #200 (line in Coconut source)
                if _coconut_match_set_name_only2 is not _coconut_sentinel:  #200 (line in Coconut source)
                    only2 = _coconut_match_set_name_only2  #200 (line in Coconut source)
                if _coconut_match_set_name_m2 is not _coconut_sentinel:  #200 (line in Coconut source)
                    m2 = _coconut_match_set_name_m2  #200 (line in Coconut source)
                if _coconut_match_set_name_k is not _coconut_sentinel:  #200 (line in Coconut source)
                    k = _coconut_match_set_name_k  #200 (line in Coconut source)

            if _coconut_match_check_0:  #200 (line in Coconut source)

                    return (only2, (k, m2[k]))  #200 (line in Coconut source)



        if _coconut_match_check_0 is False:  #196 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step:', _coconut_match_args)  #196 (line in Coconut source)




def _collect(results: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, Maybe])]) -> _Map:  #203 (line in Coconut source)
    return _coconut_frozendict({k: r.x for k, r in results if (isinstance)(r, Just)})  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #203 (line in Coconut source)


if TYPE_CHECKING:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def _run_pure(tactic: _coconut.typing.Union[WhenMissing, WhenMatched], args: T.Tuple[T.Any, ...]) -> Maybe:  #207 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    @_coconut_match_params('0 tactic, args', {"tactic": '_coconut.typing.Union[WhenMissing, WhenMatched]', "args": 'T.Tuple[T.Any, ...]', "return": 'Maybe'})  #208 (line in Coconut source)
    def _run_pure(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #207 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #207 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error()  #207 (line in Coconut source)
        if _coconut_match_first_arg is not _coconut_sentinel:  #207 (line in Coconut source)
            _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #207 (line in Coconut source)
        if TYPE_CHECKING:  #207 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #207 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #207 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #207 (line in Coconut source)
        if not _coconut_match_check_1:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #209 (line in Coconut source)
            _coconut_match_set_name_tactic = _coconut_sentinel  #209 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                tactic = _coconut_sentinel  #209 (line in Coconut source)
                args = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tactic" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tactic")  #209 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #209 (line in Coconut source)
                _coconut_match_set_name_tactic = _coconut_match_temp_7  #209 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_8  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                if _coconut_match_set_name_tactic is not _coconut_sentinel:  #209 (line in Coconut source)
                    tactic = _coconut_match_set_name_tactic  #209 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #209 (line in Coconut source)
                    args = _coconut_match_set_name_args  #209 (line in Coconut source)
            if _coconut_match_check_1 and not (not tactic.applicative):  #209 (line in Coconut source)
                _coconut_match_check_1 = False  #209 (line in Coconut source)

            if _coconut_match_check_1:  #209 (line in Coconut source)

                    if TYPE_CHECKING:  #209 (line in Coconut source)
                        assert not tactic.applicative  #209 (line in Coconut source)
                    return _coconut_tail_call_of(tactic.run)(*args)  #209 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #210 (line in Coconut source)
            if TYPE_CHECKING:  #210 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #210 (line in Coconut source)
            if _coconut_match_args_len == 2:  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)

            if _coconut_match_check_1:  #210 (line in Coconut source)

                    raise TypeError("merge needs pure tactics; use mergeA for Applicative ones (traverseMissing, zipWithAMatched, ...)")  #211 (line in Coconut source)



        if _coconut_match_check_1 is False:  #207 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_pure:', _coconut_match_args)  #207 (line in Coconut source)




@_coconut_tco  #216 (line in Coconut source)
def merge(only1: WhenMissing, only2: WhenMissing, both: WhenMatched, m1: _Map, m2: _Map) -> _Map:  #216 (line in Coconut source)
    """
    merge :: Ord k => SimpleWhenMissing k a c -> SimpleWhenMissing k b c -> SimpleWhenMatched k a b c -> Map k a -> Map k b -> Map k c
    -- runs only1 on the keys only in m1, only2 on those only in m2, and both
    --  on those in both
    """  #221 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(((k, _run_pure(tactic, args)) for k, (tactic, args) in _steps(only1, only2, both, m1, m2)))  #222 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #216 (line in Coconut source)


@_coconut_tco  #225 (line in Coconut source)
def _run_applicative(tactic: _coconut.typing.Union[WhenMissing, WhenMatched], args: T.Tuple[T.Any, ...]) -> T.Any:  #225 (line in Coconut source)
    if tactic.applicative:  #226 (line in Coconut source)
        return _coconut_tail_call_of(tactic.run)(*args)  #226 (line in Coconut source)
    return _coconut_tail_call_of(pure)(tactic.run(*args))  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_applicative)  #225 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def mergeA(only1: WhenMissing, only2: WhenMissing, both: WhenMatched, m1: _Map, m2: _Map) -> T.Any:  #229 (line in Coconut source)
    """
    mergeA :: (Applicative f, Ord k) => WhenMissing f k a c -> WhenMissing f k b c -> WhenMatched f k a b c -> Map k a -> Map k b -> f (Map k c)
    -- merge with Applicative tactics, run in ascending key order
    """  #233 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda r: (k, r), _run_applicative(tactic, args))) for [k, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [tactic, args] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #234 (line in Coconut source)
    else:  #234 (line in Coconut source)
        @_coconut_tco  #234 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #234 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)
            _coconut_match_check_2 = False  #234 (line in Coconut source)
            _coconut_match_temp_9 = False  #234 (line in Coconut source)
            _coconut_match_temp_10 = False  #234 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_sentinel  #234 (line in Coconut source)
            _coconut_match_set_name_tactic = _coconut_sentinel  #234 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_sentinel  #234 (line in Coconut source)
            if TYPE_CHECKING:  #234 (line in Coconut source)
                k = _coconut_sentinel  #234 (line in Coconut source)
                tactic = _coconut_sentinel  #234 (line in Coconut source)
                args = _coconut_sentinel  #234 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error()  #234 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #234 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #234 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
            if _coconut_match_args_len == 1:  #234 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #234 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_11, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_11, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_11) == 2):  #234 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut.isinstance(_coconut_match_temp_11, _coconut.str_like_types)  #234 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_temp_11[0]  #234 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11[1]  #234 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_12, (_coconut.tuple, _coconut.list)) or _coconut.isinstance(_coconut_match_temp_12, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_12) == 2):  #234 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut.isinstance(_coconut_match_temp_12, _coconut.str_like_types)  #234 (line in Coconut source)
                        _coconut_match_set_name_tactic = _coconut_match_temp_12[0]  #234 (line in Coconut source)
                        _coconut_match_set_name_args = _coconut_match_temp_12[1]  #234 (line in Coconut source)
                        if not _coconut_match_kwargs:  #234 (line in Coconut source)
                            _coconut_match_check_2 = True  #234 (line in Coconut source)
            if _coconut_match_check_2:  #234 (line in Coconut source)
                if _coconut_match_set_name_k is not _coconut_sentinel:  #234 (line in Coconut source)
                    k = _coconut_match_set_name_k  #234 (line in Coconut source)
                if _coconut_match_set_name_tactic is not _coconut_sentinel:  #234 (line in Coconut source)
                    tactic = _coconut_match_set_name_tactic  #234 (line in Coconut source)
                if _coconut_match_set_name_args is not _coconut_sentinel:  #234 (line in Coconut source)
                    args = _coconut_match_set_name_args  #234 (line in Coconut source)
            if _coconut_match_check_2 and (_coconut_match_temp_9 or _coconut_match_temp_10):  #234 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'(def ((k, (tactic, args))) => fmap(r => (k, r), _run_applicative(tactic, args)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #234 (line in Coconut source)
            if _coconut_match_check_2 is False:  #234 (line in Coconut source)
                raise _coconut_FunctionMatchError('(def ((k, (tactic, args))) => fmap(r => (k, r), _run_applicative(tactic, args)))', _coconut_match_args)  #234 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda r: (k, r), _run_applicative(tactic, args))  #234 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(_collect, (traverse)((((lambda _coconut_lambda_arg_0: ([(fmap(lambda r: (k, r), _run_applicative(tactic, args))) for [k, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [tactic, args] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), _steps(only1, only2, both, m1, m2)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeA)  #229 (line in Coconut source)


@_coconut_tco  #239 (line in Coconut source)
def runWhenMissing(tactic: WhenMissing, k: T.Any, x: T.Any) -> T.Any:  #239 (line in Coconut source)
    """
    runWhenMissing :: WhenMissing f k x y -> k -> x -> f (Maybe y)
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(_run_applicative)(tactic, (k, x))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWhenMissing)  #239 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def runWhenMatched(tactic: WhenMatched, k: T.Any, x: T.Any, y: T.Any) -> T.Any:  #246 (line in Coconut source)
    """
    runWhenMatched :: WhenMatched f k x y z -> k -> x -> y -> f (Maybe z)
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(_run_applicative)(tactic, (k, x, y))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWhenMatched)  #246 (line in Coconut source)


__all__ = ["WhenMissing", "WhenMatched", "SimpleWhenMissing", "SimpleWhenMatched", "dropMissing", "preserveMissing", "preserveMissing_", "mapMissing", "mapMaybeMissing", "filterMissing", "traverseMissing", "traverseMaybeMissing", "filterAMissing", "zipWithMatched", "zipWithMaybeMatched", "zipWithAMatched", "zipWithMaybeAMatched", "merge", "mergeA", "runWhenMissing", "runWhenMatched", "whenMissing", "dropMatched", "mapWhenMissing", "mapWhenMatched", "lmapWhenMissing", "contramapFirstWhenMatched", "contramapSecondWhenMatched"]  #253 (line in Coconut source)
