#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2c2c68e5

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Data/Functor/Barbie.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Barbie (the barbies package): records whose fields all wear the
same functor, which can be changed for another.

    data Person[F](name: Wear[F, str], age: Wear[F, int])

    Person[Maybe]                 # what's been filled in so far
    Person[Either[str, T.Any]]    # each field, or what's wrong with it
    Person[list]                  # a table, as its columns
    Person[Bare]                  # the plain record (see Barbies.Bare)

Wear[F, str] is Haskell's f String. A field can also be another record like
this (Address[F]), have some in a functor (Address[F][]), or wear nothing,
and is then left as it is. Nothing needs deriving, since these functions
look at the annotations, though a type can have methods of its own:
__bmap__(func), __btraverse__(func), __bprod__(other), __baddDicts__(), and
the static __bpure__(func), which makes a record of func(field's type), and
__bdistribute__(xs).

A function that needs a type class of what's in the fields takes each field's
type first, and is given to the versions with a C, which are where Haskell's
take a constraint:

    texts = Person(Just("Ada"), Just("36"))    # Person[Maybe], all strs
    bmapC((tp, text) => text `bind` (readMaybe$(?, tp)), texts)

Functions that make a record from nothing are given its type: bpure(Person,
nothing).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



import inspect as _inspect  #31 (line in Coconut source)
if TYPE_CHECKING:  #32 (line in Coconut source)
    import typing as T  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    try:  #32 (line in Coconut source)
        T = _coconut.typing  #32 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #32 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #32 (line in Coconut source)

from prelude.base.classes import fmap  #34 (line in Coconut source)
from prelude.base.classes import asTypeOf  #34 (line in Coconut source)
from prelude.base.classes import liftA2  #34 (line in Coconut source)
from prelude.base.classes import mappend  #34 (line in Coconut source)
from prelude.base.classes import mempty  #34 (line in Coconut source)
from prelude.base.classes import pure  #34 (line in Coconut source)
from prelude.base.foldable import traverse  #35 (line in Coconut source)
from prelude.base.instances import instance  #36 (line in Coconut source)
from prelude.base.instances import method  #36 (line in Coconut source)
from prelude.base.wearing import Dict  #37 (line in Coconut source)
from prelude.base.wearing import Level  #37 (line in Coconut source)
from prelude.base.wearing import Wear  #37 (line in Coconut source)
from prelude.base.wearing import distributed  #37 (line in Coconut source)
from prelude.base.wearing import made  #37 (line in Coconut source)
from prelude.base.wearing import mapped  #37 (line in Coconut source)
from prelude.base.wearing import produced  #37 (line in Coconut source)
from prelude.base.wearing import traversed  #37 (line in Coconut source)
from prelude.base.wearing import with_types  #37 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #48 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #49 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #50 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #50 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #51 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #52 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #52 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #53 (line in Coconut source)
from prelude.util import type_parts  #54 (line in Coconut source)
from prelude.util import unalias  #54 (line in Coconut source)

_LEVEL = Level(1, "b")  #56 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def bmap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #59 (line in Coconut source)
    """
    bmap :: FunctorB b => (forall a. f a -> g a) -> b f -> b g
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_LEVEL, func, x)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bmap)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def btraverse(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #66 (line in Coconut source)
    """
    btraverse :: (TraversableB b, Applicative e) => (forall a. f a -> e (g a)) -> b f -> e (b g)
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(traversed)(_LEVEL, func, x)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btraverse)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def bfor(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #73 (line in Coconut source)
    """
    bfor :: (TraversableB b, Applicative e) => b f -> (forall a. f a -> e (g a)) -> e (b g)
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(btraverse)(func, x)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfor)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def btraverse_(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #80 (line in Coconut source)
    """
    btraverse_ :: (TraversableB b, Applicative e) => (forall a. f a -> e c) -> b f -> e ()
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), btraverse(func, x))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btraverse_)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def bfor_(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #87 (line in Coconut source)
    """
    bfor_ :: (TraversableB b, Applicative e) => b f -> (forall a. f a -> e c) -> e ()
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(btraverse_)(func, x)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfor_)  #87 (line in Coconut source)


def bfoldMap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #94 (line in Coconut source)
    """
    bfoldMap :: (TraversableB b, Monoid m) => (forall a. f a -> m) -> b f -> m
    """  #97 (line in Coconut source)
    _coconut_where_total_0 = (asTypeOf)(btraverse(_coconut_base_compose(func, (Const, 0, False)), x), Const(mempty))  #99 (line in Coconut source)


    return _coconut_where_total_0.getConst  #98 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfoldMap)  #94 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def bsequence(x: T.Any) -> T.Any:  #102 (line in Coconut source)
    """
    bsequence :: (Applicative e, TraversableB b) => b (Compose e f) -> e (b f)
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(btraverse)(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), x)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bsequence)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def bsequence_(x: T.Any) -> T.Any:  #109 (line in Coconut source)
    """
    bsequence' :: (Applicative e, TraversableB b) => b e -> e (b Identity)
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(btraverse)(_coconut_partial(fmap, Identity), x)  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bsequence_)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def bdistribute(tp: T.Any, xs: T.Any) -> T.Any:  #116 (line in Coconut source)
    """
    bdistribute :: (DistributiveB b, Functor f) => f (b g) -> b (Compose f g)
    -- of records of type tp
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(distributed)(_LEVEL, tp, xs)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bdistribute)  #116 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def bdistribute_(tp: T.Any, xs: T.Any) -> T.Any:  #124 (line in Coconut source)
    """
    bdistribute' :: (DistributiveB b, Functor f) => f (b Identity) -> b f
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(bcotraverse)(tp, _coconut_partial(fmap, runIdentity), xs)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bdistribute_)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def bcotraverse(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #131 (line in Coconut source)
    """
    bcotraverse :: (DistributiveB b, Functor f) => (forall a. f (g a) -> f a) -> f (b g) -> b f
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of((bmap))(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (func, 0, False)), bdistribute(tp, xs))  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcotraverse)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def bdecompose(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #138 (line in Coconut source)
    """
    bdecompose :: DistributiveB b => (a -> b Identity) -> b ((->) a)
    -- a function that makes a record as a record of functions
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(bdistribute_)(tp, func)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bdecompose)  #138 (line in Coconut source)


def brecompose(funcs: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #146 (line in Coconut source)
    """
    brecompose :: FunctorB b => b ((->) a) -> a -> b Identity
    """  #149 (line in Coconut source)
    return lambda x: bmap(lambda func: Identity(func(x)), funcs)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brecompose)  #146 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def bpure(tp: T.Any, x: T.Any) -> T.Any:  #153 (line in Coconut source)
    """
    bpure :: ApplicativeB b => (forall a. f a) -> b f
    -- a record of type tp, each of whose fields wears the same: bpure(Person, nothing)
    """  #157 (line in Coconut source)
    return _coconut_tail_call_of(made)(_LEVEL, tp, const(x))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bpure)  #153 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def bprod(x: T.Any, y: T.Any) -> T.Any:  #161 (line in Coconut source)
    """
    bprod :: ApplicativeB b => b f -> b g -> b (f `Product` g)
    -- fields that don't wear anything are mappended
    """  #165 (line in Coconut source)
    return _coconut_tail_call_of(produced)(_LEVEL, x, y)  #166 (line in Coconut source)


#: bzip :: ApplicativeB b => b f -> b g -> b (f `Product` g)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(bprod)  #161 (line in Coconut source)


bzip = bprod  #170 (line in Coconut source)


def bunzip(x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #173 (line in Coconut source)
    """
    bunzip :: ApplicativeB b => b (f `Product` g) -> (b f, b g)
    """  #176 (line in Coconut source)
    return (bmap(((lambda _coconut_obj: _coconut_obj.left) if TYPE_CHECKING else _coconut.operator.attrgetter("left")), x), bmap(((lambda _coconut_obj: _coconut_obj.right) if TYPE_CHECKING else _coconut.operator.attrgetter("right")), x))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bunzip)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def bzipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #180 (line in Coconut source)
    """
    bzipWith :: ApplicativeB b => (forall a. f a -> g a -> h a) -> b f -> b g -> b h
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of((bmap))(lambda both: func(both.left, both.right), bprod(x, y))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def bzipWith3(  #187 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #188 (line in Coconut source)
    x: T.Any,  #189 (line in Coconut source)
    y: T.Any,  #190 (line in Coconut source)
    z: T.Any  #191 (line in Coconut source)
    ) -> T.Any:  #192 (line in Coconut source)
    """
    bzipWith3 :: ApplicativeB b => (forall a. f a -> g a -> h a -> i a) -> b f -> b g -> b h -> b i
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith)(lambda both, c: func(both.left, both.right, c), bprod(x, y), z)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith3)  #187 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def bzipWith4(  #199 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #200 (line in Coconut source)
    x: T.Any,  #201 (line in Coconut source)
    y: T.Any,  #202 (line in Coconut source)
    z: T.Any,  #203 (line in Coconut source)
    w: T.Any  #204 (line in Coconut source)
    ) -> T.Any:  #205 (line in Coconut source)
    """
    bzipWith4 :: ApplicativeB b => (forall a. f a -> g a -> h a -> i a -> j a) -> b f -> ... -> b j
    """  #208 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith3)(lambda both, c, d: func(both.left, both.right, c, d), bprod(x, y), z, w)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith4)  #199 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def baddDicts(x: T.Any) -> T.Any:  #212 (line in Coconut source)
    """
    baddDicts :: (ConstraintsB b, AllB c b) => b f -> b (Dict c `Product` f)
    -- with the type of each field: Pair(Dict(int), x) for a Wear[F, int]
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(with_types)(_LEVEL, x)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baddDicts)  #212 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def bmapC(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> T.Any:  #220 (line in Coconut source)
    """
    bmapC :: (AllB c b, ConstraintsB b) => (forall a. c a => f a -> g a) -> b f -> b g
    -- func is given a field's type, then what it wears
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of((bmap))(_typed(func), baddDicts(x))  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bmapC)  #220 (line in Coconut source)


@_coconut_tco  #228 (line in Coconut source)
def btraverseC(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> T.Any:  #228 (line in Coconut source)
    """
    btraverseC :: (TraversableB b, ConstraintsB b, AllB c b, Applicative e) => (forall a. c a => f a -> e (g a)) -> b f -> e (b g)
    """  #231 (line in Coconut source)
    return _coconut_tail_call_of((btraverse))(_typed(func), baddDicts(x))  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btraverseC)  #228 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def bforC(x: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #235 (line in Coconut source)
    """
    bforC :: (TraversableB b, ConstraintsB b, AllB c b, Applicative e) => b f -> (forall a. c a => f a -> e (g a)) -> e (b g)
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of(btraverseC)(func, x)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bforC)  #235 (line in Coconut source)


def _typed(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #242 (line in Coconut source)
    return lambda both: func(both.left.typ, both.right)  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typed)  #242 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def bdicts(tp: T.Any) -> T.Any:  #246 (line in Coconut source)
    """
    bdicts :: (ConstraintsB b, ApplicativeB b, AllB c b) => b (Dict c)
    -- the type of each field
    """  #250 (line in Coconut source)
    return _coconut_tail_call_of(made)(_LEVEL, tp, Dict)  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bdicts)  #246 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def bpureC(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #254 (line in Coconut source)
    """
    bpureC :: (AllB c b, ConstraintsB b, ApplicativeB b) => (forall a. c a => f a) -> b f
    -- a record of type tp, whose fields wear what func gives for their types
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(made)(_LEVEL, tp, func)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bpureC)  #254 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def bmempty(tp: T.Any) -> T.Any:  #262 (line in Coconut source)
    """
    bmempty :: (AllBF Monoid f b, ConstraintsB b, ApplicativeB b) => b f
    -- with the functor's own mempty, if the type says which one it is
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(bpure)(  #267 (line in Coconut source)
        tp, _mempty_of(unalias(type_parts(tp)[1][-1])) if type_parts(tp)[1] else mempty)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bmempty)  #262 (line in Coconut source)


if TYPE_CHECKING:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def _mempty_of(func: T.Any) -> T.Any:  #272 (line in Coconut source)

        _coconut_case_item_0 = func  #274 (line in Coconut source)
        if _coconut.bool():  #274 (line in Coconut source)
            return []  #274 (line in Coconut source)
        _coconut_case_item_1 = func  #275 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(type, _coconut.typing.cast(type, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #275 (line in Coconut source)
        if _coconut.bool():  #277 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_1, _coconut_case_instance_0)  #277 (line in Coconut source)
            _coconut_case_func_0 = _coconut_case_item_1  #277 (line in Coconut source)
            if (_coconut.isinstance)(_inspect.getattr_static(_coconut_case_func_0, "__mempty__", None), staticmethod):  #277 (line in Coconut source)
                return method(_coconut_case_func_0, "__mempty__")()  #278 (line in Coconut source)
        return mempty  # (or one that needs a value to go by, as Max's does)  #279 (line in Coconut source)


else:  #272 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    @_coconut_match_params('0 func', {"func": 'T.Any', "return": 'T.Any'})  #272 (line in Coconut source)
    def _mempty_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #272 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #272 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #272 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #272 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #272 (line in Coconut source)
        if not _coconut_match_check_0:  #274 (line in Coconut source)
            if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                if _coconut_match_args[0] == list:  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)

                return []  #274 (line in Coconut source)

        if not _coconut_match_check_0:  #275 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #275 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)):  #275 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #275 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, type):  #275 (line in Coconut source)
                    _coconut_match_set_name_func = _coconut_match_temp_0  #275 (line in Coconut source)
                    if not _coconut_match_kwargs:  #275 (line in Coconut source)
                        _coconut_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_match_check_0:  #275 (line in Coconut source)
                func = _coconut_match_set_name_func  #275 (line in Coconut source)
                if (_coconut.isinstance)(_inspect.getattr_static(func, "__mempty__", None), staticmethod):  #277 (line in Coconut source)

                    return _coconut_tail_call_of(method(func, "__mempty__"))()  #278 (line in Coconut source)
                else:  #277 (line in Coconut source)
                    _coconut_match_check_0 = False  #275 (line in Coconut source)

        if not _coconut_match_check_0:  # (or one that needs a value to go by, as Max's does)  #279 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  # (or one that needs a value to go by, as Max's does)  #279 (line in Coconut source)
            if _coconut_match_args_len == 1:  # (or one that needs a value to go by, as Max's does)  #279 (line in Coconut source)
                if not _coconut_match_kwargs:  # (or one that needs a value to go by, as Max's does)  #279 (line in Coconut source)
                    _coconut_match_check_0 = True  # (or one that needs a value to go by, as Max's does)  #279 (line in Coconut source)
            if _coconut_match_check_0:  # (or one that needs a value to go by, as Max's does)  #279 (line in Coconut source)

                return mempty  # (or one that needs a value to go by, as Max's does)  #279 (line in Coconut source)



        if _coconut_match_check_0 is False:  #272 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _mempty_of', _coconut_match_args, _coconut_match_kwargs)  #272 (line in Coconut source)




@_coconut_tco  #282 (line in Coconut source)
def bfoldMapC(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> T.Any:  #282 (line in Coconut source)
    """
    bfoldMapC :: (TraversableB b, ConstraintsB b, AllB c b, Monoid m) => (forall a. c a => f a -> m) -> b f -> m
    """  #285 (line in Coconut source)
    return _coconut_tail_call_of((bfoldMap))(_typed(func), baddDicts(x))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfoldMapC)  #282 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def bzipWithC(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #289 (line in Coconut source)
    """
    bzipWithC :: (AllB c b, ConstraintsB b, ApplicativeB b) => (forall a. c a => f a -> g a -> h a) -> b f -> b g -> b h
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith)(lambda typed, b: func(typed.left.typ, typed.right, b), baddDicts(x), y)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWithC)  #289 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def bzipWith3C(  #296 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #297 (line in Coconut source)
    x: T.Any,  #298 (line in Coconut source)
    y: T.Any,  #299 (line in Coconut source)
    z: T.Any  #300 (line in Coconut source)
    ) -> T.Any:  #301 (line in Coconut source)
    """
    bzipWith3C :: (AllB c b, ConstraintsB b, ApplicativeB b) => (forall a. c a => f a -> g a -> h a -> i a) -> b f -> b g -> b h -> b i
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith3)(  #305 (line in Coconut source)
        lambda typed, b, c: func(typed.left.typ, typed.right, b, c),  #306 (line in Coconut source)
        baddDicts(x),  #307 (line in Coconut source)
        y,  #308 (line in Coconut source)
        z)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith3C)  #296 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def bzipWith4C(  #313 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any, T.Any], T.Any],  #314 (line in Coconut source)
    x: T.Any,  #315 (line in Coconut source)
    y: T.Any,  #316 (line in Coconut source)
    z: T.Any,  #317 (line in Coconut source)
    w: T.Any  #318 (line in Coconut source)
    ) -> T.Any:  #319 (line in Coconut source)
    """
    bzipWith4C :: (AllB c b, ConstraintsB b, ApplicativeB b) => (forall a. c a => f a -> g a -> h a -> i a -> j a) -> b f -> ... -> b j
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith4)(  #323 (line in Coconut source)
        lambda typed, b, c, d: func(typed.left.typ, typed.right, b, c, d),  #324 (line in Coconut source)
        baddDicts(x),  #325 (line in Coconut source)
        y,  #326 (line in Coconut source)
        z,  #327 (line in Coconut source)
        w)  #328 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith4C)  #313 (line in Coconut source)


@instance(Proxy, Const)  #335 (line in Coconut source)
class _Undressed():  #336 (line in Coconut source)
    def __bmap__(self, func: T.Any) -> T.Any:  #337 (line in Coconut source)
        return self  #337 (line in Coconut source)


    @_coconut_tco  #339 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #339 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #339 (line in Coconut source)


    def __baddDicts__(self) -> T.Any:  #341 (line in Coconut source)
        return self  #341 (line in Coconut source)


    @_coconut_tco  #343 (line in Coconut source)
    def __bprod__(self, other: T.Any) -> T.Any:  #343 (line in Coconut source)
        return _coconut_tail_call_of(mappend)(self, other)  #343 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #343 (line in Coconut source)

@instance(Proxy)  #346 (line in Coconut source)
class _ProxyB():  #347 (line in Coconut source)
    @staticmethod  #348 (line in Coconut source)
    @_coconut_tco  #349 (line in Coconut source)
    def __bpure__(func: T.Any) -> T.Any:  #349 (line in Coconut source)
        return _coconut_tail_call_of(Proxy)()  #349 (line in Coconut source)


    @staticmethod  #351 (line in Coconut source)
    @_coconut_tco  #352 (line in Coconut source)
    def __bdistribute__(xs: T.Any) -> T.Any:  #352 (line in Coconut source)
        return _coconut_tail_call_of(Proxy)()  #352 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #352 (line in Coconut source)

@instance(Const)  #355 (line in Coconut source)
class _ConstB():  #356 (line in Coconut source)
    @staticmethod  #357 (line in Coconut source)
    @_coconut_tco  #358 (line in Coconut source)
    def __bpure__(func: T.Any) -> T.Any:  #358 (line in Coconut source)
        return _coconut_tail_call_of(Const)(mempty)  #358 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #358 (line in Coconut source)

@instance(Pair)  #361 (line in Coconut source)
class _PairB(Pair):  #362 (line in Coconut source)
    @_coconut_tco  #363 (line in Coconut source)
    def __bmap__(self, func: T.Any) -> T.Any:  #363 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(  #363 (line in Coconut source)
            bmap(func, self.left), bmap(func, self.right))  #364 (line in Coconut source)


    @_coconut_tco  #367 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #367 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(Pair, btraverse(func, self.left), btraverse(func, self.right))  #368 (line in Coconut source)


    @_coconut_tco  #370 (line in Coconut source)
    def __baddDicts__(self) -> T.Any:  #370 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(baddDicts(self.left), baddDicts(self.right))  #370 (line in Coconut source)


    @_coconut_tco  #372 (line in Coconut source)
    def __bprod__(self, other: T.Any) -> T.Any:  #372 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(  #372 (line in Coconut source)
            bprod(self.left, other.left), bprod(self.right, other.right))  #373 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #372 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #372 (line in Coconut source)

@instance(InL, InR)  #377 (line in Coconut source)
class _SumB():  #378 (line in Coconut source)
    x: T.Any  #379 (line in Coconut source)

    @_coconut_tco  # type: ignore  #381 (line in Coconut source)
    def __bmap__(self, func: T.Any) -> T.Any:  # type: ignore  #381 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(bmap(func, self.x))  # type: ignore  #381 (line in Coconut source)


    @_coconut_tco  #383 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #383 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(type(self), btraverse(func, self.x))  #384 (line in Coconut source)


    @_coconut_tco  # type: ignore  #386 (line in Coconut source)
    def __baddDicts__(self) -> T.Any:  # type: ignore  #386 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(baddDicts(self.x))  # type: ignore  #386 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #386 (line in Coconut source)

@instance(Compose)  #389 (line in Coconut source)
class _ComposeB(Compose):  #390 (line in Coconut source)
    @_coconut_tco  #391 (line in Coconut source)
    def __bmap__(self, func: T.Any) -> T.Any:  #391 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(  #391 (line in Coconut source)
            fmap(_coconut_partial(bmap, func), self.getCompose))  #392 (line in Coconut source)


    @_coconut_tco  #395 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #395 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Compose, traverse(_coconut_partial(btraverse, func), self.getCompose))  #396 (line in Coconut source)


    @_coconut_tco  #398 (line in Coconut source)
    def __baddDicts__(self) -> T.Any:  #398 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(fmap(baddDicts, self.getCompose))  #398 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #398 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #398 (line in Coconut source)

__all__ = [  #401 (line in Coconut source)
    "Wear",  #402 (line in Coconut source)
    "bmap",  #403 (line in Coconut source)
    "btraverse",  #404 (line in Coconut source)
    "bfor",  #405 (line in Coconut source)
    "btraverse_",  #406 (line in Coconut source)
    "bfor_",  #407 (line in Coconut source)
    "bfoldMap",  #408 (line in Coconut source)
    "bsequence",  #409 (line in Coconut source)
    "bsequence_",  #410 (line in Coconut source)
    "bdistribute",  #411 (line in Coconut source)
    "bdistribute_",  #412 (line in Coconut source)
    "bcotraverse",  #413 (line in Coconut source)
    "bdecompose",  #414 (line in Coconut source)
    "brecompose",  #415 (line in Coconut source)
    "bpure",  #416 (line in Coconut source)
    "bprod",  #417 (line in Coconut source)
    "bzip",  #418 (line in Coconut source)
    "bunzip",  #419 (line in Coconut source)
    "bzipWith",  #420 (line in Coconut source)
    "bzipWith3",  #421 (line in Coconut source)
    "bzipWith4",  #422 (line in Coconut source)
    "baddDicts",  #423 (line in Coconut source)
    "bmapC",  #424 (line in Coconut source)
    "btraverseC",  #425 (line in Coconut source)
    "bforC",  #426 (line in Coconut source)
    "bdicts",  #427 (line in Coconut source)
    "bpureC",  #428 (line in Coconut source)
    "bmempty",  #429 (line in Coconut source)
    "bfoldMapC",  #430 (line in Coconut source)
    "bzipWithC",  #431 (line in Coconut source)
    "bzipWith3C",  #432 (line in Coconut source)
    "bzipWith4C"]  #433 (line in Coconut source)
