#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x850ee3fd

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_system_text.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.FilePath, Directory, Process, CPUTime, Info, Mem, and Data.Text."""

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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, MatchError, CoconutWarning, MYPY, enumerate, filter, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType]
else:
    from __coconut__ import *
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
import sys  #4 (line in Coconut source)
import time  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.tests.helpers import raised  #10 (line in Coconut source)
from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import lt  #12 (line in Coconut source)
from prelude.base.types import eq  #12 (line in Coconut source)
from prelude.base.types import gt  #12 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #13 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.do_notation import do  #15 (line in Coconut source)
from prelude.System.Exit import ExitSuccess  #16 (line in Coconut source)
from prelude.System.Exit import ExitFailure  #16 (line in Coconut source)
from prelude.System.IO import hGetContents  #17 (line in Coconut source)
from prelude.System.IO import hPutStr  #17 (line in Coconut source)
from prelude.System.IO import hClose  #17 (line in Coconut source)
from prelude.System.Timeout import timeout  #18 (line in Coconut source)
import prelude.System.FilePath as F  #19 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2f_U3e  #20 (line in Coconut source)
from prelude.System.FilePath import _coconut_op_U3c_U2e_U3e  #20 (line in Coconut source)
import prelude.System.Directory as D  #21 (line in Coconut source)
import prelude.System.Process as P  #22 (line in Coconut source)
import prelude.System.CPUTime as CPU  #23 (line in Coconut source)
import prelude.System.Info as Info  #24 (line in Coconut source)
import prelude.System.Mem as Mem  #25 (line in Coconut source)
import prelude.Data.Text as Tx  #26 (line in Coconut source)
import prelude.Data.Text.Read as TR  #27 (line in Coconut source)
import prelude.Data.Text.Encoding as TE  #28 (line in Coconut source)
import prelude.Data.Text.IO as TIO  #29 (line in Coconut source)


posix_only = pytest.mark.skipif(os.name != "posix", reason="POSIX paths and commands")  #32 (line in Coconut source)


# System.FilePath:


@posix_only  #38 (line in Coconut source)
def test_extensions() -> None:  #39 (line in Coconut source)
    assert F.splitExtension("/directory/path.ext") == ("/directory/path", ".ext")  #40 (line in Coconut source)
    assert F.splitExtension("file.txt/boris") == ("file.txt/boris", "")  #41 (line in Coconut source)
    assert F.splitExtension("file/path.txt.bob.fred") == ("file/path.txt.bob", ".fred")  #42 (line in Coconut source)
    assert F.splitExtensions("file.tar.gz") == ("file", ".tar.gz")  #43 (line in Coconut source)
    assert F.takeExtension("a/b.c") == ".c"  #44 (line in Coconut source)
    assert F.replaceExtension("file.txt", "bob") == "file.bob"  #45 (line in Coconut source)
    assert F.replaceExtension("file.txt", "") == "file"  #46 (line in Coconut source)
    assert F.addExtension("file.", ".bib") == "file..bib"  #47 (line in Coconut source)
    assert F.addExtension("/", "x") == "/.x"  #48 (line in Coconut source)
    assert (_coconut_op_U3c_U2e_U3e)("dir/file", "txt") == "dir/file.txt"  #49 (line in Coconut source)
    assert F.hasExtension("a.b") and not F.hasExtension("a/b")  #50 (line in Coconut source)
    assert F.isExtensionOf("tar.gz", "bar/foo.tar.gz")  #51 (line in Coconut source)
    assert not F.isExtensionOf("ar.gz", "bar/foo.tar.gz")  #52 (line in Coconut source)
    assert F.stripExtension("hs.o", "foo.x.hs.o") == Just("foo.x")  #53 (line in Coconut source)
    assert F.stripExtension("hi.o", "foo.x.hs.o") == nothing  #54 (line in Coconut source)
    assert F.takeExtensions("file.tar.gz") == ".tar.gz"  #55 (line in Coconut source)
    assert F.dropExtensions("file.tar.gz") == "file"  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extensions)  #38 (line in Coconut source)


@posix_only  #59 (line in Coconut source)
def test_file_names() -> None:  #60 (line in Coconut source)
    assert F.splitFileName("/directory/file.ext") == ("/directory/", "file.ext")  #61 (line in Coconut source)
    assert F.splitFileName("bob") == ("./", "bob")  #62 (line in Coconut source)
    assert F.splitFileName("/") == ("/", "")  #63 (line in Coconut source)
    assert F.takeFileName("test/") == ""  #64 (line in Coconut source)
    assert F.takeBaseName("file/file.tar.gz") == "file.tar"  #65 (line in Coconut source)
    assert F.replaceBaseName("/dave/fred/bob.gz.tar", "new") == "/dave/fred/new.tar"  #66 (line in Coconut source)
    assert F.replaceFileName("/directory/other.txt", "file.ext") == "/directory/file.ext"  #67 (line in Coconut source)
    assert F.takeDirectory("foo/bar/baz/") == "foo/bar/baz"  #68 (line in Coconut source)
    assert F.takeDirectory("foo") == "."  #69 (line in Coconut source)
    assert F.takeDirectory("/") == "/"  #70 (line in Coconut source)
    assert F.replaceDirectory("root/file.ext", "/directory/") == "/directory/file.ext"  #71 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)("/directory", "file.ext") == "/directory/file.ext"  #72 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)("directory", "/file.ext") == "/file.ext"  #73 (line in Coconut source)
    assert F.combine("home", "bob") == "home/bob"  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_names)  #59 (line in Coconut source)


@posix_only  #77 (line in Coconut source)
def test_paths() -> None:  #78 (line in Coconut source)
    assert F.splitPath("/directory/file.ext") == ["/", "directory/", "file.ext"]  #79 (line in Coconut source)
    assert F.splitPath("test//item/") == ["test//", "item/"]  #80 (line in Coconut source)
    assert F.splitPath("") == []  #81 (line in Coconut source)
    assert F.splitDirectories("/test/file") == ["/", "test", "file"]  #82 (line in Coconut source)
    assert F.joinPath(["/", "directory/", "file.ext"]) == "/directory/file.ext"  #83 (line in Coconut source)
    assert F.normalise("/file/./test") == "/file/test"  #84 (line in Coconut source)
    assert F.normalise("/test/file/../bob/fred/") == "/test/file/../bob/fred/"  #85 (line in Coconut source)
    assert F.normalise("./bob/fred/") == "bob/fred/"  #86 (line in Coconut source)
    assert F.normalise("./.") == "./"  #87 (line in Coconut source)
    assert F.normalise("//home") == "/home"  #88 (line in Coconut source)
    assert F.makeRelative("/home/", "/home/bob/foo/bar") == "bob/foo/bar"  #89 (line in Coconut source)
    assert F.makeRelative("/fred", "bob") == "bob"  #90 (line in Coconut source)
    assert F.makeRelative("/file/test", "/file/test/fred/") == "fred/"  #91 (line in Coconut source)
    assert F.splitSearchPath("File1::File2") == ["File1", ".", "File2"]  #92 (line in Coconut source)
    assert F.isAbsolute("/x") and F.isRelative("x/y")  #93 (line in Coconut source)
    assert F.dropTrailingPathSeparator("file/test/") == "file/test"  #94 (line in Coconut source)
    assert F.dropTrailingPathSeparator("/") == "/"  #95 (line in Coconut source)
    assert F.addTrailingPathSeparator("test/rest") == "test/rest/"  #96 (line in Coconut source)
    assert F.equalFilePath("foo", "./foo/")  #97 (line in Coconut source)
    assert not F.equalFilePath("foo", "/foo")  #98 (line in Coconut source)
    assert F.isValid("a") and not F.isValid("")  #99 (line in Coconut source)


# System.Directory:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths)  #77 (line in Coconut source)


def test_directory(tmp_path: T.Any) -> None:  #105 (line in Coconut source)
    root = str(tmp_path)  #106 (line in Coconut source)
    nested = (_coconut_op_U3c_U2f_U3e)((_coconut_op_U3c_U2f_U3e)(root, "a"), "b")  #107 (line in Coconut source)
    file_a = (_coconut_op_U3c_U2f_U3e)((_coconut_op_U3c_U2f_U3e)(root, "a"), "f.txt")  #108 (line in Coconut source)
    unIO(D.createDirectoryIfMissing(True, nested))  #109 (line in Coconut source)
    unIO(D.createDirectoryIfMissing(False, nested))  #110 (line in Coconut source)
    assert unIO(D.doesDirectoryExist(nested))  #111 (line in Coconut source)
    with open(file_a, "w") as f:  #112 (line in Coconut source)
        f.write("hello")  #113 (line in Coconut source)
    assert unIO(D.getFileSize(file_a)) == 5  #114 (line in Coconut source)
    assert unIO(D.doesFileExist(file_a)) and not unIO(D.doesFileExist(nested))  #115 (line in Coconut source)
    assert sorted(unIO(D.listDirectory((_coconut_op_U3c_U2f_U3e)(root, "a")))) == ["b", "f.txt"]  #116 (line in Coconut source)
    assert "." in unIO(D.getDirectoryContents(root))  #117 (line in Coconut source)
    unIO(D.copyFile(file_a, (_coconut_op_U3c_U2f_U3e)(root, "g.txt")))  #118 (line in Coconut source)
    unIO(D.renameFile((_coconut_op_U3c_U2f_U3e)(root, "g.txt"), (_coconut_op_U3c_U2f_U3e)(root, "h.txt")))  #119 (line in Coconut source)
    assert unIO(D.findFile([nested, root], "h.txt")) == Just((_coconut_op_U3c_U2f_U3e)(root, "h.txt"))  #120 (line in Coconut source)
    assert unIO(D.findFile([nested,], "h.txt")) == nothing  #121 (line in Coconut source)
    assert unIO(D.findFiles([root, nested, root], "h.txt")) == [(_coconut_op_U3c_U2f_U3e)(root, "h.txt"),] * 2  #122 (line in Coconut source)
    assert unIO(D.getModificationTime(file_a)).tzinfo is not None  #123 (line in Coconut source)
    perms = unIO(D.getPermissions(file_a))  #124 (line in Coconut source)
    assert perms.readable and not perms.searchable  #125 (line in Coconut source)
    assert unIO(D.getPermissions(nested)).searchable  #126 (line in Coconut source)
    if os.name == "posix":  #127 (line in Coconut source)
        unIO(D.setPermissions(file_a, D.setOwnerExecutable(True, perms)))  #128 (line in Coconut source)
        assert unIO(D.getPermissions(file_a)).executable  #129 (line in Coconut source)
    unIO(D.removeFile((_coconut_op_U3c_U2f_U3e)(root, "h.txt")))  #130 (line in Coconut source)
    assert not unIO(D.doesPathExist((_coconut_op_U3c_U2f_U3e)(root, "h.txt")))  #131 (line in Coconut source)
    unIO(D.removePathForcibly((_coconut_op_U3c_U2f_U3e)(root, "a")))  #132 (line in Coconut source)
    unIO(D.removePathForcibly((_coconut_op_U3c_U2f_U3e)(root, "a")))  #133 (line in Coconut source)
    assert unIO(D.listDirectory(root)) == []  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_directory)  #105 (line in Coconut source)


def test_current_directory(tmp_path: T.Any) -> None:  #137 (line in Coconut source)
    before = os.getcwd()  #138 (line in Coconut source)
    inside = unIO(D.withCurrentDirectory(str(tmp_path), D.getCurrentDirectory))  #139 (line in Coconut source)
    assert os.path.samefile(inside, str(tmp_path))  #140 (line in Coconut source)
    assert os.getcwd() == before  #141 (line in Coconut source)
    with pytest.raises(ZeroDivisionError):  #142 (line in Coconut source)
        unIO(  #143 (line in Coconut source)
            D.withCurrentDirectory(  #144 (line in Coconut source)
                str(tmp_path), (fmap)(lambda _: 1 / 0, D.getCurrentDirectory)))  #145 (line in Coconut source)
    assert os.getcwd() == before  #148 (line in Coconut source)
    assert unIO(D.makeAbsolute("x")) == os.path.join(before, "x")  #149 (line in Coconut source)
    assert (  #150 (line in Coconut source)
        unIO(D.makeRelativeToCurrentDirectory(os.path.join(before, "a", "b")))  #151 (line in Coconut source)
        == (_coconut_op_U3c_U2f_U3e)("a", "b"))  #152 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_current_directory)  #137 (line in Coconut source)


def test_executables() -> None:  #156 (line in Coconut source)
    assert (isinstance)(unIO(D.findExecutable(os.path.basename(sys.executable))), Just)  #157 (line in Coconut source)
    assert unIO(D.findExecutable("surely-not-an-executable-xyz")) == nothing  #158 (line in Coconut source)


# System.Process:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_executables)  #156 (line in Coconut source)


python = sys.executable  #164 (line in Coconut source)


def test_read_process() -> None:  #167 (line in Coconut source)
    assert (  #168 (line in Coconut source)
        unIO(P.readProcess(python, ["-c", "print(input().upper())"], "hi\n")) == "HI\n")  #169 (line in Coconut source)
    code, out, err = unIO(  #171 (line in Coconut source)
        P.readProcessWithExitCode(  #172 (line in Coconut source)
            python,  #173 (line in Coconut source)
            ["-c", "import sys; print('out'); sys.stderr.write('err'); sys.exit(3)"],  #174 (line in Coconut source)
            ""))  #175 (line in Coconut source)
    assert (code, out.strip(), err) == (ExitFailure(3), "out", "err")  #178 (line in Coconut source)
    with pytest.raises(OSError, match=r"exit 1"):  #179 (line in Coconut source)
        unIO(P.readProcess(python, ["-c", "import sys; sys.exit(1)"], ""))  #180 (line in Coconut source)
    with pytest.raises(OSError, match=r"exit 2"):  #181 (line in Coconut source)
        unIO(P.callProcess(python, ["-c", "import sys; sys.exit(2)"]))  #182 (line in Coconut source)
    assert unIO(P.rawSystem(python, ["-c", "pass"])) == ExitSuccess()  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read_process)  #167 (line in Coconut source)


def test_create_process(tmp_path: T.Any) -> None:  #186 (line in Coconut source)
    cp = P.proc(  #187 (line in Coconut source)
        python, [  #188 (line in Coconut source)
            "-c",  #190 (line in Coconut source)
            "import os, sys; print(os.getcwd(), os.environ['FOO'], sys.stdin.read())"])  #191 (line in Coconut source)
    out = unIO(  #194 (line in Coconut source)
        P.readCreateProcess(  #195 (line in Coconut source)
            cp._replace(cwd=Just(str(tmp_path)), env=Just(dict(os.environ, FOO="bar"))),  #196 (line in Coconut source)
            "in"))  #197 (line in Coconut source)
    path, foo, rest = out.split()  #200 (line in Coconut source)
    assert os.path.samefile(path, str(tmp_path))  #201 (line in Coconut source)
    assert (foo, rest) == ("bar", "in")  #202 (line in Coconut source)

    cat = P.proc(python, ["-c", "import sys; sys.stdout.write(sys.stdin.read())"])._replace(  #204 (line in Coconut source)
        std_in=P.CreatePipe(), std_out=P.CreatePipe())  #205 (line in Coconut source)
    i, o, e, ph = unIO(P.createProcess(cat))  #207 (line in Coconut source)
    assert e == nothing, TYPE_CHECKING or _coconut_assert_msg('e == nothing', 'e', e, 'nothing', nothing)  #208 (line in Coconut source)
    unIO(hPutStr(fromJust(i), "piped"))  #209 (line in Coconut source)
    unIO(hClose(fromJust(i)))  #210 (line in Coconut source)
    assert unIO(hGetContents(fromJust(o))) == "piped"  #211 (line in Coconut source)
    assert unIO(P.waitForProcess(ph)) == ExitSuccess()  #212 (line in Coconut source)
    assert unIO(P.getProcessExitCode(ph)) == Just(ExitSuccess())  #213 (line in Coconut source)
    assert unIO(P.getPid(ph)) == nothing  #214 (line in Coconut source)

    echo = P.proc(python, ["-c", "print('with')"])._replace(std_out=P.CreatePipe())  #216 (line in Coconut source)
    assert (  #217 (line in Coconut source)
        unIO(  #218 (line in Coconut source)
            P.withCreateProcess(echo, lambda i, o, e, ph: hGetContents(fromJust(o)))  #219 (line in Coconut source)
        ).strip()  #220 (line in Coconut source)
        == "with")  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_create_process)  #186 (line in Coconut source)


def test_spawn_and_terminate() -> None:  #225 (line in Coconut source)
    ph = unIO(P.spawnProcess(python, ["-c", "import time; time.sleep(30)"]))  #226 (line in Coconut source)
    assert unIO(P.getProcessExitCode(ph)) == nothing  #227 (line in Coconut source)
    assert (isinstance)(unIO(P.getPid(ph)), Just)  #228 (line in Coconut source)
    unIO(P.terminateProcess(ph))  #229 (line in Coconut source)
    assert (isinstance)(unIO(P.waitForProcess(ph)), ExitFailure)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_spawn_and_terminate)  #225 (line in Coconut source)


@posix_only  #233 (line in Coconut source)
def test_shell_commands() -> None:  #234 (line in Coconut source)
    assert unIO(P.readCreateProcess(P.shell("echo $((1 + 2))"), "")) == "3\n"  #235 (line in Coconut source)
    assert unIO(P.system("exit 5")) == ExitFailure(5)  #236 (line in Coconut source)
    assert unIO(P.callCommand("true")) == ()  #237 (line in Coconut source)


# System.CPUTime, System.Info, System.Mem:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_shell_commands)  #233 (line in Coconut source)


def test_cputime_info_mem() -> None:  #243 (line in Coconut source)
    t0 = unIO(CPU.getCPUTime)  #244 (line in Coconut source)
    sum(range(100000))  #245 (line in Coconut source)
    assert unIO(CPU.getCPUTime) >= t0 > 0  #246 (line in Coconut source)
    assert CPU.cpuTimePrecision > 0, TYPE_CHECKING or _coconut_assert_msg('CPU.cpuTimePrecision > 0', 'CPU.cpuTimePrecision', CPU.cpuTimePrecision)  #247 (line in Coconut source)
    assert Info.os and Info.arch and Info.compilerName  #248 (line in Coconut source)
    assert Info.compilerVersion.versionBranch == list(sys.version_info[:2])  #249 (line in Coconut source)
    assert unIO(Mem.performGC) == ()  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cputime_info_mem)  #243 (line in Coconut source)


def test_io_programs(tmp_path: T.Any) -> None:  #253 (line in Coconut source)
    @do  #254 (line in Coconut source)
    def program(root: str) -> T.Generator[T.Any, T.Any, T.Any]:  #255 (line in Coconut source)
        path = (_coconut_op_U3c_U2e_U3e)((_coconut_op_U3c_U2f_U3e)((_coconut_op_U3c_U2f_U3e)(root, "dir"), "notes"), "txt")  #256 (line in Coconut source)
        yield D.createDirectoryIfMissing(True, F.takeDirectory(path))  #257 (line in Coconut source)
        yield TIO.writeFile(path, "some notes")  #258 (line in Coconut source)
        size = yield D.getFileSize(path)  #259 (line in Coconut source)
        found = yield D.findFile([(_coconut_op_U3c_U2f_U3e)(root, "dir"),], F.takeFileName(path))  #260 (line in Coconut source)
        return (size, found, F.takeBaseName(path))  #261 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(program, None, lambda: {"str": lambda: str, "T": lambda: T})  #254 (line in Coconut source)


    assert unIO(program(str(tmp_path))) == (  #263 (line in Coconut source)
        10, Just((_coconut_op_U3c_U2f_U3e)((_coconut_op_U3c_U2f_U3e)(str(tmp_path), "dir"), "notes.txt")), "notes")  #264 (line in Coconut source)


# Data.Text:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_io_programs)  #253 (line in Coconut source)


def test_text_basics() -> None:  #271 (line in Coconut source)
    assert Tx.pack(["a", "b"]) == "ab" == Tx.unpack("ab")  #272 (line in Coconut source)
    assert Tx.uncons("abc") == Just(("a", "bc"))  #273 (line in Coconut source)
    assert Tx.uncons("") == nothing  #274 (line in Coconut source)
    assert Tx.unsnoc("abc") == Just(("ab", "c"))  #275 (line in Coconut source)
    assert (  #276 (line in Coconut source)
        (Tx.compareLength("abc", 2), Tx.compareLength("ab", 2), Tx.compareLength("", 2))  #277 (line in Coconut source)
        == (gt, eq, lt))  #278 (line in Coconut source)
    assert Tx.map(str.upper, "ab") == "AB"  #280 (line in Coconut source)
    assert (  #281 (line in Coconut source)
        Tx.intercalate("NI!", ["We", "seek", "the", "Holy", "Grail"])  #282 (line in Coconut source)
        == "WeNI!seekNI!theNI!HolyNI!Grail")  #283 (line in Coconut source)
    assert Tx.intersperse(".", "SHIELD") == "S.H.I.E.L.D"  #285 (line in Coconut source)
    assert Tx.transpose(["abc", "de"]) == ["ad", "be", "c"]  #286 (line in Coconut source)
    assert Tx.replace("ofo", "bar", "ofofo") == "barfo"  #287 (line in Coconut source)
    assert Tx.toCaseFold("Straße") == "strasse"  #288 (line in Coconut source)
    assert Tx.justifyLeft(7, "x", "foo") == "fooxxxx"  #289 (line in Coconut source)
    assert Tx.justifyRight(7, "x", "bar") == "xxxxbar"  #290 (line in Coconut source)
    assert Tx.center(8, "x", "HS") == "xxxHSxxx"  #291 (line in Coconut source)
    assert Tx.center(5, "x", "HS") == "xxHSx"  #292 (line in Coconut source)
    assert Tx.foldr(lambda c, acc: acc + c, "", "abc") == "cba"  #293 (line in Coconut source)
    assert Tx.foldl(lambda acc, c: acc + c, "", "abc") == "abc"  #294 (line in Coconut source)
    assert Tx.scanl(max, "b", "acd") == "bbcd"  #295 (line in Coconut source)
    assert Tx.scanr(max, "b", "acd") == "dddb"  #296 (line in Coconut source)
    assert Tx.mapAccumL(lambda n, c: (n + 1, c.upper()), 0, "ab") == (2, "AB")  #297 (line in Coconut source)
    assert Tx.replicate(3, "ab") == "ababab"  #298 (line in Coconut source)
    assert Tx.unfoldr(lambda n: Just((str(n), n + 1)) if n < 5 else nothing, 0) == "01234"  #299 (line in Coconut source)
    assert Tx.unfoldrN(3, lambda n: Just((str(n), n + 1)), 0) == "012"  #300 (line in Coconut source)
    assert Tx.zipWith(max, "ab", "ba") == "bb"  #301 (line in Coconut source)
    assert Tx.count("aa", "aaaa") == 2  #302 (line in Coconut source)
    errs = [  #303 (line in Coconut source)
        raised(partial)  #304 (line in Coconut source)
        for partial in (  #305 (line in Coconut source)
            lambda: Tx.head(""), lambda: Tx.index("a", 3), lambda: Tx.splitOn("", "a"))]  #306 (line in Coconut source)
    assert all(("Data.Text" in str(err) for err in errs)), errs  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_basics)  #271 (line in Coconut source)


def test_text_substrings() -> None:  #312 (line in Coconut source)
    assert Tx.takeEnd(3, "foobar") == "bar"  #313 (line in Coconut source)
    assert Tx.dropEnd(3, "foobar") == "foo"  #314 (line in Coconut source)
    assert Tx.takeWhileEnd((_coconut_complex_partial(_coconut.operator.eq, {1: "o"}, 2, ())), "foo") == "oo"  #315 (line in Coconut source)
    assert Tx.dropAround((_coconut_complex_partial(_coconut.operator.eq, {1: "."}, 2, ())), "..a.b..") == "a.b"  #316 (line in Coconut source)
    assert Tx.breakOn("::", "a::b::c") == ("a", "::b::c")  #317 (line in Coconut source)
    assert Tx.breakOnEnd("::", "a::b::c") == ("a::b::", "c")  #318 (line in Coconut source)
    assert Tx.breakOnAll("/", "a/b/c/") == [  #319 (line in Coconut source)
        ("a", "/b/c/"), ("a/b", "/c/"), ("a/b/c", "/")]  #320 (line in Coconut source)
    assert Tx.break_(str.isdigit, "ab12") == ("ab", "12")  #322 (line in Coconut source)
    assert Tx.group("Mississippi") == ["M", "i", "ss", "i", "ss", "i", "pp", "i"]  #323 (line in Coconut source)
    assert Tx.splitOn("aaa", "aaaXaaaXaaaXaaa") == ["", "X", "X", "X", ""]  #324 (line in Coconut source)
    assert Tx.split((_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ())), "aabbaca") == ["", "", "bb", "c", ""]  #325 (line in Coconut source)
    assert Tx.split((_coconut_complex_partial(_coconut.operator.eq, {1: "a"}, 2, ())), "") == ["",]  #326 (line in Coconut source)
    assert Tx.chunksOf(4, "haskell.org") == ["hask", "ell.", "org"]  #327 (line in Coconut source)
    assert Tx.lines("a\n\nb\n") == ["a", "", "b"]  #328 (line in Coconut source)
    assert Tx.words(" a  b\tc\n") == ["a", "b", "c"]  #329 (line in Coconut source)
    assert Tx.stripSuffix("bar", "foobar") == Just("foo")  #330 (line in Coconut source)
    assert Tx.commonPrefixes("foobar", "fooquux") == Just(("foo", "bar", "quux"))  #331 (line in Coconut source)
    assert Tx.commonPrefixes("veeble", "fetzer") == nothing  #332 (line in Coconut source)
    assert Tx.find(str.isdigit, "ab1") == Just("1")  #333 (line in Coconut source)
    assert Tx.findIndex(str.isdigit, "ab") == nothing  #334 (line in Coconut source)
    assert Tx.partition(str.isalpha, "a1b2") == ("ab", "12")  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_substrings)  #312 (line in Coconut source)


def test_text_read_encoding() -> None:  #338 (line in Coconut source)
    assert TR.decimal("42 apples") == Right((42, " apples"))  #339 (line in Coconut source)
    assert TR.decimal("x") == Left("input does not start with a digit")  #340 (line in Coconut source)
    assert TR.hexadecimal("fFz") == Right((255, "z"))  #341 (line in Coconut source)
    assert TR.rational("3.25e2x") == Right((325.0, "x"))  #342 (line in Coconut source)
    assert TR.signed(TR.decimal)("-12") == Right((-12, ""))  #343 (line in Coconut source)
    assert TR.signed(TR.double)("+1.5") == Right((1.5, ""))  #344 (line in Coconut source)
    assert TE.decodeUtf8(TE.encodeUtf8("é")) == "é"  #345 (line in Coconut source)
    assert (isinstance)(TE.decodeUtf8_(b"\xff"), Left)  #346 (line in Coconut source)
    assert TE.decodeUtf8_(b"ok") == Right("ok")  #347 (line in Coconut source)
    assert TE.decodeUtf8Lenient(b"a\xff") == "a\ufffd"  #348 (line in Coconut source)
    assert TE.decodeUtf16LE(TE.encodeUtf16LE("hi")) == "hi"  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_read_encoding)  #338 (line in Coconut source)


def test_interrupted_waits():  #352 (line in Coconut source)
    # as in Haskell, a thread that's waiting for a process can be interrupted
    start = time.monotonic()  #354 (line in Coconut source)
    assert unIO(timeout(100000, P.callProcess("sleep", ["30",]))) == nothing  #355 (line in Coconut source)
    ph = unIO(P.spawnProcess("sleep", ["30",]))  #356 (line in Coconut source)
    assert unIO(timeout(100000, P.waitForProcess(ph))) == nothing  #357 (line in Coconut source)
    # (it's still running, unlike callProcess's)
    assert unIO(P.getProcessExitCode(ph)) == nothing  #359 (line in Coconut source)
    unIO(P.terminateProcess(ph))  #360 (line in Coconut source)
    assert (  #361 (line in Coconut source)
        (isinstance)(unIO(P.waitForProcess(ph)), ExitFailure)  #362 (line in Coconut source)
        and time.monotonic() - start < 20)  #363 (line in Coconut source)
