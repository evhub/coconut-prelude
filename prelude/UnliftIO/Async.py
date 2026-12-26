#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8953aece

# Compiled with Coconut version 3.4.0-post_dev75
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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
    return _coconut_tail_call_of(withRunInIO)(  #116 (line in Coconut source)
        lambda run: (fmap)(_coconut_partial(_refill, xs), _pooled(size, map(_coconut_base_compose(func, (run, 0, False)), toList(xs)))))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrentlyN)  #111 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _refill(xs: T.Any, ys: T.Any) -> T.Any:  #121 (line in Coconut source)
    """xs with its elements replaced by ys."""  #122 (line in Coconut source)
    _coconut_where_new_0 = iter(ys)  #124 (line in Coconut source)


    if (isinstance)(xs, list):  #123 (line in Coconut source)
        return ys  #123 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(mapM(lambda _: IO(lambda: next(_coconut_where_new_0)), xs))  #123 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill)  #121 (line in Coconut source)


@_coconut_tco  #127 (line in Coconut source)
def pooledMapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #127 (line in Coconut source)
    """
    pooledMapConcurrently :: (MonadUnliftIO m, Traversable t) => (a -> m b) -> t a -> m (t b)
    -- mapConcurrently, with a limited number of threads (in Haskell, as
    --  many as there are processors, and here a few more, as in Python's
    --  thread pools)
    """  #133 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(_pool_size, func, xs)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrently)  #127 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def pooledMapConcurrentlyN_(size: int, func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #137 (line in Coconut source)
    """
    pooledMapConcurrentlyN_ :: (MonadUnliftIO m, Foldable f) => Int -> (a -> m b) -> f a -> m ()
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: (fmap)(const(()), _pooled(size, map(_coconut_base_compose(func, (run, 0, False)), toList(xs)))))  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrentlyN_)  #137 (line in Coconut source)


@_coconut_tco  #144 (line in Coconut source)
def pooledMapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #144 (line in Coconut source)
    """
    pooledMapConcurrently_ :: (MonadUnliftIO m, Foldable f) => (a -> m b) -> f a -> m ()
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(_pool_size, func, xs)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrently_)  #144 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def pooledForConcurrentlyN(size: int, xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #151 (line in Coconut source)
    """
    pooledForConcurrentlyN :: (MonadUnliftIO m, Traversable t) => Int -> t a -> (a -> m b) -> m (t b)
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(size, func, xs)  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrentlyN)  #151 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def pooledForConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #158 (line in Coconut source)
    """
    pooledForConcurrently :: (MonadUnliftIO m, Traversable t) => t a -> (a -> m b) -> m (t b)
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrently)(func, xs)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrently)  #158 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def pooledForConcurrentlyN_(size: int, xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #165 (line in Coconut source)
    """
    pooledForConcurrentlyN_ :: (MonadUnliftIO m, Foldable f) => Int -> f a -> (a -> m b) -> m ()
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(size, func, xs)  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrentlyN_)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def pooledForConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #172 (line in Coconut source)
    """
    pooledForConcurrently_ :: (MonadUnliftIO m, Foldable f) => f a -> (a -> m b) -> m ()
    """  #175 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrently_)(func, xs)  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrently_)  #172 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def pooledReplicateConcurrentlyN(size: int, n: int, m: T.Any) -> T.Any:  #179 (line in Coconut source)
    """
    pooledReplicateConcurrentlyN :: MonadUnliftIO m => Int -> Int -> m a -> m [a]
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(size, const(m), [(),] * n)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrentlyN)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def pooledReplicateConcurrently(n: int, m: T.Any) -> T.Any:  #186 (line in Coconut source)
    """
    pooledReplicateConcurrently :: MonadUnliftIO m => Int -> m a -> m [a]
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(pooledReplicateConcurrentlyN)(_pool_size, n, m)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrently)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def pooledReplicateConcurrentlyN_(size: int, n: int, m: T.Any) -> T.Any:  #193 (line in Coconut source)
    """
    pooledReplicateConcurrentlyN_ :: MonadUnliftIO m => Int -> Int -> m a -> m ()
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(size, const(m), [(),] * n)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrentlyN_)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def pooledReplicateConcurrently_(n: int, m: T.Any) -> T.Any:  #200 (line in Coconut source)
    """
    pooledReplicateConcurrently_ :: MonadUnliftIO m => Int -> m a -> m ()
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(pooledReplicateConcurrentlyN_)(_pool_size, n, m)  #204 (line in Coconut source)


# Applicatives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrently_)  #200 (line in Coconut source)


class Concurrently(_coconut.NamedTuple("Concurrently", [("runConcurrently", 'T.Any')]), Wrapper):  #210 (line in Coconut source)
    """
    newtype Concurrently m a = Concurrently {runConcurrently :: m a}
    -- an Applicative that runs both sides at once, and an Alternative that
    --  races them (Conc does the same with fewer threads)
    """  #215 (line in Coconut source)

    __slots__ = ()  #210 (line in Coconut source)
    _coconut_is_data = True  #210 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #210 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #210 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #210 (line in Coconut source)
    def __eq__(self, other):  #210 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #210 (line in Coconut source)
    def __hash__(self):  #210 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #210 (line in Coconut source)
    if not TYPE_CHECKING:  #210 (line in Coconut source)
        runConcurrently: T.Any  #210 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #210 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #210 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #210 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #210 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #210 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #210 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #210 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Concurrently:  #217 (line in Coconut source)
        return Concurrently(  #217 (line in Coconut source)
            fmap(func, self.runConcurrently))  #218 (line in Coconut source)


    @staticmethod  #221 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #222 (line in Coconut source)
        return Concurrently(pure(x))  #222 (line in Coconut source)


    def __ap__(self, other: Concurrently) -> Concurrently:  #224 (line in Coconut source)
        if TYPE_CHECKING:  #225 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #227 (line in Coconut source)
        else:  #225 (line in Coconut source)
            @_coconut_tco  #225 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #225 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #225 (line in Coconut source)
                if TYPE_CHECKING:  #225 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut_sentinel  #225 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_sentinel  #225 (line in Coconut source)
                    f = _coconut_sentinel  #225 (line in Coconut source)
                    x = _coconut_sentinel  #225 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #225 (line in Coconut source)
                if _coconut_match_first_arg is not _coconut_sentinel:  #225 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #225 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #225 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #225 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #225 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #225 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0[0]  #225 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #225 (line in Coconut source)
                if _coconut_match_kwargs:  #225 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #225 (line in Coconut source)
                f = _coconut_match_set_name_f  #225 (line in Coconut source)
                x = _coconut_match_set_name_x  #225 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #225 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #225 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #227 (line in Coconut source)

        return Concurrently(  #225 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #227 (line in Coconut source)
            concurrently(self.runConcurrently, other.runConcurrently)))  #226 (line in Coconut source)


    def __alt__(self, other: Concurrently) -> Concurrently:  #230 (line in Coconut source)
        return Concurrently((fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #231 (line in Coconut source)


    @_coconut_tco  #233 (line in Coconut source)
    def __mappend__(self, other: Concurrently) -> Concurrently:  #233 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #233 (line in Coconut source)
            mappend, self, other)  #234 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConcurrently',))  #233 (line in Coconut source)

runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #238 (line in Coconut source)


class ConcException(Exception):  #241 (line in Coconut source)
    """
    data ConcException = EmptyWithNoAlternative
    -- what running an empty Conc throws, if there's nothing else to run
    """  #245 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #248 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Conc: 'Conc[_coconut.typing.Any]'  #248 (line in Coconut source)
class _coconut_union_Conc(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #248 (line in Coconut source)
    """
    data Conc m a
    -- some actions to run concurrently: an Applicative that runs both sides
    --  at once, and an Alternative that goes with the side that finishes
    --  first (and cancels the other). It's only once it runs, with runConc,
    --  that any threads start, one for each action
    """  #255 (line in Coconut source)
    __slots__ = ()  #248 (line in Coconut source)
    if TYPE_CHECKING:  #248 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Conc[_coconut.typing.Any]], ...]]'  #248 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Conc[_coconut.typing.Any]]]'  #248 (line in Coconut source)
    else:  #248 (line in Coconut source)
        _coconut_union_variants = ('_Action', '_Pure', '_Ap', '_Alt', '_Empty')  #248 (line in Coconut source)

    def __fmap__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #262 (line in Coconut source)
        return _Ap(_Pure(func), self)  #262 (line in Coconut source)


    @staticmethod  #264 (line in Coconut source)
    def __pure__(x: T.Any) -> Conc[T.Any]:  #265 (line in Coconut source)
        return _Pure(x)  #265 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #267 (line in Coconut source)
        return _Ap(self, other)  #267 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #269 (line in Coconut source)
        return _Alt(self, other)  #269 (line in Coconut source)


    @staticmethod  #271 (line in Coconut source)
    def __empty__() -> Conc[T.Any]:  #272 (line in Coconut source)
        return _Empty()  #272 (line in Coconut source)


    @_coconut_tco  #274 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #274 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #274 (line in Coconut source)
            mappend, self, other)  #275 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #248 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Conc = _coconut.class_named(_coconut_py_str('Conc'))(_coconut_union_Conc)  #248 (line in Coconut source)
if TYPE_CHECKING:  #256 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #256 (line in Coconut source)
        __match_args__ = ('m',)  #256 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any]':  #256 (line in Coconut source)
            raise _coconut.NotImplementedError()  #256 (line in Coconut source)
        @_coconut.property  #256 (line in Coconut source)
        def m(self) -> 'T.Any':  #256 (line in Coconut source)
            raise _coconut.NotImplementedError()  #256 (line in Coconut source)
else:  #256 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #256 (line in Coconut source)
        __slots__ = ()  #256 (line in Coconut source)
class _Action(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Action[_coconut_typevar_A_0], _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('m',)  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        m: T.Any  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #256 (line in Coconut source)
if TYPE_CHECKING:  #257 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #257 (line in Coconut source)
        __match_args__ = ('x',)  #257 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #257 (line in Coconut source)
            raise _coconut.NotImplementedError()  #257 (line in Coconut source)
        @_coconut.property  #257 (line in Coconut source)
        def x(self) -> 'T.Any':  #257 (line in Coconut source)
            raise _coconut.NotImplementedError()  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #257 (line in Coconut source)
        __slots__ = ()  #257 (line in Coconut source)
class _Pure(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('x',)  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        x: T.Any  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #257 (line in Coconut source)
if TYPE_CHECKING:  #258 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #258 (line in Coconut source)
        __match_args__ = ('func', 'arg')  #258 (line in Coconut source)
        def __new__(cls, func: 'T.Any', arg: 'T.Any') -> '_Ap[_coconut.typing.Any]':  #258 (line in Coconut source)
            raise _coconut.NotImplementedError()  #258 (line in Coconut source)
        @_coconut.property  #258 (line in Coconut source)
        def func(self) -> 'T.Any':  #258 (line in Coconut source)
            raise _coconut.NotImplementedError()  #258 (line in Coconut source)
        @_coconut.property  #258 (line in Coconut source)
        def arg(self) -> 'T.Any':  #258 (line in Coconut source)
            raise _coconut.NotImplementedError()  #258 (line in Coconut source)
else:  #258 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.NamedTuple("_Ap", [("func", 'T.Any'), ("arg", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #258 (line in Coconut source)
        __slots__ = ()  #258 (line in Coconut source)
class _Ap(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Ap[_coconut_typevar_A_0], _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        func: T.Any  #258 (line in Coconut source)
        arg: T.Any  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #258 (line in Coconut source)
if TYPE_CHECKING:  #259 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #259 (line in Coconut source)
        __match_args__ = ('left', 'right')  #259 (line in Coconut source)
        def __new__(cls, left: 'T.Any', right: 'T.Any') -> '_Alt[_coconut.typing.Any]':  #259 (line in Coconut source)
            raise _coconut.NotImplementedError()  #259 (line in Coconut source)
        @_coconut.property  #259 (line in Coconut source)
        def left(self) -> 'T.Any':  #259 (line in Coconut source)
            raise _coconut.NotImplementedError()  #259 (line in Coconut source)
        @_coconut.property  #259 (line in Coconut source)
        def right(self) -> 'T.Any':  #259 (line in Coconut source)
            raise _coconut.NotImplementedError()  #259 (line in Coconut source)
else:  #259 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.NamedTuple("_Alt", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #259 (line in Coconut source)
        __slots__ = ()  #259 (line in Coconut source)
class _Alt(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('left', 'right')  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        left: T.Any  #259 (line in Coconut source)
        right: T.Any  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #259 (line in Coconut source)
class _Empty(_coconut_union_Conc[_coconut_typevar_A_0], _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ()  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)

if TYPE_CHECKING:  #248 (line in Coconut source)
    Conc = _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]]  #248 (line in Coconut source)
else:  #248 (line in Coconut source)
    _coconut_union_Conc.__union_variants__ = (_Action, _Pure, _Ap, _Alt, _Empty)  #248 (line in Coconut source)
    _coconut_union_Conc.__union__ = _coconut_union_Conc  #248 (line in Coconut source)
    Conc = _coconut_union_Conc  #248 (line in Coconut source)

def conc(m: T.Any) -> Conc[T.Any]:  #279 (line in Coconut source)
    """
    conc :: m a -> Conc m a
    """  #282 (line in Coconut source)
    return _Action(m)  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conc)  #279 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def runConc(actions: Conc[T.Any]) -> T.Any:  #286 (line in Coconut source)
    """
    runConc :: MonadUnliftIO m => Conc m a -> m a
    """  #289 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: _run_flat(*_flat(run, actions)))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConc)  #286 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def _unmasked(io: IO[T.Any]) -> IO[T.Any]:  #293 (line in Coconut source)
    """Runs io, which has a thread of its own, so that it can be cancelled, whatever this thread's masking state."""  #294 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _with_mask(Unmasked(), lambda: unIO(io)))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unmasked)  #293 (line in Coconut source)


@_coconut_tco  #298 (line in Coconut source)
def _run_flat(ios: T.Tuple[IO[T.Any], ...], result: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]) -> IO[T.Any]:  #298 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #299 (line in Coconut source)
        result,  #300 (line in Coconut source)
        _Async.mapConcurrently(_unmasked, ios) if len(ios) > 1 else mapM(ident, ios))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_flat)  #298 (line in Coconut source)


if TYPE_CHECKING:  #305 (line in Coconut source)
    def _flat(run: _coconut.typing.Callable[[T.Any], T.Any], actions: Conc[T.Any]) -> (_coconut.typing.Tuple[T.Tuple[IO[T.Any], ...], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]]):  #305 (line in Coconut source)
        """All of the actions that need to run, and a function that gets the result from all of theirs."""  #305 (line in Coconut source)

        if _coconut.isinstance(actions, _Action):  #311 (line in Coconut source)
            m = actions.m  #311 (line in Coconut source)
            return (run(m),), _coconut.operator.itemgetter((0))  #311 (line in Coconut source)
        if _coconut.isinstance(actions, _Pure):  #312 (line in Coconut source)
            _coconut_case_x_0 = actions.x  #312 (line in Coconut source)
            return (), lambda _: _coconut_case_x_0  #312 (line in Coconut source)
        if _coconut.isinstance(actions, _Ap):  #313 (line in Coconut source)
            func = actions.func  #313 (line in Coconut source)
            arg = actions.arg  #313 (line in Coconut source)
            _coconut_where_func_ios_0, _coconut_where_func_of_0 = _flat(run, func)  #317 (line in Coconut source)
            _coconut_where_arg_ios_0, _coconut_where_arg_of_0 = _flat(run, arg)  #318 (line in Coconut source)
            return ((_coconut_where_func_ios_0 + _coconut_where_arg_ios_0), lambda xs: _coconut_where_func_of_0(xs[:len(_coconut_where_func_ios_0)])(_coconut_where_arg_of_0(xs[len(_coconut_where_func_ios_0):])))  #315 (line in Coconut source)

        _coconut_where_first_0, *_coconut_where_options_0 = [_run_flat(*_flat(run, option)) for option in _options(actions)] or [  #329 (line in Coconut source)
            throwIO(EmptyWithNoAlternative),]  #330 (line in Coconut source)


        return ((  #319 (line in Coconut source)
                reduce(  #321 (line in Coconut source)
                    lambda a, b: fmap(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), _Async.race(_unmasked(a), _unmasked(b))), _coconut_where_options_0, _coconut_where_first_0),), _coconut.operator.itemgetter((0)))  #322 (line in Coconut source)

else:  #305 (line in Coconut source)
    @_coconut_match_params('0 run, actions', {"run": '_coconut.typing.Callable[[T.Any], T.Any]', "actions": 'Conc[T.Any]', "return": '(_coconut.typing.Tuple[T.Tuple[IO[T.Any], ...], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]])'})  #305 (line in Coconut source)
    def _flat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #305 (line in Coconut source)
        """All of the actions that need to run, and a function that gets the result from all of theirs."""  #305 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #305 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #305 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #305 (line in Coconut source)
        if not _coconut_match_check_0:  #311 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #311 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #311 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #311 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Action):  #311 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Action and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _Action, '_Action', 1)  #311 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #311 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_2[0]  #311 (line in Coconut source)
                        if not _coconut_match_kwargs:  #311 (line in Coconut source)
                            _coconut_match_check_0 = True  #311 (line in Coconut source)
            if _coconut_match_check_0:  #311 (line in Coconut source)
                run = _coconut_match_set_name_run  #311 (line in Coconut source)
                m = _coconut_match_set_name_m  #311 (line in Coconut source)

                return (run(m),), _coconut.operator.itemgetter((0))  #311 (line in Coconut source)

        if not _coconut_match_check_0:  #312 (line in Coconut source)
            if _coconut_match_args_len == 2:  #312 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Pure):  #312 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Pure and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, _Pure, '_Pure', 1)  #312 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #312 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_0 = True  #312 (line in Coconut source)
            if _coconut_match_check_0:  #312 (line in Coconut source)
                x = _coconut_match_set_name_x  #312 (line in Coconut source)

                return (), lambda _: x  #312 (line in Coconut source)

        if not _coconut_match_check_0:  #313 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #313 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #313 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _Ap):  #313 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Ap and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Ap, '_Ap', 2)  #313 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6[0]  #313 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_6[1]  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_0 = True  #313 (line in Coconut source)
            if _coconut_match_check_0:  #313 (line in Coconut source)
                run = _coconut_match_set_name_run  #313 (line in Coconut source)
                func = _coconut_match_set_name_func  #313 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #313 (line in Coconut source)

                _coconut_where_func_ios_0, _coconut_where_func_of_0 = _flat(run, func)  #317 (line in Coconut source)
                _coconut_where_arg_ios_0, _coconut_where_arg_of_0 = _flat(run, arg)  #318 (line in Coconut source)
                return ((_coconut_where_func_ios_0 + _coconut_where_arg_ios_0), lambda xs: _coconut_where_func_of_0(xs[:len(_coconut_where_func_ios_0)])(_coconut_where_arg_of_0(xs[len(_coconut_where_func_ios_0):])))  #315 (line in Coconut source)


        if not _coconut_match_check_0:  #319 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("actions" in _coconut_match_kwargs)):  #319 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #319 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actions")  #319 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_7  #319 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_match_temp_8  #319 (line in Coconut source)
                if not _coconut_match_kwargs:  #319 (line in Coconut source)
                    _coconut_match_check_0 = True  #319 (line in Coconut source)
            if _coconut_match_check_0:  #319 (line in Coconut source)
                run = _coconut_match_set_name_run  #319 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #319 (line in Coconut source)

                _coconut_where_first_0, *_coconut_where_options_0 = [_run_flat(*_flat(run, option)) for option in _options(actions)] or [  #329 (line in Coconut source)
                    throwIO(EmptyWithNoAlternative),]  #330 (line in Coconut source)


                return ((reduce(  #321 (line in Coconut source)
                            lambda a, b: fmap(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), _Async.race(_unmasked(a), _unmasked(b))), _coconut_where_options_0, _coconut_where_first_0),), _coconut.operator.itemgetter((0)))  #322 (line in Coconut source)


        if _coconut_match_check_0 is False:  #305 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flat', _coconut_match_args, _coconut_match_kwargs)  #305 (line in Coconut source)




if TYPE_CHECKING:  #334 (line in Coconut source)
    def _options(actions: Conc[T.Any]) -> T.Tuple[Conc[T.Any], ...]:  #334 (line in Coconut source)
        """The alternatives that aren't empty."""  #334 (line in Coconut source)

        if _coconut.isinstance(actions, _Alt):  #337 (line in Coconut source)
            left = actions.left  #337 (line in Coconut source)
            right = actions.right  #337 (line in Coconut source)
            return _options(left) + _options(right)  #337 (line in Coconut source)
        if _coconut.isinstance(actions, _Empty):  #338 (line in Coconut source)
            return ()  #338 (line in Coconut source)
        return (actions,)  #339 (line in Coconut source)


else:  #334 (line in Coconut source)
    @_coconut_match_params('0 actions', {"actions": 'Conc[T.Any]', "return": 'T.Tuple[Conc[T.Any], ...]'})  #334 (line in Coconut source)
    def _options(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
        """The alternatives that aren't empty."""  #334 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #334 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
        if not _coconut_match_check_1:  #337 (line in Coconut source)
            if _coconut_match_args_len == 1:  #337 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #337 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Alt):  #337 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Alt and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, _Alt, '_Alt', 2)  #337 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #337 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_10[0]  #337 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_10[1]  #337 (line in Coconut source)
                        if not _coconut_match_kwargs:  #337 (line in Coconut source)
                            _coconut_match_check_1 = True  #337 (line in Coconut source)
            if _coconut_match_check_1:  #337 (line in Coconut source)
                left = _coconut_match_set_name_left  #337 (line in Coconut source)
                right = _coconut_match_set_name_right  #337 (line in Coconut source)

                return _options(left) + _options(right)  #337 (line in Coconut source)

        if not _coconut_match_check_1:  #338 (line in Coconut source)
            if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Empty):  #338 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Empty and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, _Empty, '_Empty', 0)  #338 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_1 = True  #338 (line in Coconut source)
            if _coconut_match_check_1:  #338 (line in Coconut source)

                return ()  #338 (line in Coconut source)

        if not _coconut_match_check_1:  #339 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("actions" in _coconut_match_kwargs)):  #339 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("actions")  #339 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_match_temp_13  #339 (line in Coconut source)
                if not _coconut_match_kwargs:  #339 (line in Coconut source)
                    _coconut_match_check_1 = True  #339 (line in Coconut source)
            if _coconut_match_check_1:  #339 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #339 (line in Coconut source)

                return (actions,)  #339 (line in Coconut source)



        if _coconut_match_check_1 is False:  #334 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _options', _coconut_match_args, _coconut_match_kwargs)  #334 (line in Coconut source)




EmptyWithNoAlternative = ConcException("empty, with no alternative")  #342 (line in Coconut source)


__all__ = [  #345 (line in Coconut source)
    "Async",  #346 (line in Coconut source)
    "async_",  #347 (line in Coconut source)
    "asyncBound",  #348 (line in Coconut source)
    "asyncOn",  #349 (line in Coconut source)
    "withAsync",  #350 (line in Coconut source)
    "withAsyncBound",  #351 (line in Coconut source)
    "withAsyncOn",  #352 (line in Coconut source)
    "wait",  #353 (line in Coconut source)
    "poll",  #354 (line in Coconut source)
    "waitCatch",  #355 (line in Coconut source)
    "cancel",  #356 (line in Coconut source)
    "uninterruptibleCancel",  #357 (line in Coconut source)
    "cancelWith",  #358 (line in Coconut source)
    "asyncThreadId",  #359 (line in Coconut source)
    "waitSTM",  #360 (line in Coconut source)
    "pollSTM",  #361 (line in Coconut source)
    "waitCatchSTM",  #362 (line in Coconut source)
    "waitAny",  #363 (line in Coconut source)
    "waitAnyCatch",  #364 (line in Coconut source)
    "waitAnyCancel",  #365 (line in Coconut source)
    "waitAnyCatchCancel",  #366 (line in Coconut source)
    "waitEither",  #367 (line in Coconut source)
    "waitEitherCatch",  #368 (line in Coconut source)
    "waitEitherCancel",  #369 (line in Coconut source)
    "waitEitherCatchCancel",  #370 (line in Coconut source)
    "waitEither_",  #371 (line in Coconut source)
    "waitBoth",  #372 (line in Coconut source)
    "waitAnySTM",  #373 (line in Coconut source)
    "waitAnyCatchSTM",  #374 (line in Coconut source)
    "waitEitherSTM",  #375 (line in Coconut source)
    "waitEitherCatchSTM",  #376 (line in Coconut source)
    "waitEitherSTM_",  #377 (line in Coconut source)
    "waitBothSTM",  #378 (line in Coconut source)
    "link",  #379 (line in Coconut source)
    "link2",  #380 (line in Coconut source)
    "race",  #381 (line in Coconut source)
    "race_",  #382 (line in Coconut source)
    "concurrently",  #383 (line in Coconut source)
    "concurrently_",  #384 (line in Coconut source)
    "mapConcurrently",  #385 (line in Coconut source)
    "forConcurrently",  #386 (line in Coconut source)
    "mapConcurrently_",  #387 (line in Coconut source)
    "forConcurrently_",  #388 (line in Coconut source)
    "replicateConcurrently",  #389 (line in Coconut source)
    "replicateConcurrently_",  #390 (line in Coconut source)
    "AsyncCancelled",  #391 (line in Coconut source)
    "pooledMapConcurrentlyN",  #392 (line in Coconut source)
    "pooledMapConcurrently",  #393 (line in Coconut source)
    "pooledMapConcurrentlyN_",  #394 (line in Coconut source)
    "pooledMapConcurrently_",  #395 (line in Coconut source)
    "pooledForConcurrentlyN",  #396 (line in Coconut source)
    "pooledForConcurrently",  #397 (line in Coconut source)
    "pooledForConcurrentlyN_",  #398 (line in Coconut source)
    "pooledForConcurrently_",  #399 (line in Coconut source)
    "pooledReplicateConcurrentlyN",  #400 (line in Coconut source)
    "pooledReplicateConcurrently",  #401 (line in Coconut source)
    "pooledReplicateConcurrentlyN_",  #402 (line in Coconut source)
    "pooledReplicateConcurrently_",  #403 (line in Coconut source)
    "Concurrently",  #404 (line in Coconut source)
    "ConcException",  #405 (line in Coconut source)
    "Conc",  #406 (line in Coconut source)
    "conc",  #407 (line in Coconut source)
    "runConc",  #408 (line in Coconut source)
    "asyncWithUnmask",  #409 (line in Coconut source)
    "asyncOnWithUnmask",  #410 (line in Coconut source)
    "withAsyncWithUnmask",  #411 (line in Coconut source)
    "withAsyncOnWithUnmask",  #412 (line in Coconut source)
    "runConcurrently",  #413 (line in Coconut source)
    "EmptyWithNoAlternative"]  #414 (line in Coconut source)
