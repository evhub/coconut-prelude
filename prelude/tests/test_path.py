#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x204efa25

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_path.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests of Path, which are mostly the path package's own.
"""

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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from itertools import product  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import asTypeOf  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #11 (line in Coconut source)
from prelude.Data.Aeson import encode  #11 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #12 (line in Coconut source)
from prelude.Path import Abs  #13 (line in Coconut source)
from prelude.Path import Dir  #13 (line in Coconut source)
from prelude.Path import File  #13 (line in Coconut source)
from prelude.Path import InvalidExtension  #13 (line in Coconut source)
from prelude.Path import InvalidRelFile  #13 (line in Coconut source)
from prelude.Path import NotAProperPrefix  #13 (line in Coconut source)
from prelude.Path import Path  #13 (line in Coconut source)
from prelude.Path import Rel  #13 (line in Coconut source)
from prelude.Path import SomeAbs  #13 (line in Coconut source)
from prelude.Path import SomeRel  #13 (line in Coconut source)
from prelude.Path import absdir  #13 (line in Coconut source)
from prelude.Path import absfile  #13 (line in Coconut source)
from prelude.Path import addExtension  #13 (line in Coconut source)
from prelude.Path import dirname  #13 (line in Coconut source)
from prelude.Path import fileExtension  #13 (line in Coconut source)
from prelude.Path import filename  #13 (line in Coconut source)
from prelude.Path import isDrive  #13 (line in Coconut source)
from prelude.Path import isProperPrefixOf  #13 (line in Coconut source)
from prelude.Path import mapSomeBase  #13 (line in Coconut source)
from prelude.Path import parent  #13 (line in Coconut source)
from prelude.Path import parseAbsDir  #13 (line in Coconut source)
from prelude.Path import parseAbsFile  #13 (line in Coconut source)
from prelude.Path import parseRelDir  #13 (line in Coconut source)
from prelude.Path import parseRelFile  #13 (line in Coconut source)
from prelude.Path import parseSomeDir  #13 (line in Coconut source)
from prelude.Path import parseSomeFile  #13 (line in Coconut source)
from prelude.Path import reldir  #13 (line in Coconut source)
from prelude.Path import relfile  #13 (line in Coconut source)
from prelude.Path import replaceExtension  #13 (line in Coconut source)
from prelude.Path import replaceProperPrefix  #13 (line in Coconut source)
from prelude.Path import splitDrive  #13 (line in Coconut source)
from prelude.Path import splitExtension  #13 (line in Coconut source)
from prelude.Path import stripProperPrefix  #13 (line in Coconut source)
from prelude.Path import toFilePath  #13 (line in Coconut source)
from prelude.Path import _coconut_op_U3c_U2f_U3e  #45 (line in Coconut source)
from prelude.tests.helpers import raised  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def _maybe(m):  #49 (line in Coconut source)
    return _coconut_tail_call_of((asTypeOf))(m, nothing)  #49 (line in Coconut source)



@pytest.mark.parametrize("parse, path, expected", [  #52 (line in Coconut source)
    (parseRelDir, "~/", "~/"),  #53 (line in Coconut source)
    (parseRelDir, "~/foo", "~/foo/"),  #54 (line in Coconut source)
    (parseRelDir, "~/foo/bar", "~/foo/bar/"),  #55 (line in Coconut source)
    (parseRelDir, "a..", "a../"),  #56 (line in Coconut source)
    (parseRelDir, "..a", "..a/"),  #57 (line in Coconut source)
    (parseRelDir, "../", None),  #58 (line in Coconut source)
    (parseRelDir, "..", None),  #59 (line in Coconut source)
    (parseRelDir, "/..", None),  #60 (line in Coconut source)
    (parseRelDir, "/foo/../bar/", None),  #61 (line in Coconut source)
    (parseRelDir, "/foo/bar/..", None),  #62 (line in Coconut source)
    (parseAbsDir, "", None),  #63 (line in Coconut source)
    (parseAbsDir, "./", None),  #64 (line in Coconut source)
    (parseAbsDir, "foo.txt", None),  #65 (line in Coconut source)
    (parseAbsDir, "/", "/"),  #66 (line in Coconut source)
    (parseAbsDir, "//", "/"),  #67 (line in Coconut source)
    (parseAbsDir, "///foo//bar//mu/", "/foo/bar/mu/"),  #68 (line in Coconut source)
    (parseAbsDir, "///foo//bar////mu", "/foo/bar/mu/"),  #69 (line in Coconut source)
    (parseAbsDir, "///foo//bar/.//mu", "/foo/bar/mu/"),  #70 (line in Coconut source)
    (parseRelDir, "", None),  #71 (line in Coconut source)
    (parseRelDir, "/", None),  #72 (line in Coconut source)
    (parseRelDir, "//", None),  #73 (line in Coconut source)
    (parseRelDir, "./", ""),  #74 (line in Coconut source)
    (parseRelDir, "././", ""),  #75 (line in Coconut source)
    (parseRelDir, "///foo//bar//mu/", None),  #76 (line in Coconut source)
    (parseRelDir, "...", ".../"),  #77 (line in Coconut source)
    (parseRelDir, "foo.bak", "foo.bak/"),  #78 (line in Coconut source)
    (parseRelDir, "./foo", "foo/"),  #79 (line in Coconut source)
    (parseRelDir, "././foo", "foo/"),  #80 (line in Coconut source)
    (parseRelDir, "./foo/./bar", "foo/bar/"),  #81 (line in Coconut source)
    (parseRelDir, "foo//bar//mu//", "foo/bar/mu/"),  #82 (line in Coconut source)
    (parseRelDir, "foo//bar////mu", "foo/bar/mu/"),  #83 (line in Coconut source)
    (parseRelDir, "foo//bar/.//mu", "foo/bar/mu/"),  #84 (line in Coconut source)
    (parseAbsFile, "", None),  #85 (line in Coconut source)
    (parseAbsFile, "./", None),  #86 (line in Coconut source)
    (parseAbsFile, "/.", None),  #87 (line in Coconut source)
    (parseAbsFile, "/foo/bar/.", None),  #88 (line in Coconut source)
    (parseAbsFile, "~/", None),  #89 (line in Coconut source)
    (parseAbsFile, "./foo.txt", None),  #90 (line in Coconut source)
    (parseAbsFile, "/", None),  #91 (line in Coconut source)
    (parseAbsFile, "//", None),  #92 (line in Coconut source)
    (parseAbsFile, "///foo//bar//mu/", None),  #93 (line in Coconut source)
    (parseAbsFile, "/...", "/..."),  #94 (line in Coconut source)
    (parseAbsFile, "/foo.txt", "/foo.txt"),  #95 (line in Coconut source)
    (parseAbsFile, "///foo//bar////mu.txt", "/foo/bar/mu.txt"),  #96 (line in Coconut source)
    (parseAbsFile, "///foo//bar/.//mu.txt", "/foo/bar/mu.txt"),  #97 (line in Coconut source)
    (parseRelFile, "", None),  #98 (line in Coconut source)
    (parseRelFile, "/", None),  #99 (line in Coconut source)
    (parseRelFile, "//", None),  #100 (line in Coconut source)
    (parseRelFile, "~/", None),  #101 (line in Coconut source)
    (parseRelFile, "./", None),  #102 (line in Coconut source)
    (parseRelFile, "a/.", None),  #103 (line in Coconut source)
    (parseRelFile, "a/../b", None),  #104 (line in Coconut source)
    (parseRelFile, "a/..", None),  #105 (line in Coconut source)
    (parseRelFile, "../foo.txt", None),  #106 (line in Coconut source)
    (parseRelFile, "///foo//bar////mu", None),  #107 (line in Coconut source)
    (parseRelFile, "a..", "a.."),  #108 (line in Coconut source)
    (parseRelFile, "...", "..."),  #109 (line in Coconut source)
    (parseRelFile, "foo.txt", "foo.txt"),  #110 (line in Coconut source)
    (parseRelFile, "./foo.txt", "foo.txt"),  #111 (line in Coconut source)
    (parseRelFile, "././foo.txt", "foo.txt"),  #112 (line in Coconut source)
    (parseRelFile, "./foo/./bar.txt", "foo/bar.txt"),  #113 (line in Coconut source)
    (parseRelFile, "foo//bar//mu.txt", "foo/bar/mu.txt"),  #114 (line in Coconut source)
    (parseRelFile, "foo//bar////mu.txt", "foo/bar/mu.txt"),  #115 (line in Coconut source)
    (parseRelFile, "foo//bar/.//mu.txt", "foo/bar/mu.txt")])  #116 (line in Coconut source)
def test_parse(parse, path, expected):  #118 (line in Coconut source)
    assert _maybe(parse(path)) == (nothing if expected is None else Just(Path(expected)))  #119 (line in Coconut source)



_here = reldir(".")  #122 (line in Coconut source)
_drive = absdir("/")  #123 (line in Coconut source)
_dir = reldir("directory")  #124 (line in Coconut source)
_file = relfile("file")  #125 (line in Coconut source)
_abs = (_coconut_op_U3c_U2f_U3e)(_drive, _dir)  #126 (line in Coconut source)


def test_append():  #129 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)(_dir, _dir) == Path("directory/directory/")  #130 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)(_here, _here) == _here  #131 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)(_here, _dir) == _dir == (_coconut_op_U3c_U2f_U3e)(_dir, _here)  #132 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)(_dir, _file) == Path("directory/file")  #133 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)(_abs, _dir) == Path("/directory/directory/")  #134 (line in Coconut source)
    assert (_coconut_op_U3c_U2f_U3e)(_abs, _file) == Path("/directory/file")  #135 (line in Coconut source)



def test_parts():  #138 (line in Coconut source)
    assert dirname((_coconut_op_U3c_U2f_U3e)(_dir, _dir)) == dirname(_dir) == dirname((_coconut_op_U3c_U2f_U3e)(_abs, _dir)) == _dir  #139 (line in Coconut source)
    assert dirname(_here) == _here  #140 (line in Coconut source)
    assert _maybe(parseAbsDir(toFilePath(dirname(_drive)))) == nothing  #141 (line in Coconut source)
    assert filename((_coconut_op_U3c_U2f_U3e)(_dir, _file)) == filename((_coconut_op_U3c_U2f_U3e)(_abs, _file)) == _file  #142 (line in Coconut source)
    assert parent(_dir) == parent(_here) == _here  #143 (line in Coconut source)
    assert parent((_coconut_op_U3c_U2f_U3e)(_abs, _dir)) == _abs and parent(_abs) == parent(_drive) == _drive  #144 (line in Coconut source)
    assert splitDrive(_abs) == (_drive, Just(_dir))  #145 (line in Coconut source)
    assert splitDrive((_coconut_op_U3c_U2f_U3e)(_drive, _file)) == (_drive, Just(_file))  #146 (line in Coconut source)
    assert splitDrive(_drive) == (_drive, nothing)  #147 (line in Coconut source)
    assert isDrive(_drive) and not isDrive(_abs)  #148 (line in Coconut source)



def test_prefixes():  #151 (line in Coconut source)
    assert (isProperPrefixOf)(_dir, ((_coconut_op_U3c_U2f_U3e)(_dir, _dir))) and not (isProperPrefixOf)(_dir, _dir)  #152 (line in Coconut source)
    assert (  #153 (line in Coconut source)
        (isProperPrefixOf)(_abs, ((_coconut_op_U3c_U2f_U3e)(_abs, _dir))) and not (isProperPrefixOf)(_drive, _drive))  #154 (line in Coconut source)
    assert _maybe(stripProperPrefix(_dir, (_coconut_op_U3c_U2f_U3e)(_dir, _dir))) == Just(_dir)  #156 (line in Coconut source)
    assert _maybe(stripProperPrefix(_abs, (_coconut_op_U3c_U2f_U3e)(_abs, _dir))) == Just(_dir)  #157 (line in Coconut source)
    assert _maybe(stripProperPrefix(_abs, _abs)) == nothing  #158 (line in Coconut source)
    assert (asTypeOf)(stripProperPrefix(_abs, _abs), Right(1)) == Left(  #159 (line in Coconut source)
        NotAProperPrefix("/directory/", "/directory/"))  #160 (line in Coconut source)
    assert _maybe(replaceProperPrefix(_dir, _abs, (_coconut_op_U3c_U2f_U3e)(_dir, _file))) == Just((_coconut_op_U3c_U2f_U3e)(  #162 (line in Coconut source)
        _abs, _file))  #163 (line in Coconut source)



def test_shown():  #167 (line in Coconut source)
    assert toFilePath(_here) == "./"  #168 (line in Coconut source)
    assert repr(_dir) == "<Path 'directory/'>"  #169 (line in Coconut source)
    assert open((_coconut_op_U3c_U2f_U3e)(_drive, relfile("dev/null"))).read() == ""  #170 (line in Coconut source)



_filenames = [  #173 (line in Coconut source)
    "name", "name.", "name..", ".name", "..name", "name.name", "name..name", "..."]  #174 (line in Coconut source)
_directories = ["", *(d + "/" for d in [*_filenames, "."])]  #176 (line in Coconut source)


@pytest.mark.parametrize("parse, drive", [(parseRelFile, ""), (parseAbsFile, "/")])  #179 (line in Coconut source)
@pytest.mark.parametrize("extension", [".foo", ".foo.", ".foo.."])  #180 (line in Coconut source)
@pytest.mark.parametrize("directory, name", list(product(_directories, _filenames)))  #181 (line in Coconut source)
def test_extensions(parse, drive, extension, directory, name):  #182 (line in Coconut source)
    path = fromJust(_maybe(parse(drive + directory + name)))  #183 (line in Coconut source)
    extended = fromJust(_maybe(parse(drive + directory + name + extension)))  #184 (line in Coconut source)
    assert _maybe(addExtension(extension, path)) == Just(extended)  #185 (line in Coconut source)
    assert _maybe(fileExtension(extended)) == Just(extension)  #186 (line in Coconut source)
    assert _maybe(replaceExtension(extension, extended)) == Just(extended)  #187 (line in Coconut source)
    assert _maybe(splitExtension(extended)) == Just((path, extension))  #188 (line in Coconut source)



@pytest.mark.parametrize("extension", [  #191 (line in Coconut source)
    "",  #192 (line in Coconut source)
    ".",  #193 (line in Coconut source)
    "x",  #194 (line in Coconut source)
    "..",  #195 (line in Coconut source)
    "...",  #196 (line in Coconut source)
    "xy",  #197 (line in Coconut source)
    "foo",  #198 (line in Coconut source)
    "foo.",  #199 (line in Coconut source)
    "foo..",  #200 (line in Coconut source)
    "..foo",  #201 (line in Coconut source)
    "...foo",  #202 (line in Coconut source)
    ".foo.bar",  #203 (line in Coconut source)
    ".foo/bar"])  #204 (line in Coconut source)
def test_invalid_extensions(extension):  #206 (line in Coconut source)
    assert (asTypeOf)(addExtension(extension, relfile("name")), Right(1)) == Left(  #207 (line in Coconut source)
        InvalidExtension(extension))  #208 (line in Coconut source)



def test_aeson():  #212 (line in Coconut source)
    assert eitherDecode(T.List[Path[Abs, Dir]], b'["/foo/bar"]') == Right(  #213 (line in Coconut source)
        [Path("/foo/bar/"),])  #214 (line in Coconut source)
    assert "InvalidRelDir" in eitherDecode(T.List[Path[Rel, Dir]], b'["/foo/bar"]').x  #216 (line in Coconut source)
    assert encode([absfile("/foo/bar/mu.txt"),]) == b'["/foo/bar/mu.txt"]'  #217 (line in Coconut source)
    assert encode({relfile("a.txt"): 1}) == b'{"a.txt":1}'  #218 (line in Coconut source)
    assert eitherDecode(T.Dict[Path[Rel, File], int], b'{"a.txt": 1}') == Right(  #219 (line in Coconut source)
        {relfile("a.txt"): 1})  #220 (line in Coconut source)



def test_literals():  #224 (line in Coconut source)
    assert absdir("/home") == Path("/home/") and relfile("chris/foo.txt") == Path(  #225 (line in Coconut source)
        "chris/foo.txt")  #226 (line in Coconut source)
    err = raised(_coconut_implicit_lambda(lambda _=None: relfile("/etc/hosts")))  #228 (line in Coconut source)
    assert (  #229 (line in Coconut source)
        err == InvalidRelFile("/etc/hosts") and str(err) == 'InvalidRelFile "/etc/hosts"')  #230 (line in Coconut source)



def test_some_base():  #234 (line in Coconut source)
    assert _maybe(parseSomeDir("/a")) == Just(SomeAbs(absdir("/a")))  #235 (line in Coconut source)
    assert _maybe(parseSomeFile("a/b")) == Just(SomeRel(relfile("a/b")))  #236 (line in Coconut source)
    assert _maybe(parseSomeFile("a/")) == nothing  #237 (line in Coconut source)
    assert mapSomeBase(parent, SomeRel(relfile("a/b"))) == SomeRel(reldir("a"))  #238 (line in Coconut source)
