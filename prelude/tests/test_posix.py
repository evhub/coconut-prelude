#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf2127c51

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_posix.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of System.Posix, many of which are the unix package's own.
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



import ctypes  #5 (line in Coconut source)
import mmap  #6 (line in Coconut source)
import os  #7 (line in Coconut source)
import sys  #8 (line in Coconut source)
if TYPE_CHECKING:  #9 (line in Coconut source)
    import typing as T  #9 (line in Coconut source)
else:  #9 (line in Coconut source)
    try:  #9 (line in Coconut source)
        T = _coconut.typing  #9 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #9 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude import IO  #13 (line in Coconut source)
from prelude import Just  #13 (line in Coconut source)
from prelude import Left  #13 (line in Coconut source)
from prelude import Maybe  #13 (line in Coconut source)
from prelude import nothing  #13 (line in Coconut source)
from prelude import unIO  #13 (line in Coconut source)
from prelude.base.classes import bind  #14 (line in Coconut source)
from prelude.base.classes import seqM  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.base.show import show  #16 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #17 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #18 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #18 (line in Coconut source)
from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #19 (line in Coconut source)
from prelude.Control.Exception import try_  #19 (line in Coconut source)
from prelude.Control.Monad import replicateM  #20 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #21 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #21 (line in Coconut source)
from prelude.System.Exit import exitWith  #21 (line in Coconut source)
from prelude.System.IO import AbsoluteSeek  #22 (line in Coconut source)
from prelude.System.IO import RelativeSeek  #22 (line in Coconut source)
from prelude.System.IO import hClose  #22 (line in Coconut source)
from prelude.System.IO import hGetContents  #22 (line in Coconut source)
from prelude.System.IO import hPutStr  #22 (line in Coconut source)
from prelude.System.IO.Error import ioeGetLocation  #23 (line in Coconut source)
from prelude.System.IO.Error import isDoesNotExistError  #23 (line in Coconut source)
from prelude.System.IO.Error import isEOFError  #23 (line in Coconut source)
from prelude.System.IO.Error import isIllegalOperation  #23 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.Posix")  # NOQA (all of it is tested)  #29 (line in Coconut source)
from prelude.System.Posix import *  # NOQA (all of it is tested)  #29 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #29 (line in Coconut source)
from prelude.System.Posix.Directory.Fd import unsafeOpenDirStreamFd  #30 (line in Coconut source)
import prelude.System.Posix.Directory.ByteString as DB  #31 (line in Coconut source)
import prelude.System.Posix.DynamicLinker.Module as Module  #32 (line in Coconut source)
import prelude.System.Posix.Env.ByteString as EB  #33 (line in Coconut source)
import prelude.System.Posix.IO.ByteString as BS  #34 (line in Coconut source)
import prelude.System.Posix.Temp.ByteString as TB  #35 (line in Coconut source)
from prelude.System.Posix.Signals.Exts import windowChange  #36 (line in Coconut source)
from prelude.System.Timeout import timeout  #37 (line in Coconut source)
from prelude.Text.Read import read  #38 (line in Coconut source)
from prelude.tests.helpers import raised  #39 (line in Coconut source)

pytestmark = pytest.mark.skipif(os.name == "nt", reason="Windows isn't a POSIX system")  #41 (line in Coconut source)

linux = pytest.mark.skipif(  #43 (line in Coconut source)
    not sys.platform.startswith("linux"), reason="only Linux has it")  #44 (line in Coconut source)


def child(action: IO) -> ProcessStatus:  #48 (line in Coconut source)
    """How a process that runs the action ends."""  #49 (line in Coconut source)
    status: Maybe[ProcessStatus] = unIO(  #50 (line in Coconut source)
        (bind)(forkProcess(action), (lambda pid: getProcessStatus(True, False, pid))))  #51 (line in Coconut source)
    return status.x  # type: ignore  #53 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(child)  #48 (line in Coconut source)


@pytest.fixture  #56 (line in Coconut source)
def environment():  #57 (line in Coconut source)
    before = unIO(getEnvironment)  #58 (line in Coconut source)
    yield before  #59 (line in Coconut source)
    unIO(setEnvironment(before))  #60 (line in Coconut source)


# Processes:



def test_how_processes_end():  #66 (line in Coconut source)
    assert child(IO.__pure__(())) == Exited(ExitSuccess())  #67 (line in Coconut source)
    assert child(exitImmediately(ExitFailure(42))) == Exited(ExitFailure(42))  #68 (line in Coconut source)
    assert child(exitWith(ExitFailure(3))) == Exited(ExitFailure(3))  #69 (line in Coconut source)
    assert child(IO(lambda: 1 // 0)) == Exited(ExitFailure(1))  #70 (line in Coconut source)



def test_signals_that_end_processes():  #73 (line in Coconut source)
    killed = child(  #74 (line in Coconut source)
        (seqM)(installHandler(sigTERM, Default(), nothing), raiseSignal(sigTERM)))  #75 (line in Coconut source)
    assert killed == Terminated(softwareTermination, False)  #77 (line in Coconut source)
    assert show(killed) == "Terminated 15 False"  #78 (line in Coconut source)



def test_process_status_without_waiting():  #81 (line in Coconut source)
    @do  #82 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #83 (line in Coconut source)
    async def run() -> T.Any:  #83 (line in Coconut source)
        pid = await forkProcess(threadDelay(10000000))  #84 (line in Coconut source)
        running = await getProcessStatus(False, False, pid)  #85 (line in Coconut source)
        await signalProcess(sigKILL, pid)  #86 (line in Coconut source)
        ended = await getProcessStatus(True, False, pid)  #87 (line in Coconut source)
        return IO.__pure__((running, ended))  #88 (line in Coconut source)


    assert unIO(run()) == (nothing, Just(Terminated(sigKILL, False)))  #90 (line in Coconut source)



def test_waiting_can_be_interrupted():  #93 (line in Coconut source)
    @do  #94 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #95 (line in Coconut source)
    async def run() -> T.Any:  #95 (line in Coconut source)
        pid = await forkProcess(threadDelay(10000000))  #96 (line in Coconut source)
        result = await timeout(50000, getProcessStatus(True, False, pid))  #97 (line in Coconut source)
        await signalProcess(sigKILL, pid)  #98 (line in Coconut source)
        await getProcessStatus(True, False, pid)  #99 (line in Coconut source)
        return IO.__pure__(result)  #100 (line in Coconut source)


    assert unIO(run()) == nothing  #102 (line in Coconut source)



@_coconut_tco  #105 (line in Coconut source)
def output_of(action: IO) -> str:  #105 (line in Coconut source)
    """What a process that runs the action writes."""  #106 (line in Coconut source)

    @do  #108 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #109 (line in Coconut source)
    async def run() -> T.Any:  #109 (line in Coconut source)
        out, into = await createPipe  #110 (line in Coconut source)
        pid = await forkProcess((seqM)(dupTo(into, stdOutput), action))  #111 (line in Coconut source)
        await closeFd(into)  #112 (line in Coconut source)
        handle = await fdToHandle(out)  #113 (line in Coconut source)
        text = await hGetContents(handle)  #114 (line in Coconut source)
        written = str(text)  #115 (line in Coconut source)
        await hClose(handle)  #116 (line in Coconut source)
        await getProcessStatus(True, False, pid)  #117 (line in Coconut source)
        return IO.__pure__(written)  #118 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(run())  #120 (line in Coconut source)


# (in a process of its own, since what's waited for could otherwise be something
# that another test started)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(output_of)  #105 (line in Coconut source)


def test_any_process():  #125 (line in Coconut source)
    @do  #126 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #127 (line in Coconut source)
    async def run() -> T.Any:  #127 (line in Coconut source)
        childless: T.Any = await try_(  #128 (line in Coconut source)
            getAnyProcessStatus(True, False), ChildProcessError)  #129 (line in Coconut source)
        pid = await forkProcess(raiseSignal(softwareStop))  #131 (line in Coconut source)
        stopped = await getAnyProcessStatus(True, True)  #132 (line in Coconut source)
        await signalProcess(killProcess, pid)  #133 (line in Coconut source)
        ended = await getAnyProcessStatus(True, True)  #134 (line in Coconut source)
        results = [  #135 (line in Coconut source)
            str(ioeGetLocation(childless.x)),  #136 (line in Coconut source)
            str(stopped == Just((pid, Stopped(softwareStop)))),  #137 (line in Coconut source)
            str(ended == Just((pid, Terminated(killProcess, False))))]  #138 (line in Coconut source)
        return fdWrite(stdOutput, " ".join(results))  #140 (line in Coconut source)


    assert output_of(run()) == "getAnyProcessStatus True True"  #142 (line in Coconut source)



def test_execute_file():  #145 (line in Coconut source)
    assert (  #146 (line in Coconut source)
        output_of(executeFile("echo", True, ["arg1", "ar   g2"], nothing))  #147 (line in Coconut source)
        == "arg1 ar   g2\n")  #148 (line in Coconut source)
    found = output_of(  #150 (line in Coconut source)
        executeFile("printenv", True, [], Just([("ONE", "1"), ("TWO", "2")])))  #151 (line in Coconut source)
    assert sorted(found.splitlines()) == ["ONE=1", "TWO=2"]  #153 (line in Coconut source)



def test_execute_file_that_is_not_there():  #156 (line in Coconut source)
    error = raised(lambda: unIO(executeFile("/no/such/program", False, [], nothing)))  #157 (line in Coconut source)
    assert (isinstance)(error, OSError) and isDoesNotExistError(error)  #158 (line in Coconut source)



def test_a_child_that_copies_its_input():  #161 (line in Coconut source)
    """T1185: handles on pipes, in another process."""  #162 (line in Coconut source)

    @do  #164 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "T": lambda: not TYPE_CHECKING and T})  #165 (line in Coconut source)
    async def copy(stdinr: int, stdinw: int, stdoutr: int, stdoutw: int) -> T.Any:  #165 (line in Coconut source)
        hw = await fdToHandle(stdoutw)  #166 (line in Coconut source)
        hr = await fdToHandle(stdinr)  #167 (line in Coconut source)
        await closeFd(stdinw)  #168 (line in Coconut source)
        await closeFd(stdoutr)  #169 (line in Coconut source)
        text = await hGetContents(hr)  #170 (line in Coconut source)
        await hPutStr(hw, str(text))  #171 (line in Coconut source)
        await hClose(hr)  #172 (line in Coconut source)
        await hClose(hw)  #173 (line in Coconut source)
        await exitImmediately(ExitSuccess())  #174 (line in Coconut source)


    @do  #176 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #177 (line in Coconut source)
    async def run() -> T.Any:  #177 (line in Coconut source)
        stdinr, stdinw = await createPipe  #178 (line in Coconut source)
        stdoutr, stdoutw = await createPipe  #179 (line in Coconut source)
        pid = await forkProcess(copy(stdinr, stdinw, stdoutr, stdoutw))  #180 (line in Coconut source)
        await closeFd(stdoutw)  #181 (line in Coconut source)
        await closeFd(stdinr)  #182 (line in Coconut source)
        await fdWrite(stdinw, "hello, child")  #183 (line in Coconut source)
        await closeFd(stdinw)  #184 (line in Coconut source)
        found, size = await fdRead(stdoutr, 100)  #185 (line in Coconut source)
        await closeFd(stdoutr)  #186 (line in Coconut source)
        status = await getProcessStatus(True, False, pid)  #187 (line in Coconut source)
        return IO.__pure__((found, size, status))  #188 (line in Coconut source)


    assert unIO(run()) == ("hello, child", 12, Just(Exited(ExitSuccess())))  #190 (line in Coconut source)



def test_process_groups():  #193 (line in Coconut source)
    @do  #194 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #195 (line in Coconut source)
    async def run() -> T.Any:  #195 (line in Coconut source)
        pid = await getProcessID  #196 (line in Coconut source)
        before = await getProcessGroupIDOf(await getParentProcessID)  #197 (line in Coconut source)
        await createProcessGroupFor(pid)  #198 (line in Coconut source)
        own = await getProcessGroupID  #199 (line in Coconut source)
        await setProcessGroupIDOf(pid, before)  #200 (line in Coconut source)
        after = await getProcessGroupID  #201 (line in Coconut source)
        session = await createSession  #202 (line in Coconut source)
        await exitImmediately(  #203 (line in Coconut source)
            ExitSuccess()  #204 (line in Coconut source)
            if (own, after, session) == (pid, before, pid)  #205 (line in Coconut source)
            else ExitFailure(1))  #206 (line in Coconut source)


    assert child(run()) == Exited(ExitSuccess())  #209 (line in Coconut source)
    assert unIO(getProcessGroupID) == unIO((bind)(getProcessID, getProcessGroupIDOf))  #210 (line in Coconut source)



def test_times_and_priorities():  #213 (line in Coconut source)
    times = unIO(getProcessTimes)  #214 (line in Coconut source)
    assert times.elapsedTime > 0 and times.userTime > 0  #215 (line in Coconut source)
    assert show(times).startswith("ProcessTimes {elapsedTime = ")  #216 (line in Coconut source)
    assert clocksPerSec == 1000000, TYPE_CHECKING or _coconut_assert_msg('clocksPerSec == 1000000', 'clocksPerSec', clocksPerSec)  #217 (line in Coconut source)
    before = unIO(getProcessPriority(0))  #218 (line in Coconut source)
    lowered = (bind)((seqM)(nice(2), getProcessPriority(0)),  #219 (line in Coconut source)
        (lambda now: exitWith(ExitFailure(now - before))))  #220 (line in Coconut source)
    assert child(lowered) == Exited(ExitFailure(min(2, 19 - before)))  #222 (line in Coconut source)


# Signals:


ALL_SIGNALS = (  #227 (line in Coconut source)
    internalAbort, realTimeAlarm, busError, processStatusChanged, continueProcess,  #228 (line in Coconut source)
    floatingPointException, lostConnection, illegalInstruction, keyboardSignal,  #229 (line in Coconut source)
    killProcess, openEndedPipe, keyboardTermination, segmentationViolation,  #230 (line in Coconut source)
    softwareStop, softwareTermination, keyboardStop, backgroundRead, backgroundWrite,  #231 (line in Coconut source)
    userDefinedSignal1, userDefinedSignal2, profilingTimerExpired, badSystemCall,  #232 (line in Coconut source)
    breakpointTrap, urgentDataAvailable, virtualTimerExpired, cpuTimeLimitExceeded,  #233 (line in Coconut source)
    fileSizeLimitExceeded)  #234 (line in Coconut source)


def test_signal_sets():  #238 (line in Coconut source)
    full = reduce(flip(addSignal), ALL_SIGNALS, emptySignalSet)  #239 (line in Coconut source)
    empty = reduce(flip(deleteSignal), ALL_SIGNALS, fullSignalSet)  #240 (line in Coconut source)
    assert not any((inSignalSet(s, emptySignalSet) for s in ALL_SIGNALS))  #241 (line in Coconut source)
    assert not any((inSignalSet(s, empty) for s in ALL_SIGNALS))  #242 (line in Coconut source)
    assert all([inSignalSet(s, full) for s in ALL_SIGNALS])  #243 (line in Coconut source)
    assert all([inSignalSet(s, fullSignalSet) for s in ALL_SIGNALS])  #244 (line in Coconut source)
    assert reservedSignals == emptySignalSet, TYPE_CHECKING or _coconut_assert_msg('reservedSignals == emptySignalSet', 'reservedSignals', reservedSignals, 'emptySignalSet', emptySignalSet)  #245 (line in Coconut source)
    assert windowChange == 28, TYPE_CHECKING or _coconut_assert_msg('windowChange == 28', 'windowChange', windowChange)  #246 (line in Coconut source)



def test_pending_signals_and_await_signal():  #249 (line in Coconut source)
    """Signals002, with the mask and handler as they were after it."""  #250 (line in Coconut source)

    @do  #252 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #253 (line in Coconut source)
    async def run() -> T.Any:  #253 (line in Coconut source)
        mask = await getSignalMask  #254 (line in Coconut source)
        await blockSignals((addSignal)(userDefinedSignal1, emptySignalSet))  #255 (line in Coconut source)
        await raiseSignal(userDefinedSignal1)  #256 (line in Coconut source)
        pending = await getPendingSignals  #257 (line in Coconut source)
        done = await newEmptyMVar  #258 (line in Coconut source)
        before = await installHandler(  #259 (line in Coconut source)
            userDefinedSignal1, Catch(putMVar(done, "hello")), nothing)  #260 (line in Coconut source)
        await awaitSignal(Just(emptySignalSet))  #262 (line in Coconut source)
        said = await takeMVar(done)  #263 (line in Coconut source)
        await installHandler(userDefinedSignal1, before, nothing)  #264 (line in Coconut source)
        await setSignalMask(mask)  #265 (line in Coconut source)
        return IO.__pure__(((inSignalSet)(userDefinedSignal1, pending), before, said))  #266 (line in Coconut source)


    assert unIO(run()) == (True, Default(), "hello")  #268 (line in Coconut source)



def test_handlers_are_given_back():  #271 (line in Coconut source)
    first = Catch(IO.__pure__(1))  #272 (line in Coconut source)
    assert unIO(installHandler(sigUSR2, first, nothing)) == Default()  #273 (line in Coconut source)
    assert unIO(installHandler(sigUSR2, Ignore(), nothing)) == first  #274 (line in Coconut source)
    unIO(raiseSignal(sigUSR2))  #275 (line in Coconut source)
    assert unIO(installHandler(sigUSR2, Default(), nothing)) == Ignore()  #276 (line in Coconut source)
    interrupt = unIO(installHandler(sigINT, Ignore(), nothing))  #277 (line in Coconut source)
    assert (isinstance)(interrupt, CatchPython)  #278 (line in Coconut source)
    unIO(raiseSignal(sigINT))  #279 (line in Coconut source)
    unIO(installHandler(sigINT, interrupt, nothing))  #280 (line in Coconut source)
    assert (  #281 (line in Coconut source)
        (isinstance)(  #283 (line in Coconut source)
        raised(lambda: unIO((seqM)(raiseSignal(sigINT), threadDelay(1000000)))),  #282 (line in Coconut source)
        KeyboardInterrupt))  #283 (line in Coconut source)



def test_handlers_and_deadlocks():  #287 (line in Coconut source)
    """Nothing waits for signals once the handlers are gone."""  #288 (line in Coconut source)

    @do  #290 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #291 (line in Coconut source)
    async def run() -> T.Any:  #291 (line in Coconut source)
        done = await newEmptyMVar  #292 (line in Coconut source)
        before = await installHandler(sigUSR1, Catch(putMVar(done, ())), nothing)  #293 (line in Coconut source)
        await raiseSignal(sigUSR1)  #294 (line in Coconut source)
        await takeMVar(done)  #295 (line in Coconut source)
        await installHandler(sigUSR1, before, nothing)  #296 (line in Coconut source)
        found = await try_(takeMVar(done), BlockedIndefinitelyOnMVar)  #297 (line in Coconut source)
        return exitWith(ExitFailure(7) if (isinstance)(found, Left) else ExitSuccess())  #298 (line in Coconut source)


    assert child(run()) == Exited(ExitFailure(7))  #300 (line in Coconut source)



def test_catch_once():  #303 (line in Coconut source)
    """The second signal isn't caught, so it ends the process."""  #304 (line in Coconut source)

    @do  #306 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #307 (line in Coconut source)
    async def run() -> T.Any:  #307 (line in Coconut source)
        done = await newEmptyMVar  #308 (line in Coconut source)
        await installHandler(sigUSR1, CatchOnce(putMVar(done, ())), nothing)  #309 (line in Coconut source)
        await raiseSignal(sigUSR1)  #310 (line in Coconut source)
        await takeMVar(done)  #311 (line in Coconut source)
        await raiseSignal(sigUSR1)  #312 (line in Coconut source)
        await threadDelay(5000000)  #313 (line in Coconut source)


    assert child(run()) == Terminated(sigUSR1, False)  #315 (line in Coconut source)



def test_every_signal_is_caught():  #318 (line in Coconut source)
    @do  #319 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #320 (line in Coconut source)
    async def run() -> T.Any:  #320 (line in Coconut source)
        done = await newEmptyMVar  #321 (line in Coconut source)
        before = await installHandler(sigUSR1, Catch(putMVar(done, ())), nothing)  #322 (line in Coconut source)
        await replicateM(50, raiseSignal(sigUSR1))  #323 (line in Coconut source)
        found = await timeout(20000000, replicateM(50, takeMVar(done)))  #324 (line in Coconut source)
        await installHandler(sigUSR1, before, nothing)  #325 (line in Coconut source)
        return IO.__pure__(found.__fmap__(len))  #326 (line in Coconut source)


    assert unIO(run()) == Just(50)  #328 (line in Coconut source)



@linux  #331 (line in Coconut source)
def test_signal_info():  #332 (line in Coconut source)
    @do  #333 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #334 (line in Coconut source)
    async def run() -> T.Any:  #334 (line in Coconut source)
        done = await newEmptyMVar  #335 (line in Coconut source)
        before = await installHandler(  #336 (line in Coconut source)
            processStatusChanged, CatchInfo(lambda info: putMVar(done, info)), nothing)  #337 (line in Coconut source)
        pid = await forkProcess(exitImmediately(ExitFailure(7)))  #339 (line in Coconut source)
        info = await takeMVar(done)  #340 (line in Coconut source)
        await installHandler(processStatusChanged, before, nothing)  #341 (line in Coconut source)
        await getProcessStatus(True, False, pid)  #342 (line in Coconut source)
        return IO.__pure__((pid, info))  #343 (line in Coconut source)


    pid, info = unIO(run())  #345 (line in Coconut source)
    assert info.siginfoSignal == sigCHLD, TYPE_CHECKING or _coconut_assert_msg('info.siginfoSignal == sigCHLD', 'info.siginfoSignal', info.siginfoSignal, 'sigCHLD', sigCHLD)  #346 (line in Coconut source)
    assert info.siginfoSpecific == SigChldInfo(  #347 (line in Coconut source)
        pid, os.getuid(), Exited(ExitFailure(7)))  #348 (line in Coconut source)



@linux  #352 (line in Coconut source)
def test_children_that_stop():  #353 (line in Coconut source)
    """Without the flag, only the end of a child is worth a handler."""  #354 (line in Coconut source)

    @do  #356 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #357 (line in Coconut source)
    async def run() -> T.Any:  #357 (line in Coconut source)
        done = await newEmptyMVar  #358 (line in Coconut source)
        flag = await setStoppedChildFlag(False)  #359 (line in Coconut source)
        before = await installHandler(  #360 (line in Coconut source)
            sigCHLD, Catch(putMVar(done, "changed")), nothing)  #361 (line in Coconut source)
        pid = await forkProcess(raiseSignal(sigSTOP))  #363 (line in Coconut source)
        await getProcessStatus(True, True, pid)  #364 (line in Coconut source)
        stopped = await timeout(50000, takeMVar(done))  #365 (line in Coconut source)
        await signalProcess(sigKILL, pid)  #366 (line in Coconut source)
        ended = await timeout(10000000, takeMVar(done))  #367 (line in Coconut source)
        await installHandler(sigCHLD, before, nothing)  #368 (line in Coconut source)
        await setStoppedChildFlag(flag)  #369 (line in Coconut source)
        await getProcessStatus(True, False, pid)  #370 (line in Coconut source)
        return IO.__pure__((flag, ended))  #371 (line in Coconut source)


    assert unIO(run()) == (True, Just("changed"))  #373 (line in Coconut source)
    assert unIO(queryStoppedChildFlag)  #374 (line in Coconut source)



def test_handlers_go_on_in_a_child():  #377 (line in Coconut source)
    @do  #378 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #379 (line in Coconut source)
    async def run() -> T.Any:  #379 (line in Coconut source)
        done = await newEmptyMVar  #380 (line in Coconut source)
        before = await installHandler(sigUSR1, Catch(putMVar(done, ())), nothing)  #381 (line in Coconut source)
        pid = await forkProcess(  #382 (line in Coconut source)
            (seqM)(  #385 (line in Coconut source)
            (seqM)(  #384 (line in Coconut source)
            raiseSignal(sigUSR1),  #383 (line in Coconut source)
            takeMVar(done)),  #384 (line in Coconut source)
            exitImmediately(ExitFailure(9))))  #385 (line in Coconut source)
        status = await getProcessStatus(True, False, pid)  #387 (line in Coconut source)
        await installHandler(sigUSR1, before, nothing)  #388 (line in Coconut source)
        return IO.__pure__(status)  #389 (line in Coconut source)


    assert unIO(run()) == Just(Exited(ExitFailure(9)))  #391 (line in Coconut source)



def test_alarms():  #394 (line in Coconut source)
    assert unIO(scheduleAlarm(100)) == 0  #395 (line in Coconut source)
    assert 98 <= unIO(scheduleAlarm(0)) <= 100  #396 (line in Coconut source)
    assert child((seqM)(scheduleAlarm(1), threadDelay(20000000))) == Terminated(  #397 (line in Coconut source)
        sigALRM, False)  #398 (line in Coconut source)



def test_signals_that_cannot_be_caught():  #402 (line in Coconut source)
    assert (  #403 (line in Coconut source)
        (isinstance)(  #405 (line in Coconut source)
        raised(lambda: unIO(installHandler(sigKILL, Ignore(), nothing))),  #404 (line in Coconut source)
        OSError))  #405 (line in Coconut source)
    assert (  #407 (line in Coconut source)
        (isinstance)(  #409 (line in Coconut source)
        raised(lambda: unIO(signalProcess(nullSignal, 2**22 + 5))),  #408 (line in Coconut source)
        ProcessLookupError))  #409 (line in Coconut source)


# Files:



def elements(s: FileStatus) -> T.Any:  #416 (line in Coconut source)
    return ((deviceID(s), fileMode(s), linkCount(s), fileOwner(s), fileGroup(s),  #418 (line in Coconut source)
            specialDeviceID(s), fileSize(s), modificationTime(s), modificationTimeHiRes(s),  #419 (line in Coconut source)
            statusChangeTime(s), statusChangeTimeHiRes(s)),  #420 (line in Coconut source)
        kinds(s))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elements)  #416 (line in Coconut source)


def kinds(s: FileStatus) -> T.Any:  #426 (line in Coconut source)
    return (isBlockDevice(s), isCharacterDevice(s), isNamedPipe(s), isRegularFile(s),  #427 (line in Coconut source)
        isDirectory(s), isSymbolicLink(s), isSocket(s))  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(kinds)  #426 (line in Coconut source)


def status_of(path) -> (_coconut.typing.Tuple[FileStatus, FileStatus]):  #432 (line in Coconut source)
    """A file's status, which is also what its descriptor says, and its link's."""  #433 (line in Coconut source)
    found = unIO(getFileStatus(path))  #434 (line in Coconut source)
    fd = unIO(openFd(path, ReadOnly(), defaultFileFlags))  #435 (line in Coconut source)
    assert elements(unIO(getFdStatus(fd))) == elements(found)  #436 (line in Coconut source)
    unIO(closeFd(fd))  #437 (line in Coconut source)
    return (found, unIO(getSymbolicLinkStatus(path)))  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(status_of)  #432 (line in Coconut source)


@pytest.mark.parametrize("encode", [str, os.fsencode])  #441 (line in Coconut source)
def test_file_status(tmp_path, encode):  #442 (line in Coconut source)
    regular, directory, hard, soft, to_directory = [  #443 (line in Coconut source)
        encode(str(tmp_path / name)) for name in ("regular", "dir", "hard", "soft", "to")]  #444 (line in Coconut source)
    unIO((bind)(createFile(regular, ownerReadMode), closeFd))  #446 (line in Coconut source)
    unIO(createDirectory(directory, ownerReadMode))  #447 (line in Coconut source)
    fs, fl = status_of(regular)  #448 (line in Coconut source)
    ds, _ = status_of(directory)  #449 (line in Coconut source)
    assert kinds(fs) == (False, False, False, True, False, False, False) == kinds(fl)  #450 (line in Coconut source)
    assert kinds(ds) == (False, False, False, False, True, False, False)  #451 (line in Coconut source)
    unIO(  #452 (line in Coconut source)
        (seqM)(createSymbolicLink(regular, soft), createSymbolicLink(directory, to_directory)))  #454 (line in Coconut source)
    fs2, ls = status_of(soft)  #456 (line in Coconut source)
    ds2, lds = status_of(to_directory)  #457 (line in Coconut source)
    assert kinds(ls) == (False, False, False, False, False, True, False) == kinds(lds)  #458 (line in Coconut source)
    assert elements(fs2) == elements(fs) and elements(ds2) == elements(ds)  #459 (line in Coconut source)
    assert unIO(readSymbolicLink(soft)) == regular  #460 (line in Coconut source)
    unIO(createLink(regular, hard))  #461 (line in Coconut source)
    assert elements(status_of(hard)[0]) == elements(status_of(regular)[0])  #462 (line in Coconut source)
    assert linkCount(status_of(hard)[0]) == 2  #463 (line in Coconut source)
    unIO((seqM)(rename(hard, soft), removeLink(regular)))  #464 (line in Coconut source)
    assert linkCount(status_of(soft)[0]) == 1  #465 (line in Coconut source)



def test_modes_access_and_size(tmp_path):  #468 (line in Coconut source)
    path = str(tmp_path / "file")  #469 (line in Coconut source)
    unIO((bind)(createFile(path, stdFileMode), closeFd))  #470 (line in Coconut source)
    unIO(setFileMode(path, (unionFileModes)(ownerReadMode, groupReadMode)))  #471 (line in Coconut source)
    status = unIO(getFileStatus(path))  #472 (line in Coconut source)
    assert (intersectFileModes)(fileMode(status), accessModes) == 0o440  #473 (line in Coconut source)
    assert unIO(fileAccess(path, True, False, False))  #474 (line in Coconut source)
    assert not unIO(fileAccess(path, False, False, True))  #475 (line in Coconut source)
    missing = raised(lambda: unIO(fileAccess(path + "x", True, False, False)))  #476 (line in Coconut source)
    assert (isinstance)(missing, FileNotFoundError)  #477 (line in Coconut source)
    assert ioeGetLocation(missing) == "fileAccess"  #478 (line in Coconut source)
    assert unIO(fileExist(".")) and not unIO(fileExist("does not exist"))  #479 (line in Coconut source)
    unIO((seqM)(setFileMode(path, ownerModes), setFileSize(path, 5000)))  #480 (line in Coconut source)
    assert fileSize(unIO(getFileStatus(path))) == 5000  #481 (line in Coconut source)
    assert (isinstance)(fileBlockSize(unIO(getFileStatus(path))), Just)  #482 (line in Coconut source)
    fd = unIO(openFd(path, WriteOnly(), defaultFileFlags))  #483 (line in Coconut source)
    unIO((seqM)(setFdSize(fd, 10), setFdMode(fd, 0o600)))  #484 (line in Coconut source)
    assert (  #485 (line in Coconut source)
        (fileSize(unIO(getFdStatus(fd))), fileMode(unIO(getFdStatus(fd))) & 0o777)  #486 (line in Coconut source)
        == (10, 0o600))  #487 (line in Coconut source)
    unIO(closeFd(fd))  #489 (line in Coconut source)



def test_times(tmp_path):  #492 (line in Coconut source)
    path = str(tmp_path / "file")  #493 (line in Coconut source)
    unIO((bind)(createFile(path, stdFileMode), closeFd))  #494 (line in Coconut source)
    unIO(setFileTimes(path, 1000, 2000))  #495 (line in Coconut source)
    status = unIO(getFileStatus(path))  #496 (line in Coconut source)
    assert (accessTime(status), modificationTime(status)) == (1000, 2000)  #497 (line in Coconut source)
    precise = read("1234.5678s", type(modificationTimeHiRes(status)))  #498 (line in Coconut source)
    unIO(setFileTimesHiRes(path, precise, precise))  #499 (line in Coconut source)
    assert modificationTimeHiRes(unIO(getFileStatus(path))) == precise  #500 (line in Coconut source)
    unIO(touchFile(path))  #501 (line in Coconut source)
    assert abs(modificationTime(unIO(getFileStatus(path))) - unIO(epochTime)) <= 5  #502 (line in Coconut source)



def test_creation_mask_and_pipes(tmp_path):  #505 (line in Coconut source)
    path = str(tmp_path / "fifo")  #506 (line in Coconut source)
    before = unIO(setFileCreationMask(0o077))  #507 (line in Coconut source)
    unIO(createNamedPipe(path, stdFileMode))  #508 (line in Coconut source)
    assert unIO(setFileCreationMask(before)) == 0o077  #509 (line in Coconut source)
    status = unIO(getFileStatus(path))  #510 (line in Coconut source)
    assert isNamedPipe(status) and fileMode(status) & 0o777 == 0o600  #511 (line in Coconut source)
    assert unIO(getPathVar(path, PipeBufferLimit())) >= 512  #512 (line in Coconut source)
    assert unIO(getPathVar("/", FileNameLimit())) >= 255  #513 (line in Coconut source)



@pytest.mark.skipif(not haveStatx, reason="it needs Linux's statx")  #516 (line in Coconut source)
def test_extended_status(tmp_path):  #517 (line in Coconut source)
    path = tmp_path / "file"  #518 (line in Coconut source)
    path.write_bytes(b"x" * 1234)  #519 (line in Coconut source)
    extended = unIO(  #520 (line in Coconut source)
        getExtendedFileStatus(  #521 (line in Coconut source)
            nothing, str(path), defaultStatxFlags, StatxBasicStats | StatxBtime))  #522 (line in Coconut source)
    status = unIO(getFileStatus(str(path)))  #525 (line in Coconut source)
    assert (  #526 (line in Coconut source)
        fileSizeX(extended),  #527 (line in Coconut source)
        fileModeX(extended),  #528 (line in Coconut source)
        fileIDX(extended),  #529 (line in Coconut source)
        linkCountX(extended),  #530 (line in Coconut source)
        fileOwnerX(extended), fileGroupX(extended), deviceIDX(extended),  #531 (line in Coconut source)
        modificationTimeHiResX(extended),  #532 (line in Coconut source)
        statusChangeTimeHiResX(extended),  #533 (line in Coconut source)
        Just(fileBlocksX(extended))  #534 (line in Coconut source)
        ) == (  #535 (line in Coconut source)
        fileSize(status), fileMode(status), fileID(status), linkCount(status),  #536 (line in Coconut source)
        fileOwner(status), fileGroup(status), deviceID(status),  #537 (line in Coconut source)
        modificationTimeHiRes(status), statusChangeTimeHiRes(status), fileBlocks(status))  #538 (line in Coconut source)
    assert isRegularFileX(extended) and not isDirectoryX(extended)  #540 (line in Coconut source)
    missing = raised(  #541 (line in Coconut source)
        lambda: unIO(getExtendedFileStatus(nothing, "/no/such", SymlinkNoFollow, StatxAll)))  #542 (line in Coconut source)
    assert (isinstance)(missing, FileNotFoundError)  #544 (line in Coconut source)



def test_nul_in_a_path():  #547 (line in Coconut source)
    """T13660"""  #548 (line in Coconut source)
    error = raised(  #549 (line in Coconut source)
        lambda: unIO(openFd("/tmp/hello\0world", WriteOnly(), defaultFileFlags)))  #550 (line in Coconut source)
    assert (isinstance)(error, OSError)  #552 (line in Coconut source)
    assert "embedded null" in str(error.__cause__)  #553 (line in Coconut source)


# File descriptors:



def test_open_read_write_seek(tmp_path):  #559 (line in Coconut source)
    path = str(tmp_path / "file")  #560 (line in Coconut source)

    @do  #562 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #563 (line in Coconut source)
    async def run() -> T.Any:  #563 (line in Coconut source)
        made = await openFd(  #564 (line in Coconut source)
            path,  #565 (line in Coconut source)
            ReadWrite(),  #566 (line in Coconut source)
            defaultFileFlags._replace(creat=Just(0o600), exclusive=True))  #567 (line in Coconut source)
        written = await fdWrite(made, "héllo")  #569 (line in Coconut source)
        await fdSeek(made, AbsoluteSeek(), 0)  #570 (line in Coconut source)
        text = await fdRead(made, 100)  #571 (line in Coconut source)
        place = await fdSeek(made, RelativeSeek(), -2)  #572 (line in Coconut source)
        rest = await BS.fdRead(made, 100)  #573 (line in Coconut source)
        nothing_ = await fdRead(made, 0)  #574 (line in Coconut source)
        await closeFd(made)  #575 (line in Coconut source)
        return IO.__pure__((written, text, place, rest, nothing_))  #576 (line in Coconut source)


    assert unIO(run()) == (6, ("héllo", 6), 4, b"lo", ("", 0))  #578 (line in Coconut source)
    again = raised(lambda: unIO(openFd(  #579 (line in Coconut source)
        path, ReadWrite(), defaultFileFlags._replace(creat=Just(0o600), exclusive=True))))  #580 (line in Coconut source)
    assert (isinstance)(again, FileExistsError) and ioeGetLocation(again) == "openFd"  #582 (line in Coconut source)
    fd = unIO(openFd(path, ReadOnly(), defaultFileFlags))  #583 (line in Coconut source)
    unIO(fdRead(fd, 6))  #584 (line in Coconut source)
    assert isEOFError(T.cast(T.Any, raised(lambda: unIO(fdRead(fd, 6)))))  #585 (line in Coconut source)
    unIO(closeFd(fd))  #586 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(closeFd(fd))), OSError)  #587 (line in Coconut source)



def test_flags_to_append_and_from_a_directory(tmp_path):  #590 (line in Coconut source)
    (tmp_path / "file").write_text("one", encoding="utf-8")  #591 (line in Coconut source)
    directory = unIO(  #592 (line in Coconut source)
        openFd(str(tmp_path), ReadOnly(), defaultFileFlags._replace(directory=True)))  #593 (line in Coconut source)
    fd = unIO(  #595 (line in Coconut source)
        openFdAt(  #596 (line in Coconut source)
            Just(directory), "file", WriteOnly(), defaultFileFlags._replace(append=True)))  #597 (line in Coconut source)
    assert unIO(queryFdOption(fd, AppendOnWrite())) and not unIO(  #600 (line in Coconut source)
        queryFdOption(fd, CloseOnExec()))  #601 (line in Coconut source)
    unIO((seqM)(setFdOption(fd, CloseOnExec(), True), BS.fdWrite(fd, b" two")))  #603 (line in Coconut source)
    assert unIO(queryFdOption(fd, CloseOnExec()))  #604 (line in Coconut source)
    unIO((seqM)(closeFd(fd), closeFd(directory)))  #605 (line in Coconut source)
    assert (tmp_path / "file").read_text(encoding="utf-8") == "one two"  #606 (line in Coconut source)
    assert defaultFileFlags == read(show(defaultFileFlags), OpenFileFlags)  #607 (line in Coconut source)



def test_options_of_a_pipe():  #610 (line in Coconut source)
    out, into = unIO(createPipe)  #611 (line in Coconut source)
    assert not unIO(queryFdOption(out, NonBlockingRead()))  #612 (line in Coconut source)
    unIO(setFdOption(out, NonBlockingRead(), True))  #613 (line in Coconut source)
    assert unIO(queryFdOption(out, NonBlockingRead()))  #614 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(fdRead(out, 1))), BlockingIOError)  #615 (line in Coconut source)
    other = unIO(dup(into))  #616 (line in Coconut source)
    unIO((seqM)((seqM)(closeFd(into), fdWrite(other, "x")), closeFd(other)))  #617 (line in Coconut source)
    assert unIO(fdRead(out, 5)) == ("x", 1)  #618 (line in Coconut source)
    assert isEOFError(T.cast(T.Any, raised(lambda: unIO(fdRead(out, 5)))))  #619 (line in Coconut source)
    unIO(closeFd(out))  #620 (line in Coconut source)



def test_handles(tmp_path):  #623 (line in Coconut source)
    path = str(tmp_path / "file")  #624 (line in Coconut source)
    handle = open(path, "w", encoding="utf-8")  #625 (line in Coconut source)
    handle.write("in the buffer")  #626 (line in Coconut source)
    fd = unIO(handleToFd(handle))  #627 (line in Coconut source)
    assert handle.closed  #628 (line in Coconut source)
    unIO((seqM)(fdWrite(fd, ", and not"), closeFd(fd)))  #629 (line in Coconut source)
    reading = unIO((bind)(openFd(path, ReadOnly(), defaultFileFlags), fdToHandle))  #630 (line in Coconut source)
    assert str(unIO(hGetContents(reading))) == "in the buffer, and not"  #631 (line in Coconut source)



def test_locks(tmp_path):  #634 (line in Coconut source)
    path = str(tmp_path / "file")  #635 (line in Coconut source)
    whole = (WriteLock(), AbsoluteSeek(), 0, 0)  #636 (line in Coconut source)

    @do  #638 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T})  #639 (line in Coconut source)
    async def run() -> T.Any:  #639 (line in Coconut source)
        fd = await createFile(path, 0o600)  #640 (line in Coconut source)
        free = await getLock(fd, whole)  #641 (line in Coconut source)
        await setLock(fd, (WriteLock(), AbsoluteSeek(), 10, 5))  #642 (line in Coconut source)
        pid = await getProcessID  #643 (line in Coconut source)
        status = await IO.__pure__(child(  #644 (line in Coconut source)
            (bind)(openFd(path, ReadWrite(), defaultFileFlags), (lambda other:  #645 (line in Coconut source)
                ((bind)(getLock(other, whole), (lambda found: exitImmediately(  #646 (line in Coconut source)
                    ExitSuccess()  #647 (line in Coconut source)
                    if found == Just((pid, (WriteLock(), AbsoluteSeek(), 10, 5)))  #648 (line in Coconut source)
                    else ExitFailure(1)))))))))  #649 (line in Coconut source)
        refused = await IO.__pure__(child(  #653 (line in Coconut source)
            (bind)(openFd(path, ReadWrite(), defaultFileFlags),  #654 (line in Coconut source)
                (lambda other: setLock(other, whole)))))  #655 (line in Coconut source)
        await setLock(fd, (Unlock(), AbsoluteSeek(), 0, 0))  #658 (line in Coconut source)
        allowed = await IO.__pure__(child(  #659 (line in Coconut source)
            (bind)(openFd(path, ReadWrite(), defaultFileFlags),  #660 (line in Coconut source)
                (lambda other: waitToSetLock(other, whole)))))  #661 (line in Coconut source)
        await closeFd(fd)  #664 (line in Coconut source)
        return IO.__pure__((free, status, refused, allowed))  #665 (line in Coconut source)


    assert unIO(run()) == (  #667 (line in Coconut source)
        nothing, Exited(ExitSuccess()), Exited(ExitFailure(1)), Exited(ExitSuccess()))  #668 (line in Coconut source)



def test_caching_and_advice(tmp_path):  #672 (line in Coconut source)
    path = str(tmp_path / "file")  #673 (line in Coconut source)
    fd = unIO(createFile(path, 0o600))  #674 (line in Coconut source)
    from prelude.System.Posix.Fcntl import AdviceSequential  #675 (line in Coconut source)
    from prelude.System.Posix.Fcntl import fileAdvise  #675 (line in Coconut source)
    from prelude.System.Posix.Fcntl import fileAllocate  #675 (line in Coconut source)
    unIO(fileAdvise(fd, 0, 0, AdviceSequential()))  #676 (line in Coconut source)
    unIO(fileSynchronise(fd))  #677 (line in Coconut source)
    if hasattr(os, "posix_fallocate"):  #678 (line in Coconut source)
        unIO((seqM)(fileAllocate(fd, 0, 4096), fileSynchroniseDataOnly(fd)))  #679 (line in Coconut source)
        assert fileSize(unIO(getFdStatus(fd))) == 4096  #680 (line in Coconut source)
    unIO(closeFd(fd))  #681 (line in Coconut source)


# Directories:



@_coconut_tco  #687 (line in Coconut source)
def names(stream: DirStream) -> T.Any:  #687 (line in Coconut source)
    return _coconut_tail_call_of(((lambda found: [found, *names(stream)] if found else [])))(  #688 (line in Coconut source)
        unIO(readDirStream(stream)))  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(names)  #687 (line in Coconut source)


def test_reading_directories(tmp_path):  #692 (line in Coconut source)
    (tmp_path / "file").write_text("")  #693 (line in Coconut source)
    (tmp_path / "dir").mkdir()  #694 (line in Coconut source)
    (tmp_path / "link").symlink_to("dir")  #695 (line in Coconut source)
    stream = unIO(openDirStream(str(tmp_path)))  #696 (line in Coconut source)
    start = unIO(tellDirStream(stream))  #697 (line in Coconut source)
    found = names(stream)  #698 (line in Coconut source)
    assert sorted(found) == [".", "..", "dir", "file", "link"]  #699 (line in Coconut source)
    assert unIO(readDirStreamMaybe(stream)) == nothing  #700 (line in Coconut source)
    unIO(seekDirStream(stream, start))  #701 (line in Coconut source)
    assert names(stream) == found  #702 (line in Coconut source)
    (tmp_path / "file").unlink()  #703 (line in Coconut source)
    unIO(rewindDirStream(stream))  #704 (line in Coconut source)
    entries = [  #705 (line in Coconut source)
        unIO(readDirStreamWith(lambda e: IO.__pure__((e.name, e.type_)), stream))  #706 (line in Coconut source)
        for _ in range(5)]  #707 (line in Coconut source)
    assert entries[-1] == nothing, TYPE_CHECKING or _coconut_assert_msg('entries[-1] == nothing', 'entries[-1]', entries[-1], 'nothing', nothing)  #709 (line in Coconut source)
    assert dict((e.x for e in entries[:-1])) == {".": DirectoryType, "..": DirectoryType, "dir": DirectoryType, "link": SymbolicLinkType}  # type: ignore  #710 (line in Coconut source)
    assert isSymbolicLinkType(SymbolicLinkType) and not isUnknownType(SocketType)  #713 (line in Coconut source)
    assert (  #714 (line in Coconut source)
        unIO(getRealDirType(getFileStatus(str(tmp_path / "link")), SymbolicLinkType))  #715 (line in Coconut source)
        == DirectoryType)  #716 (line in Coconut source)
    unIO(closeDirStream(stream))  #718 (line in Coconut source)
    closed = raised(lambda: unIO(readDirStream(stream)))  #719 (line in Coconut source)
    assert (isinstance)(closed, OSError) and ioeGetLocation(closed) == "readDirStream"  #720 (line in Coconut source)
    assert sorted(names(unIO(openDirStream(os.fsencode(tmp_path))))) == [  #721 (line in Coconut source)
        b".",  #722 (line in Coconut source)
        b"..",  #723 (line in Coconut source)
        b"dir",  #724 (line in Coconut source)
        b"link"]  #725 (line in Coconut source)
    fd = os.open(tmp_path, os.O_RDONLY)  #727 (line in Coconut source)
    assert len(unIO(unsafeOpenDirStreamFd(fd)).state._value.x.entries) == 4  # type: ignore  #728 (line in Coconut source)
    os.close(fd)  #729 (line in Coconut source)



def test_working_directory(tmp_path):  #732 (line in Coconut source)
    before = unIO(getWorkingDirectory)  #733 (line in Coconut source)
    unIO(changeWorkingDirectory(str(tmp_path)))  #734 (line in Coconut source)
    assert os.path.samefile(unIO(DB.getWorkingDirectory), tmp_path)  #735 (line in Coconut source)
    fd = os.open(before, os.O_RDONLY)  #736 (line in Coconut source)
    unIO(changeWorkingDirectoryFd(fd))  #737 (line in Coconut source)
    os.close(fd)  #738 (line in Coconut source)
    assert unIO(getWorkingDirectory) == before  #739 (line in Coconut source)
    unIO(  #740 (line in Coconut source)
        (seqM)(  #742 (line in Coconut source)
        createDirectory(str(tmp_path / "new"), ownerModes),  #741 (line in Coconut source)
        removeDirectory(str(tmp_path / "new"))))  #742 (line in Coconut source)
    assert not (tmp_path / "new").exists()  #744 (line in Coconut source)



def test_temporary_files(tmp_path):  #747 (line in Coconut source)
    path, handle = unIO(mkstemps(str(tmp_path / "pre"), ".txt"))  #748 (line in Coconut source)
    unIO((seqM)(hPutStr(handle, "text"), hClose(handle)))  #749 (line in Coconut source)
    assert path.startswith(str(tmp_path / "pre")) and path.endswith(".txt")  #750 (line in Coconut source)
    assert open(path, encoding="utf-8").read() == "text"  #751 (line in Coconut source)
    assert unIO(mkdtemp(str(tmp_path / "d"))).startswith(str(tmp_path / "d"))  #752 (line in Coconut source)
    made, other = unIO(TB.mkstemp(os.fsencode(tmp_path / "b")))  #753 (line in Coconut source)
    unIO(hClose(other))  #754 (line in Coconut source)
    assert made.startswith(os.fsencode(tmp_path / "b"))  #755 (line in Coconut source)


# Terminals:



def test_terminals():  #761 (line in Coconut source)
    master, slave = unIO(openPseudoTerminal)  #762 (line in Coconut source)
    attributes = unIO(getTerminalAttributes(slave))  #763 (line in Coconut source)
    quiet = (  #764 (line in Coconut source)
        (withOutputSpeed)(  #768 (line in Coconut source)
        (withInputSpeed)(  #767 (line in Coconut source)
        (withoutMode)(attributes, EnableEcho()),  #766 (line in Coconut source)
        B19200),  #767 (line in Coconut source)
        B19200))  #768 (line in Coconut source)
    unIO(setTerminalAttributes(slave, quiet, Immediately()))  #770 (line in Coconut source)
    found = unIO(getTerminalAttributes(slave))  #771 (line in Coconut source)
    assert inputSpeed(found) == B19200  #772 (line in Coconut source)
    assert terminalMode(EnableEcho(), attributes) and not terminalMode(  #773 (line in Coconut source)
        EnableEcho(), found)  #774 (line in Coconut source)
    assert (terminalMode_)((withMode)(found, EnableEcho()), EnableEcho())  #776 (line in Coconut source)
    raw = (withTime)((withMinInput)(((withoutMode)(attributes, ProcessInput())), 3), 7)  #777 (line in Coconut source)
    unIO(setTerminalAttributes(slave, raw, WhenDrained()))  #778 (line in Coconut source)
    assert (minInput(raw), inputTime(raw)) == (3, 7)  #779 (line in Coconut source)
    assert ((  #780 (line in Coconut source)
            minInput(unIO(getTerminalAttributes(slave))),  #782 (line in Coconut source)
            inputTime(unIO(getTerminalAttributes(slave))))  #783 (line in Coconut source)
        == (3, 7))  #785 (line in Coconut source)
    assert controlChar(attributes, Interrupt()) == Just("\x03")  #787 (line in Coconut source)
    assert controlChar((withCC)(attributes, (Interrupt(), "\x07")), Interrupt()) == Just(  #788 (line in Coconut source)
        "\x07")  #789 (line in Coconut source)
    assert controlChar((withoutCC)(attributes, Interrupt()), Interrupt()) == nothing  #791 (line in Coconut source)
    assert bitsPerByte((withBits)(attributes, 7)) == 7  #792 (line in Coconut source)
    assert unIO(queryTerminal(slave)) and unIO(getTerminalName(slave)) == unIO(  #793 (line in Coconut source)
        getSlaveTerminalName(master))  #794 (line in Coconut source)
    unIO((seqM)((seqM)(discardData(slave, BothQueues()), closeFd(slave)), closeFd(master)))  #796 (line in Coconut source)
    out, into = unIO(createPipe)  #797 (line in Coconut source)
    error = raised(lambda: unIO(getTerminalAttributes(out)))  #798 (line in Coconut source)
    assert (  #799 (line in Coconut source)
        (isinstance)(error, OSError) and ioeGetLocation(error) == "getTerminalAttributes")  #800 (line in Coconut source)
    unIO((seqM)(closeFd(out), closeFd(into)))  #802 (line in Coconut source)



@_coconut_tco  #805 (line in Coconut source)
def terminalMode_(attributes, mode):  #805 (line in Coconut source)
    return _coconut_tail_call_of(terminalMode)(mode, attributes)  #805 (line in Coconut source)


# The rest:



def test_environment(environment):  #811 (line in Coconut source)
    unIO(setEnvironment([("one", "1"), ("two", "2")]))  #812 (line in Coconut source)
    assert sorted(unIO(getEnvironment)) == [("one", "1"), ("two", "2")]  #813 (line in Coconut source)
    unIO((seqM)(setEnv("foo", "bar", True), setEnv("foo", "baz", False)))  #814 (line in Coconut source)
    assert unIO(getEnv("foo")) == Just("bar")  #815 (line in Coconut source)
    unIO((seqM)(setEnv("foo", "baz", True), putEnv("fu=b=r")))  #816 (line in Coconut source)
    assert sorted(unIO(EB.getEnvironment)) == [  #817 (line in Coconut source)
        (b"foo", b"baz"), (b"fu", b"b=r"), (b"one", b"1"), (b"two", b"2")]  #818 (line in Coconut source)
    unIO(unsetEnv("foo"))  #820 (line in Coconut source)
    assert unIO(getEnv("foo")) == nothing and unIO(getEnvDefault("foo", "d")) == "d"  #821 (line in Coconut source)
    assert unIO(EB.getEnv(b"two")) == Just(b"2")  #822 (line in Coconut source)
    unIO(clearEnv)  #823 (line in Coconut source)
    assert list(unIO(getEnvironmentPrim)) == []  #824 (line in Coconut source)



def test_users_and_groups():  #827 (line in Coconut source)
    root = unIO(getUserEntryForName("root"))  #828 (line in Coconut source)
    assert (root.userName, root.userID, root.userGroupID) == ("root", 0, 0)  #829 (line in Coconut source)
    assert unIO(getUserEntryForID(0)).homeDirectory == root.homeDirectory  #830 (line in Coconut source)
    missing = raised(lambda: unIO(getUserEntryForName("thisIsNotMeantToExist")))  #831 (line in Coconut source)
    assert (isinstance)(missing, OSError) and isDoesNotExistError(missing)  #832 (line in Coconut source)
    assert show(missing) == "getUserEntryForName: does not exist (no such user)"  #833 (line in Coconut source)
    assert (  #834 (line in Coconut source)
        (isinstance)(  #836 (line in Coconut source)
        raised(lambda: unIO(getGroupEntryForName("thisIsNotMeantToExist"))),  #835 (line in Coconut source)
        OSError))  #836 (line in Coconut source)
    groups = unIO(getAllGroupEntries)  #838 (line in Coconut source)
    assert any((group.groupID == 0 for group in groups))  #839 (line in Coconut source)
    assert len(unIO(getAllUserEntries)) > 0  #840 (line in Coconut source)
    assert unIO((bind)(getEffectiveUserID, getUserEntryForID)).userName == unIO(  #841 (line in Coconut source)
        getEffectiveUserName)  #842 (line in Coconut source)
    assert unIO(getRealUserID) == os.getuid() and unIO(getGroups) == os.getgroups()  #844 (line in Coconut source)
    assert read(show(root), UserEntry) == root  #845 (line in Coconut source)



def test_resource_limits():  #848 (line in Coconut source)
    """In another process, since a hard limit can't be raised again."""  #849 (line in Coconut source)
    wanted = ResourceLimits(ResourceLimit(5000), ResourceLimit(10000))  #850 (line in Coconut source)
    test = (bind)((seqM)(setResourceLimit(ResourceCPUTime(), wanted), getResourceLimit(  #851 (line in Coconut source)
        ResourceCPUTime())),  #852 (line in Coconut source)
        (lambda found: exitWith(ExitSuccess() if found == wanted else ExitFailure(1))))  #853 (line in Coconut source)
    assert child(test) == Exited(ExitSuccess())  #854 (line in Coconut source)
    assert show(wanted) == (  #855 (line in Coconut source)
        "ResourceLimits {softLimit = ResourceLimit 5000, hardLimit = ResourceLimit 10000}")  #856 (line in Coconut source)
    unlimited = ResourceLimits(ResourceLimitInfinity(), ResourceLimitUnknown())  #858 (line in Coconut source)
    assert read(show(unlimited), ResourceLimits) == unlimited  #859 (line in Coconut source)



def test_system():  #862 (line in Coconut source)
    system = unIO(getSystemID)  #863 (line in Coconut source)
    assert system.systemName == os.uname().sysname  #864 (line in Coconut source)
    assert unIO(getSysVar(ClockTick())) >= 1  #865 (line in Coconut source)
    assert unIO(getSysVar(OpenFileLimit())) > 2  #866 (line in Coconut source)
    start = unIO(epochTime)  #867 (line in Coconut source)
    assert unIO((seqM)((seqM)(usleep(10), nanosleep(10)), sleep(1))) == 0  #868 (line in Coconut source)
    assert unIO(epochTime) - start >= 1  #869 (line in Coconut source)



def test_semaphores():  #872 (line in Coconut source)
    name = f"/coconut-{os.getpid()}"  #873 (line in Coconut source)
    sem = unIO(semOpen(name, OpenSemFlags(semCreate=True, semExclusive=True), 0o600, 1))  #874 (line in Coconut source)
    assert (isinstance)(raised(  #875 (line in Coconut source)
        lambda: unIO(semOpen(name, OpenSemFlags(True, True), 0o600, 1))),  #876 (line in Coconut source)
        FileExistsError)  #877 (line in Coconut source)
    unIO(semThreadWait(sem))  #878 (line in Coconut source)
    assert not unIO(semTryWait(sem))  #879 (line in Coconut source)
    assert unIO(timeout(50000, semWait(sem))) == nothing  #880 (line in Coconut source)
    poster = (bind)(semOpen(name, OpenSemFlags(), 0o600, 0), semPost)  #881 (line in Coconut source)
    assert child((seqM)(poster, poster)) == Exited(ExitSuccess())  #882 (line in Coconut source)
    if sys.platform.startswith("linux"):  #883 (line in Coconut source)
        assert unIO(semGetValue(sem)) == 2  #884 (line in Coconut source)
    assert unIO(semWaitInterruptible(sem)) and unIO(semTryWait(sem))  #885 (line in Coconut source)
    unIO(semUnlink(name))  #886 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(semUnlink(name))), FileNotFoundError)  #887 (line in Coconut source)



def test_shared_memory():  #890 (line in Coconut source)
    name = f"/coconut-m-{os.getpid()}"  #891 (line in Coconut source)
    flags = ShmOpenFlags(shmReadWrite=True, shmCreate=True, shmExclusive=True)  #892 (line in Coconut source)
    fd = unIO(shmOpen(name, flags, 0o600))  #893 (line in Coconut source)
    unIO(setFdSize(fd, 4096))  #894 (line in Coconut source)
    memory = mmap.mmap(fd, 4096)  #895 (line in Coconut source)

    def write() -> None:  #897 (line in Coconut source)
        other = unIO(shmOpen(name, ShmOpenFlags(shmReadWrite=True), 0o600))  #898 (line in Coconut source)
        mmap.mmap(other, 4096)[:5] = b"hello"  # NOQA (it's shared)  #899 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write)  #897 (line in Coconut source)


    assert child(IO(write)) == Exited(ExitSuccess())  #901 (line in Coconut source)
    assert memory[:5] == b"hello"  #902 (line in Coconut source)
    memory.close()  #903 (line in Coconut source)
    unIO((seqM)(closeFd(fd), shmUnlink(name)))  #904 (line in Coconut source)



def test_dynamic_linker():  #907 (line in Coconut source)
    @_coconut_tco  #908 (line in Coconut source)
    def absolute(lib: DL) -> IO:  #908 (line in Coconut source)
        return _coconut_tail_call_of(dlsym(lib, "abs").__fmap__)(_coconut_complex_partial(call, {1: -3}, 2, ()))  #908 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(absolute, None, lambda: {"DL": lambda: DL, "IO": lambda: IO})  #908 (line in Coconut source)


    assert unIO(withDL("", [RTLD_NOW(),], absolute)) == 3  #910 (line in Coconut source)
    missing = raised(lambda: unIO(dlopen("libno-such.so", [RTLD_LAZY(), RTLD_LOCAL()])))  #911 (line in Coconut source)
    assert (isinstance)(missing, OSError) and "libno-such" in unIO(dlerror)  #912 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(dlsym(Null(), "no_such_function"))), OSError)  #913 (line in Coconut source)
    module = unIO(Module.moduleOpen("", [RTLD_LAZY(),]))  #914 (line in Coconut source)
    strlen = unIO(Module.moduleSymbol(module, "strlen"))  #915 (line in Coconut source)
    assert strlen(ctypes.c_char_p(b"four")) == 4  #916 (line in Coconut source)



def test_handlers_only_in_the_main_thread():  #919 (line in Coconut source)
    from prelude.Control.Concurrent import forkIO  #920 (line in Coconut source)
    from prelude.Control.Exception import BlockedIndefinitelyOnMVar  #921 (line in Coconut source)
    from prelude.Control.Exception import try_  #921 (line in Coconut source)
    from prelude.Data.Either import fromLeft  #922 (line in Coconut source)
    installing = (bind)(newEmptyMVar, (lambda done:  #923 (line in Coconut source)
        (seqM)(  #925 (line in Coconut source)
        forkIO(  #923 (line in Coconut source)
        (bind)(try_(installHandler(sigUSR2, Ignore(), nothing), OSError), _coconut_partial(putMVar, done))),  #924 (line in Coconut source)
        takeMVar(done))))  #925 (line in Coconut source)
    error = fromLeft(None, unIO(installing))  #926 (line in Coconut source)
    assert error is not None and isIllegalOperation(error)  #927 (line in Coconut source)
