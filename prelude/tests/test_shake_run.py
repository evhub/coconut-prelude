#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4d58c2c

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_shake_run.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Running Development.Shake's builds: commands, threads, resources, and databases."""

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
from glob import glob  #9 (line in Coconut source)

import pytest  #11 (line in Coconut source)

from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.classes import pure  #13 (line in Coconut source)
from prelude.base.classes import seqM  #13 (line in Coconut source)
from prelude.base.do_notation import do  #14 (line in Coconut source)
from prelude.base.io import IO  #15 (line in Coconut source)
from prelude.base.io import unIO  #15 (line in Coconut source)
from prelude.base.types import Unit  #16 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Right  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.Binary import decode  #17 (line in Coconut source)
from prelude.Data.Binary import encode  #17 (line in Coconut source)
from prelude.Development.Shake import Action  #18 (line in Coconut source)
from prelude.Development.Shake import AddEnv  #18 (line in Coconut source)
from prelude.Development.Shake import AddPath  #18 (line in Coconut source)
from prelude.Development.Shake import CmdLine  #18 (line in Coconut source)
from prelude.Development.Shake import CmdTime  #18 (line in Coconut source)
from prelude.Development.Shake import Cwd  #18 (line in Coconut source)
from prelude.Development.Shake import EchoStderr  #18 (line in Coconut source)
from prelude.Development.Shake import EchoStdout  #18 (line in Coconut source)
from prelude.Development.Shake import Env  #18 (line in Coconut source)
from prelude.Development.Shake import Exit  #18 (line in Coconut source)
from prelude.Development.Shake import FileStderr  #18 (line in Coconut source)
from prelude.Development.Shake import FileStdin  #18 (line in Coconut source)
from prelude.Development.Shake import FileStdout  #18 (line in Coconut source)
from prelude.Development.Shake import Process  #18 (line in Coconut source)
from prelude.Development.Shake import RemEnv  #18 (line in Coconut source)
from prelude.Development.Shake import RuleResult  #18 (line in Coconut source)
from prelude.Development.Shake import Shell  #18 (line in Coconut source)
from prelude.Development.Shake import Stderr  #18 (line in Coconut source)
from prelude.Development.Shake import Stdin  #18 (line in Coconut source)
from prelude.Development.Shake import StdinBS  #18 (line in Coconut source)
from prelude.Development.Shake import Stdout  #18 (line in Coconut source)
from prelude.Development.Shake import StdoutBS  #18 (line in Coconut source)
from prelude.Development.Shake import StdoutTrim  #18 (line in Coconut source)
from prelude.Development.Shake import Stdouterr  #18 (line in Coconut source)
from prelude.Development.Shake import Timeout  #18 (line in Coconut source)
from prelude.Development.Shake import UserCommand  #18 (line in Coconut source)
from prelude.Development.Shake import WithStderr  #18 (line in Coconut source)
from prelude.Development.Shake import WithStdout  #18 (line in Coconut source)
from prelude.Development.Shake import actionBracket  #18 (line in Coconut source)
from prelude.Development.Shake import actionCatch  #18 (line in Coconut source)
from prelude.Development.Shake import actionFinally  #18 (line in Coconut source)
from prelude.Development.Shake import actionOnException  #18 (line in Coconut source)
from prelude.Development.Shake import actionRetry  #18 (line in Coconut source)
from prelude.Development.Shake import addOracleCache  #18 (line in Coconut source)
from prelude.Development.Shake import askOracle  #18 (line in Coconut source)
from prelude.Development.Shake import batch  #18 (line in Coconut source)
from prelude.Development.Shake import cmd  #18 (line in Coconut source)
from prelude.Development.Shake import cmdIO  #18 (line in Coconut source)
from prelude.Development.Shake import cmdIO_  #18 (line in Coconut source)
from prelude.Development.Shake import cmd_  #18 (line in Coconut source)
from prelude.Development.Shake import command  #18 (line in Coconut source)
from prelude.Development.Shake import copyFile_  #18 (line in Coconut source)
from prelude.Development.Shake import forP  #18 (line in Coconut source)
from prelude.Development.Shake import historyDisable  #18 (line in Coconut source)
from prelude.Development.Shake import need  #18 (line in Coconut source)
from prelude.Development.Shake import newCache  #18 (line in Coconut source)
from prelude.Development.Shake import newResource  #18 (line in Coconut source)
from prelude.Development.Shake import newThrottle  #18 (line in Coconut source)
from prelude.Development.Shake import par  #18 (line in Coconut source)
from prelude.Development.Shake import parallel  #18 (line in Coconut source)
from prelude.Development.Shake import phony  #18 (line in Coconut source)
from prelude.Development.Shake import readFile_  #18 (line in Coconut source)
from prelude.Development.Shake import reschedule  #18 (line in Coconut source)
from prelude.Development.Shake import runAfter  #18 (line in Coconut source)
from prelude.Development.Shake import shakeOptions  #18 (line in Coconut source)
from prelude.Development.Shake import want  #18 (line in Coconut source)
from prelude.Development.Shake import withResource  #18 (line in Coconut source)
from prelude.Development.Shake import withTempDir  #18 (line in Coconut source)
from prelude.Development.Shake import withTempFile  #18 (line in Coconut source)
from prelude.Development.Shake import writeFile_  #18 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U25_U3e  #18 (line in Coconut source)
from prelude.Development.Shake import _coconut_op_U26_U25_U3e  #18 (line in Coconut source)
from prelude.Development.Shake.Config import getConfig  #82 (line in Coconut source)
from prelude.Development.Shake.Config import getConfigKeys  #82 (line in Coconut source)
from prelude.Development.Shake.Config import readConfigFileWithEnv  #82 (line in Coconut source)
from prelude.Development.Shake.Config import usingConfigFile  #82 (line in Coconut source)
from prelude.Development.Shake.Database import shakeErrorsDatabase  #88 (line in Coconut source)
from prelude.Development.Shake.Database import shakeLiveFilesDatabase  #88 (line in Coconut source)
from prelude.Development.Shake.Database import shakeOpenDatabase  #88 (line in Coconut source)
from prelude.Development.Shake.Database import shakeProfileDatabase  #88 (line in Coconut source)
from prelude.Development.Shake.Database import shakeRunAfter  #88 (line in Coconut source)
from prelude.Development.Shake.Database import shakeRunDatabase  #88 (line in Coconut source)
from prelude.Development.Shake.Database import shakeWithDatabase  #88 (line in Coconut source)
from prelude.Development.Shake.Rule import ChangedNothing  #97 (line in Coconut source)
from prelude.Development.Shake.Rule import ChangedRecomputeDiff  #97 (line in Coconut source)
from prelude.Development.Shake.Rule import RunDependenciesSame  #97 (line in Coconut source)
from prelude.Development.Shake.Rule import RunMode  #97 (line in Coconut source)
from prelude.Development.Shake.Rule import RunResult  #97 (line in Coconut source)
from prelude.Development.Shake.Rule import addBuiltinRule  #97 (line in Coconut source)
from prelude.Development.Shake.Rule import apply1  #97 (line in Coconut source)
from prelude.Development.Shake.Rule import noIdentity  #97 (line in Coconut source)
from prelude.Development.Shake.Rule import noLint  #97 (line in Coconut source)
from prelude.Development.Shake.Util import needMakefileDependencies  #108 (line in Coconut source)
from prelude.Development.Shake.Util import parseMakefile  #108 (line in Coconut source)
from prelude.Development.Shake.Util import shakeArgsAccumulate  #108 (line in Coconut source)
from prelude.Development.Shake.Util import shakeArgsPrune  #108 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #114 (line in Coconut source)
from prelude.System.Console.GetOpt import NoArg  #115 (line in Coconut source)
from prelude.System.Console.GetOpt import Option  #115 (line in Coconut source)
from prelude.System.Console.GetOpt import ReqArg  #115 (line in Coconut source)
from prelude.System.Environment import withArgs  #116 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #117 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #117 (line in Coconut source)
from prelude.System.Timeout import timeout  #118 (line in Coconut source)

from prelude.tests.helpers import needs_sh  #120 (line in Coconut source)
from prelude.tests.helpers import raised  #120 (line in Coconut source)
from prelude.tests.shake_helpers import all_of  #121 (line in Coconut source)
from prelude.tests.shake_helpers import append  #121 (line in Coconut source)
from prelude.tests.shake_helpers import build  #121 (line in Coconut source)
from prelude.tests.shake_helpers import crash  #121 (line in Coconut source)
from prelude.tests.shake_helpers import do_io  #121 (line in Coconut source)
from prelude.tests.shake_helpers import log  #121 (line in Coconut source)
from prelude.tests.shake_helpers import logged  #121 (line in Coconut source)
from prelude.tests.shake_helpers import read  #121 (line in Coconut source)
from prelude.tests.shake_helpers import write  #121 (line in Coconut source)


@pytest.fixture(autouse=True)  #134 (line in Coconut source)
@_coconut_lazy_annotated  #135 (line in Coconut source)
def _directory(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #135 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #136 (line in Coconut source)


# Commands. This one does what each of its arguments says, in order:



_helper = [sys.executable, "-c", r"""
import os, subprocess, sys, time
sys.stdout.reconfigure(newline="\n")
sys.stderr.reconfigure(newline="\n")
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
"""]  #159 (line in Coconut source)


#: how an argument with a space is shown
_quoted = '"a b"' if os.name == "nt" else "'a b'"  #163 (line in Coconut source)


def test_what_commands_print() -> None:  #166 (line in Coconut source)
    assert unIO(cmdIO((Stderr, Stdout), _helper, ["ostuff goes here", "eother stuff"])) == (  #167 (line in Coconut source)
        "other stuff\n", "stuff goes here\n")  #168 (line in Coconut source)
    assert unIO(cmdIO(Stdouterr, _helper, "o1 w0.1 e2 w0.1 o3")) == "1\n2\n3\n"  #170 (line in Coconut source)
    assert unIO(cmdIO((Exit, Stdout, Stderr), _helper, "oo ee x3")) == (  #171 (line in Coconut source)
        ExitFailure(3), "o\n", "e\n")  #172 (line in Coconut source)
    assert unIO(cmdIO((Stdout, StdoutBS), _helper, "ofoo")) == ("foo\n", b"foo\n")  #174 (line in Coconut source)
    assert len(unIO(cmdIO(Stdout, _helper, "r3000000"))) == 3000000  #175 (line in Coconut source)
    line, seconds = unIO(  #176 (line in Coconut source)
        cmdIO((CmdLine, CmdTime), "echo", ["a b", "c"], EchoStdout(False)))  #177 (line in Coconut source)
    assert (line, seconds < 10) == (f"echo {_quoted} c", True)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_commands_print)  #166 (line in Coconut source)


def test_what_commands_are_given(monkeypatch: T.Any) -> None:  #182 (line in Coconut source)
    monkeypatch.setenv("SHAKE_TEST", "x")  #183 (line in Coconut source)
    os.makedirs("one/two")  #184 (line in Coconut source)
    write("file", " ")  #185 (line in Coconut source)
    assert [unIO(cmdIO(StdoutTrim, _helper, *args)) for args in [  #186 (line in Coconut source)
        ("c", Cwd("one"), Cwd("two")),  #187 (line in Coconut source)
        ("vSHAKE_TEST",),  #188 (line in Coconut source)
        ("vSHAKE_TEST", AddEnv("SHAKE_TEST", "y")),  #189 (line in Coconut source)
        ("vSHAKE_TEST", RemEnv("SHAKE_TEST")),  #190 (line in Coconut source)
        ("vSHAKE_TEST", Env([("SHAKE_TEST", "z"),])),  #191 (line in Coconut source)
        ("i", Stdin("hello"), FileStdin("file"), StdinBS(b"world")),  #192 (line in Coconut source)
        ("i", FileStdin("file")),  #193 (line in Coconut source)
        ("i",)  #194 (line in Coconut source)
        ]] == ["two", "x", "y", "none", "z", "hello world", "", ""]  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_commands_are_given)  #182 (line in Coconut source)


@needs_sh  #198 (line in Coconut source)
@_coconut_lazy_annotated  #199 (line in Coconut source)
def test_shells_and_paths() -> None:  #199 (line in Coconut source)
    write("bin/shake_helper", "#!/bin/sh\necho found\n")  #200 (line in Coconut source)
    os.chmod("bin/shake_helper", 0o755)  #201 (line in Coconut source)
    path = AddPath([os.path.abspath("bin"),], [])  #202 (line in Coconut source)
    assert unIO(cmdIO(Stdout, path, "shake_helper")) == "found\n"  #203 (line in Coconut source)
    assert unIO(cmdIO(Stdout, path, Shell(), "shake_helper | tr f s")) == "sound\n"  #204 (line in Coconut source)
    assert unIO(cmdIO(Stdout, "echo", Just("maybe"), nothing)) == "maybe\n"  #205 (line in Coconut source)



def test_commands_that_fail(capfd: T.Any) -> None:  #208 (line in Coconut source)
    quiet = [EchoStdout(False), EchoStderr(False)]  #209 (line in Coconut source)

    def fails(*args: T.Any) -> str:  #211 (line in Coconut source)
        return str(raised(lambda: unIO(cmdIO_(*args))))  #211 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fails, None, lambda: {"T": lambda: T, "str": lambda: str})  #211 (line in Coconut source)


    error = fails(_helper, "oGOOD eBAD x2", quiet, UserCommand("helper"))  #213 (line in Coconut source)
    assert error.endswith("Exit code: 2\nStderr:\nBAD\n")  #214 (line in Coconut source)
    assert "Original command line: helper" in error, TYPE_CHECKING or _coconut_assert_msg('"Original command line: helper" in error', 'error', error)  #215 (line in Coconut source)
    more = fails(_helper, "oMORE eBAD x", WithStdout(True), WithStderr(False), quiet)  #216 (line in Coconut source)
    assert more.endswith("Stdout:\nMORE\n")  #217 (line in Coconut source)
    assert "not_a_process" in fails(Shell(), "not_a_process foo", EchoStderr(False))  #218 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(cmdIO_("not_a_process foo"))), FileNotFoundError)  #219 (line in Coconut source)
    assert capfd.readouterr() == ("", "")  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_commands_that_fail)  #208 (line in Coconut source)


def test_commands_write_to_files(capfd: T.Any) -> None:  #223 (line in Coconut source)
    unIO(  #224 (line in Coconut source)
        cmdIO_(  #225 (line in Coconut source)
            _helper, "ofoo w0.1 ebar w0.1 obaz", FileStdout("file"), FileStderr("file")))  #226 (line in Coconut source)
    assert read("file") == "foo\nbar\nbaz\n"  #229 (line in Coconut source)
    assert (  #230 (line in Coconut source)
        unIO(cmdIO(Stderr, _helper, "ofoo ebar", FileStdout("out"), FileStderr("err")))  #231 (line in Coconut source)
        == "bar\n")  #232 (line in Coconut source)
    assert (read("out"), read("err")) == ("foo\n", "bar\n")  #234 (line in Coconut source)
    assert capfd.readouterr() == ("", "")  #235 (line in Coconut source)
    unIO(cmdIO_(_helper, "oprinted"))  #236 (line in Coconut source)
    assert capfd.readouterr() == ("printed\n", "")  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_commands_write_to_files)  #223 (line in Coconut source)


def test_stopping_commands() -> None:  #240 (line in Coconut source)
    start = time.monotonic()  #241 (line in Coconut source)
    assert unIO(cmdIO((Exit, Stderr), Timeout(0.3), _helper, "w20"))[0] != ExitSuccess()  #242 (line in Coconut source)
    assert unIO(timeout(300000, cmdIO((Stdout, Stderr), _helper, "w20"))) == nothing  #243 (line in Coconut source)
    # (what the command started stops too)
    assert unIO(timeout(500000, cmdIO((Stdout, Stderr), _helper, "s20"))) == nothing  #245 (line in Coconut source)
    assert time.monotonic() - start < 15  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_stopping_commands)  #240 (line in Coconut source)


def test_background_commands() -> None:  #249 (line in Coconut source)
    process = unIO(cmdIO(Process, _helper, "w0.3 ohello", FileStdout("file")))  #250 (line in Coconut source)
    assert process.popen.poll() is None  #251 (line in Coconut source)
    assert process.popen.wait() == 0  #252 (line in Coconut source)
    assert read("file") == "hello\n"  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_background_commands)  #249 (line in Coconut source)


def test_commands_in_rules() -> None:  #256 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out",  #257 (line in Coconut source)
        (lambda out: (bind)(cmd(Stdout, "echo", ["a b",]), (lambda text: writeFile_(out, text)))))  #258 (line in Coconut source)
    messages = build(rules, "out", "--verbose")  #260 (line in Coconut source)
    assert read("out") == "a b\n" and f"echo {_quoted}" in messages  #261 (line in Coconut source)
    assert "# echo (for out)" in build(rules, "out", "--rebuild")  #262 (line in Coconut source)
    build(all_of(phony("x", cmd_("not_a_process")), want(["x",])), "--skip-commands")  #263 (line in Coconut source)
    assert (  #264 (line in Coconut source)
        "x\n"  #265 (line in Coconut source)
        in crash(phony("x", command(Stdout, [], "not_a_process", ["x",])), "x") + "\n")  #266 (line in Coconut source)


# Threads:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_commands_in_rules)  #256 (line in Coconut source)


def test_parallel() -> None:  #273 (line in Coconut source)
    active = threading.Semaphore(5)  #274 (line in Coconut source)
    peaks: T.List[int] = []  #275 (line in Coconut source)

    def act() -> None:  #277 (line in Coconut source)
        with active:  #278 (line in Coconut source)
            peaks.append(T.cast(T.Any, active)._value)  # NOQA (what the test records)  #279 (line in Coconut source)
            time.sleep(0.05)  #280 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(act)  #277 (line in Coconut source)


    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #282 (line in Coconut source)
        if TYPE_CHECKING:  #282 (line in Coconut source)
            out = _coconut.typing.cast(_coconut.typing.Any, None)  #282 (line in Coconut source)
        else:  #282 (line in Coconut source)
            try: out = _coconut_lambda_locals_0['out'] if 'out' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #282 (line in Coconut source)
            except _coconut.NameError: pass  #282 (line in Coconut source)
        @_coconut_tco  #282 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #282 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #282 (line in Coconut source)
            if TYPE_CHECKING:  #282 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #282 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #282 (line in Coconut source)
                a = _coconut.unmatched  #289 (line in Coconut source)
                b = _coconut.unmatched  #289 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #289 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #282 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #282 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #282 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #282 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #282 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #282 (line in Coconut source)
            if _coconut_match_kwargs:  #282 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #282 (line in Coconut source)
            a = _coconut_match_set_name_a  #282 (line in Coconut source)
            b = _coconut_match_set_name_b  #282 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #282 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #282 (line in Coconut source)
            return _coconut_tail_call_of(writeFile_)(out, a + b)  #289 (line in Coconut source)

        return _coconut_lambda_0  #282 (line in Coconut source)
    rules = all_of(  #282 (line in Coconut source)
        phony("parallel", parallel([do_io(act) for _ in range(8)])), (_coconut_op_U25_U3e)(  #283 (line in Coconut source)
        "nested", (lambda out: (bind)(forP(range(5), lambda n: parallel([pure(n * i) for i in range(5)])),  #284 (line in Coconut source)
            (lambda xs: writeFile_(out, str(sum(_coconut.map(sum, xs))))))))  #285 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #286 (line in Coconut source)
        "pair",  #287 (line in Coconut source)
            (lambda out: (bind)((par)(readFile_("A"), readFile_("B")), (_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #288 (line in Coconut source)
                (lambda: (lambda: out, ))))))),  #289 (line in Coconut source)
        phony("fails", parallel([do_io(lambda: 1 // 0), *([log("x"),] * 5)])))  #292 (line in Coconut source)
    write("A", "a")  #294 (line in Coconut source)
    write("B", "b")  #295 (line in Coconut source)
    build(rules, "parallel", "-j1")  #296 (line in Coconut source)
    one_by_one = min(peaks)  #297 (line in Coconut source)
    build(rules, "parallel", "-j5")  #298 (line in Coconut source)
    assert (one_by_one, min(peaks)) == (4, 0)  #299 (line in Coconut source)
    build(rules, "nested", "pair", "-j3")  #300 (line in Coconut source)
    assert (read("nested"), read("pair")) == ("100", "ab")  #301 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "fails", "-j1")  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parallel)  #273 (line in Coconut source)


def test_rules_run_at_the_same_time() -> None:  #305 (line in Coconut source)
    barrier = threading.Barrier(6, timeout=20)  #306 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.x", (lambda out: (seqM)(do_io(barrier.wait), writeFile_(out, ""))))  #307 (line in Coconut source)
    build(rules, *(f"{i}.x" for i in range(6)), "-j6")  #308 (line in Coconut source)
    assert barrier.broken is False, TYPE_CHECKING or _coconut_assert_msg('barrier.broken is False', 'barrier.broken', barrier.broken)  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rules_run_at_the_same_time)  #305 (line in Coconut source)


def test_a_failure_stops_what_is_running() -> None:  #312 (line in Coconut source)
    rules = all_of(  #313 (line in Coconut source)
        phony("fast", (seqM)(do_io(lambda: time.sleep(0.1)), do_io(lambda: 1 // 0))),  #314 (line in Coconut source)
        phony("slow", (seqM)(  #315 (line in Coconut source)
            (seqM)(  #316 (line in Coconut source)
        do_io(lambda: threading.Event().wait(0.1)), parallel([])),  #315 (line in Coconut source)
            cmd_(_helper, "w20", Stdin("")))))  #316 (line in Coconut source)
    start = time.monotonic()  #318 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "fast", "slow", "-j2")  #319 (line in Coconut source)
    assert time.monotonic() - start < 15  #320 (line in Coconut source)


# Resources:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_failure_stops_what_is_running)  #312 (line in Coconut source)


def test_resources() -> None:  #326 (line in Coconut source)
    inside: T.List[int] = []  #327 (line in Coconut source)
    most: T.List[int] = []  #328 (line in Coconut source)

    @do  #330 (line in Coconut source)
    async def rules():  #331 (line in Coconut source)
        resource = await newResource("test", 2)  #332 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #333 (line in Coconut source)
            "c_*", (lambda out:  #334 (line in Coconut source)
            (seqM)(  #339 (line in Coconut source)
            withResource(resource, 1, do_io(lambda: (  #334 (line in Coconut source)
                inside.append(1),  #335 (line in Coconut source)
                most.append(len(inside)),  #336 (line in Coconut source)
                time.sleep(0.03),  #337 (line in Coconut source)
                inside.pop()))),  #338 (line in Coconut source)
            writeFile_(out, "")))),  #339 (line in Coconut source)
            phony("needs", withResource(resource, 1, need(["c_other",]))),  #340 (line in Coconut source)
            phony("too many", withResource(resource, 3, pure(()))))  #341 (line in Coconut source)


    build(rules(), *(f"c_{i}" for i in range(8)), "-j6")  #344 (line in Coconut source)
    assert (max(most), inside) == (2, [])  #345 (line in Coconut source)
    error = crash(rules(), "needs")  #346 (line in Coconut source)
    assert "cannot currently introduce a dependency" in error.lower() and "test" in error  #347 (line in Coconut source)
    assert "3" in crash(rules(), "too many")  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_resources)  #326 (line in Coconut source)


def test_other_rules_run_while_one_waits() -> None:  #351 (line in Coconut source)
    def others_run(deadline: float) -> None:  #352 (line in Coconut source)
        while len(glob("free*")) < 10 and time.monotonic() < deadline:  #353 (line in Coconut source)
            time.sleep(0.01)  #354 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(others_run, None, lambda: {"float": lambda: float})  #352 (line in Coconut source)


    @do  #356 (line in Coconut source)
    async def rules():  #357 (line in Coconut source)
        lock = await newResource("lock", 1)  #358 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #359 (line in Coconut source)
            "lock*",  #360 (line in Coconut source)
                (lambda out: (seqM)(  #361 (line in Coconut source)
                (seqM)(  #363 (line in Coconut source)
                withResource(lock, 1, do_io(lambda: others_run(time.monotonic() + 30))), log(  #361 (line in Coconut source)
                    "L")),  #362 (line in Coconut source)
                writeFile_(out, ""))))  #363 (line in Coconut source)
            , (_coconut_op_U25_U3e)(  #364 (line in Coconut source)
            "free*", (lambda out: (seqM)(log("f"), writeFile_(out, "")))))  #365 (line in Coconut source)


    build(rules(), "lock1", "lock2", *(f"free{i}" for i in range(10)), "-j2")  #368 (line in Coconut source)
    assert logged() == "ffffffffffLL"  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_other_rules_run_while_one_waits)  #351 (line in Coconut source)


def test_throttles() -> None:  #372 (line in Coconut source)
    @do  #373 (line in Coconut source)
    async def rules():  #374 (line in Coconut source)
        throttle = await newThrottle("throttle", 2, 0.2)  #375 (line in Coconut source)
        return (_coconut_op_U25_U3e)("*.t",  #376 (line in Coconut source)
            (lambda out: (seqM)(withResource(throttle, 1, log("x")), writeFile_(out, ""))))  #377 (line in Coconut source)


    start = time.monotonic()  #380 (line in Coconut source)
    build(rules(), *(f"{i}.t" for i in range(6)), "-j4")  #381 (line in Coconut source)
    assert (time.monotonic() - start >= 0.4, logged()) == (True, "xxxxxx")  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_throttles)  #372 (line in Coconut source)


def test_reschedule() -> None:  #385 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.*",  #386 (line in Coconut source)
        (lambda out: (seqM)((seqM)((reschedule(int(out[-1])) if out[-1] != "0" else pure(())), log(out[-1])), writeFile_(  #387 (line in Coconut source)
            out, ""))))  #388 (line in Coconut source)
    build(rules, "foo.1", "bar.1", "baz.0", "qux.2")  #391 (line in Coconut source)
    assert logged() == "0211"  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reschedule)  #385 (line in Coconut source)


def test_batches() -> None:  #395 (line in Coconut source)
    @_coconut_tco  #396 (line in Coconut source)
    def _coconut_lambda_1(out: str):  #397 (line in Coconut source)
        return _coconut_tail_call_of((seqM))(need([out[:-3] + "in",]), pure(out))  #397 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #396 (line in Coconut source)
        lambda: {"str": lambda: str})  #397 (line in Coconut source)



    rules = all_of(  #396 (line in Coconut source)
        batch(3, (lambda act: (_coconut_op_U25_U3e)("*.out", act)), (_coconut_lambda_1), lambda outs: ((seqM)(  #397 (line in Coconut source)
            log(f"{len(outs)}"),  #398 (line in Coconut source)
            do_io(lambda: [write(out, read(out[:-3] + "in")) for out in outs])))),  #399 (line in Coconut source)
        want([f"{i}.out" for i in range(1, 7)]))  #401 (line in Coconut source)
    consume((write(f"{i}.in", str(i)) for i in range(1, 7)))  #403 (line in Coconut source)
    build(rules, "-j2")  #404 (line in Coconut source)
    assert len(logged()) < 6  #405 (line in Coconut source)
    write("2.in", "22")  #406 (line in Coconut source)
    write("5.in", "55")  #407 (line in Coconut source)
    build(rules)  #408 (line in Coconut source)
    assert (logged(), read("2.out"), read("5.out"), read("6.out")) == (  #409 (line in Coconut source)
        "2", "22", "55", "6")  #410 (line in Coconut source)


# Caches and temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_batches)  #395 (line in Coconut source)


def test_caches() -> None:  #417 (line in Coconut source)
    @do  #418 (line in Coconut source)
    async def rules():  #419 (line in Coconut source)
        @_coconut_tco  #420 (line in Coconut source)
        def _coconut_lambda_2(path: str):  #422 (line in Coconut source)
            return _coconut_tail_call_of((bind))(readFile_(path),  #422 (line in Coconut source)
                        (lambda text: (seqM)(log("1"), pure(sum(_coconut.map(str.isdigit, text))))))  #423 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"str": lambda: str})  #420 (line in Coconut source)



        digits = await newCache(  #420 (line in Coconut source)
            (_coconut_lambda_2))  #421 (line in Coconut source)
        started = await newCache(  #427 (line in Coconut source)
            lambda _: (seqM)(writeFile_("compiler", "on"), runAfter(  #428 (line in Coconut source)
                IO(lambda: write("compiler", "off")))))  #429 (line in Coconut source)
        return all_of((_coconut_op_U25_U3e)(  #432 (line in Coconut source)
            "*.out*",  #433 (line in Coconut source)
                (lambda out: (bind)(digits(out.split(".")[0] + ".txt"),  #434 (line in Coconut source)
                    (lambda n: writeFile_(out, str(n))))))  #435 (line in Coconut source)
            , (_coconut_op_U25_U3e)(  #437 (line in Coconut source)
            "*.lang",  #438 (line in Coconut source)
                (lambda out: (seqM)(started(()), do_io(lambda: write(out, read("compiler")))))))  #439 (line in Coconut source)


    @_coconut_tco  #443 (line in Coconut source)
    def runs(*args: str) -> str:  #443 (line in Coconut source)
        build(rules(), *args)  #444 (line in Coconut source)
        return _coconut_tail_call_of(logged)()  #445 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"str": lambda: str})  #443 (line in Coconut source)


    write("vowels.txt", "abc123a")  #447 (line in Coconut source)
    first = [runs("vowels.out1", "vowels.out2", "-j3"), runs("vowels.out2")]  #448 (line in Coconut source)
    write("vowels.txt", "12xyz34")  #449 (line in Coconut source)
    # (each of them depends on the file, even though only one of them read it)
    assert first + [runs("vowels.out2"), runs("vowels.out1")] == ["1", "", "1", "1"]  #451 (line in Coconut source)
    build(rules(), "foo.lang", "bar.lang")  #452 (line in Coconut source)
    assert (read("foo.lang"), read("bar.lang"), read("compiler")) == ("on", "on", "off")  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_caches)  #417 (line in Coconut source)


def test_temporary_files() -> None:  #456 (line in Coconut source)
    paths: T.List[str] = []  #457 (line in Coconut source)

    @_coconut_tco  #459 (line in Coconut source)
    def note(path: str) -> Action[T.Any]:  #459 (line in Coconut source)
        return _coconut_tail_call_of(do_io)(  #459 (line in Coconut source)
            lambda: paths.append(path) if os.path.exists(path) else None)  #460 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(note, None, lambda: {"str": lambda: str, "Action": lambda: Action, "T": lambda: T})  #459 (line in Coconut source)


    rules = all_of(  #463 (line in Coconut source)
        phony("file", withTempFile(note)),  #464 (line in Coconut source)
        phony("fails", withTempFile(lambda path: (seqM)(note(path), do_io(lambda: 1 // 0)))),  #465 (line in Coconut source)
        phony(  #466 (line in Coconut source)
            "directory",  #467 (line in Coconut source)
            withTempDir(  #468 (line in Coconut source)
                lambda path: (seqM)(note(path), writeFile_(os.path.join(path, "x"), "")))))  #469 (line in Coconut source)
    build(rules, "file", "directory")  #473 (line in Coconut source)
    crash(rules, "fails")  #474 (line in Coconut source)
    assert (len(paths), any(map(os.path.exists, paths))) == (3, False)  #475 (line in Coconut source)


# Errors in rules:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temporary_files)  #456 (line in Coconut source)


def test_catching_errors() -> None:  #481 (line in Coconut source)
    attempts = iter(count())  #482 (line in Coconut source)
    fail = do_io(lambda: 1 // 0)  #483 (line in Coconut source)
    rules = all_of(  #484 (line in Coconut source)
        phony("finally", actionFinally(log("a"), IO(lambda: append("log", "b")))),  #485 (line in Coconut source)
        phony("finally fails", actionFinally(fail, IO(lambda: append("log", "c")))),  #486 (line in Coconut source)
        phony("on exception", actionOnException(log("d"), IO(lambda: append("log", "?")))),  #487 (line in Coconut source)
        phony("exception", actionOnException(fail, IO(lambda: append("log", "e")))),  #488 (line in Coconut source)
        phony(  #489 (line in Coconut source)
            "bracket",  #490 (line in Coconut source)
            actionBracket(  #491 (line in Coconut source)
                IO(lambda: 5), lambda n: IO(lambda: append("log", str(n))), lambda n: log(str(n + 1)))),  #492 (line in Coconut source)
        phony("catch", actionCatch(fail, lambda _: log("f"))),  #495 (line in Coconut source)
        phony("need", actionCatch(need(["finally fails",]), lambda _: log("?"))),  #496 (line in Coconut source)
        phony("retry", actionRetry(4, do_io(lambda: 1 // max(0, next(attempts) - 2)))),  #497 (line in Coconut source)
        phony("give up", actionRetry(2, (seqM)(log("r"), fail))))  #498 (line in Coconut source)
    build(rules, "finally", "on exception", "bracket", "catch", "retry")  #500 (line in Coconut source)
    assert logged() == "abd65f"  #501 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "finally fails")  #502 (line in Coconut source)
    assert "ZeroDivisionError" in crash(rules, "give up")  #503 (line in Coconut source)
    # (what a rule needs has failed for good)
    assert "ZeroDivisionError" in crash(rules, "need")  #505 (line in Coconut source)
    assert logged() == "crrc"  #506 (line in Coconut source)


# Sharing what was built:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_catching_errors)  #481 (line in Coconut source)


class Contents(_coconut.NamedTuple("Contents", [("path", 'str')]), RuleResult[str]):  #512 (line in Coconut source)
    __slots__ = ()  #512 (line in Coconut source)
    _coconut_is_data = True  #512 (line in Coconut source)
    __match_args__ = ('path',)  #512 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #512 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #512 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #512 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #512 (line in Coconut source)
    def __eq__(self, other):  #512 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #512 (line in Coconut source)
    def __hash__(self):  #512 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #512 (line in Coconut source)
    if not TYPE_CHECKING:  #512 (line in Coconut source)
        path: str  #512 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #512 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #512 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #512 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #512 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #512 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #512 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #512 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #512 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #512 (line in Coconut source)
        __iter_getitem__ = None  #512 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #512 (line in Coconut source)


@pytest.mark.parametrize("how", ["--share-copy", "--share-symlink"])  #515 (line in Coconut source)
@_coconut_lazy_annotated  #516 (line in Coconut source)
def test_sharing(how: str) -> None:  #516 (line in Coconut source)
    @_coconut_tco  #517 (line in Coconut source)
    def rules(broken: bool):  #517 (line in Coconut source)
        stop = do_io(lambda: 1 // 0) if broken else pure(())  #518 (line in Coconut source)
        return _coconut_tail_call_of(all_of)(  #519 (line in Coconut source)
            phony("Phony", pure(())), (_coconut_op_U25_U3e)(  #520 (line in Coconut source)
            "File", (lambda out: (seqM)(stop, copyFile_("In", out)))), (_coconut_op_U25_U3e)(  #521 (line in Coconut source)
            "Phony.txt", (lambda out: (seqM)(need(["Phony",]), copyFile_("In", out)))),  #522 (line in Coconut source)
            addOracleCache(Contents, lambda question: (seqM)(stop, readFile_(question.path))), (_coconut_op_U25_U3e)(  #523 (line in Coconut source)
            "Oracle",  #524 (line in Coconut source)
                (lambda out: (bind)((seqM)(historyDisable, askOracle(Contents("In"))),  #525 (line in Coconut source)
                    (lambda text: writeFile_(out, text)))))  #526 (line in Coconut source)
            , (_coconut_op_U26_U25_U3e)(  #528 (line in Coconut source)
            ["Files1", "Files2"],  #529 (line in Coconut source)
                (lambda outs: (seqM)((seqM)(stop, copyFile_("In", outs[0])), copyFile_(  #530 (line in Coconut source)
                    "In", outs[1])))))  #531 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(rules, None, lambda: {"bool": lambda: bool})  #517 (line in Coconut source)


    outs = ["File", "Oracle", "Files1", "Files2", "Phony.txt"]  #536 (line in Coconut source)

    def runs(broken: bool, *args: str) -> T.Set[str]:  #538 (line in Coconut source)
        build(rules(broken), "--share=shared", how, *args, *outs)  #539 (line in Coconut source)
        return set(map(read, outs))  #540 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(runs, None, lambda: {"bool": lambda: bool, "str": lambda: str, "T": lambda: T})  #538 (line in Coconut source)


    write("In", "1")  #542 (line in Coconut source)
    assert runs(False) == {"1"}  #543 (line in Coconut source)
    write("In", "2")  #544 (line in Coconut source)
    assert runs(False) == {"2"}  #545 (line in Coconut source)
    write("In", "1")  #546 (line in Coconut source)
    crash(rules(True), "File")  #547 (line in Coconut source)
    assert runs(True) == {"1"}  #548 (line in Coconut source)
    # (what's shared is read-only, which Windows doesn't remove)
    consume(((os.chmod(path, 0o666), os.remove(path)) for path in outs))  #550 (line in Coconut source)
    write("In", "2")  #551 (line in Coconut source)
    assert runs(True) == {"2"}  #552 (line in Coconut source)
    assert runs(True, "--metadata=elsewhere") == {"2"}  #553 (line in Coconut source)
    write("In", "3")  #554 (line in Coconut source)
    assert raised(lambda: runs(True)) is not None  #555 (line in Coconut source)


# Databases:



def test_databases() -> None:  #561 (line in Coconut source)
    rules = all_of((_coconut_op_U25_U3e)(  #562 (line in Coconut source)
        "*.out",  #563 (line in Coconut source)
            (lambda out: (seqM)(  #564 (line in Coconut source)
            (seqM)(  #566 (line in Coconut source)
            log("x"), runAfter(  #564 (line in Coconut source)
                IO(lambda: append("after", "!")))),  #565 (line in Coconut source)
            copyFile_(out[:-3] + "in", out))))  #566 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #567 (line in Coconut source)
        "*.err", (lambda _: do_io(lambda: 1 // 0))))  #568 (line in Coconut source)
    write("a.in", "a")  #570 (line in Coconut source)
    write("b.in", "b")  #571 (line in Coconut source)
    opts = shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(())))  #572 (line in Coconut source)
    opened, close = unIO(shakeOpenDatabase(opts, rules))  #573 (line in Coconut source)
    db = unIO(opened)  #574 (line in Coconut source)
    results, after = unIO(shakeRunDatabase(db, [(seqM)(need(["a.out",]), pure(12)),]))  #575 (line in Coconut source)
    assert (results, logged()) == ([12,], "x")  #576 (line in Coconut source)
    write("a.in", "A")  #577 (line in Coconut source)
    unIO(shakeRunDatabase(db, [need(["a.out", "b.out"]),]))  #578 (line in Coconut source)
    assert (read("a.out"), logged()) == ("A", "xx")  #579 (line in Coconut source)
    again, _ = unIO(shakeRunDatabase(db, [(seqM)(need(["a.out",]), pure(13)), pure(14)]))  #580 (line in Coconut source)
    assert (again, logged()) == ([13, 14], "")  #581 (line in Coconut source)
    assert sorted(unIO(shakeLiveFilesDatabase(db))) == ["a.in", "a.out"]  #582 (line in Coconut source)
    unIO(shakeProfileDatabase(db, "report.json"))  #583 (line in Coconut source)
    assert "a.out" in json.dumps(json.loads(read("report.json")))  #584 (line in Coconut source)
    unIO(close)  #585 (line in Coconut source)
    assert "already closed" in str(raised(lambda: unIO(shakeRunDatabase(db, []))))  #586 (line in Coconut source)
    assert not os.path.exists("after")  #587 (line in Coconut source)
    unIO(shakeRunAfter(opts, after))  #588 (line in Coconut source)
    assert read("after") == "!"  #589 (line in Coconut source)

    errors: T.List[str] = []  #591 (line in Coconut source)

    @do  #593 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #594 (line in Coconut source)
    async def failing(database: T.Any) -> IO[Unit]:  #594 (line in Coconut source)
        await IO(  #595 (line in Coconut source)
            lambda: errors.append(  #596 (line in Coconut source)
                str(  #597 (line in Coconut source)
                    raised(  #598 (line in Coconut source)
                        lambda: unIO(  #599 (line in Coconut source)
                            shakeRunDatabase(database, [need(["foo.err", "bar.err"]),]))))))  #600 (line in Coconut source)
        return (bind)(shakeErrorsDatabase(database),  #606 (line in Coconut source)
            (lambda found: IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := errors.extend(sorted((name for name, _ in found)))) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := errors.extend(sorted((name for name, _ in found)))) is None else __coconut_none_coalesce_0__))))  #607 (line in Coconut source)


    unIO(shakeWithDatabase(opts._replace(shakeStaunch=True), rules, failing))  #610 (line in Coconut source)
    assert ("ZeroDivisionError" in errors[0], errors[1:]) == (  #611 (line in Coconut source)
        True, ["bar.err", "foo.err"])  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_databases)  #561 (line in Coconut source)


@pytest.mark.parametrize("cut", [1, 7, 30])  #616 (line in Coconut source)
@_coconut_lazy_annotated  #617 (line in Coconut source)
def test_databases_that_were_cut_short(cut: int) -> None:  #617 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("*.out", (lambda out: (seqM)(log("x"), copyFile_(out[:-3] + "in", out))))  #618 (line in Coconut source)
    write("a.in", "a")  #619 (line in Coconut source)
    write("b.in", "b")  #620 (line in Coconut source)
    build(rules, "a.out")  #621 (line in Coconut source)
    build(rules, "b.out")  #622 (line in Coconut source)
    logged()  #623 (line in Coconut source)
    path = max((  #624 (line in Coconut source)
            os.path.join(".shake", name)  #626 (line in Coconut source)
            for name in os.listdir(".shake")  #627 (line in Coconut source)
            if os.path.isfile(os.path.join(".shake", name))),  #628 (line in Coconut source)
        key=os.path.getsize)  #630 (line in Coconut source)
    os.truncate(path, os.path.getsize(path) - cut)  #632 (line in Coconut source)
    build(rules, "a.out", "b.out")  #633 (line in Coconut source)
    # (at most the last thing that was written is lost)
    assert logged() in ("", "x")  #635 (line in Coconut source)
    build(rules, "a.out", "b.out")  #636 (line in Coconut source)
    assert logged() == ""  #637 (line in Coconut source)


# Other kinds of rules:



class Package(_coconut.NamedTuple("Package", [("name", 'str')]), RuleResult[int]):  #643 (line in Coconut source)
    __slots__ = ()  #643 (line in Coconut source)
    _coconut_is_data = True  #643 (line in Coconut source)
    __match_args__ = ('name',)  #643 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #643 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #643 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #643 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #643 (line in Coconut source)
    def __eq__(self, other):  #643 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #643 (line in Coconut source)
    def __hash__(self):  #643 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #643 (line in Coconut source)
    if not TYPE_CHECKING:  #643 (line in Coconut source)
        name: str  #643 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #643 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #643 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #643 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #643 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #643 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #643 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #643 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #643 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #643 (line in Coconut source)
        __iter_getitem__ = None  #643 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #643 (line in Coconut source)


@_coconut_tco  #646 (line in Coconut source)
def _run_package(  #646 (line in Coconut source)
    key: Package,  #647 (line in Coconut source)
    old: Maybe[bytes],  #648 (line in Coconut source)
    mode: RunMode  #649 (line in Coconut source)
    ) -> Action[RunResult[int]]:  #650 (line in Coconut source)
    if (isinstance)(old, Just) and mode == RunDependenciesSame():  #653 (line in Coconut source)
        return _coconut_tail_call_of(pure)(RunResult(ChangedNothing(), old.x, decode(int, old.x)))  #652 (line in Coconut source)
    return _coconut_tail_call_of((bind))(readFile_(key.name), (lambda text: (seqM)(log("p"), pure(RunResult(  #654 (line in Coconut source)
            ChangedRecomputeDiff(), encode(len(text)), len(text))))))  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_run_package)  #646 (line in Coconut source)


def test_builtin_rules() -> None:  #660 (line in Coconut source)
    rules = all_of(  #661 (line in Coconut source)
        addBuiltinRule(Package, noLint, noIdentity, _run_package), (_coconut_op_U25_U3e)(  #662 (line in Coconut source)
        "out",  #663 (line in Coconut source)
            (lambda out: (bind)(apply1(Package("in")),  #664 (line in Coconut source)
                (lambda n: (seqM)(log("!"), writeFile_(out, str(n))))))))  #665 (line in Coconut source)
    write("in", "abc")  #669 (line in Coconut source)
    build(rules, "out")  #670 (line in Coconut source)
    build(rules, "out")  #671 (line in Coconut source)
    assert (read("out"), logged()) == ("3", "p!")  #672 (line in Coconut source)
    write("in", "abcd")  #673 (line in Coconut source)
    build(rules, "out")  #674 (line in Coconut source)
    assert (read("out"), logged()) == ("4", "p!")  #675 (line in Coconut source)


# Settings:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builtin_rules)  #660 (line in Coconut source)


def test_config_files() -> None:  #681 (line in Coconut source)
    rules = all_of(  #682 (line in Coconut source)
        usingConfigFile("config"), (_coconut_op_U25_U3e)(  #683 (line in Coconut source)
        "*.var",  #684 (line in Coconut source)
            (lambda out: (bind)(getConfig(out[:-4].upper()),  #685 (line in Coconut source)
                (lambda x: (seqM)(log(out[0]), writeFile_(out, fromMaybe("", x)))))))  #686 (line in Coconut source)
        , (_coconut_op_U25_U3e)(  #688 (line in Coconut source)
        "keys",  #689 (line in Coconut source)
            (lambda out: (bind)(getConfigKeys,  #690 (line in Coconut source)
                (lambda names: (seqM)(log("k"), writeFile_(out, " ".join(names))))))),  #691 (line in Coconut source)
        want(["hsflags.var", "cflags.var", "none.var", "keys"]))  #694 (line in Coconut source)
    write(  #696 (line in Coconut source)
        "config",  #697 (line in Coconut source)
        "# flags\nHEADERS_DIR = /path/to/dir\nCFLAGS = -O2 $\n    -I${HEADERS_DIR} -g\nHSFLAGS=-O2\n")  #698 (line in Coconut source)
    build(rules)  #700 (line in Coconut source)
    assert [read("cflags.var"), read("hsflags.var"), read("none.var"), read("keys")] == [  #701 (line in Coconut source)
        "-O2 -I/path/to/dir -g", "-O2", "", "CFLAGS HEADERS_DIR HSFLAGS"]  #702 (line in Coconut source)
    assert sorted(logged()) == ["c", "h", "k", "n"]  #704 (line in Coconut source)
    append("config", "CFLAGS = $CFLAGS -w\n")  #705 (line in Coconut source)
    build(rules)  #706 (line in Coconut source)
    assert (read("cflags.var"), logged()) == ("-O2 -I/path/to/dir -g -w", "c")  #707 (line in Coconut source)
    write("more", "A = ${SOURCE}/a\n")  #708 (line in Coconut source)
    write("config", "include more\nrule cc\n  command = gcc\n\nB = $$$A\n")  #709 (line in Coconut source)
    assert dict(unIO(readConfigFileWithEnv([("SOURCE", "/src"),], "config"))) == {  #710 (line in Coconut source)
        "SOURCE": "/src", "A": "/src/a", "B": "$/src/a"}  #711 (line in Coconut source)
    write("config", "nonsense\n")  #713 (line in Coconut source)
    assert "nonsense" in str(raised(lambda: unIO(readConfigFileWithEnv([], "config"))))  #714 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_config_files)  #681 (line in Coconut source)


@pytest.mark.parametrize("text, expected", [  #717 (line in Coconut source)
    ("", []),  #718 (line in Coconut source)
    ("a:b c\ndef : ee", [("a", ["b", "c"]), ("def", ["ee",])]),  #719 (line in Coconut source)
    ("a: #comment\n#comment : b\nc : d", [("a", []), ("c", ["d",])]),  #720 (line in Coconut source)
    ("a \\\n\t:b", [("a", ["b",]),]),  #721 (line in Coconut source)
    ("#comment\\    a : b", []),  #722 (line in Coconut source)
    ("a: b c \\\n    d e\n\nf:g", [("a", ["b", "c", "d", "e"]), ("f", ["g",])]),  #723 (line in Coconut source)
    ("foo/bar: \\\r\n c:/a1 \\\r\n x\r\n", [("foo/bar", ["c:/a1", "x"]),]),  #724 (line in Coconut source)
    ("output.o: src/file/with\\ space.cpp", [("output.o", ["src/file/with space.cpp",]),]),  #725 (line in Coconut source)
    ("a: b\\  c", [("a", ["b ", "c"]),]),  #726 (line in Coconut source)
    ("a: b\\ c\\ d e", [("a", ["b c d", "e"]),])])  #727 (line in Coconut source)
@_coconut_lazy_annotated  #729 (line in Coconut source)
def test_makefiles(text: str, expected: T.Any) -> None:  #729 (line in Coconut source)
    assert parseMakefile(text) == expected  #730 (line in Coconut source)



def test_needing_what_a_makefile_says() -> None:  #733 (line in Coconut source)
    rules = (_coconut_op_U25_U3e)("out",  #734 (line in Coconut source)
        (lambda out:  #735 (line in Coconut source)
        (seqM)((seqM)(  #738 (line in Coconut source)
        (seqM)(  #737 (line in Coconut source)
        do_io(  #735 (line in Coconut source)
            lambda: write("out.m", "out: in1 in2")),  #736 (line in Coconut source)
        needMakefileDependencies("out.m")),  #737 (line in Coconut source)
        log("!")), writeFile_(out, ""))))  #738 (line in Coconut source)
    write("in1", "")  #740 (line in Coconut source)
    write("in2", "")  #741 (line in Coconut source)
    build(rules, "out")  #742 (line in Coconut source)
    build(rules, "out")  #743 (line in Coconut source)
    write("in2", "x")  #744 (line in Coconut source)
    build(rules, "out")  #745 (line in Coconut source)
    assert logged() == "!!"  #746 (line in Coconut source)


# Command lines:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_needing_what_a_makefile_says)  #733 (line in Coconut source)


def test_more_flags() -> None:  #752 (line in Coconut source)
    flags = [  #753 (line in Coconut source)
        Option("", ["shout",], NoArg(Right(str.upper)), "Shouts"),  #754 (line in Coconut source)
        Option(  #755 (line in Coconut source)
            "s", ["say",], ReqArg((lambda text: Right(lambda old: old + text)), "TEXT"), "Says more")]  #756 (line in Coconut source)
    rules = lambda said: (_coconut_op_U25_U3e)("*", (lambda out: writeFile_(out, said)))  #759 (line in Coconut source)
    unIO(withArgs(["--say=abc", "-s", "d", "--shout", "out"], shakeArgsAccumulate(  #760 (line in Coconut source)
        shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(()))),  #761 (line in Coconut source)
        flags,  #762 (line in Coconut source)
        ">",  #763 (line in Coconut source)
        lambda said, targets: pure(Just(all_of(rules(said), want(targets)))))))  #764 (line in Coconut source)
    assert read("out") == ">ABCD"  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_more_flags)  #752 (line in Coconut source)


def test_pruning() -> None:  #769 (line in Coconut source)
    rules = lambda version: all_of((_coconut_op_U25_U3e)(  #770 (line in Coconut source)
        "*.out", (lambda out: writeFile_(out, ""))),  #771 (line in Coconut source)
        want([f"{i}.out" for i in range(version)]))  #772 (line in Coconut source)
    opts = shakeOptions._replace(shakeOutput=(lambda _, _msg: pure(())))  #774 (line in Coconut source)

    @_coconut_tco  #776 (line in Coconut source)
    def prune(live: T.List[str]) -> IO[T.Any]:  #776 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: [  #776 (line in Coconut source)
            os.remove(name)  #777 (line in Coconut source)
            for name in os.listdir(".")  #778 (line in Coconut source)
            if name.endswith(".out") and name not in live])  #779 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(prune, None, lambda: {"T": lambda: T, "str": lambda: str, "IO": lambda: IO})  #776 (line in Coconut source)


    unIO(withArgs([], shakeArgsPrune(opts, prune, rules(4))))  #782 (line in Coconut source)
    before = sorted((name for name in os.listdir(".") if name.endswith(".out")))  #783 (line in Coconut source)
    unIO(withArgs(["--prune",], shakeArgsPrune(opts, prune, rules(2))))  #784 (line in Coconut source)
    assert (before, sorted((name for name in os.listdir(".") if name.endswith(".out")))) == (  #785 (line in Coconut source)
        ["0.out", "1.out", "2.out", "3.out"], ["0.out", "1.out"])  #786 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pruning)  #769 (line in Coconut source)
