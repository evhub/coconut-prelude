#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb0f8943e

# Compiled with Coconut version 3.4.0-post_dev142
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
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
from prelude.base.classes import asTypeOf  #9 (line in Coconut source)
from prelude.base.classes import rebuild  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import alt  #9 (line in Coconut source)
from prelude.base.classes import empty  #9 (line in Coconut source)
from prelude.base.deriving import Foldable  #23 (line in Coconut source)
from prelude.base.deriving import Traversable  #23 (line in Coconut source)
from prelude.util import with_arity  #24 (line in Coconut source)
from prelude.base.types import Ordering  #25 (line in Coconut source)
from prelude.base.types import gt  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Right  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.base.types import _require_some  #25 (line in Coconut source)


# Python built-ins, before we shadow them
_builtin_sum: T.Any = sum  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
_builtin_any: T.Any = any  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
_builtin_all: T.Any = all  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
_builtin_max: T.Any = max  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
_builtin_min: T.Any = min  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)


# Foldable:


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #47 (line in Coconut source)

@_coconut_tco  #53 (line in Coconut source)
def toList(xs: _coconut.typing.Iterable[_coconut_typevar_A_0]) -> _coconut.typing.Iterable[_coconut_typevar_A_0]:  #47 (line in Coconut source)
    """
    toList :: Foldable t => t a -> [a]
    -- toList is overridden by the __toList__ method; by default, it iterates,
    --  except for mappings, which are folded over their values (as with
    --  Haskell's Data.Map); the result may be lazy (see toList_ for a list)
    """  #53 (line in Coconut source)
    if (defines)(xs, "__toList__"):  # type: ignore  #54 (line in Coconut source)
        return _coconut_tail_call_of(method(xs, "__toList__"))()  # type: ignore  #54 (line in Coconut source)
    if (isinstance)(xs, _Mapping):  # type: ignore  #54 (line in Coconut source)
        return _coconut_tail_call_of(xs.values)()  # type: ignore  #54 (line in Coconut source)
    return xs  # type: ignore  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList)  #47 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #61 (line in Coconut source)

def toList_(xs: _coconut.typing.Iterable[_coconut_typevar_A_1]) -> T.List[_coconut_typevar_A_1]:  #61 (line in Coconut source)
    """
    toList, but always a Python list
    """  #64 (line in Coconut source)
    return (list)(toList(xs))  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toList_)  #61 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #68 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #68 (line in Coconut source)

def foldr(func: _coconut.typing.Callable[[_coconut_typevar_A_2, _coconut_typevar_B_0], _coconut_typevar_B_0], init: _coconut_typevar_B_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_2]) -> _coconut_typevar_B_0:  #68 (line in Coconut source)
    """
    foldr :: Foldable t => (a -> b -> b) -> b -> t a -> b
    """  #71 (line in Coconut source)
    return (reduce)(lambda acc, x: func(x, acc), reversed(toList_(xs)), init)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr)  #68 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_B_1 = _coconut.typing.TypeVar("_coconut_typevar_B_1", infer_variance=True)  #75 (line in Coconut source)

def foldl(func: _coconut.typing.Callable[[_coconut_typevar_B_1, _coconut_typevar_A_3], _coconut_typevar_B_1], init: _coconut_typevar_B_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_3]) -> _coconut_typevar_B_1:  #75 (line in Coconut source)
    """
    foldl :: Foldable t => (b -> a -> b) -> b -> t a -> b
    """  #78 (line in Coconut source)
    return reduce(func, toList(xs), init)  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl)  #75 (line in Coconut source)


foldl_ = foldl  #82 (line in Coconut source)
foldr_ = foldr  #83 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #86 (line in Coconut source)

@_coconut_tco  #89 (line in Coconut source)
def foldr1(func: _coconut.typing.Callable[[_coconut_typevar_A_4, _coconut_typevar_A_4], _coconut_typevar_A_4], xs: _coconut.typing.Iterable[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #86 (line in Coconut source)
    """
    foldr1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #89 (line in Coconut source)
    _coconut_where_items_0 = toList_(xs)  #95 (line in Coconut source)


    if _coconut_where_items_0:  #91 (line in Coconut source)
        return (reduce)(lambda acc, x: func(x, acc), reversed(_coconut_where_items_0))  #91 (line in Coconut source)
    return _coconut_tail_call_of(_require_some)("foldr1")  #93 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldr1)  #86 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #98 (line in Coconut source)

@_coconut_tco  #101 (line in Coconut source)
def foldl1(func: _coconut.typing.Callable[[_coconut_typevar_A_5, _coconut_typevar_A_5], _coconut_typevar_A_5], xs: _coconut.typing.Iterable[_coconut_typevar_A_5]) -> _coconut_typevar_A_5:  #98 (line in Coconut source)
    """
    foldl1 :: Foldable t => (a -> a -> a) -> t a -> a
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("foldl1", func, xs)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldl1)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def _reduce1(name: str, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #105 (line in Coconut source)
    items = iter(toList(xs))  #106 (line in Coconut source)
    first = next(items, _sentinel)  #107 (line in Coconut source)
    if first is _sentinel:  #108 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)(name, "structure" if name != "foldl1" else "list")  #108 (line in Coconut source)
    return reduce(  #108 (line in Coconut source)
        func, items, first)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reduce1)  #105 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #113 (line in Coconut source)

@_coconut_tco  #116 (line in Coconut source)
def foldMap(func: _coconut.typing.Callable[[_coconut_typevar_A_6], T.Any], xs: _coconut.typing.Iterable[_coconut_typevar_A_6]) -> T.Any:  #113 (line in Coconut source)
    """
    foldMap :: (Foldable t, Monoid m) => (a -> m) -> t a -> m
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: mappend(func(x), acc), mempty, xs)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldMap)  #113 (line in Coconut source)


foldMap_ = foldMap  # foldMap' (evaluation is already strict)  #120 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def fold(xs: T.Any) -> T.Any:  #123 (line in Coconut source)
    """
    import Data.Foldable
    fold :: (Foldable t, Monoid m) => t m -> m
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(foldMap)(ident, xs)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fold)  #123 (line in Coconut source)


def null(xs: T.Any) -> bool:  #131 (line in Coconut source)
    """
    null :: Foldable t => t a -> Bool
    """  #134 (line in Coconut source)
    _coconut_where_items_1 = toList(xs)  #136 (line in Coconut source)
    _coconut_where_known_0 = known_length(_coconut_where_items_1)  #137 (line in Coconut source)


    return next(iter(_coconut_where_items_1), _sentinel) is _sentinel if _coconut_where_known_0 is None else _coconut_where_known_0 == 0  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(null)  #131 (line in Coconut source)


_sentinel = sentinel("_sentinel")  #140 (line in Coconut source)


def known_length(xs: _coconut.typing.Iterable[T.Any]) -> _coconut.typing.Optional[int]:  #143 (line in Coconut source)
    """
    How long xs is, if it can say so without being iterated over. (Coconut's
    lazy types always have a __len__, which raises a TypeError if what
    they're made from doesn't have one, so isinstance(xs, Sized) doesn't tell.)
    """  #148 (line in Coconut source)
    try:  #149 (line in Coconut source)
        return len(xs)  # type: ignore  #150 (line in Coconut source)
    except TypeError:  #151 (line in Coconut source)
        return None  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(known_length)  #143 (line in Coconut source)


def is_finite(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #155 (line in Coconut source)
    """Whether xs is known to end, since it has a length."""  #156 (line in Coconut source)
    return known_length(xs) is not None  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_finite)  #155 (line in Coconut source)


@_coconut_tco  #160 (line in Coconut source)
def length(xs: T.Any) -> int:  #160 (line in Coconut source)
    """
    length :: Foldable t => t a -> Int
    """  #163 (line in Coconut source)
    _coconut_where_items_2 = toList(xs)  #165 (line in Coconut source)
    _coconut_where_known_1 = known_length(_coconut_where_items_2)  #166 (line in Coconut source)


    if _coconut_where_known_1 is None:  #164 (line in Coconut source)
        return _coconut_tail_call_of(_builtin_sum)((1 for _ in _coconut_where_items_2))  #164 (line in Coconut source)
    return _coconut_where_known_1  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(length)  #160 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #169 (line in Coconut source)

def elem(x: _coconut_typevar_A_7, xs: _coconut.typing.Iterable[_coconut_typevar_A_7]) -> bool:  #169 (line in Coconut source)
    """
    elem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #172 (line in Coconut source)
    return x in toList(xs)  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elem)  #169 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #176 (line in Coconut source)

def notElem(x: _coconut_typevar_A_8, xs: _coconut.typing.Iterable[_coconut_typevar_A_8]) -> bool:  #176 (line in Coconut source)
    """
    notElem :: (Foldable t, Eq a) => a -> t a -> Bool
    """  #179 (line in Coconut source)
    return x not in toList(xs)  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(notElem)  #176 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #183 (line in Coconut source)

@_coconut_tco  #186 (line in Coconut source)
def maximum(xs: _coconut.typing.Iterable[_coconut_typevar_A_9]) -> _coconut_typevar_A_9:  #183 (line in Coconut source)
    """
    maximum :: (Foldable t, Ord a) => t a -> a
    """  #186 (line in Coconut source)
    found = _builtin_max(toList(xs), default=_sentinel)  #187 (line in Coconut source)
    if found is _sentinel:  #188 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("maximum")  #188 (line in Coconut source)
    return found  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximum)  #183 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #194 (line in Coconut source)
def minimum(xs: _coconut.typing.Iterable[_coconut_typevar_A_10]) -> _coconut_typevar_A_10:  #191 (line in Coconut source)
    """
    minimum :: (Foldable t, Ord a) => t a -> a
    """  #194 (line in Coconut source)
    found = _builtin_min(toList(xs), default=_sentinel)  #195 (line in Coconut source)
    if found is _sentinel:  #196 (line in Coconut source)
        return _coconut_tail_call_of(_require_some)("minimum")  #196 (line in Coconut source)
    return found  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimum)  #191 (line in Coconut source)


_coconut_typevar_A_11 = _coconut.typing.TypeVar("_coconut_typevar_A_11", infer_variance=True)  #199 (line in Coconut source)

@_coconut_tco  #203 (line in Coconut source)
def maximumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_11, _coconut_typevar_A_11], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_11]) -> _coconut_typevar_A_11:  #199 (line in Coconut source)
    """
    maximumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the last of the largest elements, as in Haskell
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("maximumBy", lambda x, y: x if cmp(x, y) == gt else y, xs)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(maximumBy)  #199 (line in Coconut source)


_coconut_typevar_A_12 = _coconut.typing.TypeVar("_coconut_typevar_A_12", infer_variance=True)  #207 (line in Coconut source)

@_coconut_tco  #211 (line in Coconut source)
def minimumBy(cmp: _coconut.typing.Callable[[_coconut_typevar_A_12, _coconut_typevar_A_12], Ordering], xs: _coconut.typing.Iterable[_coconut_typevar_A_12]) -> _coconut_typevar_A_12:  #207 (line in Coconut source)
    """
    minimumBy :: Foldable t => (a -> a -> Ordering) -> t a -> a
    -- returns the first of the smallest elements, as in Haskell
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of(_reduce1)("minimumBy", lambda x, y: y if cmp(x, y) == gt else x, xs)  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(minimumBy)  #207 (line in Coconut source)


if TYPE_CHECKING:  #215 (line in Coconut source)
    _coconut_typevar_N_0 = _coconut.typing.TypeVar("_coconut_typevar_N_0", infer_variance=True)  #215 (line in Coconut source)
    @_coconut.typing.overload  #215 (line in Coconut source)
    @with_arity(1)  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def sum(xs: _coconut.typing.Iterable[_coconut_typevar_N_0]) -> _coconut_typevar_N_0:  #215 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #215 (line in Coconut source)

        return _builtin_sum(toList(xs))  #223 (line in Coconut source)
    @_coconut.typing.overload  #215 (line in Coconut source)
    @with_arity(1)  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def sum(xs: _coconut.typing.Iterable[T.Any], start: _coconut_typevar_N_0) -> _coconut_typevar_N_0:  #215 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #215 (line in Coconut source)

        return _builtin_sum(toList(xs), start)  #224 (line in Coconut source)


    @with_arity(1)  #215 (line in Coconut source)
    @_coconut_tco  #215 (line in Coconut source)
    def sum(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #215 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #215 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    @with_arity(1)  #215 (line in Coconut source)
    @_coconut_tco  #216 (line in Coconut source)
    @_coconut_match_params(('0 xs', '0 xs, start'))  #216 (line in Coconut source)
    def sum(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)
        """
    sum :: (Foldable t, Num a) => t a -> a
    -- (Python's sum(xs, start) works too)
    """  #216 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #216 (line in Coconut source)
        if not _coconut_match_check_0:  #223 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #223 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #223 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #223 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_0  #223 (line in Coconut source)
                if not _coconut_match_kwargs:  #223 (line in Coconut source)
                    _coconut_match_check_0 = True  #223 (line in Coconut source)
            if _coconut_match_check_0:  #223 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #223 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_sum)(toList(xs))  #223 (line in Coconut source)

        if not _coconut_match_check_0:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("start" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #224 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("start")  #224 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_1  #224 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_2  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_0 = True  #224 (line in Coconut source)
            if _coconut_match_check_0:  #224 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #224 (line in Coconut source)
                start = _coconut_match_set_name_start  #224 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_sum)(toList(xs), start)  #224 (line in Coconut source)



        if _coconut_match_check_0 is False:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\sum[N]', _coconut_match_args, _coconut_match_kwargs)  #216 (line in Coconut source)




_coconut_typevar_N_1 = _coconut.typing.TypeVar("_coconut_typevar_N_1", infer_variance=True)  #227 (line in Coconut source)

def product(xs: _coconut.typing.Iterable[_coconut_typevar_N_1]) -> _coconut_typevar_N_1:  #227 (line in Coconut source)
    """
    product :: (Foldable t, Num a) => t a -> a
    """  #230 (line in Coconut source)
    return reduce((_coconut.operator.mul), toList(xs), 1)  # type: ignore  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(product)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def and_(xs: _coconut.typing.Iterable[bool]) -> bool:  #234 (line in Coconut source)
    """
    and_ :: Foldable t => t Bool -> Bool
    and_ = and
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_all)(toList(xs))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(and_)  #234 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def or_(xs: _coconut.typing.Iterable[bool]) -> bool:  #242 (line in Coconut source)
    """
    or_ :: Foldable t => t Bool -> Bool
    or_ = or
    """  #246 (line in Coconut source)
    return _coconut_tail_call_of(_builtin_any)(toList(xs))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(or_)  #242 (line in Coconut source)


if TYPE_CHECKING:  #250 (line in Coconut source)
    _coconut_typevar_A_13 = _coconut.typing.TypeVar("_coconut_typevar_A_13", infer_variance=True)  #250 (line in Coconut source)
    @_coconut.typing.overload  #250 (line in Coconut source)
    @with_arity(2)  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def any(pred: _coconut.typing.Callable[[_coconut_typevar_A_13], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_13]) -> bool:  #250 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #250 (line in Coconut source)

        return (  #258 (line in Coconut source)
            (_builtin_any)(  #261 (line in Coconut source)
            (map)(pred,  #260 (line in Coconut source)
            toList(xs))))  #259 (line in Coconut source)
    @_coconut.typing.overload  #250 (line in Coconut source)
    @with_arity(2)  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def any(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #250 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #250 (line in Coconut source)

        return _builtin_any(toList(xs))  #263 (line in Coconut source)


    @with_arity(2)  #250 (line in Coconut source)
    @_coconut_tco  #250 (line in Coconut source)
    def any(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #250 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #250 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #250 (line in Coconut source)
else:  #250 (line in Coconut source)
    @with_arity(2)  #250 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params(('0 pred, xs', '0 xs'))  #251 (line in Coconut source)
    def any(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)
        """
    any :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's any(xs) works too; it's Haskell's or)
    """  #251 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #251 (line in Coconut source)
        if not _coconut_match_check_1:  #258 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #258 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #258 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #258 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #258 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_3  #258 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_4  #258 (line in Coconut source)
                if not _coconut_match_kwargs:  #258 (line in Coconut source)
                    _coconut_match_check_1 = True  #258 (line in Coconut source)
            if _coconut_match_check_1:  #258 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #258 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #258 (line in Coconut source)

                return _coconut_tail_call_of((_builtin_any))(  #261 (line in Coconut source)
                    (map)(pred,  #260 (line in Coconut source)
                    toList(xs)))  #259 (line in Coconut source)

        if not _coconut_match_check_1:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #263 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_5  #263 (line in Coconut source)
                if not _coconut_match_kwargs:  #263 (line in Coconut source)
                    _coconut_match_check_1 = True  #263 (line in Coconut source)
            if _coconut_match_check_1:  #263 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #263 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_any)(toList(xs))  #263 (line in Coconut source)



        if _coconut_match_check_1 is False:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\any[A]', _coconut_match_args, _coconut_match_kwargs)  #251 (line in Coconut source)




if TYPE_CHECKING:  #266 (line in Coconut source)
    _coconut_typevar_A_14 = _coconut.typing.TypeVar("_coconut_typevar_A_14", infer_variance=True)  #266 (line in Coconut source)
    @_coconut.typing.overload  #266 (line in Coconut source)
    @with_arity(2)  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def all(pred: _coconut.typing.Callable[[_coconut_typevar_A_14], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_14]) -> bool:  #266 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #266 (line in Coconut source)

        return (  #274 (line in Coconut source)
            (_builtin_all)(  #277 (line in Coconut source)
            (map)(pred,  #276 (line in Coconut source)
            toList(xs))))  #275 (line in Coconut source)
    @_coconut.typing.overload  #266 (line in Coconut source)
    @with_arity(2)  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def all(xs: _coconut.typing.Iterable[T.Any]) -> bool:  #266 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #266 (line in Coconut source)

        return _builtin_all(toList(xs))  #279 (line in Coconut source)


    @with_arity(2)  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def all(*_coconut_args: _coconut.typing.Any, **_coconut_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #266 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #266 (line in Coconut source)
else:  #266 (line in Coconut source)
    @with_arity(2)  #266 (line in Coconut source)
    @_coconut_tco  #267 (line in Coconut source)
    @_coconut_match_params(('0 pred, xs', '0 xs'))  #267 (line in Coconut source)
    def all(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #267 (line in Coconut source)
        """
    all :: Foldable t => (a -> Bool) -> t a -> Bool
    -- (Python's all(xs) works too; it's Haskell's and)
    """  #267 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #267 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #267 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #267 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #267 (line in Coconut source)
        if not _coconut_match_check_2:  #274 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #274 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("pred" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #274 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("pred")  #274 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #274 (line in Coconut source)
                _coconut_match_set_name_pred = _coconut_match_temp_6  #274 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_7  #274 (line in Coconut source)
                if not _coconut_match_kwargs:  #274 (line in Coconut source)
                    _coconut_match_check_2 = True  #274 (line in Coconut source)
            if _coconut_match_check_2:  #274 (line in Coconut source)
                pred = _coconut_match_set_name_pred  #274 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #274 (line in Coconut source)

                return _coconut_tail_call_of((_builtin_all))(  #277 (line in Coconut source)
                    (map)(pred,  #276 (line in Coconut source)
                    toList(xs)))  #275 (line in Coconut source)

        if not _coconut_match_check_2:  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #279 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)):  #279 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #279 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_8  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  #279 (line in Coconut source)
                    _coconut_match_check_2 = True  #279 (line in Coconut source)
            if _coconut_match_check_2:  #279 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #279 (line in Coconut source)

                return _coconut_tail_call_of(_builtin_all)(toList(xs))  #279 (line in Coconut source)



        if _coconut_match_check_2 is False:  #267 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def \\all[A]', _coconut_match_args, _coconut_match_kwargs)  #267 (line in Coconut source)




_coconut_typevar_A_15 = _coconut.typing.TypeVar("_coconut_typevar_A_15", infer_variance=True)  #282 (line in Coconut source)

def concat(xss: _coconut.typing.Iterable[_coconut.typing.Iterable[_coconut_typevar_A_15]]) -> _coconut.typing.Iterable[_coconut_typevar_A_15]:  #282 (line in Coconut source)
    """
    concat :: Foldable t => t [a] -> [a]
    -- the result is a lazy iterator
    """  #286 (line in Coconut source)
    return (  #287 (line in Coconut source)
        (flatten)(  #290 (line in Coconut source)
        (map)(toList,  #289 (line in Coconut source)
        toList(xss))))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concat)  #282 (line in Coconut source)


_coconut_typevar_A_16 = _coconut.typing.TypeVar("_coconut_typevar_A_16", infer_variance=True)  #294 (line in Coconut source)
_coconut_typevar_B_2 = _coconut.typing.TypeVar("_coconut_typevar_B_2", infer_variance=True)  #294 (line in Coconut source)

def concatMap(func: _coconut.typing.Callable[[_coconut_typevar_A_16], _coconut.typing.Iterable[_coconut_typevar_B_2]], xs: _coconut.typing.Iterable[_coconut_typevar_A_16]) -> _coconut.typing.Iterable[_coconut_typevar_B_2]:  #294 (line in Coconut source)
    """
    concatMap :: Foldable t => (a -> [b]) -> t a -> [b]
    -- the result is a lazy iterator
    """  #298 (line in Coconut source)
    return (  #299 (line in Coconut source)
        (flatten)(  #302 (line in Coconut source)
        (map)(_coconut_base_compose(func, (toList, 0, False)),  #301 (line in Coconut source)
        toList(xs))))  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(concatMap)  #294 (line in Coconut source)


_coconut_typevar_A_17 = _coconut.typing.TypeVar("_coconut_typevar_A_17", infer_variance=True)  #306 (line in Coconut source)

def find(pred: _coconut.typing.Callable[[_coconut_typevar_A_17], bool], xs: _coconut.typing.Iterable[_coconut_typevar_A_17]) -> Maybe[_coconut_typevar_A_17]:  #306 (line in Coconut source)
    """
    import Data.Foldable
    find :: Foldable t => (a -> Bool) -> t a -> Maybe a
    """  #310 (line in Coconut source)
    return (next)((map)(Just, (filter)(pred, toList(xs))), nothing)  # type: ignore  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(find)  #306 (line in Coconut source)


@_coconut_tco  #314 (line in Coconut source)
def traverse_(func: T.Any, xs: T.Any) -> T.Any:  #314 (line in Coconut source)
    """
    traverse_ :: (Foldable t, Applicative f) => (a -> f b) -> t a -> f ()
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: seqAr(func(x), acc), pure(()), xs)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(traverse_)  #314 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def for_(xs: T.Any, func: T.Any) -> T.Any:  #321 (line in Coconut source)
    """
    import Data.Foldable
    for_ :: (Foldable t, Applicative f) => t a -> (a -> f b) -> f ()
    """  #325 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(func, xs)  #326 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(for_)  #321 (line in Coconut source)


@_coconut_tco  #329 (line in Coconut source)
def mapM_(func: T.Any, xs: T.Any) -> T.Any:  #329 (line in Coconut source)
    """
    mapM_ :: (Foldable t, Monad m) => (a -> m b) -> t a -> m ()
    """  #332 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(lambda x, acc: (seqM)(func(x), acc), pure(()), xs)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapM_)  #329 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def forM_(xs: T.Any, func: T.Any) -> T.Any:  #336 (line in Coconut source)
    """
    import Control.Monad
    forM_ :: (Foldable t, Monad m) => t a -> (a -> m b) -> m ()
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(func, xs)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM_)  #336 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def sequenceA_(xs: T.Any) -> T.Any:  #344 (line in Coconut source)
    """
    sequenceA_ :: (Foldable t, Applicative f) => t (f a) -> f ()
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(traverse_)(ident, xs)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA_)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def sequence_(xs: T.Any) -> T.Any:  #351 (line in Coconut source)
    """
    sequence_ :: (Foldable t, Monad m) => t (m a) -> m ()
    """  #354 (line in Coconut source)
    return _coconut_tail_call_of(mapM_)(ident, xs)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequence_)  #351 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def asum(xs: T.Any) -> T.Any:  #358 (line in Coconut source)
    """
    import Data.Foldable
    asum :: (Foldable t, Alternative f) => t (f a) -> f a
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(foldr)(alt, empty, xs)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(asum)  #358 (line in Coconut source)


msum = asum  #366 (line in Coconut source)


_coconut_typevar_A_18 = _coconut.typing.TypeVar("_coconut_typevar_A_18", infer_variance=True)  #369 (line in Coconut source)
_coconut_typevar_B_3 = _coconut.typing.TypeVar("_coconut_typevar_B_3", infer_variance=True)  #369 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def foldrM(func: _coconut.typing.Callable[[_coconut_typevar_A_18, _coconut_typevar_B_3], T.Any], init: _coconut_typevar_B_3, xs: _coconut.typing.Iterable[_coconut_typevar_A_18]) -> T.Any:  #369 (line in Coconut source)
    """
    import Data.Foldable
    foldrM :: (Foldable t, Monad m) => (a -> b -> m b) -> b -> t a -> m b
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(foldl(lambda k, x: (lambda acc: (bind)(func(x, acc), k)), (lambda acc: pure(acc)), xs))(init)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldrM)  #369 (line in Coconut source)


_coconut_typevar_A_19 = _coconut.typing.TypeVar("_coconut_typevar_A_19", infer_variance=True)  #377 (line in Coconut source)
_coconut_typevar_B_4 = _coconut.typing.TypeVar("_coconut_typevar_B_4", infer_variance=True)  #377 (line in Coconut source)

@_coconut_tco  #381 (line in Coconut source)
def foldlM(func: _coconut.typing.Callable[[_coconut_typevar_B_4, _coconut_typevar_A_19], T.Any], init: _coconut_typevar_B_4, xs: _coconut.typing.Iterable[_coconut_typevar_A_19]) -> T.Any:  #377 (line in Coconut source)
    """
    import Data.Foldable
    foldlM :: (Foldable t, Monad m) => (b -> a -> m b) -> b -> t a -> m b
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(_fold_rest)(func, tuple(toList(xs)), 0, init, None)  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldlM)  #377 (line in Coconut source)


def _holds_result(m: T.Any) -> bool:  #385 (line in Coconut source)
    """Whether an action is only its result in something, as with Maybe's Just, Either's Right, and Identity."""  #386 (line in Coconut source)
    from prelude.base.newtype import Newtype  #387 (line in Coconut source)
    return (  #388 (line in Coconut source)
        (isinstance)(m, (Just, Right))  #389 (line in Coconut source)
        or getattr(type(m), "__bind__", None) is Newtype.__bind__)  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_holds_result)  #385 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def _fold_rest(  #394 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any], T.Any],  #395 (line in Coconut source)
    xs: _coconut.typing.Sequence[T.Any],  #396 (line in Coconut source)
    i: int,  #397 (line in Coconut source)
    acc: T.Any,  #398 (line in Coconut source)
    last: T.Any  #399 (line in Coconut source)
    ) -> T.Any:  #400 (line in Coconut source)
    """Goes on from acc, which is in last if that's something that holds it."""  #401 (line in Coconut source)
    while True:  #394 (line in Coconut source)
        if i == len(xs):  #402 (line in Coconut source)
            if last is None:  #403 (line in Coconut source)
                return _coconut_tail_call_of(pure)(acc)  #403 (line in Coconut source)
            return _coconut_tail_call_of((asTypeOf))(pure(acc), last)  #403 (line in Coconut source)
        found = func(acc, xs[i])  #404 (line in Coconut source)
        m = found if last is None else (asTypeOf)(found, last)  #405 (line in Coconut source)
        if _holds_result(m):  #406 (line in Coconut source)
            # (binding these is only going on with what's inside, which needs no stack here)
            try:  #408 (line in Coconut source)
                _coconut_tre_check_0 = _fold_rest is _coconut_recursive_func_0  #408 (line in Coconut source)
            except _coconut.NameError:  #408 (line in Coconut source)
                _coconut_tre_check_0 = False  #408 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #408 (line in Coconut source)
                (func, xs, i, acc, last,) = (func, xs, i + 1, m[0], m,)  #408 (line in Coconut source)
                continue  #408 (line in Coconut source)
            else:  #408 (line in Coconut source)
                return _coconut_tail_call_of(_fold_rest)(func, xs, i + 1, m[0], m)  #408 (line in Coconut source)

        return _coconut_tail_call_of((bind))(m, _coconut_complex_partial(_fold_rest, {0: func, 1: xs, 2: i + 1, 4: None}, 5, ()))  #409 (line in Coconut source)
        return None  #394 (line in Coconut source)





_coconut_recursive_func_0 = _fold_rest  #394 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold_rest)  #394 (line in Coconut source)


# Traversable:
def _push(stack: T.Any, x: T.Any) -> T.Any:  #415 (line in Coconut source)
    return (x, stack)  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_push)  #415 (line in Coconut source)


def _pushed(stack: T.Any) -> T.List[T.Any]:  #418 (line in Coconut source)
    """What _push put on a stack, in the order it was pushed."""  #419 (line in Coconut source)
    return [_coconut_obj[0] for _coconut_obj in (takewhile)(bool, iterate(_coconut.operator.itemgetter((1)), stack))][::-1]  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pushed)  #418 (line in Coconut source)


if TYPE_CHECKING:  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def traverse(func: T.Any, xs: T.Any) -> T.Any:  #423 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #423 (line in Coconut source)

        _coconut_case_func_0 = func  #431 (line in Coconut source)
        _coconut_case_xs_0 = xs  #431 (line in Coconut source)
        if (defines)(_coconut_case_xs_0, "__traverse__"):  #431 (line in Coconut source)
            return method(_coconut_case_xs_0, "__traverse__")(_coconut_case_func_0)  #431 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #432 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_0):  #432 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_sentinel  #432 (line in Coconut source)
            keys = (tuple)(_coconut_case_xs_1.keys())  #433 (line in Coconut source)
            return (fmap)(  #434 (line in Coconut source)
                lambda vals: rebuild(_coconut_case_xs_1, zip(keys, vals)),  #435 (line in Coconut source)
                traverse(func, (tuple)(_coconut_case_xs_1.values())))  #434 (line in Coconut source)
        _coconut_case_xs_2 = _coconut_sentinel  #437 (line in Coconut source)
        return (fmap)(  #438 (line in Coconut source)
            _coconut_base_compose(_pushed, (_coconut_partial(rebuild, _coconut_case_xs_2), 0, False)),  #439 (line in Coconut source)
            reduce(lambda acc, x: liftA2(_push, acc, func(x)), toList(_coconut_case_xs_2), pure(())))  #438 (line in Coconut source)


else:  #423 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    @_coconut_match_params('0 func, xs', {"func": 'T.Any', "xs": 'T.Any', "return": 'T.Any'})  #423 (line in Coconut source)
    def traverse(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #423 (line in Coconut source)
        """
    traverse :: (Traversable t, Applicative f) => (a -> f b) -> t a -> f (t b)
    -- traverse is overridden by the __traverse__ method; by default, it
    --  traverses sequences (and the values of mappings), rebuilding the
    --  same type of container
    """  #423 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #423 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #423 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #423 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #423 (line in Coconut source)
        if not _coconut_match_check_3:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #431 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #431 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #431 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #431 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_9  #431 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_10  #431 (line in Coconut source)
                if not _coconut_match_kwargs:  #431 (line in Coconut source)
                    _coconut_match_check_3 = True  #431 (line in Coconut source)
            if _coconut_match_check_3:  #431 (line in Coconut source)
                func = _coconut_match_set_name_func  #431 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #431 (line in Coconut source)
                if (defines)(xs, "__traverse__"):  #431 (line in Coconut source)

                    return _coconut_tail_call_of(method(xs, "__traverse__"))(func)  #431 (line in Coconut source)
                else:  #431 (line in Coconut source)
                    _coconut_match_check_3 = False  #431 (line in Coconut source)

        if not _coconut_match_check_3:  #432 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #432 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #432 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #432 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #432 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_11  #432 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, _Mapping):  #432 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_12  #432 (line in Coconut source)
                    if not _coconut_match_kwargs:  #432 (line in Coconut source)
                        _coconut_match_check_3 = True  #432 (line in Coconut source)
            if _coconut_match_check_3:  #432 (line in Coconut source)
                func = _coconut_match_set_name_func  #432 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #432 (line in Coconut source)

                keys = (tuple)(xs.keys())  #433 (line in Coconut source)
                return _coconut_tail_call_of((fmap))(  #434 (line in Coconut source)
                    lambda vals: rebuild(xs, zip(keys, vals)),  #435 (line in Coconut source)
                    traverse(func, (tuple)(xs.values())))  #434 (line in Coconut source)

        if not _coconut_match_check_3:  #437 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #437 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("xs" in _coconut_match_kwargs)):  #437 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #437 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("xs")  #437 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_13  #437 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_14  #437 (line in Coconut source)
                if not _coconut_match_kwargs:  #437 (line in Coconut source)
                    _coconut_match_check_3 = True  #437 (line in Coconut source)
            if _coconut_match_check_3:  #437 (line in Coconut source)
                func = _coconut_match_set_name_func  #437 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #437 (line in Coconut source)

                return _coconut_tail_call_of((fmap))(  #438 (line in Coconut source)
                    _coconut_base_compose(_pushed, (_coconut_partial(rebuild, xs), 0, False)),  #439 (line in Coconut source)
                    reduce(lambda acc, x: liftA2(_push, acc, func(x)), toList(xs), pure(())))  #438 (line in Coconut source)



        if _coconut_match_check_3 is False:  #423 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def traverse', _coconut_match_args, _coconut_match_kwargs)  #423 (line in Coconut source)




@_coconut_tco  #443 (line in Coconut source)
def sequenceA(xs: T.Any) -> T.Any:  #443 (line in Coconut source)
    """
    sequenceA :: (Traversable t, Applicative f) => t (f a) -> f (t a)
    """  #446 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(ident, xs)  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sequenceA)  #443 (line in Coconut source)


mapM = traverse  #450 (line in Coconut source)
sequence = sequenceA  #451 (line in Coconut source)


@_coconut_tco  #454 (line in Coconut source)
def forM(xs: T.Any, func: T.Any) -> T.Any:  #454 (line in Coconut source)
    """
    import Control.Monad
    forM :: (Traversable t, Monad m) => t a -> (a -> m b) -> m (t b)
    """  #458 (line in Coconut source)
    return _coconut_tail_call_of(traverse)(func, xs)  #459 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forM)  #454 (line in Coconut source)


_coconut_typevar_S_0 = _coconut.typing.TypeVar("_coconut_typevar_S_0", infer_variance=True)  #462 (line in Coconut source)
_coconut_typevar_A_20 = _coconut.typing.TypeVar("_coconut_typevar_A_20", infer_variance=True)  #462 (line in Coconut source)
_coconut_typevar_B_5 = _coconut.typing.TypeVar("_coconut_typevar_B_5", infer_variance=True)  #462 (line in Coconut source)

def mapAccumL(func: _coconut.typing.Callable[[_coconut_typevar_S_0, _coconut_typevar_A_20], (_coconut.typing.Tuple[_coconut_typevar_S_0, _coconut_typevar_B_5])], init: _coconut_typevar_S_0, xs: _coconut.typing.Iterable[_coconut_typevar_A_20]) -> (_coconut.typing.Tuple[_coconut_typevar_S_0, T.Any]):  #462 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumL :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #466 (line in Coconut source)
    _coconut_where_acc_0, _coconut_where_ys_0 = _map_accum(func, init, toList(xs))  #468 (line in Coconut source)


    return (_coconut_where_acc_0, _replaced(xs, _coconut_where_ys_0))  #467 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumL)  #462 (line in Coconut source)


_coconut_typevar_S_1 = _coconut.typing.TypeVar("_coconut_typevar_S_1", infer_variance=True)  #471 (line in Coconut source)
_coconut_typevar_A_21 = _coconut.typing.TypeVar("_coconut_typevar_A_21", infer_variance=True)  #471 (line in Coconut source)
_coconut_typevar_B_6 = _coconut.typing.TypeVar("_coconut_typevar_B_6", infer_variance=True)  #471 (line in Coconut source)

def mapAccumR(func: _coconut.typing.Callable[[_coconut_typevar_S_1, _coconut_typevar_A_21], (_coconut.typing.Tuple[_coconut_typevar_S_1, _coconut_typevar_B_6])], init: _coconut_typevar_S_1, xs: _coconut.typing.Iterable[_coconut_typevar_A_21]) -> (_coconut.typing.Tuple[_coconut_typevar_S_1, T.Any]):  #471 (line in Coconut source)
    """
    import Data.Traversable
    mapAccumR :: Traversable t => (s -> a -> (s, b)) -> s -> t a -> (s, t b)
    """  #475 (line in Coconut source)
    _coconut_where_acc_1, _coconut_where_ys_1 = _map_accum(func, init, reversed(toList_(xs)))  #477 (line in Coconut source)


    return (_coconut_where_acc_1, _replaced(xs, _coconut_where_ys_1[::-1]))  #476 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAccumR)  #471 (line in Coconut source)


def _map_accum(func: T.Any, init: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> (_coconut.typing.Tuple[T.Any, T.List[T.Any]]):  #480 (line in Coconut source)
    steps: T.List[T.Any] = list(scan(lambda acc_y, x: func(acc_y[0], x), xs, (init, None)))  #481 (line in Coconut source)
    return (steps[-1][0], [y for _, y in steps[1:]])  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_map_accum)  #480 (line in Coconut source)


if TYPE_CHECKING:  #485 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    def _replaced(xs: T.Any, ys: T.List[T.Any]) -> T.Any:  #485 (line in Coconut source)
        """xs with its elements replaced by the ones in ys."""  #485 (line in Coconut source)

        _coconut_case_xs_3 = xs  #488 (line in Coconut source)
        if (defines)(_coconut_case_xs_3, "__traverse__"):  #488 (line in Coconut source)
            from prelude.Data.Functor.Identity import Identity  #489 (line in Coconut source)
            from prelude.Data.Functor.Identity import runIdentity  #489 (line in Coconut source)
            rest = iter(ys)  #490 (line in Coconut source)
            return runIdentity(traverse(lambda _: Identity(next(rest)), _coconut_case_xs_3))  #491 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_Mapping, _coconut.typing.cast(_Mapping, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #492 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_1):  #492 (line in Coconut source)
            _coconut_case_xs_4 = _coconut_sentinel  #492 (line in Coconut source)
            return rebuild(_coconut_case_xs_4, zip(_coconut_case_xs_4.keys(), ys))  #492 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_Sequence, _coconut.typing.cast(_Sequence, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #493 (line in Coconut source)
        if _coconut.is_instance(xs, _coconut_case_instance_2):  #493 (line in Coconut source)
            _coconut_case_xs_5 = _coconut_sentinel  #493 (line in Coconut source)
            return rebuild(_coconut_case_xs_5, ys)  #493 (line in Coconut source)
        return ys  #494 (line in Coconut source)


else:  #485 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    @_coconut_match_params('0 xs, ys', {"xs": 'T.Any', "ys": 'T.List[T.Any]', "return": 'T.Any'})  #485 (line in Coconut source)
    def _replaced(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #485 (line in Coconut source)
        """xs with its elements replaced by the ones in ys."""  #485 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #485 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #485 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #485 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #485 (line in Coconut source)
        if not _coconut_match_check_4:  #488 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #488 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #488 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #488 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #488 (line in Coconut source)
                _coconut_match_set_name_xs = _coconut_match_temp_15  #488 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_16  #488 (line in Coconut source)
                if not _coconut_match_kwargs:  #488 (line in Coconut source)
                    _coconut_match_check_4 = True  #488 (line in Coconut source)
            if _coconut_match_check_4:  #488 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #488 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #488 (line in Coconut source)
                if (defines)(xs, "__traverse__"):  #488 (line in Coconut source)

                    from prelude.Data.Functor.Identity import Identity  #489 (line in Coconut source)
                    from prelude.Data.Functor.Identity import runIdentity  #489 (line in Coconut source)
                    rest = iter(ys)  #490 (line in Coconut source)
                    return _coconut_tail_call_of(runIdentity)(traverse(lambda _: Identity(next(rest)), xs))  #491 (line in Coconut source)
                else:  #488 (line in Coconut source)
                    _coconut_match_check_4 = False  #488 (line in Coconut source)

        if not _coconut_match_check_4:  #492 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #492 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #492 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #492 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #492 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_17, _Mapping):  #492 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_17  #492 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_18  #492 (line in Coconut source)
                    if not _coconut_match_kwargs:  #492 (line in Coconut source)
                        _coconut_match_check_4 = True  #492 (line in Coconut source)
            if _coconut_match_check_4:  #492 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #492 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #492 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, zip(xs.keys(), ys))  #492 (line in Coconut source)

        if not _coconut_match_check_4:  #493 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #493 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("xs" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #493 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("xs")  #493 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #493 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, _Sequence):  #493 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_19  #493 (line in Coconut source)
                    _coconut_match_set_name_ys = _coconut_match_temp_20  #493 (line in Coconut source)
                    if not _coconut_match_kwargs:  #493 (line in Coconut source)
                        _coconut_match_check_4 = True  #493 (line in Coconut source)
            if _coconut_match_check_4:  #493 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #493 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #493 (line in Coconut source)

                return _coconut_tail_call_of(rebuild)(xs, ys)  #493 (line in Coconut source)

        if not _coconut_match_check_4:  #494 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #494 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("ys" in _coconut_match_kwargs)):  #494 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ys")  #494 (line in Coconut source)
                _coconut_match_set_name_ys = _coconut_match_temp_21  #494 (line in Coconut source)
                if not _coconut_match_kwargs:  #494 (line in Coconut source)
                    _coconut_match_check_4 = True  #494 (line in Coconut source)
            if _coconut_match_check_4:  #494 (line in Coconut source)
                ys = _coconut_match_set_name_ys  #494 (line in Coconut source)

                return ys  #494 (line in Coconut source)



        if _coconut_match_check_4 is False:  #485 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _replaced', _coconut_match_args, _coconut_match_kwargs)  #485 (line in Coconut source)




__all__ = [  #497 (line in Coconut source)
    "Foldable",  #498 (line in Coconut source)
    "toList",  #499 (line in Coconut source)
    "toList_",  #500 (line in Coconut source)
    "foldr",  #501 (line in Coconut source)
    "foldl",  #502 (line in Coconut source)
    "foldr_",  #503 (line in Coconut source)
    "foldl_",  #504 (line in Coconut source)
    "foldMap_",  #505 (line in Coconut source)
    "foldr1",  #506 (line in Coconut source)
    "foldl1",  #507 (line in Coconut source)
    "foldMap",  #508 (line in Coconut source)
    "fold",  #509 (line in Coconut source)
    "null",  #510 (line in Coconut source)
    "length",  #511 (line in Coconut source)
    "elem",  #512 (line in Coconut source)
    "notElem",  #513 (line in Coconut source)
    "maximum",  #514 (line in Coconut source)
    "minimum",  #515 (line in Coconut source)
    "maximumBy",  #516 (line in Coconut source)
    "minimumBy",  #517 (line in Coconut source)
    "sum",  #518 (line in Coconut source)
    "product",  #519 (line in Coconut source)
    "and_",  #520 (line in Coconut source)
    "or_",  #521 (line in Coconut source)
    "any",  #522 (line in Coconut source)
    "all",  #523 (line in Coconut source)
    "concat",  #524 (line in Coconut source)
    "concatMap",  #525 (line in Coconut source)
    "find",  #526 (line in Coconut source)
    "traverse_",  #527 (line in Coconut source)
    "for_",  #528 (line in Coconut source)
    "mapM_",  #529 (line in Coconut source)
    "forM_",  #530 (line in Coconut source)
    "sequenceA_",  #531 (line in Coconut source)
    "sequence_",  #532 (line in Coconut source)
    "asum",  #533 (line in Coconut source)
    "msum",  #534 (line in Coconut source)
    "foldrM",  #535 (line in Coconut source)
    "foldlM",  #536 (line in Coconut source)
    "Traversable",  #537 (line in Coconut source)
    "traverse",  #538 (line in Coconut source)
    "sequenceA",  #539 (line in Coconut source)
    "mapM",  #540 (line in Coconut source)
    "sequence",  #541 (line in Coconut source)
    "forM",  #542 (line in Coconut source)
    "mapAccumL",  #543 (line in Coconut source)
    "mapAccumR"]  #544 (line in Coconut source)
