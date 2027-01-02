#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xea3e884b

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_managed_process.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Control.Distributed.Process.ManagedProcess, Extras, and Async, some of
which are the packages' own.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

import prelude.Control.Distributed.Process.ManagedProcess.Server.Restricted as Restricted  #10 (line in Coconut source)
import prelude.Network.Transport.InMemory as InMemory  #11 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of it is tested)  #12 (line in Coconut source)
from prelude import *  # NOQA (all of it is tested)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import newTQueueIO  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import readTQueue  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import TQueue  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TQueue import writeTQueue  #14 (line in Coconut source)
from prelude.Control.Distributed.Process import call as callRemote  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import die  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedException  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedNormal  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import DiedUnknownId  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import exit  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import expect  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import expectTimeout  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfNode  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import getSelfPid  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import kill  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import match  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import matchIf  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import monitor  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import newChan  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import NodeId  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import Process  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessId  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import ProcessMonitorNotification  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveChan  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import receiveWait  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import register  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import send  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import sendChan  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import SendPort  #20 (line in Coconut source)
from prelude.Control.Distributed.Process import spawnLocal  #20 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import async_  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import AsyncCancelled  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import AsyncDone  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import AsyncFailed  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import asyncLinked  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import AsyncLinkFailed  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import AsyncPending  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import asyncWorker  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import cancel  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import cancelKill  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import cancelWait  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import cancelWith  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import check  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import monitorAsync  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import poll  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import remoteTask  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import task  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import wait  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import waitAny  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import waitAnyCancel  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import waitAnyTimeout  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import waitBoth  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import waitCancelTimeout  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import waitCheckTimeout  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import waitEither  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Async import waitTimeout  #48 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import mkClosure  #76 (line in Coconut source)
from prelude.Control.Distributed.Process.Closure import remotable  #76 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import awaitExit  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitNormal  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitOther  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitReason  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import ExitShutdown  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import isProcessAlive  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import linkOnFailure  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import Registered  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import RemoteRegistered  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import resolve  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import sendTo  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras import whereisOrStart  #77 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import after  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import asTimeout  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Delay  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import diffTimeToTimeInterval  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import hours  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Infinity  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import microSeconds  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import milliSeconds  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import minutes  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import NoDelay  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import Seconds  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import seconds  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import timeIntervalToDiffTime  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Time import within  #91 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import cancelTimer  #107 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import flushTimer  #107 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import resetTimer  #107 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import sendAfter  #107 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import sleep  #107 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import startTimer  #107 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import Tick  #107 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import ticker  #107 (line in Coconut source)
from prelude.Control.Distributed.Process.Extras.Timer import waitFor  #107 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Control.Distributed.Process.ManagedProcess")  # NOQA (all of it is tested)  #118 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess import *  # NOQA (all of it is tested)  #118 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #118 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import api_  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import apiSafe  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import dequeue  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import enqueue  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import ensure  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import info  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import prioritiseCall_  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import prioritiseCast_  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import prioritiseInfo_  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import processQueue  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import processState  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import refuse  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import rejectApi  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import safe  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import setPriority  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import setProcessState  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import store  #119 (line in Coconut source)
from prelude.Control.Distributed.Process.ManagedProcess.Server.Priority import reject as rejectMessage  #124 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import closeLocalNode  #127 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import initRemoteTable  #127 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import newLocalNode  #127 (line in Coconut source)
from prelude.Control.Distributed.Process.Node import runProcess  #127 (line in Coconut source)
from prelude.Control.Monad import replicateM  #130 (line in Coconut source)
from prelude.Control.Monad.IO.Class import liftIO  #131 (line in Coconut source)
from prelude.base.classes import lift as lift_  #132 (line in Coconut source)
from prelude.Data.Maybe import isNothing  #133 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToNominalDiffTime  #134 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def run(action: IO[T.Any]) -> T.Any:  #137 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(action)  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #137 (line in Coconut source)


@pytest.fixture(scope="module")  #141 (line in Coconut source)
def nodes():  #142 (line in Coconut source)
    transport = run(InMemory.createTransport)  #143 (line in Coconut source)
    made = [run(newLocalNode(transport, initRemoteTable)) for _ in range(2)]  #144 (line in Coconut source)
    yield made  #145 (line in Coconut source)
    consume(map(_coconut_base_compose(closeLocalNode, (run, 0, False)), made))  #146 (line in Coconut source)
    run(transport.closeTransport)  #147 (line in Coconut source)



@pytest.fixture  #150 (line in Coconut source)
def on(nodes):  #151 (line in Coconut source)
    """What a process gives on a node."""  #152 (line in Coconut source)

    @_coconut_tco  #154 (line in Coconut source)
    def on_node(proc: Process[T.Any]) -> T.Any:  #154 (line in Coconut source)
        done = run(newEmptyMVar)  #155 (line in Coconut source)
        run(runProcess(nodes[0], proc.__bind__(lambda x: liftIO(putMVar(done, x)))))  #156 (line in Coconut source)
        return _coconut_tail_call_of(run)(takeMVar(done))  #157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(on_node, None, lambda: {"Process": lambda: Process, "T": lambda: T})  #154 (line in Coconut source)


    return on_node  #159 (line in Coconut source)


# Extras:



def test_time_intervals() -> None:  #165 (line in Coconut source)
    assert [  #166 (line in Coconut source)
        asTimeout(t)  #167 (line in Coconut source)
        for t in (microSeconds(5), milliSeconds(5), seconds(5), minutes(5), hours(5))  #168 (line in Coconut source)
        ] == [5, 5000, 5000000, 300000000, 18000000000]  #169 (line in Coconut source)
    assert within(3, Seconds()) == seconds(3)  #170 (line in Coconut source)
    assert after(3, Seconds()) == 3000000  #171 (line in Coconut source)
    assert timeIntervalToDiffTime(milliSeconds(1500)) == secondsToNominalDiffTime(1.5)  #172 (line in Coconut source)
    assert asTimeout(diffTimeToTimeInterval(secondsToNominalDiffTime(1.5))) == 1500000  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_time_intervals)  #165 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def echo_once() -> Process[Unit]:  #176 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[ProcessId, str])  #177 (line in Coconut source)
    return _coconut_tail_call_of(expect(_coconut.Annotated['(_coconut.tuple[ProcessId, str])', _coconut_type_expr_0]).__bind__)(lambda msg: send(msg[0], msg[1] + "!"))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(echo_once)  #176 (line in Coconut source)


def test_names_as_addresses(on, nodes) -> None:  #180 (line in Coconut source)
    @do  #181 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #182 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #182 (line in Coconut source)
        us = await getSelfPid  #183 (line in Coconut source)
        pid = await whereisOrStart("echo", echo_once())  #184 (line in Coconut source)
        same = await whereisOrStart("echo", echo_once())  #185 (line in Coconut source)
        by_name = await resolve(Registered("echo"))  #186 (line in Coconut source)
        by_node = await resolve(RemoteRegistered("echo", await getSelfNode))  #187 (line in Coconut source)
        nobody = await resolve(Registered("nobody"))  #188 (line in Coconut source)
        alive = await isProcessAlive(pid)  #189 (line in Coconut source)
        await sendTo(Registered("echo"), (us, "hi"))  #190 (line in Coconut source)
        heard = await expect(str)  #191 (line in Coconut source)
        await awaitExit(pid)  #192 (line in Coconut source)
        gone = await isProcessAlive(pid)  #193 (line in Coconut source)
        return pure((  #194 (line in Coconut source)
            same == pid,  #195 (line in Coconut source)
            by_name == Just(pid),  #196 (line in Coconut source)
            by_node == Just(pid),  #197 (line in Coconut source)
            nobody,  #198 (line in Coconut source)
            alive,  #199 (line in Coconut source)
            heard,  #200 (line in Coconut source)
            gone))  #201 (line in Coconut source)


    assert on(talk()) == (True, True, True, nothing, True, "hi!", False)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names_as_addresses)  #180 (line in Coconut source)


def test_link_on_failure(on) -> None:  #207 (line in Coconut source)
    @do  #208 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ProcessId": lambda: not TYPE_CHECKING and ProcessId, "Process": lambda: not TYPE_CHECKING and Process, "Unit": lambda: not TYPE_CHECKING and Unit})  #209 (line in Coconut source)
    async def waits(us: ProcessId, other: ProcessId) -> Process[Unit]:  #209 (line in Coconut source)
        await linkOnFailure(other)  #210 (line in Coconut source)
        await send(us, "linked")  #211 (line in Coconut source)
        await expect(str)  #212 (line in Coconut source)
        return pure(())  #213 (line in Coconut source)


    @do  #215 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "Process": lambda: not TYPE_CHECKING and Process, "Unit": lambda: not TYPE_CHECKING and Unit})  #216 (line in Coconut source)
    async def ends(message: str) -> Process[Unit]:  #216 (line in Coconut source)
        text = await expect(str)  #217 (line in Coconut source)
        if text != message:  #218 (line in Coconut source)
            return die(text)  #219 (line in Coconut source)
        return pure(())  #220 (line in Coconut source)

    # (whether the process that's linked is still there, after at most this long)

    @do  #223 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "int": lambda: not TYPE_CHECKING and int, "Process": lambda: not TYPE_CHECKING and Process, "bool": lambda: not TYPE_CHECKING and bool})  #224 (line in Coconut source)
    async def talk(text: str, micros: int) -> Process[bool]:  #224 (line in Coconut source)
        us = await getSelfPid  #225 (line in Coconut source)
        other = await spawnLocal(ends("well"))  #226 (line in Coconut source)
        pid = await spawnLocal(waits(us, other))  #227 (line in Coconut source)
        await expect(str)  #228 (line in Coconut source)
        await monitor(pid)  #229 (line in Coconut source)
        # (the link is a process that starts watching us both)
        await sleep(milliSeconds(200))  #231 (line in Coconut source)
        await send(other, text)  #232 (line in Coconut source)
        died = await expectTimeout(micros, ProcessMonitorNotification)  #233 (line in Coconut source)
        await kill(pid, "done")  #234 (line in Coconut source)
        return pure(isNothing(died))  #235 (line in Coconut source)


    assert on(talk("well", 100000))  #237 (line in Coconut source)
    assert not on(talk("badly", 20000000))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_link_on_failure)  #207 (line in Coconut source)


def test_timers(on) -> None:  #241 (line in Coconut source)
    @do  #242 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #243 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #243 (line in Coconut source)
        us = await getSelfPid  #244 (line in Coconut source)
        await sendAfter(milliSeconds(100), us, "later")  #245 (line in Coconut source)
        early = await expectTimeout(0, str)  #246 (line in Coconut source)
        late = await expect(str)  #247 (line in Coconut source)
        cancelled = await sendAfter(milliSeconds(90), us, "never")  #248 (line in Coconut source)
        await cancelTimer(cancelled)  #249 (line in Coconut source)
        nothing_came = await expectTimeout(100000, str)  #250 (line in Coconut source)
        clock = await ticker(milliSeconds(10), us)  #251 (line in Coconut source)
        await expect(Tick)  #252 (line in Coconut source)
        await expect(Tick)  #253 (line in Coconut source)
        await cancelTimer(clock)  #254 (line in Coconut source)
        slow = await startTimer(milliSeconds(600), us, "slow")  #255 (line in Coconut source)
        await sleep(milliSeconds(300))  #256 (line in Coconut source)
        await resetTimer(slow)  #257 (line in Coconut source)
        await sleep(milliSeconds(450))  #258 (line in Coconut source)
        not_yet = await expectTimeout(0, str)  #259 (line in Coconut source)
        at_last = await expect(str)  #260 (line in Coconut source)
        # (it goes on, so it could come again if this machine is slow)
        await flushTimer(slow, "slow", Infinity())  #262 (line in Coconut source)
        done = await sendAfter(milliSeconds(5), us, "flushed")  #263 (line in Coconut source)
        await sleep(milliSeconds(50))  #264 (line in Coconut source)
        await flushTimer(done, "flushed", Infinity())  #265 (line in Coconut source)
        flushed = await expectTimeout(0, str)  #266 (line in Coconut source)
        return pure((early, late, nothing_came, not_yet, at_last, flushed))  #267 (line in Coconut source)


    assert on(talk()) == (nothing, Just("later").x, nothing, nothing, "slow", nothing)  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timers)  #241 (line in Coconut source)


def test_waiting_for_a_delay(on) -> None:  #272 (line in Coconut source)
    @do  #273 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #274 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #274 (line in Coconut source)
        await send(await getSelfPid, 5)  #275 (line in Coconut source)
        return pure((  #276 (line in Coconut source)
            await waitFor(NoDelay(), [match(str, pure),]),  #277 (line in Coconut source)
            await waitFor(Delay(milliSeconds(5)), [match(str, pure),]),  #278 (line in Coconut source)
            await waitFor(Infinity(), [match(int, pure),])))  #279 (line in Coconut source)


    assert on(talk()) == (nothing, nothing, Just(5))  #282 (line in Coconut source)


# Async:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_waiting_for_a_delay)  #272 (line in Coconut source)


@remotable  #288 (line in Coconut source)
@_coconut_tco  #289 (line in Coconut source)
@_coconut_lazy_annotated  #289 (line in Coconut source)
def plus_one(n: int) -> Process[int]:  #289 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(n + 1)  #289 (line in Coconut source)



def test_async_on_two_nodes(on, nodes) -> None:  #292 (line in Coconut source)
    @do  #293 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"NodeId": lambda: not TYPE_CHECKING and NodeId, "Process": lambda: not TYPE_CHECKING and Process, "int": lambda: not TYPE_CHECKING and int})  #294 (line in Coconut source)
    async def talk(nid: NodeId) -> Process[int]:  #294 (line in Coconut source)
        there = await async_(remoteTask(nid, mkClosure(plus_one)(1)))  #295 (line in Coconut source)
        here = await async_(task(expect(int)))  #296 (line in Coconut source)
        await send(asyncWorker(here), 5)  #297 (line in Coconut source)
        a, b = await waitBoth(there, here)  #298 (line in Coconut source)
        return pure((a, b))  #299 (line in Coconut source)


    assert on(talk(nodes[1].localNodeId)) == (AsyncDone(2), AsyncDone(5))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_async_on_two_nodes)  #292 (line in Coconut source)


def test_asking_an_async(on) -> None:  #304 (line in Coconut source)
    @do  #305 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #306 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #306 (line in Coconut source)
        work = await async_(task(expect(str)))  #307 (line in Coconut source)
        before = (  #308 (line in Coconut source)
            await poll(work), await check(work), await waitTimeout(1000, work),  #309 (line in Coconut source)
            await waitCheckTimeout(1000, work))  #310 (line in Coconut source)
        ref = await monitorAsync(work)  #312 (line in Coconut source)
        await send(asyncWorker(work), "x")  #313 (line in Coconut source)
        gone = await expect(ProcessMonitorNotification)  #314 (line in Coconut source)
        after_ = (  #315 (line in Coconut source)
            await wait(work), await poll(work), await waitTimeout(1000, work),  #316 (line in Coconut source)
            await wait(work.__fmap__(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")))))  #317 (line in Coconut source)
        return pure((before, after_, gone.ref == ref, gone.reason))  #319 (line in Coconut source)


    assert on(talk()) == (  #321 (line in Coconut source)
        (AsyncPending(), nothing, nothing, AsyncPending()),  #322 (line in Coconut source)
        (AsyncDone("x"), AsyncDone("x"), Just(AsyncDone("x")), AsyncDone("X")),  #323 (line in Coconut source)
        True,  #324 (line in Coconut source)
        DiedNormal())  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_asking_an_async)  #304 (line in Coconut source)


def test_stopping_an_async(on) -> None:  #329 (line in Coconut source)
    @do  #330 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #331 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #331 (line in Coconut source)
        first, second, third, fourth, fifth = await replicateM(  #332 (line in Coconut source)
            5, async_(task(expect(str))))  #333 (line in Coconut source)
        await cancel(first)  #335 (line in Coconut source)
        await cancelKill("enough", third)  #336 (line in Coconut source)
        await cancelWith("a reason", fourth)  #337 (line in Coconut source)
        return pure((  #338 (line in Coconut source)
            await wait(first),  #339 (line in Coconut source)
            await cancelWait(second),  #340 (line in Coconut source)
            await wait(third),  #341 (line in Coconut source)
            await wait(fourth),  #342 (line in Coconut source)
            await waitCancelTimeout(1000, fifth)))  #343 (line in Coconut source)


    a, b, c, d, e = on(talk())  #346 (line in Coconut source)
    assert (a, b, e) == (AsyncCancelled(), AsyncCancelled(), AsyncCancelled())  #347 (line in Coconut source)
    assert (isinstance)(c, AsyncFailed) and "enough" in repr(c.reason)  #348 (line in Coconut source)
    assert (isinstance)(d, AsyncFailed) and (isinstance)(d.reason, DiedException)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stopping_an_async)  #329 (line in Coconut source)


def test_any_of_some_asyncs(on) -> None:  #352 (line in Coconut source)
    @do  #353 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #354 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #354 (line in Coconut source)
        works = await replicateM(3, async_(task(expect(str))))  #355 (line in Coconut source)
        none = await waitAnyTimeout(1000, works)  #356 (line in Coconut source)
        await send(asyncWorker(works[1]), "b")  #357 (line in Coconut source)
        found, result = await waitAny(works)  #358 (line in Coconut source)
        which = await waitEither(works[0], works[1])  #359 (line in Coconut source)
        await waitAnyCancel(works)  #360 (line in Coconut source)
        ends = (await wait(works[0]), await wait(works[2]))  #361 (line in Coconut source)
        return pure((none, found == works[1], result, which, ends))  #362 (line in Coconut source)


    assert on(talk()) == (  #364 (line in Coconut source)
        nothing,  #365 (line in Coconut source)
        True,  #366 (line in Coconut source)
        AsyncDone("b"),  #367 (line in Coconut source)
        Right(AsyncDone("b")),  #368 (line in Coconut source)
        (AsyncCancelled(), AsyncCancelled()))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_any_of_some_asyncs)  #352 (line in Coconut source)


def test_a_linked_async(on) -> None:  #373 (line in Coconut source)
    @do  #374 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ProcessId": lambda: not TYPE_CHECKING and ProcessId, "T": lambda: not TYPE_CHECKING and T, "Process": lambda: not TYPE_CHECKING and Process, "Unit": lambda: not TYPE_CHECKING and Unit})  #375 (line in Coconut source)
    async def starts(us: ProcessId, tell: T.Any) -> Process[Unit]:  #375 (line in Coconut source)
        work = await asyncLinked(task(expect(str)))  #376 (line in Coconut source)
        await liftIO(putMVar(tell, work))  #377 (line in Coconut source)
        return pure(())  #378 (line in Coconut source)


    @do  #380 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #381 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #381 (line in Coconut source)
        tell = await liftIO(newEmptyMVar)  #382 (line in Coconut source)
        await spawnLocal(starts(await getSelfPid, tell))  #383 (line in Coconut source)
        return wait(await liftIO(takeMVar(tell)))  #384 (line in Coconut source)

    # (it can end before anything has begun to watch it)

    assert on(talk()) in (  #387 (line in Coconut source)
        AsyncLinkFailed(DiedNormal()), AsyncLinkFailed(DiedUnknownId()))  #388 (line in Coconut source)


# Servers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_linked_async)  #373 (line in Coconut source)


class Add(_coconut.NamedTuple("Add", [("n", 'int')])):  #395 (line in Coconut source)
    __slots__ = ()  #395 (line in Coconut source)
    _coconut_is_data = True  #395 (line in Coconut source)
    __match_args__ = ('n',)  #395 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #395 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #395 (line in Coconut source)
    def __eq__(self, other):  #395 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #395 (line in Coconut source)
    def __hash__(self):  #395 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #395 (line in Coconut source)
    if not TYPE_CHECKING:  #395 (line in Coconut source)
        n: int  #395 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #395 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #395 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #395 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #395 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #395 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (n,) = _coconut.data_field_getters(1)  #395 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #395 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('n',))  #395 (line in Coconut source)
class Total(_coconut.collections.namedtuple("Total", ())):  #396 (line in Coconut source)
    __slots__ = ()  #396 (line in Coconut source)
    _coconut_is_data = True  #396 (line in Coconut source)
    __match_args__ = ()  #396 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #396 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #396 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #396 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #396 (line in Coconut source)
    def __eq__(self, other):  #396 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #396 (line in Coconut source)
    def __hash__(self):  #396 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #396 (line in Coconut source)
    if not TYPE_CHECKING:  #396 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #396 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #396 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #396 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #396 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #396 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #396 (line in Coconut source)

class Crash(_coconut.collections.namedtuple("Crash", ())):  #397 (line in Coconut source)
    __slots__ = ()  #397 (line in Coconut source)
    _coconut_is_data = True  #397 (line in Coconut source)
    __match_args__ = ()  #397 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #397 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #397 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #397 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #397 (line in Coconut source)
    def __eq__(self, other):  #397 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #397 (line in Coconut source)
    def __hash__(self):  #397 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #397 (line in Coconut source)
    if not TYPE_CHECKING:  #397 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #397 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #397 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #397 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #397 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #397 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #397 (line in Coconut source)

class Quit(_coconut.collections.namedtuple("Quit", ())):  #398 (line in Coconut source)
    __slots__ = ()  #398 (line in Coconut source)
    _coconut_is_data = True  #398 (line in Coconut source)
    __match_args__ = ()  #398 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #398 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #398 (line in Coconut source)
    def __eq__(self, other):  #398 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #398 (line in Coconut source)
    def __hash__(self):  #398 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #398 (line in Coconut source)
    if not TYPE_CHECKING:  #398 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #398 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #398 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #398 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #398 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #398 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #398 (line in Coconut source)

class Nobody(_coconut.collections.namedtuple("Nobody", ())):  #399 (line in Coconut source)
    __slots__ = ()  #399 (line in Coconut source)
    _coconut_is_data = True  #399 (line in Coconut source)
    __match_args__ = ()  #399 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #399 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #399 (line in Coconut source)
    def __eq__(self, other):  #399 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #399 (line in Coconut source)
    def __hash__(self):  #399 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #399 (line in Coconut source)
    if not TYPE_CHECKING:  #399 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #399 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #399 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #399 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #399 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #399 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #399 (line in Coconut source)



@_coconut_tco  #402 (line in Coconut source)
def reads_state(  #402 (line in Coconut source)
    state: int,  #403 (line in Coconut source)
    _: T.Any  #404 (line in Coconut source)
    ) -> Process[ProcessReply[int, int]]:  #405 (line in Coconut source)
    return _coconut_tail_call_of(reply)(state, state)  #405 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reads_state)  #402 (line in Coconut source)


def crashes(_: int, _c: Crash) -> Process[T.Any]:  #408 (line in Coconut source)
    raise ValueError("crashed")  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(crashes)  #408 (line in Coconut source)


counting: ProcessDefinition[int] = ProcessDefinition(apiHandlers=[  #412 (line in Coconut source)
    handleCast(Add, lambda total, add: continue_(total + add.n)),  #413 (line in Coconut source)
    handleCall(Total, reads_state),  #414 (line in Coconut source)
    handleCall(Crash, crashes),  #415 (line in Coconut source)
    handleCast_(Quit, lambda _: stop_(ExitNormal()))])  #416 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #412 (line in Coconut source)

@_coconut_tco  #419 (line in Coconut source)
def begin(n: int) -> Process[InitResult[int]]:  #419 (line in Coconut source)
    return _coconut_tail_call_of(Process.__pure__)(InitOk(n, Infinity()))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(begin)  #419 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def serves(kind: str, n: T.Any, start: T.Any, definition: T.Any) -> Process[Unit]:  #422 (line in Coconut source)
    if kind == "serve":  #423 (line in Coconut source)
        return _coconut_tail_call_of(serve)(n, start, definition)  #423 (line in Coconut source)
    return _coconut_tail_call_of(pserve)(n, start, prioritised(definition, []))  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serves)  #422 (line in Coconut source)


@pytest.fixture(params=["serve", "pserve"])  #428 (line in Coconut source)
@_coconut_lazy_annotated  #429 (line in Coconut source)
def kind(request) -> str:  #429 (line in Coconut source)
    return request.param  #430 (line in Coconut source)



@_coconut_tco  #433 (line in Coconut source)
def end_of(pid: ProcessId, action: Process[T.Any]) -> Process[T.Any]:  #433 (line in Coconut source)
    """How a process ends after something."""  #434 (line in Coconut source)

    @do  #436 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #437 (line in Coconut source)
    async def ends() -> Process[T.Any]:  #437 (line in Coconut source)
        ref = await monitor(pid)  #438 (line in Coconut source)
        await action  #439 (line in Coconut source)
        return receiveWait([matchIf(  #440 (line in Coconut source)
            ProcessMonitorNotification,  #441 (line in Coconut source)
            lambda gone: gone.ref == ref,  #442 (line in Coconut source)
            lambda gone: pure(gone.reason)),])  #443 (line in Coconut source)


    return _coconut_tail_call_of(ends)()  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(end_of)  #433 (line in Coconut source)


def test_a_counter(on, kind: str) -> None:  #449 (line in Coconut source)
    @do  #450 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #451 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #451 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 10, begin, counting))  #452 (line in Coconut source)
        await cast(pid, Add(5))  #453 (line in Coconut source)
        await cast(pid, Add(1))  #454 (line in Coconut source)
        total = await call(int, pid, Total())  #455 (line in Coconut source)
        same = await tryCall(int, pid, Total())  #456 (line in Coconut source)
        timed = await callTimeout(int, pid, Total(), seconds(5))  #457 (line in Coconut source)
        later = await callAsync(int, pid, Total())  #458 (line in Coconut source)
        done = await wait(later)  #459 (line in Coconut source)
        ended = await end_of(pid, cast(pid, Quit()))  #460 (line in Coconut source)
        none = await tryCall(int, pid, Total())  #461 (line in Coconut source)
        return pure((total, same, timed, done, ended, none))  #462 (line in Coconut source)


    assert on(talk()) == (16, Just(16), Just(16), AsyncDone(16), DiedNormal(), nothing)  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_counter)  #449 (line in Coconut source)


def test_when_calls_fail(on, kind: str) -> None:  #467 (line in Coconut source)
    @do  #468 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #469 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #469 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 10, begin, counting))  #470 (line in Coconut source)
        wrong_type = await safeCall(str, pid, Total())  #471 (line in Coconut source)
        crash = await safeCall(int, pid, Crash())  #472 (line in Coconut source)
        after_ = await safeCall(int, pid, Total())  #473 (line in Coconut source)
        nobody = await safeCall(int, Registered("nobody"), Total())  #474 (line in Coconut source)
        other = await spawnLocal(serves(kind, 10, begin, counting))  #475 (line in Coconut source)
        unhandled = await safeCall(int, other, Nobody())  #476 (line in Coconut source)
        return pure((wrong_type, crash, after_, nobody, unhandled))  #477 (line in Coconut source)


    wrong_type, crash, after_, nobody, unhandled = on(talk())  #479 (line in Coconut source)
    assert "the type" in wrong_type.x.reason, TYPE_CHECKING or _coconut_assert_msg('"the type" in wrong_type.x.reason', 'wrong_type.x.reason', wrong_type.x.reason)  #480 (line in Coconut source)
    assert "crashed" in crash.x.reason, TYPE_CHECKING or _coconut_assert_msg('"crashed" in crash.x.reason', 'crash.x.reason', crash.x.reason)  #481 (line in Coconut source)
    assert "DiedUnknownId" in after_.x.reason, TYPE_CHECKING or _coconut_assert_msg('"DiedUnknownId" in after_.x.reason', 'after_.x.reason', after_.x.reason)  #482 (line in Coconut source)
    assert (isinstance)(nobody, Left)  #483 (line in Coconut source)
    assert "UnhandledInput" in unhandled.x.reason, TYPE_CHECKING or _coconut_assert_msg('"UnhandledInput" in unhandled.x.reason', 'unhandled.x.reason', unhandled.x.reason)  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_when_calls_fail)  #467 (line in Coconut source)


def test_an_init_that_fails_or_ignores(on, kind: str) -> None:  #487 (line in Coconut source)
    @_coconut_tco  #488 (line in Coconut source)
    def fails(_: int) -> Process[T.Any]:  #488 (line in Coconut source)
        return _coconut_tail_call_of(Process.__pure__)(InitStop("no"))  #488 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails, None, lambda: {"int": lambda: int, "Process": lambda: Process, "T": lambda: T})  #488 (line in Coconut source)


    @_coconut_tco  #489 (line in Coconut source)
    def ignores(_: int) -> Process[T.Any]:  #489 (line in Coconut source)
        return _coconut_tail_call_of(Process.__pure__)(InitIgnore())  #489 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ignores, None, lambda: {"int": lambda: int, "Process": lambda: Process, "T": lambda: T})  #489 (line in Coconut source)


    @do  #491 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "Process": lambda: not TYPE_CHECKING and Process})  #492 (line in Coconut source)
    async def talk(start: T.Any) -> Process[T.Any]:  #492 (line in Coconut source)
        pid = await spawnLocal(  #493 (line in Coconut source)
            expect(str).__bind__(lambda _: serves(kind, 1, start, counting)))  #494 (line in Coconut source)
        return end_of(pid, send(pid, "go"))  #496 (line in Coconut source)


    assert "no" in repr(on(talk(fails)))  #498 (line in Coconut source)
    assert on(talk(ignores)) == DiedNormal()  #499 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_init_that_fails_or_ignores)  #487 (line in Coconut source)


def test_conditions_and_replies(on, kind: str) -> None:  #502 (line in Coconut source)
    definition: ProcessDefinition[int] = ProcessDefinition(apiHandlers=[  #503 (line in Coconut source)
        handleCallIf(int, input((_coconut_complex_partial(_coconut.operator.lt, {1: 0}, 2, ()))), lambda s, _: reject(s, "negative")),  #504 (line in Coconut source)
        handleCallIf(int, state((_coconut_complex_partial(_coconut.operator.gt, {1: 100}, 2, ()))), lambda s, _: reply("full", s)),  #505 (line in Coconut source)
        handleCallIf(int, condition(lambda s, n: s == n), lambda s, _: reply("same", s)),  #506 (line in Coconut source)
        handleCallIf_(int, input((_coconut_complex_partial(_coconut.operator.gt, {1: 1000}, 2, ()))), lambda n: pure("big")),  #507 (line in Coconut source)
        handleCall(int, lambda s, n: replyWith("ok", ProcessTimeout(Infinity(), s + n))),  #508 (line in Coconut source)
        handleCall_(str, lambda s: pure(s.upper())),  #509 (line in Coconut source)
        handleCastIf(int, input((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), lambda s, n: continue_(s + n)),  #510 (line in Coconut source)
        handleCastIf_(int, state((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), lambda _: (lambda _: continue_(0)))])  #511 (line in Coconut source)

    @do  #514 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #515 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #515 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 5, begin, definition))  #516 (line in Coconut source)
        answers = await mapM(_coconut_partial(safeCall, str, pid), [-1, 5, 2000, 1, 6, "x"])  #517 (line in Coconut source)
        await cast(pid, 200)  #518 (line in Coconut source)
        full = await call(str, pid, 1)  #519 (line in Coconut source)
        await cast(pid, -1)  #520 (line in Coconut source)
        return pure(([*answers,], full, await call(str, pid, 0)))  #521 (line in Coconut source)


    assert on(talk()) == (  #523 (line in Coconut source)
        [Left(ExitOther("negative")), Right("same"), Right("big"), Right("ok"),  #524 (line in Coconut source)
         Right("same"), Right("X")],  #525 (line in Coconut source)
        "full",  #526 (line in Coconut source)
        "same")  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conditions_and_replies)  #502 (line in Coconut source)


def test_deferred_replies(on, kind: str) -> None:  #531 (line in Coconut source)
    keeps: ProcessDefinition[T.Any] = ProcessDefinition(apiHandlers=[  #532 (line in Coconut source)
        handleCallFrom(str, lambda ref, _, x: noReply_((ref, x))),  #533 (line in Coconut source)
        handleCast_(Quit, lambda _: (lambda kept: replyTo(kept[0], kept[1] + "!").__bind__(  #534 (line in Coconut source)
            lambda _: stop(ExitNormal()))))])  #535 (line in Coconut source)

    @do  #539 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #540 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #540 (line in Coconut source)
        pid = await spawnLocal(serves(kind, None, begin, keeps))  #541 (line in Coconut source)
        work = await callAsync(str, pid, "Hello")  #542 (line in Coconut source)
        pending = await waitCheckTimeout(50000, work)  #543 (line in Coconut source)
        await cast(pid, Quit())  #544 (line in Coconut source)
        return pure((pending, await wait(work)))  #545 (line in Coconut source)


    assert on(talk()) == (AsyncPending(), AsyncDone("Hello!"))  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deferred_replies)  #531 (line in Coconut source)


def test_channels(on, kind: str) -> None:  #550 (line in Coconut source)
    counts: ProcessDefinition[Unit] = ProcessDefinition(apiHandlers=[  #551 (line in Coconut source)
        handleRpcChan(int, lambda port, s, n: mapM_(_coconut_partial(replyChan, port), range(n)).__bind__(  #552 (line in Coconut source)
            lambda _: continue_(s))),  #553 (line in Coconut source)
        handleRpcChan_(str, lambda port, x: (lambda s: replyChan(port, x).__bind__(  #555 (line in Coconut source)
            lambda _: continue_(s))))])  #556 (line in Coconut source)

    @do  #560 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #561 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #561 (line in Coconut source)
        pid = await spawnLocal(serves(kind, (), statelessInit(Infinity()), counts))  #562 (line in Coconut source)
        port = await callChan(int, pid, 3)  #563 (line in Coconut source)
        numbers = await replicateM(3, receiveChan(port))  #564 (line in Coconut source)
        text = await syncCallChan(str, pid, "hello")  #565 (line in Coconut source)
        await cast(pid, "nobody handles this")  #566 (line in Coconut source)
        dead = await syncSafeCallChan(str, pid, "hello")  #567 (line in Coconut source)
        return pure(([*numbers,], text, dead))  #568 (line in Coconut source)


    numbers, text, dead = on(talk())  #570 (line in Coconut source)
    assert (numbers, text) == ([0, 1, 2], "hello")  #571 (line in Coconut source)
    assert (isinstance)(dead, Left)  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_channels)  #550 (line in Coconut source)


def test_other_messages_and_policies(on, kind: str) -> None:  #575 (line in Coconut source)
    @_coconut_tco  #576 (line in Coconut source)
    def server(  #576 (line in Coconut source)
        policy: UnhandledMessagePolicy  #577 (line in Coconut source)
        ) -> ProcessDefinition[int]:  #578 (line in Coconut source)
        return _coconut_tail_call_of(ProcessDefinition)(  #578 (line in Coconut source)
            apiHandlers=[handleCall(Total, reads_state),],  #579 (line in Coconut source)
            infoHandlers=[handleInfo(int, lambda s, n: continue_(s + n)),],  #580 (line in Coconut source)
            unhandledMessagePolicy=policy)  #581 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None,  #576 (line in Coconut source)
        lambda: {"UnhandledMessagePolicy": lambda: UnhandledMessagePolicy,  #577 (line in Coconut source)
        "ProcessDefinition": lambda: ProcessDefinition, "int": lambda: int})  #578 (line in Coconut source)


    @do  #584 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #585 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #585 (line in Coconut source)
        us = await getSelfPid  #586 (line in Coconut source)
        drops = await spawnLocal(serves(kind, 0, begin, server(Drop())))  #587 (line in Coconut source)
        await send(drops, 5)  #588 (line in Coconut source)
        await send(drops, "?")  #589 (line in Coconut source)
        await cast(drops, "?")  #590 (line in Coconut source)
        total = await call(int, drops, Total())  #591 (line in Coconut source)
        letters = await spawnLocal(serves(kind, 0, begin, server(DeadLetter(us))))  #592 (line in Coconut source)
        await send(letters, ("UNSOLICITED_MAIL", 500))  #593 (line in Coconut source)
        _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[str, int])  #594 (line in Coconut source)
        letter = await expect(_coconut.Annotated['(_coconut.tuple[str, int])', _coconut_type_expr_1])  #594 (line in Coconut source)
        await cast(letters, Quit())  #595 (line in Coconut source)
        inside = await receiveWait([matchIf(T.Any, lambda msg: True, pure),])  #596 (line in Coconut source)
        ends = await spawnLocal(serves(kind, 0, begin, server(Terminate())))  #597 (line in Coconut source)
        return pure((total, letter, inside.content, await end_of(ends, send(ends, "?"))))  #598 (line in Coconut source)


    total, letter, inside, end = on(talk())  #600 (line in Coconut source)
    assert (total, letter, inside) == (5, ("UNSOLICITED_MAIL", 500), Quit())  #601 (line in Coconut source)
    assert "UnhandledInput" in repr(end)  #602 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_messages_and_policies)  #575 (line in Coconut source)


def test_exit_handlers(on, kind: str) -> None:  #605 (line in Coconut source)
    @do  #606 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ProcessId": lambda: not TYPE_CHECKING and ProcessId, "int": lambda: not TYPE_CHECKING and int, "str": lambda: not TYPE_CHECKING and str, "Process": lambda: not TYPE_CHECKING and Process, "ProcessAction": lambda: not TYPE_CHECKING and ProcessAction})  #607 (line in Coconut source)
    async def tells(us: ProcessId, s: int, text: str) -> Process[ProcessAction[int]]:  #607 (line in Coconut source)
        await send(us, text)  #608 (line in Coconut source)
        return continue_(s + 1)  #609 (line in Coconut source)


    @_coconut_tco  #611 (line in Coconut source)
    def server(us: ProcessId) -> ProcessDefinition[int]:  #611 (line in Coconut source)
        return _coconut_tail_call_of(ProcessDefinition)(  #611 (line in Coconut source)
            apiHandlers=[handleCall(Total, reads_state),],  #612 (line in Coconut source)
            exitHandlers=[  #613 (line in Coconut source)
                handleExit(str, lambda _, s, text: tells(us, s, text)),  #614 (line in Coconut source)
                handleExitIf(int, lambda _, n: n > 5, lambda _, s, n: tells(us, s, repr(n)))],  #615 (line in Coconut source)
            shutdownHandler=lambda last, reason: send(us, (last, reason)))  #617 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"ProcessId": lambda: ProcessId, "ProcessDefinition": lambda: ProcessDefinition, "int": lambda: int})  #611 (line in Coconut source)


    @do  #620 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #621 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #621 (line in Coconut source)
        us = await getSelfPid  #622 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 0, begin, server(us)))  #623 (line in Coconut source)
        await call(int, pid, Total())  #624 (line in Coconut source)
        await exit(pid, "one")  #625 (line in Coconut source)
        first = await expect(str)  #626 (line in Coconut source)
        await exit(pid, 10)  #627 (line in Coconut source)
        second = await expect(str)  #628 (line in Coconut source)
        total = await call(int, pid, Total())  #629 (line in Coconut source)
        end = await end_of(pid, exit(pid, ExitShutdown()))  #630 (line in Coconut source)
        _coconut_type_expr_2 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[ExitState, ExitReason])  #631 (line in Coconut source)
        last = await expect(_coconut.Annotated['(_coconut.tuple[ExitState, ExitReason])', _coconut_type_expr_2])  #631 (line in Coconut source)
        another = await spawnLocal(serves(kind, 0, begin, server(us)))  #632 (line in Coconut source)
        await call(int, another, Total())  #633 (line in Coconut source)
        end_of_it = await end_of(another, exit(another, 1))  #634 (line in Coconut source)
        _coconut_type_expr_3 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[ExitState, ExitReason])  #635 (line in Coconut source)
        last_of_it = await receiveWait([match(_coconut.Annotated['(_coconut.tuple[ExitState, ExitReason])', _coconut_type_expr_3], pure),])  #635 (line in Coconut source)
        return pure((first, second, total, end, last, end_of_it, last_of_it))  #636 (line in Coconut source)


    first, second, total, end, last, end_of_it, last_of_it = on(talk())  #638 (line in Coconut source)
    assert (first, second, total, end) == ("one", "10", 2, DiedNormal())  #639 (line in Coconut source)
    assert last == (CleanShutdown(2), ExitShutdown())  #640 (line in Coconut source)
    assert (isinstance)(end_of_it, DiedException)  #641 (line in Coconut source)
    assert last_of_it[0] == LastKnown(0)  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_exit_handlers)  #605 (line in Coconut source)


def test_shutdown_after_a_crash(on, kind: str) -> None:  #645 (line in Coconut source)
    @do  #646 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #647 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #647 (line in Coconut source)
        us = await getSelfPid  #648 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 3, begin, counting._replace(  #649 (line in Coconut source)
            shutdownHandler=lambda last, reason: send(  #650 (line in Coconut source)
                us, (exitState(last), isCleanShutdown(last))))))  #651 (line in Coconut source)
        await safeCall(int, pid, Crash())  #654 (line in Coconut source)
        _coconut_type_expr_4 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, bool])  #655 (line in Coconut source)
        crashed = await expect(_coconut.Annotated['(_coconut.tuple[int, bool])', _coconut_type_expr_4])  #655 (line in Coconut source)
        other = await spawnLocal(serves(kind, 3, begin, counting._replace(  #656 (line in Coconut source)
            shutdownHandler=lambda last, reason: send(us, reason))))  #657 (line in Coconut source)
        await cast(other, Add(1))  #659 (line in Coconut source)
        await shutdown(other)  #660 (line in Coconut source)
        return pure((crashed, await expect(ExitNormal)))  #661 (line in Coconut source)


    assert on(talk()) == ((3, False), ExitNormal())  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shutdown_after_a_crash)  #645 (line in Coconut source)


def test_timeouts(on, kind: str) -> None:  #666 (line in Coconut source)
    @_coconut_tco  #667 (line in Coconut source)
    def later(us: ProcessId) -> ProcessDefinition[int]:  #667 (line in Coconut source)
        return _coconut_tail_call_of(ProcessDefinition)(  #667 (line in Coconut source)
            apiHandlers=[  #668 (line in Coconut source)
                handleCast(int, lambda s, n: timeoutAfter(Delay(milliSeconds(n)), s)),  #669 (line in Coconut source)
                handleCall(Total, reads_state)],  #670 (line in Coconut source)
            timeoutHandler=lambda s, delay: send(us, delay).__bind__(  #672 (line in Coconut source)
                lambda _: timeoutAfter(Infinity(), s + 1)))  #673 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(later, None, lambda: {"ProcessId": lambda: ProcessId, "ProcessDefinition": lambda: ProcessDefinition, "int": lambda: int})  #667 (line in Coconut source)


    @do  #677 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #678 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #678 (line in Coconut source)
        us = await getSelfPid  #679 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 0, begin, later(us)))  #680 (line in Coconut source)
        await cast(pid, 20)  #681 (line in Coconut source)
        delay = await expect(Delay)  #682 (line in Coconut source)
        none = await expectTimeout(50000, Delay)  #683 (line in Coconut source)
        return pure((delay, none, await call(int, pid, Total())))  #684 (line in Coconut source)


    assert on(talk()) == (Delay(milliSeconds(20)), nothing, 1)  #686 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeouts)  #666 (line in Coconut source)


def test_hibernation(on, kind: str) -> None:  #689 (line in Coconut source)
    sleeps: ProcessDefinition[int] = ProcessDefinition(apiHandlers=[  #690 (line in Coconut source)
        handleCast(int, lambda s, n: hibernate(milliSeconds(n), s + 1)),  #691 (line in Coconut source)
        handleCall(Total, reads_state)])  #692 (line in Coconut source)

    @do  #695 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #696 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #696 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 0, begin, sleeps))  #697 (line in Coconut source)
        await cast(pid, 300)  #698 (line in Coconut source)
        early = await callTimeout(int, pid, Total(), milliSeconds(50))  #699 (line in Coconut source)
        late = await flushPendingCalls(int, seconds(10), pure)  #700 (line in Coconut source)
        return pure((early, late))  #701 (line in Coconut source)


    assert on(talk()) == (nothing, Just(1))  #703 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hibernation)  #689 (line in Coconut source)


def test_things_from_stm(on, kind: str) -> None:  #706 (line in Coconut source)
    @do  #707 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #708 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #708 (line in Coconut source)
        asked: TQueue[str] = await liftIO(newTQueueIO)  #709 (line in Coconut source)
        answers: TQueue[str] = await liftIO(newTQueueIO)  #710 (line in Coconut source)
        definition: ProcessDefinition[Unit] = ProcessDefinition(  #711 (line in Coconut source)
            apiHandlers=[action(Quit, lambda _: stop_(ExitNormal())),],  #712 (line in Coconut source)
            externHandlers=[handleCallExternal(  #713 (line in Coconut source)
                readTQueue(asked), _coconut_partial(writeTQueue, answers), lambda s, x: reply(x + "!", s)),])  #714 (line in Coconut source)
        pid = await spawnLocal(serves(kind, (), statelessInit(Infinity()), definition))  #717 (line in Coconut source)
        asks = _coconut_partial(callSTM, pid, _coconut_partial(writeTQueue, asked), readTQueue(answers))  #718 (line in Coconut source)
        first = await asks("a")  #719 (line in Coconut source)
        second = await asks("b")  #720 (line in Coconut source)
        await end_of(pid, cast(pid, Quit()))  #721 (line in Coconut source)
        return pure((first, second, await asks("c")))  #722 (line in Coconut source)


    first, second, third = on(talk())  #724 (line in Coconut source)
    assert (first, second) == (Right("a!"), Right("b!"))  #725 (line in Coconut source)
    assert "DiedUnknownId" in third.x.reason, TYPE_CHECKING or _coconut_assert_msg('"DiedUnknownId" in third.x.reason', 'third.x.reason', third.x.reason)  #726 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_things_from_stm)  #706 (line in Coconut source)


def test_a_control_channel(on) -> None:  #729 (line in Coconut source)
    @_coconut_tco  #730 (line in Coconut source)
    def define(channel: ControlChannel[int]) -> Process[ProcessDefinition[int]]:  #730 (line in Coconut source)
        return _coconut_tail_call_of(getSelfPid.__bind__)(lambda _: pure(ProcessDefinition(  #731 (line in Coconut source)
            apiHandlers=[  #732 (line in Coconut source)
                handleCall(Total, reads_state),  #733 (line in Coconut source)
                handleCall(Quit, lambda s, _: reply(channelControlPort(channel), s))],  #734 (line in Coconut source)
            externHandlers=[handleControlChan(channel, lambda s, n: continue_(s + n)),])))  #736 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(define, None, lambda: {"ControlChannel": lambda: ControlChannel, "int": lambda: int, "Process": lambda: Process, "ProcessDefinition": lambda: ProcessDefinition})  #730 (line in Coconut source)


    @do  #739 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #740 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #740 (line in Coconut source)
        pid = await spawnLocal(chanServe(int, 1, begin, define))  #741 (line in Coconut source)
        port = await call(ControlPort, pid, Quit())  #742 (line in Coconut source)
        await sendControlMessage(port, 5)  #743 (line in Coconut source)
        await sleep(milliSeconds(50))  #744 (line in Coconut source)
        return call(int, pid, Total())  #745 (line in Coconut source)


    assert on(talk()) == 6  #747 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_control_channel)  #729 (line in Coconut source)


def test_becoming_another_server(on, kind: str) -> None:  #750 (line in Coconut source)
    second: ProcessDefinition[int] = ProcessDefinition(  #751 (line in Coconut source)
        apiHandlers=[handleCall_(int, lambda n: pure(n * 5)),], unhandledMessagePolicy=Drop())  #752 (line in Coconut source)
    first: ProcessDefinition[int] = ProcessDefinition(  #754 (line in Coconut source)
        apiHandlers=[handleCall_(str, lambda s: pure(s)),],  #755 (line in Coconut source)
        infoHandlers=[handleInfo(Unit, lambda s, _: become(second, s)),])  #756 (line in Coconut source)

    @do  #759 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #760 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #760 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 0, begin, first))  #761 (line in Coconut source)
        before = await call(str, pid, "hello")  #762 (line in Coconut source)
        await send(pid, ())  #763 (line in Coconut source)
        dropped = await callTimeout(str, pid, "there?", milliSeconds(100))  #764 (line in Coconut source)
        return pure((before, dropped, await call(int, pid, 20)))  #765 (line in Coconut source)


    assert on(talk()) == ("hello", nothing, 100)  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_becoming_another_server)  #750 (line in Coconut source)


def test_doing_something_later(on, kind: str) -> None:  #770 (line in Coconut source)
    definition: ProcessDefinition[int] = ProcessDefinition(  #771 (line in Coconut source)
        apiHandlers=[  #772 (line in Coconut source)
            handleCast(int, lambda s, n: evalAfter(milliSeconds(n), "later", s + 1)),  #773 (line in Coconut source)
            handleCall(Total, reads_state)],  #774 (line in Coconut source)
        infoHandlers=[handleInfo(str, lambda s, _: continue_(s + 10)),])  #776 (line in Coconut source)

    @do  #779 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #780 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #780 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 0, begin, definition))  #781 (line in Coconut source)
        await cast(pid, 100)  #782 (line in Coconut source)
        early = await call(int, pid, Total())  #783 (line in Coconut source)
        await sleep(milliSeconds(300))  #784 (line in Coconut source)
        return pure((early, await call(int, pid, Total())))  #785 (line in Coconut source)


    assert on(talk()) == (1, 11)  #787 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_doing_something_later)  #770 (line in Coconut source)


def test_priorities(on) -> None:  #790 (line in Coconut source)
    @do  #791 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Unit": lambda: not TYPE_CHECKING and Unit, "Process": lambda: not TYPE_CHECKING and Process, "InitResult": lambda: not TYPE_CHECKING and InitResult, "T": lambda: not TYPE_CHECKING and T})  #792 (line in Coconut source)
    async def waits(_: Unit) -> Process[InitResult[T.Any]]:  #792 (line in Coconut source)
        await expect(Unit)  #793 (line in Coconut source)
        return pure(InitOk((), Infinity()))  #794 (line in Coconut source)


    adds = lambda s, x: continue_((*s, x))  #796 (line in Coconut source)
    definition = PrioritisedProcessDefinition(  #797 (line in Coconut source)
        ProcessDefinition(  #798 (line in Coconut source)
            apiHandlers=[  #799 (line in Coconut source)
                handleCall(Total, lambda s, _: reply([*s,], s)),  #800 (line in Coconut source)
                handleCall(str, lambda s, x: reply(None, (*s, x))),  #801 (line in Coconut source)
                handleCast(str, adds)],  #802 (line in Coconut source)
            infoHandlers=[handleInfo(Add, adds), handleInfo(int, adds)]),  #804 (line in Coconut source)
        priorities=[  #806 (line in Coconut source)
            prioritiseInfo_(Add, lambda _: setPriority(10)),  #807 (line in Coconut source)
            prioritiseCast_(str, lambda _: setPriority(2)),  #808 (line in Coconut source)
            prioritiseCall_(str, _coconut_base_compose(len, (setPriority, 0, False)))])  #809 (line in Coconut source)

    @do  #813 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #814 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #814 (line in Coconut source)
        pid = await spawnLocal(pserve((), waits, definition))  #815 (line in Coconut source)
        # (everything's there before the server starts)
        await cast(pid, "cast")  #817 (line in Coconut source)
        await callAsync(type(None), pid, "123")  #818 (line in Coconut source)
        await callAsync(type(None), pid, "1234567890123")  #819 (line in Coconut source)
        await send(pid, 5)  #820 (line in Coconut source)
        await send(pid, Add(1))  #821 (line in Coconut source)
        await send(pid, Add(2))  #822 (line in Coconut source)
        await sleep(milliSeconds(100))  #823 (line in Coconut source)
        await send(pid, ())  #824 (line in Coconut source)
        await sleep(milliSeconds(50))  #825 (line in Coconut source)
        return call(T.List[T.Any], pid, Total())  #826 (line in Coconut source)


    assert on(talk()) == ["1234567890123", Add(1), Add(2), "123", "cast", 5]  #828 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_priorities)  #790 (line in Coconut source)


def test_filters(on) -> None:  #831 (line in Coconut source)
    definition = PrioritisedProcessDefinition(  #832 (line in Coconut source)
        ProcessDefinition(  #833 (line in Coconut source)
            apiHandlers=[handleCall_(str, pure), handleCall(Total, reads_state)],  #834 (line in Coconut source)
            unhandledMessagePolicy=Drop()),  #835 (line in Coconut source)
        filters=[  #837 (line in Coconut source)
            store((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))),  #838 (line in Coconut source)
            ensure((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))),  #839 (line in Coconut source)
            api_(str, lambda s: pure("checked-" in s), rejectApi("unchecked")),  #840 (line in Coconut source)
            info(float, lambda _, x: pure(x > 0), rejectMessage("negative")),  #841 (line in Coconut source)
            refuse(int, (_coconut_complex_partial(_coconut.operator.gt, {1: 10}, 2, ())))])  #842 (line in Coconut source)

    @do  #846 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #847 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #847 (line in Coconut source)
        us = await getSelfPid  #848 (line in Coconut source)
        pid = await spawnLocal(pserve(0, begin, definition._replace(  #849 (line in Coconut source)
            processDef=definition.processDef._replace(  #850 (line in Coconut source)
                unhandledMessagePolicy=DeadLetter(us)))))  #851 (line in Coconut source)
        one = await call(int, pid, Total())  #854 (line in Coconut source)
        bad = await safeCall(str, pid, "bad-input")  #855 (line in Coconut source)
        good = await safeCall(str, pid, "checked-input")  #856 (line in Coconut source)
        await send(pid, 25)  #857 (line in Coconut source)
        back = await expect(int)  #858 (line in Coconut source)
        await send(pid, -1.5)  #859 (line in Coconut source)
        also_back = await expect(float)  #860 (line in Coconut source)
        return pure((one, bad, good, back, also_back, await call(int, pid, Total())))  #861 (line in Coconut source)


    assert on(talk()) == (  #863 (line in Coconut source)
        1, Left(ExitOther("unchecked")), Right("checked-input"), 25, -1.5, 6)  #864 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filters)  #831 (line in Coconut source)


def test_a_filter_that_stops_the_server(on) -> None:  #868 (line in Coconut source)
    definition = PrioritisedProcessDefinition(counting, filters=[ensure((_coconut_complex_partial(_coconut.operator.lt, {1: 10}, 2, ()))),])  #869 (line in Coconut source)

    @do  #871 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #872 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #872 (line in Coconut source)
        pid = await spawnLocal(pserve(0, begin, definition))  #873 (line in Coconut source)
        await cast(pid, Add(20))  #874 (line in Coconut source)
        return safeCall(int, pid, Total())  #875 (line in Coconut source)


    assert "FilterFailed" in on(talk()).x.reason  #877 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_filter_that_stops_the_server)  #868 (line in Coconut source)


def test_messages_that_are_safe(on) -> None:  #880 (line in Coconut source)
    """A handler that's interrupted by an exit gets its message again."""  #881 (line in Coconut source)

    @do  #883 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #884 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #884 (line in Coconut source)
        out, heard = await newChan(str)  #885 (line in Coconut source)
        begins, begun = await newChan(str)  #886 (line in Coconut source)

        @_coconut_tco  #888 (line in Coconut source)
        def waits(text: str, result: T.Any) -> Process[T.Any]:  #888 (line in Coconut source)
            return _coconut_tail_call_of(sendChan(begins, text)  #889 (line in Coconut source)
                .__bind__(lambda _: expect(Unit))  #890 (line in Coconut source)
                .__bind__(lambda _: sendChan(out, text))  #891 (line in Coconut source)
                .__bind__)(lambda _: result)  #892 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(waits, None, lambda: {"str": lambda: str, "T": lambda: T, "Process": lambda: Process})  #888 (line in Coconut source)


        definition = PrioritisedProcessDefinition(  #895 (line in Coconut source)
            ProcessDefinition(  #896 (line in Coconut source)
                apiHandlers=[handleCall(str, lambda s, x: waits(x, reply(x, s))),],  #897 (line in Coconut source)
                infoHandlers=[handleInfo(str, lambda s, x: waits(x, continue_(s))),],  #898 (line in Coconut source)
                exitHandlers=[handleExit(int, lambda _, s, _n: continue_(s)),]),  #899 (line in Coconut source)
            filters=[safe(str, lambda _, _x: True), apiSafe(str, lambda _, _x: True)])  #901 (line in Coconut source)
        pid = await spawnLocal(pserve(0, begin, definition))  #903 (line in Coconut source)
        await send(pid, "hello")  #904 (line in Coconut source)
        began = [await receiveChan(begun),]  #905 (line in Coconut source)
        await exit(pid, 1)  #906 (line in Coconut source)
        await send(pid, "again")  #907 (line in Coconut source)
        began_again = await receiveChan(begun)  #908 (line in Coconut source)
        await send(pid, ())  #909 (line in Coconut source)
        first = await receiveChan(heard)  #910 (line in Coconut source)
        began_next = await receiveChan(begun)  #911 (line in Coconut source)
        await send(pid, ())  #912 (line in Coconut source)
        second = await receiveChan(heard)  #913 (line in Coconut source)
        work = await callAsync(str, pid, "reply")  #914 (line in Coconut source)
        await receiveChan(begun)  #915 (line in Coconut source)
        await exit(pid, 2)  #916 (line in Coconut source)
        await receiveChan(begun)  #917 (line in Coconut source)
        await send(pid, ())  #918 (line in Coconut source)
        third = await receiveChan(heard)  #919 (line in Coconut source)
        return pure((  #920 (line in Coconut source)
            [*began, began_again, began_next], [first, second, third], await wait(work)))  #921 (line in Coconut source)


    assert on(talk()) == (  #924 (line in Coconut source)
        ["hello", "hello", "again"], ["hello", "again", "reply"], AsyncDone("reply"))  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_messages_that_are_safe)  #880 (line in Coconut source)


def test_servers_that_look_at_themselves(on) -> None:  #929 (line in Coconut source)
    @do  #930 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"SendPort": lambda: not TYPE_CHECKING and SendPort, "T": lambda: not TYPE_CHECKING and T, "GenProcess": lambda: not TYPE_CHECKING and GenProcess, "int": lambda: not TYPE_CHECKING and int, "ProcessAction": lambda: not TYPE_CHECKING and ProcessAction})  #931 (line in Coconut source)
    async def looks(port: SendPort[T.Any]) -> GenProcess[int, ProcessAction[int]]:  #931 (line in Coconut source)
        waiting = await processQueue  #932 (line in Coconut source)
        first = await dequeue  #933 (line in Coconut source)
        now: int = await processState  #934 (line in Coconut source)
        await setProcessState(now + 1)  #935 (line in Coconut source)
        await lift_(sendChan(port, (len(waiting), (isinstance)(first, Just), now)))  #936 (line in Coconut source)
        return pure(ProcessContinue(now + 1))  #937 (line in Coconut source)


    definition: ProcessDefinition[int] = ProcessDefinition(  #939 (line in Coconut source)
        apiHandlers=[handleCast(SendPort, lambda _, port: eval(looks(port))),],  #940 (line in Coconut source)
        infoHandlers=[handleRaw(lambda _, msg: act(enqueue(msg))),])  #941 (line in Coconut source)

    @do  #944 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #945 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #945 (line in Coconut source)
        pid = await spawnLocal(pserve(0, begin, prioritised(definition, [])))  #946 (line in Coconut source)
        # (this goes round and round, until it's taken out)
        await send(pid, "fooboo")  #948 (line in Coconut source)
        _coconut_type_expr_5 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, bool, int])  #949 (line in Coconut source)
        out, heard = await newChan(_coconut.Annotated['(_coconut.tuple[int, bool, int])', _coconut_type_expr_5])  #949 (line in Coconut source)
        await cast(pid, out)  #950 (line in Coconut source)
        first = await receiveChan(heard)  #951 (line in Coconut source)
        await cast(pid, out)  #952 (line in Coconut source)
        return pure((first, await receiveChan(heard)))  #953 (line in Coconut source)


    assert on(talk()) == ((1, True, 0), (0, False, 1))  #955 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_servers_that_look_at_themselves)  #929 (line in Coconut source)


def test_restricted_handlers(on, kind: str) -> None:  #958 (line in Coconut source)
    @do  #959 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "Restricted": lambda: not TYPE_CHECKING and Restricted})  #960 (line in Coconut source)
    async def adds(n: int) -> Restricted.RestrictedProcess[int, Restricted.Result[int]]:  #960 (line in Coconut source)
        total: int = await Restricted.getState  #961 (line in Coconut source)
        await Restricted.putState(total + n)  #962 (line in Coconut source)
        return (  #963 (line in Coconut source)
            Restricted.haltNoReply(ExitOther("too many")) if total + n > 10  #964 (line in Coconut source)
            else Restricted.reply(total + n))  #965 (line in Coconut source)


    definition: ProcessDefinition[int] = ProcessDefinition(  #968 (line in Coconut source)
        apiHandlers=[  #969 (line in Coconut source)
            Restricted.handleCallIf(int, input((_coconut_complex_partial(_coconut.operator.gt, {1: 0}, 2, ()))), adds),  #970 (line in Coconut source)
            Restricted.handleCast(str, lambda text: Restricted.modifyState(  #971 (line in Coconut source)
                (_coconut_complex_partial(_coconut.operator.add, {1: len(text)}, 2, ()))  #972 (line in Coconut source)
            ).__bind__(lambda _: Restricted.continue_))],  #973 (line in Coconut source)
        exitHandlers=[Restricted.handleExit(  #975 (line in Coconut source)
            str, lambda _: Restricted.putState(0).__bind__(lambda _: Restricted.continue_)),])  #976 (line in Coconut source)

    @do  #980 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #981 (line in Coconut source)
    async def talk() -> Process[T.Any]:  #981 (line in Coconut source)
        pid = await spawnLocal(serves(kind, 0, begin, definition))  #982 (line in Coconut source)
        first = await call(int, pid, 1)  #983 (line in Coconut source)
        await cast(pid, "abc")  #984 (line in Coconut source)
        second = await call(int, pid, 1)  #985 (line in Coconut source)
        await exit(pid, "reset")  #986 (line in Coconut source)
        await sleep(milliSeconds(50))  #987 (line in Coconut source)
        third = await call(int, pid, 7)  #988 (line in Coconut source)
        return pure((first, second, third, await safeCall(int, pid, 7)))  #989 (line in Coconut source)


    first, second, third, last = on(talk())  #991 (line in Coconut source)
    assert (first, second, third) == (1, 5, 7)  #992 (line in Coconut source)
    assert "too many" in last.x.reason, TYPE_CHECKING or _coconut_assert_msg('"too many" in last.x.reason', 'last.x.reason', last.x.reason)  #993 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_restricted_handlers)  #958 (line in Coconut source)


def test_a_server_on_another_node(on, nodes) -> None:  #996 (line in Coconut source)
    @do  #997 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"NodeId": lambda: not TYPE_CHECKING and NodeId, "Process": lambda: not TYPE_CHECKING and Process, "T": lambda: not TYPE_CHECKING and T})  #998 (line in Coconut source)
    async def talk(there: NodeId) -> Process[T.Any]:  #998 (line in Coconut source)
        await callRemote(there, mkClosure(start_counter)(3))  #999 (line in Coconut source)
        server = RemoteRegistered("counter", there)  #1000 (line in Coconut source)
        pid: T.Any = await resolve(server)  #1001 (line in Coconut source)
        # (what's sent to a name can come after what's sent to its process)
        await cast(pid.x, Add(4))  #1003 (line in Coconut source)
        total = await call(int, server, Total())  #1004 (line in Coconut source)
        ended = await end_of(pid.x, cast(server, Quit()))  #1005 (line in Coconut source)
        return pure((total, ended, await safeCall(int, server, Total())))  #1006 (line in Coconut source)


    total, ended, last = on(talk(nodes[1].localNodeId))  #1008 (line in Coconut source)
    # (it can have ended before its node is asked to watch it)
    assert total == 7 and ended in (DiedNormal(), DiedUnknownId())  #1010 (line in Coconut source)
    assert (isinstance)(last, Left)  #1011 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_server_on_another_node)  #996 (line in Coconut source)


@remotable  #1014 (line in Coconut source)
@_coconut_tco  #1015 (line in Coconut source)
@_coconut_lazy_annotated  #1015 (line in Coconut source)
def start_counter(n: int) -> Process[Unit]:  #1015 (line in Coconut source)
    return _coconut_tail_call_of(spawnLocal(serve(n, begin, counting)).__bind__)(_coconut_partial(register, "counter"))  #1016 (line in Coconut source)
