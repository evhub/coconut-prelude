#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x812b42d1

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_tar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Codec.Archive.Tar (the tar package), with Python's tarfile."""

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



import io  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
import tarfile  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

import prelude.Codec.Archive.Tar as Tar  #10 (line in Coconut source)
from prelude import Just  #11 (line in Coconut source)
from prelude import Left  #11 (line in Coconut source)
from prelude import Right  #11 (line in Coconut source)
from prelude import either  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #12 (line in Coconut source)
from prelude import _coconut_op_U3c_U7c_U3e  #12 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import AbsoluteFileName  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import NonPortableEntryNameChar  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import NonPortableFileName  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import NonPortableFileType  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import NonPortableFormat  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import InvalidFileName  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import TarBombError  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import UnsafeLinkTarget  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import checkEntryPortability  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import checkEntrySecurity  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import checkEntryTarbomb  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import checkPortability  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import checkSecurity  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import checkTarbomb  #14 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import BlockDevice  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import CharacterDevice  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import Entry  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import GenEntry  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import GnuFormat  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import HardLink  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import LinkTarget  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import NamedPipe  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import NormalFile  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import OtherEntryType  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import Ownership  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import SymbolicLink  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import TarPath  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import V7Format  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import directoryEntry  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import entryPath  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import fileEntry  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import fromTarPath  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import fromTarPathToWindowsPath  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import getDirectoryContentsRecursive  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import packFileEntry  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import symlinkEntry  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import toLinkTarget  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Entry import toTarPath  #30 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import TarDir  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import TarFileEntry  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import addNextEntry  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import build  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import deserialise  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import empty  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import finalise  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import hReadEntry  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import hSeekEndEntryOffset  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import lookup  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import serialise  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import skipNextEntry  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import toList  #56 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import unfinalise  #56 (line in Coconut source)
from prelude.Codec.Compression.GZip import compress  #72 (line in Coconut source)
from prelude.Codec.Compression.GZip import decompress  #72 (line in Coconut source)
from prelude.Data.Either import isRight  #73 (line in Coconut source)
from prelude.System.IO import ReadMode  #74 (line in Coconut source)
from prelude.System.IO import withBinaryFile  #74 (line in Coconut source)
from prelude.tests.helpers import native  #75 (line in Coconut source)
from prelude.tests.helpers import posix  #75 (line in Coconut source)
from prelude.tests.helpers import raised  #75 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def named(path: str) -> TarPath:  #78 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def _coconut_lambda_0(e: str):  #79 (line in Coconut source)
        return _coconut_tail_call_of(TarPath)(b"")  #79 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"str": lambda: str})  #79 (line in Coconut source)



    return _coconut_tail_call_of(either)((_coconut_lambda_0), ident, toTarPath(path.endswith("/"), path))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(named)  #78 (line in Coconut source)


@_coconut_tco  #82 (line in Coconut source)
def link(path: str) -> LinkTarget:  #82 (line in Coconut source)
    return _coconut_tail_call_of(LinkTarget)(path.encode())  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #82 (line in Coconut source)


EVERYTHING: T.List[Entry] = [  #85 (line in Coconut source)
    directoryEntry(named("dir/")),  #86 (line in Coconut source)
    fileEntry(named("dir/a.txt"), b"hello"),  #87 (line in Coconut source)
    fileEntry(named("dir/empty"), b"")._replace(  #88 (line in Coconut source)
        entryPermissions=0o755, entryTime=1234567890),  #89 (line in Coconut source)
    fileEntry(named("dir/block"), b"x" * 512)._replace(  #91 (line in Coconut source)
        entryOwnership=Ownership("me", "us", 1000, 100)),  #92 (line in Coconut source)
    symlinkEntry(named("dir/link"), link("a.txt")),  #94 (line in Coconut source)
    GenEntry(named("dir/hard"), HardLink(link("dir/a.txt"))),  #95 (line in Coconut source)
    GenEntry(named("null"), CharacterDevice(1, 3)),  #96 (line in Coconut source)
    GenEntry(named("disk"), BlockDevice(8, 1)),  #97 (line in Coconut source)
    GenEntry(named("pipe"), NamedPipe()),  #98 (line in Coconut source)
    fileEntry(named("/".join(["long" * 10,] * 5)), b"in two parts")]  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


def of_tarfile(info: tarfile.TarInfo) -> T.Any:  #103 (line in Coconut source)
    return (info.name,  #104 (line in Coconut source)
        info.type,  #105 (line in Coconut source)
        info.size,  #106 (line in Coconut source)
        info.mode,  #107 (line in Coconut source)
        info.mtime,  #108 (line in Coconut source)
        info.linkname,  #109 (line in Coconut source)
        info.uname,  #110 (line in Coconut source)
        info.uid)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_tarfile)  #103 (line in Coconut source)


def test_write_is_read() -> None:  #115 (line in Coconut source)
    assert list(Tar.read(Tar.write(EVERYTHING))) == EVERYTHING  #116 (line in Coconut source)
    gnu = [entry._replace(entryFormat=GnuFormat()) for entry in EVERYTHING]  #117 (line in Coconut source)
    assert list(Tar.read(Tar.write(gnu))) == gnu  #118 (line in Coconut source)
    old = [entry._replace(entryFormat=V7Format()) for entry in EVERYTHING[1:3]]  #119 (line in Coconut source)
    assert list(Tar.read(Tar.write(old))) == old  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_write_is_read)  #115 (line in Coconut source)


def test_tarfile_reads_it() -> None:  #123 (line in Coconut source)
    with tarfile.open(fileobj=io.BytesIO(Tar.write(EVERYTHING))) as tar:  #124 (line in Coconut source)
        infos = tar.getmembers()  #125 (line in Coconut source)
        assert [info.name for info in infos] == [  #126 (line in Coconut source)
            "dir",  #127 (line in Coconut source)
            "dir/a.txt",  #128 (line in Coconut source)
            "dir/empty",  #129 (line in Coconut source)
            "dir/block",  #130 (line in Coconut source)
            "dir/link",  #131 (line in Coconut source)
            "dir/hard",  #132 (line in Coconut source)
            "null",  #133 (line in Coconut source)
            "disk",  #134 (line in Coconut source)
            "pipe",  #135 (line in Coconut source)
            "/".join(["long" * 10,] * 5)]  #136 (line in Coconut source)
        assert T.cast(T.Any, tar.extractfile("dir/a.txt")).read() == b"hello"  #138 (line in Coconut source)
        assert of_tarfile(infos[3]) == (  #139 (line in Coconut source)
            "dir/block", tarfile.REGTYPE, 512, 0o644, 0, "", "me", 1000)  #140 (line in Coconut source)
        assert of_tarfile(infos[2]) == (  #142 (line in Coconut source)
            "dir/empty", tarfile.REGTYPE, 0, 0o755, 1234567890, "", "", 0)  #143 (line in Coconut source)
        assert (infos[4].linkname, infos[4].issym(), infos[5].linkname, infos[5].islnk()) == (  #145 (line in Coconut source)
            "a.txt", True, "dir/a.txt", True)  #146 (line in Coconut source)
        assert (  #148 (line in Coconut source)
            (infos[6].devmajor, infos[6].devminor, infos[6].ischr(), infos[8].isfifo())  #149 (line in Coconut source)
            == (1, 3, True, True))  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tarfile_reads_it)  #123 (line in Coconut source)


@pytest.mark.parametrize(  #154 (line in Coconut source)
    "fmt", [tarfile.USTAR_FORMAT, tarfile.GNU_FORMAT, tarfile.PAX_FORMAT])  #155 (line in Coconut source)
@_coconut_lazy_annotated  #157 (line in Coconut source)
def test_reads_tarfiles(fmt: int) -> None:  #157 (line in Coconut source)
    long = "d/" * 60 + "x" * (90 if fmt == tarfile.USTAR_FORMAT else 150)  #158 (line in Coconut source)
    out = io.BytesIO()  #159 (line in Coconut source)

    def info(name: str, **fields: T.Any) -> tarfile.TarInfo:  #161 (line in Coconut source)
        made = tarfile.TarInfo(name)  #162 (line in Coconut source)
        consume(starmap(_coconut_partial(setattr, made), fields.items()))  #163 (line in Coconut source)
        return made  #164 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(info, None, lambda: {"str": lambda: str, "T": lambda: T, "tarfile": lambda: tarfile})  #161 (line in Coconut source)


    with tarfile.open(fileobj=out, mode="w", format=fmt) as tar:  #166 (line in Coconut source)
        tar.addfile(info("a", size=3, mtime=99, uid=5), io.BytesIO(b"abc"))  #167 (line in Coconut source)
        tar.addfile(info(long, size=700), io.BytesIO(b"z" * 700))  #168 (line in Coconut source)
        tar.addfile(info("link", type=tarfile.SYMTYPE, linkname="a"))  #169 (line in Coconut source)
    entries = list(Tar.decodeLongNames(Tar.read(out.getvalue())))  #170 (line in Coconut source)
    assert [(e.entryTarPath, e.entryContent) for e in entries] == [  #171 (line in Coconut source)
        ("a", NormalFile(b"abc", 3)),  #172 (line in Coconut source)
        (long, NormalFile(b"z" * 700, 700)),  #173 (line in Coconut source)
        ("link", SymbolicLink("a"))]  #174 (line in Coconut source)
    assert (entries[0].entryTime, entries[0].entryOwnership.ownerId) == (99, 5)  #176 (line in Coconut source)



def test_large_numbers() -> None:  #179 (line in Coconut source)
    entry = fileEntry(named("big"), b"")._replace(  #180 (line in Coconut source)
        entryTime=-5,  #181 (line in Coconut source)
        entryOwnership=Ownership("", "", 3000000, 2**40),  #182 (line in Coconut source)
        entryFormat=GnuFormat())  #183 (line in Coconut source)
    assert list(Tar.read(Tar.write([entry,]))) == [entry,]  #185 (line in Coconut source)
    with tarfile.open(fileobj=io.BytesIO(Tar.write([entry,]))) as tar:  #186 (line in Coconut source)
        info = tar.getmembers()[0]  #187 (line in Coconut source)
        assert (info.mtime, info.uid, info.gid) == (-5, 3000000, 2**40)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_large_numbers)  #179 (line in Coconut source)


def test_errors() -> None:  #191 (line in Coconut source)
    archive = Tar.write([fileEntry(named("a"), b"hello"),])  #192 (line in Coconut source)

    @_coconut_tco  #194 (line in Coconut source)
    def problem(contents: bytes) -> T.Any:  #194 (line in Coconut source)
        return _coconut_tail_call_of(Tar.foldEntries)(lambda _, rest: rest, None, ident, Tar.read(contents))  #195 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"bytes": lambda: bytes, "T": lambda: T})  #194 (line in Coconut source)


    assert problem(archive) is None and problem(archive + bytes(5000)) is None  #197 (line in Coconut source)
    assert problem(b"") == Tar.TruncatedArchive() == problem(archive[:1024])  #198 (line in Coconut source)
    assert problem(archive[:1600]) == Tar.ShortTrailer()  #199 (line in Coconut source)
    assert problem(archive[:1536] + b"x" + bytes(600)) == Tar.BadTrailer()  #200 (line in Coconut source)
    assert problem(archive + b"more") == Tar.TrailingJunk()  #201 (line in Coconut source)
    assert problem(b"X" + archive[1:]) == Tar.ChecksumIncorrect()  #202 (line in Coconut source)
    assert problem(b"not a tar" * 100) == Tar.NotTarFormat()  #203 (line in Coconut source)
    assert raised(lambda: [*Tar.read(archive + b"more"),]) == Tar.TrailingJunk()  #204 (line in Coconut source)
    assert str(Tar.TrailingJunk()) == "tar file has trailing junk"  #205 (line in Coconut source)
    # it only finds the error when it gets there
    _coconut_case_match_to_0 = Tar.read(archive + b"more")  #207 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #208 (line in Coconut source)
    if TYPE_CHECKING:  #208 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut.unmatched  #208 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #208 (line in Coconut source)
        entry = _coconut.unmatched  #208 (line in Coconut source)
        rest = _coconut.unmatched  #208 (line in Coconut source)
    if _coconut_isinstance(_coconut_case_match_to_0, Tar.Next):  #208 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Tar.Next, 'Tar.Next', 2)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #208 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_0[0]  #208 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #208 (line in Coconut source)
            _coconut_case_match_check_0 = True  #208 (line in Coconut source)
    if _coconut_case_match_check_0:  #208 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #208 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #208 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #208 (line in Coconut source)
        assert (entryPath(entry), rest()) == ("a", Tar.Fail(Tar.TrailingJunk()))  #209 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #210 (line in Coconut source)
        assert False  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #191 (line in Coconut source)


def test_sequences() -> None:  #214 (line in Coconut source)
    entries: Tar.GenEntries[int, str] = Tar.unfoldEntries(  #215 (line in Coconut source)
        lambda n: Right(Just((n, n + 1))) if n < 3 else Left("three"), 0)  #216 (line in Coconut source)
    assert str(raised(lambda: list(entries))) == "three"  #218 (line in Coconut source)
    assert Tar.foldEntries(lambda x, rest: [x,] + rest, [], lambda error: [error,], entries) == [  #219 (line in Coconut source)
        0, 1, 2, "three"]  #220 (line in Coconut source)
    assert Tar.foldlEntries((_coconut.operator.add), 10, entries) == Left(("three", 13))  #222 (line in Coconut source)
    good = Tar.unfoldEntries(lambda n: Right(Just((n, n + 1)) if n < 3 else nothing), 0)  #223 (line in Coconut source)
    assert Tar.foldlEntries((_coconut.operator.add), 10, good) == Right(13) and list(good) == [0, 1, 2]  #224 (line in Coconut source)
    assert list((_coconut_op_U3c_U3e)(good, good)) == [0, 1, 2, 0, 1, 2]  #225 (line in Coconut source)
    assert list(Tar.mapEntriesNoFail((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), good)) == [0, 2, 4]  #226 (line in Coconut source)
    failing = Tar.mapEntries(lambda n: Left(n) if n == 1 else Right(str(n)), good)  #227 (line in Coconut source)
    assert Tar.foldlEntries(lambda xs, x: [*xs, x], T.cast(T.Any, []), failing) == Left(  #228 (line in Coconut source)
        (Right(1), ["0",]))  #229 (line in Coconut source)
    many = Tar.unfoldEntries(lambda n: Right(Just((n, n + 1)) if n < 50000 else nothing), 0)  #231 (line in Coconut source)
    assert (  #232 (line in Coconut source)
        Tar.foldEntries(lambda _, n: n + 1, 0, const(0), many)  #233 (line in Coconut source)
        == 50000  #234 (line in Coconut source)
        == sum((1 for _ in many)))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequences)  #214 (line in Coconut source)


def test_paths() -> None:  #239 (line in Coconut source)
    assert (  #240 (line in Coconut source)
        toTarPath(True, "dir") == Right(TarPath(b"dir/"))  #241 (line in Coconut source)
        and toTarPath(False, "") == Left("File name empty"))  #242 (line in Coconut source)
    long = "/".join(["x" * 40,] * 4)  #244 (line in Coconut source)
    split = named(long)  #245 (line in Coconut source)
    assert (split.name, split.prefix) == (b"/".join([b"x" * 40,] * 2),) * 2  #246 (line in Coconut source)
    assert (  #247 (line in Coconut source)
        fromTarPath(split) == native(long)  #248 (line in Coconut source)
        and fromTarPathToWindowsPath(split) == long.replace("/", "\\"))  #249 (line in Coconut source)
    assert toTarPath(False, "y" * 101) == Left("File name too long: " + "y" * 101)  #251 (line in Coconut source)
    assert (  #252 (line in Coconut source)
        toLinkTarget("a/b") == Just(link("a/b"))  #253 (line in Coconut source)
        and toLinkTarget("/a") == nothing == toLinkTarget("y" * 101))  #254 (line in Coconut source)
    # it's bytes that there's only room for so many of
    assert not isRight(toTarPath(False, "é" * 60)) and isRight(  #257 (line in Coconut source)
        toTarPath(False, "é" * 50))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths)  #239 (line in Coconut source)


def test_long_names() -> None:  #262 (line in Coconut source)
    entry: GenEntry[bytes, str, str] = symlinkEntry("p" * 200, "l" * 150)  #263 (line in Coconut source)
    encoded = Tar.encodeLongNames(entry)  #264 (line in Coconut source)
    assert [e.entryContent for e in encoded][:2] == [  #265 (line in Coconut source)
        OtherEntryType("K", b"l" * 150, 150), OtherEntryType("L", b"p" * 200, 200)]  #266 (line in Coconut source)
    archive = Tar.write(encoded)  #268 (line in Coconut source)
    assert list(Tar.decodeLongNames(Tar.read(archive))) == [entry,]  #269 (line in Coconut source)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:  #270 (line in Coconut source)
        assert [(i.name, i.linkname) for i in tar.getmembers()] == [  #271 (line in Coconut source)
            ("p" * 200, "l" * 150),]  #272 (line in Coconut source)

    @_coconut_tco  #275 (line in Coconut source)
    def problem(entries: T.List[Entry]) -> T.Any:  #275 (line in Coconut source)
        return _coconut_tail_call_of(Tar.foldEntries)(  #276 (line in Coconut source)
            lambda _, rest: rest,  #277 (line in Coconut source)
            None,  #278 (line in Coconut source)
            ident,  #279 (line in Coconut source)
            Tar.decodeLongNames(Tar.read(Tar.write(entries))))  #280 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"T": lambda: T, "Entry": lambda: Entry})  #275 (line in Coconut source)


    assert problem([encoded[0], encoded[0], encoded[2]]) == Right(Tar.TwoTypeKEntries())  #283 (line in Coconut source)
    assert problem([encoded[1], encoded[1], encoded[2]]) == Right(Tar.TwoTypeLEntries())  #284 (line in Coconut source)
    assert problem([encoded[0], EVERYTHING[1]]) == Right(  #285 (line in Coconut source)
        Tar.NoLinkEntryAfterTypeKEntry())  #286 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_names)  #262 (line in Coconut source)


def make_files(top: T.Any) -> None:  #293 (line in Coconut source)
    (top / "src" / "inner").mkdir(parents=True)  #294 (line in Coconut source)
    (top / "src" / "a.txt").write_bytes(b"hello")  #295 (line in Coconut source)
    (top / "src" / "inner" / "run").write_bytes(b"#!/bin/sh")  #296 (line in Coconut source)
    os.chmod(top / "src" / "inner" / "run", 0o755)  #297 (line in Coconut source)
    os.utime(top / "src" / "a.txt", (1000000000, 1000000000))  #298 (line in Coconut source)
    os.symlink("a.txt", top / "src" / "link")  #299 (line in Coconut source)
    os.symlink("inner", top / "src" / "to_inner")  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(make_files)  #293 (line in Coconut source)


def test_create_and_extract(tmp_path: T.Any) -> None:  #303 (line in Coconut source)
    make_files(tmp_path)  #304 (line in Coconut source)
    tar, out = str(tmp_path / "x.tar"), tmp_path / "out"  #305 (line in Coconut source)
    unIO(Tar.create(tar, str(tmp_path), ["src",]))  #306 (line in Coconut source)
    archive = (tmp_path / "x.tar").read_bytes()  #307 (line in Coconut source)
    assert [posix(entryPath(entry)) for entry in Tar.read(archive)] == [  #308 (line in Coconut source)
        "src/", "src/a.txt", "src/inner/", "src/inner/run", "src/link", "src/to_inner"]  #309 (line in Coconut source)
    unIO(Tar.extract(str(out), tar))  #311 (line in Coconut source)
    assert (  #312 (line in Coconut source)
        (out / "src" / "a.txt").read_bytes()  #313 (line in Coconut source)
        == b"hello"  #314 (line in Coconut source)
        == (out / "src" / "link").read_bytes())  #315 (line in Coconut source)
    assert os.stat(out / "src" / "a.txt").st_mtime == 1000000000  #317 (line in Coconut source)
    # (Windows has no such modes)
    if os.name != "nt":  #319 (line in Coconut source)
        assert (  #320 (line in Coconut source)
            os.access(out / "src" / "inner" / "run", os.X_OK)  #321 (line in Coconut source)
            and not os.access(out / "src" / "a.txt", os.X_OK)  #322 (line in Coconut source)
            or os.getuid() == 0)  #323 (line in Coconut source)
        assert os.stat(out / "src" / "inner" / "run").st_mode & 0o100  #325 (line in Coconut source)
    assert os.readlink(out / "src" / "to_inner") == "inner"  #326 (line in Coconut source)
    # the same, with everything in memory
    entries = unIO(Tar.pack(str(tmp_path), ["src",]))  #328 (line in Coconut source)
    assert (  #329 (line in Coconut source)
        Tar.write(entries)  #330 (line in Coconut source)
        == archive  #331 (line in Coconut source)
        == unIO(Tar.write_(unIO(Tar.pack_(str(tmp_path), ["src",])))))  #332 (line in Coconut source)
    unIO(Tar.unpack(str(tmp_path / "again"), Tar.read(decompress(compress(archive)))))  #334 (line in Coconut source)
    assert list(map(posix, unIO(getDirectoryContentsRecursive(str(tmp_path / "again"))))) == [  #335 (line in Coconut source)
        "src/", "src/a.txt", "src/inner/", "src/inner/run", "src/link", "src/to_inner"]  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_create_and_extract)  #303 (line in Coconut source)


def test_append(tmp_path: T.Any) -> None:  #340 (line in Coconut source)
    make_files(tmp_path)  #341 (line in Coconut source)
    tar, base = str(tmp_path / "x.tar"), str(tmp_path)  #342 (line in Coconut source)
    unIO(Tar.append(tar, base, ["src/a.txt",]))  #343 (line in Coconut source)
    unIO(Tar.append(tar, base, ["src/link", "src/inner"]))  #344 (line in Coconut source)
    assert list(map(_coconut_base_compose(entryPath, (posix, 0, False)), Tar.read((tmp_path / "x.tar").read_bytes()))) == [  #345 (line in Coconut source)
        "src/a.txt", "src/link", "src/inner/", "src/inner/run"]  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_append)  #340 (line in Coconut source)


def test_hard_links(tmp_path: T.Any) -> None:  #350 (line in Coconut source)
    entries = Tar.read(Tar.write([  #351 (line in Coconut source)
        GenEntry(named("dir/hard"), HardLink(link("a"))), fileEntry(named("a"), b"text")]))  #352 (line in Coconut source)
    unIO(Tar.unpack(str(tmp_path), entries))  #354 (line in Coconut source)
    assert (tmp_path / "dir" / "hard").read_bytes() == b"text"  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hard_links)  #350 (line in Coconut source)


def test_changed_file(tmp_path: T.Any) -> None:  #358 (line in Coconut source)
    (tmp_path / "a").write_bytes(b"one")  #359 (line in Coconut source)
    entries = unIO(Tar.pack_(str(tmp_path), ["a",]))  #360 (line in Coconut source)
    (tmp_path / "a").write_bytes(b"three")  #361 (line in Coconut source)
    assert "File size changed, expecting 3; got 5" in str(  #362 (line in Coconut source)
        raised(lambda: unIO(Tar.write_(entries))))  #363 (line in Coconut source)
    assert unIO(packFileEntry(str(tmp_path / "a"), "b")).entryContent == NormalFile(  #365 (line in Coconut source)
        b"three", 5)  #366 (line in Coconut source)


# Checks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changed_file)  #358 (line in Coconut source)


@_coconut_tco  #373 (line in Coconut source)
def archive_of(*entries: T.Any) -> T.Any:  #373 (line in Coconut source)
    return _coconut_tail_call_of((Tar.read))(  #378 (line in Coconut source)
        (Tar.write)(  #377 (line in Coconut source)
        (flatten)(  #376 (line in Coconut source)
        (map)(Tar.encodeLongNames, entries))))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(archive_of)  #373 (line in Coconut source)


@pytest.mark.parametrize(  #382 (line in Coconut source)
    ("entry", "problem"), [  #383 (line in Coconut source)
        (fileEntry("a/../b", b""), None),  #385 (line in Coconut source)
        (fileEntry("a/..b", b""), None),  #386 (line in Coconut source)
        (fileEntry("/etc/passwd", b""), AbsoluteFileName("/etc/passwd")),  #387 (line in Coconut source)
        (fileEntry("a/../../b", b""), UnsafeLinkTarget("a/../../b")),  #388 (line in Coconut source)
        (symlinkEntry("a/b", "../c"), None),  #389 (line in Coconut source)
        (symlinkEntry("a/b", "../../c"), UnsafeLinkTarget("a/../../c")),  #390 (line in Coconut source)
        (symlinkEntry("a/b", "/c"), AbsoluteFileName("/c")),  #391 (line in Coconut source)
        (GenEntry("a/b", HardLink("../c")), UnsafeLinkTarget("../c"))])  #392 (line in Coconut source)
@_coconut_lazy_annotated  #395 (line in Coconut source)
def test_security(tmp_path: T.Any, entry: T.Any, problem: T.Any) -> None:  #395 (line in Coconut source)
    assert checkEntrySecurity(entry) == (nothing if problem is None else Just(problem))  #396 (line in Coconut source)
    checked = checkSecurity(archive_of(entry))  #397 (line in Coconut source)
    assert (  #398 (line in Coconut source)
        checked == Tar.Next(entry, lambda: Tar.Done())  #399 (line in Coconut source)
        if problem is None  #400 (line in Coconut source)
        else checked == Tar.Fail(Right(problem)))  #401 (line in Coconut source)
    if problem is not None:  #403 (line in Coconut source)
        assert (  #404 (line in Coconut source)
            raised(lambda: unIO(Tar.unpack(str(tmp_path / "out"), archive_of(entry))))  #405 (line in Coconut source)
            == problem)  #406 (line in Coconut source)
        assert not (tmp_path / "out").exists()  #408 (line in Coconut source)



def test_links_through_links(tmp_path: T.Any) -> None:  #411 (line in Coconut source)
    """Each of these links looks safe, but not once the ones before it are there."""  #412 (line in Coconut source)
    entries = archive_of(  #413 (line in Coconut source)
        directoryEntry("d/"),  #414 (line in Coconut source)
        symlinkEntry("x", "d/.."),  #415 (line in Coconut source)
        symlinkEntry("d/up", ".."),  #416 (line in Coconut source)
        symlinkEntry("d/up/y", ".."))  #417 (line in Coconut source)
    out = tmp_path / "out"  #419 (line in Coconut source)
    assert (  #420 (line in Coconut source)
        (isinstance)(raised(lambda: unIO(Tar.unpack(str(out), entries))), UnsafeLinkTarget))  #421 (line in Coconut source)
    assert not os.path.lexists(out / "y")  #423 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links_through_links)  #411 (line in Coconut source)


def test_unpack_and_check(tmp_path: T.Any) -> None:  #426 (line in Coconut source)
    entries = archive_of(fileEntry("mine/a", b"1"), fileEntry("b", b"2"))  #427 (line in Coconut source)
    check = lambda entry: (_coconut_op_U3c_U7c_U3e)(checkEntryTarbomb("mine", entry), checkEntrySecurity(entry))  #428 (line in Coconut source)
    error = raised(lambda: unIO(Tar.unpackAndCheck(check, str(tmp_path), entries)))  #429 (line in Coconut source)
    assert (  #430 (line in Coconut source)
        error == TarBombError("mine", "b")  #431 (line in Coconut source)
        and (tmp_path / "mine" / "a").exists()  #432 (line in Coconut source)
        and not (tmp_path / "b").exists())  #433 (line in Coconut source)
    assert (  #435 (line in Coconut source)
        str(error) == "File in tar archive, 'b', is not in the expected directory 'mine'")  #436 (line in Coconut source)
    assert raised(lambda: list(checkTarbomb("mine", entries))) == error  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unpack_and_check)  #426 (line in Coconut source)


@pytest.mark.parametrize(  #441 (line in Coconut source)
    ("entry", "problem"), [  #442 (line in Coconut source)
        (fileEntry("a/b.txt", b""), None),  #444 (line in Coconut source)
        (GenEntry("a", NamedPipe()), NonPortableFileType()),  #445 (line in Coconut source)
        (fileEntry("é", b""), NonPortableEntryNameChar("é")),  #446 (line in Coconut source)
        (fileEntry("a:b", b""), NonPortableFileName("windows", AbsoluteFileName("a:b"))), (  #447 (line in Coconut source)
            fileEntry("what?", b""),  #449 (line in Coconut source)
            NonPortableFileName("windows", InvalidFileName("what?"))), (  #450 (line in Coconut source)
            fileEntry("dir/nul.txt", b""),  #453 (line in Coconut source)
            NonPortableFileName("windows", InvalidFileName("dir\\nul.txt"))),  #454 (line in Coconut source)
        (fileEntry("/a", b""), NonPortableFileName("unix", AbsoluteFileName("/a"))), (  #456 (line in Coconut source)
            fileEntry("a/../b", b""),  #458 (line in Coconut source)
            NonPortableFileName("unix", InvalidFileName("a/../b"))), (  #459 (line in Coconut source)
            fileEntry("a", b"")._replace(entryFormat=GnuFormat()),  #462 (line in Coconut source)
            NonPortableFormat(GnuFormat()))])  #463 (line in Coconut source)
@_coconut_lazy_annotated  #467 (line in Coconut source)
def test_portability(entry: T.Any, problem: T.Any) -> None:  #467 (line in Coconut source)
    assert checkEntryPortability(entry) == (  #468 (line in Coconut source)
        nothing if problem is None else Just(problem))  #469 (line in Coconut source)
    assert (  #471 (line in Coconut source)
        (checkPortability(archive_of(entry)) == Tar.Next(entry, lambda: Tar.Done()))  #472 (line in Coconut source)
        == (problem is None))  #473 (line in Coconut source)



def test_portability_messages() -> None:  #477 (line in Coconut source)
    assert (  #478 (line in Coconut source)
        str(NonPortableFormat(V7Format())) == "Archive is in the old Unix V7 tar format")  #479 (line in Coconut source)
    assert (  #481 (line in Coconut source)
        str(NonPortableFileName("windows", InvalidFileName("a:b")))  #482 (line in Coconut source)
        == "Invalid windows file name in tar archive: 'a:b'")  #483 (line in Coconut source)


# Indexes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_portability_messages)  #477 (line in Coconut source)


@_coconut_tco  #490 (line in Coconut source)
def index_of(entries: T.Any) -> T.Any:  #490 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #490 (line in Coconut source)
        const(None), ident, build(Tar.read(Tar.write(entries))))  #491 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index_of)  #490 (line in Coconut source)


def test_index() -> None:  #495 (line in Coconut source)
    index = index_of(EVERYTHING)  #496 (line in Coconut source)
    assert (  #497 (line in Coconut source)
        lookup(index, "dir/block")  #498 (line in Coconut source)
        == Just(TarFileEntry(4))  #499 (line in Coconut source)
        == lookup(index, "./dir//block"))  #500 (line in Coconut source)
    assert lookup(index, "nowhere") == nothing == lookup(index, "null/x")  #502 (line in Coconut source)
    assert lookup(index, "dir") == Just(TarDir([  #503 (line in Coconut source)
        ("a.txt", TarFileEntry(1)),  #504 (line in Coconut source)
        ("empty", TarFileEntry(3)),  #505 (line in Coconut source)
        ("block", TarFileEntry(4)),  #506 (line in Coconut source)
        ("link", TarFileEntry(6)), ("hard", TarFileEntry(7))]))  #507 (line in Coconut source)
    assert ("null", 8) in toList(index) and len(toList(index)) == 9  #509 (line in Coconut source)
    assert build(Tar.read(b"")) == Left(Tar.TruncatedArchive())  #510 (line in Coconut source)
    added = reduce(  #511 (line in Coconut source)
        lambda builder, entry: addNextEntry(entry, builder),  #512 (line in Coconut source)
        EVERYTHING[5:],  #513 (line in Coconut source)
        unfinalise(index_of(EVERYTHING[:5])))  #514 (line in Coconut source)
    assert finalise(added) == index and unfinalise(index) == added  #516 (line in Coconut source)
    assert (  #517 (line in Coconut source)
        toList(  #518 (line in Coconut source)
            finalise(addNextEntry(EVERYTHING[1], skipNextEntry(EVERYTHING[3], empty))))  #519 (line in Coconut source)
        == [("dir/a.txt", 2),])  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_index)  #495 (line in Coconut source)


def test_serialise() -> None:  #525 (line in Coconut source)
    index = index_of(EVERYTHING + [fileEntry(TarPath(b"/top"), b""),])  #526 (line in Coconut source)
    kept = serialise(index)  #527 (line in Coconut source)
    assert deserialise(kept + b"rest") == Just((index, b"rest"))  #528 (line in Coconut source)
    assert (  #529 (line in Coconut source)
        deserialise(kept[:-1])  #530 (line in Coconut source)
        == nothing  #531 (line in Coconut source)
        == deserialise(b"")  #532 (line in Coconut source)
        == deserialise(b"\0\0\0\x09" + kept[4:]))  #533 (line in Coconut source)
    # (as Haskell writes it: the version, the end, the names, and the trie)
    assert serialise(index_of([fileEntry(named("b/a"), b"x"),])) == b"".join([  #536 (line in Coconut source)
        b"\0\0\0\2", b"\0\0\0\2", b"\0\0\0\2", b"\0\0\0\3", b"ab",  #537 (line in Coconut source)
        bytes([0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 2]),  #538 (line in Coconut source)
        bytes([0, 0, 0, 1, 0, 0, 0, 0]),  #539 (line in Coconut source)
        bytes([0, 0, 0, 1, 0, 0, 0, 0]),  #540 (line in Coconut source)
        b"\0\0\0\6",  #541 (line in Coconut source)
        b"\0\0\0\1",  #542 (line in Coconut source)
        b"\x80\0\0\0",  #543 (line in Coconut source)
        b"\0\0\0\3",  #544 (line in Coconut source)
        b"\0\0\0\1",  #545 (line in Coconut source)
        b"\0\0\0\1",  #546 (line in Coconut source)
        b"\0\0\0\0"])  #547 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_serialise)  #525 (line in Coconut source)


def test_read_entry(tmp_path: T.Any) -> None:  #551 (line in Coconut source)
    (tmp_path / "x.tar").write_bytes(Tar.write(EVERYTHING))  #552 (line in Coconut source)
    index = index_of(EVERYTHING)  #553 (line in Coconut source)

    @_coconut_tco  #555 (line in Coconut source)
    def using(func: T.Any) -> T.Any:  #555 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(  #555 (line in Coconut source)
            withBinaryFile(str(tmp_path / "x.tar"), ReadMode(), func))  #556 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"T": lambda: T})  #555 (line in Coconut source)


    assert [using(_coconut_complex_partial(hReadEntry, {1: offset}, 2, ())) for _, offset in toList(index)] == EVERYTHING[  #559 (line in Coconut source)
        1:]  #560 (line in Coconut source)
    assert (  #562 (line in Coconut source)
        using(_coconut_complex_partial(hSeekEndEntryOffset, {1: Just(index)}, 2, ()))  #563 (line in Coconut source)
        == using(_coconut_complex_partial(hSeekEndEntryOffset, {1: nothing}, 2, ()))  #564 (line in Coconut source)
        == index.end)  #565 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read_entry)  #551 (line in Coconut source)
