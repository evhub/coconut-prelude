#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x933973c5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/Posix/Signals/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.Posix.Signals: sending signals, and what to do when they come.
As in GHC, a handler is an IO action that runs in a new thread. Python looks
for signals in its main thread, so that's the one that has to install them,
and they wait until whatever C function it's in returns.
    from prelude.System.Posix.Signals import Catch, installHandler, sigTERM
    installHandler(sigTERM, Catch(putStrLn("bye")), nothing)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import os as _os  #10 (line in Coconut source)
import queue as _queue  #11 (line in Coconut source)
import signal as _signal  #12 (line in Coconut source)
import threading as _threading  #13 (line in Coconut source)
import time as _time  #14 (line in Coconut source)
if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.io import unIO  #17 (line in Coconut source)
from prelude.base.ioerror import IllegalOperation  #18 (line in Coconut source)
from prelude.base.ioerror import ioeSetErrorString  #18 (line in Coconut source)
from prelude.base.ioerror import mkIOError  #18 (line in Coconut source)
from prelude.base.masking import _idly  #19 (line in Coconut source)
from prelude.base.masking import _interruptible_point  #19 (line in Coconut source)
from prelude.base.masking import _start  #19 (line in Coconut source)
from prelude.base.types import Maybe  #20 (line in Coconut source)
from prelude.base.types import Unit  #20 (line in Coconut source)
from prelude.base.types import nothing  #20 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #21 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #22 (line in Coconut source)
from prelude.System.Posix.Internal import system_call  #23 (line in Coconut source)
from prelude.System.Posix.Internal import system_call_  #23 (line in Coconut source)
from prelude.System.Posix.Process.Internals import Exited  #24 (line in Coconut source)
from prelude.System.Posix.Process.Internals import ProcessStatus  #24 (line in Coconut source)
from prelude.System.Posix.Process.Internals import Stopped  #24 (line in Coconut source)
from prelude.System.Posix.Process.Internals import Terminated  #24 (line in Coconut source)
from prelude.System.Posix.Process.Internals import exit_code  #24 (line in Coconut source)

if TYPE_CHECKING:  #32 (line in Coconut source)
    Signal = _coconut.TypeAliasType("Signal", 'int')  # type: _coconut.typing.TypeAlias  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    Signal = _coconut_type_alias('Signal', 'int', _coconut.globals())  #32 (line in Coconut source)



def _number(name: str) -> int:  #35 (line in Coconut source)
    return int(getattr(_signal, name, -1))  #35 (line in Coconut source)


# The signals, of which those that the system doesn't have are -1:

#: nullSignal :: Signal
#: -- sending it only checks that there's a process to send it to
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #35 (line in Coconut source)


nullSignal: int = 0  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)

#: internalAbort :: Signal
sigABRT: int = _number("SIGABRT")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
internalAbort: int = sigABRT  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)

#: realTimeAlarm :: Signal
sigALRM: int = _number("SIGALRM")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
realTimeAlarm: int = sigALRM  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)

#: busError :: Signal
sigBUS: int = _number("SIGBUS")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
busError: int = sigBUS  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)

#: processStatusChanged :: Signal
sigCHLD: int = _number("SIGCHLD")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
processStatusChanged: int = sigCHLD  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)

#: continueProcess :: Signal
sigCONT: int = _number("SIGCONT")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
continueProcess: int = sigCONT  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)

#: floatingPointException :: Signal
sigFPE: int = _number("SIGFPE")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
floatingPointException: int = sigFPE  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)

#: lostConnection :: Signal
sigHUP: int = _number("SIGHUP")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
lostConnection: int = sigHUP  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)

#: illegalInstruction :: Signal
sigILL: int = _number("SIGILL")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
illegalInstruction: int = sigILL  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)

#: keyboardSignal :: Signal
sigINT: int = _number("SIGINT")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
keyboardSignal: int = sigINT  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)

#: killProcess :: Signal
sigKILL: int = _number("SIGKILL")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
killProcess: int = sigKILL  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)

#: openEndedPipe :: Signal
sigPIPE: int = _number("SIGPIPE")  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
openEndedPipe: int = sigPIPE  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)

#: keyboardTermination :: Signal
sigQUIT: int = _number("SIGQUIT")  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
keyboardTermination: int = sigQUIT  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)

#: segmentationViolation :: Signal
sigSEGV: int = _number("SIGSEGV")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
segmentationViolation: int = sigSEGV  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)

#: softwareStop :: Signal
sigSTOP: int = _number("SIGSTOP")  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
softwareStop: int = sigSTOP  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)

#: softwareTermination :: Signal
sigTERM: int = _number("SIGTERM")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
softwareTermination: int = sigTERM  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)

#: keyboardStop :: Signal
sigTSTP: int = _number("SIGTSTP")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
keyboardStop: int = sigTSTP  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)

#: backgroundRead :: Signal
sigTTIN: int = _number("SIGTTIN")  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
backgroundRead: int = sigTTIN  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)

#: backgroundWrite :: Signal
sigTTOU: int = _number("SIGTTOU")  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)
backgroundWrite: int = sigTTOU  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)

#: userDefinedSignal1 :: Signal
sigUSR1: int = _number("SIGUSR1")  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)
userDefinedSignal1: int = sigUSR1  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)

#: userDefinedSignal2 :: Signal
sigUSR2: int = _number("SIGUSR2")  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
userDefinedSignal2: int = sigUSR2  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)

#: pollableEvent :: Signal
sigPOLL: int = _number("SIGPOLL")  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
pollableEvent: int = sigPOLL  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)

#: profilingTimerExpired :: Signal
sigPROF: int = _number("SIGPROF")  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
profilingTimerExpired: int = sigPROF  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)

#: badSystemCall :: Signal
sigSYS: int = _number("SIGSYS")  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
badSystemCall: int = sigSYS  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)

#: breakpointTrap :: Signal
sigTRAP: int = _number("SIGTRAP")  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
breakpointTrap: int = sigTRAP  #138 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #138 (line in Coconut source)

#: urgentDataAvailable :: Signal
sigURG: int = _number("SIGURG")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)
urgentDataAvailable: int = sigURG  #142 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #142 (line in Coconut source)

#: virtualTimerExpired :: Signal
sigVTALRM: int = _number("SIGVTALRM")  #145 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #145 (line in Coconut source)
virtualTimerExpired: int = sigVTALRM  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

#: cpuTimeLimitExceeded :: Signal
sigXCPU: int = _number("SIGXCPU")  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
cpuTimeLimitExceeded: int = sigXCPU  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #150 (line in Coconut source)

#: fileSizeLimitExceeded :: Signal
sigXFSZ: int = _number("SIGXFSZ")  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
fileSizeLimitExceeded: int = sigXFSZ  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)

# Sending them:


@_coconut_tco  #159 (line in Coconut source)
def signalProcess(signal: int, pid: int) -> IO[Unit]:  #159 (line in Coconut source)
    """
    signalProcess :: Signal -> ProcessID -> IO ()
    """  #162 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("signalProcess", lambda: _os.kill(pid, signal))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signalProcess)  #159 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def signalProcessGroup(signal: int, pgid: int) -> IO[Unit]:  #166 (line in Coconut source)
    """
    signalProcessGroup :: Signal -> ProcessGroupID -> IO ()
    """  #169 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("signalProcessGroup", lambda: _os.killpg(pgid, signal))  #170 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(signalProcessGroup)  #166 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def raiseSignal(signal: int) -> IO[Unit]:  #173 (line in Coconut source)
    """
    raiseSignal :: Signal -> IO ()
    -- sends a signal to this process
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("raiseSignal", lambda: _signal.raise_signal(signal))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(raiseSignal)  #173 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def scheduleAlarm(seconds: int) -> IO[int]:  #181 (line in Coconut source)
    """
    scheduleAlarm :: Int -> IO Int
    -- makes realTimeAlarm come after some seconds, or never if it's 0, instead
    --  of whenever it was going to, of which it returns the seconds left
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("scheduleAlarm", lambda: _signal.alarm(seconds))  #187 (line in Coconut source)


# Handlers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(scheduleAlarm)  #181 (line in Coconut source)


class _coconut_union_SignalSpecificInfo(_coconut.union_base):  #193 (line in Coconut source)
    """
    data SignalSpecificInfo
        = NoSignalSpecificInfo
        | SigChldInfo { siginfoPid :: ProcessID, siginfoUid :: UserID, siginfoStatus :: ProcessStatus }
    """  #198 (line in Coconut source)
    __slots__ = ()  #193 (line in Coconut source)
    if TYPE_CHECKING:  #193 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoSignalSpecificInfo], _coconut.typing.Type[SigChldInfo]], ...]]'  #193 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SignalSpecificInfo]]'  #193 (line in Coconut source)
    else:  #193 (line in Coconut source)
        _coconut_union_variants = ('NoSignalSpecificInfo', 'SigChldInfo')  #193 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SignalSpecificInfo = _coconut.class_named(_coconut_py_str('SignalSpecificInfo'))(_coconut_union_SignalSpecificInfo)  #193 (line in Coconut source)
class NoSignalSpecificInfo(_coconut_union_SignalSpecificInfo, _coconut.collections.namedtuple("NoSignalSpecificInfo", ()), _coconut.union_variant):  #199 (line in Coconut source)
    __slots__ = ()  #199 (line in Coconut source)
    _coconut_is_data = True  #199 (line in Coconut source)
    __match_args__ = ()  #199 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #199 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #199 (line in Coconut source)
    def __eq__(self, other):  #199 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #199 (line in Coconut source)
    def __hash__(self):  #199 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #199 (line in Coconut source)
    if not TYPE_CHECKING:  #199 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #199 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #199 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #199 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #199 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #199 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #199 (line in Coconut source)


class SigChldInfo(_coconut_union_SignalSpecificInfo, _coconut.NamedTuple("SigChldInfo", [("siginfoPid", 'int'), ("siginfoUid", 'int'), ("siginfoStatus", 'ProcessStatus')]), _coconut.union_variant):  #201 (line in Coconut source)
    __slots__ = ()  #201 (line in Coconut source)
    _coconut_is_data = True  #201 (line in Coconut source)
    __match_args__ = ('siginfoPid', 'siginfoUid', 'siginfoStatus')  #201 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #201 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #201 (line in Coconut source)
    def __eq__(self, other):  #201 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #201 (line in Coconut source)
    def __hash__(self):  #201 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #201 (line in Coconut source)
    if not TYPE_CHECKING:  #201 (line in Coconut source)
        siginfoPid: int  #201 (line in Coconut source)
        siginfoUid: int  #201 (line in Coconut source)
        siginfoStatus: ProcessStatus  #201 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #201 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #201 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #201 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #201 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #201 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (siginfoPid, siginfoUid, siginfoStatus,) = _coconut.data_field_getters(3)  #201 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #201 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('siginfoPid', 'siginfoUid', 'siginfoStatus'))  #201 (line in Coconut source)


if TYPE_CHECKING:  #193 (line in Coconut source)
    SignalSpecificInfo: _coconut.typing.TypeAlias = NoSignalSpecificInfo | SigChldInfo  #193 (line in Coconut source)
else:  #193 (line in Coconut source)
    _coconut_union_SignalSpecificInfo.__union_variants__ = (NoSignalSpecificInfo, SigChldInfo)  #193 (line in Coconut source)
    _coconut_union_SignalSpecificInfo.__union__ = _coconut_union_SignalSpecificInfo  #193 (line in Coconut source)
    SignalSpecificInfo = _coconut_union_SignalSpecificInfo  #193 (line in Coconut source)

class SignalInfo(_coconut.NamedTuple("SignalInfo", [("siginfoSignal", 'int'), ("siginfoError", 'int'), ("siginfoSpecific", 'SignalSpecificInfo')])):  #208 (line in Coconut source)
    """
    data SignalInfo = SignalInfo { siginfoSignal :: Signal, siginfoError :: Errno,
        siginfoSpecific :: SignalSpecificInfo }
    """  #216 (line in Coconut source)


    __slots__ = ()  #208 (line in Coconut source)
    _coconut_is_data = True  #208 (line in Coconut source)
    __match_args__ = ('siginfoSignal', 'siginfoError', 'siginfoSpecific')  #208 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #208 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #208 (line in Coconut source)
    def __eq__(self, other):  #208 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #208 (line in Coconut source)
    def __hash__(self):  #208 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #208 (line in Coconut source)
    if not TYPE_CHECKING:  #208 (line in Coconut source)
        siginfoSignal: int  #208 (line in Coconut source)
        siginfoError: int  #208 (line in Coconut source)
        siginfoSpecific: SignalSpecificInfo  #208 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #208 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #208 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #208 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #208 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #208 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (siginfoSignal, siginfoError, siginfoSpecific,) = _coconut.data_field_getters(3)  #208 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #208 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('siginfoSignal', 'siginfoError', 'siginfoSpecific'))  #208 (line in Coconut source)

class _coconut_union_Handler(_coconut.union_base):  #219 (line in Coconut source)
    """
    data Handler = Default | Ignore | Catch (IO ()) | CatchOnce (IO ())
                 | CatchInfo (SignalInfo -> IO ()) | CatchInfoOnce (SignalInfo -> IO ())
    -- and CatchPython for a function that's called with the signal and the
    --  stack frame, as Python's are: installHandler gives the ones that were
    --  there back as these (such as the one that makes sigINT a KeyboardInterrupt)
    """  #226 (line in Coconut source)
    __slots__ = ()  #219 (line in Coconut source)
    if TYPE_CHECKING:  #219 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Default], _coconut.typing.Type[Ignore], _coconut.typing.Type[Catch], _coconut.typing.Type[CatchOnce], _coconut.typing.Type[CatchInfo], _coconut.typing.Type[CatchInfoOnce], _coconut.typing.Type[CatchPython]], ...]]'  #219 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Handler]]'  #219 (line in Coconut source)
    else:  #219 (line in Coconut source)
        _coconut_union_variants = ('Default', 'Ignore', 'Catch', 'CatchOnce', 'CatchInfo', 'CatchInfoOnce', 'CatchPython')  #219 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Handler = _coconut.class_named(_coconut_py_str('Handler'))(_coconut_union_Handler)  #219 (line in Coconut source)
class Default(_coconut_union_Handler, _coconut.collections.namedtuple("Default", ()), _coconut.union_variant):  #227 (line in Coconut source)
    __slots__ = ()  #227 (line in Coconut source)
    _coconut_is_data = True  #227 (line in Coconut source)
    __match_args__ = ()  #227 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #227 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #227 (line in Coconut source)
    def __eq__(self, other):  #227 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #227 (line in Coconut source)
    def __hash__(self):  #227 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #227 (line in Coconut source)
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #227 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #227 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #227 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #227 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #227 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #227 (line in Coconut source)

class Ignore(_coconut_union_Handler, _coconut.collections.namedtuple("Ignore", ()), _coconut.union_variant):  #228 (line in Coconut source)
    __slots__ = ()  #228 (line in Coconut source)
    _coconut_is_data = True  #228 (line in Coconut source)
    __match_args__ = ()  #228 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #228 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #228 (line in Coconut source)
    def __eq__(self, other):  #228 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #228 (line in Coconut source)
    def __hash__(self):  #228 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #228 (line in Coconut source)
    if not TYPE_CHECKING:  #228 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #228 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #228 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #228 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #228 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #228 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #228 (line in Coconut source)

class Catch(_coconut_union_Handler, _coconut.NamedTuple("Catch", [("action", 'IO[T.Any]')]), _coconut.union_variant):  #229 (line in Coconut source)
    __slots__ = ()  #229 (line in Coconut source)
    _coconut_is_data = True  #229 (line in Coconut source)
    __match_args__ = ('action',)  #229 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #229 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #229 (line in Coconut source)
    def __eq__(self, other):  #229 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #229 (line in Coconut source)
    def __hash__(self):  #229 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #229 (line in Coconut source)
    if not TYPE_CHECKING:  #229 (line in Coconut source)
        action: IO[T.Any]  #229 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #229 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #229 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #229 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #229 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #229 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #229 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #229 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #229 (line in Coconut source)
class CatchOnce(_coconut_union_Handler, _coconut.NamedTuple("CatchOnce", [("action", 'IO[T.Any]')]), _coconut.union_variant):  #230 (line in Coconut source)
    __slots__ = ()  #230 (line in Coconut source)
    _coconut_is_data = True  #230 (line in Coconut source)
    __match_args__ = ('action',)  #230 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #230 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #230 (line in Coconut source)
    def __eq__(self, other):  #230 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #230 (line in Coconut source)
    def __hash__(self):  #230 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #230 (line in Coconut source)
    if not TYPE_CHECKING:  #230 (line in Coconut source)
        action: IO[T.Any]  #230 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #230 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #230 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #230 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #230 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #230 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (action,) = _coconut.data_field_getters(1)  #230 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #230 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('action',))  #230 (line in Coconut source)
class CatchInfo(_coconut_union_Handler, _coconut.NamedTuple("CatchInfo", [("func", '_coconut.typing.Callable[[SignalInfo], IO[T.Any]]')]), _coconut.union_variant):  #231 (line in Coconut source)
    __slots__ = ()  #231 (line in Coconut source)
    _coconut_is_data = True  #231 (line in Coconut source)
    __match_args__ = ('func',)  #231 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #231 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #231 (line in Coconut source)
    def __eq__(self, other):  #231 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #231 (line in Coconut source)
    def __hash__(self):  #231 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #231 (line in Coconut source)
    if not TYPE_CHECKING:  #231 (line in Coconut source)
        func: _coconut.typing.Callable[[SignalInfo], IO[T.Any]]  #231 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #231 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #231 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #231 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #231 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #231 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #231 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #231 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #231 (line in Coconut source)
class CatchInfoOnce(_coconut_union_Handler, _coconut.NamedTuple("CatchInfoOnce", [("func", '_coconut.typing.Callable[[SignalInfo], IO[T.Any]]')]), _coconut.union_variant):  #232 (line in Coconut source)
    __slots__ = ()  #232 (line in Coconut source)
    _coconut_is_data = True  #232 (line in Coconut source)
    __match_args__ = ('func',)  #232 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #232 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #232 (line in Coconut source)
    def __eq__(self, other):  #232 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #232 (line in Coconut source)
    def __hash__(self):  #232 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #232 (line in Coconut source)
    if not TYPE_CHECKING:  #232 (line in Coconut source)
        func: _coconut.typing.Callable[[SignalInfo], IO[T.Any]]  #232 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #232 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #232 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #232 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #232 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #232 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (func,) = _coconut.data_field_getters(1)  #232 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #232 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('func',))  #232 (line in Coconut source)
class CatchPython(_coconut_union_Handler, _coconut.NamedTuple("CatchPython", [("function", 'T.Any')]), _coconut.union_variant):  #233 (line in Coconut source)
    __slots__ = ()  #233 (line in Coconut source)
    _coconut_is_data = True  #233 (line in Coconut source)
    __match_args__ = ('function',)  #233 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #233 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #233 (line in Coconut source)
    def __eq__(self, other):  #233 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #233 (line in Coconut source)
    def __hash__(self):  #233 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #233 (line in Coconut source)
    if not TYPE_CHECKING:  #233 (line in Coconut source)
        function: T.Any  #233 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #233 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #233 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #233 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #233 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #233 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (function,) = _coconut.data_field_getters(1)  #233 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #233 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('function',))  #233 (line in Coconut source)


#: what runs the handlers' actions: a queue that a signal can put them in
#:  whatever its thread was doing, for a thread that starts one for each
if TYPE_CHECKING:  #219 (line in Coconut source)
    Handler: _coconut.typing.TypeAlias = Default | Ignore | Catch | CatchOnce | CatchInfo | CatchInfoOnce | CatchPython  #219 (line in Coconut source)
else:  #219 (line in Coconut source)
    _coconut_union_Handler.__union_variants__ = (Default, Ignore, Catch, CatchOnce, CatchInfo, CatchInfoOnce, CatchPython)  #219 (line in Coconut source)
    _coconut_union_Handler.__union__ = _coconut_union_Handler  #219 (line in Coconut source)
    Handler = _coconut_union_Handler  #219 (line in Coconut source)

_running: T.Dict[str, T.Any] = {}  #238 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #238 (line in Coconut source)

#: how many signals have come for handlers
_arrived: T.List[int] = [0,]  #241 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #241 (line in Coconut source)


def _run_actions(actions: T.Any) -> None:  #244 (line in Coconut source)
    while True:  #245 (line in Coconut source)
        unIO(forkIO(_idly(actions.get, actions.empty)))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_actions)  #244 (line in Coconut source)


def _start_running() -> None:  #249 (line in Coconut source)
    actions = _queue.SimpleQueue()  #250 (line in Coconut source)
    _running["actions"] = actions  # NOQA (there's one for the process)  #251 (line in Coconut source)
    _start(_threading.Thread(target=_coconut_partial(_run_actions, actions), daemon=True))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_running)  #249 (line in Coconut source)


def _start_again() -> None:  #255 (line in Coconut source)
    """Goes on in a new process, where the other threads are gone."""  #256 (line in Coconut source)
    if _running:  #257 (line in Coconut source)
        _start_running()  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start_again)  #255 (line in Coconut source)


if hasattr(_os, "register_at_fork"):  #261 (line in Coconut source)
    _os.register_at_fork(after_in_child=_start_again)  #262 (line in Coconut source)


if TYPE_CHECKING:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    def _action_of(handler: Handler, signal: int) -> IO[T.Any]:  #265 (line in Coconut source)
        """What a handler does about a signal."""  #265 (line in Coconut source)

        if (_coconut.isinstance(handler, Catch) or _coconut.isinstance(handler, CatchOnce)):  #268 (line in Coconut source)
            action = _coconut_sentinel  #268 (line in Coconut source)
            return action  #268 (line in Coconut source)
        if (_coconut.isinstance(handler, CatchInfo) or _coconut.isinstance(handler, CatchInfoOnce)):  #269 (line in Coconut source)
            func = _coconut_sentinel  #269 (line in Coconut source)
            return func(_info(signal))  #269 (line in Coconut source)
        return IO.__pure__(())  #270 (line in Coconut source)


else:  #265 (line in Coconut source)
    @_coconut_tco  #265 (line in Coconut source)
    @_coconut_match_params('1 handler, signal', {"handler": 'Handler', "signal": 'int', "return": 'IO[T.Any]'})  #265 (line in Coconut source)
    def _action_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #265 (line in Coconut source)
        """What a handler does about a signal."""  #265 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #265 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #265 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #265 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #265 (line in Coconut source)
        if not _coconut_match_check_0:  #268 (line in Coconut source)
            if _coconut_match_args_len == 2:  #268 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #268 (line in Coconut source)
                if not _coconut_match_kwargs:  #268 (line in Coconut source)
                    _coconut_match_check_0 = True  #268 (line in Coconut source)
            if _coconut_match_check_0:  #268 (line in Coconut source)
                _coconut_match_check_0 = False  #268 (line in Coconut source)
                if not _coconut_match_check_0:  #268 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Catch):  #268 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Catch and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, Catch, 'Catch', 1)  #268 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #268 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_1[0]  #268 (line in Coconut source)
                            _coconut_match_check_0 = True  #268 (line in Coconut source)
                    if _coconut_match_check_0:  #268 (line in Coconut source)
                        action = _coconut_match_set_name_action  #268 (line in Coconut source)

                if not _coconut_match_check_0:  #268 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0  #268 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, CatchOnce):  #268 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is CatchOnce and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, CatchOnce, 'CatchOnce', 1)  #268 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #268 (line in Coconut source)
                            _coconut_match_set_name_action = _coconut_match_temp_3[0]  #268 (line in Coconut source)
                            _coconut_match_check_0 = True  #268 (line in Coconut source)
                    if _coconut_match_check_0:  #268 (line in Coconut source)
                        action = _coconut_match_set_name_action  #268 (line in Coconut source)

            if _coconut_match_check_0:  #268 (line in Coconut source)

                return action  #268 (line in Coconut source)

        if not _coconut_match_check_0:  #269 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #269 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("signal" in _coconut_match_kwargs)):  #269 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #269 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("signal")  #269 (line in Coconut source)
                _coconut_match_set_name_signal = _coconut_match_temp_5  #269 (line in Coconut source)
                if not _coconut_match_kwargs:  #269 (line in Coconut source)
                    _coconut_match_check_0 = True  #269 (line in Coconut source)
            if _coconut_match_check_0:  #269 (line in Coconut source)
                _coconut_match_check_0 = False  #269 (line in Coconut source)
                if not _coconut_match_check_0:  #269 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, CatchInfo):  #269 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is CatchInfo and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, CatchInfo, 'CatchInfo', 1)  #269 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #269 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_6[0]  #269 (line in Coconut source)
                            _coconut_match_check_0 = True  #269 (line in Coconut source)
                    if _coconut_match_check_0:  #269 (line in Coconut source)
                        func = _coconut_match_set_name_func  #269 (line in Coconut source)

                if not _coconut_match_check_0:  #269 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_4  #269 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_7, CatchInfoOnce):  #269 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is CatchInfoOnce and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, CatchInfoOnce, 'CatchInfoOnce', 1)  #269 (line in Coconut source)
                        if _coconut_match_temp_8 is not None:  #269 (line in Coconut source)
                            _coconut_match_set_name_func = _coconut_match_temp_8[0]  #269 (line in Coconut source)
                            _coconut_match_check_0 = True  #269 (line in Coconut source)
                    if _coconut_match_check_0:  #269 (line in Coconut source)
                        func = _coconut_match_set_name_func  #269 (line in Coconut source)

            if _coconut_match_check_0:  #269 (line in Coconut source)
                signal = _coconut_match_set_name_signal  #269 (line in Coconut source)

                return _coconut_tail_call_of(func)(_info(signal))  #269 (line in Coconut source)

        if not _coconut_match_check_0:  #270 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #270 (line in Coconut source)
            if _coconut_match_args_len == 2:  #270 (line in Coconut source)
                if not _coconut_match_kwargs:  #270 (line in Coconut source)
                    _coconut_match_check_0 = True  #270 (line in Coconut source)
            if _coconut_match_check_0:  #270 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #270 (line in Coconut source)



        if _coconut_match_check_0 is False:  #265 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _action_of', _coconut_match_args, _coconut_match_kwargs)  #265 (line in Coconut source)




class _Caught(_coconut.NamedTuple("_Caught", [("handler", 'Handler')])):  #273 (line in Coconut source)
    """The function that Python calls for a handler of ours."""  #274 (line in Coconut source)

    __slots__ = ()  #273 (line in Coconut source)
    _coconut_is_data = True  #273 (line in Coconut source)
    __match_args__ = ('handler',)  #273 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #273 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #273 (line in Coconut source)
    def __eq__(self, other):  #273 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #273 (line in Coconut source)
    def __hash__(self):  #273 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #273 (line in Coconut source)
        handler: Handler  #273 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #273 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #273 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #273 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #273 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #273 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handler,) = _coconut.data_field_getters(1)  #273 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #273 (line in Coconut source)

    def __call__(self, signal: int, _frame: T.Any) -> None:  #276 (line in Coconut source)
        if (_coconut.isinstance)(self.handler, (CatchOnce, CatchInfoOnce)):  #277 (line in Coconut source)
            _signal.signal(signal, _signal.SIG_DFL)  #278 (line in Coconut source)
        _arrived[0] += 1  # NOQA (Python calls these in one thread)  #279 (line in Coconut source)
        if signal != sigCHLD or _wanted():  #280 (line in Coconut source)
            _running["actions"].put(_action_of(self.handler, signal))  #281 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handler',))  #281 (line in Coconut source)

if TYPE_CHECKING:  #284 (line in Coconut source)
    def _to_python(handler: Handler) -> T.Any:  #284 (line in Coconut source)

        if _coconut.isinstance(handler, Default):  #286 (line in Coconut source)
            return _signal.SIG_DFL  #286 (line in Coconut source)
        if _coconut.isinstance(handler, Ignore):  #287 (line in Coconut source)
            return _signal.SIG_IGN  #287 (line in Coconut source)
        if _coconut.isinstance(handler, CatchPython):  #288 (line in Coconut source)
            function = handler.function  #288 (line in Coconut source)
            return function  #288 (line in Coconut source)
        return _Caught(handler)  #289 (line in Coconut source)


else:  #284 (line in Coconut source)
    @_coconut_match_params('0 handler', {"handler": 'Handler', "return": 'T.Any'})  #284 (line in Coconut source)
    def _to_python(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #284 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #284 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #284 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #284 (line in Coconut source)
        if not _coconut_match_check_1:  #286 (line in Coconut source)
            if _coconut_match_args_len == 1:  #286 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #286 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Default):  #286 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is Default and _coconut.len(_coconut_match_temp_9) == 0 else _coconut_match_data_fields(_coconut_match_temp_9, Default, 'Default', 0)  #286 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #286 (line in Coconut source)
                        if not _coconut_match_kwargs:  #286 (line in Coconut source)
                            _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)

                return _signal.SIG_DFL  #286 (line in Coconut source)

        if not _coconut_match_check_1:  #287 (line in Coconut source)
            if _coconut_match_args_len == 1:  #287 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, Ignore):  #287 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is Ignore and _coconut.len(_coconut_match_temp_11) == 0 else _coconut_match_data_fields(_coconut_match_temp_11, Ignore, 'Ignore', 0)  #287 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_1 = True  #287 (line in Coconut source)
            if _coconut_match_check_1:  #287 (line in Coconut source)

                return _signal.SIG_IGN  #287 (line in Coconut source)

        if not _coconut_match_check_1:  #288 (line in Coconut source)
            if _coconut_match_args_len == 1:  #288 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #288 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, CatchPython):  #288 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is CatchPython and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, CatchPython, 'CatchPython', 1)  #288 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #288 (line in Coconut source)
                        _coconut_match_set_name_function = _coconut_match_temp_14[0]  #288 (line in Coconut source)
                        if not _coconut_match_kwargs:  #288 (line in Coconut source)
                            _coconut_match_check_1 = True  #288 (line in Coconut source)
            if _coconut_match_check_1:  #288 (line in Coconut source)
                function = _coconut_match_set_name_function  #288 (line in Coconut source)

                return function  #288 (line in Coconut source)

        if not _coconut_match_check_1:  #289 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("handler" in _coconut_match_kwargs)):  #289 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("handler")  #289 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_15  #289 (line in Coconut source)
                if not _coconut_match_kwargs:  #289 (line in Coconut source)
                    _coconut_match_check_1 = True  #289 (line in Coconut source)
            if _coconut_match_check_1:  #289 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #289 (line in Coconut source)

                return _Caught(handler)  #289 (line in Coconut source)



        if _coconut_match_check_1 is False:  #284 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_python', _coconut_match_args, _coconut_match_kwargs)  #284 (line in Coconut source)




if TYPE_CHECKING:  #292 (line in Coconut source)
    def _from_python(function: T.Any) -> Handler:  #292 (line in Coconut source)

        if _coconut.isinstance(function, _Caught):  #294 (line in Coconut source)
            handler = function.handler  #294 (line in Coconut source)
            return handler  #294 (line in Coconut source)
        if function is None:  #295 (line in Coconut source)
            return Default()  #295 (line in Coconut source)
        _coconut_case_function_0 = function  #296 (line in Coconut source)
        if _coconut_case_function_0 == _signal.SIG_DFL:  #296 (line in Coconut source)
            return Default()  #296 (line in Coconut source)
        _coconut_case_function_1 = function  #297 (line in Coconut source)
        if _coconut_case_function_1 == _signal.SIG_IGN:  #297 (line in Coconut source)
            return Ignore()  #297 (line in Coconut source)
        return CatchPython(function)  #298 (line in Coconut source)


else:  #292 (line in Coconut source)
    @_coconut_match_params('0 function', {"function": 'T.Any', "return": 'Handler'})  #292 (line in Coconut source)
    def _from_python(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #292 (line in Coconut source)
        if not _coconut_match_check_2:  #294 (line in Coconut source)
            if _coconut_match_args_len == 1:  #294 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, _Caught):  #294 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is _Caught and _coconut.len(_coconut_match_temp_16) == 1 else _coconut_match_data_fields(_coconut_match_temp_16, _Caught, '_Caught', 1)  #294 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #294 (line in Coconut source)
                        _coconut_match_set_name_handler = _coconut_match_temp_17[0]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_2 = True  #294 (line in Coconut source)
            if _coconut_match_check_2:  #294 (line in Coconut source)
                handler = _coconut_match_set_name_handler  #294 (line in Coconut source)

                return handler  #294 (line in Coconut source)

        if not _coconut_match_check_2:  #295 (line in Coconut source)
            if _coconut_match_args_len == 1:  #295 (line in Coconut source)
                if _coconut_match_args[0] is None:  #295 (line in Coconut source)
                    if not _coconut_match_kwargs:  #295 (line in Coconut source)
                        _coconut_match_check_2 = True  #295 (line in Coconut source)
            if _coconut_match_check_2:  #295 (line in Coconut source)

                return Default()  #295 (line in Coconut source)

        if not _coconut_match_check_2:  #296 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #296 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("function" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("function")  #296 (line in Coconut source)
                _coconut_match_set_name_function = _coconut_match_temp_18  #296 (line in Coconut source)
                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                    _coconut_match_check_2 = True  #296 (line in Coconut source)
            if _coconut_match_check_2:  #296 (line in Coconut source)
                function = _coconut_match_set_name_function  #296 (line in Coconut source)
                if function == _signal.SIG_DFL:  #296 (line in Coconut source)

                    return Default()  #296 (line in Coconut source)
                else:  #296 (line in Coconut source)
                    _coconut_match_check_2 = False  #296 (line in Coconut source)

        if not _coconut_match_check_2:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("function" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("function")  #297 (line in Coconut source)
                _coconut_match_set_name_function = _coconut_match_temp_19  #297 (line in Coconut source)
                if not _coconut_match_kwargs:  #297 (line in Coconut source)
                    _coconut_match_check_2 = True  #297 (line in Coconut source)
            if _coconut_match_check_2:  #297 (line in Coconut source)
                function = _coconut_match_set_name_function  #297 (line in Coconut source)
                if function == _signal.SIG_IGN:  #297 (line in Coconut source)

                    return Ignore()  #297 (line in Coconut source)
                else:  #297 (line in Coconut source)
                    _coconut_match_check_2 = False  #297 (line in Coconut source)

        if not _coconut_match_check_2:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("function" in _coconut_match_kwargs)):  #298 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("function")  #298 (line in Coconut source)
                _coconut_match_set_name_function = _coconut_match_temp_20  #298 (line in Coconut source)
                if not _coconut_match_kwargs:  #298 (line in Coconut source)
                    _coconut_match_check_2 = True  #298 (line in Coconut source)
            if _coconut_match_check_2:  #298 (line in Coconut source)
                function = _coconut_match_set_name_function  #298 (line in Coconut source)

                return CatchPython(function)  #298 (line in Coconut source)



        if _coconut_match_check_2 is False:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_python', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




@_coconut_tco  #301 (line in Coconut source)
def _install(signal: int, handler: Handler) -> Handler:  #301 (line in Coconut source)
    if _threading.current_thread() is not _threading.main_thread():  #302 (line in Coconut source)
        raise ioeSetErrorString(  #303 (line in Coconut source)
            mkIOError(IllegalOperation(), "installHandler", nothing, nothing),  #304 (line in Coconut source)
            "only Python's main thread can do that")  #305 (line in Coconut source)
    function = _to_python(handler)  #307 (line in Coconut source)
    if (_coconut.isinstance)(function, _Caught) and not _running:  #308 (line in Coconut source)
        _start_running()  #309 (line in Coconut source)
    return _coconut_tail_call_of(_from_python)(_signal.signal(signal, function))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_install)  #301 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def installHandler(  #313 (line in Coconut source)
    signal: int,  #314 (line in Coconut source)
    handler: Handler,  #315 (line in Coconut source)
    _blocked: Maybe[_coconut.typing.Iterable[int]]  #316 (line in Coconut source)
    ) -> IO[Handler]:  #317 (line in Coconut source)
    """
    installHandler :: Signal -> Handler -> Maybe SignalSet -> IO Handler
    -- decides what to do about a signal from now on, and returns what it was;
    --  the signals to block meanwhile make no difference, as in GHC
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(system_call)("installHandler", lambda: _install(signal, handler))  #323 (line in Coconut source)


# What's known about a signal:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(installHandler)  #313 (line in Coconut source)


if TYPE_CHECKING:  #329 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    def _child_status(code: int, status: int) -> ProcessStatus:  #329 (line in Coconut source)
        """How a child changed, from waitid's code and status."""  #329 (line in Coconut source)

        if code == _os.CLD_EXITED:  #332 (line in Coconut source)
            return Exited(exit_code(status))  #332 (line in Coconut source)
        if code == _os.CLD_KILLED:  #333 (line in Coconut source)
            return Terminated(status, False)  #333 (line in Coconut source)
        if code == _os.CLD_DUMPED:  #334 (line in Coconut source)
            return Terminated(status, True)  #334 (line in Coconut source)
        return Stopped(status)  #335 (line in Coconut source)


else:  #329 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    @_coconut_match_params('0 code, status', {"code": 'int', "status": 'int', "return": 'ProcessStatus'})  #329 (line in Coconut source)
    def _child_status(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #329 (line in Coconut source)
        """How a child changed, from waitid's code and status."""  #329 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #329 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #329 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #329 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #329 (line in Coconut source)
        if not _coconut_match_check_3:  #332 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #332 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #332 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #332 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_21  #332 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_22  #332 (line in Coconut source)
                if not _coconut_match_kwargs:  #332 (line in Coconut source)
                    _coconut_match_check_3 = True  #332 (line in Coconut source)
            if _coconut_match_check_3:  #332 (line in Coconut source)
                code = _coconut_match_set_name_code  #332 (line in Coconut source)
                status = _coconut_match_set_name_status  #332 (line in Coconut source)
                if code == _os.CLD_EXITED:  #332 (line in Coconut source)

                    return _coconut_tail_call_of(Exited)(exit_code(status))  #332 (line in Coconut source)
                else:  #332 (line in Coconut source)
                    _coconut_match_check_3 = False  #332 (line in Coconut source)

        if not _coconut_match_check_3:  #333 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #333 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #333 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #333 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_23  #333 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_24  #333 (line in Coconut source)
                if not _coconut_match_kwargs:  #333 (line in Coconut source)
                    _coconut_match_check_3 = True  #333 (line in Coconut source)
            if _coconut_match_check_3:  #333 (line in Coconut source)
                code = _coconut_match_set_name_code  #333 (line in Coconut source)
                status = _coconut_match_set_name_status  #333 (line in Coconut source)
                if code == _os.CLD_KILLED:  #333 (line in Coconut source)

                    return _coconut_tail_call_of(Terminated)(status, False)  #333 (line in Coconut source)
                else:  #333 (line in Coconut source)
                    _coconut_match_check_3 = False  #333 (line in Coconut source)

        if not _coconut_match_check_3:  #334 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #334 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("code" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #334 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("code")  #334 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #334 (line in Coconut source)
                _coconut_match_set_name_code = _coconut_match_temp_25  #334 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_26  #334 (line in Coconut source)
                if not _coconut_match_kwargs:  #334 (line in Coconut source)
                    _coconut_match_check_3 = True  #334 (line in Coconut source)
            if _coconut_match_check_3:  #334 (line in Coconut source)
                code = _coconut_match_set_name_code  #334 (line in Coconut source)
                status = _coconut_match_set_name_status  #334 (line in Coconut source)
                if code == _os.CLD_DUMPED:  #334 (line in Coconut source)

                    return _coconut_tail_call_of(Terminated)(status, True)  #334 (line in Coconut source)
                else:  #334 (line in Coconut source)
                    _coconut_match_check_3 = False  #334 (line in Coconut source)

        if not _coconut_match_check_3:  #335 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #335 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("status" in _coconut_match_kwargs)):  #335 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("status")  #335 (line in Coconut source)
                _coconut_match_set_name_status = _coconut_match_temp_27  #335 (line in Coconut source)
                if not _coconut_match_kwargs:  #335 (line in Coconut source)
                    _coconut_match_check_3 = True  #335 (line in Coconut source)
            if _coconut_match_check_3:  #335 (line in Coconut source)
                status = _coconut_match_set_name_status  #335 (line in Coconut source)

                return _coconut_tail_call_of(Stopped)(status)  #335 (line in Coconut source)



        if _coconut_match_check_3 is False:  #329 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _child_status', _coconut_match_args, _coconut_match_kwargs)  #329 (line in Coconut source)




def _changed_child(kinds: int) -> T.Any:  #338 (line in Coconut source)
    """A child that changed, which can still be waited for, or None."""  #339 (line in Coconut source)
    try:  #340 (line in Coconut source)
        return _os.waitid(_os.P_ALL, 0, kinds | _os.WNOHANG | _os.WNOWAIT)  #341 (line in Coconut source)
    except (AttributeError, OSError):  # (macOS has no waitid in older Pythons)  #342 (line in Coconut source)
        return None  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_changed_child)  #338 (line in Coconut source)


if TYPE_CHECKING:  #346 (line in Coconut source)
    def _info(signal: int) -> SignalInfo:  #346 (line in Coconut source)

        if signal == sigCHLD:  #348 (line in Coconut source)
            _coconut_where_child_0 = _changed_child(_os.WEXITED | _os.WSTOPPED)  #359 (line in Coconut source)
            return (SignalInfo(  #349 (line in Coconut source)
                    signal,  #350 (line in Coconut source)
                    0,  #351 (line in Coconut source)
                    NoSignalSpecificInfo() if _coconut_where_child_0 is None else SigChldInfo(  #352 (line in Coconut source)
                        _coconut_where_child_0.si_pid,  #353 (line in Coconut source)
                        _coconut_where_child_0.si_uid,  #354 (line in Coconut source)
                        _child_status(_coconut_where_child_0.si_code, _coconut_where_child_0.si_status))))  #355 (line in Coconut source)

        return SignalInfo(signal, 0, NoSignalSpecificInfo())  #360 (line in Coconut source)


#: whether handlers of sigCHLD are told about children that stop, too
else:  #346 (line in Coconut source)
    @_coconut_match_params('0 signal', {"signal": 'int', "return": 'SignalInfo'})  #346 (line in Coconut source)
    def _info(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #346 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #346 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #346 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #346 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #346 (line in Coconut source)
        if not _coconut_match_check_4:  #348 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #348 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("signal" in _coconut_match_kwargs)):  #348 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("signal")  #348 (line in Coconut source)
                _coconut_match_set_name_signal = _coconut_match_temp_28  #348 (line in Coconut source)
                if not _coconut_match_kwargs:  #348 (line in Coconut source)
                    _coconut_match_check_4 = True  #348 (line in Coconut source)
            if _coconut_match_check_4:  #348 (line in Coconut source)
                signal = _coconut_match_set_name_signal  #348 (line in Coconut source)
                if signal == sigCHLD:  #348 (line in Coconut source)

                    _coconut_where_child_0 = _changed_child(_os.WEXITED | _os.WSTOPPED)  #359 (line in Coconut source)
                    return (SignalInfo(  #349 (line in Coconut source)
                            signal,  #350 (line in Coconut source)
                            0,  #351 (line in Coconut source)
                            NoSignalSpecificInfo() if _coconut_where_child_0 is None else SigChldInfo(  #352 (line in Coconut source)
                                _coconut_where_child_0.si_pid,  #353 (line in Coconut source)
                                _coconut_where_child_0.si_uid,  #354 (line in Coconut source)
                                _child_status(_coconut_where_child_0.si_code, _coconut_where_child_0.si_status))))  #355 (line in Coconut source)

                else:  #348 (line in Coconut source)
                    _coconut_match_check_4 = False  #348 (line in Coconut source)

        if not _coconut_match_check_4:  #360 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #360 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("signal" in _coconut_match_kwargs)):  #360 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("signal")  #360 (line in Coconut source)
                _coconut_match_set_name_signal = _coconut_match_temp_29  #360 (line in Coconut source)
                if not _coconut_match_kwargs:  #360 (line in Coconut source)
                    _coconut_match_check_4 = True  #360 (line in Coconut source)
            if _coconut_match_check_4:  #360 (line in Coconut source)
                signal = _coconut_match_set_name_signal  #360 (line in Coconut source)

                return SignalInfo(signal, 0, NoSignalSpecificInfo())  #360 (line in Coconut source)




        if _coconut_match_check_4 is False:  #346 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _info', _coconut_match_args, _coconut_match_kwargs)  #346 (line in Coconut source)




_stopped_children: T.List[bool] = [True,]  #364 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #364 (line in Coconut source)


def _wanted() -> bool:  #367 (line in Coconut source)
    return (_stopped_children[0]  #368 (line in Coconut source)
        or _changed_child(_os.WEXITED) is not None  #369 (line in Coconut source)
        or _changed_child(_os.WSTOPPED) is None)  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_wanted)  #367 (line in Coconut source)


def _set_stopped_children(flag: bool) -> bool:  #374 (line in Coconut source)
    before = _stopped_children[0]  #375 (line in Coconut source)
    _stopped_children[0] = flag  # NOQA (it's the whole process's)  #376 (line in Coconut source)
    return before  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_stopped_children)  #374 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def setStoppedChildFlag(flag: bool) -> IO[bool]:  #380 (line in Coconut source)
    """
    setStoppedChildFlag :: Bool -> IO Bool
    -- whether handlers of processStatusChanged run when a child stops, rather
    --  than only when one ends; returns what it was, which starts as True
    """  #385 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_set_stopped_children, flag))  #386 (line in Coconut source)


#: queryStoppedChildFlag :: IO Bool
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setStoppedChildFlag)  #380 (line in Coconut source)


queryStoppedChildFlag: IO[bool] = IO(lambda: _stopped_children[0])  #390 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #390 (line in Coconut source)


# Sets of signals:

#: a set of signals is a frozenset
if TYPE_CHECKING:  #396 (line in Coconut source)
    SignalSet = _coconut.TypeAliasType("SignalSet", 'T.FrozenSet[int]')  # type: _coconut.typing.TypeAlias  #396 (line in Coconut source)
else:  #396 (line in Coconut source)
    SignalSet = _coconut_type_alias('SignalSet', 'T.FrozenSet[int]', _coconut.globals())  #396 (line in Coconut source)


#: emptySignalSet :: SignalSet
emptySignalSet: T.FrozenSet[int] = _coconut.frozenset()  #399 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #399 (line in Coconut source)

#: fullSignalSet :: SignalSet
fullSignalSet: T.FrozenSet[int] = frozenset(_coconut.map(int, _signal.valid_signals()))  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #402 (line in Coconut source)

#: reservedSignals :: SignalSet
#: -- the ones that the language itself uses: Python has none
reservedSignals: T.FrozenSet[int] = _coconut.frozenset()  #406 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #406 (line in Coconut source)


def addSignal(signal: int, signals: T.FrozenSet[int]) -> T.FrozenSet[int]:  #409 (line in Coconut source)
    """
    addSignal :: Signal -> SignalSet -> SignalSet
    """  #412 (line in Coconut source)
    return signals | _coconut.frozenset([signal])  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addSignal)  #409 (line in Coconut source)


def deleteSignal(signal: int, signals: T.FrozenSet[int]) -> T.FrozenSet[int]:  #416 (line in Coconut source)
    """
    deleteSignal :: Signal -> SignalSet -> SignalSet
    """  #419 (line in Coconut source)
    return signals - _coconut.frozenset([signal])  #420 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(deleteSignal)  #416 (line in Coconut source)


def inSignalSet(signal: int, signals: T.FrozenSet[int]) -> bool:  #423 (line in Coconut source)
    """
    inSignalSet :: Signal -> SignalSet -> Bool
    """  #426 (line in Coconut source)
    return signal in signals  #427 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(inSignalSet)  #423 (line in Coconut source)


def _numbers(signals: T.Any) -> T.FrozenSet[int]:  #430 (line in Coconut source)
    return frozenset(_coconut.map(int, signals))  #430 (line in Coconut source)


#: getSignalMask :: IO SignalSet
#: -- the signals that wait as long as they're blocked in this thread
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_numbers)  #430 (line in Coconut source)


getSignalMask: IO[T.FrozenSet[int]] = system_call(  #435 (line in Coconut source)
    "getSignalMask", lambda: _numbers(_signal.pthread_sigmask(_signal.SIG_BLOCK, ())))  #436 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals()  #435 (line in Coconut source)
    , _coconut.globals())  #436 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def setSignalMask(signals: T.FrozenSet[int]) -> IO[Unit]:  #440 (line in Coconut source)
    """
    setSignalMask :: SignalSet -> IO ()
    """  #443 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)(  #444 (line in Coconut source)
        "setSignalMask", lambda: _signal.pthread_sigmask(_signal.SIG_SETMASK, signals))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSignalMask)  #440 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def blockSignals(signals: T.FrozenSet[int]) -> IO[Unit]:  #449 (line in Coconut source)
    """
    blockSignals :: SignalSet -> IO ()
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)(  #453 (line in Coconut source)
        "blockSignals", lambda: _signal.pthread_sigmask(_signal.SIG_BLOCK, signals))  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(blockSignals)  #449 (line in Coconut source)


@_coconut_tco  #458 (line in Coconut source)
def unblockSignals(signals: T.FrozenSet[int]) -> IO[Unit]:  #458 (line in Coconut source)
    """
    unblockSignals :: SignalSet -> IO ()
    """  #461 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)(  #462 (line in Coconut source)
        "unblockSignals", lambda: _signal.pthread_sigmask(_signal.SIG_UNBLOCK, signals))  #463 (line in Coconut source)


#: getPendingSignals :: IO SignalSet
#: -- the signals that have come while they're blocked
if not TYPE_CHECKING: _coconut_lazy_annotate_def(unblockSignals)  #458 (line in Coconut source)


getPendingSignals: IO[T.FrozenSet[int]] = system_call(  #469 (line in Coconut source)
    "getPendingSignals", lambda: _numbers(_signal.sigpending()))  #470 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #469 (line in Coconut source)


def _await(signals: Maybe[T.FrozenSet[int]]) -> None:  #474 (line in Coconut source)
    arrived = _arrived[0]  #475 (line in Coconut source)
    before = _signal.pthread_sigmask(_signal.SIG_BLOCK, ())  #476 (line in Coconut source)
    try:  #477 (line in Coconut source)
        _signal.pthread_sigmask(_signal.SIG_SETMASK, fromMaybe(before, signals))  #478 (line in Coconut source)
        while _arrived[0] == arrived:  #479 (line in Coconut source)
            _interruptible_point()  #480 (line in Coconut source)
            _time.sleep(0.005)  #481 (line in Coconut source)
    finally:  #482 (line in Coconut source)
        _signal.pthread_sigmask(_signal.SIG_SETMASK, before)  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_await)  #474 (line in Coconut source)


@_coconut_tco  #486 (line in Coconut source)
def awaitSignal(signals: Maybe[T.FrozenSet[int]]) -> IO[Unit]:  #486 (line in Coconut source)
    """
    awaitSignal :: Maybe SignalSet -> IO ()
    -- blocks the signals in the set instead of those that are blocked now,
    --  until a signal comes for which there's a handler
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(system_call_)("awaitSignal", lambda: _await(signals))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(awaitSignal)  #486 (line in Coconut source)


__all__ = [  #495 (line in Coconut source)
    "addSignal",  #496 (line in Coconut source)
    "awaitSignal",  #497 (line in Coconut source)
    "backgroundRead",  #498 (line in Coconut source)
    "backgroundWrite",  #499 (line in Coconut source)
    "badSystemCall",  #500 (line in Coconut source)
    "blockSignals",  #501 (line in Coconut source)
    "breakpointTrap",  #502 (line in Coconut source)
    "busError",  #503 (line in Coconut source)
    "Catch",  #504 (line in Coconut source)
    "CatchInfo",  #505 (line in Coconut source)
    "CatchInfoOnce",  #506 (line in Coconut source)
    "CatchOnce",  #507 (line in Coconut source)
    "CatchPython",  #508 (line in Coconut source)
    "continueProcess",  #509 (line in Coconut source)
    "cpuTimeLimitExceeded",  #510 (line in Coconut source)
    "Default",  #511 (line in Coconut source)
    "deleteSignal",  #512 (line in Coconut source)
    "emptySignalSet",  #513 (line in Coconut source)
    "fileSizeLimitExceeded",  #514 (line in Coconut source)
    "floatingPointException",  #515 (line in Coconut source)
    "fullSignalSet",  #516 (line in Coconut source)
    "getPendingSignals",  #517 (line in Coconut source)
    "getSignalMask",  #518 (line in Coconut source)
    "Handler",  #519 (line in Coconut source)
    "Ignore",  #520 (line in Coconut source)
    "illegalInstruction",  #521 (line in Coconut source)
    "inSignalSet",  #522 (line in Coconut source)
    "installHandler",  #523 (line in Coconut source)
    "internalAbort",  #524 (line in Coconut source)
    "keyboardSignal",  #525 (line in Coconut source)
    "keyboardStop",  #526 (line in Coconut source)
    "keyboardTermination",  #527 (line in Coconut source)
    "killProcess",  #528 (line in Coconut source)
    "lostConnection",  #529 (line in Coconut source)
    "NoSignalSpecificInfo",  #530 (line in Coconut source)
    "nullSignal",  #531 (line in Coconut source)
    "openEndedPipe",  #532 (line in Coconut source)
    "pollableEvent",  #533 (line in Coconut source)
    "processStatusChanged",  #534 (line in Coconut source)
    "profilingTimerExpired",  #535 (line in Coconut source)
    "queryStoppedChildFlag",  #536 (line in Coconut source)
    "raiseSignal",  #537 (line in Coconut source)
    "realTimeAlarm",  #538 (line in Coconut source)
    "reservedSignals",  #539 (line in Coconut source)
    "scheduleAlarm",  #540 (line in Coconut source)
    "segmentationViolation",  #541 (line in Coconut source)
    "setSignalMask",  #542 (line in Coconut source)
    "setStoppedChildFlag",  #543 (line in Coconut source)
    "sigABRT",  #544 (line in Coconut source)
    "sigALRM",  #545 (line in Coconut source)
    "sigBUS",  #546 (line in Coconut source)
    "sigCHLD",  #547 (line in Coconut source)
    "SigChldInfo",  #548 (line in Coconut source)
    "sigCONT",  #549 (line in Coconut source)
    "sigFPE",  #550 (line in Coconut source)
    "sigHUP",  #551 (line in Coconut source)
    "sigILL",  #552 (line in Coconut source)
    "sigINT",  #553 (line in Coconut source)
    "sigKILL",  #554 (line in Coconut source)
    "Signal",  #555 (line in Coconut source)
    "SignalInfo",  #556 (line in Coconut source)
    "signalProcess",  #557 (line in Coconut source)
    "signalProcessGroup",  #558 (line in Coconut source)
    "SignalSet",  #559 (line in Coconut source)
    "SignalSpecificInfo",  #560 (line in Coconut source)
    "sigPIPE",  #561 (line in Coconut source)
    "sigPOLL",  #562 (line in Coconut source)
    "sigPROF",  #563 (line in Coconut source)
    "sigQUIT",  #564 (line in Coconut source)
    "sigSEGV",  #565 (line in Coconut source)
    "sigSTOP",  #566 (line in Coconut source)
    "sigSYS",  #567 (line in Coconut source)
    "sigTERM",  #568 (line in Coconut source)
    "sigTRAP",  #569 (line in Coconut source)
    "sigTSTP",  #570 (line in Coconut source)
    "sigTTIN",  #571 (line in Coconut source)
    "sigTTOU",  #572 (line in Coconut source)
    "sigURG",  #573 (line in Coconut source)
    "sigUSR1",  #574 (line in Coconut source)
    "sigUSR2",  #575 (line in Coconut source)
    "sigVTALRM",  #576 (line in Coconut source)
    "sigXCPU",  #577 (line in Coconut source)
    "sigXFSZ",  #578 (line in Coconut source)
    "softwareStop",  #579 (line in Coconut source)
    "softwareTermination",  #580 (line in Coconut source)
    "unblockSignals",  #581 (line in Coconut source)
    "urgentDataAvailable",  #582 (line in Coconut source)
    "userDefinedSignal1",  #583 (line in Coconut source)
    "userDefinedSignal2",  #584 (line in Coconut source)
    "virtualTimerExpired"]  #585 (line in Coconut source)
