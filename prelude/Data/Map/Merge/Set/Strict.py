#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf51d0224

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../../prelude-source/Data/Map/Merge/Set/Strict.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Map.Merge.Set.Strict: merging a Map with a Set into a Map, with
tactics as in Data.Map.Merge.Strict: one for the keys only in the map, one
for the keys only in the set, and one for the keys in both.

    # give every key in the set a value, keeping the ones the map has
    merge(dropMissing, generateMissingSet(const(0)), preserveMatched, m, s)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.Data.Map import fromSet  #14 (line in Coconut source)
import prelude.Data.Map.Merge.Strict as _M  #15 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import WhenMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import WhenMatched  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import dropMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import preserveMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import mapMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import filterMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import mapMaybeMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import filterAMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import traverseMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import traverseMaybeMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import whenMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import dropMatched  # NOQA (re-exported)  #16 (line in Coconut source)

if TYPE_CHECKING:  #31 (line in Coconut source)
    _Map = _coconut.TypeAliasType("_Map", 'T.Mapping[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    _Map = _coconut_type_alias('_Map', 'T.Mapping[T.Any, T.Any]', _coconut.globals())  #31 (line in Coconut source)


#: a tactic for keys that are only in the set, whose run takes the key and ()
if TYPE_CHECKING:  #34 (line in Coconut source)
    WhenMissingSet = _coconut.TypeAliasType("WhenMissingSet", 'WhenMissing')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    WhenMissingSet = _coconut_type_alias('WhenMissingSet', 'WhenMissing', _coconut.globals())  #34 (line in Coconut source)

if TYPE_CHECKING:  #35 (line in Coconut source)
    SimpleWhenMissing = _coconut.TypeAliasType("SimpleWhenMissing", 'WhenMissing')  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    SimpleWhenMissing = _coconut_type_alias('SimpleWhenMissing', 'WhenMissing', _coconut.globals())  #35 (line in Coconut source)

if TYPE_CHECKING:  #36 (line in Coconut source)
    SimpleWhenMissingSet = _coconut.TypeAliasType("SimpleWhenMissingSet", 'WhenMissing')  # type: _coconut.typing.TypeAlias  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    SimpleWhenMissingSet = _coconut_type_alias('SimpleWhenMissingSet', 'WhenMissing', _coconut.globals())  #36 (line in Coconut source)

if TYPE_CHECKING:  #37 (line in Coconut source)
    SimpleWhenMatched = _coconut.TypeAliasType("SimpleWhenMatched", 'WhenMatched')  # type: _coconut.typing.TypeAlias  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    SimpleWhenMatched = _coconut_type_alias('SimpleWhenMatched', 'WhenMatched', _coconut.globals())  #37 (line in Coconut source)



# Tactics for keys only in the set:

#: dropMissingSet :: Applicative f => WhenMissingSet f k y
dropMissingSet: WhenMissing = dropMissing  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def generateMissingSet(func: _coconut.typing.Callable[[T.Any], T.Any]) -> WhenMissing:  #46 (line in Coconut source)
    """
    generateMissingSet :: Applicative f => (k -> y) -> WhenMissingSet f k y
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(WhenMissing)(lambda k, _: Just(func(k)), False)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateMissingSet)  #46 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def generateMaybeMissingSet(func: _coconut.typing.Callable[[T.Any], Maybe]) -> WhenMissing:  #53 (line in Coconut source)
    """
    generateMaybeMissingSet :: Applicative f => (k -> Maybe y) -> WhenMissingSet f k y
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(WhenMissing)(lambda k, _: func(k), False)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateMaybeMissingSet)  #53 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def generateAMissingSet(func: _coconut.typing.Callable[[T.Any], T.Any]) -> WhenMissing:  #60 (line in Coconut source)
    """
    generateAMissingSet :: Applicative f => (k -> f y) -> WhenMissingSet f k y
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(WhenMissing)(lambda k, _: fmap(Just, func(k)), True)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateAMissingSet)  #60 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def generateMaybeAMissingSet(func: _coconut.typing.Callable[[T.Any], T.Any]) -> WhenMissing:  #67 (line in Coconut source)
    """
    generateMaybeAMissingSet :: (k -> f (Maybe y)) -> WhenMissingSet f k y
    """  #70 (line in Coconut source)
    return _coconut_tail_call_of(WhenMissing)(lambda k, _: func(k), True)  #71 (line in Coconut source)


# Tactics for keys in both:

#: preserveMatched :: Applicative f => WhenMatched f k x x
if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateMaybeAMissingSet)  #67 (line in Coconut source)


preserveMatched: WhenMatched = WhenMatched(lambda k, x, _: Just(x), False)  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def filterMatched(pred: _coconut.typing.Callable[[T.Any, T.Any], bool]) -> WhenMatched:  #80 (line in Coconut source)
    """
    filterMatched :: Applicative f => (k -> x -> Bool) -> WhenMatched f k x x
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(WhenMatched)(lambda k, x, _: Just(x) if pred(k, x) else nothing, False)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterMatched)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def mapMatched(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> WhenMatched:  #87 (line in Coconut source)
    """
    mapMatched :: Applicative f => (k -> x -> y) -> WhenMatched f k x y
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(WhenMatched)(lambda k, x, _: Just(func(k, x)), False)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMatched)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def mapMaybeMatched(func: _coconut.typing.Callable[[T.Any, T.Any], Maybe]) -> WhenMatched:  #94 (line in Coconut source)
    """
    mapMaybeMatched :: Applicative f => (k -> x -> Maybe y) -> WhenMatched f k x y
    """  #97 (line in Coconut source)
    return _coconut_tail_call_of(WhenMatched)(lambda k, x, _: func(k, x), False)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapMaybeMatched)  #94 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def filterAMatched(pred: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> WhenMatched:  #101 (line in Coconut source)
    """
    filterAMatched :: Applicative f => (k -> x -> f Bool) -> WhenMatched f k x x
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of(WhenMatched)(  #105 (line in Coconut source)
        lambda k, x, _: fmap(lambda keep: Just(x) if keep else nothing, pred(k, x)), True)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterAMatched)  #101 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def traverseMatched(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> WhenMatched:  #110 (line in Coconut source)
    """
    traverseMatched :: Applicative f => (k -> x -> f y) -> WhenMatched f k x y
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(WhenMatched)(lambda k, x, _: fmap(Just, func(k, x)), True)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMatched)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def traverseMaybeMatched(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> WhenMatched:  #117 (line in Coconut source)
    """
    traverseMaybeMatched :: (k -> x -> f (Maybe y)) -> WhenMatched f k x y
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(WhenMatched)(lambda k, x, _: func(k, x), True)  #121 (line in Coconut source)


# Running merges:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverseMaybeMatched)  #117 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def merge(  #127 (line in Coconut source)
    only_map: WhenMissing,  #128 (line in Coconut source)
    only_set: WhenMissing,  #129 (line in Coconut source)
    both: WhenMatched,  #130 (line in Coconut source)
    m: _Map,  #131 (line in Coconut source)
    s: T.AbstractSet[T.Any]  #132 (line in Coconut source)
    ) -> _Map:  #133 (line in Coconut source)
    """
    merge :: Ord k => SimpleWhenMissing k a b -> SimpleWhenMissingSet k b -> SimpleWhenMatched k a b -> Map k a -> Set k -> Map k b
    """  #136 (line in Coconut source)
    return _coconut_tail_call_of(_M.merge)(only_map, only_set, both, m, fromSet(const(()), s))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #127 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def mergeA(  #140 (line in Coconut source)
    only_map: WhenMissing,  #141 (line in Coconut source)
    only_set: WhenMissing,  #142 (line in Coconut source)
    both: WhenMatched,  #143 (line in Coconut source)
    m: _Map,  #144 (line in Coconut source)
    s: T.AbstractSet[T.Any]  #145 (line in Coconut source)
    ) -> T.Any:  #146 (line in Coconut source)
    """
    mergeA :: (Applicative f, Ord k) => WhenMissing f k a b -> WhenMissingSet f k b -> WhenMatched f k a b -> Map k a -> Set k -> f (Map k b)
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(_M.mergeA)(only_map, only_set, both, m, fromSet(const(()), s))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeA)  #140 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def runWhenMatched(tactic: WhenMatched, k: T.Any, x: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    runWhenMatched :: WhenMatched f k x y -> k -> x -> f (Maybe y)
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(_M.runWhenMatched)(tactic, k, x, ())  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWhenMatched)  #153 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def runWhenMissingSet(tactic: WhenMissing, k: T.Any) -> T.Any:  #160 (line in Coconut source)
    """
    runWhenMissingSet :: WhenMissingSet f k y -> k -> f (Maybe y)
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(_M.runWhenMissing)(tactic, k, ())  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWhenMissingSet)  #160 (line in Coconut source)


__all__ = [  #167 (line in Coconut source)
    "WhenMissing",  #168 (line in Coconut source)
    "WhenMissingSet",  #169 (line in Coconut source)
    "WhenMatched",  #170 (line in Coconut source)
    "SimpleWhenMissing",  #171 (line in Coconut source)
    "SimpleWhenMissingSet",  #172 (line in Coconut source)
    "SimpleWhenMatched",  #173 (line in Coconut source)
    "dropMissing",  #174 (line in Coconut source)
    "preserveMissing",  #175 (line in Coconut source)
    "mapMissing",  #176 (line in Coconut source)
    "filterMissing",  #177 (line in Coconut source)
    "mapMaybeMissing",  #178 (line in Coconut source)
    "filterAMissing",  #179 (line in Coconut source)
    "traverseMissing",  #180 (line in Coconut source)
    "traverseMaybeMissing",  #181 (line in Coconut source)
    "whenMissing",  #182 (line in Coconut source)
    "dropMissingSet",  #183 (line in Coconut source)
    "generateMissingSet",  #184 (line in Coconut source)
    "generateMaybeMissingSet",  #185 (line in Coconut source)
    "generateAMissingSet",  #186 (line in Coconut source)
    "generateMaybeAMissingSet",  #187 (line in Coconut source)
    "dropMatched",  #188 (line in Coconut source)
    "preserveMatched",  #189 (line in Coconut source)
    "filterMatched",  #190 (line in Coconut source)
    "mapMatched",  #191 (line in Coconut source)
    "mapMaybeMatched",  #192 (line in Coconut source)
    "filterAMatched",  #193 (line in Coconut source)
    "traverseMatched",  #194 (line in Coconut source)
    "traverseMaybeMatched",  #195 (line in Coconut source)
    "merge",  #196 (line in Coconut source)
    "mergeA",  #197 (line in Coconut source)
    "runWhenMatched",  #198 (line in Coconut source)
    "runWhenMissingSet"]  #199 (line in Coconut source)
