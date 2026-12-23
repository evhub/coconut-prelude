#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x523e7a26

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../prelude-source/UnliftIO/Async.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
UnliftIO.Async (the unliftio package): Control.Concurrent.Async, for any
MonadUnliftIO, with functions that put a limit on how many threads they use
(pooledMapConcurrently, ...), and Conc, for combining many concurrent actions:

    # both at once, where the second is the first of two to finish
    runConc(liftA2(Page, conc(fetchPosts(user)), conc(cached(user)) <|> conc(fetchFriends(user))))
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.Control.Concurrent.Async import Async  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncThreadId  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitSTM  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import pollSTM  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatchSTM  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAnySTM  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAnyCatchSTM  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherSTM  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherCatchSTM  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherSTM_  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitBothSTM  # NOQA (re-exported)  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import AsyncCancelled  # NOQA (re-exported)  #12 (line in Coconut source)
import os as _os  #26 (line in Coconut source)
from threading import Lock as _Lock  #27 (line in Coconut source)
import prelude.Control.Concurrent.Async as _Async  #28 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import lifted  #29 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import unlifted  #29 (line in Coconut source)
from prelude.base.classes import mappend  #30 (line in Coconut source)
from prelude.base.classes import liftA2  #30 (line in Coconut source)
from prelude.base.classes import pure  #30 (line in Coconut source)
from prelude.base.classes import fmap  #30 (line in Coconut source)
from prelude.base.foldable import mapM  #31 (line in Coconut source)
from prelude.base.foldable import toList  #31 (line in Coconut source)
from prelude.base.io import IO  #32 (line in Coconut source)
from prelude.base.io import unIO  #32 (line in Coconut source)
from prelude.base.masking import Unmasked  #33 (line in Coconut source)
from prelude.base.masking import _with_mask  #33 (line in Coconut source)
from prelude.base.newtype import Wrapper  #34 (line in Coconut source)
from prelude.Control.Exception import throwIO  #35 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import _with_unmask  #36 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #36 (line in Coconut source)

wait = lifted(_Async.wait)  #38 (line in Coconut source)
poll = lifted(_Async.poll)  #39 (line in Coconut source)
waitCatch = lifted(_Async.waitCatch)  #40 (line in Coconut source)
cancel = lifted(_Async.cancel)  #41 (line in Coconut source)
uninterruptibleCancel = lifted(_Async.uninterruptibleCancel)  #42 (line in Coconut source)
cancelWith = lifted(_Async.cancelWith)  #43 (line in Coconut source)
waitAny = lifted(_Async.waitAny)  #44 (line in Coconut source)
waitAnyCatch = lifted(_Async.waitAnyCatch)  #45 (line in Coconut source)
waitAnyCancel = lifted(_Async.waitAnyCancel)  #46 (line in Coconut source)
waitAnyCatchCancel = lifted(_Async.waitAnyCatchCancel)  #47 (line in Coconut source)
waitEither = lifted(_Async.waitEither)  #48 (line in Coconut source)
waitEitherCatch = lifted(_Async.waitEitherCatch)  #49 (line in Coconut source)
waitEitherCancel = lifted(_Async.waitEitherCancel)  #50 (line in Coconut source)
waitEitherCatchCancel = lifted(_Async.waitEitherCatchCancel)  #51 (line in Coconut source)
waitEither_ = lifted(_Async.waitEither_)  #52 (line in Coconut source)
waitBoth = lifted(_Async.waitBoth)  #53 (line in Coconut source)
link = lifted(_Async.link)  #54 (line in Coconut source)
link2 = lifted(_Async.link2)  #55 (line in Coconut source)

# (taking actions, in the arguments with these positions)
async_ = unlifted(_Async.async_, 0)  #58 (line in Coconut source)
asyncBound = unlifted(_Async.asyncBound, 0)  #59 (line in Coconut source)
asyncOn = unlifted(_Async.asyncOn, 1)  #60 (line in Coconut source)
withAsync = unlifted(_Async.withAsync, 0, 1)  #61 (line in Coconut source)
withAsyncBound = unlifted(_Async.withAsyncBound, 0, 1)  #62 (line in Coconut source)
withAsyncOn = unlifted(_Async.withAsyncOn, 1, 2)  #63 (line in Coconut source)
race = unlifted(_Async.race, 0, 1)  #64 (line in Coconut source)
race_ = unlifted(_Async.race_, 0, 1)  #65 (line in Coconut source)
concurrently = unlifted(_Async.concurrently, 0, 1)  #66 (line in Coconut source)
concurrently_ = unlifted(_Async.concurrently_, 0, 1)  #67 (line in Coconut source)
mapConcurrently = unlifted(_Async.mapConcurrently, 0)  #68 (line in Coconut source)
forConcurrently = unlifted(_Async.forConcurrently, 1)  #69 (line in Coconut source)
mapConcurrently_ = unlifted(_Async.mapConcurrently_, 0)  #70 (line in Coconut source)
forConcurrently_ = unlifted(_Async.forConcurrently_, 1)  #71 (line in Coconut source)
replicateConcurrently = unlifted(_Async.replicateConcurrently, 1)  #72 (line in Coconut source)
replicateConcurrently_ = unlifted(_Async.replicateConcurrently_, 1)  #73 (line in Coconut source)

# (taking functions that get another one, which runs an action unmasked)
asyncWithUnmask = _with_unmask(_Async.asyncWithUnmask, 0)  #76 (line in Coconut source)
asyncOnWithUnmask = _with_unmask(_Async.asyncOnWithUnmask, 1)  #77 (line in Coconut source)
withAsyncWithUnmask = _with_unmask(_Async.withAsyncWithUnmask, 0, 1)  #78 (line in Coconut source)
withAsyncOnWithUnmask = _with_unmask(_Async.withAsyncOnWithUnmask, 1, 2)  #79 (line in Coconut source)


# Pooled concurrency:


# (many of a program's threads are waiting, or in C, so it's worth having more
#  of them than there are processors, as Python's own thread pools do)
_pool_size = min(32, (_os.cpu_count() or 1) + 4)  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _pooled(size: int, actions: _coconut.typing.Iterable[T.Any]) -> IO[T.Any]:  #90 (line in Coconut source)
    """Runs all of the actions, giving a list of their results, in at most size threads."""  #91 (line in Coconut source)
    if size < 1:  #92 (line in Coconut source)
        raise ValueError(f"can't have a pool of {size} threads")  #93 (line in Coconut source)
    numbered = [*enumerate(actions),]  #94 (line in Coconut source)
    queue = iter(numbered)  #95 (line in Coconut source)
    lock = _Lock()  #96 (line in Coconut source)

    def next_job() -> T.Any:  #98 (line in Coconut source)
        with lock:  #99 (line in Coconut source)
            return next(queue, None)  #100 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_job, None, lambda: {"T": lambda: T})  #98 (line in Coconut source)


    @_coconut_tco  #102 (line in Coconut source)
    def work(done: T.Any=()) -> T.Any:  #102 (line in Coconut source)
        while True:  #102 (line in Coconut source)
            job = next_job()  #103 (line in Coconut source)
            if job is None:  #104 (line in Coconut source)
                return done  #104 (line in Coconut source)
            try:  #104 (line in Coconut source)
                _coconut_tre_check_0 = work is _coconut_recursive_func_0  #104 (line in Coconut source)
            except _coconut.NameError:  #104 (line in Coconut source)
                _coconut_tre_check_0 = False  #104 (line in Coconut source)
            if _coconut_tre_check_0:  #104 (line in Coconut source)
                (done,) = ((*done, (job[0], unIO(job[1]))),)  #104 (line in Coconut source)
                continue  #104 (line in Coconut source)
            else:  #104 (line in Coconut source)
                return _coconut_tail_call_of(work)((*done, (job[0], unIO(job[1]))))  #104 (line in Coconut source)
            return None  #102 (line in Coconut source)

    _coconut_recursive_func_0 = work  #102 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(work, None, lambda: {"T": lambda: T})  #102 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #106 (line in Coconut source)
        lambda results: [x for _, x in sorted(flatten(results), key=_coconut.operator.itemgetter((0)))],  #107 (line in Coconut source)
        _Async.replicateConcurrently(min(size, len(numbered)), IO(work)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pooled)  #90 (line in Coconut source)


@_coconut_tco  #111 (line in Coconut source)
def pooledMapConcurrentlyN(size: int, func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #111 (line in Coconut source)
    """
    pooledMapConcurrentlyN :: (MonadUnliftIO m, Traversable t) => Int -> (a -> m b) -> t a -> m (t b)
    -- mapConcurrently, with at most size threads
    """  #115 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: (fmap)(_coconut_partial(_refill, xs), _pooled(size, map(_coconut_base_compose(func, (run, 0, False)), toList(xs)))))  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrentlyN)  #111 (line in Coconut source)


@_coconut_tco  #119 (line in Coconut source)
def _refill(xs: T.Any, ys: T.Any) -> T.Any:  #119 (line in Coconut source)
    """xs with its elements replaced by ys."""  #120 (line in Coconut source)
    _coconut_where_new_0 = iter(ys)  #122 (line in Coconut source)


    if (isinstance)(xs, list):  #121 (line in Coconut source)
        return ys  #121 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(mapM(lambda _: IO(lambda: next(_coconut_where_new_0)), xs))  #121 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill)  #119 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def pooledMapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #125 (line in Coconut source)
    """
    pooledMapConcurrently :: (MonadUnliftIO m, Traversable t) => (a -> m b) -> t a -> m (t b)
    -- mapConcurrently, with a limited number of threads (in Haskell, as
    --  many as there are processors, and here a few more, as in Python's
    --  thread pools)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(_pool_size, func, xs)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrently)  #125 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def pooledMapConcurrentlyN_(size: int, func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #135 (line in Coconut source)
    """
    pooledMapConcurrentlyN_ :: (MonadUnliftIO m, Foldable f) => Int -> (a -> m b) -> f a -> m ()
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: (fmap)(const(()), _pooled(size, map(_coconut_base_compose(func, (run, 0, False)), toList(xs)))))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrentlyN_)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def pooledMapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #142 (line in Coconut source)
    """
    pooledMapConcurrently_ :: (MonadUnliftIO m, Foldable f) => (a -> m b) -> f a -> m ()
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(_pool_size, func, xs)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrently_)  #142 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def pooledForConcurrentlyN(size: int, xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #149 (line in Coconut source)
    """
    pooledForConcurrentlyN :: (MonadUnliftIO m, Traversable t) => Int -> t a -> (a -> m b) -> m (t b)
    """  #152 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(size, func, xs)  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrentlyN)  #149 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def pooledForConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #156 (line in Coconut source)
    """
    pooledForConcurrently :: (MonadUnliftIO m, Traversable t) => t a -> (a -> m b) -> m (t b)
    """  #159 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrently)(func, xs)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrently)  #156 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def pooledForConcurrentlyN_(size: int, xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #163 (line in Coconut source)
    """
    pooledForConcurrentlyN_ :: (MonadUnliftIO m, Foldable f) => Int -> f a -> (a -> m b) -> m ()
    """  #166 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(size, func, xs)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrentlyN_)  #163 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def pooledForConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #170 (line in Coconut source)
    """
    pooledForConcurrently_ :: (MonadUnliftIO m, Foldable f) => f a -> (a -> m b) -> m ()
    """  #173 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrently_)(func, xs)  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrently_)  #170 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def pooledReplicateConcurrentlyN(size: int, n: int, m: T.Any) -> T.Any:  #177 (line in Coconut source)
    """
    pooledReplicateConcurrentlyN :: MonadUnliftIO m => Int -> Int -> m a -> m [a]
    """  #180 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(size, const(m), [(),] * n)  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrentlyN)  #177 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def pooledReplicateConcurrently(n: int, m: T.Any) -> T.Any:  #184 (line in Coconut source)
    """
    pooledReplicateConcurrently :: MonadUnliftIO m => Int -> m a -> m [a]
    """  #187 (line in Coconut source)
    return _coconut_tail_call_of(pooledReplicateConcurrentlyN)(_pool_size, n, m)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrently)  #184 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def pooledReplicateConcurrentlyN_(size: int, n: int, m: T.Any) -> T.Any:  #191 (line in Coconut source)
    """
    pooledReplicateConcurrentlyN_ :: MonadUnliftIO m => Int -> Int -> m a -> m ()
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(size, const(m), [(),] * n)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrentlyN_)  #191 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def pooledReplicateConcurrently_(n: int, m: T.Any) -> T.Any:  #198 (line in Coconut source)
    """
    pooledReplicateConcurrently_ :: MonadUnliftIO m => Int -> m a -> m ()
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(pooledReplicateConcurrentlyN_)(_pool_size, n, m)  #202 (line in Coconut source)


# Applicatives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrently_)  #198 (line in Coconut source)


class Concurrently(_coconut.typing.NamedTuple("Concurrently", [("runConcurrently", 'T.Any')]), Wrapper):  #208 (line in Coconut source)
    """
    newtype Concurrently m a = Concurrently {runConcurrently :: m a}
    -- an Applicative that runs both sides at once, and an Alternative that
    --  races them (Conc does the same with fewer threads)
    """  #213 (line in Coconut source)
    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #208 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        runConcurrently: T.Any  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Concurrently:  #214 (line in Coconut source)
        return Concurrently(fmap(func, self.runConcurrently))  #214 (line in Coconut source)


    @staticmethod  #216 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #217 (line in Coconut source)
        return Concurrently(pure(x))  #217 (line in Coconut source)


    def __ap__(self, other: Concurrently) -> Concurrently:  #219 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #220 (line in Coconut source)
        else:  #220 (line in Coconut source)
            @_coconut_tco  #220 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #220 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
                _coconut_match_check_0 = False  #220 (line in Coconut source)
                if TYPE_CHECKING:  #220 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #220 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #220 (line in Coconut source)
                    f = _coconut_sentinel  #220 (line in Coconut source)
                    x = _coconut_sentinel  #220 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #220 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #220 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
                if _coconut_match_args_len == 1:  #220 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #220 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #220 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_0[0]  #220 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_0[1]  #220 (line in Coconut source)
                        if not _coconut_match_kwargs:  #220 (line in Coconut source)
                            _coconut_match_check_0 = True  #220 (line in Coconut source)
                if _coconut_match_check_0:  #220 (line in Coconut source)
                    f = _coconut_match_set_name_f  #220 (line in Coconut source)
                    x = _coconut_match_set_name_x  #220 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #220 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #220 (line in Coconut source)
                if _coconut_match_check_0 is False:  #220 (line in Coconut source)
                    raise _coconut_FunctionMatchError('Concurrently(concurrently(self.runConcurrently, other.runConcurrently) |> fmap$(def ((f, x)) => f(x)))', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #220 (line in Coconut source)

        return Concurrently((fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0), concurrently(self.runConcurrently, other.runConcurrently)))  #220 (line in Coconut source)


    def __alt__(self, other: Concurrently) -> Concurrently:  #222 (line in Coconut source)
        return Concurrently((fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #223 (line in Coconut source)


    @_coconut_tco  #225 (line in Coconut source)
    def __mappend__(self, other: Concurrently) -> Concurrently:  #225 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #225 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConcurrently',))  #225 (line in Coconut source)

runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #228 (line in Coconut source)


class ConcException(Exception):  #231 (line in Coconut source)
    """
    data ConcException = EmptyWithNoAlternative
    -- what running an empty Conc throws, if there's nothing else to run
    """  #235 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #238 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Conc: 'Conc[_coconut.typing.Any]'  #238 (line in Coconut source)
class _coconut_union_Conc(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #238 (line in Coconut source)
    """
    data Conc m a
    -- some actions to run concurrently: an Applicative that runs both sides
    --  at once, and an Alternative that goes with the side that finishes
    --  first (and cancels the other). It's only once it runs, with runConc,
    --  that any threads start, one for each action
    """  #245 (line in Coconut source)
    __slots__ = ()  #238 (line in Coconut source)
    if TYPE_CHECKING:  #238 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Conc[_coconut.typing.Any]], ...]]'  #238 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Conc[_coconut.typing.Any]]]'  #238 (line in Coconut source)
    else:  #238 (line in Coconut source)
        _coconut_union_variants = ('_Action', '_Pure', '_Ap', '_Alt', '_Empty')  #238 (line in Coconut source)

    def __fmap__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #252 (line in Coconut source)
        return _Ap(_Pure(func), self)  #252 (line in Coconut source)


    @staticmethod  #254 (line in Coconut source)
    def __pure__(x: T.Any) -> Conc[T.Any]:  #255 (line in Coconut source)
        return _Pure(x)  #255 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #257 (line in Coconut source)
        return _Ap(self, other)  #257 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #259 (line in Coconut source)
        return _Alt(self, other)  #259 (line in Coconut source)


    @staticmethod  #261 (line in Coconut source)
    def __empty__() -> Conc[T.Any]:  #262 (line in Coconut source)
        return _Empty()  #262 (line in Coconut source)


    @_coconut_tco  #264 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #264 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(mappend, self, other)  #264 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #238 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Conc'))(_coconut_union_Conc)  #238 (line in Coconut source)
if TYPE_CHECKING:  #246 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #246 (line in Coconut source)
        __match_args__ = ('m',)  #246 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any]':  #246 (line in Coconut source)
            raise _coconut.NotImplementedError()  #246 (line in Coconut source)
        @_coconut.property  #246 (line in Coconut source)
        def m(self) -> 'T.Any':  #246 (line in Coconut source)
            raise _coconut.NotImplementedError()  #246 (line in Coconut source)
else:  #246 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #246 (line in Coconut source)
        __slots__ = ()  #246 (line in Coconut source)
class _Action(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Action[_coconut_typevar_A_0], _coconut.union_variant):  #246 (line in Coconut source)
    __slots__ = ()  #246 (line in Coconut source)
    _coconut_is_data = True  #246 (line in Coconut source)
    __match_args__ = ('m',)  #246 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #246 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #246 (line in Coconut source)
    def __eq__(self, other):  #246 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #246 (line in Coconut source)
    def __hash__(self):  #246 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #246 (line in Coconut source)
    if not TYPE_CHECKING:  #246 (line in Coconut source)
        m: T.Any  #246 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #246 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #246 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #246 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #246 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #246 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #246 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #246 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #246 (line in Coconut source)
if TYPE_CHECKING:  #247 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #247 (line in Coconut source)
        __match_args__ = ('x',)  #247 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #247 (line in Coconut source)
            raise _coconut.NotImplementedError()  #247 (line in Coconut source)
        @_coconut.property  #247 (line in Coconut source)
        def x(self) -> 'T.Any':  #247 (line in Coconut source)
            raise _coconut.NotImplementedError()  #247 (line in Coconut source)
else:  #247 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #247 (line in Coconut source)
        __slots__ = ()  #247 (line in Coconut source)
class _Pure(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant):  #247 (line in Coconut source)
    __slots__ = ()  #247 (line in Coconut source)
    _coconut_is_data = True  #247 (line in Coconut source)
    __match_args__ = ('x',)  #247 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #247 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #247 (line in Coconut source)
    def __eq__(self, other):  #247 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #247 (line in Coconut source)
    def __hash__(self):  #247 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #247 (line in Coconut source)
    if not TYPE_CHECKING:  #247 (line in Coconut source)
        x: T.Any  #247 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #247 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #247 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #247 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #247 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #247 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #247 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #247 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #247 (line in Coconut source)
if TYPE_CHECKING:  #248 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #248 (line in Coconut source)
        __match_args__ = ('func', 'arg')  #248 (line in Coconut source)
        def __new__(cls, func: 'T.Any', arg: 'T.Any') -> '_Ap[_coconut.typing.Any]':  #248 (line in Coconut source)
            raise _coconut.NotImplementedError()  #248 (line in Coconut source)
        @_coconut.property  #248 (line in Coconut source)
        def func(self) -> 'T.Any':  #248 (line in Coconut source)
            raise _coconut.NotImplementedError()  #248 (line in Coconut source)
        @_coconut.property  #248 (line in Coconut source)
        def arg(self) -> 'T.Any':  #248 (line in Coconut source)
            raise _coconut.NotImplementedError()  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.NamedTuple("_Ap", [("func", 'T.Any'), ("arg", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #248 (line in Coconut source)
        __slots__ = ()  #248 (line in Coconut source)
class _Ap(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Ap[_coconut_typevar_A_0], _coconut.union_variant):  #248 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    _coconut_is_data = True  #248 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #248 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #248 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #248 (line in Coconut source)
    def __eq__(self, other):  #248 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #248 (line in Coconut source)
    def __hash__(self):  #248 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #248 (line in Coconut source)
    if not TYPE_CHECKING:  #248 (line in Coconut source)
        func: T.Any  #248 (line in Coconut source)
        arg: T.Any  #248 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #248 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #248 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #248 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #248 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #248 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #248 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #248 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #248 (line in Coconut source)
if TYPE_CHECKING:  #249 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #249 (line in Coconut source)
        __match_args__ = ('left', 'right')  #249 (line in Coconut source)
        def __new__(cls, left: 'T.Any', right: 'T.Any') -> '_Alt[_coconut.typing.Any]':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
        @_coconut.property  #249 (line in Coconut source)
        def left(self) -> 'T.Any':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
        @_coconut.property  #249 (line in Coconut source)
        def right(self) -> 'T.Any':  #249 (line in Coconut source)
            raise _coconut.NotImplementedError()  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.NamedTuple("_Alt", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #249 (line in Coconut source)
        __slots__ = ()  #249 (line in Coconut source)
class _Alt(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant):  #249 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    _coconut_is_data = True  #249 (line in Coconut source)
    __match_args__ = ('left', 'right')  #249 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #249 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #249 (line in Coconut source)
    def __eq__(self, other):  #249 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #249 (line in Coconut source)
    def __hash__(self):  #249 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #249 (line in Coconut source)
    if not TYPE_CHECKING:  #249 (line in Coconut source)
        left: T.Any  #249 (line in Coconut source)
        right: T.Any  #249 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #249 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #249 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #249 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #249 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #249 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #249 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #249 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #249 (line in Coconut source)
class _Empty(_coconut_union_Conc[_coconut_typevar_A_0], _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #250 (line in Coconut source)
    __slots__ = ()  #250 (line in Coconut source)
    _coconut_is_data = True  #250 (line in Coconut source)
    __match_args__ = ()  #250 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #250 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #250 (line in Coconut source)
    def __eq__(self, other):  #250 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #250 (line in Coconut source)
    def __hash__(self):  #250 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #250 (line in Coconut source)
    if not TYPE_CHECKING:  #250 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #250 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #250 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #250 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #250 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #250 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #250 (line in Coconut source)

if TYPE_CHECKING:  #238 (line in Coconut source)
    Conc = _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]]  #238 (line in Coconut source)
else:  #238 (line in Coconut source)
    _coconut_union_Conc.__union_variants__ = (_Action, _Pure, _Ap, _Alt, _Empty)  #238 (line in Coconut source)
    _coconut_union_Conc.__union__ = _coconut_union_Conc  #238 (line in Coconut source)
    Conc = _coconut_union_Conc  #238 (line in Coconut source)

def conc(m: T.Any) -> Conc[T.Any]:  #267 (line in Coconut source)
    """
    conc :: m a -> Conc m a
    """  #270 (line in Coconut source)
    return _Action(m)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conc)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def runConc(actions: Conc[T.Any]) -> T.Any:  #274 (line in Coconut source)
    """
    runConc :: MonadUnliftIO m => Conc m a -> m a
    """  #277 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: _run_flat(*_flat(run, actions)))  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConc)  #274 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def _unmasked(io: IO[T.Any]) -> IO[T.Any]:  #281 (line in Coconut source)
    """Runs io, which has a thread of its own, so that it can be cancelled, whatever this thread's masking state."""  #282 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _with_mask(Unmasked(), lambda: unIO(io)))  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unmasked)  #281 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _run_flat(ios: T.Tuple[IO[T.Any], ...], result: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]) -> IO[T.Any]:  #286 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(result, _Async.mapConcurrently(_unmasked, ios) if len(ios) > 1 else mapM(ident, ios))  #287 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_flat)  #286 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    def _flat(run: _coconut.typing.Callable[[T.Any], T.Any], actions: Conc[T.Any]) -> (_coconut.typing.Tuple[T.Tuple[IO[T.Any], ...], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]]):  #290 (line in Coconut source)
        """All of the actions that need to run, and a function that gets the result from all of theirs."""  #290 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    @_coconut_match_params('0 run, actions', {"run": '_coconut.typing.Callable[[T.Any], T.Any]', "actions": 'Conc[T.Any]', "return": '(_coconut.typing.Tuple[T.Tuple[IO[T.Any], ...], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]])'})  #290 (line in Coconut source)
    def _flat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)
        """All of the actions that need to run, and a function that gets the result from all of theirs."""  #290 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        if TYPE_CHECKING:  #290 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #290 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_1:  #293 (line in Coconut source)
            if TYPE_CHECKING:  #293 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #293 (line in Coconut source)
                _coconut_match_set_name_m = _coconut_sentinel  #293 (line in Coconut source)
                run = _coconut_sentinel  #293 (line in Coconut source)
                m = _coconut_sentinel  #293 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #293 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #293 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Action):  #293 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Action and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _Action, '_Action', 1)  #293 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_2[0]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_1 = True  #293 (line in Coconut source)
            if _coconut_match_check_1:  #293 (line in Coconut source)
                run = _coconut_match_set_name_run  #293 (line in Coconut source)
                m = _coconut_match_set_name_m  #293 (line in Coconut source)

                return (run(m),), _coconut.operator.itemgetter((0))  #293 (line in Coconut source)

        if not _coconut_match_check_1:  #294 (line in Coconut source)
            if TYPE_CHECKING:  #294 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #294 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #294 (line in Coconut source)
                x = _coconut_sentinel  #294 (line in Coconut source)
            if _coconut_match_args_len == 2:  #294 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Pure):  #294 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Pure and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, _Pure, '_Pure', 1)  #294 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #294 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_1 = True  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                x = _coconut_match_set_name_x  #294 (line in Coconut source)

                return (), lambda _: x  #294 (line in Coconut source)

        if not _coconut_match_check_1:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #295 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_sentinel  #295 (line in Coconut source)
                _coconut_match_set_name_arg = _coconut_sentinel  #295 (line in Coconut source)
                run = _coconut_sentinel  #295 (line in Coconut source)
                func = _coconut_sentinel  #295 (line in Coconut source)
                arg = _coconut_sentinel  #295 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #295 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #295 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #295 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _Ap):  #295 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Ap and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Ap, '_Ap', 2)  #295 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #295 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6[0]  #295 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_6[1]  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_1 = True  #295 (line in Coconut source)
            if _coconut_match_check_1:  #295 (line in Coconut source)
                run = _coconut_match_set_name_run  #295 (line in Coconut source)
                func = _coconut_match_set_name_func  #295 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #295 (line in Coconut source)

                _coconut_where_func_ios_0, _coconut_where_func_of_0 = _flat(run, func)  #296 (line in Coconut source)
                _coconut_where_arg_ios_0, _coconut_where_arg_of_0 = _flat(run, arg)  #297 (line in Coconut source)
                return (_coconut_where_func_ios_0 + _coconut_where_arg_ios_0), lambda xs: _coconut_where_func_of_0(xs[:len(_coconut_where_func_ios_0)])(_coconut_where_arg_of_0(xs[len(_coconut_where_func_ios_0):]))  #295 (line in Coconut source)


        if not _coconut_match_check_1:  #298 (line in Coconut source)
            if TYPE_CHECKING:  #298 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #298 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_sentinel  #298 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_sentinel  #298 (line in Coconut source)
                run = _coconut_sentinel  #298 (line in Coconut source)
                actions = _coconut_sentinel  #298 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("actions" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #298 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actions")  #298 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_7  #298 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_match_temp_8  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_1 = True  #298 (line in Coconut source)
            if _coconut_match_check_1:  #298 (line in Coconut source)
                run = _coconut_match_set_name_run  #298 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #298 (line in Coconut source)

                _coconut_where_first_0, *_coconut_where_options_0 = [_run_flat(*_flat(run, option)) for option in _options(actions)] or [  #299 (line in Coconut source)
                    throwIO(EmptyWithNoAlternative),]  #300 (line in Coconut source)


                return (reduce(lambda a, b: fmap(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), _Async.race(_unmasked(a), _unmasked(b))), _coconut_where_options_0, _coconut_where_first_0),), _coconut.operator.itemgetter((0))  #298 (line in Coconut source)


        if _coconut_match_check_1 is False:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flat:', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




if TYPE_CHECKING:  #304 (line in Coconut source)
    def _options(actions: Conc[T.Any]) -> T.Tuple[Conc[T.Any], ...]:  #304 (line in Coconut source)
        """The alternatives that aren't empty."""  #304 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #304 (line in Coconut source)
else:  #304 (line in Coconut source)
    @_coconut_match_params('0 actions', {"actions": 'Conc[T.Any]', "return": 'T.Tuple[Conc[T.Any], ...]'})  #304 (line in Coconut source)
    def _options(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #304 (line in Coconut source)
        """The alternatives that aren't empty."""  #304 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #304 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #304 (line in Coconut source)

        if TYPE_CHECKING:  #304 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #304 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #304 (line in Coconut source)
        if not _coconut_match_check_2:  #307 (line in Coconut source)
            if TYPE_CHECKING:  #307 (line in Coconut source)
                _coconut_match_set_name_left = _coconut_sentinel  #307 (line in Coconut source)
                _coconut_match_set_name_right = _coconut_sentinel  #307 (line in Coconut source)
                left = _coconut_sentinel  #307 (line in Coconut source)
                right = _coconut_sentinel  #307 (line in Coconut source)
            if _coconut_match_args_len == 1:  #307 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Alt):  #307 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Alt and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, _Alt, '_Alt', 2)  #307 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #307 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_10[0]  #307 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_10[1]  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_2 = True  #307 (line in Coconut source)
            if _coconut_match_check_2:  #307 (line in Coconut source)
                left = _coconut_match_set_name_left  #307 (line in Coconut source)
                right = _coconut_match_set_name_right  #307 (line in Coconut source)

                return _options(left) + _options(right)  #307 (line in Coconut source)

        if not _coconut_match_check_2:  #308 (line in Coconut source)
            if TYPE_CHECKING:  #308 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #308 (line in Coconut source)
            if _coconut_match_args_len == 1:  #308 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Empty):  #308 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Empty and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, _Empty, '_Empty', 0)  #308 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_2 = True  #308 (line in Coconut source)
            if _coconut_match_check_2:  #308 (line in Coconut source)

                return ()  #308 (line in Coconut source)

        if not _coconut_match_check_2:  #309 (line in Coconut source)
            if TYPE_CHECKING:  #309 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #309 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_sentinel  #309 (line in Coconut source)
                actions = _coconut_sentinel  #309 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("actions" in _coconut_match_kwargs)):  #309 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("actions")  #309 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_match_temp_13  #309 (line in Coconut source)
                if not _coconut_match_kwargs:  #309 (line in Coconut source)
                    _coconut_match_check_2 = True  #309 (line in Coconut source)
            if _coconut_match_check_2:  #309 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #309 (line in Coconut source)

                return (actions,)  #309 (line in Coconut source)



        if _coconut_match_check_2 is False:  #304 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _options:', _coconut_match_args, _coconut_match_kwargs)  #304 (line in Coconut source)




EmptyWithNoAlternative = ConcException("empty, with no alternative")  #312 (line in Coconut source)


__all__ = [  #315 (line in Coconut source)
    "Async",  #316 (line in Coconut source)
    "async_",  #317 (line in Coconut source)
    "asyncBound",  #318 (line in Coconut source)
    "asyncOn",  #319 (line in Coconut source)
    "withAsync",  #320 (line in Coconut source)
    "withAsyncBound",  #321 (line in Coconut source)
    "withAsyncOn",  #322 (line in Coconut source)
    "wait",  #323 (line in Coconut source)
    "poll",  #324 (line in Coconut source)
    "waitCatch",  #325 (line in Coconut source)
    "cancel",  #326 (line in Coconut source)
    "uninterruptibleCancel",  #327 (line in Coconut source)
    "cancelWith",  #328 (line in Coconut source)
    "asyncThreadId",  #329 (line in Coconut source)
    "waitSTM",  #330 (line in Coconut source)
    "pollSTM",  #331 (line in Coconut source)
    "waitCatchSTM",  #332 (line in Coconut source)
    "waitAny",  #333 (line in Coconut source)
    "waitAnyCatch",  #334 (line in Coconut source)
    "waitAnyCancel",  #335 (line in Coconut source)
    "waitAnyCatchCancel",  #336 (line in Coconut source)
    "waitEither",  #337 (line in Coconut source)
    "waitEitherCatch",  #338 (line in Coconut source)
    "waitEitherCancel",  #339 (line in Coconut source)
    "waitEitherCatchCancel",  #340 (line in Coconut source)
    "waitEither_",  #341 (line in Coconut source)
    "waitBoth",  #342 (line in Coconut source)
    "waitAnySTM",  #343 (line in Coconut source)
    "waitAnyCatchSTM",  #344 (line in Coconut source)
    "waitEitherSTM",  #345 (line in Coconut source)
    "waitEitherCatchSTM",  #346 (line in Coconut source)
    "waitEitherSTM_",  #347 (line in Coconut source)
    "waitBothSTM",  #348 (line in Coconut source)
    "link",  #349 (line in Coconut source)
    "link2",  #350 (line in Coconut source)
    "race",  #351 (line in Coconut source)
    "race_",  #352 (line in Coconut source)
    "concurrently",  #353 (line in Coconut source)
    "concurrently_",  #354 (line in Coconut source)
    "mapConcurrently",  #355 (line in Coconut source)
    "forConcurrently",  #356 (line in Coconut source)
    "mapConcurrently_",  #357 (line in Coconut source)
    "forConcurrently_",  #358 (line in Coconut source)
    "replicateConcurrently",  #359 (line in Coconut source)
    "replicateConcurrently_",  #360 (line in Coconut source)
    "AsyncCancelled",  #361 (line in Coconut source)
    "pooledMapConcurrentlyN",  #362 (line in Coconut source)
    "pooledMapConcurrently",  #363 (line in Coconut source)
    "pooledMapConcurrentlyN_",  #364 (line in Coconut source)
    "pooledMapConcurrently_",  #365 (line in Coconut source)
    "pooledForConcurrentlyN",  #366 (line in Coconut source)
    "pooledForConcurrently",  #367 (line in Coconut source)
    "pooledForConcurrentlyN_",  #368 (line in Coconut source)
    "pooledForConcurrently_",  #369 (line in Coconut source)
    "pooledReplicateConcurrentlyN",  #370 (line in Coconut source)
    "pooledReplicateConcurrently",  #371 (line in Coconut source)
    "pooledReplicateConcurrentlyN_",  #372 (line in Coconut source)
    "pooledReplicateConcurrently_",  #373 (line in Coconut source)
    "Concurrently",  #374 (line in Coconut source)
    "ConcException",  #375 (line in Coconut source)
    "Conc",  #376 (line in Coconut source)
    "conc",  #377 (line in Coconut source)
    "runConc",  #378 (line in Coconut source)
    "asyncWithUnmask",  #379 (line in Coconut source)
    "asyncOnWithUnmask",  #380 (line in Coconut source)
    "withAsyncWithUnmask",  #381 (line in Coconut source)
    "withAsyncOnWithUnmask",  #382 (line in Coconut source)
    "runConcurrently",  #383 (line in Coconut source)
    "EmptyWithNoAlternative"]  #384 (line in Coconut source)
