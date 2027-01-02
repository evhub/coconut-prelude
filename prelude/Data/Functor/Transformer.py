#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4706209

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Data/Functor/Transformer.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Data.Functor.Transformer (the barbies package): Data.Functor.Barbie's
functions, for the parameter before the last. That's the functor inside a
monad transformer (tmap is Control.Monad.Morph's hoist), or the first of a
record's two:

    data Offer[F, G](price: Wear[F, float], notes: Wear[G, str])

    tmap(f, offer)    # changes what the price wears
    bmap(f, offer)    # changes what the notes wear

A type's own methods for these are called __tmap__, __ttraverse__, …
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.classes import fmap  #17 (line in Coconut source)
from prelude.base.classes import alt  #17 (line in Coconut source)
from prelude.base.classes import asTypeOf  #17 (line in Coconut source)
from prelude.base.classes import bind  #17 (line in Coconut source)
from prelude.base.classes import empty  #17 (line in Coconut source)
from prelude.base.classes import liftA2  #17 (line in Coconut source)
from prelude.base.classes import mempty  #17 (line in Coconut source)
from prelude.base.classes import pure  #17 (line in Coconut source)
from prelude.base.foldable import traverse  #18 (line in Coconut source)
from prelude.base.instances import defines  #19 (line in Coconut source)
from prelude.base.instances import instance  #19 (line in Coconut source)
from prelude.base.instances import method  #19 (line in Coconut source)
from prelude.base.instances import noInstance  #19 (line in Coconut source)
from prelude.base.wearing import Level  #20 (line in Coconut source)
from prelude.base.wearing import distributed  #20 (line in Coconut source)
from prelude.base.wearing import made  #20 (line in Coconut source)
from prelude.base.wearing import mapped  #20 (line in Coconut source)
from prelude.base.wearing import produced  #20 (line in Coconut source)
from prelude.base.wearing import traversed  #20 (line in Coconut source)
from prelude.base.wearing import with_types  #20 (line in Coconut source)
from prelude.Data.Distributive import distribute  #29 (line in Coconut source)
from prelude.Data.Functor.Compose import Compose  #30 (line in Coconut source)
from prelude.Data.Functor.Const import Const  #31 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #32 (line in Coconut source)
from prelude.Data.Functor.Identity import runIdentity  #32 (line in Coconut source)
from prelude.Data.Functor.Product import Pair  #33 (line in Coconut source)
from prelude.Data.Functor.Sum import InL  #34 (line in Coconut source)
from prelude.Data.Functor.Sum import InR  #34 (line in Coconut source)
from prelude.Data.Functor.Sum import Sum  #34 (line in Coconut source)
from prelude.Data.Functor.Reverse import Reverse  #35 (line in Coconut source)
from prelude.Control.Applicative.Backwards import Backwards  #36 (line in Coconut source)
from prelude.Control.Applicative.Lift import Lift  #37 (line in Coconut source)
from prelude.Control.Applicative.Lift import Other  #37 (line in Coconut source)
from prelude.Control.Applicative.Lift import Pure  #37 (line in Coconut source)
from prelude.Control.Monad.Morph import hoist  # NOQA (its instances)  #38 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import AccumT  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import mapAccumT  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Accum import runAccumT  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #40 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #40 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import IdentityT  #41 (line in Coconut source)
from prelude.Control.Monad.Trans.Identity import runIdentityT  #41 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import MaybeT  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Maybe import runMaybeT  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import runRWST  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #44 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #45 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #45 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import WriterT  #46 (line in Coconut source)
from prelude.Control.Monad.Trans.Writer import runWriterT  #46 (line in Coconut source)

_LEVEL = Level(2, "t")  #48 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def tmap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #51 (line in Coconut source)
    """
    tmap :: FunctorT b => (forall a. f a -> g a) -> b f x -> b g x
    """  #54 (line in Coconut source)
    if (defines)(x, "__hoist__") and not (defines)(x, "__tmap__"):  #57 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__hoist__"))(func)  #56 (line in Coconut source)
    return _coconut_tail_call_of(mapped)(_LEVEL, func, x)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tmap)  #51 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def ttraverse(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #62 (line in Coconut source)
    """
    ttraverse :: (TraversableT b, Applicative e) => (forall a. f a -> e (g a)) -> b f x -> e (b g x)
    """  #65 (line in Coconut source)
    return _coconut_tail_call_of(traversed)(_LEVEL, func, x)  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ttraverse)  #62 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def tfor(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #69 (line in Coconut source)
    """
    tfor :: (TraversableT b, Applicative e) => b f x -> (forall a. f a -> e (g a)) -> e (b g x)
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(ttraverse)(func, x)  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tfor)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def ttraverse_(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #76 (line in Coconut source)
    """
    ttraverse_ :: (TraversableT b, Applicative e) => (forall a. f a -> e c) -> b f x -> e ()
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(const(()), ttraverse(func, x))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ttraverse_)  #76 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def tfor_(x: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #83 (line in Coconut source)
    """
    tfor_ :: (TraversableT b, Applicative e) => b f x -> (forall a. f a -> e c) -> e ()
    """  #86 (line in Coconut source)
    return _coconut_tail_call_of(ttraverse_)(func, x)  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tfor_)  #83 (line in Coconut source)


def tfoldMap(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #90 (line in Coconut source)
    """
    tfoldMap :: (TraversableT b, Monoid m) => (forall a. f a -> m) -> b f x -> m
    """  #93 (line in Coconut source)
    _coconut_where_total_0 = (asTypeOf)(ttraverse(_coconut_base_compose(func, (Const, 0, False)), x), Const(mempty))  #95 (line in Coconut source)


    return _coconut_where_total_0.getConst  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(tfoldMap)  #90 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def tsequence(x: T.Any) -> T.Any:  #98 (line in Coconut source)
    """
    tsequence :: (Applicative e, TraversableT b) => b (Compose e f) x -> e (b f x)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(ttraverse)(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), x)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsequence)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def tsequence_(x: T.Any) -> T.Any:  #105 (line in Coconut source)
    """
    tsequence' :: (Applicative e, TraversableT b) => b e x -> e (b Identity x)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(ttraverse)(_coconut_partial(fmap, Identity), x)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tsequence_)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def tdistribute(tp: T.Any, xs: T.Any) -> T.Any:  #112 (line in Coconut source)
    """
    tdistribute :: (DistributiveT b, Functor f) => f (b g x) -> b (Compose f g) x
    -- of records of type tp
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(distributed)(_LEVEL, tp, xs)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdistribute)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def tdistribute_(tp: T.Any, xs: T.Any) -> T.Any:  #120 (line in Coconut source)
    """
    tdistribute' :: (DistributiveT b, Functor f) => f (b Identity x) -> b f x
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(tcotraverse)(tp, _coconut_partial(fmap, runIdentity), xs)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdistribute_)  #120 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def tcotraverse(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #127 (line in Coconut source)
    """
    tcotraverse :: (DistributiveT b, Functor f) => (forall a. f (g a) -> f a) -> f (b g x) -> b f x
    """  #130 (line in Coconut source)
    return _coconut_tail_call_of((tmap))(_coconut_base_compose(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), (func, 0, False)), tdistribute(tp, xs))  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tcotraverse)  #127 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def tdecompose(tp: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #134 (line in Coconut source)
    """
    tdecompose :: DistributiveT b => (a -> b Identity x) -> b ((->) a) x
    -- a function that makes a record as a record of functions
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(tdistribute_)(tp, func)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tdecompose)  #134 (line in Coconut source)


def trecompose(funcs: T.Any) -> _coconut.typing.Callable[[T.Any], T.Any]:  #142 (line in Coconut source)
    """
    trecompose :: FunctorT b => b ((->) a) x -> a -> b Identity x
    """  #145 (line in Coconut source)
    return lambda x: tmap(lambda func: Identity(func(x)), funcs)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(trecompose)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def tpure(tp: T.Any, x: T.Any) -> T.Any:  #149 (line in Coconut source)
    """
    tpure :: ApplicativeT b => (forall a. f a) -> b f x
    -- a record of type tp, each of whose fields wears the same: tpure(Person, nothing)
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(made)(_LEVEL, tp, const(x))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tpure)  #149 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def tprod(x: T.Any, y: T.Any) -> T.Any:  #157 (line in Coconut source)
    """
    tprod :: ApplicativeT b => b f x -> b g x -> b (f `Product` g) x
    -- fields that don't wear anything are mappended
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(produced)(_LEVEL, x, y)  #162 (line in Coconut source)


#: tzip :: ApplicativeT b => b f x -> b g x -> b (f `Product` g) x
if not TYPE_CHECKING: _coconut_lazy_annotate_def(tprod)  #157 (line in Coconut source)


tzip = tprod  #166 (line in Coconut source)


def tunzip(x: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #169 (line in Coconut source)
    """
    tunzip :: ApplicativeT b => b (f `Product` g) x -> (b f x, b g x)
    """  #172 (line in Coconut source)
    return (tmap(((lambda _coconut_obj: _coconut_obj.left) if TYPE_CHECKING else _coconut.operator.attrgetter("left")), x), tmap(((lambda _coconut_obj: _coconut_obj.right) if TYPE_CHECKING else _coconut.operator.attrgetter("right")), x))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tunzip)  #169 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def tzipWith(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any, y: T.Any) -> T.Any:  #176 (line in Coconut source)
    """
    tzipWith :: ApplicativeT b => (forall a. f a -> g a -> h a) -> b f x -> b g x -> b h x
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of((tmap))(lambda both: func(both.left, both.right), tprod(x, y))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tzipWith)  #176 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def tzipWith3(  #183 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #184 (line in Coconut source)
    x: T.Any,  #185 (line in Coconut source)
    y: T.Any,  #186 (line in Coconut source)
    z: T.Any  #187 (line in Coconut source)
    ) -> T.Any:  #188 (line in Coconut source)
    """
    tzipWith3 :: ApplicativeT b => (forall a. f a -> g a -> h a -> i a) -> b f x -> b g x -> b h x -> b i x
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(tzipWith)(lambda both, c: func(both.left, both.right, c), tprod(x, y), z)  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tzipWith3)  #183 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def tzipWith4(  #195 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #196 (line in Coconut source)
    x: T.Any,  #197 (line in Coconut source)
    y: T.Any,  #198 (line in Coconut source)
    z: T.Any,  #199 (line in Coconut source)
    w: T.Any  #200 (line in Coconut source)
    ) -> T.Any:  #201 (line in Coconut source)
    """
    tzipWith4 :: ApplicativeT b => (forall a. f a -> g a -> h a -> i a -> j a) -> b f x -> ... -> b j x
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(tzipWith3)(lambda both, c, d: func(both.left, both.right, c, d), tprod(x, y), z, w)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tzipWith4)  #195 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def taddDicts(x: T.Any) -> T.Any:  #208 (line in Coconut source)
    """
    taddDicts :: (ConstraintsT b, AllT c b) => b f x -> b (Dict c `Product` f) x
    -- with the type of each field: Pair(Dict(int), x) for a Wear[F, int]
    """  #212 (line in Coconut source)
    return _coconut_tail_call_of(with_types)(_LEVEL, x)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(taddDicts)  #208 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def tmapC(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> T.Any:  #216 (line in Coconut source)
    """
    tmapC :: (AllT c b, ConstraintsT b) => (forall a. c a => f a -> g a) -> b f x -> b g x
    -- func is given a field's type, then what it wears
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of((tmap))(_typed(func), taddDicts(x))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tmapC)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def ttraverseC(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], x: T.Any) -> T.Any:  #224 (line in Coconut source)
    """
    ttraverseC :: (TraversableT b, ConstraintsT b, AllT c b, Applicative e) => (forall a. c a => f a -> e (g a)) -> b f x -> e (b g x)
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of((ttraverse))(_typed(func), taddDicts(x))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ttraverseC)  #224 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def tforC(x: T.Any, func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> T.Any:  #231 (line in Coconut source)
    """
    tforC :: (TraversableT b, ConstraintsT b, AllT c b, Applicative e) => b f x -> (forall a. c a => f a -> e (g a)) -> e (b g x)
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(ttraverseC)(func, x)  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tforC)  #231 (line in Coconut source)


def _typed(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any]) -> _coconut.typing.Callable[[T.Any], T.Any]:  #238 (line in Coconut source)
    return lambda both: func(both.left.typ, both.right)  #239 (line in Coconut source)


# MonadT:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_typed)  #238 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def tlift(tp: T.Any, x: T.Any) -> T.Any:  #245 (line in Coconut source)
    """
    tlift :: MonadT t => f a -> t f a
    -- into the transformer tp: tlift(ReaderT, m)
    """  #249 (line in Coconut source)
    if (defines)(tp, "__tlift__"):  #250 (line in Coconut source)
        return _coconut_tail_call_of(method(tp, "__tlift__"))(x)  #250 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("MonadT", tp)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tlift)  #245 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def tjoin(x: T.Any) -> T.Any:  #253 (line in Coconut source)
    """
    tjoin :: MonadT t => t (t f) a -> t f a
    """  #256 (line in Coconut source)
    if (defines)(x, "__tjoin__"):  #257 (line in Coconut source)
        return _coconut_tail_call_of(method(x, "__tjoin__"))()  #257 (line in Coconut source)
    return _coconut_tail_call_of(noInstance)("MonadT", x)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tjoin)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def tembed(func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #260 (line in Coconut source)
    """
    tembed :: MonadT t => (forall x. f x -> t g x) -> t f a -> t g a
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(tjoin)(tmap(func, x))  #264 (line in Coconut source)


# Instances:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tembed)  #260 (line in Coconut source)


@instance(Compose)  #270 (line in Coconut source)
class _ComposeT(Compose):  #271 (line in Coconut source)
    @_coconut_tco  #272 (line in Coconut source)
    def __tmap__(self, func: T.Any) -> T.Any:  #272 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(fmap(func, self.getCompose))  #272 (line in Coconut source)


    @_coconut_tco  #274 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #274 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Compose, traverse(func, self.getCompose))  #275 (line in Coconut source)


    @staticmethod  #277 (line in Coconut source)
    @_coconut_tco  #278 (line in Coconut source)
    def __tpure__(func: T.Any) -> T.Any:  #278 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(pure(func(T.Any)))  #278 (line in Coconut source)


    @_coconut_tco  #280 (line in Coconut source)
    def __tprod__(self, other: T.Any) -> T.Any:  #280 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(  #280 (line in Coconut source)
            liftA2(Pair, self.getCompose, other.getCompose))  #281 (line in Coconut source)


    @staticmethod  #284 (line in Coconut source)
    @_coconut_tco  #285 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #285 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(  #286 (line in Coconut source)
            (fmap)(Compose, distribute(fmap(((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose")), xs))))  #287 (line in Coconut source)


    @staticmethod  #290 (line in Coconut source)
    @_coconut_tco  #291 (line in Coconut source)
    def __tlift__(x: T.Any) -> T.Any:  #291 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(pure(x))  #291 (line in Coconut source)


    @_coconut_tco  #293 (line in Coconut source)
    def __tjoin__(self) -> T.Any:  #293 (line in Coconut source)
        return _coconut_tail_call_of(Compose)(bind(self.getCompose, ((lambda _coconut_obj: _coconut_obj.getCompose) if TYPE_CHECKING else _coconut.operator.attrgetter("getCompose"))))  #293 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #293 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #293 (line in Coconut source)

@instance(Pair)  #296 (line in Coconut source)
class _PairT(Pair):  #297 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    def __tmap__(self, func: T.Any) -> T.Any:  #298 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(self.left, func(self.right))  #298 (line in Coconut source)


    @_coconut_tco  #300 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #300 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(_coconut_partial(Pair, self.left), func(self.right))  #301 (line in Coconut source)


    @staticmethod  #303 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def __tpure__(func: T.Any) -> T.Any:  #304 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(empty, func(T.Any))  #304 (line in Coconut source)


    @_coconut_tco  #306 (line in Coconut source)
    def __tprod__(self, other: T.Any) -> T.Any:  #306 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(  #306 (line in Coconut source)
            alt(self.left, other.left), Pair(self.right, other.right))  #307 (line in Coconut source)


    @staticmethod  #310 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def __tlift__(x: T.Any) -> T.Any:  #311 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(empty, x)  #311 (line in Coconut source)


    @_coconut_tco  #313 (line in Coconut source)
    def __tjoin__(self) -> T.Any:  #313 (line in Coconut source)
        return _coconut_tail_call_of(Pair)(  #313 (line in Coconut source)
            alt(self.left, self.right.left), self.right.right)  #314 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #313 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #313 (line in Coconut source)

@instance(InL)  #318 (line in Coconut source)
class _InLT():  #319 (line in Coconut source)
    x: T.Any  #320 (line in Coconut source)

    def __tmap__(self, func: T.Any) -> T.Any:  #322 (line in Coconut source)
        return self  #322 (line in Coconut source)


    @_coconut_tco  #324 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #324 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #324 (line in Coconut source)


    if TYPE_CHECKING:  #326 (line in Coconut source)
        @_coconut_tco  #326 (line in Coconut source)
        def __tprod__(self, other: T.Any) -> T.Any:  #326 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, InL, 'InL', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
            if _coconut.isinstance(other, InL):  #328 (line in Coconut source)
                x = _coconut.data_fields_tuple(_coconut.fields_of(InL)(other))[0]  #328 (line in Coconut source)
                return InL(alt(self.x, x))  #328 (line in Coconut source)
            return self  #329 (line in Coconut source)

    else:  #326 (line in Coconut source)
        @_coconut_tco  #326 (line in Coconut source)
        @_coconut_match_params('2 self, other', {"other": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #326 (line in Coconut source)
        def __tprod__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #326 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #326 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #326 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #326 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #326 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #326 (line in Coconut source)
            if not _coconut_match_check_0:  #328 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #328 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #328 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[1]  #328 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, InL if TYPE_CHECKING or _coconut_type(InL) is _coconut_type else _coconut_checkable(InL)):  #328 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, InL, 'InL', 1)  # type: _coconut_matched_fields  #328 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #328 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_1[0]  #328 (line in Coconut source)
                            if not _coconut_match_kwargs:  #328 (line in Coconut source)
                                _coconut_match_check_0 = True  #328 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #328 (line in Coconut source)
                            _coconut_match_check_0 = None  #328 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, InL, 'InL', 1, ())  #328 (line in Coconut source)
                if _coconut_match_check_0:  #328 (line in Coconut source)
                    self = _coconut_match_set_name_self  #328 (line in Coconut source)
                    x = _coconut_match_set_name_x  #328 (line in Coconut source)

                    return _coconut_tail_call_of(InL)(alt(self.x, x))  #328 (line in Coconut source)

            if not _coconut_match_check_0:  #329 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #329 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #329 (line in Coconut source)
                    if not _coconut_match_kwargs:  #329 (line in Coconut source)
                        _coconut_match_check_0 = True  #329 (line in Coconut source)
                if _coconut_match_check_0:  #329 (line in Coconut source)
                    self = _coconut_match_set_name_self  #329 (line in Coconut source)

                    return self  #329 (line in Coconut source)


            if not _coconut_match_check_0:  #326 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __tprod__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #326 (line in Coconut source)




    def __tjoin__(self) -> T.Any:  #331 (line in Coconut source)
        return self  #331 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #331 (line in Coconut source)

@instance(InR)  #334 (line in Coconut source)
class _InRT():  #335 (line in Coconut source)
    x: T.Any  #336 (line in Coconut source)

    @_coconut_tco  #338 (line in Coconut source)
    def __tmap__(self, func: T.Any) -> T.Any:  #338 (line in Coconut source)
        return _coconut_tail_call_of(InR)(func(self.x))  #338 (line in Coconut source)


    @_coconut_tco  #340 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #340 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(InR, func(self.x))  #340 (line in Coconut source)


    if TYPE_CHECKING:  #342 (line in Coconut source)
        @_coconut_tco  #342 (line in Coconut source)
        def __tprod__(self, other: T.Any) -> T.Any:  #342 (line in Coconut source)

            _coconut_case_fields_1 = _coconut_match_fields(None, InR, 'InR', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
            if _coconut.isinstance(other, InR):  #344 (line in Coconut source)
                x = _coconut.data_fields_tuple(_coconut.fields_of(InR)(other))[0]  #344 (line in Coconut source)
                return InR(Pair(self.x, x))  #344 (line in Coconut source)
            return other  #345 (line in Coconut source)

    else:  #342 (line in Coconut source)
        @_coconut_tco  #342 (line in Coconut source)
        @_coconut_match_params('0 self, other', {"other": 'T.Any', "return": 'T.Any'}, classdict=_coconut.locals())  #342 (line in Coconut source)
        def __tprod__(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #342 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #342 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #342 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #342 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #342 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #342 (line in Coconut source)
            if not _coconut_match_check_1:  #344 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("self" not in _coconut_match_kwargs):  #344 (line in Coconut source)
                    _coconut_match_set_name_self = _coconut_match_args[0]  #344 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[1]  #344 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, InR if TYPE_CHECKING or _coconut_type(InR) is _coconut_type else _coconut_checkable(InR)):  #344 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, InR, 'InR', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #344 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_3[0]  #344 (line in Coconut source)
                            if not _coconut_match_kwargs:  #344 (line in Coconut source)
                                _coconut_match_check_1 = True  #344 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #344 (line in Coconut source)
                            _coconut_match_check_1 = None  #344 (line in Coconut source)
                            _coconut_match_left_out_1 = (_coconut_match_temp_2, InR, 'InR', 1, ())  #344 (line in Coconut source)
                if _coconut_match_check_1:  #344 (line in Coconut source)
                    self = _coconut_match_set_name_self  #344 (line in Coconut source)
                    x = _coconut_match_set_name_x  #344 (line in Coconut source)

                    return _coconut_tail_call_of(InR)(Pair(self.x, x))  #344 (line in Coconut source)

            if not _coconut_match_check_1:  #345 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("other" in _coconut_match_kwargs)):  #345 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("other")  #345 (line in Coconut source)
                    _coconut_match_set_name_other = _coconut_match_temp_4  #345 (line in Coconut source)
                    if not _coconut_match_kwargs:  #345 (line in Coconut source)
                        _coconut_match_check_1 = True  #345 (line in Coconut source)
                if _coconut_match_check_1:  #345 (line in Coconut source)
                    other = _coconut_match_set_name_other  #345 (line in Coconut source)

                    return other  #345 (line in Coconut source)


            if not _coconut_match_check_1:  #342 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def __tprod__', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #342 (line in Coconut source)




    def __tjoin__(self) -> T.Any:  #347 (line in Coconut source)
        return self.x  #347 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #347 (line in Coconut source)

@instance(Sum)  #350 (line in Coconut source)
class _SumT():  #351 (line in Coconut source)
    @staticmethod  #352 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def __tpure__(func: T.Any) -> T.Any:  #353 (line in Coconut source)
        return _coconut_tail_call_of(InR)(func(T.Any))  #353 (line in Coconut source)


    @staticmethod  #355 (line in Coconut source)
    @_coconut_tco  #356 (line in Coconut source)
    def __tlift__(x: T.Any) -> T.Any:  #356 (line in Coconut source)
        return _coconut_tail_call_of(InR)(x)  #356 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #356 (line in Coconut source)

@instance(Pure)  #359 (line in Coconut source)
class _PureT():  #360 (line in Coconut source)
    def __tmap__(self, func: T.Any) -> T.Any:  #361 (line in Coconut source)
        return self  #361 (line in Coconut source)


    @_coconut_tco  #363 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #363 (line in Coconut source)
        return _coconut_tail_call_of(pure)(self)  #363 (line in Coconut source)


    def __tjoin__(self) -> T.Any:  #365 (line in Coconut source)
        return self  #365 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #365 (line in Coconut source)

@instance(Other)  #368 (line in Coconut source)
class _OtherT():  #369 (line in Coconut source)
    fx: T.Any  #370 (line in Coconut source)

    @_coconut_tco  #372 (line in Coconut source)
    def __tmap__(self, func: T.Any) -> T.Any:  #372 (line in Coconut source)
        return _coconut_tail_call_of(Other)(func(self.fx))  #372 (line in Coconut source)


    @_coconut_tco  #374 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #374 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(Other, func(self.fx))  #374 (line in Coconut source)


    def __tjoin__(self) -> T.Any:  #376 (line in Coconut source)
        return self.fx  #376 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #376 (line in Coconut source)

@instance(Lift)  #379 (line in Coconut source)
class _LiftT():  #380 (line in Coconut source)
    @staticmethod  #381 (line in Coconut source)
    @_coconut_tco  #382 (line in Coconut source)
    def __tlift__(x: T.Any) -> T.Any:  #382 (line in Coconut source)
        return _coconut_tail_call_of(Other)(x)  #382 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #382 (line in Coconut source)

@instance(Backwards, Reverse)  #385 (line in Coconut source)
class _WrapperT():  #386 (line in Coconut source)
    @_coconut_tco  # type: ignore  #387 (line in Coconut source)
    def __tmap__(self, func: T.Any) -> T.Any:  # type: ignore  #387 (line in Coconut source)
        return _coconut_tail_call_of(type(self))(func(_inside(self)))  # type: ignore  #387 (line in Coconut source)


    @_coconut_tco  #389 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #389 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(type(self), func(_inside(self)))  #390 (line in Coconut source)


    @classmethod  #392 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def __tdistribute__(cls, xs: T.Any) -> T.Any:  #393 (line in Coconut source)
        return _coconut_tail_call_of(_of)(cls, Compose(fmap(_inside, xs)))  #393 (line in Coconut source)


    @classmethod  #395 (line in Coconut source)
    @_coconut_tco  #396 (line in Coconut source)
    def __tlift__(cls, x: T.Any) -> T.Any:  #396 (line in Coconut source)
        return _coconut_tail_call_of(_of)(cls, x)  #396 (line in Coconut source)


    @_coconut_tco  #398 (line in Coconut source)
    def __tjoin__(self) -> T.Any:  #398 (line in Coconut source)
        return _coconut_tail_call_of(_inside)(self)  #398 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #398 (line in Coconut source)

@_coconut_tco  #401 (line in Coconut source)
def _inside(x: T.Any) -> T.Any:  #401 (line in Coconut source)
    return _coconut_tail_call_of(x.unwrap)()  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inside)  #401 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def _of(tp: T.Any, x: T.Any) -> T.Any:  #404 (line in Coconut source)
    return _coconut_tail_call_of(tp)(x)  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_of)  #404 (line in Coconut source)


@instance(Reverse)  #407 (line in Coconut source)
class _ReverseT(Reverse):  #408 (line in Coconut source)
    @staticmethod  #409 (line in Coconut source)
    @_coconut_tco  #410 (line in Coconut source)
    def __tpure__(func: T.Any) -> T.Any:  #410 (line in Coconut source)
        return _coconut_tail_call_of(Reverse)(func(T.Any))  #410 (line in Coconut source)


    @_coconut_tco  #412 (line in Coconut source)
    def __tprod__(self, other: T.Any) -> T.Any:  #412 (line in Coconut source)
        return _coconut_tail_call_of(Reverse)(  #412 (line in Coconut source)
            Pair(self.getReverse, other.getReverse))  #413 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #412 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #412 (line in Coconut source)

@instance(IdentityT)  #417 (line in Coconut source)
class _IdentityTT():  #418 (line in Coconut source)
    @_coconut_tco  #419 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #419 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(IdentityT, func(runIdentityT(self)))  #420 (line in Coconut source)


    @staticmethod  #422 (line in Coconut source)
    @_coconut_tco  #423 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #423 (line in Coconut source)
        return _coconut_tail_call_of(IdentityT)(Compose(fmap(runIdentityT, xs)))  #423 (line in Coconut source)


    @staticmethod  #425 (line in Coconut source)
    @_coconut_tco  #426 (line in Coconut source)
    def __tlift__(x: T.Any) -> T.Any:  #426 (line in Coconut source)
        return _coconut_tail_call_of(IdentityT)(x)  #426 (line in Coconut source)


    @_coconut_tco  #428 (line in Coconut source)
    def __tjoin__(self) -> T.Any:  #428 (line in Coconut source)
        return _coconut_tail_call_of(runIdentityT)(self)  #428 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #428 (line in Coconut source)

@instance(MaybeT)  #431 (line in Coconut source)
class _MaybeTT():  #432 (line in Coconut source)
    @_coconut_tco  #433 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #433 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(MaybeT, func(runMaybeT(self)))  #434 (line in Coconut source)


    @staticmethod  #436 (line in Coconut source)
    @_coconut_tco  #437 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #437 (line in Coconut source)
        return _coconut_tail_call_of(MaybeT)(Compose(fmap(runMaybeT, xs)))  #437 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #437 (line in Coconut source)

@instance(ExceptT)  #440 (line in Coconut source)
class _ExceptTT():  #441 (line in Coconut source)
    @_coconut_tco  #442 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #442 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(ExceptT, func(runExceptT(self)))  #443 (line in Coconut source)


    @staticmethod  #445 (line in Coconut source)
    @_coconut_tco  #446 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #446 (line in Coconut source)
        return _coconut_tail_call_of(ExceptT)(Compose(fmap(runExceptT, xs)))  #446 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #446 (line in Coconut source)

@instance(WriterT)  #449 (line in Coconut source)
class _WriterTT():  #450 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    def __ttraverse__(self, func: T.Any) -> T.Any:  #451 (line in Coconut source)
        return _coconut_tail_call_of((fmap))(WriterT, func(runWriterT(self)))  #452 (line in Coconut source)


    @staticmethod  #454 (line in Coconut source)
    @_coconut_tco  #455 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #455 (line in Coconut source)
        return _coconut_tail_call_of(WriterT)(Compose(fmap(runWriterT, xs)))  #455 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #455 (line in Coconut source)

@instance(ReaderT)  #458 (line in Coconut source)
class _ReaderTT():  #459 (line in Coconut source)
    @staticmethod  #460 (line in Coconut source)
    @_coconut_tco  #461 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #461 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(  #461 (line in Coconut source)
            lambda env: Compose(fmap(_coconut_complex_partial(runReaderT, {1: env}, 2, ()), xs)))  #462 (line in Coconut source)


    @staticmethod  #465 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def __tlift__(x: T.Any) -> T.Any:  #466 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(const(x))  #466 (line in Coconut source)


    @_coconut_tco  #468 (line in Coconut source)
    def __tjoin__(self) -> T.Any:  #468 (line in Coconut source)
        return _coconut_tail_call_of(ReaderT)(lambda env: runReaderT(runReaderT(self, env), env))  #468 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #468 (line in Coconut source)

@instance(StateT)  #471 (line in Coconut source)
class _StateTT():  #472 (line in Coconut source)
    @staticmethod  #473 (line in Coconut source)
    @_coconut_tco  #474 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #474 (line in Coconut source)
        return _coconut_tail_call_of(StateT)(  #474 (line in Coconut source)
            lambda s: Compose(fmap(_coconut_complex_partial(runStateT, {1: s}, 2, ()), xs)))  #475 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #474 (line in Coconut source)

@instance(AccumT)  #479 (line in Coconut source)
class _AccumTT():  #480 (line in Coconut source)
    @_coconut_tco  #481 (line in Coconut source)
    def __tmap__(self, func: T.Any) -> T.Any:  #481 (line in Coconut source)
        return _coconut_tail_call_of(mapAccumT)(func, self)  #481 (line in Coconut source)


    @staticmethod  #483 (line in Coconut source)
    @_coconut_tco  #484 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #484 (line in Coconut source)
        return _coconut_tail_call_of(AccumT)(  #484 (line in Coconut source)
            lambda w: Compose(fmap(_coconut_complex_partial(runAccumT, {1: w}, 2, ()), xs)))  #485 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #484 (line in Coconut source)

@instance(RWST)  #489 (line in Coconut source)
class _RWSTT():  #490 (line in Coconut source)
    @staticmethod  #491 (line in Coconut source)
    @_coconut_tco  #492 (line in Coconut source)
    def __tdistribute__(xs: T.Any) -> T.Any:  #492 (line in Coconut source)
        return _coconut_tail_call_of(RWST)(  #492 (line in Coconut source)
            lambda r, s: Compose(fmap(_coconut_complex_partial(runRWST, {1: r, 2: s}, 3, ()), xs)))  #493 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #492 (line in Coconut source)

__all__ = [  #497 (line in Coconut source)
    "tmap",  #498 (line in Coconut source)
    "ttraverse",  #499 (line in Coconut source)
    "tfor",  #500 (line in Coconut source)
    "ttraverse_",  #501 (line in Coconut source)
    "tfor_",  #502 (line in Coconut source)
    "tfoldMap",  #503 (line in Coconut source)
    "tsequence",  #504 (line in Coconut source)
    "tsequence_",  #505 (line in Coconut source)
    "tdistribute",  #506 (line in Coconut source)
    "tdistribute_",  #507 (line in Coconut source)
    "tcotraverse",  #508 (line in Coconut source)
    "tdecompose",  #509 (line in Coconut source)
    "trecompose",  #510 (line in Coconut source)
    "tpure",  #511 (line in Coconut source)
    "tprod",  #512 (line in Coconut source)
    "tzip",  #513 (line in Coconut source)
    "tunzip",  #514 (line in Coconut source)
    "tzipWith",  #515 (line in Coconut source)
    "tzipWith3",  #516 (line in Coconut source)
    "tzipWith4",  #517 (line in Coconut source)
    "taddDicts",  #518 (line in Coconut source)
    "tmapC",  #519 (line in Coconut source)
    "ttraverseC",  #520 (line in Coconut source)
    "tforC",  #521 (line in Coconut source)
    "tlift",  #522 (line in Coconut source)
    "tjoin",  #523 (line in Coconut source)
    "tembed"]  #524 (line in Coconut source)
