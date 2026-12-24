#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4cdfed8

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_unliftio.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Exception.Safe, Control.Monad.IO.Unlift, UnliftIO, and System.IO.Temp (many from their own test suites)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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



import os  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.UnliftIO import AsyncCancelled  #7 (line in Coconut source)
from prelude.UnliftIO import ReadMode  #7 (line in Coconut source)
from prelude.UnliftIO import Concurrently  #7 (line in Coconut source)
from prelude.UnliftIO import EmptyWithNoAlternative  #7 (line in Coconut source)
from prelude.UnliftIO import Memoized  #7 (line in Coconut source)
from prelude.UnliftIO import StringException  #7 (line in Coconut source)
from prelude.UnliftIO import askRunInIO  #8 (line in Coconut source)
from prelude.UnliftIO import askUnliftIO  #8 (line in Coconut source)
from prelude.UnliftIO import asyncWithUnmask  #8 (line in Coconut source)
from prelude.UnliftIO import async_  #8 (line in Coconut source)
from prelude.UnliftIO import atomicModifyIORef  #8 (line in Coconut source)
from prelude.UnliftIO import atomically  #8 (line in Coconut source)
from prelude.UnliftIO import bracket_  #8 (line in Coconut source)
from prelude.UnliftIO import cancel  #9 (line in Coconut source)
from prelude.UnliftIO import catchSyncOrAsync  #9 (line in Coconut source)
from prelude.UnliftIO import checkSTM  #9 (line in Coconut source)
from prelude.UnliftIO import conc  #9 (line in Coconut source)
from prelude.UnliftIO import concurrently  #9 (line in Coconut source)
from prelude.UnliftIO import displayException  #9 (line in Coconut source)
from prelude.UnliftIO import evaluate  #9 (line in Coconut source)
from prelude.UnliftIO import evaluateDeep  #10 (line in Coconut source)
from prelude.UnliftIO import fromEither  #10 (line in Coconut source)
from prelude.UnliftIO import fromEitherIO  #10 (line in Coconut source)
from prelude.UnliftIO import fromEitherM  #10 (line in Coconut source)
from prelude.UnliftIO import fromExceptionUnwrap  #10 (line in Coconut source)
from prelude.UnliftIO import getMonotonicTime  #11 (line in Coconut source)
from prelude.UnliftIO import handleAny  #11 (line in Coconut source)
from prelude.UnliftIO import impureThrow  #11 (line in Coconut source)
from prelude.UnliftIO import liftIO  #11 (line in Coconut source)
from prelude.UnliftIO import liftIOOp  #11 (line in Coconut source)
from prelude.UnliftIO import mapConcurrently  #11 (line in Coconut source)
from prelude.UnliftIO import mapExceptionM  #12 (line in Coconut source)
from prelude.UnliftIO import memoizeMVar  #12 (line in Coconut source)
from prelude.UnliftIO import memoizeRef  #12 (line in Coconut source)
from prelude.UnliftIO import modifyIORef  #12 (line in Coconut source)
from prelude.UnliftIO import modifyTVar  #12 (line in Coconut source)
from prelude.UnliftIO import newEmptyMVar  #12 (line in Coconut source)
from prelude.UnliftIO import newIORef  #12 (line in Coconut source)
from prelude.UnliftIO import newMVar  #13 (line in Coconut source)
from prelude.UnliftIO import newQSem  #13 (line in Coconut source)
from prelude.UnliftIO import newQSemN  #13 (line in Coconut source)
from prelude.UnliftIO import newTVarIO  #13 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrently  #13 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrentlyN  #13 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrentlyN_  #14 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrently_  #14 (line in Coconut source)
from prelude.UnliftIO import pooledMapConcurrently  #14 (line in Coconut source)
from prelude.UnliftIO import pooledMapConcurrentlyN  #15 (line in Coconut source)
from prelude.UnliftIO import pooledMapConcurrently_  #15 (line in Coconut source)
from prelude.UnliftIO import pooledReplicateConcurrently  #15 (line in Coconut source)
from prelude.UnliftIO import pooledReplicateConcurrentlyN  #16 (line in Coconut source)
from prelude.UnliftIO import pooledReplicateConcurrentlyN_  #16 (line in Coconut source)
from prelude.UnliftIO import pooledReplicateConcurrently_  #16 (line in Coconut source)
from prelude.UnliftIO import pureTry  #17 (line in Coconut source)
from prelude.UnliftIO import pureTryDeep  #17 (line in Coconut source)
from prelude.UnliftIO import putMVar  #17 (line in Coconut source)
from prelude.UnliftIO import race  #17 (line in Coconut source)
from prelude.UnliftIO import readIORef  #17 (line in Coconut source)
from prelude.UnliftIO import readTVar  #17 (line in Coconut source)
from prelude.UnliftIO import readTVarIO  #17 (line in Coconut source)
from prelude.UnliftIO import replicateConcurrently  #18 (line in Coconut source)
from prelude.UnliftIO import runConc  #18 (line in Coconut source)
from prelude.UnliftIO import runConcurrently  #18 (line in Coconut source)
from prelude.UnliftIO import runMemoized  #18 (line in Coconut source)
from prelude.UnliftIO import stringException  #18 (line in Coconut source)
from prelude.UnliftIO import takeMVar  #18 (line in Coconut source)
from prelude.UnliftIO import throwIO  #19 (line in Coconut source)
from prelude.UnliftIO import throwTo  #19 (line in Coconut source)
from prelude.UnliftIO import timeout  #19 (line in Coconut source)
from prelude.UnliftIO import toAsyncException  #19 (line in Coconut source)
from prelude.UnliftIO import toIO  #19 (line in Coconut source)
from prelude.UnliftIO import toSyncException  #19 (line in Coconut source)
from prelude.UnliftIO import trySyncOrAsync  #19 (line in Coconut source)
from prelude.UnliftIO import unliftIO  #20 (line in Coconut source)
from prelude.UnliftIO import wait  #20 (line in Coconut source)
from prelude.UnliftIO import withAsync  #20 (line in Coconut source)
from prelude.UnliftIO import withAsyncWithUnmask  #20 (line in Coconut source)
from prelude.UnliftIO import withFile  #20 (line in Coconut source)
from prelude.UnliftIO import withMVar  #20 (line in Coconut source)
from prelude.UnliftIO import withQSem  #20 (line in Coconut source)
from prelude.UnliftIO import withQSemN  #20 (line in Coconut source)
from prelude.UnliftIO import withRunInIO  #20 (line in Coconut source)
from prelude.UnliftIO import withSystemTempDirectory  #31 (line in Coconut source)
from prelude.UnliftIO import withSystemTempFile  #31 (line in Coconut source)
from prelude.UnliftIO import withUnliftIO  #31 (line in Coconut source)
from prelude.UnliftIO import wrappedWithRunInIO  #31 (line in Coconut source)
from prelude.UnliftIO import writeIORef  #31 (line in Coconut source)
from prelude.Prelude import Just  #32 (line in Coconut source)
from prelude.Prelude import Left  #32 (line in Coconut source)
from prelude.Prelude import Monadic  #32 (line in Coconut source)
from prelude.Prelude import Right  #32 (line in Coconut source)
from prelude.Prelude import asTypeOf  #32 (line in Coconut source)
from prelude.Prelude import bind  #32 (line in Coconut source)
from prelude.Prelude import liftA2  #32 (line in Coconut source)
from prelude.Prelude import mappend  #32 (line in Coconut source)
from prelude.Prelude import nothing  #32 (line in Coconut source)
from prelude.Prelude import pure  #32 (line in Coconut source)
from prelude.Prelude import putStr  #32 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #33 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #33 (line in Coconut source)
from prelude.base.do_notation import do  #34 (line in Coconut source)
from prelude.base.classes import fmap  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.io import unIO  #36 (line in Coconut source)
from prelude.Control.Applicative import empty  #37 (line in Coconut source)
from prelude.Control.Monad.State.Class import modify  #38 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #39 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #39 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #40 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #41 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #41 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #42 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #43 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #43 (line in Coconut source)
import prelude.Control.Exception as E  #44 (line in Coconut source)
from prelude.Control.Exception import Safe  #45 (line in Coconut source)
from prelude.Control.Monad import STM  #46 (line in Coconut source)
from prelude.GHC.Conc import ThreadFinished  #47 (line in Coconut source)
from prelude.GHC.Conc import threadStatus  #47 (line in Coconut source)
from prelude.UnliftIO.Concurrent import forkIO  #48 (line in Coconut source)
from prelude.UnliftIO.Concurrent import forkIOWithUnmask  #48 (line in Coconut source)
from prelude.UnliftIO.Concurrent import myThreadId  #48 (line in Coconut source)
from prelude.UnliftIO.Concurrent import threadDelay  #48 (line in Coconut source)
from prelude.UnliftIO.Directory import doesDirectoryExist  #49 (line in Coconut source)
from prelude.UnliftIO.Directory import doesFileExist  #49 (line in Coconut source)
from prelude.System.IO.Temp import writeSystemTempFile  #50 (line in Coconut source)
from prelude.tests.helpers import raised  #51 (line in Coconut source)


class Exception1(Exception):  #54 (line in Coconut source)
    pass  #54 (line in Coconut source)


class Exception2(Exception):  #57 (line in Coconut source)
    pass  #57 (line in Coconut source)


exception1 = Exception1()  #60 (line in Coconut source)
killed = E.ThreadKilled()  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def run_reader(m):  #64 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runReaderT(m, 10))  #64 (line in Coconut source)


# Control.Exception.Safe:



exceptions = [  #70 (line in Coconut source)
    (OverflowError(), True), (killed, False), (E.BlockedIndefinitelyOnMVar(), True), (KeyboardInterrupt(), False),  #71 (line in Coconut source)
    (SystemExit(1), True)]  #72 (line in Coconut source)


def test_sync_and_async():  #76 (line in Coconut source)
    assert [Safe.isSyncException(e) for e, _ in exceptions] == [sync for _, sync in exceptions]  #77 (line in Coconut source)
    assert [Safe.isAsyncException(e) for e, _ in exceptions] == [not sync for _, sync in exceptions]  #78 (line in Coconut source)
    assert all((Safe.isSyncException(Safe.toSyncException(e)) for e, _ in exceptions))  #79 (line in Coconut source)
    assert all((Safe.isAsyncException(Safe.toAsyncException(e)) for e, _ in exceptions))  #80 (line in Coconut source)
    assert fromExceptionUnwrap(Exception1, toAsyncException(exception1)) == Just(exception1)  #81 (line in Coconut source)
    assert fromExceptionUnwrap(E.ThreadKilled, toSyncException(killed)) == Just(killed)  #82 (line in Coconut source)
    assert fromExceptionUnwrap(Exception2, toAsyncException(exception1)) == nothing  #83 (line in Coconut source)
    assert str(toSyncException(killed)) == "thread killed" == displayException(toSyncException(killed))  #84 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(Safe.throwM(killed))), Safe.SyncExceptionWrapper)  #85 (line in Coconut source)



def test_catching_only_sync():  #88 (line in Coconut source)
    assert [  #89 (line in Coconut source)
        raised(lambda: unIO(Safe.catchAny(E.throwIO(e), lambda _: pure("caught")))) is None for e, _ in exceptions  #90 (line in Coconut source)
        ] == [sync for _, sync in exceptions]  #91 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def _coconut_lambda_0(e: Exception1):  #92 (line in Coconut source)
        return _coconut_tail_call_of(pure)(e)  #92 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"Exception1": lambda: Exception1})  #92 (line in Coconut source)



    assert unIO(Safe.catch(Safe.throwIO(exception1), _coconut_lambda_0)) is exception1  #92 (line in Coconut source)
    def _coconut_lambda_builder_0():  #93 (line in Coconut source)
        @_coconut_tco  #93 (line in Coconut source)
        def _coconut_lambda_1(_: Exception2):  #93 (line in Coconut source)
            return _coconut_tail_call_of(pure)(1)  #93 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"Exception2": lambda: Exception2})  #93 (line in Coconut source)



        return _coconut_lambda_1  #94 (line in Coconut source)
    assert raised(lambda: unIO(Safe.catch(Safe.throwIO(exception1), _coconut_lambda_builder_0()))) is exception1  #93 (line in Coconut source)
    assert unIO(Safe.tryAny(Safe.throwIO(exception1))) == Left(exception1) and unIO(Safe.try_(IO(lambda: 1))) == Right(1)  #94 (line in Coconut source)
    assert unIO(Safe.catchIO(E.throwIO(OSError("x")), lambda e: pure(str(e)))) == "x"  #95 (line in Coconut source)
    assert raised(lambda: unIO(Safe.try_(E.throwIO(killed), BaseException))) is killed  #96 (line in Coconut source)
    assert unIO(Safe.tryAsync(E.throwIO(killed), BaseException)) == Left(killed)  #97 (line in Coconut source)

    @_coconut_tco  #99 (line in Coconut source)
    def first_arg(e: Exception1):  #99 (line in Coconut source)
        if e.args:  #99 (line in Coconut source)
            return _coconut_tail_call_of(Just)(e.args[0])  #99 (line in Coconut source)
        return nothing  #99 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(first_arg, None, lambda: {"Exception1": lambda: Exception1})  #99 (line in Coconut source)


    assert unIO(Safe.catchJust(first_arg, Safe.throwIO(Exception1("arg")), pure)) == "arg"  #100 (line in Coconut source)
    assert unIO(Safe.tryJust(first_arg, Safe.throwIO(Exception1("arg")))) == Left("arg")  #101 (line in Coconut source)
    assert raised(lambda: unIO(Safe.catchJust(first_arg, Safe.throwIO(exception1), pure))) is exception1  #102 (line in Coconut source)
    @_coconut_tco  #103 (line in Coconut source)
    def _coconut_lambda_2(_: Exception1):  #103 (line in Coconut source)
        return _coconut_tail_call_of(pure)(1)  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"Exception1": lambda: Exception1})  #103 (line in Coconut source)



    @_coconut_tco  #104 (line in Coconut source)
    def _coconut_lambda_3(_: Exception2):  #104 (line in Coconut source)
        return _coconut_tail_call_of(pure)(2)  #104 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"Exception2": lambda: Exception2})  #103 (line in Coconut source)



    handlers = [Safe.Handler(_coconut_lambda_2), Safe.Handler(_coconut_lambda_3)]  #103 (line in Coconut source)
    assert unIO(Safe.catches(Safe.throwIO(Exception2()), handlers)) == 2  #104 (line in Coconut source)

    def fail_later():  #106 (line in Coconut source)
        yield 1  #107 (line in Coconut source)
        raise exception1  #108 (line in Coconut source)


    assert unIO(Safe.tryAnyDeep(IO(lambda: map(ident, fail_later())))) == Left(exception1)  #110 (line in Coconut source)
    assert unIO(Safe.tryDeep(IO(lambda: [1, [2,]]))) == Right([1, [2,]])  #111 (line in Coconut source)



def test_throw_string():  #114 (line in Coconut source)
    exc = raised(lambda: unIO(Safe.throwString("foo")))  #115 (line in Coconut source)
    assert (isinstance)(exc, StringException) and exc.message == "foo"  #116 (line in Coconut source)
    assert str(exc).startswith("throwString called with:\n\nfoo\n") and "test_throw_string" in str(exc)  #117 (line in Coconut source)
    assert exc == stringException("foo") != stringException("bar")  #118 (line in Coconut source)
    assert raised(lambda: impureThrow(exception1)) is exception1  #119 (line in Coconut source)



sync_io, async_io = E.throwIO(exception1), E.throwIO(killed)  #122 (line in Coconut source)


def _coconut_lambda_builder_1(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #125 (line in Coconut source)
    if TYPE_CHECKING:  #125 (line in Coconut source)
        after = m = _coconut.typing.cast(_coconut.typing.Any, None)  #125 (line in Coconut source)
    else:  #127 (line in Coconut source)
        try: after = _coconut_lambda_locals_0['after'] if 'after' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #127 (line in Coconut source)
        except _coconut.NameError: pass  #127 (line in Coconut source)
        try: m = _coconut_lambda_locals_0['m'] if 'm' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #127 (line in Coconut source)
        except _coconut.NameError: pass  #127 (line in Coconut source)
    def _coconut_lambda_4(_: BaseException):  #127 (line in Coconut source)
        return after  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #125 (line in Coconut source)



    return _coconut_lambda_4  #132 (line in Coconut source)
@pytest.mark.parametrize("cleanup", [  #125 (line in Coconut source)
    Safe.onException,  #126 (line in Coconut source)
    lambda m, after: Safe.withException(m, _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: after, lambda: m, )))),  #127 (line in Coconut source)
    lambda m, after: Safe.bracket_(pure(()), after, m),  #128 (line in Coconut source)
    Safe.finally_,  #129 (line in Coconut source)
    lambda m, after: Safe.bracketOnError_(pure(()), after, m)])  #130 (line in Coconut source)
def test_first_exception_wins(cleanup):  #132 (line in Coconut source)
    assert raised(lambda: unIO(cleanup(sync_io, sync_io))) is exception1  #133 (line in Coconut source)
    assert raised(lambda: unIO(cleanup(async_io, sync_io))) is killed  #134 (line in Coconut source)
    assert raised(lambda: unIO(cleanup(async_io, async_io))) is killed  #135 (line in Coconut source)
    assert unIO(cleanup(IO(lambda: 5), pure(()))) == 5  #136 (line in Coconut source)



def test_cleanups_are_uninterruptible():  #139 (line in Coconut source)
    states = []  #140 (line in Coconut source)
    log_state = (fmap)(states.append, E.getMaskingState)  #141 (line in Coconut source)
    unIO(Safe.finally_(log_state, log_state))  #142 (line in Coconut source)
    assert states == [E.Unmasked(), E.MaskedUninterruptible()]  #143 (line in Coconut source)



def test_bracket_with_error():  #146 (line in Coconut source)
    log = []  #147 (line in Coconut source)
    say = lambda x: IO(lambda: log.append(x))  #148 (line in Coconut source)
    result = Safe.bracketWithError(say("acquire"), lambda err, _: (_coconut_op_U2a_U3e)(say(err), Safe.throwIO(Exception2())), lambda _: sync_io)  #149 (line in Coconut source)
    assert raised(lambda: unIO(result)) is exception1 and log == ["acquire", Just(exception1)]  #150 (line in Coconut source)

    failing = Safe.bracketWithError(  #152 (line in Coconut source)
        lift(say("a")), lambda err, _: lift(say(err)), lambda _: (_coconut_op_U2a_U3e)(lift(say("u")), throwE("oops")))  #153 (line in Coconut source)
    assert unIO(runExceptT(failing)) == Left("oops") and log[2:] == ["a", "u", nothing]  #155 (line in Coconut source)

    kept = Safe.bracket((_coconut_op_U2a_U3e)(modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), pure(5)), lambda _: modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))), lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))  #157 (line in Coconut source)
    assert unIO(runStateT((_coconut_op_U2a_U3e)(kept, lift(IO(lambda: "end"))), 1)) == ("end", 70)  #158 (line in Coconut source)


# Control.Monad.IO.Unlift:



def test_unlift():  #164 (line in Coconut source)
    in_env = lambda n: (bind)(ask, (lambda env: liftIO(IO(lambda: env * n))))  #165 (line in Coconut source)
    assert run_reader(withRunInIO(lambda run: (fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), run(in_env(3))))) == 31  #166 (line in Coconut source)
    assert unIO(withRunInIO(lambda run: run(IO(lambda: 3)))) == 3  #167 (line in Coconut source)
    assert run_reader((bind)(toIO(in_env(2)), liftIO)) == 20  #168 (line in Coconut source)
    assert run_reader((bind)(askRunInIO, (lambda run: liftIO(run(in_env(2)))))) == 20  #169 (line in Coconut source)
    assert run_reader((bind)(askUnliftIO, (lambda u: liftIO(unliftIO(u)(in_env(2)))))) == 20  #170 (line in Coconut source)
    assert run_reader(withUnliftIO(lambda u: u.unliftIO(in_env(2)))) == 20  #171 (line in Coconut source)
    assert run_reader(liftIOOp(lambda io: fmap((_coconut_minus), io), in_env(1))) == -10  #172 (line in Coconut source)
    nested = runReaderT((bind)(toIO((bind)(ask, (lambda x: (fmap)(lambda y: (x, y), lift(ask))))), (lambda io: liftIO(io))), "outer")  #173 (line in Coconut source)
    assert run_reader(nested) == ("outer", 10)  #174 (line in Coconut source)

    assert "MonadUnliftIO" in str(raised(  #176 (line in Coconut source)
        lambda: unIO(evalStateT(withRunInIO(lambda run: run(pure(1))), 0))))  #177 (line in Coconut source)

    class App(_coconut.collections.namedtuple("App", ('reader',)), Monadic):  #180 (line in Coconut source)
        """A newtype for an application's monad, as in the unliftio-core package's documentation."""  #181 (line in Coconut source)
        __slots__ = ()  #180 (line in Coconut source)
        _coconut_is_data = True  #180 (line in Coconut source)
        __match_args__ = ('reader',)  #180 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #180 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #180 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #180 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
        def __eq__(self, other):  #180 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #180 (line in Coconut source)
        def __hash__(self):  #180 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #180 (line in Coconut source)
        if not TYPE_CHECKING:  #180 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #180 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)

        @_coconut_tco  #182 (line in Coconut source)
        def __bind__(self, func):  #182 (line in Coconut source)
            return _coconut_tail_call_of(App)((bind)(self.reader, (_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.reader) if TYPE_CHECKING else _coconut.operator.attrgetter("reader")), 0, False)))))  #182 (line in Coconut source)


        @_coconut_tco  #184 (line in Coconut source)
        def __fmap__(self, func):  #184 (line in Coconut source)
            return _coconut_tail_call_of(App)(fmap(func, self.reader))  #184 (line in Coconut source)


        @staticmethod  #186 (line in Coconut source)
        @_coconut_tco  #187 (line in Coconut source)
        def __withRunInIO__(inner):  #187 (line in Coconut source)
            return _coconut_tail_call_of(wrappedWithRunInIO)(App, ((lambda _coconut_obj: _coconut_obj.reader) if TYPE_CHECKING else _coconut.operator.attrgetter("reader")), inner)  #187 (line in Coconut source)


    assert run_reader(((bind)(App(ask), (lambda x: (bind)(App(ask), (lambda y: timeout(10**6, App(ask))))))).reader) == Just(10)  #189 (line in Coconut source)



def test_forking_in_a_reader():  #192 (line in Coconut source)
    @do  #193 (line in Coconut source)
    async def forked() -> ReaderT[int, IO, object]:  #194 (line in Coconut source)
        var = await newEmptyMVar  #195 (line in Coconut source)
        await local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), forkIO((bind)(ask, _coconut_partial(putMVar, var))))  #196 (line in Coconut source)
        first = await takeMVar(var)  #197 (line in Coconut source)
        await forkIOWithUnmask(lambda unmask: (bind)(unmask(ask), _coconut_partial(putMVar, var)))  #198 (line in Coconut source)
        second = await takeMVar(var)  #199 (line in Coconut source)
        both = await concurrently(ask, local((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), ask))  #200 (line in Coconut source)
        winner = await race(ask, threadDelay(10**7))  #201 (line in Coconut source)
        mapped = await mapConcurrently(lambda x: fmap((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), ask), {"a": 1, "b": 2})  #202 (line in Coconut source)
        waited = await withAsync(ask, wait)  #203 (line in Coconut source)
        unmasked = await wait(await asyncWithUnmask(lambda unmask: unmask(ask)))  #204 (line in Coconut source)
        inherited = await withAsyncWithUnmask(lambda unmask: unmask(ask), wait)  #205 (line in Coconut source)
        timed_out = await timeout(1000, (_coconut_op_U2a_U3e)(threadDelay(10**7), ask))  #206 (line in Coconut source)
        ref = await newIORef([1,])  #207 (line in Coconut source)
        await modifyIORef(ref, lambda xs: xs + [2,])  #208 (line in Coconut source)
        done = await withMVar(await newMVar(3), lambda x: fmap((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), ask))  #209 (line in Coconut source)
        return (bind)(readIORef(ref),  #210 (line in Coconut source)
            (lambda xs: pure((first, second, inherited, both, winner, mapped, waited, unmasked, timed_out, xs, done))))  #211 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(forked, None, lambda: {"ReaderT": lambda: ReaderT, "int": lambda: int, "IO": lambda: IO, "object": lambda: object})  #193 (line in Coconut source)


    assert run_reader(forked()) == (11, 10, 10, (10, 20), Left(10), {"a": 11, "b": 12}, 10, 10, nothing, [1, 2], 13)  #214 (line in Coconut source)
    with_io = (bind)((_coconut_op_U2a_U3e)(putStr(""), newIORef(1)), readIORef)  #215 (line in Coconut source)
    assert unIO(with_io) == 1 and run_reader(atomically(STM.STM.__pure__(3))) == 3  #216 (line in Coconut source)


# UnliftIO.Async:



@pytest.mark.parametrize("pooled", [  #222 (line in Coconut source)
    pooledMapConcurrentlyN,  #223 (line in Coconut source)
    lambda size, func, xs: pooledForConcurrentlyN(size, xs, func),  #224 (line in Coconut source)
    lambda size, func, xs: pooledMapConcurrently(func, xs),  #225 (line in Coconut source)
    lambda size, func, xs: pooledForConcurrently(xs, func)])  #226 (line in Coconut source)
def test_pooled(pooled):  #228 (line in Coconut source)
    threads = unIO(newIORef([]))  #229 (line in Coconut source)
    note = lambda x: (_coconut_op_U2a_U3e)((bind)((_coconut_op_U2a_U3e)(threadDelay(500), myThreadId),  #230 (line in Coconut source)
        (lambda t: atomicModifyIORef(threads, lambda ts: ((ts + [(t, x),]), ())))),  #231 (line in Coconut source)
        fmap((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), ask))  #232 (line in Coconut source)
    assert run_reader(pooled(3, note, [*range(20),])) == [*range(10, 30),]  #233 (line in Coconut source)
    assert run_reader(pooled(3, note, Just(1))) == Just(11) and run_reader(pooled(3, note, [])) == []  #234 (line in Coconut source)
    assert sorted((x for _, x in unIO(readIORef(threads)))) == sorted([*range(20), 1])  #235 (line in Coconut source)
    if pooled is pooledMapConcurrentlyN:  #236 (line in Coconut source)
        assert len({t for t, _ in unIO(readIORef(threads))[:20]}) <= 3  #237 (line in Coconut source)
        assert (isinstance)(raised(lambda: run_reader(pooled(0, note, [1,]))), ValueError)  #238 (line in Coconut source)
    boom = lambda x: throwIO(exception1) if x == 2 else pure(x)  #239 (line in Coconut source)
    assert raised(lambda: unIO(pooled(5, boom, [1, 2, 3]))) is exception1  #240 (line in Coconut source)



def test_pooled_for_effects():  #243 (line in Coconut source)
    counter = unIO(newIORef(0))  #244 (line in Coconut source)
    tick = atomicModifyIORef(counter, lambda n: (n + 1, ()))  #245 (line in Coconut source)
    assert unIO(pooledReplicateConcurrentlyN(3, 5, IO(lambda: 1))) == [1,] * 5  #246 (line in Coconut source)
    assert unIO(pooledReplicateConcurrentlyN(3, -3, tick)) == [] == unIO(pooledReplicateConcurrently(0, tick))  #247 (line in Coconut source)
    unIO((_coconut_op_U2a_U3e)(pooledReplicateConcurrentlyN_(3, 7, tick), pooledReplicateConcurrently_(3, tick)))  #248 (line in Coconut source)
    unIO((_coconut_op_U2a_U3e)(pooledForConcurrentlyN_(2, range(4), lambda _: tick), pooledForConcurrently_(range(2), lambda _: tick)))  #249 (line in Coconut source)
    unIO(pooledMapConcurrently_(lambda _: tick, range(2)))  #250 (line in Coconut source)
    assert unIO(readIORef(counter)) == 18  #251 (line in Coconut source)



def test_conc():  #254 (line in Coconut source)
    one, two = conc(IO(lambda: 1)), conc(IO(lambda: 2))  #255 (line in Coconut source)
    forever_ = conc(threadDelay(10**8))  #256 (line in Coconut source)
    assert unIO(runConc(liftA2((_coconut.operator.add), one, two))) == 3 and unIO(runConc((asTypeOf)(pure(5), one))) == 5  #257 (line in Coconut source)
    assert run_reader(runConc((_coconut_op_U3c_U7c_U3e)(conc(ask), forever_))) == 10  #258 (line in Coconut source)
    assert unIO(runConc(liftA2((_coconut_comma_op), (_coconut_op_U3c_U7c_U3e)(forever_, one), (_coconut_op_U3c_U7c_U3e)(two, forever_)))) == (1, 2)  #259 (line in Coconut source)
    assert unIO(runConc((_coconut_op_U3c_U7c_U3e)(empty, one))) == 1 == unIO(runConc((_coconut_op_U3c_U7c_U3e)(one, empty)))  #260 (line in Coconut source)
    assert raised(lambda: unIO(runConc((asTypeOf)(empty, one)))) is EmptyWithNoAlternative  #261 (line in Coconut source)
    assert unIO(runConc((mappend)(conc(IO(lambda: [1,])), pure([2,])))) == [1, 2]  #262 (line in Coconut source)
    assert raised(lambda: unIO(runConc((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(one, conc(throwIO(exception1))), forever_)))) is exception1  #263 (line in Coconut source)
    assert (  #264 (line in Coconut source)
        unIO(runConc(reduce(lambda acc, x: liftA2((_coconut.operator.add), acc, conc(IO(lambda: x))), range(100), (asTypeOf)(pure(0), one))))  #265 (line in Coconut source)
        == 4950)  #266 (line in Coconut source)
    assert unIO(runConcurrently(liftA2((_coconut.operator.add), Concurrently(IO(lambda: 1)), Concurrently(IO(lambda: 2))))) == 3  #268 (line in Coconut source)



def test_conc_cleans_up():  #271 (line in Coconut source)
    running = unIO(newTVarIO(0))  #272 (line in Coconut source)
    worker = conc(bracket_(  #273 (line in Coconut source)
        atomically(modifyTVar(running, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))), atomically(modifyTVar(running, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))), threadDelay(10**8)))  #274 (line in Coconut source)
    killer = conc(atomically((_coconut_op_U2a_U3e)((bind)(readTVar(running), (lambda n: checkSTM(n == 10))), STM.throwSTM(exception1))))  #276 (line in Coconut source)
    everything = reduce(lambda acc, w: (_coconut_op_U2a_U3e)(w, acc), [worker,] * 10, killer)  #277 (line in Coconut source)
    assert raised(lambda: unIO(runConc(everything))) is exception1 and unIO(readTVarIO(running)) == 0  #278 (line in Coconut source)

    threads = unIO(newIORef([]))  #280 (line in Coconut source)
    register = (bind)(myThreadId, (lambda t: atomicModifyIORef(threads, lambda ts: (ts + [t,], ()))))  #281 (line in Coconut source)
    slow = conc((_coconut_op_U2a_U3e)(register, threadDelay(10**8)))  #282 (line in Coconut source)
    unIO(runConc((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(slow, conc((_coconut_op_U2a_U3e)(register, threadDelay(500)))), slow)))  #283 (line in Coconut source)
    assert all((unIO(threadStatus(t)) == ThreadFinished() for t in unIO(readIORef(threads))))  #284 (line in Coconut source)
    states = unIO(E.uninterruptibleMask_(runConc((_coconut_op_U3c_U7c_U3e)(conc(E.getMaskingState), conc(threadDelay(10**8))))))  #285 (line in Coconut source)
    assert states == E.Unmasked()  #286 (line in Coconut source)


# UnliftIO.Exception:



@do  #292 (line in Coconut source)
async def with_thrown(f, throw_to) -> IO:  #293 (line in Coconut source)
    """f(action), where action gets an asynchronous exception while it's running."""  #294 (line in Coconut source)
    var = await newEmptyMVar  #295 (line in Coconut source)
    a = await async_(f((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(putMVar(var, ()), threadDelay(10**7)), throwIO(Exception2()))))  #296 (line in Coconut source)
    await takeMVar(var)  #297 (line in Coconut source)
    await throw_to(a)  #298 (line in Coconut source)
    return wait(a)  #299 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_thrown)  #292 (line in Coconut source)


def test_catching_async():  #302 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            m = _coconut.typing.cast(_coconut.typing.Any, None)  #303 (line in Coconut source)
        else:  #303 (line in Coconut source)
            try: m = _coconut_lambda_locals_1['m'] if 'm' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #303 (line in Coconut source)
            except _coconut.NameError: pass  #303 (line in Coconut source)
        @_coconut_tco  #303 (line in Coconut source)
        def _coconut_lambda_5(e: BaseException):  #303 (line in Coconut source)
            return _coconut_tail_call_of(pure)(e)  #303 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"BaseException": lambda: BaseException})  #303 (line in Coconut source)



        return _coconut_lambda_5  #304 (line in Coconut source)
    catch_it = lambda m: catchSyncOrAsync(m, _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: m, ))))  #303 (line in Coconut source)
    assert unIO(catch_it(throwIO(exception1))) is exception1  #304 (line in Coconut source)
    assert unIO(with_thrown(catch_it, cancel)) == AsyncCancelled()  #305 (line in Coconut source)
    thrown = unIO(with_thrown(catch_it, lambda a: throwTo(a.asyncThreadId, exception1)))  #306 (line in Coconut source)
    assert fromExceptionUnwrap(Exception1, thrown) == Just(exception1)  #307 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(with_thrown(_coconut_lambda_partial(handleAny, lambda e: pure(e)), cancel))), AsyncCancelled)  #308 (line in Coconut source)
    assert unIO(with_thrown(_coconut_complex_partial(trySyncOrAsync, {1: BaseException}, 2, ()), cancel)) == Left(AsyncCancelled())  #309 (line in Coconut source)



def test_exception_functions():  #312 (line in Coconut source)
    def _coconut_lambda_6(_: Exception1):  #313 (line in Coconut source)
        return Exception2("converted")  #313 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"Exception1": lambda: Exception1})  #313 (line in Coconut source)



    convert = _coconut_partial(mapExceptionM, _coconut_lambda_6)  #313 (line in Coconut source)
    assert str(raised(lambda: unIO(convert(throwIO(exception1))))) == "converted"  #314 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(convert(throwIO(killed)))), Safe.SyncExceptionWrapper)  #315 (line in Coconut source)
    assert pureTry(lambda: 1) == Right(1) and pureTry(lambda: throw_now()) == Left(exception1)  #316 (line in Coconut source)
    assert pureTryDeep(lambda: [1,]) == Right([1,]) and pureTryDeep(lambda: map(lambda _: throw_now(), [1,])) == Left(exception1)  #317 (line in Coconut source)
    assert unIO(fromEither(Right(1))) == 1 and raised(lambda: unIO(fromEither(Left(exception1)))) is exception1  #318 (line in Coconut source)
    assert run_reader(fromEitherM(fmap(Right, ask))) == 10 and run_reader(fromEitherIO(IO(lambda: Right(2)))) == 2  #319 (line in Coconut source)
    assert run_reader(evaluate(lambda: 3)) == 3 == run_reader(evaluateDeep(lambda: 3))  #320 (line in Coconut source)



def throw_now():  #323 (line in Coconut source)
    raise exception1  #324 (line in Coconut source)


# UnliftIO.Memoize:



@pytest.mark.parametrize("maker", [memoizeRef, memoizeMVar])  #330 (line in Coconut source)
def test_memoize(maker):  #331 (line in Coconut source)
    counter = unIO(newIORef(0))  #332 (line in Coconut source)
    tick = atomicModifyIORef(counter, lambda n: (n + 1, ()))  #333 (line in Coconut source)
    memo = unIO(maker((_coconut_op_U2a_U3e)(tick, pure(7))))  #334 (line in Coconut source)
    assert [unIO(runMemoized(memo)) for _ in range(5)] == [7,] * 5 and unIO(readIORef(counter)) == 1  #335 (line in Coconut source)
    failing = unIO(maker((_coconut_op_U2a_U3e)(tick, throwIO(exception1))))  #336 (line in Coconut source)
    assert all((raised(lambda: unIO(runMemoized(failing))) is exception1 for _ in range(5)))  #337 (line in Coconut source)
    assert unIO(readIORef(counter)) == 2 and repr(memo) == "<<Memoized>>"  #338 (line in Coconut source)
    assert unIO(runMemoized((bind)(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), memo), (lambda x: Memoized.__pure__(x * 2))))) == 16  #339 (line in Coconut source)
    assert run_reader((bind)(maker(ask), runMemoized)) == 10  #340 (line in Coconut source)



def test_memoize_in_threads():  #343 (line in Coconut source)
    counter = unIO(newIORef(0))  #344 (line in Coconut source)
    memo = unIO(memoizeMVar((_coconut_op_U2a_U3e)(threadDelay(5000), atomicModifyIORef(counter, lambda n: (n + 1, n)))))  #345 (line in Coconut source)
    assert unIO(replicateConcurrently(10, runMemoized(memo))) == [0,] * 10 and unIO(readIORef(counter)) == 1  #346 (line in Coconut source)


# Files and semaphores:



def test_temporary():  #352 (line in Coconut source)
    @_coconut_tco  #353 (line in Coconut source)
    def use(path, handle):  #353 (line in Coconut source)
        handle.write("hi")  #354 (line in Coconut source)
        return _coconut_tail_call_of((bind))(doesFileExist(path), (lambda exists: fmap(lambda env: (path, exists, env), ask)))  #355 (line in Coconut source)


    path, existed, env = run_reader(withSystemTempFile("foo.txt", use))  #357 (line in Coconut source)
    assert existed and env == 10 and not os.path.exists(path) and path.endswith(".txt")  #358 (line in Coconut source)
    directory, there = unIO(withSystemTempDirectory("bar", lambda d: fmap(lambda x: (d, x), doesDirectoryExist(d))))  #359 (line in Coconut source)
    assert there and not os.path.exists(directory) and os.path.basename(directory).startswith("bar-")  #360 (line in Coconut source)
    gone = unIO(newIORef(""))  #361 (line in Coconut source)
    failing = withSystemTempDirectory("baz", lambda d: (_coconut_op_U2a_U3e)(liftIO(writeIORef(gone, d)), throwIO(exception1)))  #362 (line in Coconut source)
    assert raised(lambda: unIO(evalStateT(failing, 0))) is exception1 and not os.path.exists(unIO(readIORef(gone)))  #363 (line in Coconut source)
    written = unIO(writeSystemTempFile("x.txt", "contents"))  #364 (line in Coconut source)
    assert unIO(withFile(written, ReadMode(), lambda h: liftIO(IO(h.read)))) == "contents"  #365 (line in Coconut source)
    os.remove(written)  #366 (line in Coconut source)



def test_semaphores():  #369 (line in Coconut source)
    sem = unIO(newQSem(1))  #370 (line in Coconut source)
    assert run_reader((_coconut_op_U2a_U3e)(withQSem(sem, ask), withQSem(sem, ask))) == 10  #371 (line in Coconut source)
    assert (  #372 (line in Coconut source)
        raised(lambda: unIO(withQSem(sem, throwIO(exception1)))) is exception1 and unIO(withQSem(sem, IO(lambda: 1))) == 1)  #373 (line in Coconut source)
    assert unIO((bind)(newQSemN(3), (lambda s: withQSemN(s, 3, withQSemN(s, 0, IO(lambda: 2)))))) == 2  #375 (line in Coconut source)
    assert unIO(getMonotonicTime) <= unIO(getMonotonicTime)  #376 (line in Coconut source)
