#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x290ee217

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Data/Set/Merge.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Set.Merge: merging two sets with tactics, which say which elements to
keep of those only in the first set, only in the second, and in both. (These
are the tactics of Data.Map.Merge.Strict, on maps from each element to
itself.)

    merge(dropMissing, preserveMissing, dropMatched, s1, s2) == difference(s2, s1)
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

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.Data.Map import fromSet  #14 (line in Coconut source)
from prelude.Data.Map import keysSet  #14 (line in Coconut source)
import prelude.Data.Map.Merge.Strict as _M  #15 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import WhenMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import WhenMatched  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import dropMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import preserveMissing  # NOQA (re-exported)  #16 (line in Coconut source)
from prelude.Data.Map.Merge.Strict import dropMatched  # NOQA (re-exported)  #16 (line in Coconut source)

if TYPE_CHECKING:  #24 (line in Coconut source)
    SimpleWhenMissing = _coconut.TypeAliasType("SimpleWhenMissing", 'WhenMissing')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    SimpleWhenMissing = _coconut_type_alias('SimpleWhenMissing', 'WhenMissing', _coconut.globals())  #24 (line in Coconut source)

if TYPE_CHECKING:  #25 (line in Coconut source)
    SimpleWhenMatched = _coconut.TypeAliasType("SimpleWhenMatched", 'WhenMatched')  # type: _coconut.typing.TypeAlias  #25 (line in Coconut source)
else:  #25 (line in Coconut source)
    SimpleWhenMatched = _coconut_type_alias('SimpleWhenMatched', 'WhenMatched', _coconut.globals())  #25 (line in Coconut source)


if TYPE_CHECKING:  #27 (line in Coconut source)
    _Set = _coconut.TypeAliasType("_Set", 'T.AbstractSet[T.Any]')  # type: _coconut.typing.TypeAlias  #27 (line in Coconut source)
else:  #27 (line in Coconut source)
    _Set = _coconut_type_alias('_Set', 'T.AbstractSet[T.Any]', _coconut.globals())  #27 (line in Coconut source)



@_coconut_tco  #30 (line in Coconut source)
def filterMissing(pred: _coconut.typing.Callable[[T.Any], bool]) -> WhenMissing:  #30 (line in Coconut source)
    """
    filterMissing :: Applicative f => (a -> Bool) -> WhenMissing f a
    """  #33 (line in Coconut source)
    return _coconut_tail_call_of(_M.filterMissing)(lambda x, _: pred(x))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterMissing)  #30 (line in Coconut source)


@_coconut_tco  #37 (line in Coconut source)
def filterAMissing(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> WhenMissing:  #37 (line in Coconut source)
    """
    filterAMissing :: Applicative f => (a -> f Bool) -> WhenMissing f a
    """  #40 (line in Coconut source)
    return _coconut_tail_call_of(_M.filterAMissing)(lambda x, _: pred(x))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterAMissing)  #37 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def whenMissing(pred: _coconut.typing.Callable[[T.Any], T.Any], pred_all: _coconut.typing.Callable[[_Set], T.Any]=ident) -> WhenMissing:  #44 (line in Coconut source)
    """
    whenMissing :: (a -> f Bool) -> (Set a -> f (Set a)) -> WhenMissing f a
    -- filterAMissing(pred) (pred_all isn't used here)
    """  #48 (line in Coconut source)
    return _coconut_tail_call_of(filterAMissing)(pred)  #49 (line in Coconut source)


#: preserveMatched :: Applicative f => WhenMatched f a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenMissing)  #44 (line in Coconut source)


preserveMatched: WhenMatched = WhenMatched(lambda x, *_: Just(x), False)  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def filterMatched(pred: _coconut.typing.Callable[[T.Any], bool]) -> WhenMatched:  #56 (line in Coconut source)
    """
    filterMatched :: Applicative f => (a -> Bool) -> WhenMatched f a
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(WhenMatched)(lambda x, *_: Just(x) if pred(x) else nothing, False)  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterMatched)  #56 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def filterAMatched(pred: _coconut.typing.Callable[[T.Any], T.Any]) -> WhenMatched:  #63 (line in Coconut source)
    """
    filterAMatched :: Applicative f => (a -> f Bool) -> WhenMatched f a
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(WhenMatched)(lambda x, *_: fmap(lambda keep: Just(x) if keep else nothing, pred(x)), True)  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterAMatched)  #63 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def merge(  #70 (line in Coconut source)
    only1: WhenMissing,  #71 (line in Coconut source)
    only2: WhenMissing,  #72 (line in Coconut source)
    both: WhenMatched,  #73 (line in Coconut source)
    s1: _Set,  #74 (line in Coconut source)
    s2: _Set  #75 (line in Coconut source)
    ) -> T.FrozenSet[T.Any]:  #76 (line in Coconut source)
    """
    merge :: Ord a => SimpleWhenMissing a -> SimpleWhenMissing a -> SimpleWhenMatched a -> Set a -> Set a -> Set a
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of((keysSet))(_M.merge(only1, only2, both, fromSet(ident, s1), fromSet(ident, s2)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(merge)  #70 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def mergeA(  #83 (line in Coconut source)
    only1: WhenMissing,  #84 (line in Coconut source)
    only2: WhenMissing,  #85 (line in Coconut source)
    both: WhenMatched,  #86 (line in Coconut source)
    s1: _Set,  #87 (line in Coconut source)
    s2: _Set  #88 (line in Coconut source)
    ) -> T.Any:  #89 (line in Coconut source)
    """
    mergeA :: (Applicative f, Ord a) => WhenMissing f a -> WhenMissing f a -> WhenMatched f a -> Set a -> Set a -> f (Set a)
    -- merge with Applicative tactics, run in ascending order
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #94 (line in Coconut source)
        keysSet,  #95 (line in Coconut source)
        _M.mergeA(only1, only2, both, fromSet(ident, s1), fromSet(ident, s2)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mergeA)  #83 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def runWhenMissing(tactic: WhenMissing, x: T.Any) -> T.Any:  #99 (line in Coconut source)
    """
    runWhenMissing :: Functor f => WhenMissing f a -> a -> f Bool
    """  #102 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda kept: (isinstance)(kept, Just), _M.runWhenMissing(tactic, x, x))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWhenMissing)  #99 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def runWhenMatched(tactic: WhenMatched, x: T.Any) -> T.Any:  #106 (line in Coconut source)
    """
    runWhenMatched :: Functor f => WhenMatched f a -> a -> f Bool
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda kept: (isinstance)(kept, Just), _M.runWhenMatched(tactic, x, x, x))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runWhenMatched)  #106 (line in Coconut source)


__all__ = [  #113 (line in Coconut source)
    "WhenMissing",  #114 (line in Coconut source)
    "WhenMatched",  #115 (line in Coconut source)
    "SimpleWhenMissing",  #116 (line in Coconut source)
    "SimpleWhenMatched",  #117 (line in Coconut source)
    "merge",  #118 (line in Coconut source)
    "mergeA",  #119 (line in Coconut source)
    "dropMissing",  #120 (line in Coconut source)
    "preserveMissing",  #121 (line in Coconut source)
    "filterMissing",  #122 (line in Coconut source)
    "filterAMissing",  #123 (line in Coconut source)
    "whenMissing",  #124 (line in Coconut source)
    "dropMatched",  #125 (line in Coconut source)
    "preserveMatched",  #126 (line in Coconut source)
    "filterMatched",  #127 (line in Coconut source)
    "filterAMatched",  #128 (line in Coconut source)
    "runWhenMissing",  #129 (line in Coconut source)
    "runWhenMatched"]  #130 (line in Coconut source)
