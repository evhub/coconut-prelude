#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9a352cc3

# Compiled with Coconut version 3.4.0-post_dev137
# This file was compiled from ../../prelude-source/tests/test_fast_logger.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for fast-logger and auto-update, some of which are from their own tests."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev137', '39', True)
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



import os  #3 (line in Coconut source)
import re  #4 (line in Coconut source)
import time  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from pathlib import Path  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import bind  #9 (line in Coconut source)
from prelude import mapM_  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import pure  #9 (line in Coconut source)
from prelude import seqM  #9 (line in Coconut source)
from prelude import show  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.Control.AutoUpdate import UpdateSettings  #12 (line in Coconut source)
from prelude.Control.AutoUpdate import defaultUpdateSettings  #12 (line in Coconut source)
from prelude.Control.AutoUpdate import mkAutoUpdate  #12 (line in Coconut source)
from prelude.Control.AutoUpdate import mkAutoUpdateWithModify  #12 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #18 (line in Coconut source)
from prelude.Control.Concurrent.Async import forConcurrently_  #19 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #19 (line in Coconut source)
from prelude.Control.Debounce import DebounceSettings  #20 (line in Coconut source)
from prelude.Control.Debounce import leadingEdge  #20 (line in Coconut source)
from prelude.Control.Debounce import leadingMuteEdge  #20 (line in Coconut source)
from prelude.Control.Debounce import mkDebounce  #20 (line in Coconut source)
from prelude.Control.Debounce import trailingDelayEdge  #20 (line in Coconut source)
from prelude.Control.Debounce import trailingEdge  #20 (line in Coconut source)
from prelude.Control.Monad.Logger import defaultLogStr  #28 (line in Coconut source)
from prelude.Control.Monad.Logger import logInfo  #28 (line in Coconut source)
from prelude.Control.Monad.Logger import runLoggingT  #28 (line in Coconut source)
from prelude.Control.Reaper import ReaperSettings  #29 (line in Coconut source)
from prelude.Control.Reaper import mkListAction  #29 (line in Coconut source)
from prelude.Control.Reaper import mkReaper  #29 (line in Coconut source)
from prelude.Data.ByteString.Builder import intDec  #30 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #31 (line in Coconut source)
from prelude.Data.IORef import newIORef  #31 (line in Coconut source)
from prelude.Data.IORef import readIORef  #31 (line in Coconut source)
from prelude.System.Log.FastLogger import FileLogSpec  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import LogCallback  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import LogFile  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import LogFileNoRotate  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import LogFileTimedRotate  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import LogNone  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import LogStderr  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import LogStdout  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import TimedFileLogSpec  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import check  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import defaultBufSize  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import flushLogStr  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import fromLogStr  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import logStrLength  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import newFDLoggerSet  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import newFastLogger  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import newFileLoggerSet  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import newTimeCache  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import prefixTime  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import pushLogStr  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import pushLogStrLn  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import renewLoggerSet  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import replaceLoggerSet  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import rmLoggerSet  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import rotate  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import simpleTimeFormat  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import toLogStr  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import withFastLogger  #32 (line in Coconut source)
from prelude.System.Log.FastLogger import withTimedFastLogger  #32 (line in Coconut source)
from prelude.tests.helpers import raised  #59 (line in Coconut source)


# Log messages:


def test_log_str() -> None:  #65 (line in Coconut source)
    msg: T.Any = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #66 (line in Coconut source)
        toLogStr("caf\u00e9 "), 42), b"!"), toLogStr(intDec(7))), toLogStr(1.5)))  #67 (line in Coconut source)
    assert fromLogStr(msg) == "caf\u00e9 42!71.5".encode() and logStrLength(msg) == 13  #69 (line in Coconut source)
    assert (  #70 (line in Coconut source)
        show(toLogStr("a\n")) == show("a\n")  #71 (line in Coconut source)
        and toLogStr("a") == toLogStr(b"a") != toLogStr("b"))  #72 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: toLogStr({})), Exception)  #74 (line in Coconut source)


# Logger sets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_log_str)  #65 (line in Coconut source)


def test_logger_set(tmp_path: Path) -> None:  #80 (line in Coconut source)
    path = tmp_path / "log"  #81 (line in Coconut source)
    logs = unIO(newFileLoggerSet(16, str(path)))  #82 (line in Coconut source)
    sizes = [1, 10, 100, 100000]  #83 (line in Coconut source)
    unIO(mapM_(lambda n: pushLogStrLn(logs, "x" * n), sizes))  #84 (line in Coconut source)
    unIO(flushLogStr(logs))  #85 (line in Coconut source)
    assert path.read_text("utf-8").split("\n") == ["x" * n for n in sizes] + ["",]  #86 (line in Coconut source)
    # renaming the file, and then opening it again
    unIO((seqM)(pushLogStr(logs, "old"), flushLogStr(logs)))  #88 (line in Coconut source)
    path.rename(tmp_path / "old")  #89 (line in Coconut source)
    unIO((seqM)(renewLoggerSet(logs), pushLogStr(logs, "new")))  #90 (line in Coconut source)
    unIO(  #91 (line in Coconut source)
        (seqM)(  #95 (line in Coconut source)
        (seqM)(  #94 (line in Coconut source)
        (seqM)(  #93 (line in Coconut source)
        rmLoggerSet(logs),  #92 (line in Coconut source)
        rmLoggerSet(logs)),  #93 (line in Coconut source)
        flushLogStr(logs)),  #94 (line in Coconut source)
        renewLoggerSet(logs)))  #95 (line in Coconut source)
    assert (  #97 (line in Coconut source)
        path.read_text("utf-8") == "new"  #98 (line in Coconut source)
        and (tmp_path / "old").read_text("utf-8").endswith("\nold"))  #99 (line in Coconut source)
    err = raised(lambda: unIO(pushLogStr(logs, "more")))  #101 (line in Coconut source)
    assert (_coconut.isinstance)(err, OSError) and "LoggerSet already removed" in show(err)  #102 (line in Coconut source)
    other, before = replaceLoggerSet(logs, "elsewhere")  #103 (line in Coconut source)
    assert before == Just(str(path)) and other.path == Just("elsewhere")  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logger_set)  #80 (line in Coconut source)


def test_flushes_soon(tmp_path: Path) -> None:  #107 (line in Coconut source)
    path = tmp_path / "log"  #108 (line in Coconut source)
    logs = unIO(newFileLoggerSet(defaultBufSize, str(path)))  #109 (line in Coconut source)
    unIO(pushLogStr(logs, "a"))  #110 (line in Coconut source)
    assert _soon(lambda: path.read_text("utf-8") == "a")  #111 (line in Coconut source)
    unIO(rmLoggerSet(logs))  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_flushes_soon)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def _soon(cond: _coconut.typing.Callable[[], bool], tries: int=300) -> bool:  #115 (line in Coconut source)
    while True:  #115 (line in Coconut source)
        if cond():  #116 (line in Coconut source)
            return True  #117 (line in Coconut source)
        if not tries:  #118 (line in Coconut source)
            return False  #119 (line in Coconut source)
        time.sleep(0.01)  #120 (line in Coconut source)
        try:  #121 (line in Coconut source)
            _coconut_tre_check_0 = _soon is _coconut_recursive_func_0  #121 (line in Coconut source)
        except _coconut.NameError:  #121 (line in Coconut source)
            _coconut_tre_check_0 = False  #121 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #121 (line in Coconut source)
            (cond, tries,) = (cond, tries - 1,)  #121 (line in Coconut source)
            continue  #121 (line in Coconut source)
        else:  #121 (line in Coconut source)
            return _coconut_tail_call_of(_soon)(cond, tries - 1)  #121 (line in Coconut source)
        return None  #115 (line in Coconut source)


_coconut_recursive_func_0 = _soon  #115 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_soon)  #115 (line in Coconut source)


def test_survives_write_errors(tmp_path: Path) -> None:  #124 (line in Coconut source)
    (tmp_path / "file").write_text("")  #125 (line in Coconut source)
    fd = os.open(tmp_path / "file", os.O_RDONLY)  #126 (line in Coconut source)
    logs = unIO(newFDLoggerSet(16, nothing, nothing, fd))  #127 (line in Coconut source)
    unIO((seqM)(mapM_(lambda _: pushLogStr(logs, "x" * 10), range(20)), rmLoggerSet(logs)))  #128 (line in Coconut source)
    os.close(fd)  #129 (line in Coconut source)


# Loggers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_survives_write_errors)  #124 (line in Coconut source)


def test_order(tmp_path: Path) -> None:  #135 (line in Coconut source)
    path = tmp_path / "log"  #136 (line in Coconut source)
    unIO(withFastLogger(LogFileNoRotate(str(path), 128), lambda log: (  #137 (line in Coconut source)
        forConcurrently_(range(20), lambda t: mapM_(lambda i: log(f"{t} {i}\n"), range(50))))))  #138 (line in Coconut source)
    lines = [  #140 (line in Coconut source)
        (int(t), int(i))  #141 (line in Coconut source)
        for line in path.read_text("utf-8").splitlines()  #142 (line in Coconut source)
        for t, i in [line.split(),]]  #143 (line in Coconut source)
    assert sorted(lines) == [(t, i) for t in range(20) for i in range(50)]  #145 (line in Coconut source)
    assert [[i for u, i in lines if u == t] for t in range(20)] == [list(range(50)),] * 20  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_order)  #135 (line in Coconut source)


def test_standard_streams(capsys: T.Any) -> None:  #149 (line in Coconut source)
    unIO(withFastLogger(LogStdout(defaultBufSize), lambda log: (seqM)(log("a"), log(1))))  #150 (line in Coconut source)
    unIO(withFastLogger(LogStderr(defaultBufSize), lambda log: log(b"b")))  #151 (line in Coconut source)
    unIO(withFastLogger(LogNone(), lambda log: log("c")))  #152 (line in Coconut source)
    assert tuple(capsys.readouterr()) == ("a1", "b")  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_standard_streams)  #149 (line in Coconut source)


def test_callback_and_time() -> None:  #156 (line in Coconut source)
    seen = unIO(newIORef([]))  #157 (line in Coconut source)
    kind = LogCallback(  #158 (line in Coconut source)
        lambda msg: modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [msg,]}, 2, ()))), modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: ["flush",]}, 2, ()))))  #159 (line in Coconut source)
    getTime = unIO(newTimeCache(simpleTimeFormat))  #161 (line in Coconut source)
    unIO(withTimedFastLogger(getTime, kind, lambda log: log(lambda now: (now, "hello"))))  #162 (line in Coconut source)
    (now, message), flushed = unIO(readIORef(seen))  #163 (line in Coconut source)
    assert (  #164 (line in Coconut source)
        re.fullmatch(r"\d\d/\w+/\d{4}:\d\d:\d\d:\d\d [+-]\d{4}", now)  #165 (line in Coconut source)
        and (message, flushed) == ("hello", "flush"))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_callback_and_time)  #156 (line in Coconut source)


def test_logging_t(tmp_path: Path) -> None:  #170 (line in Coconut source)
    path = tmp_path / "log"  #171 (line in Coconut source)
    unIO(withFastLogger(LogFileNoRotate(str(path), 100), lambda log: (  #172 (line in Coconut source)
        runLoggingT(  #173 (line in Coconut source)
            logInfo("hi"),  #174 (line in Coconut source)
            lambda loc, source, level, msg: log(defaultLogStr(loc, source, level, msg))))))  #175 (line in Coconut source)
    assert path.read_text("utf-8").startswith("[Info] hi @(")  #178 (line in Coconut source)


# Files that are replaced:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_logging_t)  #170 (line in Coconut source)


def _contents(directory: Path) -> T.Dict[str, str]:  #184 (line in Coconut source)
    return {p.name: p.read_text("utf-8") for p in directory.iterdir()}  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #184 (line in Coconut source)


def test_rotate(tmp_path: Path) -> None:  #189 (line in Coconut source)
    @_coconut_tco  #190 (line in Coconut source)
    def rotated(suffixes: T.List[str], kept: int) -> T.Dict[str, str]:  #190 (line in Coconut source)
        (  #191 (line in Coconut source)
            (consume)(  #195 (line in Coconut source)
            (map)(os.remove,  #194 (line in Coconut source)
            (list)(  #193 (line in Coconut source)
            tmp_path.iterdir()))))  #192 (line in Coconut source)
        consume(map(lambda s: (tmp_path / ("log" + s)).write_text(s), suffixes))  #197 (line in Coconut source)
        unIO(rotate(FileLogSpec(str(tmp_path / "log"), 0, kept)))  #198 (line in Coconut source)
        return _coconut_tail_call_of(_contents)(tmp_path)  #199 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rotated, None, lambda: {"T": lambda: T, "str": lambda: str, "int": lambda: int})  #190 (line in Coconut source)


    assert rotated(["", ".0", ".1", ".2"], 3) == {  #201 (line in Coconut source)
        "log.0": "", "log.1": ".0", "log.2": ".1"}  #202 (line in Coconut source)
    assert rotated(["", ".0", ".2"], 3) == {"log.0": "", "log.1": ".0", "log.2": ".2"}  #204 (line in Coconut source)
    assert rotated(["", ".0"], 2**63) == {"log.0": "", "log.1": ".0"}  #205 (line in Coconut source)
    assert rotated(["",], 0) == {"log": ""}  #206 (line in Coconut source)
    unIO(check(str(tmp_path / "log")))  #207 (line in Coconut source)
    assert ((_coconut.isinstance)(  #208 (line in Coconut source)
        raised(lambda: unIO(check(str(tmp_path / "missing" / "log")))), OSError))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rotate)  #189 (line in Coconut source)


def test_rotating_file(tmp_path: Path) -> None:  #213 (line in Coconut source)
    spec = FileLogSpec(str(tmp_path / "log"), log_file_size=1000, log_backup_number=3)  #214 (line in Coconut source)
    unIO(  #215 (line in Coconut source)
        withFastLogger(  #216 (line in Coconut source)
            LogFile(spec, 50), lambda log: mapM_(lambda i: log(f"message {i:4}\n"), range(300))))  #217 (line in Coconut source)
    found = _contents(tmp_path)  #220 (line in Coconut source)
    assert set(found) == {"log", "log.0", "log.1", "log.2"}  #221 (line in Coconut source)
    assert all((1000 < len(found[f"log.{i}"]) < 1300 for i in range(3)))  #222 (line in Coconut source)
    # (the oldest are gone, and the rest are in order)
    kept = (found["log.2"] + found["log.1"] + found["log.0"] + found["log"]).splitlines()  #224 (line in Coconut source)
    assert kept == [f"message {i:4}" for i in range(300 - len(kept), 300)]  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rotating_file)  #213 (line in Coconut source)


def test_timed_file(tmp_path: Path) -> None:  #228 (line in Coconut source)
    finished = unIO(newIORef([]))  #229 (line in Coconut source)
    # (a time that's different for each message)
    spec = TimedFileLogSpec(  #231 (line in Coconut source)
        str(tmp_path / "log"),  #232 (line in Coconut source)
        "now",  #233 (line in Coconut source)
        lambda before, now: False,  #234 (line in Coconut source)
        lambda path: modifyIORef(finished, (_coconut_complex_partial(_coconut.operator.add, {1: [os.path.basename(path),]}, 2, ()))))  #235 (line in Coconut source)
    log, close = unIO(newFastLogger(LogFileTimedRotate(spec, 100)))  #237 (line in Coconut source)
    unIO((seqM)((seqM)(log("a"), log("b")), close))  #238 (line in Coconut source)
    assert unIO(readIORef(finished)) == ["now-log",] * 2  #239 (line in Coconut source)
    assert _contents(tmp_path) == {"now-log": "ab"}  #240 (line in Coconut source)
    assert (  #241 (line in Coconut source)
        prefixTime("t", "logs/app.log") == os.path.join("logs", "t-app.log")  #242 (line in Coconut source)
        and prefixTime("t", "a") == "t-a")  #243 (line in Coconut source)


# auto-update:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timed_file)  #228 (line in Coconut source)


def test_auto_update() -> None:  #250 (line in Coconut source)
    n = unIO(newIORef(0))  #251 (line in Coconut source)
    next_n = (seqM)(modifyIORef(n, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), readIORef(n))  #252 (line in Coconut source)
    get = unIO(mkAutoUpdate(UpdateSettings(next_n, updateFreq=1000000)))  #253 (line in Coconut source)
    assert [unIO(get) for _ in range(5)] == [1,] * 5  #254 (line in Coconut source)
    time.sleep(1.1)  #255 (line in Coconut source)
    assert [unIO(get) for _ in range(5)] == [2,] * 5  #256 (line in Coconut source)
    modified = unIO(  #257 (line in Coconut source)
        mkAutoUpdateWithModify(UpdateSettings(pure(10), updateFreq=0), lambda x: pure(x * 2)))  #258 (line in Coconut source)
    assert [unIO(modified) for _ in range(3)] == [10, 20, 40]  #260 (line in Coconut source)
    assert unIO(unIO(mkAutoUpdate(defaultUpdateSettings))) == ()  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_auto_update)  #250 (line in Coconut source)


def test_debounce() -> None:  #264 (line in Coconut source)
    @do  #265 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #266 (line in Coconut source)
    async def runs(edge: T.Any) -> IO[T.List[int]]:  #266 (line in Coconut source)
        n = await newIORef(0)  #267 (line in Coconut source)
        run = await mkDebounce(DebounceSettings(modifyIORef(n, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), 1000000, edge))  #268 (line in Coconut source)
        await run  #269 (line in Coconut source)
        await run  #270 (line in Coconut source)
        await run  #271 (line in Coconut source)
        await threadDelay(20000)  #272 (line in Coconut source)
        early = await readIORef(n)  #273 (line in Coconut source)
        await threadDelay(1500000)  #274 (line in Coconut source)
        later = await readIORef(n)  #275 (line in Coconut source)
        await threadDelay(1500000)  #276 (line in Coconut source)
        await run  #277 (line in Coconut source)
        await threadDelay(1500000)  #278 (line in Coconut source)
        end = await readIORef(n)  #279 (line in Coconut source)
        return pure([early, later, end])  #280 (line in Coconut source)

    # (all at once, since the times have to be long enough for a busy computer)

    edges = [leadingEdge, leadingMuteEdge, trailingEdge, trailingDelayEdge]  #283 (line in Coconut source)
    assert unIO(mapConcurrently(runs, edges)) == [  #284 (line in Coconut source)
        [1, 2, 3],  #285 (line in Coconut source)
        [1, 1, 2],  #286 (line in Coconut source)
        [0, 1, 2],  #287 (line in Coconut source)
        [0, 1, 2]]  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_debounce)  #264 (line in Coconut source)


def test_debounce_exceptions() -> None:  #292 (line in Coconut source)
    n = unIO(newIORef(0))  #293 (line in Coconut source)
    action = (bind)(modifyIORef(n, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), (lambda _: IO(lambda: 1 // 0)))  #294 (line in Coconut source)
    run = unIO(mkDebounce(DebounceSettings(action, 1000)))  #295 (line in Coconut source)
    unIO(run)  #296 (line in Coconut source)
    assert _soon(lambda: unIO(readIORef(n)) == 1)  #297 (line in Coconut source)
    time.sleep(0.02)  #298 (line in Coconut source)
    unIO(run)  #299 (line in Coconut source)
    assert _soon(lambda: unIO(readIORef(n)) == 2)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_debounce_exceptions)  #292 (line in Coconut source)


def test_reaper() -> None:  #303 (line in Coconut source)
    seen = unIO(newIORef([]))  #304 (line in Coconut source)

    @_coconut_tco  #306 (line in Coconut source)
    def countdown(n: int) -> IO[T.Any]:  #306 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(modifyIORef(seen, (_coconut_complex_partial(_coconut.operator.add, {1: [n,]}, 2, ()))), pure(Just(n - 1) if n else nothing))  #307 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(countdown, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #306 (line in Coconut source)


    settings = ReaperSettings(mkListAction(countdown), reaperDelay=2000)  #309 (line in Coconut source)
    reaper = unIO(mkReaper(settings))  #310 (line in Coconut source)
    assert unIO(reaper.reaperRead) == ()  #311 (line in Coconut source)
    unIO(mapM_(reaper.reaperAdd, [2, 0]))  #312 (line in Coconut source)
    assert _soon(  #313 (line in Coconut source)
        lambda: sorted(unIO(readIORef(seen))) == [0, 0, 1, 2] and not unIO(  #314 (line in Coconut source)
            reaper.reaperRead))  #315 (line in Coconut source)
    # (its thread has ended, and another one starts)
    unIO(reaper.reaperAdd(1))  #319 (line in Coconut source)
    assert _soon(lambda: sorted(unIO(readIORef(seen))) == [0, 0, 0, 1, 1, 2])  #320 (line in Coconut source)
    slow = unIO(mkReaper(settings._replace(reaperDelay=10000000)))  #321 (line in Coconut source)
    unIO(mapM_(slow.reaperAdd, [1, 2]))  #322 (line in Coconut source)
    assert (  #323 (line in Coconut source)
        unIO(slow.reaperModify(lambda xs: [*xs, 3])) == [2, 1, 3]  #324 (line in Coconut source)
        and unIO(slow.reaperStop) == [2, 1, 3])  #325 (line in Coconut source)
    assert unIO(slow.reaperRead) == ()  #327 (line in Coconut source)
    unIO(slow.reaperKill)  #328 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reaper)  #303 (line in Coconut source)
