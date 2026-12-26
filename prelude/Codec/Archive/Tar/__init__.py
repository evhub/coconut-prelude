#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6b33f6cc

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../../prelude-source/Codec/Archive/Tar/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Codec.Archive.Tar (the tar package): reading and writing tar archives.

    await create("backup.tar", ".", ["src", "README.md"])
    await extract("restored", "backup.tar")

An archive is a sequence of entries, which are read lazily, so it can be
listed or searched without unpacking it:

    import prelude.Codec.Archive.Tar as Tar

    archive = await readFile("backup.tar")    # from Data.ByteString
    [Tar.entryPath(entry) for entry in Tar.read(archive)]

Going over entries raises an error if there is one; Next, Done, and Fail are
for handling it as a value. It works with the compression of
Codec.Compression.GZip:

    writeFile("backup.tar.gz", GZip.compress(Tar.write(await Tar.pack(".", ["src"]))))
    await Tar.unpack("restored", Tar.read(GZip.decompress(await readFile("backup.tar.gz"))))

unpack and extract don't write outside of the directory they're given, even
through links in the archive. To also check that everything is in one
directory of its own:

    Tar.unpackAndCheck(
        entry => checkEntryTarbomb("src", entry) <|> checkEntrySecurity(entry),
        ".",
        Tar.read(archive),
    )

Codec.Archive.Tar.Entry has more of what's in an entry, Check other checks,
and Index a way to read just one file of a large archive. The type of entries
is Entry in the Entry module, and isn't here since it has the module's name.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #37 (line in Coconut source)
    import typing as T  #37 (line in Coconut source)
else:  #37 (line in Coconut source)
    try:  #37 (line in Coconut source)
        T = _coconut.typing  #37 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #37 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #37 (line in Coconut source)

from prelude.base.classes import seqM  #39 (line in Coconut source)
from prelude.base.io import IO  #40 (line in Coconut source)
from prelude.base.io import Unit  #40 (line in Coconut source)
from prelude.base.types import nothing  #41 (line in Coconut source)
from prelude.Codec.Archive.Tar.Check import checkEntrySecurity  #42 (line in Coconut source)
from prelude.Codec.Archive.Tar.Index import hSeekEndEntryOffset  #43 (line in Coconut source)
from prelude.System.IO import ReadWriteMode  #44 (line in Coconut source)
from prelude.System.IO import withBinaryFile  #44 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import DecodeLongNamesError  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import NoLinkEntryAfterTypeKEntry  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import TwoTypeKEntries  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import TwoTypeLEntries  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import decodeLongNames  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Codec.Archive.Tar.LongNames import encodeLongNames  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Codec.Archive.Tar.Pack import pack  # NOQA (re-exported)  #53 (line in Coconut source)
from prelude.Codec.Archive.Tar.Pack import packAndCheck  # NOQA (re-exported)  #53 (line in Coconut source)
from prelude.Codec.Archive.Tar.Pack import pack_  # NOQA (re-exported)  #53 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import BadTrailer  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import ChecksumIncorrect  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import FormatError  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import HeaderBadNumericEncoding  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import NotTarFormat  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import ShortTrailer  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import TrailingJunk  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import TruncatedArchive  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import UnrecognisedTarFormat  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Read import read  # NOQA (re-exported)  #58 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import BlockDevice  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import CharacterDevice  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Directory  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Done  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Entries  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import EntryContent  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Fail  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntries  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntry  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import GenEntryContent  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import HardLink  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NamedPipe  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import Next  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import NormalFile  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import OtherEntryType  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import SymbolicLink  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import entryPath  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import foldEntries  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import foldlEntries  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import mapEntries  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import mapEntriesNoFail  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Types import unfoldEntries  # NOQA (re-exported)  #70 (line in Coconut source)
from prelude.Codec.Archive.Tar.Unpack import unpack  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Codec.Archive.Tar.Unpack import unpackAndCheck  # NOQA (re-exported)  #94 (line in Coconut source)
from prelude.Codec.Archive.Tar.Write import write  # NOQA (re-exported)  #98 (line in Coconut source)
from prelude.Codec.Archive.Tar.Write import writeEntry  # NOQA (re-exported)  #98 (line in Coconut source)
from prelude.Codec.Archive.Tar.Write import writeEntry_  # NOQA (re-exported)  #98 (line in Coconut source)
from prelude.Codec.Archive.Tar.Write import writeTrailer  # NOQA (re-exported)  #98 (line in Coconut source)
from prelude.Codec.Archive.Tar.Write import write_  # NOQA (re-exported)  #98 (line in Coconut source)


# (these are used again below, under their own names)
import prelude.Codec.Archive.Tar.Pack as _Pack  #108 (line in Coconut source)
import prelude.Codec.Archive.Tar.Read as _Read  #109 (line in Coconut source)
import prelude.Codec.Archive.Tar.Unpack as _Unpack  #110 (line in Coconut source)
import prelude.Codec.Archive.Tar.Write as _Write  #111 (line in Coconut source)


def _write_all(file: T.Any, base: str, paths: _coconut.typing.Iterable[str]) -> Unit:  #114 (line in Coconut source)
    """Writes files' entries, reading each of them only when it's written."""  #115 (line in Coconut source)
    entries = _Pack.packEach(_Pack.readFile, const(nothing), base, paths)  #116 (line in Coconut source)
    file.writelines(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: map(_Write.writeEntry, entries), lambda: [_Write.writeTrailer,]))))  #117 (line in Coconut source)
    return ()  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_all)  #114 (line in Coconut source)


def _create(tar: str, base: str, paths: _coconut.typing.Iterable[str]) -> Unit:  #121 (line in Coconut source)
    with open(tar, "wb") as file:  #122 (line in Coconut source)
        return _write_all(file, base, paths)  #123 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_create)  #121 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def create(tar: str, base: str, paths: _coconut.typing.Iterable[str]) -> IO[Unit]:  #126 (line in Coconut source)
    """
    create :: FilePath -> FilePath -> [FilePath] -> IO ()
    -- writes an archive, of files and directories whose paths are relative to
    --  base (and what's in the directories)
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _create(tar, base, paths))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(create)  #126 (line in Coconut source)


def _extract(base: str, tar: str) -> Unit:  #135 (line in Coconut source)
    with open(tar, "rb") as file:  #136 (line in Coconut source)
        return _Unpack.unpackEach(  #137 (line in Coconut source)
            True, checkEntrySecurity, base, _Read.readFrom(_coconut_partial(_Read.takeFrom, file)))  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_extract)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def extract(base: str, tar: str) -> IO[Unit]:  #142 (line in Coconut source)
    """
    extract :: FilePath -> FilePath -> IO ()
    -- unpacks an archive in a directory. (Raises a FormatError if it isn't an
    --  archive, or a FileNameError if it would write outside of base)
    """  #147 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _extract(base, tar))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(extract)  #142 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def append(tar: str, base: str, paths: _coconut.typing.Iterable[str]) -> IO[Unit]:  #151 (line in Coconut source)
    """
    append :: FilePath -> FilePath -> [FilePath] -> IO ()
    -- adds files to the end of an archive, or makes it if there isn't one
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(withBinaryFile)(  #156 (line in Coconut source)
        tar,  #157 (line in Coconut source)
        ReadWriteMode(),  #158 (line in Coconut source)
        lambda file: (seqM)(hSeekEndEntryOffset(file, nothing), IO(  #159 (line in Coconut source)
            lambda: _write_all(file, base, paths))))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(append)  #151 (line in Coconut source)


__all__ = [  #165 (line in Coconut source)
    "create",  #166 (line in Coconut source)
    "extract",  #167 (line in Coconut source)
    "append",  #168 (line in Coconut source)
    "encodeLongNames",  #169 (line in Coconut source)
    "decodeLongNames",  #170 (line in Coconut source)
    "DecodeLongNamesError",  #171 (line in Coconut source)
    "TwoTypeKEntries",  #172 (line in Coconut source)
    "TwoTypeLEntries",  #173 (line in Coconut source)
    "NoLinkEntryAfterTypeKEntry",  #174 (line in Coconut source)
    "pack",  #175 (line in Coconut source)
    "pack_",  #176 (line in Coconut source)
    "packAndCheck",  #177 (line in Coconut source)
    "read",  #178 (line in Coconut source)
    "FormatError",  #179 (line in Coconut source)
    "TruncatedArchive",  #180 (line in Coconut source)
    "ShortTrailer",  #181 (line in Coconut source)
    "BadTrailer",  #182 (line in Coconut source)
    "TrailingJunk",  #183 (line in Coconut source)
    "ChecksumIncorrect",  #184 (line in Coconut source)
    "NotTarFormat",  #185 (line in Coconut source)
    "UnrecognisedTarFormat",  #186 (line in Coconut source)
    "HeaderBadNumericEncoding",  #187 (line in Coconut source)
    "GenEntry",  #188 (line in Coconut source)
    "entryPath",  #189 (line in Coconut source)
    "GenEntryContent",  #190 (line in Coconut source)
    "EntryContent",  #191 (line in Coconut source)
    "NormalFile",  #192 (line in Coconut source)
    "Directory",  #193 (line in Coconut source)
    "SymbolicLink",  #194 (line in Coconut source)
    "HardLink",  #195 (line in Coconut source)
    "CharacterDevice",  #196 (line in Coconut source)
    "BlockDevice",  #197 (line in Coconut source)
    "NamedPipe",  #198 (line in Coconut source)
    "OtherEntryType",  #199 (line in Coconut source)
    "GenEntries",  #200 (line in Coconut source)
    "Entries",  #201 (line in Coconut source)
    "Next",  #202 (line in Coconut source)
    "Done",  #203 (line in Coconut source)
    "Fail",  #204 (line in Coconut source)
    "mapEntries",  #205 (line in Coconut source)
    "mapEntriesNoFail",  #206 (line in Coconut source)
    "foldEntries",  #207 (line in Coconut source)
    "foldlEntries",  #208 (line in Coconut source)
    "unfoldEntries",  #209 (line in Coconut source)
    "unpack",  #210 (line in Coconut source)
    "unpackAndCheck",  #211 (line in Coconut source)
    "write",  #212 (line in Coconut source)
    "writeEntry",  #213 (line in Coconut source)
    "write_",  #214 (line in Coconut source)
    "writeEntry_",  #215 (line in Coconut source)
    "writeTrailer"]  #216 (line in Coconut source)
