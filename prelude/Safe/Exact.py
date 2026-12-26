#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41b2963a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Safe/Exact.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Safe.Exact (the safe package): takes, drops, splits, and zips that must fit
exactly.

    takeExact(2, [1, 2, 3]) == [1, 2]
    takeExactMay(5, [1, 2, 3]) == nothing
    zipExactMay([1, 2], "abc") == nothing

The functions without a suffix raise an error if their arguments don't fit. (In
Haskell, they give the elements before the problem first, but Python's lists
aren't lazy.)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #15 (line in Coconut source)

from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.types import Maybe  #18 (line in Coconut source)
from prelude.base.types import Just  #18 (line in Coconut source)
from prelude.base.types import nothing  #18 (line in Coconut source)
from prelude.Safe.Foldable import _def  #19 (line in Coconut source)
from prelude.Safe.Foldable import _note  #19 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _split(n: int, xs: T.Any) -> Maybe[(_coconut.typing.Tuple[T.Any, T.Any])]:  #22 (line in Coconut source)
    _coconut_where_items_0 = xs if (isinstance)(xs, _Sequence) else list(xs)  #24 (line in Coconut source)


    if 0 <= n <= len(_coconut_where_items_0):  #23 (line in Coconut source)
        return _coconut_tail_call_of(Just)((_coconut_where_items_0[:n], _coconut_where_items_0[n:]))  #23 (line in Coconut source)
    return nothing  #23 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #22 (line in Coconut source)


@_coconut_tco  #27 (line in Coconut source)
def _zipped(func: _coconut.typing.Callable[..., T.Any], *xss: _coconut.typing.Iterable[T.Any]) -> Maybe[T.List[T.Any]]:  #27 (line in Coconut source)
    _coconut_where_items_1 = [list(xs) for xs in xss]  #33 (line in Coconut source)


    if all_equal(map(len, _coconut_where_items_1)):  #30 (line in Coconut source)
        return _coconut_tail_call_of(Just)([func(*row) for row in zip(*_coconut_where_items_1)])  #29 (line in Coconut source)
    return nothing  #31 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_zipped)  #27 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def takeExactMay(n: int, xs: T.Any) -> Maybe[T.Any]:  #36 (line in Coconut source)
    """
    takeExactMay :: Int -> [a] -> Maybe [a]
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((0)), _split(n, xs))  #40 (line in Coconut source)


#: takeExactDef :: [a] -> Int -> [a] -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExactMay)  #36 (line in Coconut source)


takeExactDef = _def(takeExactMay)  #44 (line in Coconut source)

#: takeExactNote :: String -> Int -> [a] -> [a]
takeExactNote = _note("Safe.Exact.takeExactNote", takeExactMay)  #47 (line in Coconut source)

#: takeExact :: Int -> [a] -> [a]
takeExact = _coconut_partial(takeExactNote, "the list is too short")  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def dropExactMay(n: int, xs: T.Any) -> Maybe[T.Any]:  #53 (line in Coconut source)
    """
    dropExactMay :: Int -> [a] -> Maybe [a]
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(_coconut.operator.itemgetter((1)), _split(n, xs))  #57 (line in Coconut source)


#: dropExactDef :: [a] -> Int -> [a] -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(dropExactMay)  #53 (line in Coconut source)


dropExactDef = _def(dropExactMay)  #61 (line in Coconut source)

#: dropExactNote :: String -> Int -> [a] -> [a]
dropExactNote = _note("Safe.Exact.dropExactNote", dropExactMay)  #64 (line in Coconut source)

#: dropExact :: Int -> [a] -> [a]
dropExact = _coconut_partial(dropExactNote, "the list is too short")  #67 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def splitAtExactMay(n: int, xs: T.Any) -> Maybe[T.Any]:  #70 (line in Coconut source)
    """
    splitAtExactMay :: Int -> [a] -> Maybe ([a], [a])
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(_split)(n, xs)  #74 (line in Coconut source)


#: splitAtExactDef :: ([a], [a]) -> Int -> [a] -> ([a], [a])
if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitAtExactMay)  #70 (line in Coconut source)


splitAtExactDef = _def(splitAtExactMay)  #78 (line in Coconut source)

#: splitAtExactNote :: String -> Int -> [a] -> ([a], [a])
splitAtExactNote = _note("Safe.Exact.splitAtExactNote", splitAtExactMay)  #81 (line in Coconut source)

#: splitAtExact :: Int -> [a] -> ([a], [a])
splitAtExact = _coconut_partial(splitAtExactNote, "the list is too short")  #84 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def zipExactMay(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #87 (line in Coconut source)
    """
    zipExactMay :: [a] -> [b] -> Maybe [(a, b)]
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(_zipped)((_coconut_comma_op), xs, ys)  #91 (line in Coconut source)


#: zipExactDef :: [(a, b)] -> [a] -> [b] -> [(a, b)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipExactMay)  #87 (line in Coconut source)


zipExactDef = _def(zipExactMay)  #95 (line in Coconut source)

#: zipExactNote :: String -> [a] -> [b] -> [(a, b)]
zipExactNote = _note("Safe.Exact.zipExactNote", zipExactMay)  #98 (line in Coconut source)

#: zipExact :: [a] -> [b] -> [(a, b)]
zipExact = _coconut_partial(zipExactNote, "the lists have different lengths")  #101 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def zipWithExactMay(  #104 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #105 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #106 (line in Coconut source)
    ys: _coconut.typing.Iterable[T.Any]  #107 (line in Coconut source)
    ) -> Maybe[T.Any]:  #108 (line in Coconut source)
    """
    zipWithExactMay :: (a -> b -> c) -> [a] -> [b] -> Maybe [c]
    """  #111 (line in Coconut source)
    return _coconut_tail_call_of(_zipped)(func, xs, ys)  #112 (line in Coconut source)


#: zipWithExactDef :: [c] -> (a -> b -> c) -> [a] -> [b] -> [c]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithExactMay)  #104 (line in Coconut source)


zipWithExactDef = _def(zipWithExactMay)  #116 (line in Coconut source)

#: zipWithExactNote :: String -> (a -> b -> c) -> [a] -> [b] -> [c]
zipWithExactNote = _note("Safe.Exact.zipWithExactNote", zipWithExactMay)  #119 (line in Coconut source)

#: zipWithExact :: (a -> b -> c) -> [a] -> [b] -> [c]
zipWithExact = _coconut_partial(zipWithExactNote, "the lists have different lengths")  #122 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def zip3ExactMay(xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any], zs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #125 (line in Coconut source)
    """
    zip3ExactMay :: [a] -> [b] -> [c] -> Maybe [(a, b, c)]
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(_zipped)((_coconut_comma_op), xs, ys, zs)  #129 (line in Coconut source)


#: zip3ExactDef :: [(a, b, c)] -> [a] -> [b] -> [c] -> [(a, b, c)]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(zip3ExactMay)  #125 (line in Coconut source)


zip3ExactDef = _def(zip3ExactMay)  #133 (line in Coconut source)

#: zip3ExactNote :: String -> [a] -> [b] -> [c] -> [(a, b, c)]
zip3ExactNote = _note("Safe.Exact.zip3ExactNote", zip3ExactMay)  #136 (line in Coconut source)

#: zip3Exact :: [a] -> [b] -> [c] -> [(a, b, c)]
zip3Exact = _coconut_partial(zip3ExactNote, "the lists have different lengths")  #139 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def zipWith3ExactMay(  #142 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #143 (line in Coconut source)
    xs: _coconut.typing.Iterable[T.Any],  #144 (line in Coconut source)
    ys: _coconut.typing.Iterable[T.Any],  #145 (line in Coconut source)
    zs: _coconut.typing.Iterable[T.Any]  #146 (line in Coconut source)
    ) -> Maybe[T.Any]:  #147 (line in Coconut source)
    """
    zipWith3ExactMay :: (a -> b -> c -> d) -> [a] -> [b] -> [c] -> Maybe [d]
    """  #150 (line in Coconut source)
    return _coconut_tail_call_of(_zipped)(func, xs, ys, zs)  #151 (line in Coconut source)


#: zipWith3ExactDef :: [d] -> (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWith3ExactMay)  #142 (line in Coconut source)


zipWith3ExactDef = _def(zipWith3ExactMay)  #155 (line in Coconut source)

#: zipWith3ExactNote :: String -> (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
zipWith3ExactNote = _note("Safe.Exact.zipWith3ExactNote", zipWith3ExactMay)  #158 (line in Coconut source)

#: zipWith3Exact :: (a -> b -> c -> d) -> [a] -> [b] -> [c] -> [d]
zipWith3Exact = _coconut_partial(zipWith3ExactNote, "the lists have different lengths")  #161 (line in Coconut source)


__all__ = [  #164 (line in Coconut source)
    "takeExactMay",  #165 (line in Coconut source)
    "takeExactDef",  #166 (line in Coconut source)
    "takeExactNote",  #167 (line in Coconut source)
    "takeExact",  #168 (line in Coconut source)
    "dropExactMay",  #169 (line in Coconut source)
    "dropExactDef",  #170 (line in Coconut source)
    "dropExactNote",  #171 (line in Coconut source)
    "dropExact",  #172 (line in Coconut source)
    "splitAtExactMay",  #173 (line in Coconut source)
    "splitAtExactDef",  #174 (line in Coconut source)
    "splitAtExactNote",  #175 (line in Coconut source)
    "splitAtExact",  #176 (line in Coconut source)
    "zipExactMay",  #177 (line in Coconut source)
    "zipExactDef",  #178 (line in Coconut source)
    "zipExactNote",  #179 (line in Coconut source)
    "zipExact",  #180 (line in Coconut source)
    "zipWithExactMay",  #181 (line in Coconut source)
    "zipWithExactDef",  #182 (line in Coconut source)
    "zipWithExactNote",  #183 (line in Coconut source)
    "zipWithExact",  #184 (line in Coconut source)
    "zip3ExactMay",  #185 (line in Coconut source)
    "zip3ExactDef",  #186 (line in Coconut source)
    "zip3ExactNote",  #187 (line in Coconut source)
    "zip3Exact",  #188 (line in Coconut source)
    "zipWith3ExactMay",  #189 (line in Coconut source)
    "zipWith3ExactDef",  #190 (line in Coconut source)
    "zipWith3ExactNote",  #191 (line in Coconut source)
    "zipWith3Exact"]  #192 (line in Coconut source)
