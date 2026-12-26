#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa2f60ea9

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/Safe/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Safe (the safe package): versions of partial functions that don't raise an error,
or that raise a better one.

    headMay([]) == nothing              # gives a Maybe
    headDef(0, []) == 0                 # takes a default
    headNote("no users", [])            # takes a note for its error message
    tailSafe([]) == []                  # gives something sensible

See Safe.Exact for takes and zips that must fit exactly, and Safe.Foldable for
folds of any Foldable.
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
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

from prelude.base.enum import minBound  #17 (line in Coconut source)
from prelude.base.enum import maxBound  #17 (line in Coconut source)
from prelude.base.enum import pred  #17 (line in Coconut source)
from prelude.base.enum import succ  #17 (line in Coconut source)
from prelude.base.enum import toEnum  #17 (line in Coconut source)
from prelude.base.indexing import atMaybe  #18 (line in Coconut source)
from prelude.base.types import Maybe  #19 (line in Coconut source)
from prelude.base.types import Just  #19 (line in Coconut source)
from prelude.base.types import nothing  #19 (line in Coconut source)
from prelude.base.types import error  #19 (line in Coconut source)
import prelude.Data.Ix as _Ix  #20 (line in Coconut source)
import prelude.Data.List as _List  #21 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #22 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #22 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #22 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Safe.Foldable")  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Safe.Foldable import *  # NOQA (re-exported)  #23 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #23 (line in Coconut source)
from prelude.Safe.Foldable import _def  #24 (line in Coconut source)
from prelude.Safe.Foldable import _note  #24 (line in Coconut source)
import prelude.Safe.Foldable as _Foldable  #25 (line in Coconut source)
from prelude.Text.Read import readEither  #26 (line in Coconut source)
from prelude.Text.Read import readMaybe  #26 (line in Coconut source)
from prelude.typevars import TypeForm  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def _seq(xs: T.Any) -> T.Any:  #30 (line in Coconut source)
    if (isinstance)(xs, _Sequence):  #30 (line in Coconut source)
        return xs  #30 (line in Coconut source)
    return _coconut_tail_call_of(list)(xs)  #30 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seq)  #30 (line in Coconut source)


@_coconut_tco  #33 (line in Coconut source)
def _nonempty(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #33 (line in Coconut source)
    # func on the list, if it isn't empty
    _coconut_where_items_0 = _seq(xs)  #36 (line in Coconut source)


    if _coconut_where_items_0:  #35 (line in Coconut source)
        return _coconut_tail_call_of(Just)(func(_coconut_where_items_0))  #35 (line in Coconut source)
    return nothing  #35 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nonempty)  #33 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def _total(func: _coconut.typing.Callable[..., T.Any], *args: T.Any) -> Maybe[T.Any]:  #39 (line in Coconut source)
    # the result of a function that raises when it has none
    _coconut_where_result_0 = safe_call(func, *args)  #42 (line in Coconut source)


    if not _coconut_where_result_0.error:  #41 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_result_0.result)  #41 (line in Coconut source)
    return nothing  #41 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_total)  #39 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def abort(msg: str) -> T.Any:  #45 (line in Coconut source)
    """
    abort :: String -> a
    -- a synonym for error
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(error)(msg)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(abort)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def assertNote(note: str, cond: bool, x: T.Any) -> T.Any:  #53 (line in Coconut source)
    """
    assertNote :: String -> Bool -> a -> a
    -- x, or an error if cond is false
    """  #57 (line in Coconut source)
    if cond:  #58 (line in Coconut source)
        return x  #58 (line in Coconut source)
    return _coconut_tail_call_of(error)(f"Safe.assertNote, {note}")  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assertNote)  #53 (line in Coconut source)


@_coconut_tco  #61 (line in Coconut source)
def headMay(xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #61 (line in Coconut source)
    """
    headMay :: [a] -> Maybe a
    """  #64 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(xs)  #65 (line in Coconut source)


#: headDef :: a -> [a] -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(headMay)  #61 (line in Coconut source)


headDef = _def(headMay)  #69 (line in Coconut source)

#: headNote :: String -> [a] -> a
headNote = _note("Safe.headNote", headMay)  #72 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def lastMay(xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #75 (line in Coconut source)
    """
    lastMay :: [a] -> Maybe a
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)((_coconut.operator.itemgetter((-1))), xs)  #79 (line in Coconut source)


#: lastDef :: a -> [a] -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lastMay)  #75 (line in Coconut source)


lastDef = _def(lastMay)  #83 (line in Coconut source)

#: lastNote :: String -> [a] -> a
lastNote = _note("Safe.lastNote", lastMay)  #86 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def tailMay(xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #89 (line in Coconut source)
    """
    tailMay :: [a] -> Maybe [a]
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)((_coconut.operator.itemgetter((_coconut.slice(1, None)))), xs)  #93 (line in Coconut source)


#: tailDef :: [a] -> [a] -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailMay)  #89 (line in Coconut source)


tailDef = _def(tailMay)  #97 (line in Coconut source)

#: tailNote :: String -> [a] -> [a]
tailNote = _note("Safe.tailNote", tailMay)  #100 (line in Coconut source)


def tailSafe(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #103 (line in Coconut source)
    """
    tailSafe :: [a] -> [a]
    -- all but the first element, or [] if there aren't any
    """  #107 (line in Coconut source)
    return _seq(xs)[1:]  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailSafe)  #103 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def initMay(xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #111 (line in Coconut source)
    """
    initMay :: [a] -> Maybe [a]
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)((_coconut.operator.itemgetter((_coconut.slice(None, -1)))), xs)  #115 (line in Coconut source)


#: initDef :: [a] -> [a] -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(initMay)  #111 (line in Coconut source)


initDef = _def(initMay)  #119 (line in Coconut source)

#: initNote :: String -> [a] -> [a]
initNote = _note("Safe.initNote", initMay)  #122 (line in Coconut source)


def initSafe(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #125 (line in Coconut source)
    """
    initSafe :: [a] -> [a]
    -- all but the last element, or [] if there aren't any
    """  #129 (line in Coconut source)
    return _seq(xs)[:-1]  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initSafe)  #125 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def headErr(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #133 (line in Coconut source)
    """
    headErr :: [a] -> a
    -- the same as head
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(_List.head)(xs)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headErr)  #133 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def tailErr(xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #141 (line in Coconut source)
    """
    tailErr :: [a] -> [a]
    -- the same as tail
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(_List.tail)(xs)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tailErr)  #141 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def scanl1May(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #149 (line in Coconut source)
    """
    scanl1May :: (a -> a -> a) -> [a] -> Maybe [a]
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_coconut_partial(_List.scanl1, func), xs)  #153 (line in Coconut source)


#: scanl1Def :: [a] -> (a -> a -> a) -> [a] -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanl1May)  #149 (line in Coconut source)


scanl1Def = _def(scanl1May)  #157 (line in Coconut source)

#: scanl1Note :: String -> (a -> a -> a) -> [a] -> [a]
scanl1Note = _note("Safe.scanl1Note", scanl1May)  #160 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def scanr1May(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #163 (line in Coconut source)
    """
    scanr1May :: (a -> a -> a) -> [a] -> Maybe [a]
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_coconut_partial(_List.scanr1, func), xs)  #167 (line in Coconut source)


#: scanr1Def :: [a] -> (a -> a -> a) -> [a] -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(scanr1May)  #163 (line in Coconut source)


scanr1Def = _def(scanr1May)  #171 (line in Coconut source)

#: scanr1Note :: String -> (a -> a -> a) -> [a] -> [a]
scanr1Note = _note("Safe.scanr1Note", scanr1May)  #174 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def cycleMay(xs: _coconut.typing.Iterable[T.Any]) -> Maybe[T.Any]:  #177 (line in Coconut source)
    """
    cycleMay :: [a] -> Maybe [a]
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(_nonempty)(_List.cycle, xs)  #181 (line in Coconut source)


#: cycleDef :: [a] -> [a] -> [a]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cycleMay)  #177 (line in Coconut source)


cycleDef = _def(cycleMay)  #185 (line in Coconut source)

#: cycleNote :: String -> [a] -> [a]
cycleNote = _note("Safe.cycleNote", cycleMay)  #188 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def atMay(xs: T.Any, i: int) -> Maybe[T.Any]:  #191 (line in Coconut source)
    """
    atMay :: [a] -> Int -> Maybe a
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(atMaybe)(xs, i)  #195 (line in Coconut source)


#: atDef :: a -> [a] -> Int -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(atMay)  #191 (line in Coconut source)


atDef = _def(atMay)  #199 (line in Coconut source)

#: atNote :: String -> [a] -> Int -> a
atNote = _note("Safe.atNote", atMay)  #202 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def at(xs: T.Any, i: int) -> T.Any:  #205 (line in Coconut source)
    """
    at :: [a] -> Int -> a
    -- the same as (!!), but with a better error message
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(atNote)(f"index {i} is out of range", xs, i)  #210 (line in Coconut source)


#: fromJustDef :: a -> Maybe a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(at)  #205 (line in Coconut source)


fromJustDef = fromMaybe  #214 (line in Coconut source)

#: fromJustNote :: String -> Maybe a -> a
def _coconut_lambda_0(m: T.Any):  #217 (line in Coconut source)
    return m  #217 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #217 (line in Coconut source)



fromJustNote = _note("Safe.fromJustNote", _coconut_lambda_0)  #217 (line in Coconut source)


#: readMay :: Read a => String -> Maybe a
readMay = readMaybe  #221 (line in Coconut source)

#: readDef :: Read a => a -> String -> a
readDef = _def(readMay)  #224 (line in Coconut source)

#: readNote :: Read a => String -> String -> a
readNote = _note("Safe.readNote", readMay)  #227 (line in Coconut source)


#: readEitherSafe :: Read a => String -> Either String a
readEitherSafe = readEither  #231 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def lookupJust(key: T.Any, assocs: _coconut.typing.Iterable[(_coconut.typing.Tuple[T.Any, T.Any])]) -> T.Any:  #234 (line in Coconut source)
    """
    lookupJust :: Eq a => a -> [(a, b)] -> b
    -- the value for key, or an error if there isn't one
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(_List.lookup(key, assocs))  #239 (line in Coconut source)


#: lookupJustDef :: Eq a => b -> a -> [(a, b)] -> b
if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupJust)  #234 (line in Coconut source)


lookupJustDef = _def(_List.lookup)  #243 (line in Coconut source)

#: lookupJustNote :: Eq a => String -> a -> [(a, b)] -> b
lookupJustNote = _note("Safe.lookupJustNote", _List.lookup)  #246 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def elemIndexJust(x: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #249 (line in Coconut source)
    """
    elemIndexJust :: Eq a => a -> [a] -> Int
    -- where x is, or an error if there isn't one
    """  #253 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(_List.elemIndex(x, xs))  #254 (line in Coconut source)


#: elemIndexJustDef :: Eq a => Int -> a -> [a] -> Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(elemIndexJust)  #249 (line in Coconut source)


elemIndexJustDef = _def(_List.elemIndex)  #258 (line in Coconut source)

#: elemIndexJustNote :: Eq a => String -> a -> [a] -> Int
elemIndexJustNote = _note("Safe.elemIndexJustNote", _List.elemIndex)  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def findIndexJust(test: _coconut.typing.Callable[[T.Any], bool], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #264 (line in Coconut source)
    """
    findIndexJust :: (a -> Bool) -> [a] -> Int
    -- where the first element that satisfies test is, or an error if there isn't one
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(fromJust)(_List.findIndex(test, xs))  #269 (line in Coconut source)


#: findIndexJustDef :: Int -> (a -> Bool) -> [a] -> Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(findIndexJust)  #264 (line in Coconut source)


findIndexJustDef = _def(_List.findIndex)  #273 (line in Coconut source)

#: findIndexJustNote :: String -> (a -> Bool) -> [a] -> Int
findIndexJustNote = _note("Safe.findIndexJustNote", _List.findIndex)  #276 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #279 (line in Coconut source)

@_coconut_tco  #282 (line in Coconut source)
def toEnumMay(n: int, tp: TypeForm[_coconut_typevar_A_0]) -> Maybe[_coconut_typevar_A_0]:  #279 (line in Coconut source)
    """
    toEnumMay :: (Enum a, Bounded a) => Int -> Maybe a
    """  #282 (line in Coconut source)
    return _coconut_tail_call_of(_total)(toEnum, n, tp)  #283 (line in Coconut source)


#: toEnumDef :: (Enum a, Bounded a) => a -> Int -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEnumMay)  #279 (line in Coconut source)


toEnumDef = _def(toEnumMay)  #287 (line in Coconut source)

#: toEnumNote :: (Enum a, Bounded a) => String -> Int -> a
toEnumNote = _note("Safe.toEnumNote", toEnumMay)  #290 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #293 (line in Coconut source)

@_coconut_tco  #297 (line in Coconut source)
def toEnumSafe(n: int, tp: TypeForm[_coconut_typevar_A_1]) -> _coconut_typevar_A_1:  #293 (line in Coconut source)
    """
    toEnumSafe :: (Enum a, Bounded a) => Int -> a
    -- the closest value to the one that n stands for
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(toEnumDef)(minBound(tp) if n < 0 else maxBound(tp), n, tp)  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEnumSafe)  #293 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def succMay(x: T.Any) -> Maybe[T.Any]:  #301 (line in Coconut source)
    """
    succMay :: (Enum a, Eq a, Bounded a) => a -> Maybe a
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(_total)(succ, x)  #305 (line in Coconut source)


#: succDef :: (Enum a, Eq a, Bounded a) => a -> a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(succMay)  #301 (line in Coconut source)


succDef = _def(succMay)  #309 (line in Coconut source)

#: succNote :: (Enum a, Eq a, Bounded a) => String -> a -> a
succNote = _note("Safe.succNote", succMay)  #312 (line in Coconut source)


@_coconut_tco  #315 (line in Coconut source)
def succSafe(x: T.Any) -> T.Any:  #315 (line in Coconut source)
    """
    succSafe :: (Enum a, Eq a, Bounded a) => a -> a
    -- the value after x, or x if there isn't one
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(succDef)(x, x)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(succSafe)  #315 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def predMay(x: T.Any) -> Maybe[T.Any]:  #323 (line in Coconut source)
    """
    predMay :: (Enum a, Eq a, Bounded a) => a -> Maybe a
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(_total)(pred, x)  #327 (line in Coconut source)


#: predDef :: (Enum a, Eq a, Bounded a) => a -> a -> a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(predMay)  #323 (line in Coconut source)


predDef = _def(predMay)  #331 (line in Coconut source)

#: predNote :: (Enum a, Eq a, Bounded a) => String -> a -> a
predNote = _note("Safe.predNote", predMay)  #334 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def predSafe(x: T.Any) -> T.Any:  #337 (line in Coconut source)
    """
    predSafe :: (Enum a, Eq a, Bounded a) => a -> a
    -- the value before x, or x if there isn't one
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(predDef)(x, x)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(predSafe)  #337 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def indexMay(bounds: (_coconut.typing.Tuple[T.Any, T.Any]), ix: T.Any) -> Maybe[T.Any]:  #345 (line in Coconut source)
    """
    indexMay :: Ix a => (a, a) -> a -> Maybe Int
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(_total)(_Ix.index, bounds, ix)  #349 (line in Coconut source)


#: indexDef :: Ix a => Int -> (a, a) -> a -> Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(indexMay)  #345 (line in Coconut source)


indexDef = _def(indexMay)  #353 (line in Coconut source)

#: indexNote :: Ix a => String -> (a, a) -> a -> Int
indexNote = _note("Safe.indexNote", indexMay)  #356 (line in Coconut source)


__all__ = [  #359 (line in Coconut source)
    "at",  #360 (line in Coconut source)
    "abort",  #361 (line in Coconut source)
    "assertNote",  #362 (line in Coconut source)
    "headMay",  #363 (line in Coconut source)
    "headDef",  #364 (line in Coconut source)
    "headNote",  #365 (line in Coconut source)
    "lastMay",  #366 (line in Coconut source)
    "lastDef",  #367 (line in Coconut source)
    "lastNote",  #368 (line in Coconut source)
    "tailMay",  #369 (line in Coconut source)
    "tailDef",  #370 (line in Coconut source)
    "tailNote",  #371 (line in Coconut source)
    "tailSafe",  #372 (line in Coconut source)
    "initMay",  #373 (line in Coconut source)
    "initDef",  #374 (line in Coconut source)
    "initNote",  #375 (line in Coconut source)
    "initSafe",  #376 (line in Coconut source)
    "headErr",  #377 (line in Coconut source)
    "tailErr",  #378 (line in Coconut source)
    "scanl1May",  #379 (line in Coconut source)
    "scanl1Def",  #380 (line in Coconut source)
    "scanl1Note",  #381 (line in Coconut source)
    "scanr1May",  #382 (line in Coconut source)
    "scanr1Def",  #383 (line in Coconut source)
    "scanr1Note",  #384 (line in Coconut source)
    "cycleMay",  #385 (line in Coconut source)
    "cycleDef",  #386 (line in Coconut source)
    "cycleNote",  #387 (line in Coconut source)
    "atMay",  #388 (line in Coconut source)
    "atDef",  #389 (line in Coconut source)
    "atNote",  #390 (line in Coconut source)
    "fromJustDef",  #391 (line in Coconut source)
    "fromJustNote",  #392 (line in Coconut source)
    "readMay",  #393 (line in Coconut source)
    "readDef",  #394 (line in Coconut source)
    "readNote",  #395 (line in Coconut source)
    "readEitherSafe",  #396 (line in Coconut source)
    "lookupJust",  #397 (line in Coconut source)
    "lookupJustDef",  #398 (line in Coconut source)
    "lookupJustNote",  #399 (line in Coconut source)
    "elemIndexJust",  #400 (line in Coconut source)
    "elemIndexJustDef",  #401 (line in Coconut source)
    "elemIndexJustNote",  #402 (line in Coconut source)
    "findIndexJust",  #403 (line in Coconut source)
    "findIndexJustDef",  #404 (line in Coconut source)
    "findIndexJustNote",  #405 (line in Coconut source)
    "toEnumMay",  #406 (line in Coconut source)
    "toEnumDef",  #407 (line in Coconut source)
    "toEnumNote",  #408 (line in Coconut source)
    "toEnumSafe",  #409 (line in Coconut source)
    "succMay",  #410 (line in Coconut source)
    "succDef",  #411 (line in Coconut source)
    "succNote",  #412 (line in Coconut source)
    "succSafe",  #413 (line in Coconut source)
    "predMay",  #414 (line in Coconut source)
    "predDef",  #415 (line in Coconut source)
    "predNote",  #416 (line in Coconut source)
    "predSafe",  #417 (line in Coconut source)
    "indexMay",  #418 (line in Coconut source)
    "indexDef",  #419 (line in Coconut source)
    "indexNote"]  #420 (line in Coconut source)
__all__.extend(_Foldable.__all__)  # NOQA (re-exported; pyright reads this form)  #422 (line in Coconut source)
