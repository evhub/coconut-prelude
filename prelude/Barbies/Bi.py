#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4eb2829b

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/Barbies/Bi.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Barbies.Bi: records with two functors, which can both be changed at once.

    data Offer[F, G](price: Wear[F, float], notes: Wear[G, str])

    offer = Offer(Just(9.5), ["red"])
    btmap(maybeToList, listToMaybe, offer) == Offer([9.5], Just("red"))

A record that's inside of what its own fields wear needs both to be the same,
which the functions that end in 1 are for:

    data Family[F1, F](children: Wear[F1, Person[F]])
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import mappend  #17 (line in Coconut source)
from prelude.base.newtype import Wrapper  #18 (line in Coconut source)
from prelude.Data.Functor.Barbie import baddDicts  #19 (line in Coconut source)
from prelude.Data.Functor.Barbie import bfoldMap  #19 (line in Coconut source)
from prelude.Data.Functor.Barbie import bmap  #19 (line in Coconut source)
from prelude.Data.Functor.Barbie import bprod  #19 (line in Coconut source)
from prelude.Data.Functor.Barbie import bpure  #19 (line in Coconut source)
from prelude.Data.Functor.Barbie import btraverse  #19 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #22 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #23 (line in Coconut source)
from prelude.Data.Functor.Transformer import taddDicts  #24 (line in Coconut source)
from prelude.Data.Functor.Transformer import tfoldMap  #24 (line in Coconut source)
from prelude.Data.Functor.Transformer import tmap  #24 (line in Coconut source)
from prelude.Data.Functor.Transformer import tprod  #24 (line in Coconut source)
from prelude.Data.Functor.Transformer import ttraverse  #24 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def btmap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #29 (line in Coconut source)
    """
    btmap :: (FunctorB (b f), FunctorT b) => (forall a. f a -> f' a) -> (forall a. g a -> g' a) -> b f g -> b f' g'
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(tmap)(f, bmap(g, x))  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btmap)  #29 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def btmap1(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #36 (line in Coconut source)
    """
    btmap1 :: (FunctorB (b f), FunctorT b) => (forall a. f a -> g a) -> b f f -> b g g
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(btmap)(func, func, x)  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btmap1)  #36 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def bttraverse(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #43 (line in Coconut source)
    """
    bttraverse :: (TraversableB (b f), TraversableT b, Monad t) => (forall a. f a -> t (f' a)) -> (forall a. g a -> t (g' a)) -> b f g -> t (b f' g')
    -- the second functor's effects come first
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of((bind))(btraverse(g, x), _coconut_partial(ttraverse, f))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bttraverse)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def bttraverse1(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #51 (line in Coconut source)
    """
    bttraverse1 :: (TraversableB (b f), TraversableT b, Monad t) => (forall a. f a -> t (g a)) -> b f f -> t (b g g)
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(bttraverse)(func, func, x)  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bttraverse1)  #51 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def btfor1(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #58 (line in Coconut source)
    """
    btfor1 :: (TraversableB (b f), TraversableT b, Monad t) => b f f -> (forall a. f a -> t (g a)) -> t (b g g)
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(bttraverse1)(func, x)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btfor1)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def bttraverse_(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #65 (line in Coconut source)
    """
    bttraverse_ :: (TraversableB (b f), TraversableT b, Monad e) => (forall a. f a -> e c) -> (forall a. g a -> e d) -> b f g -> e ()
    """  #68 (line in Coconut source)
    _coconut_where_neuter_0 = _coconut_partial(fmap, const(Const(())))  #70 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(const(()), bttraverse(_coconut_base_compose(f, (_coconut_where_neuter_0, 0, False)), _coconut_base_compose(g, (_coconut_where_neuter_0, 0, False)), x))  #69 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bttraverse_)  #65 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def btfoldMap(f: _coconut.typing.Callable[[T.Any], T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #73 (line in Coconut source)
    """
    btfoldMap :: (TraversableB (b f), TraversableT b, Monoid m) => (forall a. f a -> m) -> (forall a. g a -> m) -> b f g -> m
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of((mappend))(bfoldMap(g, x), tfoldMap(f, x))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btfoldMap)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def btpure(tp: T.Any, x: T.Any, y: T.Any) -> T.Any:  #80 (line in Coconut source)
    """
    btpure :: (ApplicativeB (b Unit), FunctorT b) => (forall a. f a) -> (forall a. g a) -> b f g
    -- a record of type tp
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(tmap)(const(x), bpure(tp, y))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btpure)  #80 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def btpure1(tp: T.Any, x: T.Any) -> T.Any:  #88 (line in Coconut source)
    """
    btpure1 :: (ApplicativeB (b Unit), FunctorT b) => (forall a. f a) -> b f f
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(btpure)(tp, x, x)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btpure1)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def btprod(x: T.Any, y: T.Any) -> T.Any:  #95 (line in Coconut source)
    """
    btprod :: (ApplicativeB (b (Alt (Product f f'))), FunctorT b, Alternative f, Alternative f') => b f g -> b f' g' -> b (f `Product` f') (g `Product` g')
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of((tmap))(((lambda _coconut_obj: _coconut_obj.pair) if TYPE_CHECKING else _coconut.operator.attrgetter("pair")), bprod(tmap(_OneL, x), tmap(_OneR, y)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btprod)  #95 (line in Coconut source)


class _OneL(_coconut.NamedTuple("_OneL", [("x", 'T.Any')])):  #102 (line in Coconut source)
    """What's worn on the left, until it's mappended to what's on the right."""  #103 (line in Coconut source)

    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('x',)  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        x: T.Any  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)

    def __mappend__(self, other: _OneR) -> _Both:  #105 (line in Coconut source)
        return _Both(Pair(self.x, other.x))  #105 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #105 (line in Coconut source)

class _OneR(_coconut.NamedTuple("_OneR", [("x", 'T.Any')])):  #108 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('x',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        x: T.Any  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #108 (line in Coconut source)


class _Both(_coconut.NamedTuple("_Both", [("pair", 'Pair')])):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('pair',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        pair: Pair  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pair,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pair',))  #111 (line in Coconut source)


class Flip(_coconut.NamedTuple("Flip", [("runFlip", 'T.Any')]), Wrapper):  #114 (line in Coconut source)
    """
    newtype Flip b l r = Flip {runFlip :: b r l}
    -- a record with its two functors the other way round
    """  #118 (line in Coconut source)

    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('runFlip',)  #114 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #114 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #114 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        runFlip: T.Any  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runFlip,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #114 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #114 (line in Coconut source)
        __iter_getitem__ = None  #114 (line in Coconut source)

    def __bmap__(self, func: T.Any) -> Flip:  #120 (line in Coconut source)
        return Flip(tmap(func, self.runFlip))  #120 (line in Coconut source)


    @_coconut_tco  #122 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #122 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Flip, ttraverse(func, self.runFlip))  #123 (line in Coconut source)


    def __bprod__(self, other: Flip) -> Flip:  #125 (line in Coconut source)
        return Flip(tprod(self.runFlip, other.runFlip))  #125 (line in Coconut source)


    def __baddDicts__(self) -> Flip:  #127 (line in Coconut source)
        return Flip(taddDicts(self.runFlip))  #127 (line in Coconut source)


    def __tmap__(self, func: T.Any) -> Flip:  #129 (line in Coconut source)
        return Flip(bmap(func, self.runFlip))  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #131 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Flip, btraverse(func, self.runFlip))  #132 (line in Coconut source)


    def __tprod__(self, other: Flip) -> Flip:  #134 (line in Coconut source)
        return Flip(bprod(self.runFlip, other.runFlip))  #134 (line in Coconut source)


    def __taddDicts__(self) -> Flip:  #136 (line in Coconut source)
        return Flip(baddDicts(self.runFlip))  #136 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runFlip',))  #136 (line in Coconut source)

__all__ = [  #139 (line in Coconut source)
    "btmap",  #140 (line in Coconut source)
    "btmap1",  #141 (line in Coconut source)
    "bttraverse",  #142 (line in Coconut source)
    "bttraverse1",  #143 (line in Coconut source)
    "btfor1",  #144 (line in Coconut source)
    "bttraverse_",  #145 (line in Coconut source)
    "btfoldMap",  #146 (line in Coconut source)
    "btpure",  #147 (line in Coconut source)
    "btpure1",  #148 (line in Coconut source)
    "btprod",  #149 (line in Coconut source)
    "Flip"]  #150 (line in Coconut source)
