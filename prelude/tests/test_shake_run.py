#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3d6882d9

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/tests/test_shake_run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Running Development.Shake's builds: commands, threads, resources, and databases."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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



import json  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
import threading  #6 (line in Coconut source)
import time  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

import pytest  #10 (line in Coconut source)

from prelude.base.classes import bind  #12 (line in Coconut source)
from prelude.base.classes import pure  #12 (line in Coconut source)
from prelude.base.classes import seqM  #12 (line in Coconut source)
from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.Binary import decode  #16 (line in Coconut source)
from prelude.Data.Binary import encode  #16 (line in Coconut source)
from prelude.Development.Shake import Action  #17 (line in Coconut source)
from prelude.Development.Shake import AddEnv  #17 (line in Coconut source)
from prelude.Development.Shake import AddPath  #17 (line in Coconut source)
from prelude.Development.Shake import CmdLine  #17 (line in Coconut source)
from prelude.Development.Shake import CmdTime  #17 (line in Coconut source)
from prelude.Development.Shake import Cwd  #17 (line in Coconut source)
from prelude.Development.Shake import EchoStderr  #17 (line in Coconut source)
from prelude.Development.Shake import EchoStdout  #17 (line in Coconut source)
from prelude.Development.Shake import Env  #17 (line in Coconut source)
from prelude.Development.Shake import Exit  #17 (line in Coconut source)
from prelude.Development.Shake import FileStderr  #17 (line in Coconut source)
from prelude.Development.Shake import FileStdin  #17 (line in Coconut source)
from prelude.Development.Shake import FileStdout  #17 (line in Coconut source)
from prelude.Development.Shake import Process  #17 (line in Coconut source)
from prelude.Development.Shake import RemEnv  #17 (line in Coconut source)
from prelude.Development.Shake import RuleResult  #17 (line in Coconut source)
from prelude.Development.Shake import Shell  #17 (line in Coconut source)
from prelude.Development.Shake import Stderr  #17 (line in Coconut source)
from prelude.Development.Shake import Stdin  #17 (line in Coconut source)
from prelude.Development.Shake import StdinBS  #17 (line in Coconut source)
from prelude.Development.Shake import Stdout  #17 (line in Coconut source)
from prelude.Development.Shake import StdoutBS  #17 (line in Coconut source)
from prelude.Development.Shake import StdoutTrim  #17 (line in Coconut source)
from prelude.Development.Shake import Stdouterr  #17 (line in Coconut source)
from prelude.Development.Shake import Timeout  #17 (line in Coconut source)
from prelude.Development.Shake import UserCommand  #17 (line in Coconut source)
from prelude.Development.Shake import WithStderr  #17 (line in Coconut source)
from prelude.Development.Shake import WithStdout  #17 (line in Coconut source)
from prelude.Development.Shake import actionBracket  #17 (line in Coconut source)
from prelude.Development.Shake import actionCatch  #17 (line in Coconut source)
from prelude.Development.Shake import actionFinally  #17 (line in Coconut source)
from prelude.Development.Shake import actionOnException  #17 (line in Coconut source)
from prelude.Development.Shake import actionRetry  #17 (line in Coconut source)
from prelude.Development.Shake import addOracleCache  #17 (line in Coconut source)
from prelude.Development.Shake import askOracle  #17 (line in Coconut source)
from prelude.Development.Shake import batch  #17 (line in Coconut source)
from prelude.Development.Shake import cmd  #17 (line in Coconut source)
from prelude.Development.Shake import cmdIO  #17 (line in Coconut source)
from prelude.Development.Shake import cmdIO_  #17 (line in Coconut source)
from prelude.Development.Shake import cmd_  #17 (line in Coconut source)
from prelude.Development.Shake import command  #17 (line in Coconut source)
from prelude.Development.Shake import copyFile_  #17 (line in Coconut source)
from prelude.Development.Shake import forP  #17 (line in Coconut source)
from prelude.Development.Shake import historyDisable  #17 (line in Coconut source)
from prelude.Development.Shake import need  #17 (line in Coconut source)
from prelude.Development.Shake import newCache  #17 (line in Coconut source)
from prelude.Development.Shake import newResource  #17 (line in Coconut source)
from prelude.Development.Shake import newThrottle  #17 (line in Coconut source)
from prelude.Development.Shake import par  #17 (line in Coconut source)
from prelude.Development.Shake import parallel  #17 (line in Coconut source)
from prelude.Development.Shake import phony  #17 (line in Coconut source)
from prelude.Development.Shake import readFile_  #17 (line in Coconut source)
from prelude.Development.Shake import reschedule  #17 (line in Coconut source)
from prelude.Development.Shake import runAfter  #17 (line in Coconut source)
from prelude.Development.Shake import shakeOptions  #17 (line in Coconut source)
from prelude.Development.Shake import want  #17 (line in Coconut source)
from prelude.Development.Shake import withResource  #17 (line in Coconut source)
from prelude.Development.Shake import withTempDir  #17 (line in Coconut source)
from prelude.Development.Shake import withTempFile  #17 (line in Coconut source)
from prelude.Development.Shake import writeFile_  #17 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U25_U3e  #17 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U26_U25_U3e  #17 (line in Coconut source)
from prelude.Development.Shake.Config import getConfig  #81 (line in Coconut source)
from prelude.Development.Shake.Config import getConfigKeys  #81 (line in Coconut source)
from prelude.Development.Shake.Config import readConfigFileWithEnv  #81 (line in Coconut source)
from prelude.Development.Shake.Config import usingConfigFile  #81 (line in Coconut source)
from prelude.Development.Shake.Database import shakeErrorsDatabase  #87 (line in Coconut source)
from prelude.Development.Shake.Database import shakeLiveFilesDatabase  #87 (line in Coconut source)
from prelude.Development.Shake.Database import shakeOpenDatabase  #87 (line in Coconut source)
from prelude.Development.Shake.Database import shakeProfileDatabase  #87 (line in Coconut source)
from prelude.Development.Shake.Database import shakeRunAfter  #87 (line in Coconut source)
from prelude.Development.Shake.Database import shakeRunDatabase  #87 (line in Coconut source)
from prelude.Development.Shake.Database import shakeWithDatabase  #87 (line in Coconut source)
from prelude.Development.Shake.Rule import ChangedNothing  #96 (line in Coconut source)
from prelude.Development.Shake.Rule import ChangedRecomputeDiff  #96 (line in Coconut source)
from prelude.Development.Shake.Rule import RunDependenciesSame  #96 (line in Coconut source)
from prelude.Development.Shake.Rule import RunMode  #96 (line in Coconut source)
from prelude.Development.Shake.Rule import RunResult  #96 (line in Coconut source)
from prelude.Development.Shake.Rule import addBuiltinRule  #96 (line in Coconut source)
from prelude.Development.Shake.Rule import apply1  #96 (line in Coconut source)
from prelude.Development.Shake.Rule import noIdentity  #96 (line in Coconut source)
from prelude.Development.Shake.Rule import noLint  #96 (line in Coconut source)
from prelude.Development.Shake.Util import needMakefileDependencies  #107 (line in Coconut source)
from prelude.Development.Shake.Util import parseMakefile  #107 (line in Coconut source)
from prelude.Development.Shake.Util import shakeArgsAccumulate  #107 (line in Coconut source)
from prelude.Development.Shake.Util import shakeArgsPrune  #107 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #113 (line in Coconut source)
from prelude.System.Console.GetOpt import NoArg  #114 (line in Coconut source)
from prelude.System.Console.GetOpt import Option  #114 (line in Coconut source)
from prelude.System.Console.GetOpt import ReqArg  #114 (line in Coconut source)
from prelude.System.Environment import withArgs  #115 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #116 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #116 (line in Coconut source)
from prelude.System.Timeout import timeout  #117 (line in Coconut source)

from prelude.tests.helpers import raised  #119 (line in Coconut source)
from prelude.tests.shake_helpers import all_of  #120 (line in Coconut source)
from prelude.tests.shake_helpers import append  #120 (line in Coconut source)
from prelude.tests.shake_helpers import build  #120 (line in Coconut source)
from prelude.tests.shake_helpers import crash  #120 (line in Coconut source)
from prelude.tests.shake_helpers import do_io  #120 (line in Coconut source)
from prelude.tests.shake_helpers import log  #120 (line in Coconut source)
from prelude.tests.shake_helpers import logged  #120 (line in Coconut source)
from prelude.tests.shake_helpers import read  #120 (line in Coconut source)
from prelude.tests.shake_helpers import write  #120 (line in Coconut source)


@pytest.fixture(autouse=True)  #133 (line in Coconut source)
def _directory(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #134 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #135 (line in Coconut source)


# Commands. This one does what each of its arguments says, in order:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directory)  #133 (line in Coconut source)


_helper = [sys.executable, "-c", r"""
import os, subprocess, sys, time
for arg in sys.argv[1:]:
    what, rest = arg[0], arg[1:]
    if what == "o": print(rest)
    if what == "e": print(rest, file=sys.stderr)
    if what == "x": sys.exit(int(rest or 1))
    if what == "c": print(os.path.basename(os.getcwd()))
    if what == "v": print(os.environ.get(rest, "none"))
    if what == "w": time.sleep(float(rest))
    if what == "r": sys.stdout.write("x" * int(rest))
    if what == "i": sys.stdout.write(sys.stdin.read())
    if what == "s": subprocess.run([sys.executable, "-c", f"import time; time.sleep({rest})"])
    sys.stdout.flush()
    sys.stderr.flush()
"""]  #156 (line in Coconut source)


def test_what_commands_print() -> None:  #159 (line in Coconut source)
    assert unIO(cmdIO((Stderr, Stdout), _helper, ["ostuff goes here", "eother stuff"])) == (  #160 (line in Coconut source)
        "other stuff\n", "stuff goes here\n")  #161 (line in Coconut source)
    assert unIO(cmdIO(Stdouterr, _helper, "o1 w0.1 e2 w0.1 o3")) == "1\n2\n3\n"  #163 (line in Coconut source)
    assert unIO(cmdIO((Exit, Stdout, Stderr), _helper, "oo ee x3")) == (  #164 (line in Coconut source)
        ExitFailure(3), "o\n", "e\n")  #165 (line in Coconut source)
    assert unIO(cmdIO((Stdout, StdoutBS), _helper, "ofoo")) == ("foo\n", b"foo\n")  #167 (line in Coconut source)
    assert len(unIO(cmdIO(Stdout, _helper, "r3000000"))) == 3000000  #168 (line in Coconut source)
    line, seconds = unIO(  #169 (line in Coconut source)
        cmdIO((CmdLine, CmdTime), "echo", ["a b", "c"], EchoStdout(False)))  #170 (line in Coconut source)
    assert (line, seconds < 10) == ("echo 'a b' c", True)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_commands_print)  #159 (line in Coconut source)


def test_what_commands_are_given(monkeypatch: T.Any) -> None:  #175 (line in Coconut source)
    monkeypatch.setenv("SHAKE_TEST", "x")  #176 (line in Coconut source)
    os.makedirs("one/two")  #177 (line in Coconut source)
    write("file", " ")  #178 (line in Coconut source)
    assert [unIO(cmdIO(StdoutTrim, _helper, *args)) for args in [  #179 (line in Coconut source)
        ("c", Cwd("one"), Cwd("two")),  #180 (line in Coconut source)
        ("vSHAKE_TEST",),  #181 (line in Coconut source)
        ("vSHAKE_TEST", AddEnv("SHAKE_TEST", "y")),  #182 (line in Coconut source)
        ("vSHAKE_TEST", RemEnv("SHAKE_TEST")),  #183 (line in Coconut source)
        ("vSHAKE_TEST", Env([("SHAKE_TEST", "z"),])),  #184 (line in Coconut source)
        ("i", Stdin("hello"), FileStdin("file"), StdinBS(b"world")),  #185 (line in Coconut source)
        ("i", FileStdin("file")),  #186 (line in Coconut source)
        ("i",)  #187 (line in Coconut source)
        ]] == ["two", "x", "y", "none", "z", "hello world", "", ""]  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_commands_are_given)  #175 (line in Coconut source)


def test_shells_and_paths() -> None:  #191 (line in Coconut source)
    write("bin/shake_helper", "#!/bin/sh\necho found\n")  #192 (line in Coconut source)
    os.chmod("bin/shake_helper", 0o755)  #193 (line in Coconut source)
    path = AddPath([os.path.abspath("bin"),], [])  #194 (line in Coconut source)
    assert unIO(cmdIO(Stdout, path, "shake_helper")) == "found\n"  #195 (line in Coconut source)
    assert unIO(cmdIO(Stdout, path, Shell(), "shake_helper | tr f s")) == "sound\n"  #196 (line in Coconut source)
    assert unIO(cmdIO(Stdout, "echo", Just("maybe"), nothing)) == "maybe\n"  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shells_and_paths)  #191 (line in Coconut source)


def test_commands_that_fail(capfd: T.Any) -> None:  #200 (line in Coconut source)
    quiet = [EchoStdout(False), EchoStderr(False)]  #201 (line in Coconut source)

    def fails(*args: T.Any) -> str:  #203 (line in Coconut source)
        return str(raised(lambda: unIO(cmdIO_(*args))))  #203 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails, None, lambda: {"T": lambda: T, "str": lambda: str})  #203 (line in Coconut source)


    error = fails(_helper, "oGOOD eBAD x2", quiet, UserCommand("helper"))  #205 (line in Coconut source)
    assert error.endswith("Exit code: 2\nStderr:\nBAD\n")  #206 (line in Coconut source)
    assert "Original command line: helper" in error, _coconut_assert_msg('"Original command line: helper" in error', 'error', error)  #207 (line in Coconut source)
    more = fails(_helper, "oMORE eBAD x", WithStdout(True), WithStderr(False), quiet)  #208 (line in Coconut source)
    assert more.endswith("Stdout:\nMORE\n")  #209 (line in Coconut source)
    assert "not_a_process" in fails(Shell(), "not_a_process foo", EchoStderr(False))  #210 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(cmdIO_("not_a_process foo"))), FileNotFoundError)  #211 (line in Coconut source)
    assert capfd.readouterr() == ("", "")  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_commands_that_fail)  #200 (line in Coconut source)


def test_commands_write_to_files(capfd: T.Any) -> None:  #215 (line in Coconut source)
    unIO(  #216 (line in Coconut source)
        cmdIO_(  #217 (line in Coconut source)
            _helper, "ofoo w0.1 ebar w0.1 obaz", FileStdout("file"), FileStderr("file")))  #218 (line in Coconut source)
    assert read("file") == "foo\nbar\nbaz\n"  #221 (line in Coconut source)
    assert (  #222 (line in Coconut source)
        unIO(cmdIO(Stderr, _helper, "ofoo ebar", FileStdout("out"), FileStderr("err")))  #223 (line in Coconut source)
        == "bar\n")  #224 (line in Coconut source)
    assert (read("out"), read("err")) == ("foo\n", "bar\n")  #226 (line in Coconut source)
    assert capfd.readouterr() == ("", "")  #227 (line in Coconut source)
    unIO(cmdIO_(_helper, "oprinted"))  #228 (line in Coconut source)
    assert capfd.readouterr() == ("printed\n", "")  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_commands_write_to_files)  #215 (line in Coconut source)


def test_stopping_commands() -> None:  #232 (line in Coconut source)
    start = time.monotonic()  #233 (line in Coconut source)
    assert unIO(cmdIO((Exit, Stderr), Timeout(0.3), _helper, "w20"))[0] != ExitSuccess()  #234 (line in Coconut source)
    assert unIO(timeout(300000, cmdIO((Stdout, Stderr), _helper, "w20"))) == nothing  #235 (line in Coconut source)
# (what the command started stops too)
    assert unIO(timeout(500000, cmdIO((Stdout, Stderr), _helper, "s20"))) == nothing  #237 (line in Coconut source)
    assert time.monotonic() - start < 15  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stopping_commands)  #232 (line in Coconut source)


def test_background_commands() -> None:  #241 (line in Coconut source)
    process = unIO(cmdIO(Process, _helper, "w0.3 ohello", FileStdout("file")))  #242 (line in Coconut source)
    assert process.popen.poll() is None  #243 (line in Coconut source)
    assert process.popen.wait() == 0  #244 (line in Coconut source)
    assert read("file") == "hello\n"  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_background_commands)  #241 (line in Coconut source)


def test_commands_in_rules() -> None:  #248 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out",  #249 (line in Coconut source)
        (lambda out: (bind)(cmd(Stdout, "echo", ["a b",]), (lambda text: writeFile_(out, text)))))  #250 (line in Coconut source)
    messages = build(rules, "out", "--verbose")  #252 (line in Coconut source)
    assert read("out") == "a b\n" and "echo 'a b'" in messages  #253 (line in Coconut source)
    assert "# echo (for out)" in build(rules, "out", "--rebuild")  #254 (line in Coconut source)
    build(all_of(phony("x", cmd_("not_a_process")), want(["x",])), "--skip-commands")  #255 (line in Coconut source)
    assert (  #256 (line in Coconut source)
        "x\n"  #257 (line in Coconut source)
        in crash(phony("x", command(Stdout, [], "not_a_process", ["x",])), "x") + "\n")  #258 (line in Coconut source)


# Threads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_commands_in_rules)  #248 (line in Coconut source)


def test_parallel() -> None:  #265 (line in Coconut source)
    active = threading.Semaphore(5)  #266 (line in Coconut source)
    peaks: T.List[int] = []  #267 (line in Coconut source)

    def act() -> None:  #269 (line in Coconut source)
        with active:  #270 (line in Coconut source)
            peaks.append(T.cast(T.Any, active)._value)  #271 (line in Coconut source)
            time.sleep(0.05)  #272 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(act)  #269 (line in Coconut source)


    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #274 (line in Coconut source)
        if TYPE_CHECKING:  #274 (line in Coconut source)
            out = _coconut.typing.cast(_coconut.typing.Any, None)  #274 (line in Coconut source)
        else:  #274 (line in Coconut source)
            try: out = _coconut_lambda_locals_0['out'] if 'out' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #274 (line in Coconut source)
            except _coconut.NameError: pass  #274 (line in Coconut source)
        @_coconut_tco  #274 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #274 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)
            _coconut_match_check_0 = False  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #274 (line in Coconut source)
                a = _coconut_sentinel  #274 (line in Coconut source)
                b = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #279 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
            if _coconut_match_args_len == 1:  #274 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #274 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #274 (line in Coconut source)
                    _coconut_match_set_name_a = _coconut_match_temp_0[0]  #274 (line in Coconut source)
                    _coconut_match_set_name_b = _coconut_match_temp_0[1]  #274 (line in Coconut source)
                    if not _coconut_match_kwargs:  #274 (line in Coconut source)
                        _coconut_match_check_0 = True  #274 (line in Coconut source)
            if _coconut_match_check_0:  #274 (line in Coconut source)
                a = _coconut_match_set_name_a  #274 (line in Coconut source)
                b = _coconut_match_set_name_b  #274 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #274 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'"pair" %> (out => readFile_("A") `par` readFile_("B") `bind` (def ((a, b)) => writeFile_(out, a + b))),\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #274 (line in Coconut source)
            if _coconut_match_check_0 is False:  #274 (line in Coconut source)
                raise _coconut_FunctionMatchError('"pair" %> (out => readFile_("A") `par` readFile_("B") `bind` (def ((a, b)) => writeFile_(out, a + b))),', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
            return _coconut_tail_call_of(writeFile_)(out, a + b)  #279 (line in Coconut source)

        return _coconut_lambda_0  #274 (line in Coconut source)
    rules = all_of(  #274 (line in Coconut source)
        phony("parallel", parallel([do_io(act) for _ in range(8)])), (_coconut_op_U25_U3e)(  #275 (line in Coconut source)
        "nested", (lambda out: (bind)(forP(range(5), lambda n: parallel([pure(n * i) for i in range(5)])),  #276 (line in Coconut source)
            (lambda xs: writeFile_(out, str(sum(map(sum, xs))))))))  #277 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #278 (line in Coconut source)
        "pair", (lambda out: (bind)((par)(readFile_("A"), readFile_("B")), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or (lambda: (lambda: out, ))))))),  #279 (line in Coconut source)
        phony("fails", parallel([do_io(lambda: 1 // 0), *([log("x"),] * 5)])))  #280 (line in Coconut source)
    write("A", "a")  #282 (line in Coconut source)
    write("B", "b")  #283 (line in Coconut source)
    build(rules, "parallel", "-j1")  #284 (line in Coconut source)
    one_by_one = min(peaks)  #285 (line in Coconut source)
    build(rules, "parallel", "-j5")  #286 (line in Coconut source)
    assert (one_by_one, min(peaks)) == (4, 0)  #287 (line in Coconut source)
    build(rules, "nested", "pair", "-j3")  #288 (line in Coconut source)
    assert (read("nested"), read("pair")) == ("100", "ab")  #289 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "fails", "-j1")  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parallel)  #265 (line in Coconut source)


def test_rules_run_at_the_same_time() -> None:  #293 (line in Coconut source)
    barrier = threading.Barrier(6, timeout=20)  #294 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.x", (lambda out: (seqM)(do_io(barrier.wait), writeFile_(out, ""))))  #295 (line in Coconut source)
    build(rules, *(f"{i}.x" for i in range(6)), "-j6")  #296 (line in Coconut source)
    assert barrier.broken is False, _coconut_assert_msg('barrier.broken is False', 'barrier.broken', barrier.broken)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rules_run_at_the_same_time)  #293 (line in Coconut source)


def test_a_failure_stops_what_is_running() -> None:  #300 (line in Coconut source)
    rules = all_of(  #301 (line in Coconut source)
        phony("fast", (seqM)(do_io(lambda: time.sleep(0.1)), do_io(lambda: 1 // 0))),  #302 (line in Coconut source)
        phony("slow", (seqM)(  #303 (line in Coconut source)
            (seqM)(  #304 (line in Coconut source)
        do_io(lambda: threading.Event().wait(0.1)), parallel([])),  #303 (line in Coconut source)
            cmd_(_helper, "w20", Stdin("")))))  #304 (line in Coconut source)
    start = time.monotonic()  #306 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "fast", "slow", "-j2")  #307 (line in Coconut source)
    assert time.monotonic() - start < 15  #308 (line in Coconut source)


# Resources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_failure_stops_what_is_running)  #300 (line in Coconut source)


def test_resources() -> None:  #314 (line in Coconut source)
    inside: T.List[int] = []  #315 (line in Coconut source)
    most: T.List[int] = []  #316 (line in Coconut source)

    @do  #318 (line in Coconut source)
    async def rules():  #319 (line in Coconut source)
        resource = await newResource("test", 2)  #320 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #321 (line in Coconut source)
            "c_*", (lambda out:  #322 (line in Coconut source)
            (seqM)(  #327 (line in Coconut source)
            withResource(resource, 1, do_io(lambda: (  #322 (line in Coconut source)
                inside.append(1),  #323 (line in Coconut source)
                most.append(len(inside)),  #324 (line in Coconut source)
                time.sleep(0.03),  #325 (line in Coconut source)
                inside.pop()))),  #326 (line in Coconut source)
            writeFile_(out, "")))),  #327 (line in Coconut source)
            phony("needs", withResource(resource, 1, need(["c_other",]))),  #328 (line in Coconut source)
            phony("too many", withResource(resource, 3, pure(()))))  #329 (line in Coconut source)


    build(rules(), *(f"c_{i}" for i in range(8)), "-j6")  #332 (line in Coconut source)
    assert (max(most), inside) == (2, [])  #333 (line in Coconut source)
    error = crash(rules(), "needs")  #334 (line in Coconut source)
    assert "cannot currently introduce a dependency" in error.lower() and "test" in error  #335 (line in Coconut source)
    assert "3" in crash(rules(), "too many")  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resources)  #314 (line in Coconut source)


def test_other_rules_run_while_one_waits() -> None:  #339 (line in Coconut source)
    @do  #340 (line in Coconut source)
    async def rules():  #341 (line in Coconut source)
        lock = await newResource("lock", 1)  #342 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #343 (line in Coconut source)
            "lock*",  #344 (line in Coconut source)
                (lambda out: (seqM)(  #345 (line in Coconut source)
                (seqM)(  #347 (line in Coconut source)
                withResource(lock, 1, do_io(lambda: time.sleep(0.2))), log(  #345 (line in Coconut source)
                    "L")),  #346 (line in Coconut source)
                writeFile_(out, ""))))  #347 (line in Coconut source)
            , (_coconut_op_U25_U3e)(  #348 (line in Coconut source)
            "free*", (lambda out: (seqM)(log("f"), writeFile_(out, "")))))  #349 (line in Coconut source)


    build(rules(), "lock1", "lock2", *(f"free{i}" for i in range(10)), "-j2")  #352 (line in Coconut source)
    assert logged() == "ffffffffffLL"  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_rules_run_while_one_waits)  #339 (line in Coconut source)


def test_throttles() -> None:  #356 (line in Coconut source)
    @do  #357 (line in Coconut source)
    async def rules():  #358 (line in Coconut source)
        throttle = await newThrottle("throttle", 2, 0.2)  #359 (line in Coconut source)
        return (_coconut_op_U25_U3e)("*.t",  #360 (line in Coconut source)
            (lambda out: (seqM)(withResource(throttle, 1, log("x")), writeFile_(out, ""))))  #361 (line in Coconut source)


    start = time.monotonic()  #364 (line in Coconut source)
    build(rules(), *(f"{i}.t" for i in range(6)), "-j4")  #365 (line in Coconut source)
    assert (time.monotonic() - start >= 0.4, logged()) == (True, "xxxxxx")  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throttles)  #356 (line in Coconut source)


def test_reschedule() -> None:  #369 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.*",  #370 (line in Coconut source)
        (lambda out: (seqM)((seqM)((reschedule(int(out[-1])) if out[-1] != "0" else pure(())), log(out[-1])), writeFile_(  #371 (line in Coconut source)
            out, ""))))  #372 (line in Coconut source)
    build(rules, "foo.1", "bar.1", "baz.0", "qux.2")  #375 (line in Coconut source)
    assert logged() == "0211"  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reschedule)  #369 (line in Coconut source)


def test_batches() -> None:  #379 (line in Coconut source)
    @_coconut_tco  #380 (line in Coconut source)
    def _coconut_lambda_1(out: str):  #381 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(need([out[:-3] + "in",]), pure(out))  #381 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #380 (line in Coconut source)
        lambda: {"str": lambda: str})  #381 (line in Coconut source)



    rules = all_of(  #380 (line in Coconut source)
        batch(3, (lambda act: (_coconut_op_U25_U3e)("*.out", act)), (_coconut_lambda_1), lambda outs: ((seqM)(  #381 (line in Coconut source)
            log(f"{len(outs)}"),  #382 (line in Coconut source)
            do_io(lambda: [write(out, read(out[:-3] + "in")) for out in outs])))),  #383 (line in Coconut source)
        want([f"{i}.out" for i in range(1, 7)]))  #385 (line in Coconut source)
    consume((write(f"{i}.in", str(i)) for i in range(1, 7)))  #387 (line in Coconut source)
    build(rules, "-j2")  #388 (line in Coconut source)
    assert len(logged()) < 6  #389 (line in Coconut source)
    write("2.in", "22")  #390 (line in Coconut source)
    write("5.in", "55")  #391 (line in Coconut source)
    build(rules)  #392 (line in Coconut source)
    assert (logged(), read("2.out"), read("5.out"), read("6.out")) == (  #393 (line in Coconut source)
        "2", "22", "55", "6")  #394 (line in Coconut source)


# Caches and temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_batches)  #379 (line in Coconut source)


def test_caches() -> None:  #401 (line in Coconut source)
    @do  #402 (line in Coconut source)
    async def rules():  #403 (line in Coconut source)
        @_coconut_tco  #404 (line in Coconut source)
        def _coconut_lambda_2(path: str):  #406 (line in Coconut source)
            return _coconut_tail_call_of((bind))(readFile_(path),  #406 (line in Coconut source)
                        (lambda text: (seqM)(log("1"), pure(sum(map(str.isdigit, text))))))  #407 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"str": lambda: str})  #404 (line in Coconut source)



        digits = await newCache(  #404 (line in Coconut source)
            (_coconut_lambda_2))  #405 (line in Coconut source)
        started = await newCache(  #411 (line in Coconut source)
            lambda _: (seqM)(writeFile_("compiler", "on"), runAfter(  #412 (line in Coconut source)
                IO(lambda: write("compiler", "off")))))  #413 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #416 (line in Coconut source)
            "*.out*",  #417 (line in Coconut source)
                (lambda out: (bind)(digits(out.split(".")[0] + ".txt"),  #418 (line in Coconut source)
                    (lambda n: writeFile_(out, str(n))))))  #419 (line in Coconut source)
            , (_coconut_op_U25_U3e)(  #421 (line in Coconut source)
            "*.lang",  #422 (line in Coconut source)
                (lambda out: (seqM)(started(()), do_io(lambda: write(out, read("compiler")))))))  #423 (line in Coconut source)


    @_coconut_tco  #427 (line in Coconut source)
    def runs(*args: str) -> str:  #427 (line in Coconut source)
        build(rules(), *args)  #428 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #429 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #427 (line in Coconut source)


    write("vowels.txt", "abc123a")  #431 (line in Coconut source)
    first = [runs("vowels.out1", "vowels.out2", "-j3"), runs("vowels.out2")]  #432 (line in Coconut source)
    write("vowels.txt", "12xyz34")  #433 (line in Coconut source)
# (each of them depends on the file, even though only one of them read it)
    assert first + [runs("vowels.out2"), runs("vowels.out1")] == ["1", "", "1", "1"]  #435 (line in Coconut source)
    build(rules(), "foo.lang", "bar.lang")  #436 (line in Coconut source)
    assert (read("foo.lang"), read("bar.lang"), read("compiler")) == ("on", "on", "off")  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_caches)  #401 (line in Coconut source)


def test_temporary_files() -> None:  #440 (line in Coconut source)
    paths: T.List[str] = []  #441 (line in Coconut source)

    @_coconut_tco  #443 (line in Coconut source)
    def note(path: str) -> Action[T.Any]:  #443 (line in Coconut source)
        return _coconut_tail_call_of(do_io)(  #443 (line in Coconut source)
            lambda: paths.append(path) if os.path.exists(path) else None)  #444 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"str": lambda: str, "Action": lambda: Action, "T": lambda: T})  #443 (line in Coconut source)


    rules = all_of(  #447 (line in Coconut source)
        phony("file", withTempFile(note)),  #448 (line in Coconut source)
        phony("fails", withTempFile(lambda path: (seqM)(note(path), do_io(lambda: 1 // 0)))),  #449 (line in Coconut source)
        phony(  #450 (line in Coconut source)
            "directory",  #451 (line in Coconut source)
            withTempDir(  #452 (line in Coconut source)
                lambda path: (seqM)(note(path), writeFile_(os.path.join(path, "x"), "")))))  #453 (line in Coconut source)
    build(rules, "file", "directory")  #457 (line in Coconut source)
    crash(rules, "fails")  #458 (line in Coconut source)
    assert (len(paths), any(map(os.path.exists, paths))) == (3, False)  #459 (line in Coconut source)


# Errors in rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temporary_files)  #440 (line in Coconut source)


def test_catching_errors() -> None:  #465 (line in Coconut source)
    attempts = iter(count())  #466 (line in Coconut source)
    fail = do_io(lambda: 1 // 0)  #467 (line in Coconut source)
    rules = all_of(  #468 (line in Coconut source)
        phony("finally", actionFinally(log("a"), IO(lambda: append("log", "b")))),  #469 (line in Coconut source)
        phony("finally fails", actionFinally(fail, IO(lambda: append("log", "c")))),  #470 (line in Coconut source)
        phony("on exception", actionOnException(log("d"), IO(lambda: append("log", "?")))),  #471 (line in Coconut source)
        phony("exception", actionOnException(fail, IO(lambda: append("log", "e")))),  #472 (line in Coconut source)
        phony(  #473 (line in Coconut source)
            "bracket",  #474 (line in Coconut source)
            actionBracket(  #475 (line in Coconut source)
                IO(lambda: 5), lambda n: IO(lambda: append("log", str(n))), lambda n: log(str(n + 1)))),  #476 (line in Coconut source)
        phony("catch", actionCatch(fail, lambda _: log("f"))),  #479 (line in Coconut source)
        phony("need", actionCatch(need(["finally fails",]), lambda _: log("?"))),  #480 (line in Coconut source)
        phony("retry", actionRetry(4, do_io(lambda: 1 // max(0, next(attempts) - 2)))),  #481 (line in Coconut source)
        phony("give up", actionRetry(2, (seqM)(log("r"), fail))))  #482 (line in Coconut source)
    build(rules, "finally", "on exception", "bracket", "catch", "retry")  #484 (line in Coconut source)
    assert logged() == "abd65f"  #485 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "finally fails")  #486 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "give up")  #487 (line in Coconut source)
# (what a rule needs has failed for good)
    assert "ZeroDivisionError" in crash(rules, "need")  #489 (line in Coconut source)
    assert logged() == "crrc"  #490 (line in Coconut source)


# Sharing what was built:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catching_errors)  #465 (line in Coconut source)


class Contents(_coconut.typing.NamedTuple("Contents", [("path", 'str')]), RuleResult[str]):  #496 (line in Coconut source)
    __slots__ = ()  #496 (line in Coconut source)
    _coconut_is_data = True  #496 (line in Coconut source)
    __match_args__ = ('path',)  #496 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #496 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #496 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #496 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #496 (line in Coconut source)
    def __eq__(self, other):  #496 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #496 (line in Coconut source)
    def __hash__(self):  #496 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #496 (line in Coconut source)
    if not TYPE_CHECKING:  #496 (line in Coconut source)
        path: str  #496 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #496 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #496 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #496 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #496 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #496 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #496 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #496 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #496 (line in Coconut source)


@pytest.mark.parametrize("how", ["--share-copy", "--share-symlink"])  #499 (line in Coconut source)
def test_sharing(how: str) -> None:  #500 (line in Coconut source)
    @_coconut_tco  #501 (line in Coconut source)
    def rules(broken: bool):  #501 (line in Coconut source)
        stop = do_io(lambda: 1 // 0) if broken else pure(())  #502 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #503 (line in Coconut source)
            phony("Phony", pure(())), (_coconut_op_U25_U3e)(  #504 (line in Coconut source)
            "File", (lambda out: (seqM)(stop, copyFile_("In", out)))), (_coconut_op_U25_U3e)(  #505 (line in Coconut source)
            "Phony.txt", (lambda out: (seqM)(need(["Phony",]), copyFile_("In", out)))),  #506 (line in Coconut source)
            addOracleCache(Contents, lambda question: (seqM)(stop, readFile_(question.path))), (_coconut_op_U25_U3e)(  #507 (line in Coconut source)
            "Oracle",  #508 (line in Coconut source)
                (lambda out: (bind)((seqM)(historyDisable, askOracle(Contents("In"))),  #509 (line in Coconut source)
                    (lambda text: writeFile_(out, text)))))  #510 (line in Coconut source)
            , (_coconut_op_U26_U25_U3e)(  #512 (line in Coconut source)
            ["Files1", "Files2"],  #513 (line in Coconut source)
                (lambda outs: (seqM)((seqM)(stop, copyFile_("In", outs[0])), copyFile_(  #514 (line in Coconut source)
                    "In", outs[1])))))  #515 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"bool": lambda: bool})  #501 (line in Coconut source)


    outs = ["File", "Oracle", "Files1", "Files2", "Phony.txt"]  #520 (line in Coconut source)

    def runs(broken: bool, *args: str) -> T.Set[str]:  #522 (line in Coconut source)
        build(rules(broken), "--share=shared", how, *args, *outs)  #523 (line in Coconut source)
        return set(map(read, outs))  #524 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"bool": lambda: bool, "str": lambda: str, "T": lambda: T})  #522 (line in Coconut source)


    write("In", "1")  #526 (line in Coconut source)
    assert runs(False) == {"1"}  #527 (line in Coconut source)
    write("In", "2")  #528 (line in Coconut source)
    assert runs(False) == {"2"}  #529 (line in Coconut source)
    write("In", "1")  #530 (line in Coconut source)
    crash(rules(True), "File")  #531 (line in Coconut source)
    assert runs(True) == {"1"}  #532 (line in Coconut source)
    consume(map(os.remove, outs))  #533 (line in Coconut source)
    write("In", "2")  #534 (line in Coconut source)
    assert runs(True) == {"2"}  #535 (line in Coconut source)
    assert runs(True, "--metadata=elsewhere") == {"2"}  #536 (line in Coconut source)
    write("In", "3")  #537 (line in Coconut source)
    assert raised(lambda: runs(True)) is not None  #538 (line in Coconut source)


# Databases:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sharing)  #499 (line in Coconut source)


def test_databases() -> None:  #544 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #545 (line in Coconut source)
        "*.out",  #546 (line in Coconut source)
            (lambda out: (seqM)(  #547 (line in Coconut source)
            (seqM)(  #549 (line in Coconut source)
            log("x"), runAfter(  #547 (line in Coconut source)
                IO(lambda: append("after", "!")))),  #548 (line in Coconut source)
            copyFile_(out[:-3] + "in", out))))  #549 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #550 (line in Coconut source)
        "*.err", (lambda _: do_io(lambda: 1 // 0))))  #551 (line in Coconut source)
    write("a.in", "a")  #553 (line in Coconut source)
    write("b.in", "b")  #554 (line in Coconut source)
    opts = shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(())))  #555 (line in Coconut source)
    opened, close = unIO(shakeOpenDatabase(opts, rules))  #556 (line in Coconut source)
    db = unIO(opened)  #557 (line in Coconut source)
    results, after = unIO(shakeRunDatabase(db, [(seqM)(need(["a.out",]), pure(12)),]))  #558 (line in Coconut source)
    assert (results, logged()) == ([12,], "x")  #559 (line in Coconut source)
    write("a.in", "A")  #560 (line in Coconut source)
    unIO(shakeRunDatabase(db, [need(["a.out", "b.out"]),]))  #561 (line in Coconut source)
    assert (read("a.out"), logged()) == ("A", "xx")  #562 (line in Coconut source)
    again, _ = unIO(shakeRunDatabase(db, [(seqM)(need(["a.out",]), pure(13)), pure(14)]))  #563 (line in Coconut source)
    assert (again, logged()) == ([13, 14], "")  #564 (line in Coconut source)
    assert sorted(unIO(shakeLiveFilesDatabase(db))) == ["a.in", "a.out"]  #565 (line in Coconut source)
    unIO(shakeProfileDatabase(db, "report.json"))  #566 (line in Coconut source)
    assert "a.out" in json.dumps(json.loads(read("report.json")))  #567 (line in Coconut source)
    unIO(close)  #568 (line in Coconut source)
    assert "already closed" in str(raised(lambda: unIO(shakeRunDatabase(db, []))))  #569 (line in Coconut source)
    assert not os.path.exists("after")  #570 (line in Coconut source)
    unIO(shakeRunAfter(opts, after))  #571 (line in Coconut source)
    assert read("after") == "!"  #572 (line in Coconut source)

    errors: T.List[str] = []  #574 (line in Coconut source)

    @do  #576 (line in Coconut source)
    async def failing(database: T.Any) -> IO[Unit]:  #577 (line in Coconut source)
        await IO(  #578 (line in Coconut source)
            lambda: errors.append(  #579 (line in Coconut source)
                str(  #580 (line in Coconut source)
                    raised(  #581 (line in Coconut source)
                        lambda: unIO(  #582 (line in Coconut source)
                            shakeRunDatabase(database, [need(["foo.err", "bar.err"]),]))))))  #583 (line in Coconut source)
        return (bind)(shakeErrorsDatabase(database),  #589 (line in Coconut source)
            (lambda found: IO(lambda: (() if (__coconut_none_coalesce_0__ := errors.extend(sorted((name for name, _ in found)))) is None else __coconut_none_coalesce_0__))))  #590 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"T": lambda: T, "IO": lambda: IO, "Unit": lambda: Unit})  #576 (line in Coconut source)


    unIO(shakeWithDatabase(opts._replace(shakeStaunch=True), rules, failing))  #593 (line in Coconut source)
    assert ("ZeroDivisionError" in errors[0], errors[1:]) == (  #594 (line in Coconut source)
        True, ["bar.err", "foo.err"])  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_databases)  #544 (line in Coconut source)


@pytest.mark.parametrize("cut", [1, 7, 30])  #599 (line in Coconut source)
def test_databases_that_were_cut_short(cut: int) -> None:  #600 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.out", (lambda out: (seqM)(log("x"), copyFile_(out[:-3] + "in", out))))  #601 (line in Coconut source)
    write("a.in", "a")  #602 (line in Coconut source)
    write("b.in", "b")  #603 (line in Coconut source)
    build(rules, "a.out")  #604 (line in Coconut source)
    build(rules, "b.out")  #605 (line in Coconut source)
    logged()  #606 (line in Coconut source)
    path = max((  #607 (line in Coconut source)
            os.path.join(".shake", name)  #609 (line in Coconut source)
            for name in os.listdir(".shake")  #610 (line in Coconut source)
            if os.path.isfile(os.path.join(".shake", name))),  #611 (line in Coconut source)
        key=os.path.getsize)  #613 (line in Coconut source)
    os.truncate(path, os.path.getsize(path) - cut)  #615 (line in Coconut source)
    build(rules, "a.out", "b.out")  #616 (line in Coconut source)
# (at most the last thing that was written is lost)
    assert logged() in ("", "x")  #618 (line in Coconut source)
    build(rules, "a.out", "b.out")  #619 (line in Coconut source)
    assert logged() == ""  #620 (line in Coconut source)


# Other kinds of rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_databases_that_were_cut_short)  #599 (line in Coconut source)


class Package(_coconut.typing.NamedTuple("Package", [("name", 'str')]), RuleResult[int]):  #626 (line in Coconut source)
    __slots__ = ()  #626 (line in Coconut source)
    _coconut_is_data = True  #626 (line in Coconut source)
    __match_args__ = ('name',)  #626 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #626 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #626 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #626 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #626 (line in Coconut source)
    def __eq__(self, other):  #626 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #626 (line in Coconut source)
    def __hash__(self):  #626 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #626 (line in Coconut source)
    if not TYPE_CHECKING:  #626 (line in Coconut source)
        name: str  #626 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #626 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #626 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #626 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #626 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #626 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #626 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #626 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #626 (line in Coconut source)


@_coconut_tco  #629 (line in Coconut source)
def _run_package(  #629 (line in Coconut source)
    key: Package,  #630 (line in Coconut source)
    old: Maybe[bytes],  #631 (line in Coconut source)
    mode: RunMode  #632 (line in Coconut source)
    ) -> Action[RunResult[int]]:  #633 (line in Coconut source)
    if (isinstance)(old, Just) and mode == RunDependenciesSame():  #636 (line in Coconut source)
        return _coconut_tail_call_of(pure)(RunResult(ChangedNothing(), old.x, decode(int, old.x)))  #635 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readFile_(key.name), (lambda text: (seqM)(log("p"), pure(RunResult(  #637 (line in Coconut source)
            ChangedRecomputeDiff(), encode(len(text)), len(text))))))  #638 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_package)  #629 (line in Coconut source)


def test_builtin_rules() -> None:  #643 (line in Coconut source)
    rules = all_of(  #644 (line in Coconut source)
        addBuiltinRule(Package, noLint, noIdentity, _run_package), (_coconut_op_U25_U3e)(  #645 (line in Coconut source)
        "out",  #646 (line in Coconut source)
            (lambda out: (bind)(apply1(Package("in")),  #647 (line in Coconut source)
                (lambda n: (seqM)(log("!"), writeFile_(out, str(n))))))))  #648 (line in Coconut source)
    write("in", "abc")  #652 (line in Coconut source)
    build(rules, "out")  #653 (line in Coconut source)
    build(rules, "out")  #654 (line in Coconut source)
    assert (read("out"), logged()) == ("3", "p!")  #655 (line in Coconut source)
    write("in", "abcd")  #656 (line in Coconut source)
    build(rules, "out")  #657 (line in Coconut source)
    assert (read("out"), logged()) == ("4", "p!")  #658 (line in Coconut source)


# Settings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builtin_rules)  #643 (line in Coconut source)


def test_config_files() -> None:  #664 (line in Coconut source)
    rules = all_of(  #665 (line in Coconut source)
        usingConfigFile("config"), (_coconut_op_U25_U3e)(  #666 (line in Coconut source)
        "*.var",  #667 (line in Coconut source)
            (lambda out: (bind)(getConfig(out[:-4].upper()),  #668 (line in Coconut source)
                (lambda x: (seqM)(log(out[0]), writeFile_(out, fromMaybe("", x)))))))  #669 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #671 (line in Coconut source)
        "keys",  #672 (line in Coconut source)
            (lambda out: (bind)(getConfigKeys,  #673 (line in Coconut source)
                (lambda names: (seqM)(log("k"), writeFile_(out, " ".join(names))))))),  #674 (line in Coconut source)
        want(["hsflags.var", "cflags.var", "none.var", "keys"]))  #677 (line in Coconut source)
    write(  #679 (line in Coconut source)
        "config",  #680 (line in Coconut source)
        "# flags\nHEADERS_DIR = /path/to/dir\nCFLAGS = -O2 $\n    -I${HEADERS_DIR} -g\nHSFLAGS=-O2\n")  #681 (line in Coconut source)
    build(rules)  #683 (line in Coconut source)
    assert [read("cflags.var"), read("hsflags.var"), read("none.var"), read("keys")] == [  #684 (line in Coconut source)
        "-O2 -I/path/to/dir -g", "-O2", "", "CFLAGS HEADERS_DIR HSFLAGS"]  #685 (line in Coconut source)
    assert sorted(logged()) == ["c", "h", "k", "n"]  #687 (line in Coconut source)
    append("config", "CFLAGS = $CFLAGS -w\n")  #688 (line in Coconut source)
    build(rules)  #689 (line in Coconut source)
    assert (read("cflags.var"), logged()) == ("-O2 -I/path/to/dir -g -w", "c")  #690 (line in Coconut source)
    write("more", "A = ${SOURCE}/a\n")  #691 (line in Coconut source)
    write("config", "include more\nrule cc\n  command = gcc\n\nB = $$$A\n")  #692 (line in Coconut source)
    assert dict(unIO(readConfigFileWithEnv([("SOURCE", "/src"),], "config"))) == {  #693 (line in Coconut source)
        "SOURCE": "/src", "A": "/src/a", "B": "$/src/a"}  #694 (line in Coconut source)
    write("config", "nonsense\n")  #696 (line in Coconut source)
    assert "nonsense" in str(raised(lambda: unIO(readConfigFileWithEnv([], "config"))))  #697 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_config_files)  #664 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #700 (line in Coconut source)
    ("", []),  #701 (line in Coconut source)
    ("a:b c\ndef : ee", [("a", ["b", "c"]), ("def", ["ee",])]),  #702 (line in Coconut source)
    ("a: #comment\n#comment : b\nc : d", [("a", []), ("c", ["d",])]),  #703 (line in Coconut source)
    ("a \\\n\t:b", [("a", ["b",]),]),  #704 (line in Coconut source)
    ("#comment\\    a : b", []),  #705 (line in Coconut source)
    ("a: b c \\\n    d e\n\nf:g", [("a", ["b", "c", "d", "e"]), ("f", ["g",])]),  #706 (line in Coconut source)
    ("foo/bar: \\\r\n c:/a1 \\\r\n x\r\n", [("foo/bar", ["c:/a1", "x"]),]),  #707 (line in Coconut source)
    ("output.o: src/file/with\\ space.cpp", [("output.o", ["src/file/with space.cpp",]),]),  #708 (line in Coconut source)
    ("a: b\\  c", [("a", ["b ", "c"]),]),  #709 (line in Coconut source)
    ("a: b\\ c\\ d e", [("a", ["b c d", "e"]),])])  #710 (line in Coconut source)
def test_makefiles(text: str, expected: T.Any) -> None:  #712 (line in Coconut source)
    assert parseMakefile(text) == expected  #713 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_makefiles)  #700 (line in Coconut source)


def test_needing_what_a_makefile_says() -> None:  #716 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out",  #717 (line in Coconut source)
        (lambda out:  #718 (line in Coconut source)
        (seqM)((seqM)(  #721 (line in Coconut source)
        (seqM)(  #720 (line in Coconut source)
        do_io(  #718 (line in Coconut source)
            lambda: write("out.m", "out: in1 in2")),  #719 (line in Coconut source)
        needMakefileDependencies("out.m")),  #720 (line in Coconut source)
        log("!")), writeFile_(out, ""))))  #721 (line in Coconut source)
    write("in1", "")  #723 (line in Coconut source)
    write("in2", "")  #724 (line in Coconut source)
    build(rules, "out")  #725 (line in Coconut source)
    build(rules, "out")  #726 (line in Coconut source)
    write("in2", "x")  #727 (line in Coconut source)
    build(rules, "out")  #728 (line in Coconut source)
    assert logged() == "!!"  #729 (line in Coconut source)


# Command lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_needing_what_a_makefile_says)  #716 (line in Coconut source)


def test_more_flags() -> None:  #735 (line in Coconut source)
    flags = [  #736 (line in Coconut source)
        Option("", ["shout",], NoArg(Right(str.upper)), "Shouts"),  #737 (line in Coconut source)
        Option(  #738 (line in Coconut source)
            "s", ["say",], ReqArg((lambda text: Right(lambda old: old + text)), "TEXT"), "Says more")]  #739 (line in Coconut source)
    rules = lambda said: (_coconut_op_U25_U3e)("*", (lambda out: writeFile_(out, said)))  #742 (line in Coconut source)
    unIO(withArgs(["--say=abc", "-s", "d", "--shout", "out"], shakeArgsAccumulate(  #743 (line in Coconut source)
        shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(()))),  #744 (line in Coconut source)
        flags,  #745 (line in Coconut source)
        ">",  #746 (line in Coconut source)
        lambda said, targets: pure(Just(all_of(rules(said), want(targets)))))))  #747 (line in Coconut source)
    assert read("out") == ">ABCD"  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_more_flags)  #735 (line in Coconut source)


def test_pruning() -> None:  #752 (line in Coconut source)
    rules = lambda version: all_of((_coconut_op_U25_U3e)(  #753 (line in Coconut source)
        "*.out", (lambda out: writeFile_(out, ""))),  #754 (line in Coconut source)
        want([f"{i}.out" for i in range(version)]))  #755 (line in Coconut source)
    opts = shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(())))  #757 (line in Coconut source)

    @_coconut_tco  #759 (line in Coconut source)
    def prune(live: T.List[str]) -> IO[T.Any]:  #759 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: [  #759 (line in Coconut source)
            os.remove(name)  #760 (line in Coconut source)
            for name in os.listdir(".")  #761 (line in Coconut source)
            if name.endswith(".out") and name not in live])  #762 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prune, None, lambda: {"T": lambda: T, "str": lambda: str, "IO": lambda: IO})  #759 (line in Coconut source)


    unIO(withArgs([], shakeArgsPrune(opts, prune, rules(4))))  #765 (line in Coconut source)
    before = sorted((name for name in os.listdir(".") if name.endswith(".out")))  #766 (line in Coconut source)
    unIO(withArgs(["--prune",], shakeArgsPrune(opts, prune, rules(2))))  #767 (line in Coconut source)
    assert (before, sorted((name for name in os.listdir(".") if name.endswith(".out")))) == (  #768 (line in Coconut source)
        ["0.out", "1.out", "2.out", "3.out"], ["0.out", "1.out"])  #769 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pruning)  #752 (line in Coconut source)
