#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x94275d21

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_unliftio.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Control.Exception.Safe, Control.Monad.IO.Unlift, UnliftIO, and System.IO.Temp (many from their own test suites)."""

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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



import os  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.UnliftIO import AsyncCancelled  #7 (line in Coconut source)
from prelude.UnliftIO import ReadMode  #7 (line in Coconut source)
from prelude.UnliftIO import Concurrently  #7 (line in Coconut source)
from prelude.UnliftIO import EmptyWithNoAlternative  #7 (line in Coconut source)
from prelude.UnliftIO import Memoized  #7 (line in Coconut source)
from prelude.UnliftIO import StringException  #7 (line in Coconut source)
from prelude.UnliftIO import askRunInIO  #15 (line in Coconut source)
from prelude.UnliftIO import askUnliftIO  #15 (line in Coconut source)
from prelude.UnliftIO import asyncWithUnmask  #15 (line in Coconut source)
from prelude.UnliftIO import async_  #15 (line in Coconut source)
from prelude.UnliftIO import atomicModifyIORef  #15 (line in Coconut source)
from prelude.UnliftIO import atomically  #15 (line in Coconut source)
from prelude.UnliftIO import bracket_  #15 (line in Coconut source)
from prelude.UnliftIO import cancel  #24 (line in Coconut source)
from prelude.UnliftIO import catchSyncOrAsync  #24 (line in Coconut source)
from prelude.UnliftIO import checkSTM  #24 (line in Coconut source)
from prelude.UnliftIO import conc  #24 (line in Coconut source)
from prelude.UnliftIO import concurrently  #24 (line in Coconut source)
from prelude.UnliftIO import displayException  #24 (line in Coconut source)
from prelude.UnliftIO import evaluate  #24 (line in Coconut source)
from prelude.UnliftIO import evaluateDeep  #33 (line in Coconut source)
from prelude.UnliftIO import fromEither  #33 (line in Coconut source)
from prelude.UnliftIO import fromEitherIO  #33 (line in Coconut source)
from prelude.UnliftIO import fromEitherM  #33 (line in Coconut source)
from prelude.UnliftIO import fromExceptionUnwrap  #33 (line in Coconut source)
from prelude.UnliftIO import getMonotonicTime  #40 (line in Coconut source)
from prelude.UnliftIO import handleAny  #40 (line in Coconut source)
from prelude.UnliftIO import impureThrow  #40 (line in Coconut source)
from prelude.UnliftIO import liftIO  #40 (line in Coconut source)
from prelude.UnliftIO import liftIOOp  #40 (line in Coconut source)
from prelude.UnliftIO import mapConcurrently  #40 (line in Coconut source)
from prelude.UnliftIO import mapExceptionM  #48 (line in Coconut source)
from prelude.UnliftIO import memoizeMVar  #48 (line in Coconut source)
from prelude.UnliftIO import memoizeRef  #48 (line in Coconut source)
from prelude.UnliftIO import modifyIORef  #48 (line in Coconut source)
from prelude.UnliftIO import modifyTVar  #48 (line in Coconut source)
from prelude.UnliftIO import newEmptyMVar  #48 (line in Coconut source)
from prelude.UnliftIO import newIORef  #48 (line in Coconut source)
from prelude.UnliftIO import newMVar  #57 (line in Coconut source)
from prelude.UnliftIO import newQSem  #57 (line in Coconut source)
from prelude.UnliftIO import newQSemN  #57 (line in Coconut source)
from prelude.UnliftIO import newTVarIO  #57 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrently  #57 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrentlyN  #57 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrentlyN_  #65 (line in Coconut source)
from prelude.UnliftIO import pooledForConcurrently_  #65 (line in Coconut source)
from prelude.UnliftIO import pooledMapConcurrently  #65 (line in Coconut source)
from prelude.UnliftIO import pooledMapConcurrentlyN  #70 (line in Coconut source)
from prelude.UnliftIO import pooledMapConcurrently_  #70 (line in Coconut source)
from prelude.UnliftIO import pooledReplicateConcurrently  #70 (line in Coconut source)
from prelude.UnliftIO import pooledReplicateConcurrentlyN  #75 (line in Coconut source)
from prelude.UnliftIO import pooledReplicateConcurrentlyN_  #75 (line in Coconut source)
from prelude.UnliftIO import pooledReplicateConcurrently_  #75 (line in Coconut source)
from prelude.UnliftIO import pureTry  #80 (line in Coconut source)
from prelude.UnliftIO import pureTryDeep  #80 (line in Coconut source)
from prelude.UnliftIO import putMVar  #80 (line in Coconut source)
from prelude.UnliftIO import race  #80 (line in Coconut source)
from prelude.UnliftIO import readIORef  #80 (line in Coconut source)
from prelude.UnliftIO import readTVar  #80 (line in Coconut source)
from prelude.UnliftIO import readTVarIO  #80 (line in Coconut source)
from prelude.UnliftIO import replicateConcurrently  #89 (line in Coconut source)
from prelude.UnliftIO import runConc  #89 (line in Coconut source)
from prelude.UnliftIO import runConcurrently  #89 (line in Coconut source)
from prelude.UnliftIO import runMemoized  #89 (line in Coconut source)
from prelude.UnliftIO import stringException  #89 (line in Coconut source)
from prelude.UnliftIO import takeMVar  #89 (line in Coconut source)
from prelude.UnliftIO import throwIO  #97 (line in Coconut source)
from prelude.UnliftIO import throwTo  #97 (line in Coconut source)
from prelude.UnliftIO import timeout  #97 (line in Coconut source)
from prelude.UnliftIO import toAsyncException  #97 (line in Coconut source)
from prelude.UnliftIO import toIO  #97 (line in Coconut source)
from prelude.UnliftIO import toSyncException  #97 (line in Coconut source)
from prelude.UnliftIO import trySyncOrAsync  #97 (line in Coconut source)
from prelude.UnliftIO import unliftIO  #106 (line in Coconut source)
from prelude.UnliftIO import wait  #106 (line in Coconut source)
from prelude.UnliftIO import withAsync  #106 (line in Coconut source)
from prelude.UnliftIO import withAsyncWithUnmask  #106 (line in Coconut source)
from prelude.UnliftIO import withFile  #106 (line in Coconut source)
from prelude.UnliftIO import withMVar  #106 (line in Coconut source)
from prelude.UnliftIO import withQSem  #106 (line in Coconut source)
from prelude.UnliftIO import withQSemN  #106 (line in Coconut source)
from prelude.UnliftIO import withRunInIO  #106 (line in Coconut source)
from prelude.UnliftIO import withSystemTempDirectory  #117 (line in Coconut source)
from prelude.UnliftIO import withSystemTempFile  #117 (line in Coconut source)
from prelude.UnliftIO import withUnliftIO  #117 (line in Coconut source)
from prelude.UnliftIO import wrappedWithRunInIO  #117 (line in Coconut source)
from prelude.UnliftIO import writeIORef  #117 (line in Coconut source)
from prelude.Prelude import Just  #124 (line in Coconut source)
from prelude.Prelude import Left  #124 (line in Coconut source)
from prelude.Prelude import Monadic  #124 (line in Coconut source)
from prelude.Prelude import Right  #124 (line in Coconut source)
from prelude.Prelude import asTypeOf  #124 (line in Coconut source)
from prelude.Prelude import bind  #124 (line in Coconut source)
from prelude.Prelude import liftA2  #124 (line in Coconut source)
from prelude.Prelude import mappend  #124 (line in Coconut source)
from prelude.Prelude import nothing  #124 (line in Coconut source)
from prelude.Prelude import pure  #124 (line in Coconut source)
from prelude.Prelude import putStr  #124 (line in Coconut source)
from prelude import _coconut_op_U2a_U3e  #137 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #137 (line in Coconut source)
from prelude.base.do_notation import do  #138 (line in Coconut source)
from prelude.base.classes import fmap  #139 (line in Coconut source)
from prelude.base.io import IO  #140 (line in Coconut source)
from prelude.base.io import unIO  #140 (line in Coconut source)
from prelude.Control.Applicative import empty  #141 (line in Coconut source)
from prelude.Control.Monad.State.Class import modify  #142 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import ask  #143 (line in Coconut source)
from prelude.Control.Monad.Reader.Class import local  #143 (line in Coconut source)
from prelude.Control.Monad.Trans.Class import lift  #144 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #145 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #145 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #146 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #146 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #147 (line in Coconut source)
from prelude.Control.Monad.Trans.State import runStateT  #147 (line in Coconut source)
import prelude.Control.Exception as E  #148 (line in Coconut source)
import prelude.Control.Exception.Safe as Safe  #149 (line in Coconut source)
import prelude.Control.Monad.STM as STM  #150 (line in Coconut source)
from prelude.GHC.Conc import ThreadFinished  #151 (line in Coconut source)
from prelude.GHC.Conc import threadStatus  #151 (line in Coconut source)
from prelude.UnliftIO.Concurrent import forkIO  #152 (line in Coconut source)
from prelude.UnliftIO.Concurrent import forkIOWithUnmask  #152 (line in Coconut source)
from prelude.UnliftIO.Concurrent import myThreadId  #152 (line in Coconut source)
from prelude.UnliftIO.Concurrent import threadDelay  #152 (line in Coconut source)
from prelude.UnliftIO.Directory import doesDirectoryExist  #153 (line in Coconut source)
from prelude.UnliftIO.Directory import doesFileExist  #153 (line in Coconut source)
from prelude.System.IO.Temp import writeSystemTempFile  #154 (line in Coconut source)
from prelude.tests.helpers import raised  #155 (line in Coconut source)


class Exception1(Exception):  #158 (line in Coconut source)
    pass  #158 (line in Coconut source)


class Exception2(Exception):  #161 (line in Coconut source)
    pass  #161 (line in Coconut source)


exception1 = Exception1()  #164 (line in Coconut source)
killed = E.ThreadKilled()  #165 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def run_reader(m):  #168 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runReaderT(m, 10))  #168 (line in Coconut source)


# Control.Exception.Safe:



exceptions = [  #174 (line in Coconut source)
    (OverflowError(), True),  #175 (line in Coconut source)
    (killed, False),  #176 (line in Coconut source)
    (E.BlockedIndefinitelyOnMVar(), True),  #177 (line in Coconut source)
    (KeyboardInterrupt(), False),  #178 (line in Coconut source)
    (SystemExit(1), True)]  #179 (line in Coconut source)


def test_sync_and_async():  #183 (line in Coconut source)
    assert [Safe.isSyncException(e) for e, _ in exceptions] == [  #184 (line in Coconut source)
        sync for _, sync in exceptions]  #185 (line in Coconut source)
    assert [Safe.isAsyncException(e) for e, _ in exceptions] == [  #187 (line in Coconut source)
        not sync for _, sync in exceptions]  #188 (line in Coconut source)
    assert all((Safe.isSyncException(Safe.toSyncException(e)) for e, _ in exceptions))  #190 (line in Coconut source)
    assert all((Safe.isAsyncException(Safe.toAsyncException(e)) for e, _ in exceptions))  #191 (line in Coconut source)
    assert fromExceptionUnwrap(Exception1, toAsyncException(exception1)) == Just(  #192 (line in Coconut source)
        exception1)  #193 (line in Coconut source)
    assert fromExceptionUnwrap(E.ThreadKilled, toSyncException(killed)) == Just(killed)  #195 (line in Coconut source)
    assert fromExceptionUnwrap(Exception2, toAsyncException(exception1)) == nothing  #196 (line in Coconut source)
    assert (  #197 (line in Coconut source)
        str(toSyncException(killed))  #198 (line in Coconut source)
        == "thread killed"  #199 (line in Coconut source)
        == displayException(toSyncException(killed)))  #200 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(Safe.throwM(killed))), Safe.SyncExceptionWrapper)  #202 (line in Coconut source)



def test_catching_only_sync():  #205 (line in Coconut source)
    assert [  #206 (line in Coconut source)
        raised(lambda: unIO(Safe.catchAny(E.throwIO(e), lambda _: pure("caught")))) is None  #207 (line in Coconut source)
        for e, _ in exceptions  #208 (line in Coconut source)
        ] == [sync for _, sync in exceptions]  #209 (line in Coconut source)
    @_coconut_tco  #210 (line in Coconut source)
    def _coconut_lambda_0(e: Exception1):  #211 (line in Coconut source)
        return _coconut_tail_call_of(pure)(e)  #211 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #210 (line in Coconut source)
        lambda: {"Exception1": lambda: Exception1})  #211 (line in Coconut source)



    assert (  #210 (line in Coconut source)
        unIO(Safe.catch(Safe.throwIO(exception1), _coconut_lambda_0))  #211 (line in Coconut source)
        is exception1)  #212 (line in Coconut source)
    def _coconut_lambda_builder_0():  #214 (line in Coconut source)
        @_coconut_tco  #214 (line in Coconut source)
        def _coconut_lambda_1(_: Exception2):  #217 (line in Coconut source)
            return _coconut_tail_call_of(pure)(1)  #217 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #214 (line in Coconut source)
                    lambda: {"Exception2": lambda: Exception2})  #217 (line in Coconut source)




        return _coconut_lambda_1  #214 (line in Coconut source)
    assert (  #214 (line in Coconut source)
        raised(  #215 (line in Coconut source)
            lambda: unIO(  #216 (line in Coconut source)
                Safe.catch(Safe.throwIO(exception1), _coconut_lambda_builder_0())))  #217 (line in Coconut source)
        is exception1)  #220 (line in Coconut source)
    assert (  #222 (line in Coconut source)
        unIO(Safe.tryAny(Safe.throwIO(exception1))) == Left(exception1)  #223 (line in Coconut source)
        and unIO(Safe.try_(IO(lambda: 1))) == Right(1))  #224 (line in Coconut source)
    assert unIO(Safe.catchIO(E.throwIO(OSError("x")), lambda e: pure(str(e)))) == "x"  #226 (line in Coconut source)
    assert raised(lambda: unIO(Safe.try_(E.throwIO(killed), BaseException))) is killed  #227 (line in Coconut source)
    assert unIO(Safe.tryAsync(E.throwIO(killed), BaseException)) == Left(killed)  #228 (line in Coconut source)

    @_coconut_tco  #230 (line in Coconut source)
    def first_arg(e: Exception1):  #230 (line in Coconut source)
        if e.args:  #230 (line in Coconut source)
            return _coconut_tail_call_of(Just)(e.args[0])  #230 (line in Coconut source)
        return nothing  #230 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(first_arg, None, lambda: {"Exception1": lambda: Exception1})  #230 (line in Coconut source)


    assert (  #231 (line in Coconut source)
        unIO(Safe.catchJust(first_arg, Safe.throwIO(Exception1("arg")), pure)) == "arg")  #232 (line in Coconut source)
    assert unIO(Safe.tryJust(first_arg, Safe.throwIO(Exception1("arg")))) == Left("arg")  #234 (line in Coconut source)
    assert (  #235 (line in Coconut source)
        raised(lambda: unIO(Safe.catchJust(first_arg, Safe.throwIO(exception1), pure)))  #236 (line in Coconut source)
        is exception1)  #237 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def _coconut_lambda_2(_: Exception1):  #240 (line in Coconut source)
        return _coconut_tail_call_of(pure)(1)  #240 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None,  #239 (line in Coconut source)
        lambda: {"Exception1": lambda: Exception1})  #240 (line in Coconut source)



    @_coconut_tco  #239 (line in Coconut source)
    def _coconut_lambda_3(_: Exception2):  #241 (line in Coconut source)
        return _coconut_tail_call_of(pure)(2)  #241 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None,  #239 (line in Coconut source)
        lambda: {"Exception2": lambda: Exception2})  #241 (line in Coconut source)



    handlers = [  #239 (line in Coconut source)
        Safe.Handler(_coconut_lambda_2),  #240 (line in Coconut source)
        Safe.Handler(_coconut_lambda_3)]  #241 (line in Coconut source)
    assert unIO(Safe.catches(Safe.throwIO(Exception2()), handlers)) == 2  #243 (line in Coconut source)

    def fail_later():  #245 (line in Coconut source)
        yield 1  #246 (line in Coconut source)
        raise exception1  #247 (line in Coconut source)


    assert unIO(Safe.tryAnyDeep(IO(lambda: map(ident, fail_later())))) == Left(exception1)  #249 (line in Coconut source)
    assert unIO(Safe.tryDeep(IO(lambda: [1, [2,]]))) == Right([1, [2,]])  #250 (line in Coconut source)



def test_throw_string():  #253 (line in Coconut source)
    exc = raised(lambda: unIO(Safe.throwString("foo")))  #254 (line in Coconut source)
    assert (isinstance)(exc, StringException) and exc.message == "foo"  #255 (line in Coconut source)
    assert (  #256 (line in Coconut source)
        str(exc).startswith("throwString called with:\n\nfoo\n")  #257 (line in Coconut source)
        and "test_throw_string" in str(exc))  #258 (line in Coconut source)
    assert exc == stringException("foo") != stringException("bar")  #260 (line in Coconut source)
    assert raised(lambda: impureThrow(exception1)) is exception1  #261 (line in Coconut source)



sync_io, async_io = E.throwIO(exception1), E.throwIO(killed)  #264 (line in Coconut source)


def _coconut_lambda_builder_1(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #267 (line in Coconut source)
    if TYPE_CHECKING:  #267 (line in Coconut source)
        after = m = _coconut.typing.cast(_coconut.typing.Any, None)  #267 (line in Coconut source)
    else:  #269 (line in Coconut source)
        try: after = _coconut_lambda_locals_0['after'] if 'after' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #269 (line in Coconut source)
        except _coconut.NameError: pass  #269 (line in Coconut source)
        try: m = _coconut_lambda_locals_0['m'] if 'm' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[1]()  #269 (line in Coconut source)
        except _coconut.NameError: pass  #269 (line in Coconut source)
    def _coconut_lambda_4(_: BaseException):  #269 (line in Coconut source)
        return after  #269 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4)  #267 (line in Coconut source)




    return _coconut_lambda_4  #267 (line in Coconut source)
@pytest.mark.parametrize("cleanup", [  #267 (line in Coconut source)
    Safe.onException,  #268 (line in Coconut source)
    lambda m, after: Safe.withException(m, _coconut_lambda_builder_1(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: after, lambda: m, )))),  #269 (line in Coconut source)
    lambda m, after: Safe.bracket_(pure(()), after, m),  #270 (line in Coconut source)
    Safe.finally_,  #271 (line in Coconut source)
    lambda m, after: Safe.bracketOnError_(pure(()), after, m)])  #272 (line in Coconut source)
def test_first_exception_wins(cleanup):  #274 (line in Coconut source)
    assert raised(lambda: unIO(cleanup(sync_io, sync_io))) is exception1  #275 (line in Coconut source)
    assert raised(lambda: unIO(cleanup(async_io, sync_io))) is killed  #276 (line in Coconut source)
    assert raised(lambda: unIO(cleanup(async_io, async_io))) is killed  #277 (line in Coconut source)
    assert unIO(cleanup(IO(lambda: 5), pure(()))) == 5  #278 (line in Coconut source)



def test_cleanups_are_uninterruptible():  #281 (line in Coconut source)
    states = []  #282 (line in Coconut source)
    log_state = (fmap)(states.append, E.getMaskingState)  #283 (line in Coconut source)
    unIO(Safe.finally_(log_state, log_state))  #284 (line in Coconut source)
    assert states == [E.Unmasked(), E.MaskedUninterruptible()]  #285 (line in Coconut source)



def test_bracket_with_error():  #288 (line in Coconut source)
    log = []  #289 (line in Coconut source)
    say = lambda x: IO(lambda: log.append(x))  #290 (line in Coconut source)
    result = Safe.bracketWithError(  #291 (line in Coconut source)
        say("acquire"), lambda err, _: (_coconut_op_U2a_U3e)(say(err), Safe.throwIO(Exception2())), lambda _: sync_io)  #292 (line in Coconut source)
    assert raised(lambda: unIO(result)) is exception1 and log == [  #294 (line in Coconut source)
        "acquire", Just(exception1)]  #295 (line in Coconut source)

    failing = Safe.bracketWithError(  #298 (line in Coconut source)
        lift(say("a")),  #299 (line in Coconut source)
        lambda err, _: lift(say(err)),  #300 (line in Coconut source)
        lambda _: (_coconut_op_U2a_U3e)(lift(say("u")), throwE("oops")))  #301 (line in Coconut source)
    assert unIO(runExceptT(failing)) == Left("oops") and log[2:] == ["a", "u", nothing]  #303 (line in Coconut source)

    kept = Safe.bracket((_coconut_op_U2a_U3e)(  #305 (line in Coconut source)
        modify((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), pure(5)), lambda _: modify((_coconut_complex_partial(_coconut.operator.mul, {1: 10}, 2, ()))), lambda x: modify((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ()))))  #306 (line in Coconut source)
    assert unIO(runStateT((_coconut_op_U2a_U3e)(kept, lift(IO(lambda: "end"))), 1)) == ("end", 70)  #308 (line in Coconut source)


# Control.Monad.IO.Unlift:



def test_unlift():  #314 (line in Coconut source)
    in_env = lambda n: (bind)(ask,  #315 (line in Coconut source)
        (lambda env: liftIO(IO(lambda: env * n))))  #316 (line in Coconut source)
    assert run_reader(withRunInIO(lambda run: (fmap)((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), run(in_env(3))))) == 31  #318 (line in Coconut source)
    assert unIO(withRunInIO(lambda run: run(IO(lambda: 3)))) == 3  #319 (line in Coconut source)
    assert run_reader((bind)(toIO(in_env(2)), liftIO)) == 20  #320 (line in Coconut source)
    assert run_reader((bind)(askRunInIO, (lambda run: liftIO(run(in_env(2)))))) == 20  #321 (line in Coconut source)
    assert run_reader((bind)(askUnliftIO, (lambda u: liftIO(unliftIO(u)(in_env(2)))))) == 20  #322 (line in Coconut source)
    assert run_reader(withUnliftIO(lambda u: u.unliftIO(in_env(2)))) == 20  #323 (line in Coconut source)
    assert run_reader(liftIOOp(lambda io: fmap((_coconut_minus), io), in_env(1))) == -10  #324 (line in Coconut source)
    nested = runReaderT(  #325 (line in Coconut source)
        (bind)(toIO((bind)(ask, (lambda x: (fmap)(lambda y: (x, y), lift(ask))))),  #326 (line in Coconut source)
            (lambda io: liftIO(io))),  #327 (line in Coconut source)
        "outer")  #329 (line in Coconut source)
    assert run_reader(nested) == ("outer", 10)  #331 (line in Coconut source)

    assert "MonadUnliftIO" in str(raised(  #333 (line in Coconut source)
        lambda: unIO(evalStateT(withRunInIO(lambda run: run(pure(1))), 0))))  #334 (line in Coconut source)

    class App(_coconut.collections.namedtuple("App", ('reader',)), Monadic):  #337 (line in Coconut source)
        """A newtype for an application's monad, as in the unliftio-core package's documentation."""  #338 (line in Coconut source)
        __slots__ = ()  #337 (line in Coconut source)
        _coconut_is_data = True  #337 (line in Coconut source)
        __match_args__ = ('reader',)  #337 (line in Coconut source)
        __add__ = _coconut.data_add  # type: _coconut.typing.Any  #337 (line in Coconut source)
        __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #337 (line in Coconut source)
        __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #337 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #337 (line in Coconut source)
        def __eq__(self, other):  #337 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #337 (line in Coconut source)
        def __hash__(self):  #337 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #337 (line in Coconut source)
        if not TYPE_CHECKING:  #337 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #337 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #337 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #337 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #337 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #337 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (reader,) = _coconut.data_field_getters(1)  #337 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #337 (line in Coconut source)
            __reduce_ex__ = _coconut.object.__reduce_ex__  #337 (line in Coconut source)
            __reversed__ = _coconut.data_reversed  #337 (line in Coconut source)
            __iter_getitem__ = None  #337 (line in Coconut source)

        @_coconut_tco  #339 (line in Coconut source)
        def __bind__(self, func):  #339 (line in Coconut source)
            return _coconut_tail_call_of(App)((bind)(self.reader, (_coconut_base_compose(func, (((lambda _coconut_obj: _coconut_obj.reader) if TYPE_CHECKING else _coconut.operator.attrgetter("reader")), 0, False)))))  #339 (line in Coconut source)


        @_coconut_tco  #341 (line in Coconut source)
        def __fmap__(self, func):  #341 (line in Coconut source)
            return _coconut_tail_call_of(App)(fmap(func, self.reader))  #341 (line in Coconut source)


        @staticmethod  #343 (line in Coconut source)
        @_coconut_tco  #344 (line in Coconut source)
        def __withRunInIO__(inner):  #344 (line in Coconut source)
            return _coconut_tail_call_of(wrappedWithRunInIO)(App, ((lambda _coconut_obj: _coconut_obj.reader) if TYPE_CHECKING else _coconut.operator.attrgetter("reader")), inner)  #344 (line in Coconut source)


    assert (  #346 (line in Coconut source)
        run_reader((  #347 (line in Coconut source)
                (bind)(App(ask), (lambda x: (bind)(App(ask), (lambda y: timeout(10**6, App(ask))))))  #349 (line in Coconut source)
            ).reader)  #350 (line in Coconut source)
        == Just(10))  #352 (line in Coconut source)



def test_forking_in_a_reader():  #356 (line in Coconut source)
    @do  #357 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ReaderT": lambda: not TYPE_CHECKING and ReaderT, "int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "object": lambda: not TYPE_CHECKING and object})  #358 (line in Coconut source)
    async def forked() -> ReaderT[int, IO, object]:  #358 (line in Coconut source)
        var = await newEmptyMVar  #359 (line in Coconut source)
        await local((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), forkIO((bind)(ask, _coconut_partial(putMVar, var))))  #360 (line in Coconut source)
        first = await takeMVar(var)  #361 (line in Coconut source)
        await forkIOWithUnmask(lambda unmask: (bind)(unmask(ask), _coconut_partial(putMVar, var)))  #362 (line in Coconut source)
        second = await takeMVar(var)  #363 (line in Coconut source)
        both = await concurrently(ask, local((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), ask))  #364 (line in Coconut source)
        winner = await race(ask, threadDelay(10**7))  #365 (line in Coconut source)
        mapped = await mapConcurrently(lambda x: fmap((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), ask), {"a": 1, "b": 2})  #366 (line in Coconut source)
        waited = await withAsync(ask, wait)  #367 (line in Coconut source)
        unmasked = await wait(await asyncWithUnmask(lambda unmask: unmask(ask)))  #368 (line in Coconut source)
        inherited = await withAsyncWithUnmask(lambda unmask: unmask(ask), wait)  #369 (line in Coconut source)
        timed_out = await timeout(1000, (_coconut_op_U2a_U3e)(threadDelay(10**7), ask))  #370 (line in Coconut source)
        ref = await newIORef([1,])  #371 (line in Coconut source)
        await modifyIORef(ref, lambda xs: xs + [2,])  #372 (line in Coconut source)
        done = await withMVar(await newMVar(3), lambda x: fmap((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), ask))  #373 (line in Coconut source)
        return (bind)(readIORef(ref),  #374 (line in Coconut source)
            (lambda xs: pure((  #375 (line in Coconut source)
                    first,  #377 (line in Coconut source)
                    second,  #378 (line in Coconut source)
                    inherited,  #379 (line in Coconut source)
                    both,  #380 (line in Coconut source)
                    winner,  #381 (line in Coconut source)
                    mapped,  #382 (line in Coconut source)
                    waited,  #383 (line in Coconut source)
                    unmasked,  #384 (line in Coconut source)
                    timed_out,  #385 (line in Coconut source)
                    xs,  #386 (line in Coconut source)
                    done))))  #387 (line in Coconut source)


    assert run_reader(forked()) == (  #392 (line in Coconut source)
        11, 10, 10, (10, 20), Left(10), {"a": 11, "b": 12}, 10, 10, nothing, [1, 2], 13)  #393 (line in Coconut source)
    with_io = (bind)((_coconut_op_U2a_U3e)(putStr(""), newIORef(1)), readIORef)  #395 (line in Coconut source)
    assert unIO(with_io) == 1 and run_reader(atomically(STM.STM.__pure__(3))) == 3  #396 (line in Coconut source)


# UnliftIO.Async:



@pytest.mark.parametrize("pooled", [  #402 (line in Coconut source)
    pooledMapConcurrentlyN,  #403 (line in Coconut source)
    lambda size, func, xs: pooledForConcurrentlyN(size, xs, func),  #404 (line in Coconut source)
    lambda size, func, xs: pooledMapConcurrently(func, xs),  #405 (line in Coconut source)
    lambda size, func, xs: pooledForConcurrently(xs, func)])  #406 (line in Coconut source)
def test_pooled(pooled):  #408 (line in Coconut source)
    threads = unIO(newIORef([]))  #409 (line in Coconut source)
    note = lambda x: (_coconut_op_U2a_U3e)((bind)((_coconut_op_U2a_U3e)(threadDelay(500), myThreadId),  #410 (line in Coconut source)
        (lambda t: atomicModifyIORef(threads, lambda ts: ((ts + [(t, x),]), ())))),  #411 (line in Coconut source)
        fmap((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())), ask))  #412 (line in Coconut source)
    assert run_reader(pooled(3, note, [*range(20),])) == [*range(10, 30),]  #413 (line in Coconut source)
    assert (  #414 (line in Coconut source)
        run_reader(pooled(3, note, Just(1))) == Just(11)  #415 (line in Coconut source)
        and run_reader(pooled(3, note, [])) == [])  #416 (line in Coconut source)
    assert sorted((x for _, x in unIO(readIORef(threads)))) == sorted([*range(20), 1])  #418 (line in Coconut source)
    if pooled is pooledMapConcurrentlyN:  #419 (line in Coconut source)
        assert len({t for t, _ in unIO(readIORef(threads))[:20]}) <= 3  #420 (line in Coconut source)
        assert (_coconut.isinstance)(raised(lambda: run_reader(pooled(0, note, [1,]))), ValueError)  #421 (line in Coconut source)
    boom = lambda x: throwIO(exception1) if x == 2 else pure(x)  #422 (line in Coconut source)
    assert raised(lambda: unIO(pooled(5, boom, [1, 2, 3]))) is exception1  #423 (line in Coconut source)



def test_pooled_for_effects():  #426 (line in Coconut source)
    counter = unIO(newIORef(0))  #427 (line in Coconut source)
    tick = atomicModifyIORef(counter, lambda n: (n + 1, ()))  #428 (line in Coconut source)
    assert unIO(pooledReplicateConcurrentlyN(3, 5, IO(lambda: 1))) == [1,] * 5  #429 (line in Coconut source)
    assert (  #430 (line in Coconut source)
        unIO(pooledReplicateConcurrentlyN(3, -3, tick))  #431 (line in Coconut source)
        == []  #432 (line in Coconut source)
        == unIO(pooledReplicateConcurrently(0, tick)))  #433 (line in Coconut source)
    unIO((_coconut_op_U2a_U3e)(  #435 (line in Coconut source)
        pooledReplicateConcurrentlyN_(3, 7, tick),  #436 (line in Coconut source)
        pooledReplicateConcurrently_(3, tick)))  #437 (line in Coconut source)
    unIO((_coconut_op_U2a_U3e)(  #439 (line in Coconut source)
        pooledForConcurrentlyN_(2, range(4), lambda _: tick),  #440 (line in Coconut source)
        pooledForConcurrently_(range(2), lambda _: tick)))  #441 (line in Coconut source)
    unIO(pooledMapConcurrently_(lambda _: tick, range(2)))  #443 (line in Coconut source)
    assert unIO(readIORef(counter)) == 18  #444 (line in Coconut source)



def test_conc():  #447 (line in Coconut source)
    one, two = conc(IO(lambda: 1)), conc(IO(lambda: 2))  #448 (line in Coconut source)
    forever_ = conc(threadDelay(10**8))  #449 (line in Coconut source)
    assert (  #450 (line in Coconut source)
        unIO(runConc(liftA2((_coconut.operator.add), one, two))) == 3  #451 (line in Coconut source)
        and unIO(runConc((asTypeOf)(pure(5), one))) == 5)  #452 (line in Coconut source)
    assert run_reader(runConc((_coconut_op_U3c_U7c_U3e)(conc(ask), forever_))) == 10  #454 (line in Coconut source)
    assert unIO(runConc(liftA2((_coconut_comma_op), (_coconut_op_U3c_U7c_U3e)(forever_, one), (_coconut_op_U3c_U7c_U3e)(two, forever_)))) == (1, 2)  #455 (line in Coconut source)
    assert unIO(runConc((_coconut_op_U3c_U7c_U3e)(empty, one))) == 1 == unIO(runConc((_coconut_op_U3c_U7c_U3e)(one, empty)))  #456 (line in Coconut source)
    assert raised(lambda: unIO(runConc((asTypeOf)(empty, one)))) is EmptyWithNoAlternative  #457 (line in Coconut source)
    assert unIO(runConc((mappend)(conc(IO(lambda: [1,])), pure([2,])))) == [1, 2]  #458 (line in Coconut source)
    assert (  #459 (line in Coconut source)
        raised(lambda: unIO(runConc((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(one, conc(throwIO(exception1))), forever_))))  #460 (line in Coconut source)
        is exception1)  #461 (line in Coconut source)
    assert (  #463 (line in Coconut source)
        unIO(  #464 (line in Coconut source)
            runConc(  #465 (line in Coconut source)
                reduce(  #466 (line in Coconut source)
                    lambda acc, x: liftA2((_coconut.operator.add), acc, conc(IO(lambda: x))),  #467 (line in Coconut source)
                    range(100),  #468 (line in Coconut source)
                    (asTypeOf)(pure(0), one))))  #469 (line in Coconut source)
        == 4950)  #473 (line in Coconut source)
    assert (  #475 (line in Coconut source)
        unIO(  #476 (line in Coconut source)
            runConcurrently(  #477 (line in Coconut source)
                liftA2((_coconut.operator.add), Concurrently(IO(lambda: 1)), Concurrently(IO(lambda: 2)))))  #478 (line in Coconut source)
        == 3)  #481 (line in Coconut source)



def test_conc_cleans_up():  #485 (line in Coconut source)
    running = unIO(newTVarIO(0))  #486 (line in Coconut source)
    worker = conc(bracket_(  #487 (line in Coconut source)
        atomically(modifyTVar(running, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())))),  #488 (line in Coconut source)
        atomically(modifyTVar(running, (_coconut_complex_partial(_coconut_minus, {1: 1}, 2, ())))),  #489 (line in Coconut source)
        threadDelay(10**8)))  #490 (line in Coconut source)
    killer = conc(  #492 (line in Coconut source)
        atomically((_coconut_op_U2a_U3e)(  #493 (line in Coconut source)
            (bind)(readTVar(running), (lambda n: checkSTM(n == 10))), STM.throwSTM(exception1))))  #494 (line in Coconut source)
    everything = reduce(lambda acc, w: (_coconut_op_U2a_U3e)(w, acc), [worker,] * 10, killer)  #497 (line in Coconut source)
    assert (  #498 (line in Coconut source)
        raised(lambda: unIO(runConc(everything))) is exception1  #499 (line in Coconut source)
        and unIO(readTVarIO(running)) == 0)  #500 (line in Coconut source)

    threads = unIO(newIORef([]))  #503 (line in Coconut source)
    register = (bind)(myThreadId, (lambda t: atomicModifyIORef(threads, lambda ts: (ts + [t,], ()))))  #504 (line in Coconut source)
    slow = conc((_coconut_op_U2a_U3e)(register, threadDelay(10**8)))  #505 (line in Coconut source)
    unIO(runConc((_coconut_op_U3c_U7c_U3e)((_coconut_op_U3c_U7c_U3e)(slow, conc((_coconut_op_U2a_U3e)(register, threadDelay(500)))), slow)))  #506 (line in Coconut source)
    assert all(  #507 (line in Coconut source)
        (unIO(threadStatus(t)) == ThreadFinished() for t in unIO(readIORef(threads))))  #508 (line in Coconut source)
    states = unIO(  #510 (line in Coconut source)
        E.uninterruptibleMask_(  #511 (line in Coconut source)
            runConc((_coconut_op_U3c_U7c_U3e)(conc(E.getMaskingState), conc(threadDelay(10**8))))))  #512 (line in Coconut source)
    assert states == E.Unmasked()  #515 (line in Coconut source)


# UnliftIO.Exception:



@do  #521 (line in Coconut source)
@_coconut_lazy_annotated  #522 (line in Coconut source)
async def with_thrown(f, throw_to) -> IO:  #522 (line in Coconut source)
    """f(action), where action gets an asynchronous exception while it's running."""  #523 (line in Coconut source)
    var = await newEmptyMVar  #524 (line in Coconut source)
    a = await async_(f((_coconut_op_U2a_U3e)((_coconut_op_U2a_U3e)(putMVar(var, ()), threadDelay(10**7)), throwIO(Exception2()))))  #525 (line in Coconut source)
    await takeMVar(var)  #526 (line in Coconut source)
    await throw_to(a)  #527 (line in Coconut source)
    return wait(a)  #528 (line in Coconut source)



def test_catching_async():  #531 (line in Coconut source)
    def _coconut_lambda_builder_2(_coconut_lambda_locals_1, _coconut_lambda_refs_1):  #532 (line in Coconut source)
        if TYPE_CHECKING:  #532 (line in Coconut source)
            m = _coconut.typing.cast(_coconut.typing.Any, None)  #532 (line in Coconut source)
        else:  #532 (line in Coconut source)
            try: m = _coconut_lambda_locals_1['m'] if 'm' in _coconut_lambda_locals_1 else _coconut_lambda_refs_1()[0]()  #532 (line in Coconut source)
            except _coconut.NameError: pass  #532 (line in Coconut source)
        @_coconut_tco  #532 (line in Coconut source)
        def _coconut_lambda_5(e: BaseException):  #532 (line in Coconut source)
            return _coconut_tail_call_of(pure)(e)  #532 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_5, None, lambda: {"BaseException": lambda: BaseException})  #532 (line in Coconut source)




        return _coconut_lambda_5  #532 (line in Coconut source)
    catch_it = lambda m: catchSyncOrAsync(m, _coconut_lambda_builder_2(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: m, ))))  #532 (line in Coconut source)
    assert unIO(catch_it(throwIO(exception1))) is exception1  #533 (line in Coconut source)
    assert unIO(with_thrown(catch_it, cancel)) == AsyncCancelled()  #534 (line in Coconut source)
    thrown = unIO(with_thrown(catch_it, lambda a: throwTo(a.asyncThreadId, exception1)))  #535 (line in Coconut source)
    assert fromExceptionUnwrap(Exception1, thrown) == Just(exception1)  #536 (line in Coconut source)
    assert (  #537 (line in Coconut source)
        (isinstance)(  #539 (line in Coconut source)
        raised(lambda: unIO(with_thrown(_coconut_lambda_partial(handleAny, lambda e: pure(e)), cancel))),  #538 (line in Coconut source)
        AsyncCancelled))  #539 (line in Coconut source)
    assert unIO(with_thrown(_coconut_complex_partial(trySyncOrAsync, {1: BaseException}, 2, ()), cancel)) == Left(  #541 (line in Coconut source)
        AsyncCancelled())  #542 (line in Coconut source)



def test_exception_functions():  #546 (line in Coconut source)
    def _coconut_lambda_6(_: Exception1):  #547 (line in Coconut source)
        return Exception2("converted")  #547 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_6, None, lambda: {"Exception1": lambda: Exception1})  #547 (line in Coconut source)



    convert = _coconut_partial(mapExceptionM, _coconut_lambda_6)  #547 (line in Coconut source)
    assert str(raised(lambda: unIO(convert(throwIO(exception1))))) == "converted"  #548 (line in Coconut source)
    assert (  #549 (line in Coconut source)
        (isinstance)(  #551 (line in Coconut source)
        raised(lambda: unIO(convert(throwIO(killed)))),  #550 (line in Coconut source)
        Safe.SyncExceptionWrapper))  #551 (line in Coconut source)
    assert pureTry(lambda: 1) == Right(1) and pureTry(lambda: throw_now()) == Left(  #553 (line in Coconut source)
        exception1)  #554 (line in Coconut source)
    assert (  #556 (line in Coconut source)
        pureTryDeep(lambda: [1,]) == Right([1,])  #557 (line in Coconut source)
        and pureTryDeep(lambda: map(lambda _: throw_now(), [1,])) == Left(exception1))  #558 (line in Coconut source)
    assert (  #560 (line in Coconut source)
        unIO(fromEither(Right(1))) == 1  #561 (line in Coconut source)
        and raised(lambda: unIO(fromEither(Left(exception1)))) is exception1)  #562 (line in Coconut source)
    assert (  #564 (line in Coconut source)
        run_reader(fromEitherM(fmap(Right, ask))) == 10  #565 (line in Coconut source)
        and run_reader(fromEitherIO(IO(lambda: Right(2)))) == 2)  #566 (line in Coconut source)
    assert run_reader(evaluate(lambda: 3)) == 3 == run_reader(evaluateDeep(lambda: 3))  #568 (line in Coconut source)



def throw_now():  #571 (line in Coconut source)
    raise exception1  #572 (line in Coconut source)


# UnliftIO.Memoize:



@pytest.mark.parametrize("maker", [memoizeRef, memoizeMVar])  #578 (line in Coconut source)
def test_memoize(maker):  #579 (line in Coconut source)
    counter = unIO(newIORef(0))  #580 (line in Coconut source)
    tick = atomicModifyIORef(counter, lambda n: (n + 1, ()))  #581 (line in Coconut source)
    memo = unIO(maker((_coconut_op_U2a_U3e)(tick, pure(7))))  #582 (line in Coconut source)
    assert (  #583 (line in Coconut source)
        [unIO(runMemoized(memo)) for _ in range(5)] == [7,] * 5  #584 (line in Coconut source)
        and unIO(readIORef(counter)) == 1)  #585 (line in Coconut source)
    failing = unIO(maker((_coconut_op_U2a_U3e)(tick, throwIO(exception1))))  #587 (line in Coconut source)
    assert all((raised(lambda: unIO(runMemoized(failing))) is exception1 for _ in range(5)))  #588 (line in Coconut source)
    assert unIO(readIORef(counter)) == 2 and repr(memo) == "<<Memoized>>"  #589 (line in Coconut source)
    assert (  #590 (line in Coconut source)
        unIO(runMemoized((bind)(fmap((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), memo), (lambda x: Memoized.__pure__(x * 2))))) == 16)  #591 (line in Coconut source)
    assert run_reader((bind)(maker(ask), runMemoized)) == 10  #593 (line in Coconut source)



def test_memoize_in_threads():  #596 (line in Coconut source)
    counter = unIO(newIORef(0))  #597 (line in Coconut source)
    memo = unIO(  #598 (line in Coconut source)
        memoizeMVar((_coconut_op_U2a_U3e)(threadDelay(5000), atomicModifyIORef(counter, lambda n: (n + 1, n)))))  #599 (line in Coconut source)
    assert (  #601 (line in Coconut source)
        unIO(replicateConcurrently(10, runMemoized(memo))) == [0,] * 10  #602 (line in Coconut source)
        and unIO(readIORef(counter)) == 1)  #603 (line in Coconut source)


# Files and semaphores:



def test_temporary():  #610 (line in Coconut source)
    @_coconut_tco  #611 (line in Coconut source)
    def use(path, handle):  #611 (line in Coconut source)
        handle.write("hi")  #612 (line in Coconut source)
        return _coconut_tail_call_of((bind))(doesFileExist(path),  #613 (line in Coconut source)
            (lambda exists: fmap(lambda env: (path, exists, env), ask)))  #614 (line in Coconut source)


    path, existed, env = run_reader(withSystemTempFile("foo.txt", use))  #617 (line in Coconut source)
    assert existed and env == 10 and not os.path.exists(path) and path.endswith(".txt")  #618 (line in Coconut source)
    directory, there = unIO(  #619 (line in Coconut source)
        withSystemTempDirectory("bar", lambda d: fmap(lambda x: (d, x), doesDirectoryExist(d))))  #620 (line in Coconut source)
    assert (  #622 (line in Coconut source)
        there  #623 (line in Coconut source)
        and not os.path.exists(directory)  #624 (line in Coconut source)
        and os.path.basename(directory).startswith("bar-"))  #625 (line in Coconut source)
    gone = unIO(newIORef(""))  #627 (line in Coconut source)
    failing = withSystemTempDirectory(  #628 (line in Coconut source)
        "baz", lambda d: (_coconut_op_U2a_U3e)(liftIO(writeIORef(gone, d)), throwIO(exception1)))  #629 (line in Coconut source)
    assert (  #631 (line in Coconut source)
        raised(lambda: unIO(evalStateT(failing, 0))) is exception1  #632 (line in Coconut source)
        and not os.path.exists(unIO(readIORef(gone))))  #633 (line in Coconut source)
    written = unIO(writeSystemTempFile("x.txt", "contents"))  #635 (line in Coconut source)
    assert unIO(withFile(written, ReadMode(), lambda h: liftIO(IO(h.read)))) == "contents"  #636 (line in Coconut source)
    os.remove(written)  #637 (line in Coconut source)



def test_semaphores():  #640 (line in Coconut source)
    sem = unIO(newQSem(1))  #641 (line in Coconut source)
    assert run_reader((_coconut_op_U2a_U3e)(withQSem(sem, ask), withQSem(sem, ask))) == 10  #642 (line in Coconut source)
    assert (  #643 (line in Coconut source)
        raised(lambda: unIO(withQSem(sem, throwIO(exception1)))) is exception1  #644 (line in Coconut source)
        and unIO(withQSem(sem, IO(lambda: 1))) == 1)  #645 (line in Coconut source)
    assert (  #647 (line in Coconut source)
        unIO((bind)(newQSemN(3), (lambda s: withQSemN(s, 3, withQSemN(s, 0, IO(lambda: 2))))))  #648 (line in Coconut source)
        == 2)  #649 (line in Coconut source)
    assert unIO(getMonotonicTime) <= unIO(getMonotonicTime)  #651 (line in Coconut source)
