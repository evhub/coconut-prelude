#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcfdd3aa2

# Compiled with Coconut version 3.4.0-post_dev35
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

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



class _State(_coconut.typing.NamedTuple("_State", [("jobs", '_Jobs'), ("added", 'int'), ("busy", 'int'), ("workers", 'int'), ("limit", 'int'), ("awaited", 'int'), ("failure", 'Maybe[BaseException]')])):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('jobs', 'added', 'busy', 'workers', 'limit', 'awaited', 'failure')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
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


class Pool(_coconut.typing.NamedTuple("Pool", [("state", 'TVar[_State]'), ("threads", 'TVar[T.Tuple[Async[T.Any], ...]]')])):  #62 (line in Coconut source)
    """A number of threads, and jobs for them."""  #63 (line in Coconut source)


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('state', 'threads')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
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
    return _coconut_tail_call_of(atomically)(modifyTVar(pool.state, func))  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_modify)  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def addPool(priority: PoolPriority, pool: Pool, job: IO[T.Any]) -> IO[Unit]:  #69 (line in Coconut source)
    """
    addPool :: PoolPriority -> Pool -> IO a -> IO ()
    """  #72 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(pool, lambda s: s._replace(jobs=_Heap.insert(Entry((*priority, s.added), job), s.jobs), added=s.added + 1))  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addPool)  #69 (line in Coconut source)


@_coconut_tco  #76 (line in Coconut source)
def keepAlivePool(pool: Pool) -> IO[IO[Unit]]:  #76 (line in Coconut source)
    """
    keepAlivePool :: Pool -> IO (IO ())
    -- the pool doesn't finish until the resulting action has run
    """  #80 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(_modify(pool, lambda s: s._replace(awaited=s.awaited + 1)), pure(  #81 (line in Coconut source)
        _modify(pool, lambda s: s._replace(awaited=s.awaited - 1))))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(keepAlivePool)  #76 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _next_job(pool: Pool) -> STM[Maybe[IO[T.Any]]]:  #86 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readTVar(pool.state), (lambda s: _take(pool, s, _Heap.uncons(s.jobs))))  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_job)  #86 (line in Coconut source)


if TYPE_CHECKING:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    def _take(pool: Pool, s: _State, jobs: Maybe[(_coconut.typing.Tuple[Entry, _Jobs])]) -> STM[Maybe[IO[T.Any]]]:  #90 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #90 (line in Coconut source)
else:  #90 (line in Coconut source)
    @_coconut_tco  #90 (line in Coconut source)
    @_coconut_match_params('3 pool, s, jobs', {"pool": 'Pool', "s": '_State', "jobs": 'Maybe[(_coconut.typing.Tuple[Entry, _Jobs])]', "return": 'STM[Maybe[IO[T.Any]]]'})  #91 (line in Coconut source)
    def _take(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #90 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #90 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #90 (line in Coconut source)

        if TYPE_CHECKING:  #90 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #90 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #90 (line in Coconut source)
        if not _coconut_match_check_0:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_sentinel  #92 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #92 (line in Coconut source)
                pool = _coconut_sentinel  #92 (line in Coconut source)
                s = _coconut_sentinel  #92 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pool" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #92 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_match_args[0]  #92 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #92 (line in Coconut source)
                if not _coconut_match_kwargs:  #92 (line in Coconut source)
                    _coconut_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_match_check_0:  #92 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #92 (line in Coconut source)
                s = _coconut_match_set_name_s  #92 (line in Coconut source)
                if (isinstance)(s.failure, Just) or s.workers > s.limit:  #92 (line in Coconut source)

                    return _coconut_tail_call_of(_leave)(pool, s)  #92 (line in Coconut source)
                else:  #92 (line in Coconut source)
                    _coconut_match_check_0 = False  #92 (line in Coconut source)

        if not _coconut_match_check_0:  #93 (line in Coconut source)
            if TYPE_CHECKING:  #93 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #93 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_sentinel  #93 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #93 (line in Coconut source)
                _coconut_match_set_name_job = _coconut_sentinel  #93 (line in Coconut source)
                _coconut_match_set_name_jobs = _coconut_sentinel  #93 (line in Coconut source)
                pool = _coconut_sentinel  #93 (line in Coconut source)
                s = _coconut_sentinel  #93 (line in Coconut source)
                job = _coconut_sentinel  #93 (line in Coconut source)
                jobs = _coconut_sentinel  #93 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pool" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #93 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_match_args[0]  #93 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #93 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #93 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Just):  #93 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #93 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #93 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[0]  #93 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_2) == 2):  #93 (line in Coconut source)
                            _coconut_match_set_name_job = _coconut_match_temp_2[0]  #93 (line in Coconut source)
                            _coconut_match_set_name_jobs = _coconut_match_temp_2[1]  #93 (line in Coconut source)
                            if not _coconut_match_kwargs:  #93 (line in Coconut source)
                                _coconut_match_check_0 = True  #93 (line in Coconut source)
            if _coconut_match_check_0:  #93 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #93 (line in Coconut source)
                s = _coconut_match_set_name_s  #93 (line in Coconut source)
                job = _coconut_match_set_name_job  #93 (line in Coconut source)
                jobs = _coconut_match_set_name_jobs  #93 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #93 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _take:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #93 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(writeTVar(pool.state, s._replace(jobs=jobs, busy=s.busy + 1)), pure(Just(job.payload)))  #94 (line in Coconut source)

        if not _coconut_match_check_0:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #95 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_sentinel  #95 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #95 (line in Coconut source)
                pool = _coconut_sentinel  #95 (line in Coconut source)
                s = _coconut_sentinel  #95 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("pool" not in _coconut_match_kwargs) and ("s" not in _coconut_match_kwargs):  #95 (line in Coconut source)
                _coconut_match_set_name_pool = _coconut_match_args[0]  #95 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_args[1]  #95 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[2]  #95 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Nothing):  #95 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #95 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #95 (line in Coconut source)
                        if not _coconut_match_kwargs:  #95 (line in Coconut source)
                            _coconut_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_match_check_0:  #95 (line in Coconut source)
                pool = _coconut_match_set_name_pool  #95 (line in Coconut source)
                s = _coconut_match_set_name_s  #95 (line in Coconut source)
                if not s.busy and not s.awaited:  #95 (line in Coconut source)

                    return _coconut_tail_call_of(_leave)(pool, s)  #95 (line in Coconut source)
                else:  #95 (line in Coconut source)
                    _coconut_match_check_0 = False  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #96 (line in Coconut source)
            if _coconut_match_args_len == 3:  #96 (line in Coconut source)
                if not _coconut_match_kwargs:  #96 (line in Coconut source)
                    _coconut_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_match_check_0:  #96 (line in Coconut source)

                return retry  #96 (line in Coconut source)



        if _coconut_match_check_0 is False:  #90 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _take:', _coconut_match_args, _coconut_match_kwargs)  #90 (line in Coconut source)




@_coconut_tco  #99 (line in Coconut source)
def _leave(pool: Pool, s: _State) -> STM[Maybe[IO[T.Any]]]:  #99 (line in Coconut source)
    return _coconut_tail_call_of((seqM))(writeTVar(pool.state, s._replace(workers=s.workers - 1)), pure(nothing))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leave)  #99 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def _work(pool: Pool) -> IO[Unit]:  #103 (line in Coconut source)
    """Runs jobs until there are none, and nothing that could add one."""  #104 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(_next_job(pool)), _coconut_lambda_partial(maybe,  #105 (line in Coconut source)
        pure(()),  #106 (line in Coconut source)
        lambda job: (bind)((bind)(try_(job, BaseException), (lambda result: _modify(pool, _coconut_partial(_finished, result)))), (lambda _: _work(pool)))))  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_work)  #103 (line in Coconut source)


if TYPE_CHECKING:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    def _finished(result: Either[BaseException, T.Any], s: _State) -> _State:  #111 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    @_coconut_tco  #111 (line in Coconut source)
    @_coconut_match_params('1 result, s', {"result": 'Either[BaseException, T.Any]', "s": '_State', "return": '_State'})  #112 (line in Coconut source)
    def _finished(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #111 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #111 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #111 (line in Coconut source)

        if TYPE_CHECKING:  #111 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #111 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #111 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #111 (line in Coconut source)
        if not _coconut_match_check_1:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if TYPE_CHECKING:  #113 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_sentinel  #113 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #113 (line in Coconut source)
                exc = _coconut_sentinel  #113 (line in Coconut source)
                s = _coconut_sentinel  #113 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #113 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #113 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Left):  #113 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_5, Left, 'Left', 1)  # type: _coconut_matched_fields  #113 (line in Coconut source)
                    _coconut_match_set_name_s = _coconut_match_temp_6  #113 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #113 (line in Coconut source)
                        _coconut_match_set_name_exc = _coconut_match_temp_7[0]  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_1 = True  #113 (line in Coconut source)
            if _coconut_match_check_1:  #113 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #113 (line in Coconut source)
                s = _coconut_match_set_name_s  #113 (line in Coconut source)
                if s.failure == nothing:  #113 (line in Coconut source)

                    return _coconut_tail_call_of(s._replace)(busy=s.busy - 1, failure=Just(exc))  #113 (line in Coconut source)
                else:  #113 (line in Coconut source)
                    _coconut_match_check_1 = False  #113 (line in Coconut source)

        if not _coconut_match_check_1:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #114 (line in Coconut source)
            if TYPE_CHECKING:  #114 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #114 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #114 (line in Coconut source)
                s = _coconut_sentinel  #114 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #114 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #114 (line in Coconut source)
                if not _coconut_match_kwargs:  #114 (line in Coconut source)
                    _coconut_match_check_1 = True  #114 (line in Coconut source)
            if _coconut_match_check_1:  #114 (line in Coconut source)
                s = _coconut_match_set_name_s  #114 (line in Coconut source)

                return _coconut_tail_call_of(s._replace)(busy=s.busy - 1)  #114 (line in Coconut source)



        if _coconut_match_check_1 is False:  #111 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _finished:', _coconut_match_args, _coconut_match_kwargs)  #111 (line in Coconut source)




@_coconut_tco  #117 (line in Coconut source)
def _fork(pool: Pool) -> IO[Unit]:  #117 (line in Coconut source)
    return _coconut_tail_call_of(mask)(  #117 (line in Coconut source)
        lambda _: (bind)(asyncWithUnmask(lambda unmask: unmask(_work(pool))),  #118 (line in Coconut source)
            (lambda thread: atomically(modifyTVar(pool.threads, lambda threads: (*threads, thread))))))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fork)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def increasePool(pool: Pool) -> IO[IO[Unit]]:  #124 (line in Coconut source)
    """
    increasePool :: Pool -> IO (IO ())
    -- one more thread, until the resulting action has run
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of((seqM))((seqM)(_resize(pool, 1), _fork(pool)), pure(_modify(pool, lambda s: s._replace(limit=s.limit - 1))))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(increasePool)  #124 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def _resize(pool: Pool, n: int) -> IO[Unit]:  #132 (line in Coconut source)
    return _coconut_tail_call_of(_modify)(pool, lambda s: s._replace(limit=s.limit + n, workers=s.workers + n))  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resize)  #132 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def _wait_for_pool(pool: Pool) -> IO[Unit]:  #136 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #136 (line in Coconut source)
        (bind)  #137 (line in Coconut source)
        (  #136 (line in Coconut source)
        readTVar(pool.state), (lambda s: pure(()) if (isinstance)(s.failure, Just) or not s.workers else retry)))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wait_for_pool)  #136 (line in Coconut source)


@_coconut_tco  #141 (line in Coconut source)
def runPool(threads: int, start: _coconut.typing.Callable[[Pool], IO[T.Any]]) -> IO[Unit]:  #141 (line in Coconut source)
    """
    runPool :: Int -> (Pool -> IO ()) -> IO ()
    -- runs the jobs that start adds, and the ones that they do; if one
    --  raises an exception, the rest are stopped. With one thread, it's
    --  this one.
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of((bind))(atomically(  #148 (line in Coconut source)
        (bind)(newTVar(_State(_Heap.empty, 0, 0, 0, 0, 0, nothing)),  #149 (line in Coconut source)
            (lambda state: (fmap)(lambda forked: Pool(state, forked), newTVar(()))))),  #150 (line in Coconut source)
        (lambda pool: _run_pool(threads, pool, start)))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runPool)  #141 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def _run_pool(threads: int, pool: Pool, start: _coconut.typing.Callable[[Pool], IO[T.Any]]) -> IO[Unit]:  #155 (line in Coconut source)
    return _coconut_tail_call_of((bind))((seqM)(  #161 (line in Coconut source)
        (finally_)(  #159 (line in Coconut source)
        ((seqM)((seqM)(  #158 (line in Coconut source)
        (seqM)(  #157 (line in Coconut source)
        start(pool),  #156 (line in Coconut source)
        _resize(pool, threads)),  #157 (line in Coconut source)
        (_work(pool) if threads == 1 else mapM_(lambda _: _fork(pool), range(threads)))), _wait_for_pool(pool))),  #158 (line in Coconut source)
        ((bind)(readTVarIO(pool.threads), cancelMany))),  #160 (line in Coconut source)
        readTVarIO(pool.state)), (lambda s: maybe(pure(()), throwIO, s.failure)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_pool)  #155 (line in Coconut source)


__all__ = [  #164 (line in Coconut source)
    "PoolException",  #165 (line in Coconut source)
    "PoolResume",  #166 (line in Coconut source)
    "PoolStart",  #167 (line in Coconut source)
    "PoolBatch",  #168 (line in Coconut source)
    "PoolDeprioritize",  #169 (line in Coconut source)
    "Pool",  #170 (line in Coconut source)
    "addPool",  #171 (line in Coconut source)
    "keepAlivePool",  #172 (line in Coconut source)
    "increasePool",  #173 (line in Coconut source)
    "runPool",  #174 (line in Coconut source)
    "PoolPriority"]  #175 (line in Coconut source)
