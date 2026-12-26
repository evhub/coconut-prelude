#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xfe8ce6d3

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_system2.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the later additions to System.FilePath, System.Directory, and System.Process."""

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



import os  #3 (line in Coconut source)
import signal  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
from datetime import datetime  #7 (line in Coconut source)
from datetime import timezone  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude import Just  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import unIO  #11 (line in Coconut source)
from prelude import IO  #11 (line in Coconut source)
from prelude.System.Directory import XdgCache  #12 (line in Coconut source)
from prelude.System.Directory import XdgConfig  #12 (line in Coconut source)
from prelude.System.Directory import XdgConfigDirs  #12 (line in Coconut source)
from prelude.System.Directory import XdgData  #12 (line in Coconut source)
from prelude.System.Directory import XdgDataDirs  #12 (line in Coconut source)
from prelude.System.Directory import XdgState  #12 (line in Coconut source)
from prelude.System.Directory import copyPermissions  #12 (line in Coconut source)
from prelude.System.Directory import createDirectoryLink  #12 (line in Coconut source)
from prelude.System.Directory import doesDirectoryExist  #12 (line in Coconut source)
from prelude.System.Directory import doesPathExist  #12 (line in Coconut source)
from prelude.System.Directory import emptyPermissions  #12 (line in Coconut source)
from prelude.System.Directory import executable  #12 (line in Coconut source)
from prelude.System.Directory import findExecutables  #12 (line in Coconut source)
from prelude.System.Directory import findExecutablesInDirectories  #12 (line in Coconut source)
from prelude.System.Directory import findFileWith  #12 (line in Coconut source)
from prelude.System.Directory import getAccessTime  #12 (line in Coconut source)
from prelude.System.Directory import getExecSearchPath  #12 (line in Coconut source)
from prelude.System.Directory import getModificationTime  #12 (line in Coconut source)
from prelude.System.Directory import getPermissions  #12 (line in Coconut source)
from prelude.System.Directory import getUserDocumentsDirectory  #12 (line in Coconut source)
from prelude.System.Directory import getXdgDirectory  #12 (line in Coconut source)
from prelude.System.Directory import getXdgDirectoryList  #12 (line in Coconut source)
from prelude.System.Directory import listDirectory  #12 (line in Coconut source)
from prelude.System.Directory import readable  #12 (line in Coconut source)
from prelude.System.Directory import removeDirectoryLink  #12 (line in Coconut source)
from prelude.System.Directory import setAccessTime  #12 (line in Coconut source)
from prelude.System.Directory import setModificationTime  #12 (line in Coconut source)
from prelude.System.Directory import setOwnerExecutable  #12 (line in Coconut source)
from prelude.System.Directory import setPermissions  #12 (line in Coconut source)
from prelude.System.Directory import writable  #12 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #44 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #44 (line in Coconut source)
from prelude.System.FilePath import dropDrive  #45 (line in Coconut source)
from prelude.System.FilePath import getSearchPath  #45 (line in Coconut source)
from prelude.System.FilePath import hasDrive  #45 (line in Coconut source)
from prelude.System.FilePath import isDrive  #45 (line in Coconut source)
from prelude.System.FilePath import isExtSeparator  #45 (line in Coconut source)
from prelude.System.FilePath import isSearchPathSeparator  #45 (line in Coconut source)
from prelude.System.FilePath import joinDrive  #45 (line in Coconut source)
from prelude.System.FilePath import makeValid  #45 (line in Coconut source)
from prelude.System.FilePath import replaceExtensions  #45 (line in Coconut source)
from prelude.System.FilePath import splitDrive  #45 (line in Coconut source)
from prelude.System.FilePath import takeDrive  #45 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U2d_U3c_U2e_U3e  #45 (line in Coconut source)
from prelude.System.IO import hClose  #59 (line in Coconut source)
from prelude.System.IO import hGetContents  #59 (line in Coconut source)
from prelude.System.IO import hPutStr  #59 (line in Coconut source)
from prelude.System.IO import openFile  #59 (line in Coconut source)
from prelude.System.IO import ReadMode  #59 (line in Coconut source)
from prelude.System.IO import WriteMode  #59 (line in Coconut source)
from prelude.System.Process import callCreateProcess  #67 (line in Coconut source)
from prelude.System.Process import createPipe  #67 (line in Coconut source)
from prelude.System.Process import createProcess_  #67 (line in Coconut source)
from prelude.System.Process import cmdspec  #67 (line in Coconut source)
from prelude.System.Process import getCurrentPid  #67 (line in Coconut source)
from prelude.System.Process import interruptProcessGroupOf  #67 (line in Coconut source)
from prelude.System.Process import proc  #67 (line in Coconut source)
from prelude.System.Process import RawCommand  #67 (line in Coconut source)
from prelude.System.Process import readCreateProcess  #67 (line in Coconut source)
from prelude.System.Process import runCommand  #67 (line in Coconut source)
from prelude.System.Process import runInteractiveCommand  #67 (line in Coconut source)
from prelude.System.Process import runInteractiveProcess  #67 (line in Coconut source)
from prelude.System.Process import runProcess  #67 (line in Coconut source)
from prelude.System.Process import shell  #67 (line in Coconut source)
from prelude.System.Process import showCommandForUser  #67 (line in Coconut source)
from prelude.System.Process import waitForProcess  #67 (line in Coconut source)
from prelude.tests.helpers import raised  #85 (line in Coconut source)

posix_only = pytest.mark.skipif(os.name == "nt", reason="POSIX paths and commands")  #87 (line in Coconut source)


@posix_only  #90 (line in Coconut source)
def test_drives() -> None:  #91 (line in Coconut source)
    # the examples in System.FilePath's documentation
    assert [splitDrive(p) for p in ("/test", "//test", "test/file", "file")] == [  #93 (line in Coconut source)
        ("/", "test"), ("//", "test"), ("", "test/file"), ("", "file")]  #94 (line in Coconut source)
    assert [isDrive(p) for p in ("/", "/foo", "")] == [True, False, False]  #96 (line in Coconut source)
    assert (  #97 (line in Coconut source)
        takeDrive("/a") == "/"  #98 (line in Coconut source)
        and dropDrive("/a") == "a"  #99 (line in Coconut source)
        and hasDrive("/a")  #100 (line in Coconut source)
        and not hasDrive("a"))  #101 (line in Coconut source)
    assert [joinDrive(*splitDrive(p)) for p in ("/a/b", "a/b", "/", "")] == [  #103 (line in Coconut source)
        "/a/b", "a/b", "/", ""]  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_drives)  #90 (line in Coconut source)


def test_filepath_gaps(monkeypatch: T.Any) -> None:  #108 (line in Coconut source)
    assert replaceExtensions("file.fred.bob", "txt") == "file.txt"  #109 (line in Coconut source)
    assert replaceExtensions("file.fred.bob", "tar.gz") == "file.tar.gz"  #110 (line in Coconut source)
    assert ((_coconut_op_U2d_U3c_U2e_U3e)(  #111 (line in Coconut source)
        "a.txt", "md") == "a.md"  #112 (line in Coconut source)
        and isExtSeparator(".")  #113 (line in Coconut source)
        and isSearchPathSeparator(os.pathsep))  #114 (line in Coconut source)
    assert (  #116 (line in Coconut source)
        makeValid("") == "_"  #117 (line in Coconut source)
        and makeValid("file\0name") == "file_name"  #118 (line in Coconut source)
        and makeValid("ok") == "ok")  #119 (line in Coconut source)
    monkeypatch.setenv("PATH", os.pathsep.join(["a", "", "b"]))  #121 (line in Coconut source)
    assert unIO(getSearchPath) == ["a", ".", "b"] == unIO(getExecSearchPath)  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_filepath_gaps)  #108 (line in Coconut source)


@posix_only  #125 (line in Coconut source)
def test_xdg_directories(monkeypatch: T.Any) -> None:  #126 (line in Coconut source)
    kinds = [XdgData(), XdgConfig(), XdgCache(), XdgState()]  #127 (line in Coconut source)
    names = [  #128 (line in Coconut source)
        "XDG_DATA_HOME",  #129 (line in Coconut source)
        "XDG_CONFIG_HOME",  #130 (line in Coconut source)
        "XDG_CACHE_HOME",  #131 (line in Coconut source)
        "XDG_STATE_HOME",  #132 (line in Coconut source)
        "XDG_DATA_DIRS",  #133 (line in Coconut source)
        "XDG_CONFIG_DIRS"]  #134 (line in Coconut source)
    consume((monkeypatch.delenv(name, raising=False) for name in names))  #136 (line in Coconut source)
    monkeypatch.setenv("HOME", "/home/me")  #137 (line in Coconut source)
    assert [unIO(getXdgDirectory(kind, "app")) for kind in kinds] == [  #138 (line in Coconut source)
        "/home/me/.local/share/app",  #139 (line in Coconut source)
        "/home/me/.config/app",  #140 (line in Coconut source)
        "/home/me/.cache/app",  #141 (line in Coconut source)
        "/home/me/.local/state/app"]  #142 (line in Coconut source)
    assert unIO(getXdgDirectoryList(XdgDataDirs())) == [  #144 (line in Coconut source)
        "/usr/local/share/", "/usr/share/"]  #145 (line in Coconut source)
    assert (  #147 (line in Coconut source)
        unIO(getXdgDirectoryList(XdgConfigDirs())) == ["/etc/xdg",]  #148 (line in Coconut source)
        and unIO(getUserDocumentsDirectory) == "/home/me")  #149 (line in Coconut source)
    monkeypatch.setenv("XDG_CONFIG_HOME", "/config")  #151 (line in Coconut source)
    monkeypatch.setenv("XDG_CACHE_HOME", "relative")  #152 (line in Coconut source)
    monkeypatch.setenv("XDG_DATA_DIRS", "/a:/b")  #153 (line in Coconut source)
    assert (  #154 (line in Coconut source)
        unIO(getXdgDirectory(XdgConfig(), "")) == "/config"  #155 (line in Coconut source)
        and unIO(getXdgDirectory(XdgConfig(), "/app")) == "/app")  #156 (line in Coconut source)
    assert unIO(getXdgDirectory(XdgCache(), "app")) == "/home/me/.cache/app"  #158 (line in Coconut source)
    assert unIO(getXdgDirectoryList(XdgDataDirs())) == ["/a", "/b"]  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_xdg_directories)  #125 (line in Coconut source)


@posix_only  #162 (line in Coconut source)
def test_finding_files_and_permissions(tmp_path: T.Any, monkeypatch: T.Any) -> None:  #163 (line in Coconut source)
    dirs = [str(tmp_path / d) for d in ("one", "two")]  #164 (line in Coconut source)
    tools = [os.path.join(d, "tool") for d in dirs]  #165 (line in Coconut source)
    consume(map(os.mkdir, dirs))  #166 (line in Coconut source)
    consume((open(tool, "w").close() for tool in tools))  #167 (line in Coconut source)
    unIO(  #168 (line in Coconut source)
        setPermissions(  #169 (line in Coconut source)
            tools[1], (setOwnerExecutable)(True, unIO(getPermissions(tools[1])))))  #170 (line in Coconut source)
    assert unIO(findExecutablesInDirectories(dirs, "tool")) == [tools[1],]  #173 (line in Coconut source)
    monkeypatch.setenv("PATH", ":".join(dirs))  #174 (line in Coconut source)
    assert (  #175 (line in Coconut source)
        unIO(findExecutables("tool")) == [tools[1],]  #176 (line in Coconut source)
        and unIO(findExecutables("other")) == [])  #177 (line in Coconut source)
    in_two = lambda path: IO(lambda: "two" in os.path.basename(os.path.dirname(path)))  #179 (line in Coconut source)
    assert (  #180 (line in Coconut source)
        unIO(findFileWith(in_two, dirs, "tool")) == Just(tools[1])  #181 (line in Coconut source)
        and unIO(findFileWith(in_two, dirs, "x")) == nothing)  #182 (line in Coconut source)
    unIO(copyPermissions(tools[1], tools[0]))  #184 (line in Coconut source)
    assert (  #185 (line in Coconut source)
        executable(unIO(getPermissions(tools[0])))  #186 (line in Coconut source)
        and readable(unIO(getPermissions(tools[0])))  #187 (line in Coconut source)
        and not writable(emptyPermissions))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_finding_files_and_permissions)  #162 (line in Coconut source)


def test_times_and_links(tmp_path: T.Any) -> None:  #192 (line in Coconut source)
    path, target = str(tmp_path / "file"), str(tmp_path / "dir")  #193 (line in Coconut source)
    open(path, "w").close()  #194 (line in Coconut source)
    old, older = (  #195 (line in Coconut source)
        datetime(2001, 2, 3, 4, 5, 6, 789012, timezone.utc),  #196 (line in Coconut source)
        datetime(1999, 1, 1, tzinfo=timezone.utc))  #197 (line in Coconut source)
    unIO(setModificationTime(path, old))  #199 (line in Coconut source)
    unIO(setAccessTime(path, older))  #200 (line in Coconut source)
    assert unIO(getModificationTime(path)) == old and unIO(getAccessTime(path)) == older  #201 (line in Coconut source)
    os.mkdir(target)  #202 (line in Coconut source)
    unIO(createDirectoryLink(target, path + "-link"))  #203 (line in Coconut source)
    assert unIO(doesDirectoryExist(path + "-link"))  #204 (line in Coconut source)
    unIO(removeDirectoryLink(path + "-link"))  #205 (line in Coconut source)
    assert not unIO(doesPathExist(path + "-link")) and unIO(listDirectory(target)) == []  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_times_and_links)  #192 (line in Coconut source)


python: T.List[str] = ["-c", "import sys; print(sys.stdin.read().upper(), end='')"]  #209 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #209 (line in Coconut source)


def test_interactive_processes(tmp_path: T.Any) -> None:  #212 (line in Coconut source)
    inp, out, err, ph = unIO(  #213 (line in Coconut source)
        runInteractiveProcess(sys.executable, python, Just(str(tmp_path)), nothing))  #214 (line in Coconut source)
    unIO(hPutStr(inp, "hello"))  #216 (line in Coconut source)
    unIO(hClose(inp))  #217 (line in Coconut source)
    assert (  #218 (line in Coconut source)
        unIO(hGetContents(out)) == "HELLO"  #219 (line in Coconut source)
        and unIO(hGetContents(err)) == ""  #220 (line in Coconut source)
        and unIO(waitForProcess(ph)) == ExitSuccess())  #221 (line in Coconut source)
    inp2, out2, err2, ph2 = unIO(runInteractiveCommand("echo hi"))  #223 (line in Coconut source)
    assert (  #224 (line in Coconut source)
        unIO(hGetContents(out2)).strip() == "hi"  #225 (line in Coconut source)
        and unIO(waitForProcess(ph2)) == ExitSuccess())  #226 (line in Coconut source)
    consume((unIO(hClose(h)) for h in (inp2, out2, err2, out, err)))  #228 (line in Coconut source)
    assert unIO(waitForProcess(unIO(runCommand("exit 3")))) == ExitFailure(3)  #229 (line in Coconut source)
    # with handles for its input and output
    path = str(tmp_path / "out")  #231 (line in Coconut source)
    (tmp_path / "in").write_text("abc")  #232 (line in Coconut source)
    source, sink = (  #233 (line in Coconut source)
        unIO(openFile(str(tmp_path / "in"), ReadMode())),  #234 (line in Coconut source)
        unIO(openFile(path, WriteMode())))  #235 (line in Coconut source)
    unIO(  #237 (line in Coconut source)
        waitForProcess(  #238 (line in Coconut source)
            unIO(  #239 (line in Coconut source)
                runProcess(  #240 (line in Coconut source)
                    sys.executable,  #241 (line in Coconut source)
                    python,  #242 (line in Coconut source)
                    nothing,  #243 (line in Coconut source)
                    nothing,  #244 (line in Coconut source)
                    Just(source),  #245 (line in Coconut source)
                    Just(sink),  #246 (line in Coconut source)
                    nothing))))  #247 (line in Coconut source)
    consume((unIO(hClose(h)) for h in (source, sink)))  #252 (line in Coconut source)
    assert (tmp_path / "out").read_text() == "ABC"  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interactive_processes)  #212 (line in Coconut source)


def test_process_gaps() -> None:  #256 (line in Coconut source)
    assert (  #257 (line in Coconut source)
        unIO(getCurrentPid) == os.getpid()  #258 (line in Coconut source)
        and cmdspec(proc("ls", ["-l",])) == RawCommand("ls", ("-l",)))  #259 (line in Coconut source)
    read_end, write_end = unIO(createPipe)  #261 (line in Coconut source)
    unIO(hPutStr(write_end, "through a pipe"))  #262 (line in Coconut source)
    unIO(hClose(write_end))  #263 (line in Coconut source)
    assert unIO(hGetContents(read_end)) == "through a pipe"  #264 (line in Coconut source)
    unIO(hClose(read_end))  #265 (line in Coconut source)
    assert "callCreateProcess" in str(  #266 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: unIO(callCreateProcess(shell("exit 2"))))))  #267 (line in Coconut source)
    _, _, _, ph = unIO(createProcess_("test", proc(sys.executable, ["-c", ""])))  #269 (line in Coconut source)
    assert unIO(waitForProcess(ph)) == ExitSuccess()  #270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_process_gaps)  #256 (line in Coconut source)


@posix_only  #273 (line in Coconut source)
def test_process_groups_and_quoting() -> None:  #274 (line in Coconut source)
    show_group = proc(  #275 (line in Coconut source)
        sys.executable, [  #276 (line in Coconut source)
            "-c",  #278 (line in Coconut source)
            "import os; print(os.getpgrp() == os.getpid(), os.getsid(0) == os.getpid())"])  #279 (line in Coconut source)
    assert unIO(readCreateProcess(show_group, "")) == "False False\n"  #282 (line in Coconut source)
    assert (  #283 (line in Coconut source)
        unIO(readCreateProcess(show_group._replace(create_group=True), ""))  #284 (line in Coconut source)
        == "True False\n")  #285 (line in Coconut source)
    assert (  #287 (line in Coconut source)
        unIO(readCreateProcess(show_group._replace(new_session=True), ""))  #288 (line in Coconut source)
        == "True True\n")  #289 (line in Coconut source)
    # (a shell's background jobs ignore SIGINT, and what they start inherits that)
    signal.signal(signal.SIGINT, signal.default_int_handler)  #292 (line in Coconut source)
    _, _, _, ph = unIO(  #293 (line in Coconut source)
        createProcess_("test", proc("sleep", ["30",])._replace(create_group=True)))  #294 (line in Coconut source)
    unIO(interruptProcessGroupOf(ph))  #296 (line in Coconut source)
    assert unIO(waitForProcess(ph)) == ExitFailure(-2)  #297 (line in Coconut source)
    assert (  #298 (line in Coconut source)
        showCommandForUser("echo", ["a b", "it's", "", "x.y/z"])  #299 (line in Coconut source)
        == "echo 'a b' 'it'\\''s' '' x.y/z")  #300 (line in Coconut source)
    assert (  #302 (line in Coconut source)
        unIO(  #303 (line in Coconut source)
            readCreateProcess(  #304 (line in Coconut source)
                shell(showCommandForUser("printf", ["%s", "it's $HOME"])), ""))  #305 (line in Coconut source)
        == "it's $HOME")  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_process_groups_and_quoting)  #273 (line in Coconut source)
