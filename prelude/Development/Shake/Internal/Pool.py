#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x880a333d

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Development/Shake/Internal/Pool.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Development.Shake.Internal.Pool: the threads that a build runs on. Nothing on
a pool ever waits for anything else on it: an action that has to wait is put
back on the pool, as a new job, once it can go on (see Monad's capture).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import fmap  #9 (line in Coconut source)
from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import Either  #11 (line in Coconut source)
from prelude.base.types import Left  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.base.types import maybe  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import asyncWithUnmask  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancelMany  #13 (line in Coconut source)
from prelude.Control.Exception import finally_  #14 (line in Coconut source)
from prelude.Control.Exception import mask  #14 (line in Coconut source)
from prelude.Control.Exception import throwIO  #14 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Monad.STM import modifyTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import newTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import retry  #15 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #15 (line in Coconut source)
import prelude.Data.Heap as _Heap  #26 (line in Coconut source)
from prelude.Data.Heap import Entry  #27 (line in Coconut source)
from prelude.Data.Heap import Heap  #27 (line in Coconut source)


# The priorities of jobs, the most urgent first. One that starts something is
#  less urgent than one that finishes it, so that less is going on at once:

if TYPE_CHECKING:  #33 (line in Coconut source)
    PoolPriority = _coconut.TypeAliasType("PoolPriority", '(_coconut.typing.Tuple[int, float])')  # type: _coconut.typing.TypeAlias  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    PoolPriority = _coconut_type_alias('PoolPriority', '(_coconut.typing.Tuple[int, float])', _coconut.globals())  #33 (line in Coconut source)


PoolException: PoolPriority = (0, 0.0)  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
PoolResume: PoolPriority = (1, 0.0)  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
PoolStart: PoolPriority = (2, 0.0)  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
PoolBatch: PoolPriority = (3, 0.0)  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


def PoolDeprioritize(priority: float) -> PoolPriority:  #41 (line in Coconut source)
    return (4, priority)  #41 (line in Coconut source)


# (each job's priority also has how many were added before it, so that they're in order)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(PoolDeprioritize)  #41 (line in Coconut source)


if TYPE_CHECKING:  #45 (line in Coconut source)
    _Jobs = _coconut.TypeAliasType("_Jobs", 'Heap[Entry[(_coconut.typing.Tuple[int, float, int]), IO[T.Any]]]')  # type: _coconut.typing.TypeAlias  #45 (line in Coconut source)
else:  #45 (line in Coconut source)
    _Jobs = _coconut_type_alias('_Jobs', 'Heap[Entry[(_coconut.typing.Tuple[int, float, int]), IO[T.Any]]]', _coconut.globals())  #45 (line in Coconut source)



# what's left to do, and how many jobs there have been
# how many threads are running a job, and how many there are, of how many there should be
# how many things that aren't on the pool will add a job
class _State(_coconut.NamedTuple("_State", [("jobs", '_Jobs'), ("added", 'int'), ("busy", 'int'), ("workers", 'int'), ("limit", 'int'), ("awaited", 'int'), ("failure", 'Maybe[BaseException]')])):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('jobs', 'added', 'busy', 'workers', 'limit', 'awaited', 'failure')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        jobs: _Jobs  #48 (line in Coconut source)
        added: int  #48 (line in Coconut source)
        busy: int  #48 (line in Coconut source)
        workers: int  #48 (line in Coconut source)
        limit: int  #48 (line in Coconut source)
        awaited: int  #48 (line in Coconut source)
        failure: Maybe[BaseException]  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (jobs, added, busy, workers, limit, awaited, failure,) = _coconut.data_field_getters(7)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('jobs', 'added', 'busy', 'workers', 'limit', 'awaited', 'failure'))  #48 (line in Coconut source)


class Pool(_coconut.NamedTuple("Pool", [("state", 'TVar[_State]'), ("threads", 'TVar[T.Tuple[Async[T.Any], ...]]')])):  #62 (line in Coconut source)
    """A number of threads, and jobs for them."""  #63 (line in Coconut source)


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('state', 'threads')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        state: TVar[_State]  #62 (line in Coconut source)
        threads: TVar[T.Tuple[Async[T.Any], ...]]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (state, threads,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('state', 'threads'))  #62 (line in Coconut source)

@_coconut_tco  #66 (line in Coconut source)
def _modify(pool: Pool, func: _coconut.typing.Callable[[_State], _State]) -> IO[Unit]:  #66 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #66 (line in Coconut source)
        modifyTVar(pool.state, func))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify)  #66 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def addPool(priority: PoolPriority, pool: Pool, job: IO[T.Any]) -> IO[Unit]:  #71 (line in Coconut source)
    """
    addPool :: PoolPriority -> Pool -> IO a -> IO ()
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(  #75 (line in Coconut source)
        pool,  #76 (line in Coconut source)
        lambda s: s._replace(  #77 (line in Coconut source)
            jobs=_Heap.insert(Entry((*priority, s.added), job), s.jobs),  #78 (line in Coconut source)
            added=s.added + 1))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPool)  #71 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def keepAlivePool(pool: Pool) -> IO[IO[Unit]]:  #84 (line in Coconut source)
    """
    keepAlivePool :: Pool -> IO (IO ())
    -- the pool doesn't finish until the resulting action has run
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_modify(pool, lambda s: s._replace(awaited=s.awaited + 1)), pure(  #89 (line in Coconut source)
        _modify(pool, lambda s: s._replace(awaited=s.awaited - 1))))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepAlivePool)  #84 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _next_job(pool: Pool) -> STM[Maybe[IO[T.Any]]]:  #94 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(pool.state), (lambda s: _take(pool, s, _Heap.uncons(s.jobs))))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_job)  #94 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    def _take(pool: Pool, s: _State, jobs: Maybe[(_coconut.typing.Tuple[Entry, _Jobs])]) -> STM[Maybe[IO[T.Any]]]:  #98 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        if (isinstance)(s.failure, Just) or s.workers > s.limit:  #104 (line in Coconut source)
            return _leave(pool, s)  #105 (line in Coconut source)
        if _coconut.isinstance(jobs, Just) and _coconut.bool():  #106 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(jobs))[0]  #106 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #106 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #106 (line in Coconut source)
            job = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            _coconut_case_jobs_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            return (seqM)(writeTVar(pool.state, s._replace(jobs=_coconut_case_jobs_0, busy=s.busy + 1)), pure(  #107 (line in Coconut source)
                Just(job.payload)))  #108 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #110 (line in Coconut source)
        if _coconut.is_instance(jobs, _coconut_case_instance_0):  #110 (line in Coconut source)
            if not s.busy and not s.awaited:  #110 (line in Coconut source)
                return _leave(pool, s)  #110 (line in Coconut source)
        return retry  #111 (line in Coconut source)


else:  #98 (line in Coconut source)
    @_coconut_tco  #98 (line in Coconut source)
    @_coconut_match_params('3 pool, s, jobs', {"pool": 'Pool', "s": '_State', "jobs": 'Maybe[(_coconut.typing.Tuple[Entry, _Jobs])]', "return": 'STM[Maybe[IO[T.Any]]]'})  #98 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #98 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #98 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #98 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #98 (line in Coconut source)
        if not _coconut_match_check_0:  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pool" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #100 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #100 (line in Coconut source)
                s = _coconut_match_set_name_s  #100 (line in Coconut source)
                if (isinstance)(s.failure, Just) or s.workers > s.limit:  #104 (line in Coconut source)

                    return _coconut_tail_call_of(_leave)(pool, s)  #105 (line in Coconut source)
                else:  #104 (line in Coconut source)
                    _coconut_match_check_0 = False  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pool" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #106 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #106 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #106 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #106 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #106 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #106 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2):  #106 (line in Coconut source)
                            _coconut_match_set_name_job = _coconut_match_temp_2[0]  #106 (line in Coconut source)
                            _coconut_match_set_name_jobs = _coconut_match_temp_2[1]  #106 (line in Coconut source)
                            if not _coconut_match_kwargs:  #106 (line in Coconut source)
                                _coconut_match_check_0 = True  #106 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #106 (line in Coconut source)
                        _coconut_match_check_0 = None  #106 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Just, 'Just', 1, ())  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #106 (line in Coconut source)
                s = _coconut_match_set_name_s  #106 (line in Coconut source)
                job = _coconut_match_set_name_job  #106 (line in Coconut source)
                jobs = _coconut_match_set_name_jobs  #106 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #106 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(pool, s, Just((job, jobs)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(pool.state, s._replace(jobs=jobs, busy=s.busy + 1)), pure(  #107 (line in Coconut source)
                    Just(job.payload)))  #108 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pool" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #110 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #110 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #110 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #110 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_4 is None:  #110 (line in Coconut source)
                        _coconut_match_check_0 = None  #110 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_3, Nothing, 'Nothing', 0, ())  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #110 (line in Coconut source)
                s = _coconut_match_set_name_s  #110 (line in Coconut source)
                if not s.busy and not s.awaited:  #110 (line in Coconut source)

                    return _coconut_tail_call_of(_leave)(pool, s)  #110 (line in Coconut source)
                else:  #110 (line in Coconut source)
                    _coconut_match_check_0 = False  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            if _coconut_match_args_len == 3:  #111 (line in Coconut source)
                if not _coconut_match_kwargs:  #111 (line in Coconut source)
                    _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)

                return retry  #111 (line in Coconut source)



        if not _coconut_match_check_0:  #98 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #98 (line in Coconut source)




@_coconut_tco  #114 (line in Coconut source)
def _leave(pool: Pool, s: _State) -> STM[Maybe[IO[T.Any]]]:  #114 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(writeTVar(pool.state, s._replace(workers=s.workers - 1)), pure(nothing))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leave)  #114 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _work(pool: Pool) -> IO[Unit]:  #118 (line in Coconut source)
    """Runs jobs until there are none, and nothing that could add one."""  #119 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(_next_job(pool)), _coconut_lambda_partial(maybe,  #120 (line in Coconut source)
        pure(()),  #121 (line in Coconut source)
        lambda job: (bind)((bind)(try_(job, BaseException),  #122 (line in Coconut source)
            (lambda result: _modify(pool, _coconut_partial(_finished, result)))),  #123 (line in Coconut source)
        (lambda _: _work(pool)))))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work)  #118 (line in Coconut source)


if TYPE_CHECKING:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    def _finished(result: Either[BaseException, T.Any], s: _State) -> _State:  #128 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_item_1 = result  #130 (line in Coconut source)
        if _coconut.bool():  #130 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, Left)  #130 (line in Coconut source)
            exc = _coconut.data_fields_tuple(_coconut.fields_of(Left)(_coconut_case_item_1))[0]  #130 (line in Coconut source)
            if s.failure == nothing:  #130 (line in Coconut source)
                return s._replace(  #130 (line in Coconut source)
                    busy=s.busy - 1, failure=Just(exc))  #131 (line in Coconut source)
        return s._replace(busy=s.busy - 1)  #133 (line in Coconut source)


else:  #128 (line in Coconut source)
    @_coconut_tco  #128 (line in Coconut source)
    @_coconut_match_params('1 result, s', {"result": 'Either[BaseException, T.Any]', "s": '_State', "return": '_State'})  #128 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #128 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #128 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #128 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #128 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #128 (line in Coconut source)
        if not _coconut_match_check_1:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #130 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #130 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_6  #130 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_7[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_1 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #130 (line in Coconut source)
                        _coconut_match_check_1 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_5, Left, 'Left', 1, ())  #130 (line in Coconut source)
            if _coconut_match_check_1:  #130 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #130 (line in Coconut source)
                s = _coconut_match_set_name_s  #130 (line in Coconut source)
                if s.failure == nothing:  #130 (line in Coconut source)

                    return _coconut_tail_call_of(s._replace)(  #130 (line in Coconut source)
                        busy=s.busy - 1, failure=Just(exc))  #131 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_1 = False  #130 (line in Coconut source)

        if not _coconut_match_check_1:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #133 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #133 (line in Coconut source)
                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                    _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)
                s = _coconut_match_set_name_s  #133 (line in Coconut source)

                return _coconut_tail_call_of(s._replace)(busy=s.busy - 1)  #133 (line in Coconut source)



        if not _coconut_match_check_1:  #128 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #128 (line in Coconut source)




@_coconut_tco  #136 (line in Coconut source)
def _fork(pool: Pool) -> IO[Unit]:  #136 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #136 (line in Coconut source)
        lambda _: (bind)(asyncWithUnmask(lambda unmask: unmask(_work(pool))),  #137 (line in Coconut source)
            (lambda thread: atomically(modifyTVar(pool.threads, lambda threads: (*threads, thread))))))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fork)  #136 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def increasePool(pool: Pool) -> IO[IO[Unit]]:  #143 (line in Coconut source)
    """
    increasePool :: Pool -> IO (IO ())
    -- one more thread, until the resulting action has run
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(  #148 (line in Coconut source)
        (seqM)(  #150 (line in Coconut source)
        _resize(pool, 1),  #149 (line in Coconut source)
        _fork(pool)),  #150 (line in Coconut source)
        pure(_modify(pool, lambda s: s._replace(limit=s.limit - 1))))  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(increasePool)  #143 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _resize(pool: Pool, n: int) -> IO[Unit]:  #155 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(pool, lambda s: s._replace(limit=s.limit + n, workers=s.workers + n))  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resize)  #155 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _wait_for_pool(pool: Pool) -> IO[Unit]:  #159 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #159 (line in Coconut source)
        (bind)  #161 (line in Coconut source)
        (  #159 (line in Coconut source)
        readTVar(pool.state),  #160 (line in Coconut source)
        (lambda s: pure(()) if (isinstance)(s.failure, Just) or not s.workers else retry)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_pool)  #159 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def runPool(threads: int, start: _coconut.typing.Callable[[Pool], IO[T.Any]]) -> IO[Unit]:  #165 (line in Coconut source)
    """
    runPool :: Int -> (Pool -> IO ()) -> IO ()
    -- runs the jobs that start adds, and the ones that they do; if one
    --  raises an exception, the rest are stopped. With one thread, it's
    --  this one.
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(  #172 (line in Coconut source)
        (bind)(newTVar(_State(_Heap.empty, 0, 0, 0, 0, 0, nothing)),  #173 (line in Coconut source)
            (lambda state: (fmap)(lambda forked: Pool(state, forked), newTVar(()))))),  #174 (line in Coconut source)
        (lambda pool: _run_pool(threads, pool, start)))  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPool)  #165 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def _run_pool(threads: int, pool: Pool, start: _coconut.typing.Callable[[Pool], IO[T.Any]]) -> IO[Unit]:  #179 (line in Coconut source)
    return _coconut_tail_call_of((bind))((seqM)(  #187 (line in Coconut source)
        (finally_)(  #185 (line in Coconut source)
        ((seqM)(  #184 (line in Coconut source)
        (seqM)(  #182 (line in Coconut source)
        (seqM)(  #181 (line in Coconut source)
        start(pool),  #180 (line in Coconut source)
        _resize(pool, threads)), (  #181 (line in Coconut source)
            _work(pool) if threads == 1 else mapM_(lambda _: _fork(pool), range(threads)))),  #183 (line in Coconut source)
        _wait_for_pool(pool))),  #184 (line in Coconut source)
        ((bind)(readTVarIO(pool.threads), cancelMany))),  #186 (line in Coconut source)
        readTVarIO(pool.state)), (lambda s: maybe(pure(()), throwIO, s.failure)))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_pool)  #179 (line in Coconut source)


__all__ = [  #190 (line in Coconut source)
    "PoolException",  #191 (line in Coconut source)
    "PoolResume",  #192 (line in Coconut source)
    "PoolStart",  #193 (line in Coconut source)
    "PoolBatch",  #194 (line in Coconut source)
    "PoolDeprioritize",  #195 (line in Coconut source)
    "Pool",  #196 (line in Coconut source)
    "addPool",  #197 (line in Coconut source)
    "keepAlivePool",  #198 (line in Coconut source)
    "increasePool",  #199 (line in Coconut source)
    "runPool",  #200 (line in Coconut source)
    "PoolPriority"]  #201 (line in Coconut source)
