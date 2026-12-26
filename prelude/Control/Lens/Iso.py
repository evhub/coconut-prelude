#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9551268f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Lens/Iso.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Lens.Iso: optics that go both ways.

    digits = iso(int, str)
    "5" |> digits +~ 1 == "6"
    5 ^. from_(digits) == "5"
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



if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.classes import rebuild  #11 (line in Coconut source)
from prelude.base.enum import toEnum  #12 (line in Coconut source)
from prelude.base.enum import fromEnum  #12 (line in Coconut source)
from prelude.base.foldable import toList  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import either  #14 (line in Coconut source)
from prelude.base.types import curry  #14 (line in Coconut source)
from prelude.base.types import uncurry  #14 (line in Coconut source)
from prelude.Control.Lens.Fold import has  #15 (line in Coconut source)
from prelude.Control.Lens.Review import review  #16 (line in Coconut source)
from prelude.Control.Lens.Internal import Exchange  #17 (line in Coconut source)
from prelude.Control.Lens.Internal import run_identity  #17 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #18 (line in Coconut source)
from prelude.Data.Coerce import coerce  #19 (line in Coconut source)
from prelude.Data.Functor.Contravariant import contramap  #20 (line in Coconut source)
from prelude.Data.Functor.Identity import Identity  #21 (line in Coconut source)
from prelude.Data.Bifunctor import bimap  #22 (line in Coconut source)
from prelude.Data.Profunctor import dimap  #23 (line in Coconut source)
from prelude.Data.Tuple import swap  #24 (line in Coconut source)


def iso(there: _coconut.typing.Callable[[T.Any], T.Any], back: _coconut.typing.Callable[[T.Any], T.Any]) -> Iso:  #27 (line in Coconut source)
    """
    iso :: (s -> a) -> (b -> t) -> Iso s t a b
    -- a pair of functions that undo each other
    """  #31 (line in Coconut source)
    return _coconut_partial(dimap, there, _coconut_partial(fmap, back))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(iso)  #27 (line in Coconut source)


@_coconut_tco  #35 (line in Coconut source)
def withIso(i: Iso, func: _coconut.typing.Callable[[_coconut.typing.Callable[[T.Any], T.Any], _coconut.typing.Callable[[T.Any], T.Any]], T.Any]) -> T.Any:  #35 (line in Coconut source)
    """
    withIso :: Iso s t a b -> ((s -> a) -> (b -> t) -> r) -> r
    """  #38 (line in Coconut source)
    _coconut_where_both_0 = i(Exchange(ident, Identity))  #40 (line in Coconut source)


    return _coconut_tail_call_of(func)(_coconut_where_both_0.there, _coconut_base_compose(_coconut_where_both_0.back, (run_identity, 0, False)))  #39 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(withIso)  #35 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def from_(i: Iso) -> Iso:  #43 (line in Coconut source)
    """
    from :: Iso s t a b -> Iso b a t s
    -- an iso turned around
    """  #47 (line in Coconut source)
    return _coconut_tail_call_of(withIso)(i, lambda there, back: iso(back, there))  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(from_)  #43 (line in Coconut source)


@_coconut_tco  #51 (line in Coconut source)
def under(i: Iso, func: _coconut.typing.Callable[[T.Any], T.Any], x: T.Any) -> T.Any:  #51 (line in Coconut source)
    """
    under :: Iso s t a b -> (t -> s) -> b -> a
    -- over(from_(i), func, x)
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(withIso)(i, lambda there, back: there(func(back(x))))  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(under)  #51 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def au(i: Iso, func: _coconut.typing.Callable[..., T.Any], *args: T.Any) -> T.Any:  #59 (line in Coconut source)
    """
    au :: Functor f => Iso s t a b -> ((b -> t) -> e -> s) -> e -> a
    -- au(_Wrapping(Sum), foldMap, [1, 2, 3]) == 6
    """  #63 (line in Coconut source)
    return _coconut_tail_call_of(withIso)(i, lambda there, back: there(func(back, *args)))  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(au)  #59 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def auf(i: Iso, func: _coconut.typing.Callable[..., T.Any], g: _coconut.typing.Callable[[T.Any], T.Any], *args: T.Any) -> T.Any:  #67 (line in Coconut source)
    """
    auf :: Iso s t a b -> ((r -> t) -> e -> s) -> (r -> b) -> e -> a
    -- auf(_Wrapping(Sum), foldMap, len, ["a", "bc"]) == 3
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(withIso)(i, lambda there, back: there(func(_coconut_base_compose(g, (back, 0, False)), *args)))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(auf)  #67 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def mapping(i: Iso) -> Iso:  #75 (line in Coconut source)
    """
    mapping :: (Functor f, Functor g) => Iso s t a b -> Iso (f s) (g t) (f a) (g b)
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(withIso)(i, lambda there, back: iso(_coconut_partial(fmap, there), _coconut_partial(fmap, back)))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapping)  #75 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def contramapping(i: Iso) -> Iso:  #82 (line in Coconut source)
    """
    contramapping :: Contravariant f => Iso s t a b -> Iso (f a) (f b) (f s) (f t)
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(withIso)(i, lambda there, back: iso(_coconut_partial(contramap, there), _coconut_partial(contramap, back)))  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(contramapping)  #82 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def dimapping(i: Iso, j: Iso) -> Iso:  #89 (line in Coconut source)
    """
    dimapping :: (Profunctor p, Profunctor q) => Iso s t a b -> Iso s' t' a' b' -> Iso (p a s') (q b t') (p s a') (q t b')
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(withIso)(i, lambda i_there, i_back: withIso(j, lambda j_there, j_back:  #93 (line in Coconut source)
        iso(_coconut_partial(dimap, i_there, j_there), _coconut_partial(dimap, i_back, j_back))))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dimapping)  #89 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def lmapping(i: Iso) -> Iso:  #98 (line in Coconut source)
    """
    lmapping :: (Profunctor p, Profunctor q) => Iso s t a b -> Iso (p a x) (q b y) (p s x) (q t y)
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(dimapping)(i, ident)  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lmapping)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def rmapping(i: Iso) -> Iso:  #105 (line in Coconut source)
    """
    rmapping :: (Profunctor p, Profunctor q) => Iso s t a b -> Iso (p x s) (q y t) (p x a) (q y b)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(dimapping)(ident, i)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rmapping)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def bimapping(i: Iso, j: Iso) -> Iso:  #112 (line in Coconut source)
    """
    bimapping :: (Bifunctor f, Bifunctor g) => Iso s t a b -> Iso s' t' a' b' -> Iso (f s s') (g t t') (f a a') (g b b')
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(withIso)(i, lambda i_there, i_back: withIso(j, lambda j_there, j_back:  #116 (line in Coconut source)
        iso(_coconut_partial(bimap, i_there, j_there), _coconut_partial(bimap, i_back, j_back))))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(bimapping)  #112 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def firsting(i: Iso) -> Iso:  #121 (line in Coconut source)
    """
    firsting :: (Bifunctor f, Bifunctor g) => Iso s t a b -> Iso (f s x) (g t y) (f a x) (g b y)
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(bimapping)(i, ident)  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(firsting)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def seconding(i: Iso) -> Iso:  #128 (line in Coconut source)
    """
    seconding :: (Bifunctor f, Bifunctor g) => Iso s t a b -> Iso (f x s) (g y t) (f x a) (g y b)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(bimapping)(ident, i)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seconding)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def anon(default: T.Any, is_default: _coconut.typing.Callable[[T.Any], bool]) -> Iso:  #135 (line in Coconut source)
    """
    anon :: a -> (a -> Bool) -> Iso' (Maybe a) a
    -- a Maybe as a value, where Nothing is a default value
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(iso)(  #140 (line in Coconut source)
        lambda m: m.x if (isinstance)(m, Just) else default,  #141 (line in Coconut source)
        lambda x: nothing if is_default(x) else Just(x))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(anon)  #135 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def non(default: T.Any) -> Iso:  #146 (line in Coconut source)
    """
    non :: Eq a => a -> Iso' (Maybe a) a
    -- {"a": 1} |> at("b") .. non(0) +~ 1 == {"a": 1, "b": 1}, and a value set
    --  to the default is removed
    """  #151 (line in Coconut source)
    return _coconut_tail_call_of(anon)(default, (_coconut_complex_partial(_coconut.operator.eq, {1: default}, 2, ())))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(non)  #146 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def non_(p: T.Any) -> Iso:  #155 (line in Coconut source)
    """
    non' :: APrism' a () -> Iso' (Maybe a) a
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(anon)(review(p, ()), _coconut_partial(has, p))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(non_)  #155 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def enum(tp: T.Any) -> Iso:  #162 (line in Coconut source)
    """
    enum :: Enum a => Iso' Int a
    -- takes the type, which Haskell infers
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(iso)(_coconut_complex_partial(toEnum, {1: tp}, 2, ()), fromEnum)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(enum)  #162 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def involuted(func: _coconut.typing.Callable[[T.Any], T.Any]) -> Iso:  #170 (line in Coconut source)
    """
    involuted :: (a -> a) -> Iso' a a
    -- a function that undoes itself
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(iso)(func, func)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(involuted)  #170 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def coerced(there: T.Any, back: T.Any) -> Iso:  #178 (line in Coconut source)
    """
    coerced :: (Coercible s a, Coercible t b) => Iso s t a b
    -- coerces to the type there and back to the type back
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(iso)(_coconut_partial(coerce, there), _coconut_partial(coerce, back))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(coerced)  #178 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _swapped(p: T.Any) -> T.Any:  #186 (line in Coconut source)
    if (isinstance)(p, (Left, Right)):  #187 (line in Coconut source)
        return _coconut_tail_call_of(either)(Right, Left, p)  #187 (line in Coconut source)
    return _coconut_tail_call_of(swap)(p)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_swapped)  #186 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def reversing(xs: T.Any) -> T.Any:  #190 (line in Coconut source)
    """
    reversing :: Reversing t => t -> t
    """  #193 (line in Coconut source)
    return _coconut_tail_call_of(rebuild)(xs, list(toList(xs))[::-1])  #194 (line in Coconut source)


#: curried :: Iso ((a, b) -> c) ((d, e) -> f) (a -> b -> c) (d -> e -> f)
#: -- a function of a pair, as a function of two arguments
if not TYPE_CHECKING: _coconut_lazy_annotate_def(reversing)  #190 (line in Coconut source)


curried: Iso = iso(curry, uncurry)  #199 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #199 (line in Coconut source)

#: uncurried :: Iso (a -> b -> c) (d -> e -> f) ((a, b) -> c) ((d, e) -> f)
uncurried: Iso = iso(uncurry, curry)  #202 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #202 (line in Coconut source)

#: flipped :: Iso (a -> b -> c) (a' -> b' -> c') (b -> a -> c) (b' -> a' -> c')
flipped: Iso = involuted(lambda func: lambda x, y: func(y, x))  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)

#: swapped :: Swap p => Iso (p a b) (p c d) (p b a) (p d c)
#: -- the two halves of a pair or an Either
swapped: Iso = involuted(_swapped)  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)

#: reversed_ :: Reversing a => Iso' a a
reversed_: Iso = involuted(reversing)  #212 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #212 (line in Coconut source)

#: simple :: Equality' a a
simple: Iso = ident  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)

# (evaluation is strict, so there's no difference between a lazy and a strict Text)
strict: Iso = ident  #218 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #218 (line in Coconut source)
lazy: Iso = ident  #219 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #219 (line in Coconut source)

cloneIso = ident  #221 (line in Coconut source)


__all__ = [  #224 (line in Coconut source)
    "iso",  #225 (line in Coconut source)
    "withIso",  #226 (line in Coconut source)
    "from_",  #227 (line in Coconut source)
    "under",  #228 (line in Coconut source)
    "au",  #229 (line in Coconut source)
    "auf",  #230 (line in Coconut source)
    "mapping",  #231 (line in Coconut source)
    "contramapping",  #232 (line in Coconut source)
    "dimapping",  #233 (line in Coconut source)
    "lmapping",  #234 (line in Coconut source)
    "rmapping",  #235 (line in Coconut source)
    "bimapping",  #236 (line in Coconut source)
    "firsting",  #237 (line in Coconut source)
    "seconding",  #238 (line in Coconut source)
    "anon",  #239 (line in Coconut source)
    "non",  #240 (line in Coconut source)
    "non_",  #241 (line in Coconut source)
    "enum",  #242 (line in Coconut source)
    "involuted",  #243 (line in Coconut source)
    "coerced",  #244 (line in Coconut source)
    "reversing",  #245 (line in Coconut source)
    "curried",  #246 (line in Coconut source)
    "uncurried",  #247 (line in Coconut source)
    "flipped",  #248 (line in Coconut source)
    "swapped",  #249 (line in Coconut source)
    "reversed_",  #250 (line in Coconut source)
    "simple",  #251 (line in Coconut source)
    "strict",  #252 (line in Coconut source)
    "lazy",  #253 (line in Coconut source)
    "cloneIso"]  #254 (line in Coconut source)
