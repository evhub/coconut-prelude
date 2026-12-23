#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6edb97eb

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../../../../prelude-source/Graphics/Vty/Platform/Unix/Input/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Graphics.Vty.Platform.Unix.Input: a thread that reads what the terminal
sends, and the settings that it needs for that.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))))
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



import os as _os  #6 (line in Coconut source)
import select as _select  #7 (line in Coconut source)
import signal as _signal  #8 (line in Coconut source)
import threading as _threading  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import newTChanIO  #14 (line in Coconut source)
from prelude.Control.Concurrent.STM.TChan import writeTChan  #14 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #15 (line in Coconut source)
from prelude.Graphics.Vty.Config import VtyUserConfig  #16 (line in Coconut source)
from prelude.Graphics.Vty.Input import Input  #17 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import ClassifyMap  #18 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import Event  #18 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import InputEvent  #18 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import InternalEvent  #18 (line in Coconut source)
from prelude.Graphics.Vty.Input.Events import ResumeAfterInterrupt  #18 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Classify import Classifying  #19 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Classify import classify  #19 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Classify import classifyBlock  #19 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Classify import nothingRead  #19 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Input.Terminfo import classifyMapForTerm  #20 (line in Coconut source)
from prelude.Graphics.Vty.Platform.Unix.Settings import UnixSettings  #21 (line in Coconut source)
from prelude.System.Console.Terminfo.Base import setupTerm  #22 (line in Coconut source)

try:  #24 (line in Coconut source)
    import termios as _termios  #25 (line in Coconut source)
except ImportError:  #26 (line in Coconut source)
    _termios = T.cast(T.Any, None)  # (there isn't one on Windows)  #27 (line in Coconut source)


@_coconut_tco  #30 (line in Coconut source)
def attributeControl(fd: int) -> IO[(_coconut.typing.Tuple[IO[Unit], IO[Unit]])]:  #30 (line in Coconut source)
    """
    attributeControl :: Fd -> IO (IO (), IO ())
    -- to read each key as it's pressed, without it being shown; and to go
    --  back to how it was
    """  #35 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _attribute_control(fd))  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attributeControl)  #30 (line in Coconut source)


def _attribute_control(fd: int) -> (_coconut.typing.Tuple[IO[Unit], IO[Unit]]):  #39 (line in Coconut source)
    before = _termios.tcgetattr(fd)  #40 (line in Coconut source)
    iflag, oflag, cflag, lflag, ispeed, ospeed, chars = before  #41 (line in Coconut source)
    raw = [  #42 (line in Coconut source)
        iflag & ~_termios.IXON | _termios.ICRNL,  #43 (line in Coconut source)
        oflag,  #44 (line in Coconut source)
        cflag,  #45 (line in Coconut source)
        lflag & ~(_termios.ISIG | _termios.ECHO | _termios.ICANON | _termios.IEXTEN),  #46 (line in Coconut source)
        ispeed,  #47 (line in Coconut source)
        ospeed,  #48 (line in Coconut source)
        [1 if n == _termios.VMIN else 0 if n == _termios.VTIME else c for n, c in enumerate(chars)]]  #49 (line in Coconut source)
    return _setting(fd, raw), _setting(fd, before)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_attribute_control)  #39 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _setting(fd: int, attributes: T.Any) -> IO[Unit]:  #54 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: _termios.tcsetattr(fd, _termios.TCSANOW, attributes)).__fmap__)(const(()))  #55 (line in Coconut source)


# Signals only write a byte to a pipe, which the thread that reads the
#  terminal waits for too, since a handler can interrupt anything.

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_setting)  #54 (line in Coconut source)


_resized = b"r"  #61 (line in Coconut source)
_finished = b"q"  #62 (line in Coconut source)


def _handle_signals(tell: _coconut.typing.Callable[[bytes], T.Any]) -> _coconut.typing.Callable[[], T.Any]:  #65 (line in Coconut source)
    """Says when the window changes and when the program is resumed, until what this gives is called."""  #66 (line in Coconut source)
# (Python only lets the main thread have handlers)
    signals = [  #68 (line in Coconut source)
        s for s in (getattr(_signal, "SIGWINCH", None), getattr(_signal, "SIGCONT", None)) if s is not None  #69 (line in Coconut source)
        ] if _threading.current_thread() is _threading.main_thread() else []  #70 (line in Coconut source)
    before = [(s, _signal.signal(s, lambda _signum, _frame: tell(_resized))) for s in signals]  #71 (line in Coconut source)
    return lambda: consume((_signal.signal(s, handler or _signal.SIG_DFL) for s, handler in before))  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handle_signals)  #65 (line in Coconut source)


def _read_events(  #75 (line in Coconut source)
    fd: int, told: int, classifier: T.Any, set_attributes: IO[Unit], emit: _coconut.typing.Callable[[InternalEvent], None], log: _coconut.typing.Callable[[str], None]  #76 (line in Coconut source)
    ) -> None:  #77 (line in Coconut source)
    """Reads until it's told to stop, or there's nothing more to read."""  #78 (line in Coconut source)

    def handle(event: Event) -> None:  #80 (line in Coconut source)
        log(f"parsed event: {event!r}")  #81 (line in Coconut source)
        emit(InputEvent(event))  #82 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handle, None, lambda: {"Event": lambda: Event})  #80 (line in Coconut source)


    @_coconut_tco  #84 (line in Coconut source)
    def go(before: Classifying) -> None:  #84 (line in Coconut source)
        while True:  #84 (line in Coconut source)
            ready, _, _ = _select.select([fd, told], [], [])  #85 (line in Coconut source)
            signals = _os.read(told, 1024) if told in ready else b""  #86 (line in Coconut source)
            if _finished in signals:  #87 (line in Coconut source)
                return  #88 (line in Coconut source)
            if signals:  #89 (line in Coconut source)
                unIO(set_attributes)  #90 (line in Coconut source)
                emit(ResumeAfterInterrupt())  #91 (line in Coconut source)
            block = _os.read(fd, 1024) if fd in ready else b""  #92 (line in Coconut source)
            if fd in ready and not block:  #93 (line in Coconut source)
                return  #94 (line in Coconut source)
            if block:  #95 (line in Coconut source)
                log(f"input bytes: {block!r}")  #96 (line in Coconut source)
            events, after = classifyBlock(classifier, before, block)  #97 (line in Coconut source)
            consume(map(handle, events))  #98 (line in Coconut source)
            try:  #99 (line in Coconut source)
                _coconut_tre_check_0 = go is _coconut_recursive_func_0  #99 (line in Coconut source)
            except _coconut.NameError:  #99 (line in Coconut source)
                _coconut_tre_check_0 = False  #99 (line in Coconut source)
            if _coconut_tre_check_0:  #99 (line in Coconut source)
                (before,) = (after,)  #99 (line in Coconut source)
                continue  #99 (line in Coconut source)
            else:  #99 (line in Coconut source)
                return _coconut_tail_call_of(go)(after)  #99 (line in Coconut source)
            return None  #84 (line in Coconut source)

    _coconut_recursive_func_0 = go  #84 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"Classifying": lambda: Classifying})  #84 (line in Coconut source)


    go(nothingRead)  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_events)  #75 (line in Coconut source)


def _logger(config: VtyUserConfig) -> _coconut.typing.Callable[[str], None]:  #104 (line in Coconut source)
    _coconut_case_match_to_0 = config.configDebugLog  #105 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #106 (line in Coconut source)
        _coconut_match_set_name_path = _coconut_sentinel  #106 (line in Coconut source)
        path = _coconut_sentinel  #106 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #106 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #106 (line in Coconut source)
            _coconut_match_set_name_path = _coconut_match_temp_0[0]  #106 (line in Coconut source)
            _coconut_case_match_check_0 = True  #106 (line in Coconut source)
    if _coconut_case_match_check_0:  #106 (line in Coconut source)
        path = _coconut_match_set_name_path  #106 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #106 (line in Coconut source)
        return lambda message: _append(path, message + "\n")  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #108 (line in Coconut source)
        if TYPE_CHECKING:  #108 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #108 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #108 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #108 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #108 (line in Coconut source)
                _coconut_case_match_check_0 = True  #108 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #108 (line in Coconut source)
            return const(None)  #109 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #105 (line in Coconut source)
        if TYPE_CHECKING:  #105 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #105 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #105 (line in Coconut source)
                _coconut.match_already_handled()  #105 (line in Coconut source)
            else:  #105 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #105 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #105 (line in Coconut source)
            try: assert not _coconut.isinstance(config.configDebugLog, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #105 (line in Coconut source)
            finally: pass  #105 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logger)  #104 (line in Coconut source)


def _append(path: str, message: str) -> None:  #112 (line in Coconut source)
    with open(path, "a", encoding="utf-8") as file:  #113 (line in Coconut source)
        file.write(message)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_append)  #112 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def buildInput(config: VtyUserConfig, settings: UnixSettings) -> IO[Input]:  #117 (line in Coconut source)
    """buildInput :: VtyUserConfig -> UnixSettings -> IO Input"""  #118 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _build_input(config, settings))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(buildInput)  #117 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _build_input(config: VtyUserConfig, settings: UnixSettings) -> Input:  #122 (line in Coconut source)
    name = settings.settingTermName  #123 (line in Coconut source)
    own = [(sent, event) for term, sent, event in config.configInputMap if term in (Nothing(), Just(name))]  #124 (line in Coconut source)
    table: ClassifyMap = [*classifyMapForTerm(name, unIO(setupTerm(name))), *own]  #125 (line in Coconut source)
    fd = settings.settingInputFd  #126 (line in Coconut source)
    set_attributes, restore = _attribute_control(fd)  #127 (line in Coconut source)
    unIO(set_attributes)  #128 (line in Coconut source)
    channel = unIO(newTChanIO)  #129 (line in Coconut source)
    told, telling = _os.pipe()  #130 (line in Coconut source)
# (the pipe filling up only means that there's enough in it)
    _os.set_blocking(telling, False)  #132 (line in Coconut source)
    tell = lambda signal: safe_call(_os.write, telling, signal)  #133 (line in Coconut source)
    stop_signals = _handle_signals(tell)  #134 (line in Coconut source)
    log = _logger(config)  #135 (line in Coconut source)
    thread = _threading.Thread(  #136 (line in Coconut source)
        target=_read_events,  #137 (line in Coconut source)
        args=(  #138 (line in Coconut source)
            fd,  #139 (line in Coconut source)
            told,  #140 (line in Coconut source)
            classify(table),  #141 (line in Coconut source)
            set_attributes,  #142 (line in Coconut source)
            lambda event: consume([unIO(atomically(writeTChan(channel, event))),]),  #143 (line in Coconut source)
            log),  #144 (line in Coconut source)
        daemon=True)  #146 (line in Coconut source)
    thread.start()  #148 (line in Coconut source)

    def shut_down() -> Unit:  #150 (line in Coconut source)
        stop_signals()  #151 (line in Coconut source)
        tell(_finished)  #152 (line in Coconut source)
        thread.join()  #153 (line in Coconut source)
        _os.close(telling)  #154 (line in Coconut source)
        _os.close(told)  #155 (line in Coconut source)
        unIO(restore)  #156 (line in Coconut source)
        return ()  #157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shut_down, None, lambda: {"Unit": lambda: Unit})  #150 (line in Coconut source)


    return _coconut_tail_call_of(Input)(  #159 (line in Coconut source)
        eventChannel=channel,  #160 (line in Coconut source)
        shutdownInput=IO(shut_down),  #161 (line in Coconut source)
        restoreInputState=restore,  #162 (line in Coconut source)
        inputLogMsg=lambda message: IO(lambda: log(message)).__fmap__(const(())))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_build_input)  #122 (line in Coconut source)


__all__ = [  #167 (line in Coconut source)
    "attributeControl",  #168 (line in Coconut source)
    "buildInput"]  #169 (line in Coconut source)
