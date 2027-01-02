#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x421aef7e

# Compiled with Coconut version 3.4.0-post_dev144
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)

from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.classes import fmap  #16 (line in Coconut source)
from prelude.base.foldable import traverse  #17 (line in Coconut source)

#: a Map, as in Data.Map
if TYPE_CHECKING:  #20 (line in Coconut source)
    _Map = _coconut.TypeAliasType("_Map", 'T.Mapping[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #20 (line in Coconut source)
else:  #20 (line in Coconut source)
    _Map = _coconut_type_alias('_Map', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #20 (line in Coconut source)



class WhenMissing(_coconut.NamedTuple("WhenMissing", [("run", '_coconut.typing.Callable[..., T.Any]'), ("applicative", 'bool')])):  #23 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #23 (line in Coconut source)
    def __hash__(self):  #23 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #23 (line in Coconut source)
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

class WhenMatched(_coconut.NamedTuple("WhenMatched", [("run", '_coconut.typing.Callable[..., T.Any]'), ("applicative", 'bool')])):  #34 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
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
    SimpleWhenMissing = _coconut.TypeAliasType("SimpleWhenMissing", 'WhenMissing')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    SimpleWhenMissing = _coconut_type_alias('SimpleWhenMissing', 'WhenMissing', _coconut.globals())  #45 (line in Coconut source)

if TYPE_CHECKING:  #46 (line in Coconut source)
    SimpleWhenMatched = _coconut.TypeAliasType("SimpleWhenMatched", 'WhenMatched')  # type: _coconut.typing.TypeAlias  #46 (line in Coconut source)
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


def whenMissing(  #102 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #103 (line in Coconut source)
    func_all: _coconut.typing.Callable[[_Map], T.Any]=ident  #104 (line in Coconut source)
    ) -> WhenMissing:  #105 (line in Coconut source)
    """
    whenMissing :: (k -> x -> f (Maybe y)) -> (Map k x -> f (Map k y)) -> WhenMissing f k x y
    -- traverseMaybeMissing(func) (func_all is supposed to be a faster way
    --  to run func on a whole map, but isn't used here)
    """  #110 (line in Coconut source)
    return WhenMissing(func, True)  #111 (line in Coconut source)


# Tactics for keys in both maps:

#: dropMatched :: Applicative f => WhenMatched f k x y z
if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenMissing)  #102 (line in Coconut source)


dropMatched: WhenMatched = WhenMatched(lambda k, x, y: nothing, False)  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


def zipWithMatched(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]) -> WhenMatched:  #120 (line in Coconut source)
    """
    zipWithMatched :: Applicative f => (k -> x -> y -> z) -> WhenMatched f k x y z
    """  #123 (line in Coconut source)
    return WhenMatched(lambda k, x, y: Just(func(k, x, y)), False)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithMatched)  #120 (line in Coconut source)


def zipWithMaybeMatched(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], Maybe]) -> WhenMatched:  #127 (line in Coconut source)
    """
    zipWithMaybeMatched :: Applicative f => (k -> x -> y -> Maybe z) -> WhenMatched f k x y z
    """  #130 (line in Coconut source)
    return WhenMatched(func, False)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithMaybeMatched)  #127 (line in Coconut source)


def zipWithAMatched(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]) -> WhenMatched:  #134 (line in Coconut source)
    """
    zipWithAMatched :: Applicative f => (k -> x -> y -> f z) -> WhenMatched f k x y z
    """  #137 (line in Coconut source)
    return WhenMatched(lambda k, x, y: fmap(Just, func(k, x, y)), True)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithAMatched)  #134 (line in Coconut source)


def zipWithMaybeAMatched(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any]) -> WhenMatched:  #141 (line in Coconut source)
    """
    zipWithMaybeAMatched :: (k -> x -> y -> f (Maybe z)) -> WhenMatched f k x y z
    """  #144 (line in Coconut source)
    return WhenMatched(func, True)  #145 (line in Coconut source)


# Mapping over what tactics take and give:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithMaybeAMatched)  #141 (line in Coconut source)


def _mapping(func: _coconut.typing.Callable[[T.Any], T.Any], applicative: bool) -> _coconut.typing.Callable[[T.Any], T.Any]:  #151 (line in Coconut source)
    """Maps func over a tactic's results."""  #152 (line in Coconut source)
    return _coconut_partial(fmap, _coconut_partial(fmap, func)) if applicative else _coconut_partial(fmap, func)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mapping)  #151 (line in Coconut source)


def mapWhenMissing(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMissing) -> WhenMissing:  #156 (line in Coconut source)
    """
    mapWhenMissing :: Monad f => (a -> b) -> WhenMissing f k x a -> WhenMissing f k x b
    """  #159 (line in Coconut source)
    return WhenMissing(_coconut_base_compose(tactic.run, (_mapping(func, tactic.applicative), 0, False)), tactic.applicative)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWhenMissing)  #156 (line in Coconut source)


def mapWhenMatched(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMatched) -> WhenMatched:  #163 (line in Coconut source)
    """
    mapWhenMatched :: Functor f => (a -> b) -> WhenMatched f k x y a -> WhenMatched f k x y b
    """  #166 (line in Coconut source)
    return WhenMatched(_coconut_base_compose(tactic.run, (_mapping(func, tactic.applicative), 0, False)), tactic.applicative)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapWhenMatched)  #163 (line in Coconut source)


def lmapWhenMissing(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMissing) -> WhenMissing:  #170 (line in Coconut source)
    """
    lmapWhenMissing :: (b -> a) -> WhenMissing f k a x -> WhenMissing f k b x
    """  #173 (line in Coconut source)
    return WhenMissing(lambda k, x: tactic.run(k, func(x)), tactic.applicative)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmapWhenMissing)  #170 (line in Coconut source)


def contramapFirstWhenMatched(func: _coconut.typing.Callable[[T.Any], T.Any], tactic: WhenMatched) -> WhenMatched:  #177 (line in Coconut source)
    """
    contramapFirstWhenMatched :: (b -> a) -> WhenMatched f k a y z -> WhenMatched f k b y z
    """  #180 (line in Coconut source)
    return WhenMatched(lambda k, x, y: tactic.run(k, func(x), y), tactic.applicative)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapFirstWhenMatched)  #177 (line in Coconut source)


def contramapSecondWhenMatched(  #184 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any], T.Any],  #185 (line in Coconut source)
    tactic: WhenMatched  #186 (line in Coconut source)
    ) -> WhenMatched:  #187 (line in Coconut source)
    """
    contramapSecondWhenMatched :: (b -> a) -> WhenMatched f k x a z -> WhenMatched f k x b z
    """  #190 (line in Coconut source)
    return WhenMatched(lambda k, x, y: tactic.run(k, x, func(y)), tactic.applicative)  #191 (line in Coconut source)


# Running merges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapSecondWhenMatched)  #184 (line in Coconut source)


def _steps(  #197 (line in Coconut source)
    only1: WhenMissing,  #198 (line in Coconut source)
    only2: WhenMissing,  #199 (line in Coconut source)
    both: WhenMatched,  #200 (line in Coconut source)
    m1: _Map,  #201 (line in Coconut source)
    m2: _Map  #202 (line in Coconut source)
    ) -> T.List[T.Any]:  #203 (line in Coconut source)
    """Each key, in ascending order, with its tactic and the arguments to run it on."""  #204 (line in Coconut source)
    return [(k, _step(only1, only2, both, m1, m2, k)) for k in sorted({*m1, *m2})]  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_steps)  #197 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    def _step(only1: WhenMissing, only2: WhenMissing, both: WhenMatched, m1: _Map, m2: _Map, k: T.Any) -> T.Any:  #208 (line in Coconut source)

        _coconut_case_k_0 = k  #217 (line in Coconut source)
        if _coconut_case_k_0 in m1 and _coconut_case_k_0 in m2:  #217 (line in Coconut source)
            return (both, (_coconut_case_k_0, m1[_coconut_case_k_0], m2[_coconut_case_k_0]))  #217 (line in Coconut source)
        _coconut_case_k_1 = k  #218 (line in Coconut source)
        if _coconut_case_k_1 in m1:  #218 (line in Coconut source)
            return (only1, (_coconut_case_k_1, m1[_coconut_case_k_1]))  #218 (line in Coconut source)
        return (only2, (k, m2[k]))  #219 (line in Coconut source)


else:  #208 (line in Coconut source)
    @_coconut_match_params('0 only1, only2, both, m1, m2, k', {"only1": 'WhenMissing', "only2": 'WhenMissing', "both": 'WhenMatched', "m1": '_Map', "m2": '_Map', "k": 'T.Any', "return": 'T.Any'})  #208 (line in Coconut source)
    def _step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
        if not _coconut_match_check_0:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 6) and ((_coconut_match_args_len > 2) != ("both" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("m1" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 4) != ("m2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("k" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("both")  #217 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("m1")  #217 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("m2")  #217 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("k")  #217 (line in Coconut source)
                _coconut_match_set_name_both = _coconut_match_temp_0  #217 (line in Coconut source)
                _coconut_match_set_name_m1 = _coconut_match_temp_1  #217 (line in Coconut source)
                _coconut_match_set_name_m2 = _coconut_match_temp_2  #217 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_3  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_0 = True  #217 (line in Coconut source)
            if _coconut_match_check_0:  #217 (line in Coconut source)
                both = _coconut_match_set_name_both  #217 (line in Coconut source)
                m1 = _coconut_match_set_name_m1  #217 (line in Coconut source)
                m2 = _coconut_match_set_name_m2  #217 (line in Coconut source)
                k = _coconut_match_set_name_k  #217 (line in Coconut source)
                if k in m1 and k in m2:  #217 (line in Coconut source)

                    return (both, (k, m1[k], m2[k]))  #217 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut_match_check_0 = False  #217 (line in Coconut source)

        if not _coconut_match_check_0:  #218 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (5 <= _coconut_match_args_len <= 6) and ("only1" not in _coconut_match_kwargs) and ("m1" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 5) != ("k" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                _coconut_match_set_name_only1 = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_set_name_m1 = _coconut_match_args[3]  #218 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("k")  #218 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_4  #218 (line in Coconut source)
                if not _coconut_match_kwargs:  #218 (line in Coconut source)
                    _coconut_match_check_0 = True  #218 (line in Coconut source)
            if _coconut_match_check_0:  #218 (line in Coconut source)
                only1 = _coconut_match_set_name_only1  #218 (line in Coconut source)
                m1 = _coconut_match_set_name_m1  #218 (line in Coconut source)
                k = _coconut_match_set_name_k  #218 (line in Coconut source)
                if k in m1:  #218 (line in Coconut source)

                    return (only1, (k, m1[k]))  #218 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    _coconut_match_check_0 = False  #218 (line in Coconut source)

        if not _coconut_match_check_0:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 6 and not _coconut_match_kwargs or (4 <= _coconut_match_args_len <= 6) and ("only2" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 4) != ("m2" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 5) != ("k" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_set_name_only2 = _coconut_match_args[1]  #219 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[4] if _coconut_match_args_len > 4 else _coconut_match_kwargs.pop("m2")  #219 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[5] if _coconut_match_args_len > 5 else _coconut_match_kwargs.pop("k")  #219 (line in Coconut source)
                _coconut_match_set_name_m2 = _coconut_match_temp_5  #219 (line in Coconut source)
                _coconut_match_set_name_k = _coconut_match_temp_6  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_0 = True  #219 (line in Coconut source)
            if _coconut_match_check_0:  #219 (line in Coconut source)
                only2 = _coconut_match_set_name_only2  #219 (line in Coconut source)
                m2 = _coconut_match_set_name_m2  #219 (line in Coconut source)
                k = _coconut_match_set_name_k  #219 (line in Coconut source)

                return (only2, (k, m2[k]))  #219 (line in Coconut source)



        if _coconut_match_check_0 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _step', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




def _collect(results: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, Maybe])]) -> _Map:  #222 (line in Coconut source)
    return _coconut_frozendict({k: r.x for k, r in results if (isinstance)(r, Just)})  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collect)  #222 (line in Coconut source)


if TYPE_CHECKING:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    def _run_pure(tactic: _coconut.typing.Union[WhenMissing, WhenMatched], args: T.Tuple[T.Any, ...]) -> Maybe:  #226 (line in Coconut source)

        if not tactic.applicative:  #228 (line in Coconut source)
            return tactic.run(*args)  #228 (line in Coconut source)
        raise TypeError(  #230 (line in Coconut source)
            "merge needs pure tactics; use mergeA for Applicative ones (traverseMissing, zipWithAMatched, ...)")  #231 (line in Coconut source)


else:  #226 (line in Coconut source)
    @_coconut_tco  #226 (line in Coconut source)
    @_coconut_match_params('0 tactic, args', {"tactic": '_coconut.typing.Union[WhenMissing, WhenMatched]', "args": 'T.Tuple[T.Any, ...]', "return": 'Maybe'})  #226 (line in Coconut source)
    def _run_pure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #226 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #226 (line in Coconut source)
        if not _coconut_match_check_1:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tactic" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tactic")  #228 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #228 (line in Coconut source)
                _coconut_match_set_name_tactic = _coconut_match_temp_7  #228 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_8  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_1 = True  #228 (line in Coconut source)
            if _coconut_match_check_1:  #228 (line in Coconut source)
                tactic = _coconut_match_set_name_tactic  #228 (line in Coconut source)
                args = _coconut_match_set_name_args  #228 (line in Coconut source)
                if not tactic.applicative:  #228 (line in Coconut source)

                    return _coconut_tail_call_of(tactic.run)(*args)  #228 (line in Coconut source)
                else:  #228 (line in Coconut source)
                    _coconut_match_check_1 = False  #228 (line in Coconut source)

        if not _coconut_match_check_1:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 2:  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_1 = True  #229 (line in Coconut source)
            if _coconut_match_check_1:  #229 (line in Coconut source)

                raise TypeError(  #230 (line in Coconut source)
                    "merge needs pure tactics; use mergeA for Applicative ones (traverseMissing, zipWithAMatched, ...)")  #231 (line in Coconut source)



        if _coconut_match_check_1 is False:  #226 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _run_pure', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)




@_coconut_tco  #235 (line in Coconut source)
def merge(  #235 (line in Coconut source)
    only1: WhenMissing,  #236 (line in Coconut source)
    only2: WhenMissing,  #237 (line in Coconut source)
    both: WhenMatched,  #238 (line in Coconut source)
    m1: _Map,  #239 (line in Coconut source)
    m2: _Map  #240 (line in Coconut source)
    ) -> _Map:  #241 (line in Coconut source)
    """
    merge :: Ord k => SimpleWhenMissing k a c -> SimpleWhenMissing k b c -> SimpleWhenMatched k a b c -> Map k a -> Map k b -> Map k c
    -- runs only1 on the keys only in m1, only2 on those only in m2, and both
    --  on those in both
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(_collect)(  #247 (line in Coconut source)
        ((k, _run_pure(tactic, args))  #248 (line in Coconut source)
        for k, (tactic, args) in _steps(only1, only2, both, m1, m2)))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #235 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def _run_applicative(  #253 (line in Coconut source)
    tactic: _coconut.typing.Union[WhenMissing, WhenMatched],  #254 (line in Coconut source)
    args: T.Tuple[T.Any, ...]  #255 (line in Coconut source)
    ) -> T.Any:  #256 (line in Coconut source)
    if tactic.applicative:  #257 (line in Coconut source)
        return _coconut_tail_call_of(tactic.run)(*args)  #257 (line in Coconut source)
    return _coconut_tail_call_of(pure)(tactic.run(*args))  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_applicative)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def mergeA(  #260 (line in Coconut source)
    only1: WhenMissing,  #261 (line in Coconut source)
    only2: WhenMissing,  #262 (line in Coconut source)
    both: WhenMatched,  #263 (line in Coconut source)
    m1: _Map,  #264 (line in Coconut source)
    m2: _Map  #265 (line in Coconut source)
    ) -> T.Any:  #266 (line in Coconut source)
    """
    mergeA :: (Applicative f, Ord k) => WhenMissing f k a c -> WhenMissing f k b c -> WhenMatched f k a b c -> Map k a -> Map k b -> f (Map k c)
    -- merge with Applicative tactics, run in ascending key order
    """  #270 (line in Coconut source)
    if TYPE_CHECKING:  #271 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(fmap(lambda r: (k, r), _run_applicative(tactic, args))) for [k, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [tactic, args] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0]))  #272 (line in Coconut source)
    else:  #271 (line in Coconut source)
        @_coconut_tco  #271 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #271 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #271 (line in Coconut source)
            if TYPE_CHECKING:  #271 (line in Coconut source)
                _coconut_match_set_name_k = _coconut.unmatched  #271 (line in Coconut source)
                _coconut_match_set_name_tactic = _coconut.unmatched  #271 (line in Coconut source)
                _coconut_match_set_name_args = _coconut.unmatched  #271 (line in Coconut source)
                k = _coconut.unmatched  #272 (line in Coconut source)
                tactic = _coconut.unmatched  #272 (line in Coconut source)
                args = _coconut.unmatched  #272 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #271 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #271 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #271 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((k, (tactic, args)))', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)
            _coconut_match_temp_9 = _coconut_match_args[0]  #271 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 2)):  #271 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((k, (tactic, args)))', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)
            _coconut_match_set_name_k = _coconut_match_temp_9[0]  #271 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_temp_9[1]  #271 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2)):  #271 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((k, (tactic, args)))', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)
            _coconut_match_set_name_tactic = _coconut_match_temp_10[0]  #271 (line in Coconut source)
            _coconut_match_set_name_args = _coconut_match_temp_10[1]  #271 (line in Coconut source)
            if _coconut_match_kwargs:  #271 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((k, (tactic, args)))', _coconut_match_args, _coconut_match_kwargs)  #271 (line in Coconut source)
            k = _coconut_match_set_name_k  #271 (line in Coconut source)
            tactic = _coconut_match_set_name_tactic  #271 (line in Coconut source)
            args = _coconut_match_set_name_args  #271 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #271 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((k, (tactic, args)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #271 (line in Coconut source)
            return _coconut_tail_call_of(fmap)(lambda r: (k, r), _run_applicative(tactic, args))  #272 (line in Coconut source)

    return _coconut_tail_call_of((fmap))(_collect,  #273 (line in Coconut source)
        (traverse)(  #271 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([(fmap(lambda r: (k, r), _run_applicative(tactic, args))) for [k, _coconut_lambda_arg_0_1] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ()) for [tactic, args] in ((_coconut_lambda_arg_0_1,) if _coconut.isinstance(_coconut_lambda_arg_0_1, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #272 (line in Coconut source)
        _steps(only1, only2, both, m1, m2)))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeA)  #260 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def runWhenMissing(tactic: WhenMissing, k: T.Any, x: T.Any) -> T.Any:  #276 (line in Coconut source)
    """
    runWhenMissing :: WhenMissing f k x y -> k -> x -> f (Maybe y)
    """  #279 (line in Coconut source)
    return _coconut_tail_call_of(_run_applicative)(tactic, (k, x))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWhenMissing)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def runWhenMatched(tactic: WhenMatched, k: T.Any, x: T.Any, y: T.Any) -> T.Any:  #283 (line in Coconut source)
    """
    runWhenMatched :: WhenMatched f k x y z -> k -> x -> y -> f (Maybe z)
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of(_run_applicative)(tactic, (k, x, y))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWhenMatched)  #283 (line in Coconut source)


__all__ = [  #290 (line in Coconut source)
    "WhenMissing",  #291 (line in Coconut source)
    "WhenMatched",  #292 (line in Coconut source)
    "SimpleWhenMissing",  #293 (line in Coconut source)
    "SimpleWhenMatched",  #294 (line in Coconut source)
    "dropMissing",  #295 (line in Coconut source)
    "preserveMissing",  #296 (line in Coconut source)
    "preserveMissing_",  #297 (line in Coconut source)
    "mapMissing",  #298 (line in Coconut source)
    "mapMaybeMissing",  #299 (line in Coconut source)
    "filterMissing",  #300 (line in Coconut source)
    "traverseMissing",  #301 (line in Coconut source)
    "traverseMaybeMissing",  #302 (line in Coconut source)
    "filterAMissing",  #303 (line in Coconut source)
    "zipWithMatched",  #304 (line in Coconut source)
    "zipWithMaybeMatched",  #305 (line in Coconut source)
    "zipWithAMatched",  #306 (line in Coconut source)
    "zipWithMaybeAMatched",  #307 (line in Coconut source)
    "merge",  #308 (line in Coconut source)
    "mergeA",  #309 (line in Coconut source)
    "runWhenMissing",  #310 (line in Coconut source)
    "runWhenMatched",  #311 (line in Coconut source)
    "whenMissing",  #312 (line in Coconut source)
    "dropMatched",  #313 (line in Coconut source)
    "mapWhenMissing",  #314 (line in Coconut source)
    "mapWhenMatched",  #315 (line in Coconut source)
    "lmapWhenMissing",  #316 (line in Coconut source)
    "contramapFirstWhenMatched",  #317 (line in Coconut source)
    "contramapSecondWhenMatched"]  #318 (line in Coconut source)
