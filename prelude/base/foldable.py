#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf46c504e

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/base/foldable.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
The Foldable and Traversable type classes.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from collections.abc import Mapping as _Mapping  #6 (line in Coconut source)
from collections.abc import Sequence as _Sequence  #6 (line in Coconut source)

from prelude.base.instances import defines  #8 (line in Coconut source)
from prelude.base.instances import method  #8 (line in Coconut source)
from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import seqAr  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import rebuild  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.deriving import Foldable  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.base.deriving import Traversable  # NOQA (re-exported)  #22 (line in Coconut source)
from prelude.util import with_arity  #23 (line in Coconut source)
from prelude.base.types import Ordering  #24 (line in Coconut source)
from prelude.base.types import gt  #24 (line in Coconut source)
from prelude.base.types import Maybe  #24 (line in Coconut source)
from prelude.base.types import Just  #24 (line in Coconut source)
from prelude.base.types import nothing  #24 (line in Coconut source)
from prelude.base.types import _require_some  #24 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_sum: T.Any = sum  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
_builtin_any: T.Any = any  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
_builtin_all: T.Any = all  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
_builtin_max: T.Any = max  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
_builtin_min: T.Any = min  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


# Foldable:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #45 (line in Coconut source)

@_coconut_tco  #51 (line in Coconut source)
def toList(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> _coconut.typing.Iterable[_coconut_typevar_A_0]:  #45 (line in Coconut source)
    """
    toList :: Foldable t => t a -> [a]
    -- toList is overridden by the __toList__ method; by default, it iterates,
    --  except for mappings, which are folded over their values (as with
    --  Haskell's Data.Map); the result may be lazy (see toList_ for a list)
    """  #51 (line in Coconut source)
    if (defines)(xs, "__toList__"):  # type: ignore  #52 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  # type: ignore  #52 (line in Coconut source)
    if (isinstance)(xs, _Mapping):  # type: ignore  #52 (line in Coconut source)
        return _coconut_tail_call_of(xs.values)()  # type: ignore  #52 (line in Coconut source)
    return xs  # type: ignore  #52 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #45 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #59 (line in Coconut source)

def toList_(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #59 (line in Coconut source)
    """
    toList, but always a Python list
    """  #62 (line in Coconut source)
    return (list)(toList(xs))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList_)  #59 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #66 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #66 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut_typevar_B_0], init: _coconut_typevar_B_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_0:  #66 (line in Coconut source)
    """
    foldr :: Foldable t => (a -> b -> b) -> b -> t a -> b
    """  #69 (line in Coconut source)
    return (reduce)(lambda acc, x: func(x, acc), reversed(toList_(xs)), init)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #66 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #73 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #73 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_3], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_B_1:  #73 (line in Coconut source)
    """
    foldl :: Foldable t => (b -> a -> b) -> b -> t a -> b
    """  #76 (line in Coconut source)
    return reduce(func, toList(xs), init)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #73 (line in Coconut source)


foldl_ = foldl  #80 (line in Coconut source)
foldr_ = foldr  #81 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #84 (line in Coconut source)

@_coconut_tco  #87 (line in Coconut source)
def foldr1(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #84 (line in Coconut source)
    """
    foldr1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #87 (line in Coconut source)
    _coconut_where_items_0 = toList_(xs)  #93 (line in Coconut source)


    if _coconut_where_items_0:  #89 (line in Coconut source)
        return (reduce)(lambda acc, x: func(x, acc), reversed(_coconut_where_items_0))  #89 (line in Coconut source)
    return _coconut_tail_call_of(_require_some)("foldr1")  #91 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #84 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #96 (line in Coconut source)

@_coconut_tco  #99 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], _coconut_typevar_A_5], xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #96 (line in Coconut source)
    """
    foldl1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("foldl1", func, xs)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _reduce1(name: str, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #103 (line in Coconut source)
    items = iter(toList(xs))  #104 (line in Coconut source)
    first = next(items, _sentinel)  #105 (line in Coconut source)
    if first is _sentinel:  #106 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)(name, "structure" if name != "foldl1" else "list")  #106 (line in Coconut source)
    return reduce(  #106 (line in Coconut source)
        func, items, first)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduce1)  #103 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #111 (line in Coconut source)

@_coconut_tco  #114 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> T.Any:  #111 (line in Coconut source)
    """
    foldMap :: (Foldable t, Monoid m) => (a -> m) -> t a -> m
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: mappend(func(x), acc), mempty, xs)  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #111 (line in Coconut source)


foldMap_ = foldMap  # foldMap' (evaluation is already strict)  #118 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def fold(xs: T.Any) -> T.Any:  #121 (line in Coconut source)
    """
    import Data.Foldable
    fold :: (Foldable t, Monoid m) => t m -> m
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, xs)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #121 (line in Coconut source)


def null(xs: T.Any) -> bool:  #129 (line in Coconut source)
    """
    null :: Foldable t => t a -> Bool
    """  #132 (line in Coconut source)
    _coconut_where_items_1 = toList(xs)  #134 (line in Coconut source)
    _coconut_where_known_0 = known_length(_coconut_where_items_1)  #135 (line in Coconut source)


    return next(iter(_coconut_where_items_1), _sentinel) is _sentinel if _coconut_where_known_0 is None else _coconut_where_known_0 == 0  #133 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #129 (line in Coconut source)


_sentinel = sentinel("_sentinel")  #138 (line in Coconut source)


def known_length(xs: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Optional[int]:  #141 (line in Coconut source)
    """
    How long xs is, if it can say so without being iterated over. (Coconut's
    lazy types always have a __len__, which raises a TypeError if what
    they're made from doesn't have one, so isinstance(xs, Sized) doesn't tell.)
    """  #146 (line in Coconut source)
    try:  #147 (line in Coconut source)
        return len(xs)  # type: ignore  #148 (line in Coconut source)
    except TypeError:  #149 (line in Coconut source)
        return None  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(known_length)  #141 (line in Coconut source)


def is_finite(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #153 (line in Coconut source)
    """Whether xs is known to end, since it has a length."""  #154 (line in Coconut source)
    return known_length(xs) is not None  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_finite)  #153 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def length(xs: T.Any) -> int:  #158 (line in Coconut source)
    """
    length :: Foldable t => t a -> Int
    """  #161 (line in Coconut source)
    _coconut_where_items_2 = toList(xs)  #163 (line in Coconut source)
    _coconut_where_known_1 = known_length(_coconut_where_items_2)  #164 (line in Coconut source)


    if _coconut_where_known_1 is None:  #162 (line in Coconut source)
        return _coconut_tail_call_of(_builtin_sum)((1 for _ in _coconut_where_items_2))  #162 (line in Coconut source)
    return _coconut_where_known_1  #162 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #158 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #167 (line in Coconut source)

def elem(x: _coconut_typevar_A_7, xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> bool:  #167 (line in Coconut source)
    """
    elem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #170 (line in Coconut source)
    return x in toList(xs)  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #167 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #174 (line in Coconut source)

def notElem(x: _coconut_typevar_A_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> bool:  #174 (line in Coconut source)
    """
    notElem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #177 (line in Coconut source)
    return x not in toList(xs)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #174 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #184 (line in Coconut source)
def maximum(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #181 (line in Coconut source)
    """
    maximum :: (Foldable t, Ord a) => t a -> a
    """  #184 (line in Coconut source)
    found = _builtin_max(toList(xs), default=_sentinel)  #185 (line in Coconut source)
    if found is _sentinel:  #186 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("maximum")  #186 (line in Coconut source)
    return found  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #181 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #189 (line in Coconut source)

@_coconut_tco  #192 (line in Coconut source)
def minimum(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #189 (line in Coconut source)
    """
    minimum :: (Foldable t, Ord a) => t a -> a
    """  #192 (line in Coconut source)
    found = _builtin_min(toList(xs), default=_sentinel)  #193 (line in Coconut source)
    if found is _sentinel:  #194 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("minimum")  #194 (line in Coconut source)
    return found  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #189 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #201 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_A_11], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #197 (line in Coconut source)
    """
    maximumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the last of the largest elements, as in Haskell
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("maximumBy", lambda x, y: x if cmp(x, y) == gt else y, xs)  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #197 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #205 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_A_12], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #205 (line in Coconut source)
    """
    minimumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the first of the smallest elements, as in Haskell
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("minimumBy", lambda x, y: y if cmp(x, y) == gt else x, xs)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #205 (line in Coconut source)


if TYPE_CHECKING:  #213 (line in Coconut source)
    _coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #213 (line in Coconut source)
    @_coconut.typing.overload  #213 (line in Coconut source)
    @with_arity(1)  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def sum(xs: _coconut.typing.Iterable[_coconut_typevar_N_0]) -> _coconut_typevar_N_0:  #213 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #213 (line in Coconut source)

        return _builtin_sum(toList(xs))  #221 (line in Coconut source)
    @_coconut.typing.overload  #213 (line in Coconut source)
    @with_arity(1)  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def sum(xs: _coconut.typing.Iterable[T.Any], start: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #213 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #213 (line in Coconut source)

        return _builtin_sum(toList(xs), start)  #222 (line in Coconut source)


    @with_arity(1)  #213 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def sum(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #213 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #213 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #213 (line in Coconut source)
else:  #213 (line in Coconut source)
    @with_arity(1)  #213 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params(('0 xs', '0 xs, start'))  #214 (line in Coconut source)
    def sum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #214 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #214 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
        if not _coconut_match_check_0:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #221 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #221 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_0  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_0 = True  #221 (line in Coconut source)
            if _coconut_match_check_0:  #221 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #221 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_sum)(toList(xs))  #221 (line in Coconut source)

        if not _coconut_match_check_0:  #222 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #222 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #222 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #222 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #222 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #222 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_2  #222 (line in Coconut source)
                if not _coconut_match_kwargs:  #222 (line in Coconut source)
                    _coconut_match_check_0 = True  #222 (line in Coconut source)
            if _coconut_match_check_0:  #222 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #222 (line in Coconut source)
                start = _coconut_match_set_name_start  #222 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_sum)(toList(xs), start)  #222 (line in Coconut source)



        if _coconut_match_check_0 is False:  #214 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\sum[N]', _coconut_match_args, _coconut_match_kwargs)  #214 (line in Coconut source)




_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #225 (line in Coconut source)

def product(xs: _coconut.typing.Iterable[_coconut_typevar_N_1]) -> _coconut_typevar_N_1:  #225 (line in Coconut source)
    """
    product :: (Foldable t, Num a) => t a -> a
    """  #228 (line in Coconut source)
    return reduce((_coconut.operator.mul), toList(xs), 1)  # type: ignore  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #225 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def and_(xs: _coconut.typing.Iterable[bool]) -> bool:  #232 (line in Coconut source)
    """
    and_ :: Foldable t => t Bool -> Bool
    and_ = and
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_all)(toList(xs))  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #232 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def or_(xs: _coconut.typing.Iterable[bool]) -> bool:  #240 (line in Coconut source)
    """
    or_ :: Foldable t => t Bool -> Bool
    or_ = or
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_any)(toList(xs))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #240 (line in Coconut source)


if TYPE_CHECKING:  #248 (line in Coconut source)
    _coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #248 (line in Coconut source)
    @_coconut.typing.overload  #248 (line in Coconut source)
    @with_arity(2)  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> bool:  #248 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #248 (line in Coconut source)

        return (  #256 (line in Coconut source)
            (_builtin_any)(  #259 (line in Coconut source)
            (map)(pred,  #258 (line in Coconut source)
            toList(xs))))  #257 (line in Coconut source)
    @_coconut.typing.overload  #248 (line in Coconut source)
    @with_arity(2)  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def any(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #248 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #248 (line in Coconut source)

        return _builtin_any(toList(xs))  #261 (line in Coconut source)


    @with_arity(2)  #248 (line in Coconut source)
    @_coconut_tco  #248 (line in Coconut source)
    def any(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #248 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #248 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    @with_arity(2)  #248 (line in Coconut source)
    @_coconut_tco  #249 (line in Coconut source)
    @_coconut_match_params(('0 pred, xs', '0 xs'))  #249 (line in Coconut source)
    def any(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #249 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #249 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #249 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #249 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #249 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #249 (line in Coconut source)
        if not _coconut_match_check_1:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #256 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #256 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_3  #256 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #256 (line in Coconut source)
                if not _coconut_match_kwargs:  #256 (line in Coconut source)
                    _coconut_match_check_1 = True  #256 (line in Coconut source)
            if _coconut_match_check_1:  #256 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #256 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #256 (line in Coconut source)

                return _coconut_tail_call_of((_builtin_any))(  #259 (line in Coconut source)
                    (map)(pred,  #258 (line in Coconut source)
                    toList(xs)))  #257 (line in Coconut source)

        if not _coconut_match_check_1:  #261 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #261 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #261 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #261 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #261 (line in Coconut source)
                if not _coconut_match_kwargs:  #261 (line in Coconut source)
                    _coconut_match_check_1 = True  #261 (line in Coconut source)
            if _coconut_match_check_1:  #261 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #261 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_any)(toList(xs))  #261 (line in Coconut source)



        if _coconut_match_check_1 is False:  #249 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\any[A]', _coconut_match_args, _coconut_match_kwargs)  #249 (line in Coconut source)




if TYPE_CHECKING:  #264 (line in Coconut source)
    _coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #264 (line in Coconut source)
    @_coconut.typing.overload  #264 (line in Coconut source)
    @with_arity(2)  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> bool:  #264 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #264 (line in Coconut source)

        return (  #272 (line in Coconut source)
            (_builtin_all)(  #275 (line in Coconut source)
            (map)(pred,  #274 (line in Coconut source)
            toList(xs))))  #273 (line in Coconut source)
    @_coconut.typing.overload  #264 (line in Coconut source)
    @with_arity(2)  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def all(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #264 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #264 (line in Coconut source)

        return _builtin_all(toList(xs))  #277 (line in Coconut source)


    @with_arity(2)  #264 (line in Coconut source)
    @_coconut_tco  #264 (line in Coconut source)
    def all(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #264 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #264 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #264 (line in Coconut source)
else:  #264 (line in Coconut source)
    @with_arity(2)  #264 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params(('0 pred, xs', '0 xs'))  #265 (line in Coconut source)
    def all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #265 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #265 (line in Coconut source)
        if not _coconut_match_check_2:  #272 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #272 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #272 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #272 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_6  #272 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_7  #272 (line in Coconut source)
                if not _coconut_match_kwargs:  #272 (line in Coconut source)
                    _coconut_match_check_2 = True  #272 (line in Coconut source)
            if _coconut_match_check_2:  #272 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #272 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #272 (line in Coconut source)

                return _coconut_tail_call_of((_builtin_all))(  #275 (line in Coconut source)
                    (map)(pred,  #274 (line in Coconut source)
                    toList(xs)))  #273 (line in Coconut source)

        if not _coconut_match_check_2:  #277 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #277 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #277 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #277 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #277 (line in Coconut source)
                if not _coconut_match_kwargs:  #277 (line in Coconut source)
                    _coconut_match_check_2 = True  #277 (line in Coconut source)
            if _coconut_match_check_2:  #277 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #277 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_all)(toList(xs))  #277 (line in Coconut source)



        if _coconut_match_check_2 is False:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\all[A]', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)




_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #280 (line in Coconut source)

def concat(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Iterable[_coconut_typevar_A_15]:  #280 (line in Coconut source)
    """
    concat :: Foldable t => t [a] -> [a]
    -- the result is a lazy iterator
    """  #284 (line in Coconut source)
    return (  #285 (line in Coconut source)
        (flatten)(  #288 (line in Coconut source)
        (map)(toList,  #287 (line in Coconut source)
        toList(xss))))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #280 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #292 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #292 (line in Coconut source)

def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut.typing.Iterable[_coconut_typevar_B_2]], xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #292 (line in Coconut source)
    """
    concatMap :: Foldable t => (a -> [b]) -> t a -> [b]
    -- the result is a lazy iterator
    """  #296 (line in Coconut source)
    return (  #297 (line in Coconut source)
        (flatten)(  #300 (line in Coconut source)
        (map)(_coconut_base_compose(func, (toList, 0, False)),  #299 (line in Coconut source)
        toList(xs))))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #292 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #304 (line in Coconut source)

def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_17], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> Maybe[_coconut_typevar_A_17]:  #304 (line in Coconut source)
    """
    import Data.Foldable
    find :: Foldable t => (a -> Bool) -> t a -> Maybe a
    """  #308 (line in Coconut source)
    return (next)((map)(Just, (filter)(pred, toList(xs))), nothing)  # type: ignore  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #304 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def traverse_(func: T.Any, xs: T.Any) -> T.Any:  #312 (line in Coconut source)
    """
    traverse_ :: (Foldable t, Applicative f) => (a -> f b) -> t a -> f ()
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: seqAr(func(x), acc), pure(()), xs)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #312 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def for_(xs: T.Any, func: T.Any) -> T.Any:  #319 (line in Coconut source)
    """
    import Data.Foldable
    for_ :: (Foldable t, Applicative f) => t a -> (a -> f b) -> f ()
    """  #323 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(func, xs)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #319 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def mapM_(func: T.Any, xs: T.Any) -> T.Any:  #327 (line in Coconut source)
    """
    mapM_ :: (Foldable t, Monad m) => (a -> m b) -> t a -> m ()
    """  #330 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (seqM)(func(x), acc), pure(()), xs)  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #327 (line in Coconut source)


@_coconut_tco  #334 (line in Coconut source)
def forM_(xs: T.Any, func: T.Any) -> T.Any:  #334 (line in Coconut source)
    """
    import Control.Monad
    forM_ :: (Foldable t, Monad m) => t a -> (a -> m b) -> m ()
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #334 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def sequenceA_(xs: T.Any) -> T.Any:  #342 (line in Coconut source)
    """
    sequenceA_ :: (Foldable t, Applicative f) => t (f a) -> f ()
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(ident, xs)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA_)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def sequence_(xs: T.Any) -> T.Any:  #349 (line in Coconut source)
    """
    sequence_ :: (Foldable t, Monad m) => t (m a) -> m ()
    """  #352 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(ident, xs)  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence_)  #349 (line in Coconut source)


@_coconut_tco  #356 (line in Coconut source)
def asum(xs: T.Any) -> T.Any:  #356 (line in Coconut source)
    """
    import Data.Foldable
    asum :: (Foldable t, Alternative f) => t (f a) -> f a
    """  #360 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(alt, empty, xs)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asum)  #356 (line in Coconut source)


msum = asum  #364 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #367 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #367 (line in Coconut source)

@_coconut_tco  #371 (line in Coconut source)
def foldrM(func: _coconut.typing.Callable[[_coconut_typevar_A_18, _coconut_typevar_B_3], T.Any], init: _coconut_typevar_B_3, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.Any:  #367 (line in Coconut source)
    """
    import Data.Foldable
    foldrM :: (Foldable t, Monad m) => (a -> b -> m b) -> b -> t a -> m b
    """  #371 (line in Coconut source)
    return _coconut_tail_call_of(foldl(lambda k, x: (lambda acc: (bind)(func(x, acc), k)), (lambda acc: pure(acc)), xs))(init)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #367 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #375 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #375 (line in Coconut source)

@_coconut_tco  #379 (line in Coconut source)
def foldlM(func: _coconut.typing.Callable[[_coconut_typevar_B_4, _coconut_typevar_A_19], T.Any], init: _coconut_typevar_B_4, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.Any:  #375 (line in Coconut source)
    """
    import Data.Foldable
    foldlM :: (Foldable t, Monad m) => (b -> a -> m b) -> b -> t a -> m b
    """  #379 (line in Coconut source)
    return _coconut_tail_call_of(foldr(lambda x, k: (lambda acc: (bind)(func(acc, x), k)), (lambda acc: pure(acc)), xs))(init)  #380 (line in Coconut source)


# Traversable:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM)  #375 (line in Coconut source)


def _push(stack: T.Any, x: T.Any) -> T.Any:  #386 (line in Coconut source)
    return (x, stack)  #386 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #386 (line in Coconut source)


def _pushed(stack: T.Any) -> T.List[T.Any]:  #389 (line in Coconut source)
    """What _push put on a stack, in the order it was pushed."""  #390 (line in Coconut source)
    return list((map)(_coconut.operator.itemgetter((0)), (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), stack))))[::-1]  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pushed)  #389 (line in Coconut source)


if TYPE_CHECKING:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    def traverse(func: T.Any, xs: T.Any) -> T.Any:  #394 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #394 (line in Coconut source)

        _coconut_case_func_0 = func  #402 (line in Coconut source)
        _coconut_case_xs_0 = xs  #402 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__traverse__"):  #402 (line in Coconut source)
            return method(_coconut_case_xs_0, "__traverse__")(_coconut_case_func_0)  #402 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #403 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #403 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #403 (line in Coconut source)
            keys = (tuple)(_coconut_case_xs_1.keys())  #404 (line in Coconut source)
            return (fmap)(  #405 (line in Coconut source)
                lambda vals: rebuild(_coconut_case_xs_1, zip(keys, vals)),  #406 (line in Coconut source)
                traverse(func, (tuple)(_coconut_case_xs_1.values())))  #405 (line in Coconut source)
        _coconut_case_xs_2 = _coconut_sentinel  #408 (line in Coconut source)
        return (fmap)(  #409 (line in Coconut source)
            _coconut_base_compose(_pushed, (_coconut_partial(rebuild, _coconut_case_xs_2), 0, False)),  #410 (line in Coconut source)
            reduce(lambda acc, x: liftA2(_push, acc, func(x)), toList(_coconut_case_xs_2), pure(())))  #409 (line in Coconut source)


else:  #394 (line in Coconut source)
    @_coconut_tco  #394 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #394 (line in Coconut source)
    def traverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #394 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #394 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #394 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #394 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #394 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #394 (line in Coconut source)
        if not _coconut_match_check_3:  #402 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #402 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #402 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #402 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #402 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #402 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_10  #402 (line in Coconut source)
                if not _coconut_match_kwargs:  #402 (line in Coconut source)
                    _coconut_match_check_3 = True  #402 (line in Coconut source)
            if _coconut_match_check_3:  #402 (line in Coconut source)
                func = _coconut_match_set_name_func  #402 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #402 (line in Coconut source)
                if (defines)(xs, "__traverse__"):  #402 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__traverse__"))(func)  #402 (line in Coconut source)
                else:  #402 (line in Coconut source)
                    _coconut_match_check_3 = False  #402 (line in Coconut source)

        if not _coconut_match_check_3:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #403 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #403 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #403 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, _Mapping):  #403 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_12  #403 (line in Coconut source)
                    if not _coconut_match_kwargs:  #403 (line in Coconut source)
                        _coconut_match_check_3 = True  #403 (line in Coconut source)
            if _coconut_match_check_3:  #403 (line in Coconut source)
                func = _coconut_match_set_name_func  #403 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #403 (line in Coconut source)

                keys = (tuple)(xs.keys())  #404 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(  #405 (line in Coconut source)
                    lambda vals: rebuild(xs, zip(keys, vals)),  #406 (line in Coconut source)
                    traverse(func, (tuple)(xs.values())))  #405 (line in Coconut source)

        if not _coconut_match_check_3:  #408 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #408 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #408 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #408 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #408 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #408 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #408 (line in Coconut source)
                if not _coconut_match_kwargs:  #408 (line in Coconut source)
                    _coconut_match_check_3 = True  #408 (line in Coconut source)
            if _coconut_match_check_3:  #408 (line in Coconut source)
                func = _coconut_match_set_name_func  #408 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #408 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #409 (line in Coconut source)
                    _coconut_base_compose(_pushed, (_coconut_partial(rebuild, xs), 0, False)),  #410 (line in Coconut source)
                    reduce(lambda acc, x: liftA2(_push, acc, func(x)), toList(xs), pure(())))  #409 (line in Coconut source)



        if _coconut_match_check_3 is False:  #394 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def traverse', _coconut_match_args, _coconut_match_kwargs)  #394 (line in Coconut source)




@_coconut_tco  #414 (line in Coconut source)
def sequenceA(xs: T.Any) -> T.Any:  #414 (line in Coconut source)
    """
    sequenceA :: (Traversable t, Applicative f) => t (f a) -> f (t a)
    """  #417 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(ident, xs)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA)  #414 (line in Coconut source)


mapM = traverse  #421 (line in Coconut source)
sequence = sequenceA  #422 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def forM(xs: T.Any, func: T.Any) -> T.Any:  #425 (line in Coconut source)
    """
    import Control.Monad
    forM :: (Traversable t, Monad m) => t a -> (a -> m b) -> m (t b)
    """  #429 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #430 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #425 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #433 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #433 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #433 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_20], (_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_B_5])], init: _coconut_typevar_S_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> (_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]):  #433 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumL :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #437 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_ys_0 = _map_accum(func, init, toList(xs))  #439 (line in Coconut source)


    return (_coconut_where_acc_0, _replaced(xs, _coconut_where_ys_0))  #438 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #433 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #442 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #442 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #442 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_21], (_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut_typevar_B_6])], init: _coconut_typevar_S_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> (_coconut.typing.Tuple[_coconut_typevar_S_1, T.Any]):  #442 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumR :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #446 (line in Coconut source)
    _coconut_where_acc_1, _coconut_where_ys_1 = _map_accum(func, init, reversed(toList_(xs)))  #448 (line in Coconut source)


    return (_coconut_where_acc_1, _replaced(xs, _coconut_where_ys_1[::-1]))  #447 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #442 (line in Coconut source)


def _map_accum(func: T.Any, init: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #451 (line in Coconut source)
    steps: T.List[T.Any] = list(scan(lambda acc_y, x: func(acc_y[0], x), xs, (init, None)))  #452 (line in Coconut source)
    return (steps[-1][0], [y for _, y in steps[1:]])  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_accum)  #451 (line in Coconut source)


if TYPE_CHECKING:  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    def _replaced(xs: T.Any, ys: T.List[T.Any]) -> T.Any:  #456 (line in Coconut source)
        """xs with its elements replaced by the ones in ys."""  #456 (line in Coconut source)

        _coconut_case_xs_3 = xs  #459 (line in Coconut source)
        if (defines)(_coconut_case_xs_3, "__traverse__"):  #459 (line in Coconut source)
            from prelude.Data.Functor.Identity import Identity  #460 (line in Coconut source)
            from prelude.Data.Functor.Identity import runIdentity  #460 (line in Coconut source)
            rest = iter(ys)  #461 (line in Coconut source)
            return runIdentity(traverse(lambda _: Identity(next(rest)), _coconut_case_xs_3))  #462 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #463 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_1):  #463 (line in Coconut source)
            _coconut_case_xs_4 = _coconut_sentinel  #463 (line in Coconut source)
            return rebuild(_coconut_case_xs_4, zip(_coconut_case_xs_4.keys(), ys))  #463 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Sequence, _coconut.typing.cast(_Sequence, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #464 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_2):  #464 (line in Coconut source)
            _coconut_case_xs_5 = _coconut_sentinel  #464 (line in Coconut source)
            return rebuild(_coconut_case_xs_5, ys)  #464 (line in Coconut source)
        return ys  #465 (line in Coconut source)


else:  #456 (line in Coconut source)
    @_coconut_tco  #456 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.List[T.Any]', "return": 'T.Any'})  #456 (line in Coconut source)
    def _replaced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #456 (line in Coconut source)
        """xs with its elements replaced by the ones in ys."""  #456 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #456 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #456 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #456 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #456 (line in Coconut source)
        if not _coconut_match_check_4:  #459 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #459 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #459 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #459 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #459 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_15  #459 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_16  #459 (line in Coconut source)
                if not _coconut_match_kwargs:  #459 (line in Coconut source)
                    _coconut_match_check_4 = True  #459 (line in Coconut source)
            if _coconut_match_check_4:  #459 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #459 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #459 (line in Coconut source)
                if (defines)(xs, "__traverse__"):  #459 (line in Coconut source)

                    from prelude.Data.Functor.Identity import Identity  #460 (line in Coconut source)
                    from prelude.Data.Functor.Identity import runIdentity  #460 (line in Coconut source)
                    rest = iter(ys)  #461 (line in Coconut source)
                    return _coconut_tail_call_of(runIdentity)(traverse(lambda _: Identity(next(rest)), xs))  #462 (line in Coconut source)
                else:  #459 (line in Coconut source)
                    _coconut_match_check_4 = False  #459 (line in Coconut source)

        if not _coconut_match_check_4:  #463 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #463 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #463 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #463 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #463 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, _Mapping):  #463 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_17  #463 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_18  #463 (line in Coconut source)
                    if not _coconut_match_kwargs:  #463 (line in Coconut source)
                        _coconut_match_check_4 = True  #463 (line in Coconut source)
            if _coconut_match_check_4:  #463 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #463 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #463 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, zip(xs.keys(), ys))  #463 (line in Coconut source)

        if not _coconut_match_check_4:  #464 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #464 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #464 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #464 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #464 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, _Sequence):  #464 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_19  #464 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_20  #464 (line in Coconut source)
                    if not _coconut_match_kwargs:  #464 (line in Coconut source)
                        _coconut_match_check_4 = True  #464 (line in Coconut source)
            if _coconut_match_check_4:  #464 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #464 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #464 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, ys)  #464 (line in Coconut source)

        if not _coconut_match_check_4:  #465 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #465 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #465 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #465 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_21  #465 (line in Coconut source)
                if not _coconut_match_kwargs:  #465 (line in Coconut source)
                    _coconut_match_check_4 = True  #465 (line in Coconut source)
            if _coconut_match_check_4:  #465 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #465 (line in Coconut source)

                return ys  #465 (line in Coconut source)



        if _coconut_match_check_4 is False:  #456 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _replaced', _coconut_match_args, _coconut_match_kwargs)  #456 (line in Coconut source)




__all__ = [  #468 (line in Coconut source)
    "Foldable",  #469 (line in Coconut source)
    "toList",  #470 (line in Coconut source)
    "toList_",  #471 (line in Coconut source)
    "foldr",  #472 (line in Coconut source)
    "foldl",  #473 (line in Coconut source)
    "foldr_",  #474 (line in Coconut source)
    "foldl_",  #475 (line in Coconut source)
    "foldMap_",  #476 (line in Coconut source)
    "foldr1",  #477 (line in Coconut source)
    "foldl1",  #478 (line in Coconut source)
    "foldMap",  #479 (line in Coconut source)
    "fold",  #480 (line in Coconut source)
    "null",  #481 (line in Coconut source)
    "length",  #482 (line in Coconut source)
    "elem",  #483 (line in Coconut source)
    "notElem",  #484 (line in Coconut source)
    "maximum",  #485 (line in Coconut source)
    "minimum",  #486 (line in Coconut source)
    "maximumBy",  #487 (line in Coconut source)
    "minimumBy",  #488 (line in Coconut source)
    "sum",  #489 (line in Coconut source)
    "product",  #490 (line in Coconut source)
    "and_",  #491 (line in Coconut source)
    "or_",  #492 (line in Coconut source)
    "any",  #493 (line in Coconut source)
    "all",  #494 (line in Coconut source)
    "concat",  #495 (line in Coconut source)
    "concatMap",  #496 (line in Coconut source)
    "find",  #497 (line in Coconut source)
    "traverse_",  #498 (line in Coconut source)
    "for_",  #499 (line in Coconut source)
    "mapM_",  #500 (line in Coconut source)
    "forM_",  #501 (line in Coconut source)
    "sequenceA_",  #502 (line in Coconut source)
    "sequence_",  #503 (line in Coconut source)
    "asum",  #504 (line in Coconut source)
    "msum",  #505 (line in Coconut source)
    "foldrM",  #506 (line in Coconut source)
    "foldlM",  #507 (line in Coconut source)
    "Traversable",  #508 (line in Coconut source)
    "traverse",  #509 (line in Coconut source)
    "sequenceA",  #510 (line in Coconut source)
    "mapM",  #511 (line in Coconut source)
    "sequence",  #512 (line in Coconut source)
    "forM",  #513 (line in Coconut source)
    "mapAccumL",  #514 (line in Coconut source)
    "mapAccumR"]  #515 (line in Coconut source)
