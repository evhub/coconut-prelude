#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7af47280

# Compiled with Coconut version 3.4.0-post_dev142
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

from prelude.Control.Concurrent.Async import Async  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncThreadId  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import pollSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatchSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAnySTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitAnyCatchSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherCatchSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitEitherSTM_  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitBothSTM  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import AsyncCancelled  #12 (line in Coconut source)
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
from prelude.Control.Exception import _running_with_mask  #34 (line in Coconut source)
from prelude.base.newtype import Wrapper  #35 (line in Coconut source)
from prelude.Control.Exception import throwIO  #36 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import _with_unmask  #37 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #37 (line in Coconut source)

wait = lifted(_Async.wait)  #39 (line in Coconut source)
poll = lifted(_Async.poll)  #40 (line in Coconut source)
waitCatch = lifted(_Async.waitCatch)  #41 (line in Coconut source)
cancel = lifted(_Async.cancel)  #42 (line in Coconut source)
uninterruptibleCancel = lifted(_Async.uninterruptibleCancel)  #43 (line in Coconut source)
cancelWith = lifted(_Async.cancelWith)  #44 (line in Coconut source)
waitAny = lifted(_Async.waitAny)  #45 (line in Coconut source)
waitAnyCatch = lifted(_Async.waitAnyCatch)  #46 (line in Coconut source)
waitAnyCancel = lifted(_Async.waitAnyCancel)  #47 (line in Coconut source)
waitAnyCatchCancel = lifted(_Async.waitAnyCatchCancel)  #48 (line in Coconut source)
waitEither = lifted(_Async.waitEither)  #49 (line in Coconut source)
waitEitherCatch = lifted(_Async.waitEitherCatch)  #50 (line in Coconut source)
waitEitherCancel = lifted(_Async.waitEitherCancel)  #51 (line in Coconut source)
waitEitherCatchCancel = lifted(_Async.waitEitherCatchCancel)  #52 (line in Coconut source)
waitEither_ = lifted(_Async.waitEither_)  #53 (line in Coconut source)
waitBoth = lifted(_Async.waitBoth)  #54 (line in Coconut source)
link = lifted(_Async.link)  #55 (line in Coconut source)
link2 = lifted(_Async.link2)  #56 (line in Coconut source)

# (taking actions, in the arguments with these positions)
async_ = unlifted(_Async.async_, 0)  #59 (line in Coconut source)
asyncBound = unlifted(_Async.asyncBound, 0)  #60 (line in Coconut source)
asyncOn = unlifted(_Async.asyncOn, 1)  #61 (line in Coconut source)
withAsync = unlifted(_Async.withAsync, 0, 1)  #62 (line in Coconut source)
withAsyncBound = unlifted(_Async.withAsyncBound, 0, 1)  #63 (line in Coconut source)
withAsyncOn = unlifted(_Async.withAsyncOn, 1, 2)  #64 (line in Coconut source)
race = unlifted(_Async.race, 0, 1)  #65 (line in Coconut source)
race_ = unlifted(_Async.race_, 0, 1)  #66 (line in Coconut source)
concurrently = unlifted(_Async.concurrently, 0, 1)  #67 (line in Coconut source)
concurrently_ = unlifted(_Async.concurrently_, 0, 1)  #68 (line in Coconut source)
mapConcurrently = unlifted(_Async.mapConcurrently, 0)  #69 (line in Coconut source)
forConcurrently = unlifted(_Async.forConcurrently, 1)  #70 (line in Coconut source)
mapConcurrently_ = unlifted(_Async.mapConcurrently_, 0)  #71 (line in Coconut source)
forConcurrently_ = unlifted(_Async.forConcurrently_, 1)  #72 (line in Coconut source)
replicateConcurrently = unlifted(_Async.replicateConcurrently, 1)  #73 (line in Coconut source)
replicateConcurrently_ = unlifted(_Async.replicateConcurrently_, 1)  #74 (line in Coconut source)

# (taking functions that get another one, which runs an action unmasked)
asyncWithUnmask = _with_unmask(_Async.asyncWithUnmask, 0)  #77 (line in Coconut source)
asyncOnWithUnmask = _with_unmask(_Async.asyncOnWithUnmask, 1)  #78 (line in Coconut source)
withAsyncWithUnmask = _with_unmask(_Async.withAsyncWithUnmask, 0, 1)  #79 (line in Coconut source)
withAsyncOnWithUnmask = _with_unmask(_Async.withAsyncOnWithUnmask, 1, 2)  #80 (line in Coconut source)


# Pooled concurrency:


# (many of a program's threads are waiting, or in C, so it's worth having more
#  of them than there are processors, as Python's own thread pools do)
_pool_size = min(32, (_os.cpu_count() or 1) + 4)  #88 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _pooled(size: int, actions: _coconut.typing.Iterable[T.Any]) -> IO[T.Any]:  #91 (line in Coconut source)
    """Runs all of the actions, giving a list of their results, in at most size threads."""  #92 (line in Coconut source)
    if size < 1:  #93 (line in Coconut source)
        raise ValueError(f"can't have a pool of {size} threads")  #94 (line in Coconut source)
    numbered = [*enumerate(actions),]  #95 (line in Coconut source)
    queue = iter(numbered)  #96 (line in Coconut source)
    lock = _Lock()  #97 (line in Coconut source)

    def next_job() -> T.Any:  #99 (line in Coconut source)
        with lock:  #100 (line in Coconut source)
            return next(queue, None)  #101 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(next_job, None, lambda: {"T": lambda: T})  #99 (line in Coconut source)


    @_coconut_tco  #103 (line in Coconut source)
    def work(done: T.Any=()) -> T.Any:  #103 (line in Coconut source)
        while True:  #103 (line in Coconut source)
            job = next_job()  #104 (line in Coconut source)
            if job is None:  #105 (line in Coconut source)
                return done  #105 (line in Coconut source)
            try:  #105 (line in Coconut source)
                _coconut_tre_check_0 = work is _coconut_recursive_func_0  #105 (line in Coconut source)
            except _coconut.NameError:  #105 (line in Coconut source)
                _coconut_tre_check_0 = False  #105 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #105 (line in Coconut source)
                (done,) = ((*done, (job[0], unIO(job[1]))),)  #105 (line in Coconut source)
                continue  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                return _coconut_tail_call_of(work)((*done, (job[0], unIO(job[1]))))  #105 (line in Coconut source)
            return None  #103 (line in Coconut source)

    _coconut_recursive_func_0 = work  #103 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(work, None, lambda: {"T": lambda: T})  #103 (line in Coconut source)


    return _coconut_tail_call_of((fmap))(  #107 (line in Coconut source)
        lambda results: [x for _, x in sorted(flatten(results), key=_coconut.operator.itemgetter((0)))],  #108 (line in Coconut source)
        _Async.replicateConcurrently(min(size, len(numbered)), IO(work)))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pooled)  #91 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def pooledMapConcurrentlyN(size: int, func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #112 (line in Coconut source)
    """
    pooledMapConcurrentlyN :: (MonadUnliftIO m, Traversable t) => Int -> (a -> m b) -> t a -> m (t b)
    -- mapConcurrently, with at most size threads
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(  #117 (line in Coconut source)
        lambda run: (fmap)(_coconut_partial(_refill, xs), _pooled(size, map(_coconut_base_compose(func, (run, 0, False)), toList(xs)))))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrentlyN)  #112 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _refill(xs: T.Any, ys: T.Any) -> T.Any:  #122 (line in Coconut source)
    """xs with its elements replaced by ys."""  #123 (line in Coconut source)
    _coconut_where_new_0 = iter(ys)  #125 (line in Coconut source)


    if (_coconut.isinstance)(xs, list):  #124 (line in Coconut source)
        return ys  #124 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(mapM(lambda _: IO(lambda: next(_coconut_where_new_0)), xs))  #124 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refill)  #122 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def pooledMapConcurrently(func: _coconut.typing.Callable[[T.Any], T.Any], xs: T.Any) -> T.Any:  #128 (line in Coconut source)
    """
    pooledMapConcurrently :: (MonadUnliftIO m, Traversable t) => (a -> m b) -> t a -> m (t b)
    -- mapConcurrently, with a limited number of threads (in Haskell, as
    --  many as there are processors, and here a few more, as in Python's
    --  thread pools)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(_pool_size, func, xs)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrently)  #128 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def pooledMapConcurrentlyN_(size: int, func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #138 (line in Coconut source)
    """
    pooledMapConcurrentlyN_ :: (MonadUnliftIO m, Foldable f) => Int -> (a -> m b) -> f a -> m ()
    """  #141 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: (fmap)(const(()), _pooled(size, map(_coconut_base_compose(func, (run, 0, False)), toList(xs)))))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrentlyN_)  #138 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def pooledMapConcurrently_(func: _coconut.typing.Callable[[T.Any], T.Any], xs: _coconut.typing.Iterable[T.Any]) -> T.Any:  #145 (line in Coconut source)
    """
    pooledMapConcurrently_ :: (MonadUnliftIO m, Foldable f) => (a -> m b) -> f a -> m ()
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(_pool_size, func, xs)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledMapConcurrently_)  #145 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def pooledForConcurrentlyN(size: int, xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #152 (line in Coconut source)
    """
    pooledForConcurrentlyN :: (MonadUnliftIO m, Traversable t) => Int -> t a -> (a -> m b) -> m (t b)
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(size, func, xs)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrentlyN)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def pooledForConcurrently(xs: T.Any, func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #159 (line in Coconut source)
    """
    pooledForConcurrently :: (MonadUnliftIO m, Traversable t) => t a -> (a -> m b) -> m (t b)
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrently)(func, xs)  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrently)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def pooledForConcurrentlyN_(size: int, xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #166 (line in Coconut source)
    """
    pooledForConcurrentlyN_ :: (MonadUnliftIO m, Foldable f) => Int -> f a -> (a -> m b) -> m ()
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(size, func, xs)  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrentlyN_)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def pooledForConcurrently_(xs: _coconut.typing.Iterable[T.Any], func: _coconut.typing.Callable[[T.Any], T.Any]) -> T.Any:  #173 (line in Coconut source)
    """
    pooledForConcurrently_ :: (MonadUnliftIO m, Foldable f) => f a -> (a -> m b) -> m ()
    """  #176 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrently_)(func, xs)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledForConcurrently_)  #173 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def pooledReplicateConcurrentlyN(size: int, n: int, m: T.Any) -> T.Any:  #180 (line in Coconut source)
    """
    pooledReplicateConcurrentlyN :: MonadUnliftIO m => Int -> Int -> m a -> m [a]
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN)(size, const(m), [(),] * n)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrentlyN)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def pooledReplicateConcurrently(n: int, m: T.Any) -> T.Any:  #187 (line in Coconut source)
    """
    pooledReplicateConcurrently :: MonadUnliftIO m => Int -> m a -> m [a]
    """  #190 (line in Coconut source)
    return _coconut_tail_call_of(pooledReplicateConcurrentlyN)(_pool_size, n, m)  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrently)  #187 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def pooledReplicateConcurrentlyN_(size: int, n: int, m: T.Any) -> T.Any:  #194 (line in Coconut source)
    """
    pooledReplicateConcurrentlyN_ :: MonadUnliftIO m => Int -> Int -> m a -> m ()
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(pooledMapConcurrentlyN_)(size, const(m), [(),] * n)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrentlyN_)  #194 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def pooledReplicateConcurrently_(n: int, m: T.Any) -> T.Any:  #201 (line in Coconut source)
    """
    pooledReplicateConcurrently_ :: MonadUnliftIO m => Int -> m a -> m ()
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(pooledReplicateConcurrentlyN_)(_pool_size, n, m)  #205 (line in Coconut source)


# Applicatives:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pooledReplicateConcurrently_)  #201 (line in Coconut source)


class Concurrently(_coconut.NamedTuple("Concurrently", [("runConcurrently", 'T.Any')]), Wrapper):  #211 (line in Coconut source)
    """
    newtype Concurrently m a = Concurrently {runConcurrently :: m a}
    -- an Applicative that runs both sides at once, and an Alternative that
    --  races them (Conc does the same with fewer threads)
    """  #216 (line in Coconut source)

    __slots__ = ()  #211 (line in Coconut source)
    _coconut_is_data = True  #211 (line in Coconut source)
    __match_args__ = ('runConcurrently',)  #211 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #211 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #211 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #211 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #211 (line in Coconut source)
    def __eq__(self, other):  #211 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #211 (line in Coconut source)
    def __hash__(self):  #211 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #211 (line in Coconut source)
    if not TYPE_CHECKING:  #211 (line in Coconut source)
        runConcurrently: T.Any  #211 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #211 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #211 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #211 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #211 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #211 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (runConcurrently,) = _coconut.data_field_getters(1)  #211 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #211 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #211 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #211 (line in Coconut source)
        __iter_getitem__ = None  #211 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[T.Any], T.Any]) -> Concurrently:  #218 (line in Coconut source)
        return Concurrently(  #218 (line in Coconut source)
            fmap(func, self.runConcurrently))  #219 (line in Coconut source)


    @staticmethod  #222 (line in Coconut source)
    def __pure__(x: T.Any) -> Concurrently:  #223 (line in Coconut source)
        return Concurrently(pure(x))  #223 (line in Coconut source)


    def __ap__(self, other: Concurrently) -> Concurrently:  #225 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #228 (line in Coconut source)
        else:  #226 (line in Coconut source)
            @_coconut_tco  #226 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #226 (line in Coconut source)
            def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #226 (line in Coconut source)
                if TYPE_CHECKING:  #226 (line in Coconut source)
                    _coconut_match_set_name_f = _coconut.unmatched  #226 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut.unmatched  #226 (line in Coconut source)
                    f = _coconut.unmatched  #228 (line in Coconut source)
                    x = _coconut.unmatched  #228 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #226 (line in Coconut source)
                if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #226 (line in Coconut source)
                    _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #226 (line in Coconut source)
                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #226 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #226 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #226 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #226 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)
                _coconut_match_set_name_f = _coconut_match_temp_0[0]  #226 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_0[1]  #226 (line in Coconut source)
                if _coconut_match_kwargs:  #226 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((f, x))', _coconut_match_args, _coconut_match_kwargs)  #226 (line in Coconut source)
                f = _coconut_match_set_name_f  #226 (line in Coconut source)
                x = _coconut_match_set_name_x  #226 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #226 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((f, x))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #226 (line in Coconut source)
                return _coconut_tail_call_of(f)(x)  #228 (line in Coconut source)

        return Concurrently(  #226 (line in Coconut source)
            (fmap)(((lambda _coconut_lambda_arg_0: ([(f(x)) for [f, x] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0),  #228 (line in Coconut source)
            concurrently(self.runConcurrently, other.runConcurrently)))  #227 (line in Coconut source)


    def __alt__(self, other: Concurrently) -> Concurrently:  #231 (line in Coconut source)
        return Concurrently((fmap)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), race(self.runConcurrently, other.runConcurrently)))  #232 (line in Coconut source)


    @_coconut_tco  #234 (line in Coconut source)
    def __mappend__(self, other: Concurrently) -> Concurrently:  #234 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #234 (line in Coconut source)
            mappend, self, other)  #235 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('runConcurrently',))  #234 (line in Coconut source)

runConcurrently = ((lambda _coconut_obj: _coconut_obj.runConcurrently) if TYPE_CHECKING else _coconut.operator.attrgetter("runConcurrently"))  #239 (line in Coconut source)


class ConcException(Exception):  #242 (line in Coconut source)
    """
    data ConcException = EmptyWithNoAlternative
    -- what running an empty Conc throws, if there's nothing else to run
    """  #246 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #249 (line in Coconut source)
if TYPE_CHECKING: _coconut_union_type_Conc: 'Conc[_coconut.typing.Any]'  #249 (line in Coconut source)
class _coconut_union_Conc(_coconut.union_base, _coconut.typing.Generic[_coconut_typevar_A_0]):  #249 (line in Coconut source)
    """
    data Conc m a
    -- some actions to run concurrently: an Applicative that runs both sides
    --  at once, and an Alternative that goes with the side that finishes
    --  first (and cancels the other). It's only once it runs, with runConc,
    --  that any threads start, one for each action
    """  #256 (line in Coconut source)
    __slots__ = ()  #249 (line in Coconut source)
    if TYPE_CHECKING:  #249 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Type[_coconut_union_Conc[_coconut.typing.Any]], ...]]'  #249 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Conc[_coconut.typing.Any]]]'  #249 (line in Coconut source)
    else:  #249 (line in Coconut source)
        _coconut_union_variants = ('_Action', '_Pure', '_Ap', '_Alt', '_Empty')  #249 (line in Coconut source)

    def __fmap__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], func: _coconut.typing.Callable[[_coconut_typevar_A_0], T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #263 (line in Coconut source)
        return _Ap(_Pure(func), self)  #263 (line in Coconut source)


    @staticmethod  #265 (line in Coconut source)
    def __pure__(x: T.Any) -> Conc[T.Any]:  #266 (line in Coconut source)
        return _Pure(x)  #266 (line in Coconut source)


    def __ap__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #268 (line in Coconut source)
        return _Ap(self, other)  #268 (line in Coconut source)


    def __alt__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #270 (line in Coconut source)
        return _Alt(self, other)  #270 (line in Coconut source)


    @staticmethod  #272 (line in Coconut source)
    def __empty__() -> Conc[T.Any]:  #273 (line in Coconut source)
        return _Empty()  #273 (line in Coconut source)


    @_coconut_tco  #275 (line in Coconut source)
    def __mappend__(self: _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]], other: Conc[T.Any]) -> Conc[T.Any]:  # pyright: ignore[reportGeneralTypeIssues]  #275 (line in Coconut source)
        return _coconut_tail_call_of(liftA2)(  #275 (line in Coconut source)
            mappend, self, other)  #276 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #249 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Conc = _coconut.class_named(_coconut_py_str('Conc'))(_coconut_union_Conc)  #249 (line in Coconut source)
if TYPE_CHECKING:  #257 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #257 (line in Coconut source)
        __match_args__ = ('m',)  #257 (line in Coconut source)
        def __new__(cls, m: 'T.Any') -> '_Action[_coconut.typing.Any]':  #257 (line in Coconut source)
            raise _coconut.NotImplementedError()  #257 (line in Coconut source)
        @_coconut.property  #257 (line in Coconut source)
        def m(self) -> 'T.Any':  #257 (line in Coconut source)
            raise _coconut.NotImplementedError()  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    class _coconut_data_fields__Action(_coconut.NamedTuple("_Action", [("m", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #257 (line in Coconut source)
        __slots__ = ()  #257 (line in Coconut source)
class _Action(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Action[_coconut_typevar_A_0], _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('m',)  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        m: T.Any  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (m,) = _coconut.data_field_getters(1)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('m',))  #257 (line in Coconut source)
if TYPE_CHECKING:  #258 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.typing.Tuple['T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #258 (line in Coconut source)
        __match_args__ = ('x',)  #258 (line in Coconut source)
        def __new__(cls, x: 'T.Any') -> '_Pure[_coconut.typing.Any]':  #258 (line in Coconut source)
            raise _coconut.NotImplementedError()  #258 (line in Coconut source)
        @_coconut.property  #258 (line in Coconut source)
        def x(self) -> 'T.Any':  #258 (line in Coconut source)
            raise _coconut.NotImplementedError()  #258 (line in Coconut source)
else:  #258 (line in Coconut source)
    class _coconut_data_fields__Pure(_coconut.NamedTuple("_Pure", [("x", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #258 (line in Coconut source)
        __slots__ = ()  #258 (line in Coconut source)
class _Pure(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Pure[_coconut_typevar_A_0], _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('x',)  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        x: T.Any  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x,) = _coconut.data_field_getters(1)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x',))  #258 (line in Coconut source)
if TYPE_CHECKING:  #259 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #259 (line in Coconut source)
        __match_args__ = ('func', 'arg')  #259 (line in Coconut source)
        def __new__(cls, func: 'T.Any', arg: 'T.Any') -> '_Ap[_coconut.typing.Any]':  #259 (line in Coconut source)
            raise _coconut.NotImplementedError()  #259 (line in Coconut source)
        @_coconut.property  #259 (line in Coconut source)
        def func(self) -> 'T.Any':  #259 (line in Coconut source)
            raise _coconut.NotImplementedError()  #259 (line in Coconut source)
        @_coconut.property  #259 (line in Coconut source)
        def arg(self) -> 'T.Any':  #259 (line in Coconut source)
            raise _coconut.NotImplementedError()  #259 (line in Coconut source)
else:  #259 (line in Coconut source)
    class _coconut_data_fields__Ap(_coconut.NamedTuple("_Ap", [("func", 'T.Any'), ("arg", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #259 (line in Coconut source)
        __slots__ = ()  #259 (line in Coconut source)
class _Ap(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Ap[_coconut_typevar_A_0], _coconut.union_variant):  #259 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    _coconut_is_data = True  #259 (line in Coconut source)
    __match_args__ = ('func', 'arg')  #259 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #259 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #259 (line in Coconut source)
    def __eq__(self, other):  #259 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #259 (line in Coconut source)
    def __hash__(self):  #259 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #259 (line in Coconut source)
    if not TYPE_CHECKING:  #259 (line in Coconut source)
        func: T.Any  #259 (line in Coconut source)
        arg: T.Any  #259 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #259 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #259 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #259 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #259 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #259 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #259 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func, arg,) = _coconut.data_field_getters(2)  #259 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #259 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func', 'arg'))  #259 (line in Coconut source)
if TYPE_CHECKING:  #260 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.typing.Tuple['T.Any', 'T.Any'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #260 (line in Coconut source)
        __match_args__ = ('left', 'right')  #260 (line in Coconut source)
        def __new__(cls, left: 'T.Any', right: 'T.Any') -> '_Alt[_coconut.typing.Any]':  #260 (line in Coconut source)
            raise _coconut.NotImplementedError()  #260 (line in Coconut source)
        @_coconut.property  #260 (line in Coconut source)
        def left(self) -> 'T.Any':  #260 (line in Coconut source)
            raise _coconut.NotImplementedError()  #260 (line in Coconut source)
        @_coconut.property  #260 (line in Coconut source)
        def right(self) -> 'T.Any':  #260 (line in Coconut source)
            raise _coconut.NotImplementedError()  #260 (line in Coconut source)
else:  #260 (line in Coconut source)
    class _coconut_data_fields__Alt(_coconut.NamedTuple("_Alt", [("left", 'T.Any'), ("right", 'T.Any')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #260 (line in Coconut source)
        __slots__ = ()  #260 (line in Coconut source)
class _Alt(_coconut_union_Conc[_coconut_typevar_A_0], _coconut_data_fields__Alt[_coconut_typevar_A_0], _coconut.union_variant):  #260 (line in Coconut source)
    __slots__ = ()  #260 (line in Coconut source)
    _coconut_is_data = True  #260 (line in Coconut source)
    __match_args__ = ('left', 'right')  #260 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #260 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #260 (line in Coconut source)
    def __eq__(self, other):  #260 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #260 (line in Coconut source)
    def __hash__(self):  #260 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #260 (line in Coconut source)
    if not TYPE_CHECKING:  #260 (line in Coconut source)
        left: T.Any  #260 (line in Coconut source)
        right: T.Any  #260 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #260 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #260 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #260 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #260 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #260 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #260 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (left, right,) = _coconut.data_field_getters(2)  #260 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #260 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('left', 'right'))  #260 (line in Coconut source)
class _Empty(_coconut_union_Conc[_coconut_typevar_A_0], _coconut.collections.namedtuple("_Empty", ()), _coconut.union_variant):  #261 (line in Coconut source)
    __slots__ = ()  #261 (line in Coconut source)
    _coconut_is_data = True  #261 (line in Coconut source)
    __match_args__ = ()  #261 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #261 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #261 (line in Coconut source)
    def __eq__(self, other):  #261 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #261 (line in Coconut source)
    def __hash__(self):  #261 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #261 (line in Coconut source)
    if not TYPE_CHECKING:  #261 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #261 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #261 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #261 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #261 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #261 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #261 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #261 (line in Coconut source)

if TYPE_CHECKING:  #249 (line in Coconut source)
    Conc: _coconut.typing.TypeAlias = _coconut.typing.Union[_Action[_coconut_typevar_A_0], _Pure[_coconut_typevar_A_0], _Ap[_coconut_typevar_A_0], _Alt[_coconut_typevar_A_0], _Empty[_coconut_typevar_A_0]]  #249 (line in Coconut source)
else:  #249 (line in Coconut source)
    _coconut_union_Conc.__union_variants__ = (_Action, _Pure, _Ap, _Alt, _Empty)  #249 (line in Coconut source)
    _coconut_union_Conc.__union__ = _coconut_union_Conc  #249 (line in Coconut source)
    Conc = _coconut_union_Conc  #249 (line in Coconut source)

def conc(m: T.Any) -> Conc[T.Any]:  #280 (line in Coconut source)
    """
    conc :: m a -> Conc m a
    """  #283 (line in Coconut source)
    return _Action(m)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(conc)  #280 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def runConc(actions: Conc[T.Any]) -> T.Any:  #287 (line in Coconut source)
    """
    runConc :: MonadUnliftIO m => Conc m a -> m a
    """  #290 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: _run_flat(*_flat(run, actions)))  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runConc)  #287 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _unmasked(io: IO[T.Any]) -> IO[T.Any]:  #294 (line in Coconut source)
    """Runs io, which has a thread of its own, so that it can be cancelled, whatever this thread's masking state."""  #295 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_running_with_mask, Unmasked(), io))  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unmasked)  #294 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _run_flat(ios: T.Tuple[IO[T.Any], ...], result: _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]) -> IO[T.Any]:  #299 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #300 (line in Coconut source)
        result,  #301 (line in Coconut source)
        _Async.mapConcurrently(_unmasked, ios) if len(ios) > 1 else mapM(ident, ios))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_flat)  #299 (line in Coconut source)


if TYPE_CHECKING:  #306 (line in Coconut source)
    def _flat(run: _coconut.typing.Callable[[T.Any], T.Any], actions: Conc[T.Any]) -> (_coconut.typing.Tuple[T.Tuple[IO[T.Any], ...], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]]):  #306 (line in Coconut source)
        """All of the actions that need to run, and a function that gets the result from all of theirs."""  #306 (line in Coconut source)

        if _coconut.isinstance(actions, _Action):  #312 (line in Coconut source)
            m = actions.m  #312 (line in Coconut source)
            return (run(m),), _coconut.operator.itemgetter((0))  #312 (line in Coconut source)
        if _coconut.isinstance(actions, _Pure):  #313 (line in Coconut source)
            _coconut_case_x_0 = actions.x  #313 (line in Coconut source)
            return (), lambda _: _coconut_case_x_0  #313 (line in Coconut source)
        if _coconut.isinstance(actions, _Ap):  #314 (line in Coconut source)
            func = actions.func  #314 (line in Coconut source)
            arg = actions.arg  #314 (line in Coconut source)
            _coconut_where_func_ios_0, _coconut_where_func_of_0 = _flat(run, func)  #318 (line in Coconut source)
            _coconut_where_arg_ios_0, _coconut_where_arg_of_0 = _flat(run, arg)  #319 (line in Coconut source)
            return ((_coconut_where_func_ios_0 + _coconut_where_arg_ios_0), lambda xs: _coconut_where_func_of_0(xs[:len(_coconut_where_func_ios_0)])(_coconut_where_arg_of_0(xs[len(_coconut_where_func_ios_0):])))  #316 (line in Coconut source)

        _coconut_where_first_0, *_coconut_where_options_0 = [_run_flat(*_flat(run, option)) for option in _options(actions)] or [  #330 (line in Coconut source)
            throwIO(EmptyWithNoAlternative),]  #331 (line in Coconut source)


        return ((  #320 (line in Coconut source)
                reduce(  #322 (line in Coconut source)
                    lambda a, b: fmap(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), _Async.race(_unmasked(a), _unmasked(b))), _coconut_where_options_0, _coconut_where_first_0),), _coconut.operator.itemgetter((0)))  #323 (line in Coconut source)

else:  #306 (line in Coconut source)
    @_coconut_match_params('0 run, actions', {"run": '_coconut.typing.Callable[[T.Any], T.Any]', "actions": 'Conc[T.Any]', "return": '(_coconut.typing.Tuple[T.Tuple[IO[T.Any], ...], _coconut.typing.Callable[[_coconut.typing.Sequence[T.Any]], T.Any]])'})  #306 (line in Coconut source)
    def _flat(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #306 (line in Coconut source)
        """All of the actions that need to run, and a function that gets the result from all of theirs."""  #306 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #306 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #306 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #306 (line in Coconut source)
        if not _coconut_match_check_0:  #312 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #312 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #312 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1]  #312 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, _Action):  #312 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is _Action and _coconut.len(_coconut_match_temp_1) == 1 else _coconut_match_data_fields(_coconut_match_temp_1, _Action, '_Action', 1)  #312 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #312 (line in Coconut source)
                        _coconut_match_set_name_m = _coconut_match_temp_2[0]  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_0 = True  #312 (line in Coconut source)
            if _coconut_match_check_0:  #312 (line in Coconut source)
                run = _coconut_match_set_name_run  #312 (line in Coconut source)
                m = _coconut_match_set_name_m  #312 (line in Coconut source)

                return (run(m),), _coconut.operator.itemgetter((0))  #312 (line in Coconut source)

        if not _coconut_match_check_0:  #313 (line in Coconut source)
            if _coconut_match_args_len == 2:  #313 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[1]  #313 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, _Pure):  #313 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is _Pure and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, _Pure, '_Pure', 1)  #313 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #313 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #313 (line in Coconut source)
                        if not _coconut_match_kwargs:  #313 (line in Coconut source)
                            _coconut_match_check_0 = True  #313 (line in Coconut source)
            if _coconut_match_check_0:  #313 (line in Coconut source)
                x = _coconut_match_set_name_x  #313 (line in Coconut source)

                return (), lambda _: x  #313 (line in Coconut source)

        if not _coconut_match_check_0:  #314 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("run" not in _coconut_match_kwargs):  #314 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_args[0]  #314 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1]  #314 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, _Ap):  #314 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is _Ap and _coconut.len(_coconut_match_temp_5) == 2 else _coconut_match_data_fields(_coconut_match_temp_5, _Ap, '_Ap', 2)  #314 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #314 (line in Coconut source)
                        _coconut_match_set_name_func = _coconut_match_temp_6[0]  #314 (line in Coconut source)
                        _coconut_match_set_name_arg = _coconut_match_temp_6[1]  #314 (line in Coconut source)
                        if not _coconut_match_kwargs:  #314 (line in Coconut source)
                            _coconut_match_check_0 = True  #314 (line in Coconut source)
            if _coconut_match_check_0:  #314 (line in Coconut source)
                run = _coconut_match_set_name_run  #314 (line in Coconut source)
                func = _coconut_match_set_name_func  #314 (line in Coconut source)
                arg = _coconut_match_set_name_arg  #314 (line in Coconut source)

                _coconut_where_func_ios_0, _coconut_where_func_of_0 = _flat(run, func)  #318 (line in Coconut source)
                _coconut_where_arg_ios_0, _coconut_where_arg_of_0 = _flat(run, arg)  #319 (line in Coconut source)
                return ((_coconut_where_func_ios_0 + _coconut_where_arg_ios_0), lambda xs: _coconut_where_func_of_0(xs[:len(_coconut_where_func_ios_0)])(_coconut_where_arg_of_0(xs[len(_coconut_where_func_ios_0):])))  #316 (line in Coconut source)


        if not _coconut_match_check_0:  #320 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("run" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("actions" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("run")  #320 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("actions")  #320 (line in Coconut source)
                _coconut_match_set_name_run = _coconut_match_temp_7  #320 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_match_temp_8  #320 (line in Coconut source)
                if not _coconut_match_kwargs:  #320 (line in Coconut source)
                    _coconut_match_check_0 = True  #320 (line in Coconut source)
            if _coconut_match_check_0:  #320 (line in Coconut source)
                run = _coconut_match_set_name_run  #320 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #320 (line in Coconut source)

                _coconut_where_first_0, *_coconut_where_options_0 = [_run_flat(*_flat(run, option)) for option in _options(actions)] or [  #330 (line in Coconut source)
                    throwIO(EmptyWithNoAlternative),]  #331 (line in Coconut source)


                return ((reduce(  #322 (line in Coconut source)
                            lambda a, b: fmap(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), _Async.race(_unmasked(a), _unmasked(b))), _coconut_where_options_0, _coconut_where_first_0),), _coconut.operator.itemgetter((0)))  #323 (line in Coconut source)


        if _coconut_match_check_0 is False:  #306 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _flat', _coconut_match_args, _coconut_match_kwargs)  #306 (line in Coconut source)




if TYPE_CHECKING:  #335 (line in Coconut source)
    def _options(actions: Conc[T.Any]) -> T.Tuple[Conc[T.Any], ...]:  #335 (line in Coconut source)
        """The alternatives that aren't empty."""  #335 (line in Coconut source)

        if _coconut.isinstance(actions, _Alt):  #338 (line in Coconut source)
            left = actions.left  #338 (line in Coconut source)
            right = actions.right  #338 (line in Coconut source)
            return _options(left) + _options(right)  #338 (line in Coconut source)
        if _coconut.isinstance(actions, _Empty):  #339 (line in Coconut source)
            return ()  #339 (line in Coconut source)
        return (actions,)  #340 (line in Coconut source)


else:  #335 (line in Coconut source)
    @_coconut_match_params('0 actions', {"actions": 'Conc[T.Any]', "return": 'T.Tuple[Conc[T.Any], ...]'})  #335 (line in Coconut source)
    def _options(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #335 (line in Coconut source)
        """The alternatives that aren't empty."""  #335 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #335 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #335 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #335 (line in Coconut source)
        if not _coconut_match_check_1:  #338 (line in Coconut source)
            if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, _Alt):  #338 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is _Alt and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, _Alt, '_Alt', 2)  #338 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #338 (line in Coconut source)
                        _coconut_match_set_name_left = _coconut_match_temp_10[0]  #338 (line in Coconut source)
                        _coconut_match_set_name_right = _coconut_match_temp_10[1]  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_1 = True  #338 (line in Coconut source)
            if _coconut_match_check_1:  #338 (line in Coconut source)
                left = _coconut_match_set_name_left  #338 (line in Coconut source)
                right = _coconut_match_set_name_right  #338 (line in Coconut source)

                return _options(left) + _options(right)  #338 (line in Coconut source)

        if not _coconut_match_check_1:  #339 (line in Coconut source)
            if _coconut_match_args_len == 1:  #339 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #339 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _Empty):  #339 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is _Empty and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, _Empty, '_Empty', 0)  #339 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #339 (line in Coconut source)
                        if not _coconut_match_kwargs:  #339 (line in Coconut source)
                            _coconut_match_check_1 = True  #339 (line in Coconut source)
            if _coconut_match_check_1:  #339 (line in Coconut source)

                return ()  #339 (line in Coconut source)

        if not _coconut_match_check_1:  #340 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("actions" in _coconut_match_kwargs)):  #340 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("actions")  #340 (line in Coconut source)
                _coconut_match_set_name_actions = _coconut_match_temp_13  #340 (line in Coconut source)
                if not _coconut_match_kwargs:  #340 (line in Coconut source)
                    _coconut_match_check_1 = True  #340 (line in Coconut source)
            if _coconut_match_check_1:  #340 (line in Coconut source)
                actions = _coconut_match_set_name_actions  #340 (line in Coconut source)

                return (actions,)  #340 (line in Coconut source)



        if _coconut_match_check_1 is False:  #335 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _options', _coconut_match_args, _coconut_match_kwargs)  #335 (line in Coconut source)




EmptyWithNoAlternative = ConcException("empty, with no alternative")  #343 (line in Coconut source)


__all__ = [  #346 (line in Coconut source)
    "Async",  #347 (line in Coconut source)
    "async_",  #348 (line in Coconut source)
    "asyncBound",  #349 (line in Coconut source)
    "asyncOn",  #350 (line in Coconut source)
    "withAsync",  #351 (line in Coconut source)
    "withAsyncBound",  #352 (line in Coconut source)
    "withAsyncOn",  #353 (line in Coconut source)
    "wait",  #354 (line in Coconut source)
    "poll",  #355 (line in Coconut source)
    "waitCatch",  #356 (line in Coconut source)
    "cancel",  #357 (line in Coconut source)
    "uninterruptibleCancel",  #358 (line in Coconut source)
    "cancelWith",  #359 (line in Coconut source)
    "asyncThreadId",  #360 (line in Coconut source)
    "waitSTM",  #361 (line in Coconut source)
    "pollSTM",  #362 (line in Coconut source)
    "waitCatchSTM",  #363 (line in Coconut source)
    "waitAny",  #364 (line in Coconut source)
    "waitAnyCatch",  #365 (line in Coconut source)
    "waitAnyCancel",  #366 (line in Coconut source)
    "waitAnyCatchCancel",  #367 (line in Coconut source)
    "waitEither",  #368 (line in Coconut source)
    "waitEitherCatch",  #369 (line in Coconut source)
    "waitEitherCancel",  #370 (line in Coconut source)
    "waitEitherCatchCancel",  #371 (line in Coconut source)
    "waitEither_",  #372 (line in Coconut source)
    "waitBoth",  #373 (line in Coconut source)
    "waitAnySTM",  #374 (line in Coconut source)
    "waitAnyCatchSTM",  #375 (line in Coconut source)
    "waitEitherSTM",  #376 (line in Coconut source)
    "waitEitherCatchSTM",  #377 (line in Coconut source)
    "waitEitherSTM_",  #378 (line in Coconut source)
    "waitBothSTM",  #379 (line in Coconut source)
    "link",  #380 (line in Coconut source)
    "link2",  #381 (line in Coconut source)
    "race",  #382 (line in Coconut source)
    "race_",  #383 (line in Coconut source)
    "concurrently",  #384 (line in Coconut source)
    "concurrently_",  #385 (line in Coconut source)
    "mapConcurrently",  #386 (line in Coconut source)
    "forConcurrently",  #387 (line in Coconut source)
    "mapConcurrently_",  #388 (line in Coconut source)
    "forConcurrently_",  #389 (line in Coconut source)
    "replicateConcurrently",  #390 (line in Coconut source)
    "replicateConcurrently_",  #391 (line in Coconut source)
    "AsyncCancelled",  #392 (line in Coconut source)
    "pooledMapConcurrentlyN",  #393 (line in Coconut source)
    "pooledMapConcurrently",  #394 (line in Coconut source)
    "pooledMapConcurrentlyN_",  #395 (line in Coconut source)
    "pooledMapConcurrently_",  #396 (line in Coconut source)
    "pooledForConcurrentlyN",  #397 (line in Coconut source)
    "pooledForConcurrently",  #398 (line in Coconut source)
    "pooledForConcurrentlyN_",  #399 (line in Coconut source)
    "pooledForConcurrently_",  #400 (line in Coconut source)
    "pooledReplicateConcurrentlyN",  #401 (line in Coconut source)
    "pooledReplicateConcurrently",  #402 (line in Coconut source)
    "pooledReplicateConcurrentlyN_",  #403 (line in Coconut source)
    "pooledReplicateConcurrently_",  #404 (line in Coconut source)
    "Concurrently",  #405 (line in Coconut source)
    "ConcException",  #406 (line in Coconut source)
    "Conc",  #407 (line in Coconut source)
    "conc",  #408 (line in Coconut source)
    "runConc",  #409 (line in Coconut source)
    "asyncWithUnmask",  #410 (line in Coconut source)
    "asyncOnWithUnmask",  #411 (line in Coconut source)
    "withAsyncWithUnmask",  #412 (line in Coconut source)
    "withAsyncOnWithUnmask",  #413 (line in Coconut source)
    "runConcurrently",  #414 (line in Coconut source)
    "EmptyWithNoAlternative"]  #415 (line in Coconut source)
