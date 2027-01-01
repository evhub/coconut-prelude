#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8212e16a

# Compiled with Coconut version 3.4.0-post_dev137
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
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #31 (line in Coconut source)

from prelude.base.classes import fmap  #33 (line in Coconut source)
from prelude.base.classes import asTypeOf  #33 (line in Coconut source)
from prelude.base.classes import liftA2  #33 (line in Coconut source)
from prelude.base.classes import mappend  #33 (line in Coconut source)
from prelude.base.classes import mempty  #33 (line in Coconut source)
from prelude.base.classes import pure  #33 (line in Coconut source)
from prelude.base.foldable import traverse  #34 (line in Coconut source)
from prelude.base.instances import instance  #35 (line in Coconut source)
from prelude.base.wearing import Dict  #36 (line in Coconut source)
from prelude.base.wearing import Level  #36 (line in Coconut source)
from prelude.base.wearing import Wear  #36 (line in Coconut source)
from prelude.base.wearing import distributed  #36 (line in Coconut source)
from prelude.base.wearing import made  #36 (line in Coconut source)
from prelude.base.wearing import mapped  #36 (line in Coconut source)
from prelude.base.wearing import produced  #36 (line in Coconut source)
from prelude.base.wearing import traversed  #36 (line in Coconut source)
from prelude.base.wearing import with_types  #36 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #47 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #48 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #49 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #49 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #50 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #51 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #51 (line in Coconut source)
from prelude.Data.Proxy import Proxy  #52 (line in Coconut source)

_LEVEL = Level(1, "b")  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def bmap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #57 (line in Coconut source)
    """
    bmap :: FunctorB b => (forall a. f a -> g a) -> b f -> b g
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_LEVEL, func, x)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bmap)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def btraverse(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #64 (line in Coconut source)
    """
    btraverse :: (TraversableB b, Applicative e) => (forall a. f a -> e (g a)) -> b f -> e (b g)
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(traversed)(_LEVEL, func, x)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btraverse)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def bfor(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #71 (line in Coconut source)
    """
    bfor :: (TraversableB b, Applicative e) => b f -> (forall a. f a -> e (g a)) -> e (b g)
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(btraverse)(func, x)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfor)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def btraverse_(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #78 (line in Coconut source)
    """
    btraverse_ :: (TraversableB b, Applicative e) => (forall a. f a -> e c) -> b f -> e ()
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), btraverse(func, x))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btraverse_)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def bfor_(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #85 (line in Coconut source)
    """
    bfor_ :: (TraversableB b, Applicative e) => b f -> (forall a. f a -> e c) -> e ()
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(btraverse_)(func, x)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfor_)  #85 (line in Coconut source)


def bfoldMap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #92 (line in Coconut source)
    """
    bfoldMap :: (TraversableB b, Monoid m) => (forall a. f a -> m) -> b f -> m
    """  #95 (line in Coconut source)
    _coconut_where_total_0 = (asTypeOf)(btraverse(_coconut_base_compose(func, (Const, 0, False)), x), Const(mempty))  #97 (line in Coconut source)


    return _coconut_where_total_0.getConst  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfoldMap)  #92 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def bsequence(x: T.Any) -> T.Any:  #100 (line in Coconut source)
    """
    bsequence :: (Applicative e, TraversableB b) => b (Compose e f) -> e (b f)
    """  #103 (line in Coconut source)
    return _coconut_tail_call_of(btraverse)(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), x)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bsequence)  #100 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def bsequence_(x: T.Any) -> T.Any:  #107 (line in Coconut source)
    """
    bsequence' :: (Applicative e, TraversableB b) => b e -> e (b Identity)
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(btraverse)(_coconut_partial(fmap, Identity), x)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bsequence_)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def bdistribute(tp: T.Any, xs: T.Any) -> T.Any:  #114 (line in Coconut source)
    """
    bdistribute :: (DistributiveB b, Functor f) => f (b g) -> b (Compose f g)
    -- of records of type tp
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(distributed)(_LEVEL, tp, xs)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bdistribute)  #114 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def bdistribute_(tp: T.Any, xs: T.Any) -> T.Any:  #122 (line in Coconut source)
    """
    bdistribute' :: (DistributiveB b, Functor f) => f (b Identity) -> b f
    """  #125 (line in Coconut source)
    return _coconut_tail_call_of(bcotraverse)(tp, _coconut_partial(fmap, runIdentity), xs)  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bdistribute_)  #122 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def bcotraverse(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #129 (line in Coconut source)
    """
    bcotraverse :: (DistributiveB b, Functor f) => (forall a. f (g a) -> f a) -> f (b g) -> b f
    """  #132 (line in Coconut source)
    return _coconut_tail_call_of((bmap))(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (func, 0, False)), bdistribute(tp, xs))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bcotraverse)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def bdecompose(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #136 (line in Coconut source)
    """
    bdecompose :: DistributiveB b => (a -> b Identity) -> b ((->) a)
    -- a function that makes a record as a record of functions
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(bdistribute_)(tp, func)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bdecompose)  #136 (line in Coconut source)


def brecompose(funcs: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #144 (line in Coconut source)
    """
    brecompose :: FunctorB b => b ((->) a) -> a -> b Identity
    """  #147 (line in Coconut source)
    return lambda x: bmap(lambda func: Identity(func(x)), funcs)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(brecompose)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def bpure(tp: T.Any, x: T.Any) -> T.Any:  #151 (line in Coconut source)
    """
    bpure :: ApplicativeB b => (forall a. f a) -> b f
    -- a record of type tp, each of whose fields wears the same: bpure(Person, nothing)
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(made)(_LEVEL, tp, const(x))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bpure)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def bprod(x: T.Any, y: T.Any) -> T.Any:  #159 (line in Coconut source)
    """
    bprod :: ApplicativeB b => b f -> b g -> b (f `Product` g)
    -- fields that don't wear anything are mappended
    """  #163 (line in Coconut source)
    return _coconut_tail_call_of(produced)(_LEVEL, x, y)  #164 (line in Coconut source)


#: bzip :: ApplicativeB b => b f -> b g -> b (f `Product` g)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(bprod)  #159 (line in Coconut source)


bzip = bprod  #168 (line in Coconut source)


def bunzip(x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #171 (line in Coconut source)
    """
    bunzip :: ApplicativeB b => b (f `Product` g) -> (b f, b g)
    """  #174 (line in Coconut source)
    return (bmap(((lambda _coconut_obj: _coconut_obj.left) if TYPE_CHECKING else _coconut.operator.attrgetter("left")), x), bmap(((lambda _coconut_obj: _coconut_obj.right) if TYPE_CHECKING else _coconut.operator.attrgetter("right")), x))  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bunzip)  #171 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def bzipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    bzipWith :: ApplicativeB b => (forall a. f a -> g a -> h a) -> b f -> b g -> b h
    """  #181 (line in Coconut source)
    return _coconut_tail_call_of((bmap))(lambda both: func(both.left, both.right), bprod(x, y))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith)  #178 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def bzipWith3(  #185 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #186 (line in Coconut source)
    x: T.Any,  #187 (line in Coconut source)
    y: T.Any,  #188 (line in Coconut source)
    z: T.Any  #189 (line in Coconut source)
    ) -> T.Any:  #190 (line in Coconut source)
    """
    bzipWith3 :: ApplicativeB b => (forall a. f a -> g a -> h a -> i a) -> b f -> b g -> b h -> b i
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith)(lambda both, c: func(both.left, both.right, c), bprod(x, y), z)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith3)  #185 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def bzipWith4(  #197 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #198 (line in Coconut source)
    x: T.Any,  #199 (line in Coconut source)
    y: T.Any,  #200 (line in Coconut source)
    z: T.Any,  #201 (line in Coconut source)
    w: T.Any  #202 (line in Coconut source)
    ) -> T.Any:  #203 (line in Coconut source)
    """
    bzipWith4 :: ApplicativeB b => (forall a. f a -> g a -> h a -> i a -> j a) -> b f -> ... -> b j
    """  #206 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith3)(lambda both, c, d: func(both.left, both.right, c, d), bprod(x, y), z, w)  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith4)  #197 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def baddDicts(x: T.Any) -> T.Any:  #210 (line in Coconut source)
    """
    baddDicts :: (ConstraintsB b, AllB c b) => b f -> b (Dict c `Product` f)
    -- with the type of each field: Pair(Dict(int), x) for a Wear[F, int]
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(with_types)(_LEVEL, x)  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(baddDicts)  #210 (line in Coconut source)


@_coconut_tco  #218 (line in Coconut source)
def bmapC(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> T.Any:  #218 (line in Coconut source)
    """
    bmapC :: (AllB c b, ConstraintsB b) => (forall a. c a => f a -> g a) -> b f -> b g
    -- func is given a field's type, then what it wears
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of((bmap))(_typed(func), baddDicts(x))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bmapC)  #218 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def btraverseC(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> T.Any:  #226 (line in Coconut source)
    """
    btraverseC :: (TraversableB b, ConstraintsB b, AllB c b, Applicative e) => (forall a. c a => f a -> e (g a)) -> b f -> e (b g)
    """  #229 (line in Coconut source)
    return _coconut_tail_call_of((btraverse))(_typed(func), baddDicts(x))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(btraverseC)  #226 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def bforC(x: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #233 (line in Coconut source)
    """
    bforC :: (TraversableB b, ConstraintsB b, AllB c b, Applicative e) => b f -> (forall a. c a => f a -> e (g a)) -> e (b g)
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(btraverseC)(func, x)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bforC)  #233 (line in Coconut source)


def _typed(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #240 (line in Coconut source)
    return lambda both: func(both.left.typ, both.right)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typed)  #240 (line in Coconut source)


@_coconut_tco  #244 (line in Coconut source)
def bdicts(tp: T.Any) -> T.Any:  #244 (line in Coconut source)
    """
    bdicts :: (ConstraintsB b, ApplicativeB b, AllB c b) => b (Dict c)
    -- the type of each field
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(made)(_LEVEL, tp, Dict)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bdicts)  #244 (line in Coconut source)


@_coconut_tco  #252 (line in Coconut source)
def bpureC(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #252 (line in Coconut source)
    """
    bpureC :: (AllB c b, ConstraintsB b, ApplicativeB b) => (forall a. c a => f a) -> b f
    -- a record of type tp, whose fields wear what func gives for their types
    """  #256 (line in Coconut source)
    return _coconut_tail_call_of(made)(_LEVEL, tp, func)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bpureC)  #252 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def bmempty(tp: T.Any) -> T.Any:  #260 (line in Coconut source)
    """
    bmempty :: (AllBF Monoid f b, ConstraintsB b, ApplicativeB b) => b f
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(bpure)(tp, mempty)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bmempty)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def bfoldMapC(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> T.Any:  #267 (line in Coconut source)
    """
    bfoldMapC :: (TraversableB b, ConstraintsB b, AllB c b, Monoid m) => (forall a. c a => f a -> m) -> b f -> m
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of((bfoldMap))(_typed(func), baddDicts(x))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bfoldMapC)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def bzipWithC(func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #274 (line in Coconut source)
    """
    bzipWithC :: (AllB c b, ConstraintsB b, ApplicativeB b) => (forall a. c a => f a -> g a -> h a) -> b f -> b g -> b h
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith)(lambda typed, b: func(typed.left.typ, typed.right, b), baddDicts(x), y)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWithC)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def bzipWith3C(  #281 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #282 (line in Coconut source)
    x: T.Any,  #283 (line in Coconut source)
    y: T.Any,  #284 (line in Coconut source)
    z: T.Any  #285 (line in Coconut source)
    ) -> T.Any:  #286 (line in Coconut source)
    """
    bzipWith3C :: (AllB c b, ConstraintsB b, ApplicativeB b) => (forall a. c a => f a -> g a -> h a -> i a) -> b f -> b g -> b h -> b i
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith3)(  #290 (line in Coconut source)
        lambda typed, b, c: func(typed.left.typ, typed.right, b, c),  #291 (line in Coconut source)
        baddDicts(x),  #292 (line in Coconut source)
        y,  #293 (line in Coconut source)
        z)  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith3C)  #281 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def bzipWith4C(  #298 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any, T.Any], T.Any],  #299 (line in Coconut source)
    x: T.Any,  #300 (line in Coconut source)
    y: T.Any,  #301 (line in Coconut source)
    z: T.Any,  #302 (line in Coconut source)
    w: T.Any  #303 (line in Coconut source)
    ) -> T.Any:  #304 (line in Coconut source)
    """
    bzipWith4C :: (AllB c b, ConstraintsB b, ApplicativeB b) => (forall a. c a => f a -> g a -> h a -> i a -> j a) -> b f -> ... -> b j
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(bzipWith4)(  #308 (line in Coconut source)
        lambda typed, b, c, d: func(typed.left.typ, typed.right, b, c, d),  #309 (line in Coconut source)
        baddDicts(x),  #310 (line in Coconut source)
        y,  #311 (line in Coconut source)
        z,  #312 (line in Coconut source)
        w)  #313 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bzipWith4C)  #298 (line in Coconut source)


@instance(Proxy, Const)  #320 (line in Coconut source)
class _Undressed():  #321 (line in Coconut source)
    def __bmap__(self, func: T.Any) -> T.Any:  #322 (line in Coconut source)
        return self  #322 (line in Coconut source)


    @_coconut_tco  #324 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #324 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #324 (line in Coconut source)


    def __baddDicts__(self) -> T.Any:  #326 (line in Coconut source)
        return self  #326 (line in Coconut source)


    @_coconut_tco  #328 (line in Coconut source)
    def __bprod__(self, other: T.Any) -> T.Any:  #328 (line in Coconut source)
        return _coconut_tail_call_of(mappend)(self, other)  #328 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #328 (line in Coconut source)

@instance(Proxy)  #331 (line in Coconut source)
class _ProxyB():  #332 (line in Coconut source)
    @staticmethod  #333 (line in Coconut source)
    @_coconut_tco  #334 (line in Coconut source)
    def __bpure__(func: T.Any) -> T.Any:  #334 (line in Coconut source)
        return _coconut_tail_call_of(Proxy)()  #334 (line in Coconut source)


    @staticmethod  #336 (line in Coconut source)
    @_coconut_tco  #337 (line in Coconut source)
    def __bdistribute__(xs: T.Any) -> T.Any:  #337 (line in Coconut source)
        return _coconut_tail_call_of(Proxy)()  #337 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #337 (line in Coconut source)

@instance(Const)  #340 (line in Coconut source)
class _ConstB():  #341 (line in Coconut source)
    @staticmethod  #342 (line in Coconut source)
    @_coconut_tco  #343 (line in Coconut source)
    def __bpure__(func: T.Any) -> T.Any:  #343 (line in Coconut source)
        return _coconut_tail_call_of(Const)(mempty)  #343 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #343 (line in Coconut source)

@instance(Pair)  #346 (line in Coconut source)
class _PairB(Pair):  #347 (line in Coconut source)
    @_coconut_tco  #348 (line in Coconut source)
    def __bmap__(self, func: T.Any) -> T.Any:  #348 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(  #348 (line in Coconut source)
            bmap(func, self.left), bmap(func, self.right))  #349 (line in Coconut source)


    @_coconut_tco  #352 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #352 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(Pair, btraverse(func, self.left), btraverse(func, self.right))  #353 (line in Coconut source)


    @_coconut_tco  #355 (line in Coconut source)
    def __baddDicts__(self) -> T.Any:  #355 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(baddDicts(self.left), baddDicts(self.right))  #355 (line in Coconut source)


    @_coconut_tco  #357 (line in Coconut source)
    def __bprod__(self, other: T.Any) -> T.Any:  #357 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(  #357 (line in Coconut source)
            bprod(self.left, other.left), bprod(self.right, other.right))  #358 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #357 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #357 (line in Coconut source)

@instance(InL, InR)  #362 (line in Coconut source)
class _SumB():  #363 (line in Coconut source)
    x: T.Any  #364 (line in Coconut source)

    @_coconut_tco  # type: ignore  #366 (line in Coconut source)
    def __bmap__(self, func: T.Any) -> T.Any:  # type: ignore  #366 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(bmap(func, self.x))  # type: ignore  #366 (line in Coconut source)


    @_coconut_tco  #368 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #368 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(type(self), btraverse(func, self.x))  #369 (line in Coconut source)


    @_coconut_tco  # type: ignore  #371 (line in Coconut source)
    def __baddDicts__(self) -> T.Any:  # type: ignore  #371 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(baddDicts(self.x))  # type: ignore  #371 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # type: ignore  #371 (line in Coconut source)

@instance(Compose)  #374 (line in Coconut source)
class _ComposeB(Compose):  #375 (line in Coconut source)
    @_coconut_tco  #376 (line in Coconut source)
    def __bmap__(self, func: T.Any) -> T.Any:  #376 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(  #376 (line in Coconut source)
            fmap(_coconut_partial(bmap, func), self.getCompose))  #377 (line in Coconut source)


    @_coconut_tco  #380 (line in Coconut source)
    def __btraverse__(self, func: T.Any) -> T.Any:  #380 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Compose, traverse(_coconut_partial(btraverse, func), self.getCompose))  #381 (line in Coconut source)


    @_coconut_tco  #383 (line in Coconut source)
    def __baddDicts__(self) -> T.Any:  #383 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(fmap(baddDicts, self.getCompose))  #383 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #383 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #383 (line in Coconut source)

__all__ = [  #386 (line in Coconut source)
    "Wear",  #387 (line in Coconut source)
    "bmap",  #388 (line in Coconut source)
    "btraverse",  #389 (line in Coconut source)
    "bfor",  #390 (line in Coconut source)
    "btraverse_",  #391 (line in Coconut source)
    "bfor_",  #392 (line in Coconut source)
    "bfoldMap",  #393 (line in Coconut source)
    "bsequence",  #394 (line in Coconut source)
    "bsequence_",  #395 (line in Coconut source)
    "bdistribute",  #396 (line in Coconut source)
    "bdistribute_",  #397 (line in Coconut source)
    "bcotraverse",  #398 (line in Coconut source)
    "bdecompose",  #399 (line in Coconut source)
    "brecompose",  #400 (line in Coconut source)
    "bpure",  #401 (line in Coconut source)
    "bprod",  #402 (line in Coconut source)
    "bzip",  #403 (line in Coconut source)
    "bunzip",  #404 (line in Coconut source)
    "bzipWith",  #405 (line in Coconut source)
    "bzipWith3",  #406 (line in Coconut source)
    "bzipWith4",  #407 (line in Coconut source)
    "baddDicts",  #408 (line in Coconut source)
    "bmapC",  #409 (line in Coconut source)
    "btraverseC",  #410 (line in Coconut source)
    "bforC",  #411 (line in Coconut source)
    "bdicts",  #412 (line in Coconut source)
    "bpureC",  #413 (line in Coconut source)
    "bmempty",  #414 (line in Coconut source)
    "bfoldMapC",  #415 (line in Coconut source)
    "bzipWithC",  #416 (line in Coconut source)
    "bzipWith3C",  #417 (line in Coconut source)
    "bzipWith4C"]  #418 (line in Coconut source)
