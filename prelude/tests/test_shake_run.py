#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x83c3d387

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_shake_run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Running Development.Shake's builds: commands, threads, resources, and databases."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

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
    assert "Original command line: helper" in error, TYPE_CHECKING or _coconut_assert_msg('"Original command line: helper" in error', 'error', error)  #207 (line in Coconut source)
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
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #274 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #274 (line in Coconut source)
                a = _coconut_sentinel  #274 (line in Coconut source)
                b = _coconut_sentinel  #274 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #274 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #274 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #274 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #274 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #274 (line in Coconut source)
            if _coconut_match_kwargs:  #274 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)
            a = _coconut_match_set_name_a  #274 (line in Coconut source)
            b = _coconut_match_set_name_b  #274 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #274 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #274 (line in Coconut source)
            return _coconut_tail_call_of(writeFile_)(out, a + b)  #281 (line in Coconut source)

        return _coconut_lambda_0  #274 (line in Coconut source)
    rules = all_of(  #274 (line in Coconut source)
        phony("parallel", parallel([do_io(act) for _ in range(8)])), (_coconut_op_U25_U3e)(  #275 (line in Coconut source)
        "nested", (lambda out: (bind)(forP(range(5), lambda n: parallel([pure(n * i) for i in range(5)])),  #276 (line in Coconut source)
            (lambda xs: writeFile_(out, str(sum(map(sum, xs))))))))  #277 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #278 (line in Coconut source)
        "pair",  #279 (line in Coconut source)
            (lambda out: (bind)((par)(readFile_("A"), readFile_("B")), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #280 (line in Coconut source)
                (lambda: (lambda: out, ))))))),  #281 (line in Coconut source)
        phony("fails", parallel([do_io(lambda: 1 // 0), *([log("x"),] * 5)])))  #284 (line in Coconut source)
    write("A", "a")  #286 (line in Coconut source)
    write("B", "b")  #287 (line in Coconut source)
    build(rules, "parallel", "-j1")  #288 (line in Coconut source)
    one_by_one = min(peaks)  #289 (line in Coconut source)
    build(rules, "parallel", "-j5")  #290 (line in Coconut source)
    assert (one_by_one, min(peaks)) == (4, 0)  #291 (line in Coconut source)
    build(rules, "nested", "pair", "-j3")  #292 (line in Coconut source)
    assert (read("nested"), read("pair")) == ("100", "ab")  #293 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "fails", "-j1")  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parallel)  #265 (line in Coconut source)


def test_rules_run_at_the_same_time() -> None:  #297 (line in Coconut source)
    barrier = threading.Barrier(6, timeout=20)  #298 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.x", (lambda out: (seqM)(do_io(barrier.wait), writeFile_(out, ""))))  #299 (line in Coconut source)
    build(rules, *(f"{i}.x" for i in range(6)), "-j6")  #300 (line in Coconut source)
    assert barrier.broken is False, TYPE_CHECKING or _coconut_assert_msg('barrier.broken is False', 'barrier.broken', barrier.broken)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rules_run_at_the_same_time)  #297 (line in Coconut source)


def test_a_failure_stops_what_is_running() -> None:  #304 (line in Coconut source)
    rules = all_of(  #305 (line in Coconut source)
        phony("fast", (seqM)(do_io(lambda: time.sleep(0.1)), do_io(lambda: 1 // 0))),  #306 (line in Coconut source)
        phony("slow", (seqM)(  #307 (line in Coconut source)
            (seqM)(  #308 (line in Coconut source)
        do_io(lambda: threading.Event().wait(0.1)), parallel([])),  #307 (line in Coconut source)
            cmd_(_helper, "w20", Stdin("")))))  #308 (line in Coconut source)
    start = time.monotonic()  #310 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "fast", "slow", "-j2")  #311 (line in Coconut source)
    assert time.monotonic() - start < 15  #312 (line in Coconut source)


# Resources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_failure_stops_what_is_running)  #304 (line in Coconut source)


def test_resources() -> None:  #318 (line in Coconut source)
    inside: T.List[int] = []  #319 (line in Coconut source)
    most: T.List[int] = []  #320 (line in Coconut source)

    @do  #322 (line in Coconut source)
    async def rules():  #323 (line in Coconut source)
        resource = await newResource("test", 2)  #324 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #325 (line in Coconut source)
            "c_*", (lambda out:  #326 (line in Coconut source)
            (seqM)(  #331 (line in Coconut source)
            withResource(resource, 1, do_io(lambda: (  #326 (line in Coconut source)
                inside.append(1),  #327 (line in Coconut source)
                most.append(len(inside)),  #328 (line in Coconut source)
                time.sleep(0.03),  #329 (line in Coconut source)
                inside.pop()))),  #330 (line in Coconut source)
            writeFile_(out, "")))),  #331 (line in Coconut source)
            phony("needs", withResource(resource, 1, need(["c_other",]))),  #332 (line in Coconut source)
            phony("too many", withResource(resource, 3, pure(()))))  #333 (line in Coconut source)


    build(rules(), *(f"c_{i}" for i in range(8)), "-j6")  #336 (line in Coconut source)
    assert (max(most), inside) == (2, [])  #337 (line in Coconut source)
    error = crash(rules(), "needs")  #338 (line in Coconut source)
    assert "cannot currently introduce a dependency" in error.lower() and "test" in error  #339 (line in Coconut source)
    assert "3" in crash(rules(), "too many")  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resources)  #318 (line in Coconut source)


def test_other_rules_run_while_one_waits() -> None:  #343 (line in Coconut source)
    @do  #344 (line in Coconut source)
    async def rules():  #345 (line in Coconut source)
        lock = await newResource("lock", 1)  #346 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #347 (line in Coconut source)
            "lock*",  #348 (line in Coconut source)
                (lambda out: (seqM)(  #349 (line in Coconut source)
                (seqM)(  #351 (line in Coconut source)
                withResource(lock, 1, do_io(lambda: time.sleep(0.2))), log(  #349 (line in Coconut source)
                    "L")),  #350 (line in Coconut source)
                writeFile_(out, ""))))  #351 (line in Coconut source)
            , (_coconut_op_U25_U3e)(  #352 (line in Coconut source)
            "free*", (lambda out: (seqM)(log("f"), writeFile_(out, "")))))  #353 (line in Coconut source)


    build(rules(), "lock1", "lock2", *(f"free{i}" for i in range(10)), "-j2")  #356 (line in Coconut source)
    assert logged() == "ffffffffffLL"  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_rules_run_while_one_waits)  #343 (line in Coconut source)


def test_throttles() -> None:  #360 (line in Coconut source)
    @do  #361 (line in Coconut source)
    async def rules():  #362 (line in Coconut source)
        throttle = await newThrottle("throttle", 2, 0.2)  #363 (line in Coconut source)
        return (_coconut_op_U25_U3e)("*.t",  #364 (line in Coconut source)
            (lambda out: (seqM)(withResource(throttle, 1, log("x")), writeFile_(out, ""))))  #365 (line in Coconut source)


    start = time.monotonic()  #368 (line in Coconut source)
    build(rules(), *(f"{i}.t" for i in range(6)), "-j4")  #369 (line in Coconut source)
    assert (time.monotonic() - start >= 0.4, logged()) == (True, "xxxxxx")  #370 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throttles)  #360 (line in Coconut source)


def test_reschedule() -> None:  #373 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.*",  #374 (line in Coconut source)
        (lambda out: (seqM)((seqM)((reschedule(int(out[-1])) if out[-1] != "0" else pure(())), log(out[-1])), writeFile_(  #375 (line in Coconut source)
            out, ""))))  #376 (line in Coconut source)
    build(rules, "foo.1", "bar.1", "baz.0", "qux.2")  #379 (line in Coconut source)
    assert logged() == "0211"  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reschedule)  #373 (line in Coconut source)


def test_batches() -> None:  #383 (line in Coconut source)
    @_coconut_tco  #384 (line in Coconut source)
    def _coconut_lambda_1(out: str):  #385 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(need([out[:-3] + "in",]), pure(out))  #385 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #384 (line in Coconut source)
        lambda: {"str": lambda: str})  #385 (line in Coconut source)



    rules = all_of(  #384 (line in Coconut source)
        batch(3, (lambda act: (_coconut_op_U25_U3e)("*.out", act)), (_coconut_lambda_1), lambda outs: ((seqM)(  #385 (line in Coconut source)
            log(f"{len(outs)}"),  #386 (line in Coconut source)
            do_io(lambda: [write(out, read(out[:-3] + "in")) for out in outs])))),  #387 (line in Coconut source)
        want([f"{i}.out" for i in range(1, 7)]))  #389 (line in Coconut source)
    consume((write(f"{i}.in", str(i)) for i in range(1, 7)))  #391 (line in Coconut source)
    build(rules, "-j2")  #392 (line in Coconut source)
    assert len(logged()) < 6  #393 (line in Coconut source)
    write("2.in", "22")  #394 (line in Coconut source)
    write("5.in", "55")  #395 (line in Coconut source)
    build(rules)  #396 (line in Coconut source)
    assert (logged(), read("2.out"), read("5.out"), read("6.out")) == (  #397 (line in Coconut source)
        "2", "22", "55", "6")  #398 (line in Coconut source)


# Caches and temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_batches)  #383 (line in Coconut source)


def test_caches() -> None:  #405 (line in Coconut source)
    @do  #406 (line in Coconut source)
    async def rules():  #407 (line in Coconut source)
        @_coconut_tco  #408 (line in Coconut source)
        def _coconut_lambda_2(path: str):  #410 (line in Coconut source)
            return _coconut_tail_call_of((bind))(readFile_(path),  #410 (line in Coconut source)
                        (lambda text: (seqM)(log("1"), pure(sum(map(str.isdigit, text))))))  #411 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"str": lambda: str})  #408 (line in Coconut source)



        digits = await newCache(  #408 (line in Coconut source)
            (_coconut_lambda_2))  #409 (line in Coconut source)
        started = await newCache(  #415 (line in Coconut source)
            lambda _: (seqM)(writeFile_("compiler", "on"), runAfter(  #416 (line in Coconut source)
                IO(lambda: write("compiler", "off")))))  #417 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #420 (line in Coconut source)
            "*.out*",  #421 (line in Coconut source)
                (lambda out: (bind)(digits(out.split(".")[0] + ".txt"),  #422 (line in Coconut source)
                    (lambda n: writeFile_(out, str(n))))))  #423 (line in Coconut source)
            , (_coconut_op_U25_U3e)(  #425 (line in Coconut source)
            "*.lang",  #426 (line in Coconut source)
                (lambda out: (seqM)(started(()), do_io(lambda: write(out, read("compiler")))))))  #427 (line in Coconut source)


    @_coconut_tco  #431 (line in Coconut source)
    def runs(*args: str) -> str:  #431 (line in Coconut source)
        build(rules(), *args)  #432 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #433 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #431 (line in Coconut source)


    write("vowels.txt", "abc123a")  #435 (line in Coconut source)
    first = [runs("vowels.out1", "vowels.out2", "-j3"), runs("vowels.out2")]  #436 (line in Coconut source)
    write("vowels.txt", "12xyz34")  #437 (line in Coconut source)
    # (each of them depends on the file, even though only one of them read it)
    assert first + [runs("vowels.out2"), runs("vowels.out1")] == ["1", "", "1", "1"]  #439 (line in Coconut source)
    build(rules(), "foo.lang", "bar.lang")  #440 (line in Coconut source)
    assert (read("foo.lang"), read("bar.lang"), read("compiler")) == ("on", "on", "off")  #441 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_caches)  #405 (line in Coconut source)


def test_temporary_files() -> None:  #444 (line in Coconut source)
    paths: T.List[str] = []  #445 (line in Coconut source)

    @_coconut_tco  #447 (line in Coconut source)
    def note(path: str) -> Action[T.Any]:  #447 (line in Coconut source)
        return _coconut_tail_call_of(do_io)(  #447 (line in Coconut source)
            lambda: paths.append(path) if os.path.exists(path) else None)  #448 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"str": lambda: str, "Action": lambda: Action, "T": lambda: T})  #447 (line in Coconut source)


    rules = all_of(  #451 (line in Coconut source)
        phony("file", withTempFile(note)),  #452 (line in Coconut source)
        phony("fails", withTempFile(lambda path: (seqM)(note(path), do_io(lambda: 1 // 0)))),  #453 (line in Coconut source)
        phony(  #454 (line in Coconut source)
            "directory",  #455 (line in Coconut source)
            withTempDir(  #456 (line in Coconut source)
                lambda path: (seqM)(note(path), writeFile_(os.path.join(path, "x"), "")))))  #457 (line in Coconut source)
    build(rules, "file", "directory")  #461 (line in Coconut source)
    crash(rules, "fails")  #462 (line in Coconut source)
    assert (len(paths), any(map(os.path.exists, paths))) == (3, False)  #463 (line in Coconut source)


# Errors in rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temporary_files)  #444 (line in Coconut source)


def test_catching_errors() -> None:  #469 (line in Coconut source)
    attempts = iter(count())  #470 (line in Coconut source)
    fail = do_io(lambda: 1 // 0)  #471 (line in Coconut source)
    rules = all_of(  #472 (line in Coconut source)
        phony("finally", actionFinally(log("a"), IO(lambda: append("log", "b")))),  #473 (line in Coconut source)
        phony("finally fails", actionFinally(fail, IO(lambda: append("log", "c")))),  #474 (line in Coconut source)
        phony("on exception", actionOnException(log("d"), IO(lambda: append("log", "?")))),  #475 (line in Coconut source)
        phony("exception", actionOnException(fail, IO(lambda: append("log", "e")))),  #476 (line in Coconut source)
        phony(  #477 (line in Coconut source)
            "bracket",  #478 (line in Coconut source)
            actionBracket(  #479 (line in Coconut source)
                IO(lambda: 5), lambda n: IO(lambda: append("log", str(n))), lambda n: log(str(n + 1)))),  #480 (line in Coconut source)
        phony("catch", actionCatch(fail, lambda _: log("f"))),  #483 (line in Coconut source)
        phony("need", actionCatch(need(["finally fails",]), lambda _: log("?"))),  #484 (line in Coconut source)
        phony("retry", actionRetry(4, do_io(lambda: 1 // max(0, next(attempts) - 2)))),  #485 (line in Coconut source)
        phony("give up", actionRetry(2, (seqM)(log("r"), fail))))  #486 (line in Coconut source)
    build(rules, "finally", "on exception", "bracket", "catch", "retry")  #488 (line in Coconut source)
    assert logged() == "abd65f"  #489 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "finally fails")  #490 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "give up")  #491 (line in Coconut source)
    # (what a rule needs has failed for good)
    assert "ZeroDivisionError" in crash(rules, "need")  #493 (line in Coconut source)
    assert logged() == "crrc"  #494 (line in Coconut source)


# Sharing what was built:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catching_errors)  #469 (line in Coconut source)


class Contents(_coconut.NamedTuple("Contents", [("path", 'str')]), RuleResult[str]):  #500 (line in Coconut source)
    __slots__ = ()  #500 (line in Coconut source)
    _coconut_is_data = True  #500 (line in Coconut source)
    __match_args__ = ('path',)  #500 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #500 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #500 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #500 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #500 (line in Coconut source)
    def __eq__(self, other):  #500 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #500 (line in Coconut source)
    def __hash__(self):  #500 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #500 (line in Coconut source)
    if not TYPE_CHECKING:  #500 (line in Coconut source)
        path: str  #500 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #500 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #500 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #500 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #500 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #500 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #500 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #500 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #500 (line in Coconut source)


@pytest.mark.parametrize("how", ["--share-copy", "--share-symlink"])  #503 (line in Coconut source)
def test_sharing(how: str) -> None:  #504 (line in Coconut source)
    @_coconut_tco  #505 (line in Coconut source)
    def rules(broken: bool):  #505 (line in Coconut source)
        stop = do_io(lambda: 1 // 0) if broken else pure(())  #506 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #507 (line in Coconut source)
            phony("Phony", pure(())), (_coconut_op_U25_U3e)(  #508 (line in Coconut source)
            "File", (lambda out: (seqM)(stop, copyFile_("In", out)))), (_coconut_op_U25_U3e)(  #509 (line in Coconut source)
            "Phony.txt", (lambda out: (seqM)(need(["Phony",]), copyFile_("In", out)))),  #510 (line in Coconut source)
            addOracleCache(Contents, lambda question: (seqM)(stop, readFile_(question.path))), (_coconut_op_U25_U3e)(  #511 (line in Coconut source)
            "Oracle",  #512 (line in Coconut source)
                (lambda out: (bind)((seqM)(historyDisable, askOracle(Contents("In"))),  #513 (line in Coconut source)
                    (lambda text: writeFile_(out, text)))))  #514 (line in Coconut source)
            , (_coconut_op_U26_U25_U3e)(  #516 (line in Coconut source)
            ["Files1", "Files2"],  #517 (line in Coconut source)
                (lambda outs: (seqM)((seqM)(stop, copyFile_("In", outs[0])), copyFile_(  #518 (line in Coconut source)
                    "In", outs[1])))))  #519 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"bool": lambda: bool})  #505 (line in Coconut source)


    outs = ["File", "Oracle", "Files1", "Files2", "Phony.txt"]  #524 (line in Coconut source)

    def runs(broken: bool, *args: str) -> T.Set[str]:  #526 (line in Coconut source)
        build(rules(broken), "--share=shared", how, *args, *outs)  #527 (line in Coconut source)
        return set(map(read, outs))  #528 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"bool": lambda: bool, "str": lambda: str, "T": lambda: T})  #526 (line in Coconut source)


    write("In", "1")  #530 (line in Coconut source)
    assert runs(False) == {"1"}  #531 (line in Coconut source)
    write("In", "2")  #532 (line in Coconut source)
    assert runs(False) == {"2"}  #533 (line in Coconut source)
    write("In", "1")  #534 (line in Coconut source)
    crash(rules(True), "File")  #535 (line in Coconut source)
    assert runs(True) == {"1"}  #536 (line in Coconut source)
    consume(map(os.remove, outs))  #537 (line in Coconut source)
    write("In", "2")  #538 (line in Coconut source)
    assert runs(True) == {"2"}  #539 (line in Coconut source)
    assert runs(True, "--metadata=elsewhere") == {"2"}  #540 (line in Coconut source)
    write("In", "3")  #541 (line in Coconut source)
    assert raised(lambda: runs(True)) is not None  #542 (line in Coconut source)


# Databases:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sharing)  #503 (line in Coconut source)


def test_databases() -> None:  #548 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #549 (line in Coconut source)
        "*.out",  #550 (line in Coconut source)
            (lambda out: (seqM)(  #551 (line in Coconut source)
            (seqM)(  #553 (line in Coconut source)
            log("x"), runAfter(  #551 (line in Coconut source)
                IO(lambda: append("after", "!")))),  #552 (line in Coconut source)
            copyFile_(out[:-3] + "in", out))))  #553 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #554 (line in Coconut source)
        "*.err", (lambda _: do_io(lambda: 1 // 0))))  #555 (line in Coconut source)
    write("a.in", "a")  #557 (line in Coconut source)
    write("b.in", "b")  #558 (line in Coconut source)
    opts = shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(())))  #559 (line in Coconut source)
    opened, close = unIO(shakeOpenDatabase(opts, rules))  #560 (line in Coconut source)
    db = unIO(opened)  #561 (line in Coconut source)
    results, after = unIO(shakeRunDatabase(db, [(seqM)(need(["a.out",]), pure(12)),]))  #562 (line in Coconut source)
    assert (results, logged()) == ([12,], "x")  #563 (line in Coconut source)
    write("a.in", "A")  #564 (line in Coconut source)
    unIO(shakeRunDatabase(db, [need(["a.out", "b.out"]),]))  #565 (line in Coconut source)
    assert (read("a.out"), logged()) == ("A", "xx")  #566 (line in Coconut source)
    again, _ = unIO(shakeRunDatabase(db, [(seqM)(need(["a.out",]), pure(13)), pure(14)]))  #567 (line in Coconut source)
    assert (again, logged()) == ([13, 14], "")  #568 (line in Coconut source)
    assert sorted(unIO(shakeLiveFilesDatabase(db))) == ["a.in", "a.out"]  #569 (line in Coconut source)
    unIO(shakeProfileDatabase(db, "report.json"))  #570 (line in Coconut source)
    assert "a.out" in json.dumps(json.loads(read("report.json")))  #571 (line in Coconut source)
    unIO(close)  #572 (line in Coconut source)
    assert "already closed" in str(raised(lambda: unIO(shakeRunDatabase(db, []))))  #573 (line in Coconut source)
    assert not os.path.exists("after")  #574 (line in Coconut source)
    unIO(shakeRunAfter(opts, after))  #575 (line in Coconut source)
    assert read("after") == "!"  #576 (line in Coconut source)

    errors: T.List[str] = []  #578 (line in Coconut source)

    @do  #580 (line in Coconut source)
    async def failing(database: T.Any) -> IO[Unit]:  #581 (line in Coconut source)
        await IO(  #582 (line in Coconut source)
            lambda: errors.append(  #583 (line in Coconut source)
                str(  #584 (line in Coconut source)
                    raised(  #585 (line in Coconut source)
                        lambda: unIO(  #586 (line in Coconut source)
                            shakeRunDatabase(database, [need(["foo.err", "bar.err"]),]))))))  #587 (line in Coconut source)
        return (bind)(shakeErrorsDatabase(database),  #593 (line in Coconut source)
            (lambda found: IO(lambda: (() if (__coconut_none_coalesce_0__ := errors.extend(sorted((name for name, _ in found)))) is None else __coconut_none_coalesce_0__))))  #594 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(failing, None, lambda: {"T": lambda: T, "IO": lambda: IO, "Unit": lambda: Unit})  #580 (line in Coconut source)


    unIO(shakeWithDatabase(opts._replace(shakeStaunch=True), rules, failing))  #597 (line in Coconut source)
    assert ("ZeroDivisionError" in errors[0], errors[1:]) == (  #598 (line in Coconut source)
        True, ["bar.err", "foo.err"])  #599 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_databases)  #548 (line in Coconut source)


@pytest.mark.parametrize("cut", [1, 7, 30])  #603 (line in Coconut source)
def test_databases_that_were_cut_short(cut: int) -> None:  #604 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.out", (lambda out: (seqM)(log("x"), copyFile_(out[:-3] + "in", out))))  #605 (line in Coconut source)
    write("a.in", "a")  #606 (line in Coconut source)
    write("b.in", "b")  #607 (line in Coconut source)
    build(rules, "a.out")  #608 (line in Coconut source)
    build(rules, "b.out")  #609 (line in Coconut source)
    logged()  #610 (line in Coconut source)
    path = max((  #611 (line in Coconut source)
            os.path.join(".shake", name)  #613 (line in Coconut source)
            for name in os.listdir(".shake")  #614 (line in Coconut source)
            if os.path.isfile(os.path.join(".shake", name))),  #615 (line in Coconut source)
        key=os.path.getsize)  #617 (line in Coconut source)
    os.truncate(path, os.path.getsize(path) - cut)  #619 (line in Coconut source)
    build(rules, "a.out", "b.out")  #620 (line in Coconut source)
    # (at most the last thing that was written is lost)
    assert logged() in ("", "x")  #622 (line in Coconut source)
    build(rules, "a.out", "b.out")  #623 (line in Coconut source)
    assert logged() == ""  #624 (line in Coconut source)


# Other kinds of rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_databases_that_were_cut_short)  #603 (line in Coconut source)


class Package(_coconut.NamedTuple("Package", [("name", 'str')]), RuleResult[int]):  #630 (line in Coconut source)
    __slots__ = ()  #630 (line in Coconut source)
    _coconut_is_data = True  #630 (line in Coconut source)
    __match_args__ = ('name',)  #630 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #630 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #630 (line in Coconut source)
    def __eq__(self, other):  #630 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #630 (line in Coconut source)
    def __hash__(self):  #630 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #630 (line in Coconut source)
    if not TYPE_CHECKING:  #630 (line in Coconut source)
        name: str  #630 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #630 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #630 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #630 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #630 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #630 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #630 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #630 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #630 (line in Coconut source)


@_coconut_tco  #633 (line in Coconut source)
def _run_package(  #633 (line in Coconut source)
    key: Package,  #634 (line in Coconut source)
    old: Maybe[bytes],  #635 (line in Coconut source)
    mode: RunMode  #636 (line in Coconut source)
    ) -> Action[RunResult[int]]:  #637 (line in Coconut source)
    if (isinstance)(old, Just) and mode == RunDependenciesSame():  #640 (line in Coconut source)
        return _coconut_tail_call_of(pure)(RunResult(ChangedNothing(), old.x, decode(int, old.x)))  #639 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readFile_(key.name), (lambda text: (seqM)(log("p"), pure(RunResult(  #641 (line in Coconut source)
            ChangedRecomputeDiff(), encode(len(text)), len(text))))))  #642 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_package)  #633 (line in Coconut source)


def test_builtin_rules() -> None:  #647 (line in Coconut source)
    rules = all_of(  #648 (line in Coconut source)
        addBuiltinRule(Package, noLint, noIdentity, _run_package), (_coconut_op_U25_U3e)(  #649 (line in Coconut source)
        "out",  #650 (line in Coconut source)
            (lambda out: (bind)(apply1(Package("in")),  #651 (line in Coconut source)
                (lambda n: (seqM)(log("!"), writeFile_(out, str(n))))))))  #652 (line in Coconut source)
    write("in", "abc")  #656 (line in Coconut source)
    build(rules, "out")  #657 (line in Coconut source)
    build(rules, "out")  #658 (line in Coconut source)
    assert (read("out"), logged()) == ("3", "p!")  #659 (line in Coconut source)
    write("in", "abcd")  #660 (line in Coconut source)
    build(rules, "out")  #661 (line in Coconut source)
    assert (read("out"), logged()) == ("4", "p!")  #662 (line in Coconut source)


# Settings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builtin_rules)  #647 (line in Coconut source)


def test_config_files() -> None:  #668 (line in Coconut source)
    rules = all_of(  #669 (line in Coconut source)
        usingConfigFile("config"), (_coconut_op_U25_U3e)(  #670 (line in Coconut source)
        "*.var",  #671 (line in Coconut source)
            (lambda out: (bind)(getConfig(out[:-4].upper()),  #672 (line in Coconut source)
                (lambda x: (seqM)(log(out[0]), writeFile_(out, fromMaybe("", x)))))))  #673 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #675 (line in Coconut source)
        "keys",  #676 (line in Coconut source)
            (lambda out: (bind)(getConfigKeys,  #677 (line in Coconut source)
                (lambda names: (seqM)(log("k"), writeFile_(out, " ".join(names))))))),  #678 (line in Coconut source)
        want(["hsflags.var", "cflags.var", "none.var", "keys"]))  #681 (line in Coconut source)
    write(  #683 (line in Coconut source)
        "config",  #684 (line in Coconut source)
        "# flags\nHEADERS_DIR = /path/to/dir\nCFLAGS = -O2 $\n    -I${HEADERS_DIR} -g\nHSFLAGS=-O2\n")  #685 (line in Coconut source)
    build(rules)  #687 (line in Coconut source)
    assert [read("cflags.var"), read("hsflags.var"), read("none.var"), read("keys")] == [  #688 (line in Coconut source)
        "-O2 -I/path/to/dir -g", "-O2", "", "CFLAGS HEADERS_DIR HSFLAGS"]  #689 (line in Coconut source)
    assert sorted(logged()) == ["c", "h", "k", "n"]  #691 (line in Coconut source)
    append("config", "CFLAGS = $CFLAGS -w\n")  #692 (line in Coconut source)
    build(rules)  #693 (line in Coconut source)
    assert (read("cflags.var"), logged()) == ("-O2 -I/path/to/dir -g -w", "c")  #694 (line in Coconut source)
    write("more", "A = ${SOURCE}/a\n")  #695 (line in Coconut source)
    write("config", "include more\nrule cc\n  command = gcc\n\nB = $$$A\n")  #696 (line in Coconut source)
    assert dict(unIO(readConfigFileWithEnv([("SOURCE", "/src"),], "config"))) == {  #697 (line in Coconut source)
        "SOURCE": "/src", "A": "/src/a", "B": "$/src/a"}  #698 (line in Coconut source)
    write("config", "nonsense\n")  #700 (line in Coconut source)
    assert "nonsense" in str(raised(lambda: unIO(readConfigFileWithEnv([], "config"))))  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_config_files)  #668 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #704 (line in Coconut source)
    ("", []),  #705 (line in Coconut source)
    ("a:b c\ndef : ee", [("a", ["b", "c"]), ("def", ["ee",])]),  #706 (line in Coconut source)
    ("a: #comment\n#comment : b\nc : d", [("a", []), ("c", ["d",])]),  #707 (line in Coconut source)
    ("a \\\n\t:b", [("a", ["b",]),]),  #708 (line in Coconut source)
    ("#comment\\    a : b", []),  #709 (line in Coconut source)
    ("a: b c \\\n    d e\n\nf:g", [("a", ["b", "c", "d", "e"]), ("f", ["g",])]),  #710 (line in Coconut source)
    ("foo/bar: \\\r\n c:/a1 \\\r\n x\r\n", [("foo/bar", ["c:/a1", "x"]),]),  #711 (line in Coconut source)
    ("output.o: src/file/with\\ space.cpp", [("output.o", ["src/file/with space.cpp",]),]),  #712 (line in Coconut source)
    ("a: b\\  c", [("a", ["b ", "c"]),]),  #713 (line in Coconut source)
    ("a: b\\ c\\ d e", [("a", ["b c d", "e"]),])])  #714 (line in Coconut source)
def test_makefiles(text: str, expected: T.Any) -> None:  #716 (line in Coconut source)
    assert parseMakefile(text) == expected  #717 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_makefiles)  #704 (line in Coconut source)


def test_needing_what_a_makefile_says() -> None:  #720 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out",  #721 (line in Coconut source)
        (lambda out:  #722 (line in Coconut source)
        (seqM)((seqM)(  #725 (line in Coconut source)
        (seqM)(  #724 (line in Coconut source)
        do_io(  #722 (line in Coconut source)
            lambda: write("out.m", "out: in1 in2")),  #723 (line in Coconut source)
        needMakefileDependencies("out.m")),  #724 (line in Coconut source)
        log("!")), writeFile_(out, ""))))  #725 (line in Coconut source)
    write("in1", "")  #727 (line in Coconut source)
    write("in2", "")  #728 (line in Coconut source)
    build(rules, "out")  #729 (line in Coconut source)
    build(rules, "out")  #730 (line in Coconut source)
    write("in2", "x")  #731 (line in Coconut source)
    build(rules, "out")  #732 (line in Coconut source)
    assert logged() == "!!"  #733 (line in Coconut source)


# Command lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_needing_what_a_makefile_says)  #720 (line in Coconut source)


def test_more_flags() -> None:  #739 (line in Coconut source)
    flags = [  #740 (line in Coconut source)
        Option("", ["shout",], NoArg(Right(str.upper)), "Shouts"),  #741 (line in Coconut source)
        Option(  #742 (line in Coconut source)
            "s", ["say",], ReqArg((lambda text: Right(lambda old: old + text)), "TEXT"), "Says more")]  #743 (line in Coconut source)
    rules = lambda said: (_coconut_op_U25_U3e)("*", (lambda out: writeFile_(out, said)))  #746 (line in Coconut source)
    unIO(withArgs(["--say=abc", "-s", "d", "--shout", "out"], shakeArgsAccumulate(  #747 (line in Coconut source)
        shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(()))),  #748 (line in Coconut source)
        flags,  #749 (line in Coconut source)
        ">",  #750 (line in Coconut source)
        lambda said, targets: pure(Just(all_of(rules(said), want(targets)))))))  #751 (line in Coconut source)
    assert read("out") == ">ABCD"  #753 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_more_flags)  #739 (line in Coconut source)


def test_pruning() -> None:  #756 (line in Coconut source)
    rules = lambda version: all_of((_coconut_op_U25_U3e)(  #757 (line in Coconut source)
        "*.out", (lambda out: writeFile_(out, ""))),  #758 (line in Coconut source)
        want([f"{i}.out" for i in range(version)]))  #759 (line in Coconut source)
    opts = shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(())))  #761 (line in Coconut source)

    @_coconut_tco  #763 (line in Coconut source)
    def prune(live: T.List[str]) -> IO[T.Any]:  #763 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: [  #763 (line in Coconut source)
            os.remove(name)  #764 (line in Coconut source)
            for name in os.listdir(".")  #765 (line in Coconut source)
            if name.endswith(".out") and name not in live])  #766 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prune, None, lambda: {"T": lambda: T, "str": lambda: str, "IO": lambda: IO})  #763 (line in Coconut source)


    unIO(withArgs([], shakeArgsPrune(opts, prune, rules(4))))  #769 (line in Coconut source)
    before = sorted((name for name in os.listdir(".") if name.endswith(".out")))  #770 (line in Coconut source)
    unIO(withArgs(["--prune",], shakeArgsPrune(opts, prune, rules(2))))  #771 (line in Coconut source)
    assert (before, sorted((name for name in os.listdir(".") if name.endswith(".out")))) == (  #772 (line in Coconut source)
        ["0.out", "1.out", "2.out", "3.out"], ["0.out", "1.out"])  #773 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pruning)  #756 (line in Coconut source)
