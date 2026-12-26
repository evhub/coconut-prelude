#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x89ed2ee5

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Control/Monad/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Control.Monad: the Functor and Monad classes and general monadic functions.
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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

from prelude.base.classes import asTypeOf  #7 (line in Coconut source)
from prelude.base.classes import fmap  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import fmapConst  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import void  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import pure  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import return_  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import fail  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import ap  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import liftA2  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import bind  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import bindFrom  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import seqM  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import join  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import kleisli  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import kleisliFrom  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import liftM  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import liftM2  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import mplus  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import mzero  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.classes import guard  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.foldable import mapM  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.foldable import mapM_  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.foldable import forM  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.foldable import forM_  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.foldable import sequence  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.foldable import sequence_  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.foldable import msum  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.foldable import foldlM  # NOQA (re-exported)  #29 (line in Coconut source)
from prelude.base.foldable import sequenceA  # NOQA (re-exported)  #29 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def when(cond: bool, m: T.Any) -> T.Any:  #42 (line in Coconut source)
    """
    when :: Applicative f => Bool -> f () -> f ()
    """  #45 (line in Coconut source)
    if cond:  #46 (line in Coconut source)
        return m  #46 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(pure(()), m)  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(when)  #42 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def unless(cond: bool, m: T.Any) -> T.Any:  #49 (line in Coconut source)
    """
    unless :: Applicative f => Bool -> f () -> f ()
    """  #52 (line in Coconut source)
    if cond:  #53 (line in Coconut source)
        return _coconut_tail_call_of((asTypeOf))(pure(()), m)  #53 (line in Coconut source)
    return m  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unless)  #49 (line in Coconut source)


@_coconut_tco  #56 (line in Coconut source)
def forever(m: T.Any) -> T.Any:  #56 (line in Coconut source)
    """
    forever :: Applicative f => f a -> f b
    -- lazy: in IO (or State/Reader), loops in constant stack space until
    --  an exception is raised
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda _: forever(m)))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(forever)  #56 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def replicateM(n: int, m: T.Any) -> T.Any:  #65 (line in Coconut source)
    """
    replicateM :: Applicative m => Int -> m a -> m [a]
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)([m,] * max(n, 0))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def replicateM_(n: int, m: T.Any) -> T.Any:  #72 (line in Coconut source)
    """
    replicateM_ :: Applicative m => Int -> m a -> m ()
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(sequence_)([m,] * max(n, 0))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(replicateM_)  #72 (line in Coconut source)


def _cons_if(x: T.Any) -> _coconut.typing.Callable[[bool, list], list]:  #79 (line in Coconut source)
    return lambda keep, ys: [x,] + ys if keep else ys  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cons_if)  #79 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def filterM(pred: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #83 (line in Coconut source)
    """
    filterM :: Applicative m => (a -> m Bool) -> [a] -> m [a]
    -- e.g. filterM(const([True, False]), xs) is the powerset of xs
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_complex_partial(reduce, {0:  #88 (line in Coconut source)
        lambda acc, x: liftA2(_cons_if(x), pred(x), acc), 2:  #89 (line in Coconut source)
        pure([])}, 3, ())))(  #91 (line in Coconut source)
        reversed(tuple(xs)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterM)  #83 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def foldM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], z: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #95 (line in Coconut source)
    """
    foldM :: (Foldable t, Monad m) => (b -> a -> m b) -> b -> t a -> m b
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(foldlM)(func, z, xs)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM)  #95 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def foldM_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], z: T.Any, xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #102 (line in Coconut source)
    """
    foldM_ :: (Foldable t, Monad m) => (b -> a -> m b) -> b -> t a -> m ()
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of((fmapConst))((), foldM(func, z, xs))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(foldM_)  #102 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def zipWithM(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #109 (line in Coconut source)
    """
    zipWithM :: Applicative m => (a -> b -> m c) -> [a] -> [b] -> m [c]
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(sequenceA)([func(x, y) for x, y in zip(xs, ys)])  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def zipWithM_(func: _coconut.typing.Callable[[T.Any, T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any], ys: _coconut.typing.Iterable[T.Any]) -> T.Any:  #116 (line in Coconut source)
    """
    zipWithM_ :: Applicative m => (a -> b -> m c) -> [a] -> [b] -> m ()
    """  #119 (line in Coconut source)
    return _coconut_tail_call_of(sequence_)([func(x, y) for x, y in zip(xs, ys)])  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(zipWithM_)  #116 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def mapAndUnzipM(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #123 (line in Coconut source)
    """
    mapAndUnzipM :: Applicative m => (a -> m (b, c)) -> [a] -> m ([b], [c])
    """  #126 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda pairs: ([b for b, _ in pairs], [c for _, c in pairs]), mapM(func, xs))  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapAndUnzipM)  #123 (line in Coconut source)


@_coconut_tco  #130 (line in Coconut source)
def mfilter(pred: _coconut.typing.Callable[[T.Any], bool], m: T.Any) -> T.Any:  #130 (line in Coconut source)
    """
    mfilter :: MonadPlus m => (a -> Bool) -> m a -> m a
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda x: pure(x) if pred(x) else mzero))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mfilter)  #130 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def liftM3(  #137 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any], T.Any],  #138 (line in Coconut source)
    m1: T.Any,  #139 (line in Coconut source)
    m2: T.Any,  #140 (line in Coconut source)
    m3: T.Any  #141 (line in Coconut source)
    ) -> T.Any:  #142 (line in Coconut source)
    """
    liftM3 :: Monad m => (a1 -> a2 -> a3 -> r) -> m a1 -> m a2 -> m a3 -> m r
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x1: (bind)(m2, (lambda x2: (bind)(m3, (lambda x3: pure(func(x1, x2, x3))))))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM3)  #137 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def liftM4(  #149 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any], T.Any],  #150 (line in Coconut source)
    m1: T.Any,  #151 (line in Coconut source)
    m2: T.Any,  #152 (line in Coconut source)
    m3: T.Any,  #153 (line in Coconut source)
    m4: T.Any  #154 (line in Coconut source)
    ) -> T.Any:  #155 (line in Coconut source)
    """
    liftM4 :: Monad m => (a1 -> a2 -> a3 -> a4 -> r) -> m a1 -> m a2 -> m a3 -> m a4 -> m r
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1, (lambda x1: liftM3(lambda x2, x3, x4: func(x1, x2, x3, x4), m2, m3, m4)))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM4)  #149 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def liftM5(  #162 (line in Coconut source)
    func: _coconut.typing.Callable[[T.Any, T.Any, T.Any, T.Any, T.Any], T.Any],  #163 (line in Coconut source)
    m1: T.Any,  #164 (line in Coconut source)
    m2: T.Any,  #165 (line in Coconut source)
    m3: T.Any,  #166 (line in Coconut source)
    m4: T.Any,  #167 (line in Coconut source)
    m5: T.Any  #168 (line in Coconut source)
    ) -> T.Any:  #169 (line in Coconut source)
    """
    liftM5 :: Monad m => (a1 -> a2 -> a3 -> a4 -> a5 -> r) -> m a1 -> m a2 -> m a3 -> m a4 -> m a5 -> m r
    """  #172 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m1,  #173 (line in Coconut source)
        (lambda x1: liftM4(lambda x2, x3, x4, x5: func(x1, x2, x3, x4, x5), m2, m3, m4, m5)))  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(liftM5)  #162 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def strictFmap(func: _coconut.typing.Callable[[T.Any], T.Any], m: T.Any) -> T.Any:  #178 (line in Coconut source)
    """
    (<$!>) :: Monad m => (a -> b) -> m a -> m b
    -- since Python is strict, the same as fmap
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(func, m)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(strictFmap)  #178 (line in Coconut source)


__all__ = [  #186 (line in Coconut source)
    "fmap",  #187 (line in Coconut source)
    "fmapConst",  #188 (line in Coconut source)
    "void",  #189 (line in Coconut source)
    "pure",  #190 (line in Coconut source)
    "return_",  #191 (line in Coconut source)
    "fail",  #192 (line in Coconut source)
    "ap",  #193 (line in Coconut source)
    "bind",  #194 (line in Coconut source)
    "bindFrom",  #195 (line in Coconut source)
    "seqM",  #196 (line in Coconut source)
    "join",  #197 (line in Coconut source)
    "kleisli",  #198 (line in Coconut source)
    "kleisliFrom",  #199 (line in Coconut source)
    "liftM",  #200 (line in Coconut source)
    "liftM2",  #201 (line in Coconut source)
    "liftM3",  #202 (line in Coconut source)
    "liftM4",  #203 (line in Coconut source)
    "liftM5",  #204 (line in Coconut source)
    "mplus",  #205 (line in Coconut source)
    "mzero",  #206 (line in Coconut source)
    "guard",  #207 (line in Coconut source)
    "mapM",  #208 (line in Coconut source)
    "mapM_",  #209 (line in Coconut source)
    "forM",  #210 (line in Coconut source)
    "forM_",  #211 (line in Coconut source)
    "sequence",  #212 (line in Coconut source)
    "sequence_",  #213 (line in Coconut source)
    "msum",  #214 (line in Coconut source)
    "when",  #215 (line in Coconut source)
    "unless",  #216 (line in Coconut source)
    "forever",  #217 (line in Coconut source)
    "replicateM",  #218 (line in Coconut source)
    "replicateM_",  #219 (line in Coconut source)
    "filterM",  #220 (line in Coconut source)
    "foldM",  #221 (line in Coconut source)
    "foldM_",  #222 (line in Coconut source)
    "zipWithM",  #223 (line in Coconut source)
    "zipWithM_",  #224 (line in Coconut source)
    "mapAndUnzipM",  #225 (line in Coconut source)
    "mfilter",  #226 (line in Coconut source)
    "strictFmap"]  #227 (line in Coconut source)
