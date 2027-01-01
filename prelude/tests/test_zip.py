#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf8fdf1e6

# Compiled with Coconut version 3.4.0-post_dev140
# This file was compiled from ../../prelude-source/tests/test_zip.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Codec.Archive.Zip (the zip-archive package), with Python's zipfile."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
import zipfile  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.Codec.Archive.Zip import Archive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import CRC32Mismatch  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import CannotWriteEncryptedEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import Deflate  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import Entry  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import NoCompression  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import OptDestination  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import OptLocation  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import OptPreserveSymbolicLinks  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import OptRecursive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import OptVerbose  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import PKWAREEncryption  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import UnsafePath  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import Zip64NotSupported  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import ZipOption  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import addEntryToArchive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import addFilesToArchive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import deleteEntryFromArchive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import emptyArchive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import entryCMode  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import extractFilesFromArchive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import filesInArchive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import findEntryByPath  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import fromArchive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import fromEncryptedEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import fromEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import isEncryptedEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import isEntrySymbolicLink  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import readEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import symbolicLinkEntryTarget  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import toArchive  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import toArchiveOrFail  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import toEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import writeEntry  #12 (line in Coconut source)
from prelude.Codec.Archive.Zip import writeSymbolicLinkEntry  #12 (line in Coconut source)
from prelude.Data.Binary import decode  #49 (line in Coconut source)
from prelude.Data.Binary import encode  #49 (line in Coconut source)
from prelude.tests.helpers import posix  #50 (line in Coconut source)
from prelude.tests.helpers import raised  #50 (line in Coconut source)

WORK = b"all work and no play" * 50  #52 (line in Coconut source)
ARCHIVE = Archive([  #53 (line in Coconut source)
        toEntry("dir/work.txt", 1000000000, WORK),  #55 (line in Coconut source)
        toEntry("é", 0, b"hi"),  #56 (line in Coconut source)
        toEntry("dir/", 0, b"")])  #57 (line in Coconut source)


def test_round_trip() -> None:  #62 (line in Coconut source)
    work, short, _ = ARCHIVE.zEntries  #63 (line in Coconut source)
    assert (work.eCompressionMethod, short.eCompressionMethod) == (  #64 (line in Coconut source)
        Deflate(), NoCompression())  #65 (line in Coconut source)
    assert (fromEntry(work), fromEntry(short)) == (WORK, b"hi")  #67 (line in Coconut source)
    again = toArchive(fromArchive(ARCHIVE))  #68 (line in Coconut source)
    assert filesInArchive(again) == ["dir/work.txt", "é", "dir/"]  #69 (line in Coconut source)
    assert again.zEntries[0] == work and again.zEntries[1] == short._replace(  #70 (line in Coconut source)
        eLastModified=315532800)  #71 (line in Coconut source)
    whole = ARCHIVE._replace(zSignature=Just(b"signed"), zComment=b"PK\5\6 a comment")  #73 (line in Coconut source)
    assert toArchive(fromArchive(whole))._replace(zEntries=[]) == whole._replace(  #74 (line in Coconut source)
        zEntries=[])  #75 (line in Coconut source)
    assert (  #77 (line in Coconut source)
        toArchive(fromArchive(emptyArchive))  #78 (line in Coconut source)
        == emptyArchive  #79 (line in Coconut source)
        == decode(Archive, encode(emptyArchive)))  #80 (line in Coconut source)
    assert decode(Archive, encode(ARCHIVE)) == again  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_round_trip)  #62 (line in Coconut source)


def test_zipfile_reads_it() -> None:  #85 (line in Coconut source)
    with zipfile.ZipFile(  #86 (line in Coconut source)
        io.BytesIO(fromArchive(ARCHIVE._replace(zComment=b"hello")))  #87 (line in Coconut source)
        ) as archive:  #88 (line in Coconut source)
        assert archive.testzip() is None and archive.comment == b"hello"  #89 (line in Coconut source)
        assert archive.namelist() == ["dir/work.txt", "é", "dir/"]  #90 (line in Coconut source)
        assert archive.read("dir/work.txt") == WORK  #91 (line in Coconut source)
        assert archive.getinfo("dir/work.txt").date_time == (2001, 9, 9, 1, 46, 40)  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_zipfile_reads_it)  #85 (line in Coconut source)


class Unseekable(io.RawIOBase):  #95 (line in Coconut source)
    """A file that a zip has to be written to in order, with sizes after contents."""  #96 (line in Coconut source)

    def __init__(self) -> None:  #98 (line in Coconut source)
        self.written = bytearray()  #99 (line in Coconut source)


    def writable(self) -> bool:  #101 (line in Coconut source)
        return True  #101 (line in Coconut source)


    def write(self, b: T.Any, /) -> int:  #103 (line in Coconut source)
        self.written.extend(b)  # NOQA (what the test records)  #104 (line in Coconut source)
        return len(b)  #105 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #105 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #105 (line in Coconut source)

@pytest.mark.parametrize("method", [zipfile.ZIP_STORED, zipfile.ZIP_DEFLATED])  #108 (line in Coconut source)
@_coconut_lazy_annotated  #109 (line in Coconut source)
def test_reads_zipfiles(method: int) -> None:  #109 (line in Coconut source)
    out = Unseekable()  #110 (line in Coconut source)
    with zipfile.ZipFile(T.cast(T.Any, out), "w", method) as archive:  #111 (line in Coconut source)
        archive.writestr(  #112 (line in Coconut source)
            zipfile.ZipInfo("PK\7\x08.txt", (2020, 1, 2, 3, 4, 6)),  #113 (line in Coconut source)
            WORK + b"PK\7\x08",  #114 (line in Coconut source)
            method)  #115 (line in Coconut source)
        archive.writestr("b/é", b"PK\5\6")  #117 (line in Coconut source)
    contents = bytes(out.written)  #118 (line in Coconut source)
    found = toArchive(contents)  #119 (line in Coconut source)
    assert filesInArchive(found) == ["PK\7\x08.txt", "b/é"]  #120 (line in Coconut source)
    assert [fromEntry(entry) for entry in found.zEntries] == [  #121 (line in Coconut source)
        WORK + b"PK\7\x08", b"PK\5\6"]  #122 (line in Coconut source)
    assert found.zEntries[0].eLastModified == 1577934246, TYPE_CHECKING or _coconut_assert_msg('found.zEntries[0].eLastModified == 1577934246', 'found.zEntries[0].eLastModified', found.zEntries[0].eLastModified)  #124 (line in Coconut source)
    # a program can come before the archive
    assert toArchive(b"#!/bin/sh PK\1\2" + contents) == found  #126 (line in Coconut source)



def test_failures() -> None:  #129 (line in Coconut source)
    contents = fromArchive(ARCHIVE)  #130 (line in Coconut source)
    assert toArchiveOrFail(b"") == Left(  #131 (line in Coconut source)
        "Did not find end of central directory signature")  #132 (line in Coconut source)
    assert toArchiveOrFail(contents[:-1]) == Left(  #134 (line in Coconut source)
        "Did not find end of central directory signature")  #135 (line in Coconut source)
    assert toArchiveOrFail(b"XX" + contents[2:]) == Left(  #137 (line in Coconut source)
        "Unable to find data at offset 0")  #138 (line in Coconut source)
    assert toArchiveOrFail(contents.replace(b"\x14\0\0\x08\x08\0", b"\x14\0\0\x08\x63\0")) == Left(  #140 (line in Coconut source)
        "Unknown compression method 99")  #141 (line in Coconut source)
    assert "end of central directory" in str(raised(lambda: toArchive(b"")))  #143 (line in Coconut source)
    assert toArchiveOrFail(contents) == Right(toArchive(contents))  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #129 (line in Coconut source)


def test_limits() -> None:  #147 (line in Coconut source)
    many = Archive([toEntry("a", 0, b""),] * 65535)  #148 (line in Coconut source)
    assert raised(lambda: fromArchive(many)) == Zip64NotSupported(  #149 (line in Coconut source)
        "65535 or more entries require ZIP64")  #150 (line in Coconut source)
    # times that it doesn't have become the nearest that it does
    times = Archive([toEntry("future", 99999999999, b""), toEntry("past", -99999, b"")])  #153 (line in Coconut source)
    assert [entry.eLastModified for entry in toArchive(fromArchive(times)).zEntries] == [  #154 (line in Coconut source)
        4354819198, 315532800]  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_limits)  #147 (line in Coconut source)


def test_names() -> None:  #159 (line in Coconut source)
    contents = fromArchive(Archive([toEntry("??", 0, b""),]))  #160 (line in Coconut source)
    old = contents.replace(b"\x14\0\0\x08", b"\x14\0\0\0")  #161 (line in Coconut source)
    assert filesInArchive(toArchive(old.replace(b"??", b"\x82a"))) == ["éa",]  #162 (line in Coconut source)
    assert filesInArchive(toArchive(contents.replace(b"??", b"\xc3\xa9"))) == ["é",]  #163 (line in Coconut source)
    assert filesInArchive(toArchive(contents.replace(b"??", b"\x82a"))) == ["\ufffda",]  #164 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        [toEntry(path, 0, b"").eRelativePath for path in ["./a//b", "/c", "d/./e/"]]  #166 (line in Coconut source)
        == ["a/b", "c", "d/e/"])  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #159 (line in Coconut source)


def test_entries() -> None:  #171 (line in Coconut source)
    new = toEntry("./dir/work.txt", 0, b"play")  #172 (line in Coconut source)
    changed = addEntryToArchive(new, ARCHIVE)  #173 (line in Coconut source)
    assert filesInArchive(changed) == ["dir/work.txt", "é", "dir/"]  #174 (line in Coconut source)
    assert (  #175 (line in Coconut source)
        findEntryByPath("dir//work.txt", changed) == Just(new)  #176 (line in Coconut source)
        and findEntryByPath("work.txt", changed) == nothing)  #177 (line in Coconut source)
    assert filesInArchive(deleteEntryFromArchive("./é", changed)) == [  #179 (line in Coconut source)
        "dir/work.txt", "dir/"]  #180 (line in Coconut source)


# (from zip-archive's own tests: its password is s3cr3t)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_entries)  #171 (line in Coconut source)


ENCRYPTED = bytes.fromhex("""
    504b03040a00090000002773814d68688aea140000000800000008001c00746573742e7478745554
    090003ba8b025cba8b025c75780b000104f60100000414000000a84ed8677fa903b8dfbc903f0469
    569ca007196e504b070868688aea1400000008000000504b01021e030a00090000002773814d6868
    8aea1400000008000000080018000000000001000000a48100000000746573742e74787455540500
    03ba8b025c75780b000104f60100000414000000504b050600000000010001004e00000066000000
    0000
""")  #192 (line in Coconut source)


def test_encrypted(tmp_path: T.Any) -> None:  #195 (line in Coconut source)
    archive = toArchive(ENCRYPTED)  #196 (line in Coconut source)
    entry, = archive.zEntries  #197 (line in Coconut source)
    assert isEncryptedEntry(entry) and not isEncryptedEntry(ARCHIVE.zEntries[0])  #198 (line in Coconut source)
    assert fromEncryptedEntry("s3cr3t", entry) == Just(b"SUCCESS\n")  #199 (line in Coconut source)
    assert fromEncryptedEntry("INCORRECT", entry) == nothing  #200 (line in Coconut source)
    short = toEntry("short", 0, b"short")._replace(eEncryptionMethod=PKWAREEncryption(0))  #201 (line in Coconut source)
    assert fromEncryptedEntry("password", short) == nothing  #202 (line in Coconut source)
    assert fromEncryptedEntry("unused", ARCHIVE.zEntries[0]) == Just(WORK)  #203 (line in Coconut source)
    error = raised(  #204 (line in Coconut source)
        lambda: unIO(extractFilesFromArchive([OptDestination(str(tmp_path)),], archive)))  #205 (line in Coconut source)
    assert error == CannotWriteEncryptedEntry("test.txt")  #207 (line in Coconut source)


# Files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encrypted)  #195 (line in Coconut source)


@pytest.fixture  #213 (line in Coconut source)
@_coconut_lazy_annotated  #214 (line in Coconut source)
def files(tmp_path: T.Any, monkeypatch: T.Any) -> T.Any:  #214 (line in Coconut source)
    monkeypatch.chdir(tmp_path)  #215 (line in Coconut source)
    (tmp_path / "src" / "inner").mkdir(parents=True)  #216 (line in Coconut source)
    (tmp_path / "src" / "a.txt").write_bytes(WORK)  #217 (line in Coconut source)
    (tmp_path / "src" / "inner" / "run").write_bytes(b"#!/bin/sh")  #218 (line in Coconut source)
    os.chmod(tmp_path / "src" / "inner" / "run", 0o750)  #219 (line in Coconut source)
    os.utime(tmp_path / "src" / "a.txt", (1000000000, 1000000000))  #220 (line in Coconut source)
    os.symlink("a.txt", tmp_path / "src" / "link")  #221 (line in Coconut source)
    os.symlink("inner", tmp_path / "src" / "to_inner")  #222 (line in Coconut source)
    os.symlink("..", tmp_path / "src" / "up")  #223 (line in Coconut source)
    return tmp_path  #224 (line in Coconut source)



def _mode(path: T.Any) -> int:  #227 (line in Coconut source)
    return os.stat(path).st_mode & 0o777  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mode)  #227 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def adding(opts: T.List[ZipOption], paths: T.List[str]) -> Archive:  #230 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(addFilesToArchive(opts, emptyArchive, paths))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(adding)  #230 (line in Coconut source)


def test_add_files(files: T.Any, capsys: T.Any) -> None:  #234 (line in Coconut source)
    assert filesInArchive(adding([], ["src", "src/a.txt", "./src/a.txt"])) == [  #235 (line in Coconut source)
        "src/", "src/a.txt"]  #236 (line in Coconut source)
    assert capsys.readouterr().err == ""  #238 (line in Coconut source)
    keeping: T.List[ZipOption] = [OptRecursive(), OptPreserveSymbolicLinks()]  #239 (line in Coconut source)
    everything = [  #240 (line in Coconut source)
        "src/",  #241 (line in Coconut source)
        "src/a.txt",  #242 (line in Coconut source)
        "src/inner/",  #243 (line in Coconut source)
        "src/inner/run",  #244 (line in Coconut source)
        "src/link",  #245 (line in Coconut source)
        "src/to_inner",  #246 (line in Coconut source)
        "src/up"]  #247 (line in Coconut source)
    assert (  #249 (line in Coconut source)
        filesInArchive(adding(keeping, ["src",]))  #250 (line in Coconut source)
        == everything  #251 (line in Coconut source)
        == filesInArchive(adding(keeping, [".",])))  #252 (line in Coconut source)
    # (following links, but not one to a directory that it's in)
    followed = filesInArchive(adding([OptRecursive(),], ["src",]))  #255 (line in Coconut source)
    assert (  #256 (line in Coconut source)
        followed[:7] == everything[:6] + ["src/to_inner/run",]  #257 (line in Coconut source)
        and "src/up/src/" not in followed)  #258 (line in Coconut source)
    old = unIO(  #260 (line in Coconut source)
        addFilesToArchive([],  #261 (line in Coconut source)
            Archive([toEntry("b", 0, b""), toEntry("src/a.txt", 0, b"")]),  #263 (line in Coconut source)
            ["src/a.txt",]))  #264 (line in Coconut source)
    assert (  #267 (line in Coconut source)
        filesInArchive(old) == ["src/a.txt", "b"] and fromEntry(old.zEntries[0]) == WORK)  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_add_files)  #234 (line in Coconut source)


def test_locations(files: T.Any, capsys: T.Any) -> None:  #272 (line in Coconut source)
    assert (  #273 (line in Coconut source)
        filesInArchive(adding([OptVerbose(), OptLocation("x/y", True)], ["src/a.txt",]))  #274 (line in Coconut source)
        == ["x/y/src/a.txt",])  #275 (line in Coconut source)
    assert capsys.readouterr().err == "  adding: x/y/src/a.txt (deflated 97%)\n"  #277 (line in Coconut source)
    assert filesInArchive(adding([OptLocation("x/y", False),], ["src/a.txt",])) == [  #278 (line in Coconut source)
        "x/y/a.txt",]  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_locations)  #272 (line in Coconut source)


def test_extract(files: T.Any, capsys: T.Any) -> None:  #283 (line in Coconut source)
    opts: T.List[ZipOption] = [  #284 (line in Coconut source)
        OptRecursive(), OptPreserveSymbolicLinks(), OptDestination("out")]  #285 (line in Coconut source)
    archive = toArchive(fromArchive(adding(opts, ["src",])))  #287 (line in Coconut source)
    unIO(extractFilesFromArchive(opts, archive))  #288 (line in Coconut source)
    out = files / "out" / "src"  #289 (line in Coconut source)
    assert (out / "link").read_bytes() == WORK == (out / "a.txt").read_bytes()  #290 (line in Coconut source)
    assert (os.readlink(out / "to_inner"), os.readlink(out / "up")) == ("inner", "..")  #291 (line in Coconut source)
    assert _mode(out / "inner" / "run") == _mode(files / "src" / "inner" / "run")  #292 (line in Coconut source)
    assert os.stat(out / "a.txt").st_mtime == 1000000000  #293 (line in Coconut source)
    # again, over the files that are there, and saying so
    unIO(extractFilesFromArchive([*opts, OptVerbose()], archive))  #295 (line in Coconut source)
    said = list(map(posix, capsys.readouterr().err.splitlines()))  #296 (line in Coconut source)
    assert said[:2] == [" inflating: out/src/a.txt", "extracting: out/src/inner/run"]  #297 (line in Coconut source)
    assert said[2] == "linking out/src/link to a.txt", TYPE_CHECKING or _coconut_assert_msg('said[2] == "linking out/src/link to a.txt"', 'said[2]', said[2])  #298 (line in Coconut source)
    # without the option, links are files of what they're to
    unIO(extractFilesFromArchive([OptDestination("plain"),], archive))  #300 (line in Coconut source)
    assert (files / "plain" / "src" / "link").read_bytes() == b"a.txt"  #301 (line in Coconut source)
    assert not list(files.rglob("*.tmp"))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_extract)  #283 (line in Coconut source)


def test_read_entry(files: T.Any) -> None:  #305 (line in Coconut source)
    link = unIO(readEntry([], "src/link"))  #306 (line in Coconut source)
    assert isEntrySymbolicLink(link) and symbolicLinkEntryTarget(link) == Just("a.txt")  #307 (line in Coconut source)
    run = unIO(readEntry([], "src/inner/run"))  #308 (line in Coconut source)
    assert (  #309 (line in Coconut source)
        entryCMode(run) & 0o777 == _mode(files / "src" / "inner" / "run")  #310 (line in Coconut source)
        and symbolicLinkEntryTarget(run) == nothing)  #311 (line in Coconut source)
    unIO(writeEntry([OptDestination("out"),], run))  #313 (line in Coconut source)
    assert (files / "out" / "src" / "inner" / "run").read_bytes() == b"#!/bin/sh"  #314 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_read_entry)  #305 (line in Coconut source)


def test_damaged(files: T.Any) -> None:  #317 (line in Coconut source)
    entry = toEntry("a", 0, b"damaged")._replace(eCRC32=0xDEADBEEF)  #318 (line in Coconut source)
    (files / "a").write_bytes(b"original")  #319 (line in Coconut source)
    assert raised(lambda: unIO(writeEntry([], entry))) == CRC32Mismatch("a")  #320 (line in Coconut source)
    assert (files / "a").read_bytes() == b"original" and sorted(os.listdir(files)) == [  #321 (line in Coconut source)
        "a", "src"]  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_damaged)  #317 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def link(path: str, target: str) -> Entry:  #326 (line in Coconut source)
    return _coconut_tail_call_of(toEntry("x", 0, target.encode())._replace)(  #327 (line in Coconut source)
        eRelativePath=path,  #328 (line in Coconut source)
        eVersionMadeBy=0x0300,  #329 (line in Coconut source)
        eExternalFileAttributes=0o120777 << 16)  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(link)  #326 (line in Coconut source)


def test_unsafe_paths(tmp_path: T.Any) -> None:  #334 (line in Coconut source)
    opts: T.List[ZipOption] = [  #335 (line in Coconut source)
        OptPreserveSymbolicLinks(), OptDestination(str(tmp_path / "out"))]  #336 (line in Coconut source)

    @_coconut_tco  #339 (line in Coconut source)
    def problem(*entries: Entry) -> T.Any:  #339 (line in Coconut source)
        return _coconut_tail_call_of(raised)(  #339 (line in Coconut source)
            lambda: unIO(extractFilesFromArchive(opts, Archive(list(entries)))))  #340 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(problem, None, lambda: {"Entry": lambda: Entry, "T": lambda: T})  #339 (line in Coconut source)


    evil = [  #343 (line in Coconut source)
        toEntry("x", 0, b"")._replace(eRelativePath=path)  #344 (line in Coconut source)
        for path in ["../evil", "/absolute/evil", "a/../../b"]]  #345 (line in Coconut source)
    assert list(map(problem, evil)) == [  #347 (line in Coconut source)
        UnsafePath("../evil"), UnsafePath("/absolute/evil"), UnsafePath("a/../../b")]  #348 (line in Coconut source)
    assert (  #350 (line in Coconut source)
        raised(lambda: unIO(writeSymbolicLinkEntry(opts, link("../evil", "/tmp"))))  #351 (line in Coconut source)
        == UnsafePath("../evil"))  #352 (line in Coconut source)
    # a link that's made through another one
    (tmp_path / "outside").mkdir()  #355 (line in Coconut source)
    assert (  #356 (line in Coconut source)
        problem(link("sub", str(tmp_path / "outside")), link("sub/inner", "anywhere"))  #357 (line in Coconut source)
        == UnsafePath("sub/inner"))  #358 (line in Coconut source)
    assert os.listdir(tmp_path / "outside") == []  #360 (line in Coconut source)
    # names that only look like they go up are fine
    fine = Archive([  #362 (line in Coconut source)
            toEntry(".rc", 0, b"dot"),  #364 (line in Coconut source)
            toEntry("sub/Hello..ciao", 0, b"dots"),  #365 (line in Coconut source)
            toEntry("a/../b", 0, b"c")])  #366 (line in Coconut source)
    unIO(extractFilesFromArchive([OptDestination(str(tmp_path / "fine")),], fine))  #369 (line in Coconut source)
    # (whether going through a makes it depends on the system)
    assert {*os.listdir(tmp_path / "fine")} - {"a"} == {".rc", "b", "sub"}  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unsafe_paths)  #334 (line in Coconut source)
