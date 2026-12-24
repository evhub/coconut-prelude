#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37591a4a

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_typed_process.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.Process.Typed."""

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



import sys  #3 (line in Coconut source)
import time  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)

from prelude import IO  #7 (line in Coconut source)
from prelude import Just  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import do  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import pure  #7 (line in Coconut source)
from prelude import seqM  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #8 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #8 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #8 (line in Coconut source)
from prelude.Control.Monad import mapM_  #9 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #10 (line in Coconut source)
from prelude.System.IO import hClose  #11 (line in Coconut source)
from prelude.System.IO import hGetContents  #11 (line in Coconut source)
from prelude.System.IO import hPutStr  #11 (line in Coconut source)
from prelude.System.Process.Typed import ExitCodeException  #12 (line in Coconut source)
from prelude.System.Process.Typed import ExitFailure  #12 (line in Coconut source)
from prelude.System.Process.Typed import ExitSuccess  #12 (line in Coconut source)
from prelude.System.Process.Typed import ProcessConfig  #12 (line in Coconut source)
from prelude.System.Process.Typed import byteStringInput  #12 (line in Coconut source)
from prelude.System.Process.Typed import byteStringOutput  #12 (line in Coconut source)
from prelude.System.Process.Typed import checkExitCode  #12 (line in Coconut source)
from prelude.System.Process.Typed import createPipe  #12 (line in Coconut source)
from prelude.System.Process.Typed import exitCodeExceptionWithOutput  #12 (line in Coconut source)
from prelude.System.Process.Typed import getExitCode  #12 (line in Coconut source)
from prelude.System.Process.Typed import getPid  #12 (line in Coconut source)
from prelude.System.Process.Typed import getStderr  #12 (line in Coconut source)
from prelude.System.Process.Typed import getStdin  #12 (line in Coconut source)
from prelude.System.Process.Typed import getStdout  #12 (line in Coconut source)
from prelude.System.Process.Typed import inherit  #12 (line in Coconut source)
from prelude.System.Process.Typed import nullStream  #12 (line in Coconut source)
from prelude.System.Process.Typed import proc  #12 (line in Coconut source)
from prelude.System.Process.Typed import readProcess  #12 (line in Coconut source)
from prelude.System.Process.Typed import readProcess_  #12 (line in Coconut source)
from prelude.System.Process.Typed import readProcessInterleaved_  #12 (line in Coconut source)
from prelude.System.Process.Typed import readProcessStderr  #12 (line in Coconut source)
from prelude.System.Process.Typed import readProcessStderr_  #12 (line in Coconut source)
from prelude.System.Process.Typed import readProcessStdout  #12 (line in Coconut source)
from prelude.System.Process.Typed import readProcessStdout_  #12 (line in Coconut source)
from prelude.System.Process.Typed import runProcess  #12 (line in Coconut source)
from prelude.System.Process.Typed import runProcess_  #12 (line in Coconut source)
from prelude.System.Process.Typed import setEnv  #12 (line in Coconut source)
from prelude.System.Process.Typed import setEnvInherit  #12 (line in Coconut source)
from prelude.System.Process.Typed import setStderr  #12 (line in Coconut source)
from prelude.System.Process.Typed import setStdin  #12 (line in Coconut source)
from prelude.System.Process.Typed import setStdout  #12 (line in Coconut source)
from prelude.System.Process.Typed import setWorkingDir  #12 (line in Coconut source)
from prelude.System.Process.Typed import startProcess  #12 (line in Coconut source)
from prelude.System.Process.Typed import stopProcess  #12 (line in Coconut source)
from prelude.System.Process.Typed import useHandleClose  #12 (line in Coconut source)
from prelude.System.Process.Typed import waitExitCode  #12 (line in Coconut source)
from prelude.System.Process.Typed import withProcessTerm  #12 (line in Coconut source)
from prelude.System.Process.Typed import withProcessTerm_  #12 (line in Coconut source)
from prelude.System.Process.Typed import withProcessWait  #12 (line in Coconut source)
from prelude.System.Process.Typed import withProcessWait_  #12 (line in Coconut source)
from prelude.tests.helpers import raised  #20 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def py(code: str) -> ProcessConfig[T.Any, T.Any, T.Any]:  #23 (line in Coconut source)
    return _coconut_tail_call_of(proc)(sys.executable, ["-c", code])  #23 (line in Coconut source)


#: copies its input to its output
if not TYPE_CHECKING: _coconut_lazy_annotate_def(py)  #23 (line in Coconut source)


ECHO = "import sys; sys.stdout.buffer.write(sys.stdin.buffer.read())"  #27 (line in Coconut source)

BOTH = "import sys; print('out'); sys.stdout.flush(); print('err', file=sys.stderr); sys.exit({})"  #29 (line in Coconut source)


@_coconut_tco  #32 (line in Coconut source)
def lines(bs: bytes) -> T.List[str]:  #32 (line in Coconut source)
    return _coconut_tail_call_of(bs.decode().split)()  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #32 (line in Coconut source)


def test_reading() -> None:  #35 (line in Coconut source)
    code, *streams = unIO(readProcess(py(BOTH.format(3))))  #36 (line in Coconut source)
    assert (code, *map(lines, streams)) == (ExitFailure(3), ["out",], ["err",])  #37 (line in Coconut source)
    assert list(map(lines, unIO(readProcess_(py(BOTH.format(0)))))) == [["out",], ["err",]]  #38 (line in Coconut source)
    quiet = (  #39 (line in Coconut source)
        (setStderr)(nullStream,  #42 (line in Coconut source)
        (setStdout)(nullStream,  #41 (line in Coconut source)
        py(BOTH.format(0)))))  #40 (line in Coconut source)
    for_out = unIO(readProcessStdout(quiet))  #44 (line in Coconut source)
    assert (for_out[0], lines(for_out[1])) == (ExitSuccess(), ["out",])  #45 (line in Coconut source)
    for_err = unIO(readProcessStderr(quiet))  #46 (line in Coconut source)
    assert (for_err[0], lines(for_err[1])) == (ExitSuccess(), ["err",])  #47 (line in Coconut source)
    assert lines(unIO(readProcessStdout_(quiet))) == ["out",] and lines(unIO(readProcessStderr_(quiet))) == ["err",]  #48 (line in Coconut source)
    assert lines(unIO(readProcessInterleaved_(quiet))) == ["out", "err"]  #49 (line in Coconut source)
    assert unIO(runProcess(quiet)) == ExitSuccess() and unIO(runProcess_(quiet)) == ()  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading)  #35 (line in Coconut source)


def test_input() -> None:  #53 (line in Coconut source)
    big = b"0123456789" * 100000  #54 (line in Coconut source)
    assert unIO(readProcessStdout_((setStdin)(byteStringInput(big), py(ECHO)))) == big  #55 (line in Coconut source)
    assert unIO(readProcessStdout_((setStdin)("text", py(ECHO)))) == b"text"  #56 (line in Coconut source)
    assert unIO(readProcessStdout_((setStdin)(nullStream, py(ECHO)))) == b""  #57 (line in Coconut source)
# it doesn't have to be read
    assert unIO(runProcess((setStdin)(big, py("pass")))) == ExitSuccess()  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_input)  #53 (line in Coconut source)


def test_failing() -> None:  #62 (line in Coconut source)
    exc: T.Any = raised(lambda: unIO(readProcess_((setEnv)({"SECRET": "hunter2"}, py(BOTH.format(2))))))  #63 (line in Coconut source)
    assert (isinstance)(exc, ExitCodeException) and exc.eceExitCode == ExitFailure(2)  #64 (line in Coconut source)
    assert (lines(exc.eceStdout), lines(exc.eceStderr)) == (["out",], ["err",])  #65 (line in Coconut source)
    assert "Received ExitFailure 2 when running" in str(exc) and "Raw command: " in str(exc) and "out" in str(exc)  #66 (line in Coconut source)
    assert "hunter2" not in str(exc)  #67 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runProcess_(py("exit(1)")))), ExitCodeException)  #68 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withProcessWait_(py("exit(1)"), lambda _: pure(1)))), ExitCodeException)  #69 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(runProcess(proc("no-such-program-as-this", [])))), FileNotFoundError)  #70 (line in Coconut source)
    config = (  #71 (line in Coconut source)
        (setStderr)(byteStringOutput,  #74 (line in Coconut source)
        (setStdout)(byteStringOutput,  #73 (line in Coconut source)
        py(BOTH.format(2)))))  #72 (line in Coconut source)
    built = unIO(withProcessWait(config, exitCodeExceptionWithOutput))  #76 (line in Coconut source)
    assert lines(built.eceStderr) == ["err",]  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failing)  #62 (line in Coconut source)


def test_interacting() -> None:  #80 (line in Coconut source)
    @do  #81 (line in Coconut source)
    async def go(p) -> IO[T.Any]:  #82 (line in Coconut source)
        assert (await getExitCode(p)) == nothing and (isinstance)((await getPid(p)), Just)  #83 (line in Coconut source)
        await mapM_(_coconut_partial(hPutStr, getStdin(p)), ["hello ", "there"])  #84 (line in Coconut source)
        await hClose(getStdin(p))  #85 (line in Coconut source)
        out = await atomically(getStdout(p))  #86 (line in Coconut source)
        await checkExitCode(p)  #87 (line in Coconut source)
        return pure(out)  #88 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #81 (line in Coconut source)


    config = (  #90 (line in Coconut source)
        (setStdout)(byteStringOutput,  #93 (line in Coconut source)
        (setStdin)(createPipe,  #92 (line in Coconut source)
        py(ECHO))))  #91 (line in Coconut source)
    assert unIO(withProcessWait_(config, go)) == b"hello there"  #95 (line in Coconut source)
    assert unIO(withProcessWait((setStdout)(createPipe, py("print(5)")), lambda p: hGetContents(getStdout(p)))) == "5\n"  #96 (line in Coconut source)
    assert unIO(withProcessWait(py("pass"), lambda p: pure((getStdin(p), getStderr(p))))) == ((), ())  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interacting)  #80 (line in Coconut source)


SLEEP = "import time; time.sleep(60)"  #100 (line in Coconut source)


def test_terminating() -> None:  #103 (line in Coconut source)
    start = time.monotonic()  #104 (line in Coconut source)
    code: T.Any = unIO((bind)(withProcessTerm(py(SLEEP), pure), waitExitCode))  #105 (line in Coconut source)
    assert code != ExitSuccess()  #106 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(withProcessTerm_(py(SLEEP), lambda _: pure(())))), ExitCodeException)  #107 (line in Coconut source)
# even with lots of input that it's never going to read
    unIO(withProcessTerm((setStdout)(byteStringOutput, (setStdin)(b"x" * 10**6, py(SLEEP))), lambda _: pure(())))  #109 (line in Coconut source)

    @do  #111 (line in Coconut source)
    async def go() -> IO[T.Any]:  #112 (line in Coconut source)
        p = await startProcess(py(SLEEP))  #113 (line in Coconut source)
        await stopProcess(p)  #114 (line in Coconut source)
        return waitExitCode(p)  #115 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #111 (line in Coconut source)


    assert unIO(go()) != ExitSuccess() and time.monotonic() - start < 30  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_terminating)  #103 (line in Coconut source)


def test_killing_the_thread() -> None:  #120 (line in Coconut source)
    @do  #121 (line in Coconut source)
    async def go() -> IO[T.Any]:  #122 (line in Coconut source)
        started = await startProcess(py(SLEEP))  #123 (line in Coconut source)
# (which is stopped by the thread that's killed)
        thread = await forkIO((fmap)(const(()), withProcessTerm(py(SLEEP), lambda p: waitExitCode(p))))  #125 (line in Coconut source)
        await threadDelay(50000)  #126 (line in Coconut source)
        await killThread(thread)  #127 (line in Coconut source)
        await stopProcess(started)  #128 (line in Coconut source)
        return waitExitCode(started)  #129 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #121 (line in Coconut source)


    start = time.monotonic()  #131 (line in Coconut source)
    assert unIO(go()) != ExitSuccess() and time.monotonic() - start < 30  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_killing_the_thread)  #120 (line in Coconut source)


def test_configs(tmp_path: T.Any) -> None:  #135 (line in Coconut source)
    assert repr(proc("a", ["b c", "", 'd"'])) == 'Raw command: a "b c" "" "d\\""\n'  #136 (line in Coconut source)
    config = (  #137 (line in Coconut source)
        (setEnv)([("K", "v"),],  #140 (line in Coconut source)
        (setWorkingDir)("/x",  #139 (line in Coconut source)
        proc("a", []))))  #138 (line in Coconut source)
    assert repr(config) == "Raw command: a\nRun from: /x\nModified environment:\nK=v\n"  #142 (line in Coconut source)
    assert repr(setEnvInherit(config)) == "Raw command: a\nRun from: /x\n"  #143 (line in Coconut source)
    here = (setWorkingDir)(str(tmp_path), py("import os; print(os.path.basename(os.getcwd()))"))  #144 (line in Coconut source)
    assert lines(unIO(readProcessStdout_(here))) == [tmp_path.name,]  #145 (line in Coconut source)
# a str is a config, and it's a command for the shell if there's a space
    assert (  #147 (line in Coconut source)
        repr(setStdin(inherit, "ls")) == "Raw command: ls\n"  #148 (line in Coconut source)
        and repr(setStdin(inherit, "ls -l")) == "Shell command: ls -l\n")  #149 (line in Coconut source)
    assert lines(unIO(readProcessStdout_("echo hi"))) == ["hi",]  #151 (line in Coconut source)
    with open(tmp_path / "out", "w") as f:  #152 (line in Coconut source)
        unIO((seqM)(runProcess_((setStdout)(useHandleClose(f), py("print('to a file')"))), pure(())))  #153 (line in Coconut source)
        assert f.closed  #154 (line in Coconut source)
    assert (tmp_path / "out").read_text() == "to a file\n"  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_configs)  #135 (line in Coconut source)


def test_mapping_streams() -> None:  #158 (line in Coconut source)
    counted = fmap(lambda stm: fmap(len, stm), byteStringOutput)  #159 (line in Coconut source)
    assert unIO(withProcessWait((setStdout)(counted, py("print('abc')")), lambda p: atomically(getStdout(p)))) in (4, 5)  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mapping_streams)  #158 (line in Coconut source)
