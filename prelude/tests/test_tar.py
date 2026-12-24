#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc6c579b4

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_tar.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Codec.Archive.Tar (the tar package), with Python's tarfile."""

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



import io  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
import tarfile  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.Codec.Archive import Tar  #10 (line in Coconut source)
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
    fileEntry(named("dir/empty"), b"")._replace(entryPermissions=0o755, entryTime=1234567890),  #88 (line in Coconut source)
    fileEntry(named("dir/block"), b"x" * 512)._replace(entryOwnership=Ownership("me", "us", 1000, 100)),  #89 (line in Coconut source)
    symlinkEntry(named("dir/link"), link("a.txt")),  #90 (line in Coconut source)
    GenEntry(named("dir/hard"), HardLink(link("dir/a.txt"))),  #91 (line in Coconut source)
    GenEntry(named("null"), CharacterDevice(1, 3)),  #92 (line in Coconut source)
    GenEntry(named("disk"), BlockDevice(8, 1)),  #93 (line in Coconut source)
    GenEntry(named("pipe"), NamedPipe()),  #94 (line in Coconut source)
    fileEntry(named("/".join(["long" * 10,] * 5)), b"in two parts")]  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)


def of_tarfile(info: tarfile.TarInfo) -> T.Any:  #99 (line in Coconut source)
    return (info.name, info.type, info.size, info.mode, info.mtime, info.linkname, info.uname, info.uid)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(of_tarfile)  #99 (line in Coconut source)


def test_write_is_read() -> None:  #103 (line in Coconut source)
    assert list(Tar.read(Tar.write(EVERYTHING))) == EVERYTHING  #104 (line in Coconut source)
    gnu = [entry._replace(entryFormat=GnuFormat()) for entry in EVERYTHING]  #105 (line in Coconut source)
    assert list(Tar.read(Tar.write(gnu))) == gnu  #106 (line in Coconut source)
    old = [entry._replace(entryFormat=V7Format()) for entry in EVERYTHING[1:3]]  #107 (line in Coconut source)
    assert list(Tar.read(Tar.write(old))) == old  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_write_is_read)  #103 (line in Coconut source)


def test_tarfile_reads_it() -> None:  #111 (line in Coconut source)
    with tarfile.open(fileobj=io.BytesIO(Tar.write(EVERYTHING))) as tar:  #112 (line in Coconut source)
        infos = tar.getmembers()  #113 (line in Coconut source)
        assert [info.name for info in infos] == [  #114 (line in Coconut source)
            "dir", "dir/a.txt", "dir/empty", "dir/block", "dir/link", "dir/hard", "null", "disk", "pipe",  #115 (line in Coconut source)
            "/".join(["long" * 10,] * 5)]  #116 (line in Coconut source)
        assert T.cast(T.Any, tar.extractfile("dir/a.txt")).read() == b"hello"  #118 (line in Coconut source)
        assert of_tarfile(infos[3]) == ("dir/block", tarfile.REGTYPE, 512, 0o644, 0, "", "me", 1000)  #119 (line in Coconut source)
        assert of_tarfile(infos[2]) == ("dir/empty", tarfile.REGTYPE, 0, 0o755, 1234567890, "", "", 0)  #120 (line in Coconut source)
        assert (infos[4].linkname, infos[4].issym(), infos[5].linkname, infos[5].islnk()) == (  #121 (line in Coconut source)
            "a.txt", True, "dir/a.txt", True)  #122 (line in Coconut source)
        assert (infos[6].devmajor, infos[6].devminor, infos[6].ischr(), infos[8].isfifo()) == (1, 3, True, True)  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tarfile_reads_it)  #111 (line in Coconut source)


@pytest.mark.parametrize("fmt", [tarfile.USTAR_FORMAT, tarfile.GNU_FORMAT, tarfile.PAX_FORMAT])  #127 (line in Coconut source)
def test_reads_tarfiles(fmt: int) -> None:  #128 (line in Coconut source)
    long = "d/" * 60 + "x" * (90 if fmt == tarfile.USTAR_FORMAT else 150)  #129 (line in Coconut source)
    out = io.BytesIO()  #130 (line in Coconut source)

    def info(name: str, **fields: T.Any) -> tarfile.TarInfo:  #132 (line in Coconut source)
        made = tarfile.TarInfo(name)  #133 (line in Coconut source)
        consume(starmap(_coconut_partial(setattr, made), fields.items()))  #134 (line in Coconut source)
        return made  #135 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(info, None, lambda: {"str": lambda: str, "T": lambda: T, "tarfile": lambda: tarfile})  #132 (line in Coconut source)


    with tarfile.open(fileobj=out, mode="w", format=fmt) as tar:  #137 (line in Coconut source)
        tar.addfile(info("a", size=3, mtime=99, uid=5), io.BytesIO(b"abc"))  #138 (line in Coconut source)
        tar.addfile(info(long, size=700), io.BytesIO(b"z" * 700))  #139 (line in Coconut source)
        tar.addfile(info("link", type=tarfile.SYMTYPE, linkname="a"))  #140 (line in Coconut source)
    entries = list(Tar.decodeLongNames(Tar.read(out.getvalue())))  #141 (line in Coconut source)
    assert [(e.entryTarPath, e.entryContent) for e in entries] == [  #142 (line in Coconut source)
        ("a", NormalFile(b"abc", 3)),  #143 (line in Coconut source)
        (long, NormalFile(b"z" * 700, 700)),  #144 (line in Coconut source)
        ("link", SymbolicLink("a"))]  #145 (line in Coconut source)
    assert (entries[0].entryTime, entries[0].entryOwnership.ownerId) == (99, 5)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reads_tarfiles)  #127 (line in Coconut source)


def test_large_numbers() -> None:  #150 (line in Coconut source)
    entry = fileEntry(named("big"), b"")._replace(  #151 (line in Coconut source)
        entryTime=-5, entryOwnership=Ownership("", "", 3000000, 2**40), entryFormat=GnuFormat())  #152 (line in Coconut source)
    assert list(Tar.read(Tar.write([entry,]))) == [entry,]  #154 (line in Coconut source)
    with tarfile.open(fileobj=io.BytesIO(Tar.write([entry,]))) as tar:  #155 (line in Coconut source)
        info = tar.getmembers()[0]  #156 (line in Coconut source)
        assert (info.mtime, info.uid, info.gid) == (-5, 3000000, 2**40)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_large_numbers)  #150 (line in Coconut source)


def test_errors() -> None:  #160 (line in Coconut source)
    archive = Tar.write([fileEntry(named("a"), b"hello"),])  #161 (line in Coconut source)

    @_coconut_tco  #163 (line in Coconut source)
    def problem(contents: bytes) -> T.Any:  #163 (line in Coconut source)
        return _coconut_tail_call_of(Tar.foldEntries)(lambda _, rest: rest, None, ident, Tar.read(contents))  #164 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"bytes": lambda: bytes, "T": lambda: T})  #163 (line in Coconut source)


    assert problem(archive) is None and problem(archive + bytes(5000)) is None  #166 (line in Coconut source)
    assert problem(b"") == Tar.TruncatedArchive() == problem(archive[:1024])  #167 (line in Coconut source)
    assert problem(archive[:1600]) == Tar.ShortTrailer()  #168 (line in Coconut source)
    assert problem(archive[:1536] + b"x" + bytes(600)) == Tar.BadTrailer()  #169 (line in Coconut source)
    assert problem(archive + b"more") == Tar.TrailingJunk()  #170 (line in Coconut source)
    assert problem(b"X" + archive[1:]) == Tar.ChecksumIncorrect()  #171 (line in Coconut source)
    assert problem(b"not a tar" * 100) == Tar.NotTarFormat()  #172 (line in Coconut source)
    assert raised(lambda: [*Tar.read(archive + b"more"),]) == Tar.TrailingJunk()  #173 (line in Coconut source)
    assert str(Tar.TrailingJunk()) == "tar file has trailing junk"  #174 (line in Coconut source)
# it only finds the error when it gets there
    _coconut_case_match_to_0 = Tar.read(archive + b"more")  #176 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #177 (line in Coconut source)
    if TYPE_CHECKING:  #177 (line in Coconut source)
        _coconut_match_set_name_entry = _coconut_sentinel  #177 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #177 (line in Coconut source)
        entry = _coconut_sentinel  #177 (line in Coconut source)
        rest = _coconut_sentinel  #177 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Tar.Next):  #177 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Tar.Next, 'Tar.Next', 2)  # type: _coconut_matched_fields  #177 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #177 (line in Coconut source)
            _coconut_match_set_name_entry = _coconut_match_temp_0[0]  #177 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[1]  #177 (line in Coconut source)
            _coconut_case_match_check_0 = True  #177 (line in Coconut source)
    if _coconut_case_match_check_0:  #177 (line in Coconut source)
        entry = _coconut_match_set_name_entry  #177 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #177 (line in Coconut source)
        assert (entryPath(entry), rest()) == ("a", Tar.Fail(Tar.TrailingJunk()))  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
        assert False  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #160 (line in Coconut source)


def test_sequences() -> None:  #183 (line in Coconut source)
    entries: Tar.GenEntries[int, str] = Tar.unfoldEntries(  #184 (line in Coconut source)
        lambda n: Right(Just((n, n + 1))) if n < 3 else Left("three"), 0)  #185 (line in Coconut source)
    assert str(raised(lambda: list(entries))) == "three"  #187 (line in Coconut source)
    assert Tar.foldEntries(lambda x, rest: [x,] + rest, [], lambda error: [error,], entries) == [0, 1, 2, "three"]  #188 (line in Coconut source)
    assert Tar.foldlEntries((_coconut.operator.add), 10, entries) == Left(("three", 13))  #189 (line in Coconut source)
    good = Tar.unfoldEntries(lambda n: Right(Just((n, n + 1)) if n < 3 else nothing), 0)  #190 (line in Coconut source)
    assert Tar.foldlEntries((_coconut.operator.add), 10, good) == Right(13) and list(good) == [0, 1, 2]  #191 (line in Coconut source)
    assert list((_coconut_op_U3c_U3e)(good, good)) == [0, 1, 2, 0, 1, 2]  #192 (line in Coconut source)
    assert list(Tar.mapEntriesNoFail((_coconut_complex_partial(_coconut.operator.mul, {1: 2}, 2, ())), good)) == [0, 2, 4]  #193 (line in Coconut source)
    failing = Tar.mapEntries(lambda n: Left(n) if n == 1 else Right(str(n)), good)  #194 (line in Coconut source)
    assert Tar.foldlEntries(lambda xs, x: [*xs, x], T.cast(T.Any, []), failing) == Left((Right(1), ["0",]))  #195 (line in Coconut source)
    many = Tar.unfoldEntries(lambda n: Right(Just((n, n + 1)) if n < 50000 else nothing), 0)  #196 (line in Coconut source)
    assert Tar.foldEntries(lambda _, n: n + 1, 0, const(0), many) == 50000 == sum((1 for _ in many))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sequences)  #183 (line in Coconut source)


def test_paths() -> None:  #200 (line in Coconut source)
    assert toTarPath(True, "dir") == Right(TarPath(b"dir/")) and toTarPath(False, "") == Left("File name empty")  #201 (line in Coconut source)
    long = "/".join(["x" * 40,] * 4)  #202 (line in Coconut source)
    split = named(long)  #203 (line in Coconut source)
    assert (split.name, split.prefix) == (b"/".join([b"x" * 40,] * 2),) * 2  #204 (line in Coconut source)
    assert fromTarPath(split) == long and fromTarPathToWindowsPath(split) == long.replace("/", "\\")  #205 (line in Coconut source)
    assert toTarPath(False, "y" * 101) == Left("File name too long: " + "y" * 101)  #206 (line in Coconut source)
    assert toLinkTarget("a/b") == Just(link("a/b")) and toLinkTarget("/a") == nothing == toLinkTarget("y" * 101)  #207 (line in Coconut source)
# it's bytes that there's only room for so many of
    assert not isRight(toTarPath(False, "é" * 60)) and isRight(toTarPath(False, "é" * 50))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths)  #200 (line in Coconut source)


def test_long_names() -> None:  #212 (line in Coconut source)
    entry: GenEntry[bytes, str, str] = symlinkEntry("p" * 200, "l" * 150)  #213 (line in Coconut source)
    encoded = Tar.encodeLongNames(entry)  #214 (line in Coconut source)
    assert [e.entryContent for e in encoded][:2] == [  #215 (line in Coconut source)
        OtherEntryType("K", b"l" * 150, 150), OtherEntryType("L", b"p" * 200, 200)]  #216 (line in Coconut source)
    archive = Tar.write(encoded)  #218 (line in Coconut source)
    assert list(Tar.decodeLongNames(Tar.read(archive))) == [entry,]  #219 (line in Coconut source)
    with tarfile.open(fileobj=io.BytesIO(archive)) as tar:  #220 (line in Coconut source)
        assert [(i.name, i.linkname) for i in tar.getmembers()] == [("p" * 200, "l" * 150),]  #221 (line in Coconut source)

    @_coconut_tco  #223 (line in Coconut source)
    def problem(entries: T.List[Entry]) -> T.Any:  #223 (line in Coconut source)
        return _coconut_tail_call_of(Tar.foldEntries)(lambda _, rest: rest, None, ident, Tar.decodeLongNames(Tar.read(Tar.write(entries))))  #224 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"T": lambda: T, "Entry": lambda: Entry})  #223 (line in Coconut source)


    assert problem([encoded[0], encoded[0], encoded[2]]) == Right(Tar.TwoTypeKEntries())  #226 (line in Coconut source)
    assert problem([encoded[1], encoded[1], encoded[2]]) == Right(Tar.TwoTypeLEntries())  #227 (line in Coconut source)
    assert problem([encoded[0], EVERYTHING[1]]) == Right(Tar.NoLinkEntryAfterTypeKEntry())  #228 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_names)  #212 (line in Coconut source)


def make_files(top: T.Any) -> None:  #234 (line in Coconut source)
    (top / "src" / "inner").mkdir(parents=True)  #235 (line in Coconut source)
    (top / "src" / "a.txt").write_bytes(b"hello")  #236 (line in Coconut source)
    (top / "src" / "inner" / "run").write_bytes(b"#!/bin/sh")  #237 (line in Coconut source)
    os.chmod(top / "src" / "inner" / "run", 0o755)  #238 (line in Coconut source)
    os.utime(top / "src" / "a.txt", (1000000000, 1000000000))  #239 (line in Coconut source)
    os.symlink("a.txt", top / "src" / "link")  #240 (line in Coconut source)
    os.symlink("inner", top / "src" / "to_inner")  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(make_files)  #234 (line in Coconut source)


def test_create_and_extract(tmp_path: T.Any) -> None:  #244 (line in Coconut source)
    make_files(tmp_path)  #245 (line in Coconut source)
    tar, out = str(tmp_path / "x.tar"), tmp_path / "out"  #246 (line in Coconut source)
    unIO(Tar.create(tar, str(tmp_path), ["src",]))  #247 (line in Coconut source)
    archive = (tmp_path / "x.tar").read_bytes()  #248 (line in Coconut source)
    assert [entryPath(entry) for entry in Tar.read(archive)] == [  #249 (line in Coconut source)
        "src/", "src/a.txt", "src/inner/", "src/inner/run", "src/link", "src/to_inner"]  #250 (line in Coconut source)
    unIO(Tar.extract(str(out), tar))  #252 (line in Coconut source)
    assert (out / "src" / "a.txt").read_bytes() == b"hello" == (out / "src" / "link").read_bytes()  #253 (line in Coconut source)
    assert os.stat(out / "src" / "a.txt").st_mtime == 1000000000  #254 (line in Coconut source)
    assert (  #255 (line in Coconut source)
        os.access(out / "src" / "inner" / "run", os.X_OK)  #256 (line in Coconut source)
        and not os.access(out / "src" / "a.txt", os.X_OK)  #257 (line in Coconut source)
        or os.getuid() == 0)  #258 (line in Coconut source)
    assert os.stat(out / "src" / "inner" / "run").st_mode & 0o100  #260 (line in Coconut source)
    assert os.readlink(out / "src" / "to_inner") == "inner"  #261 (line in Coconut source)
# the same, with everything in memory
    entries = unIO(Tar.pack(str(tmp_path), ["src",]))  #263 (line in Coconut source)
    assert Tar.write(entries) == archive == unIO(Tar.write_(unIO(Tar.pack_(str(tmp_path), ["src",]))))  #264 (line in Coconut source)
    unIO(Tar.unpack(str(tmp_path / "again"), Tar.read(decompress(compress(archive)))))  #265 (line in Coconut source)
    assert unIO(getDirectoryContentsRecursive(str(tmp_path / "again"))) == [  #266 (line in Coconut source)
        "src/", "src/a.txt", "src/inner/", "src/inner/run", "src/link", "src/to_inner"]  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_create_and_extract)  #244 (line in Coconut source)


def test_append(tmp_path: T.Any) -> None:  #271 (line in Coconut source)
    make_files(tmp_path)  #272 (line in Coconut source)
    tar, base = str(tmp_path / "x.tar"), str(tmp_path)  #273 (line in Coconut source)
    unIO(Tar.append(tar, base, ["src/a.txt",]))  #274 (line in Coconut source)
    unIO(Tar.append(tar, base, ["src/link", "src/inner"]))  #275 (line in Coconut source)
    assert list(map(entryPath, Tar.read((tmp_path / "x.tar").read_bytes()))) == [  #276 (line in Coconut source)
        "src/a.txt", "src/link", "src/inner/", "src/inner/run"]  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_append)  #271 (line in Coconut source)


def test_hard_links(tmp_path: T.Any) -> None:  #281 (line in Coconut source)
    entries = Tar.read(Tar.write([  #282 (line in Coconut source)
        GenEntry(named("dir/hard"), HardLink(link("a"))), fileEntry(named("a"), b"text")]))  #283 (line in Coconut source)
    unIO(Tar.unpack(str(tmp_path), entries))  #285 (line in Coconut source)
    assert (tmp_path / "dir" / "hard").read_bytes() == b"text"  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_hard_links)  #281 (line in Coconut source)


def test_changed_file(tmp_path: T.Any) -> None:  #289 (line in Coconut source)
    (tmp_path / "a").write_bytes(b"one")  #290 (line in Coconut source)
    entries = unIO(Tar.pack_(str(tmp_path), ["a",]))  #291 (line in Coconut source)
    (tmp_path / "a").write_bytes(b"three")  #292 (line in Coconut source)
    assert "File size changed, expecting 3; got 5" in str(raised(lambda: unIO(Tar.write_(entries))))  #293 (line in Coconut source)
    assert unIO(packFileEntry(str(tmp_path / "a"), "b")).entryContent == NormalFile(b"three", 5)  #294 (line in Coconut source)


# Checks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changed_file)  #289 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def archive_of(*entries: T.Any) -> T.Any:  #300 (line in Coconut source)
    return _coconut_tail_call_of(Tar.read)(Tar.write(flatten(map(Tar.encodeLongNames, entries))))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(archive_of)  #300 (line in Coconut source)


@pytest.mark.parametrize(  #304 (line in Coconut source)
    ("entry", "problem"), [  #305 (line in Coconut source)
        (fileEntry("a/../b", b""), None),  #307 (line in Coconut source)
        (fileEntry("a/..b", b""), None),  #308 (line in Coconut source)
        (fileEntry("/etc/passwd", b""), AbsoluteFileName("/etc/passwd")),  #309 (line in Coconut source)
        (fileEntry("a/../../b", b""), UnsafeLinkTarget("a/../../b")),  #310 (line in Coconut source)
        (symlinkEntry("a/b", "../c"), None),  #311 (line in Coconut source)
        (symlinkEntry("a/b", "../../c"), UnsafeLinkTarget("a/../../c")),  #312 (line in Coconut source)
        (symlinkEntry("a/b", "/c"), AbsoluteFileName("/c")),  #313 (line in Coconut source)
        (GenEntry("a/b", HardLink("../c")), UnsafeLinkTarget("../c"))])  #314 (line in Coconut source)
def test_security(tmp_path: T.Any, entry: T.Any, problem: T.Any) -> None:  #317 (line in Coconut source)
    assert checkEntrySecurity(entry) == (nothing if problem is None else Just(problem))  #318 (line in Coconut source)
    checked = checkSecurity(archive_of(entry))  #319 (line in Coconut source)
    assert checked == Tar.Next(entry, lambda: Tar.Done()) if problem is None else checked == Tar.Fail(Right(problem))  #320 (line in Coconut source)
    if problem is not None:  #321 (line in Coconut source)
        assert raised(lambda: unIO(Tar.unpack(str(tmp_path / "out"), archive_of(entry)))) == problem  #322 (line in Coconut source)
        assert not (tmp_path / "out").exists()  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_security)  #304 (line in Coconut source)


def test_links_through_links(tmp_path: T.Any) -> None:  #326 (line in Coconut source)
    """Each of these links looks safe, but not once the ones before it are there."""  #327 (line in Coconut source)
    entries = archive_of(  #328 (line in Coconut source)
        directoryEntry("d/"), symlinkEntry("x", "d/.."), symlinkEntry("d/up", ".."), symlinkEntry("d/up/y", ".."))  #329 (line in Coconut source)
    out = tmp_path / "out"  #331 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(Tar.unpack(str(out), entries))), UnsafeLinkTarget)  #332 (line in Coconut source)
    assert not os.path.lexists(out / "y")  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links_through_links)  #326 (line in Coconut source)


def test_unpack_and_check(tmp_path: T.Any) -> None:  #336 (line in Coconut source)
    entries = archive_of(fileEntry("mine/a", b"1"), fileEntry("b", b"2"))  #337 (line in Coconut source)
    check = lambda entry: (_coconut_op_U3c_U7c_U3e)(checkEntryTarbomb("mine", entry), checkEntrySecurity(entry))  #338 (line in Coconut source)
    error = raised(lambda: unIO(Tar.unpackAndCheck(check, str(tmp_path), entries)))  #339 (line in Coconut source)
    assert error == TarBombError("mine", "b") and (tmp_path / "mine" / "a").exists() and not (tmp_path / "b").exists()  #340 (line in Coconut source)
    assert str(error) == "File in tar archive, 'b', is not in the expected directory 'mine'"  #341 (line in Coconut source)
    assert raised(lambda: list(checkTarbomb("mine", entries))) == error  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unpack_and_check)  #336 (line in Coconut source)


@pytest.mark.parametrize(  #345 (line in Coconut source)
    ("entry", "problem"), [  #346 (line in Coconut source)
        (fileEntry("a/b.txt", b""), None),  #348 (line in Coconut source)
        (GenEntry("a", NamedPipe()), NonPortableFileType()),  #349 (line in Coconut source)
        (fileEntry("é", b""), NonPortableEntryNameChar("é")),  #350 (line in Coconut source)
        (fileEntry("a:b", b""), NonPortableFileName("windows", AbsoluteFileName("a:b"))),  #351 (line in Coconut source)
        (fileEntry("what?", b""), NonPortableFileName("windows", InvalidFileName("what?"))),  #352 (line in Coconut source)
        (fileEntry("dir/nul.txt", b""), NonPortableFileName("windows", InvalidFileName("dir\\nul.txt"))),  #353 (line in Coconut source)
        (fileEntry("/a", b""), NonPortableFileName("unix", AbsoluteFileName("/a"))),  #354 (line in Coconut source)
        (fileEntry("a/../b", b""), NonPortableFileName("unix", InvalidFileName("a/../b"))),  #355 (line in Coconut source)
        (fileEntry("a", b"")._replace(entryFormat=GnuFormat()), NonPortableFormat(GnuFormat()))])  #356 (line in Coconut source)
def test_portability(entry: T.Any, problem: T.Any) -> None:  #359 (line in Coconut source)
    assert checkEntryPortability(entry) == (nothing if problem is None else Just(problem))  #360 (line in Coconut source)
    assert (checkPortability(archive_of(entry)) == Tar.Next(entry, lambda: Tar.Done())) == (problem is None)  #361 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_portability)  #345 (line in Coconut source)


def test_portability_messages() -> None:  #364 (line in Coconut source)
    assert str(NonPortableFormat(V7Format())) == "Archive is in the old Unix V7 tar format"  #365 (line in Coconut source)
    assert (  #366 (line in Coconut source)
        str(NonPortableFileName("windows", InvalidFileName("a:b")))  #367 (line in Coconut source)
        == "Invalid windows file name in tar archive: 'a:b'")  #368 (line in Coconut source)


# Indexes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_portability_messages)  #364 (line in Coconut source)


@_coconut_tco  #375 (line in Coconut source)
def index_of(entries: T.Any) -> T.Any:  #375 (line in Coconut source)
    return _coconut_tail_call_of(either)(const(None), ident, build(Tar.read(Tar.write(entries))))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(index_of)  #375 (line in Coconut source)


def test_index() -> None:  #378 (line in Coconut source)
    index = index_of(EVERYTHING)  #379 (line in Coconut source)
    assert lookup(index, "dir/block") == Just(TarFileEntry(4)) == lookup(index, "./dir//block")  #380 (line in Coconut source)
    assert lookup(index, "nowhere") == nothing == lookup(index, "null/x")  #381 (line in Coconut source)
    assert lookup(index, "dir") == Just(TarDir([  #382 (line in Coconut source)
        ("a.txt", TarFileEntry(1)), ("empty", TarFileEntry(3)), ("block", TarFileEntry(4)),  #383 (line in Coconut source)
        ("link", TarFileEntry(6)), ("hard", TarFileEntry(7))]))  #384 (line in Coconut source)
    assert ("null", 8) in toList(index) and len(toList(index)) == 9  #386 (line in Coconut source)
    assert build(Tar.read(b"")) == Left(Tar.TruncatedArchive())  #387 (line in Coconut source)
    added = reduce(  #388 (line in Coconut source)
        lambda builder, entry: addNextEntry(entry, builder), EVERYTHING[5:], unfinalise(index_of(EVERYTHING[:5])))  #389 (line in Coconut source)
    assert finalise(added) == index and unfinalise(index) == added  #391 (line in Coconut source)
    assert toList(finalise(addNextEntry(EVERYTHING[1], skipNextEntry(EVERYTHING[3], empty)))) == [("dir/a.txt", 2),]  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_index)  #378 (line in Coconut source)


def test_serialise() -> None:  #395 (line in Coconut source)
    index = index_of(EVERYTHING + [fileEntry(TarPath(b"/top"), b""),])  #396 (line in Coconut source)
    kept = serialise(index)  #397 (line in Coconut source)
    assert deserialise(kept + b"rest") == Just((index, b"rest"))  #398 (line in Coconut source)
    assert deserialise(kept[:-1]) == nothing == deserialise(b"") == deserialise(b"\0\0\0\x09" + kept[4:])  #399 (line in Coconut source)
# (as Haskell writes it: the version, the end, the names, and the trie)
    assert serialise(index_of([fileEntry(named("b/a"), b"x"),])) == b"".join([  #401 (line in Coconut source)
        b"\0\0\0\2", b"\0\0\0\2", b"\0\0\0\2", b"\0\0\0\3", b"ab",  #402 (line in Coconut source)
        bytes([0, 0, 0, 0, 0, 0, 0, 1, 0, 0, 0, 2]),  #403 (line in Coconut source)
        bytes([0, 0, 0, 1, 0, 0, 0, 0]),  #404 (line in Coconut source)
        bytes([0, 0, 0, 1, 0, 0, 0, 0]),  #405 (line in Coconut source)
        b"\0\0\0\6", b"\0\0\0\1", b"\x80\0\0\0", b"\0\0\0\3", b"\0\0\0\1", b"\0\0\0\1", b"\0\0\0\0"])  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_serialise)  #395 (line in Coconut source)


def test_read_entry(tmp_path: T.Any) -> None:  #410 (line in Coconut source)
    (tmp_path / "x.tar").write_bytes(Tar.write(EVERYTHING))  #411 (line in Coconut source)
    index = index_of(EVERYTHING)  #412 (line in Coconut source)

    @_coconut_tco  #414 (line in Coconut source)
    def using(func: T.Any) -> T.Any:  #414 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withBinaryFile(str(tmp_path / "x.tar"), ReadMode(), func))  #414 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(using, None, lambda: {"T": lambda: T})  #414 (line in Coconut source)


    assert [using(_coconut_complex_partial(hReadEntry, {1: offset}, 2, ())) for _, offset in toList(index)] == EVERYTHING[1:]  #416 (line in Coconut source)
    assert using(_coconut_complex_partial(hSeekEndEntryOffset, {1: Just(index)}, 2, ())) == using(_coconut_complex_partial(hSeekEndEntryOffset, {1: nothing}, 2, ())) == index.end  #417 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read_entry)  #410 (line in Coconut source)
