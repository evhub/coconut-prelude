#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8c66572c

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/WaiAppStatic/Storage/Filesystem.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
WaiAppStatic.Storage.Filesystem (the wai-app-static package): the files in a
folder.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import base64 as _base64  #6 (line in Coconut source)
import hashlib as _hashlib  #7 (line in Coconut source)
import os as _os  #8 (line in Coconut source)
import stat as _stat  #9 (line in Coconut source)

from prelude.base.classes import fmap  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #14 (line in Coconut source)
from prelude.Network.Mime import defaultMimeLookup  #15 (line in Coconut source)
from prelude.Network.Wai import responseFile  #16 (line in Coconut source)
from prelude.WaiAppStatic.Listing import defaultListing  #17 (line in Coconut source)
from prelude.WaiAppStatic.Types import File  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import Folder  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import LookupResult  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRFile  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRFolder  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import LRNotFound  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import MaxAgeForever  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import NoMaxAge  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import Piece  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import Pieces  #18 (line in Coconut source)
from prelude.WaiAppStatic.Types import StaticSettings  #18 (line in Coconut source)

#: type ETagLookup = FilePath -> IO (Maybe ByteString)
#: -- a hash of what's in a file
if TYPE_CHECKING:  #34 (line in Coconut source)
    ETagLookup = _coconut.TypeAliasType("ETagLookup", '_coconut.typing.Callable[[str], IO[Maybe[bytes]]]')  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    ETagLookup = _coconut_type_alias('ETagLookup', '_coconut.typing.Callable[[str], IO[Maybe[bytes]]]', _coconut.globals())  #34 (line in Coconut source)



@_coconut_tco  #37 (line in Coconut source)
def defaultWebAppSettings(root: str) -> StaticSettings:  #37 (line in Coconut source)
    """
    defaultWebAppSettings :: FilePath -> StaticSettings
    -- for the files of a web application, whose names change if they do:
    --  browsers can keep them forever. Folders aren't served.
    """  #42 (line in Coconut source)
    return _coconut_tail_call_of(webAppSettingsWithLookup)(root, _hash_if_exists)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultWebAppSettings)  #37 (line in Coconut source)


@_coconut_tco  #46 (line in Coconut source)
def webAppSettingsWithLookup(root: str, etag_lookup: ETagLookup) -> StaticSettings:  #46 (line in Coconut source)
    """
    webAppSettingsWithLookup :: FilePath -> ETagLookup -> StaticSettings
    -- with another way to find the files' hashes, such as one that remembers them
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(StaticSettings)(  #51 (line in Coconut source)
        ssLookupFile=lambda pieces: IO(lambda: _found_file(etag_lookup, root, pieces)),  #52 (line in Coconut source)
        ssGetMimeType=_mime_type,  #53 (line in Coconut source)
        ssIndices=[],  #54 (line in Coconut source)
        ssListing=nothing,  #55 (line in Coconut source)
        ssMaxAge=MaxAgeForever(),  #56 (line in Coconut source)
        ssMkRedirect=defaultMkRedirect,  #57 (line in Coconut source)
        ssUseHash=True)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(webAppSettingsWithLookup)  #46 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def defaultFileServerSettings(root: str) -> StaticSettings:  #62 (line in Coconut source)
    """
    defaultFileServerSettings :: FilePath -> StaticSettings
    -- for a folder of any files: browsers ask whether they've changed, and
    --  folders show their index.html, or what's in them
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(StaticSettings)(  #68 (line in Coconut source)
        ssLookupFile=lambda pieces: IO(lambda: _found(_hash_if_exists, root, pieces)),  #69 (line in Coconut source)
        ssGetMimeType=_mime_type,  #70 (line in Coconut source)
        ssIndices=[Piece("index.html"), Piece("index.htm")],  #71 (line in Coconut source)
        ssListing=Just(defaultListing),  #72 (line in Coconut source)
        ssMaxAge=NoMaxAge(),  #73 (line in Coconut source)
        ssMkRedirect=defaultMkRedirect)  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultFileServerSettings)  #62 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def _mime_type(file: File) -> IO[bytes]:  #78 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: defaultMimeLookup(file.fileName.name))  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mime_type)  #78 (line in Coconut source)


def defaultMkRedirect(pieces: Pieces, new_path: bytes) -> bytes:  #81 (line in Coconut source)
    """
    defaultMkRedirect :: Pieces -> ByteString -> ByteString
    -- relative to the path that was asked for, so that it doesn't matter where
    --  the application is
    """  #86 (line in Coconut source)
    return b"../" * (len(pieces) - 1) + new_path.removeprefix(b"/") or b"."  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMkRedirect)  #81 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _path_of(root: str, pieces: Pieces) -> str:  #90 (line in Coconut source)
    return _coconut_tail_call_of(_os.path.join)(  #90 (line in Coconut source)
        root, *(piece.name for piece in pieces))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_path_of)  #90 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _name_of(pieces: Pieces) -> Piece:  #95 (line in Coconut source)
    if pieces:  #95 (line in Coconut source)
        return pieces[-1]  #95 (line in Coconut source)
    return _coconut_tail_call_of(Piece)("")  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_name_of)  #95 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def _found_file(etag_lookup: ETagLookup, root: str, pieces: Pieces) -> LookupResult:  #98 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #99 (line in Coconut source)
        LRNotFound(),  #100 (line in Coconut source)
        LRFile,  #101 (line in Coconut source)
        _file_at(etag_lookup, _path_of(root, pieces), _name_of(pieces)))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found_file)  #98 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _file_at(etag_lookup: ETagLookup, path: str, name: Piece) -> Maybe[File]:  #106 (line in Coconut source)
    """The file at a path, if that's what's there."""  #107 (line in Coconut source)
    info = safe_call(_os.stat, path).handle((OSError, ValueError), const(None)).unwrap()  #108 (line in Coconut source)
    if info is None or not _stat.S_ISREG(info.st_mode):  #109 (line in Coconut source)
        return nothing  #109 (line in Coconut source)
    return _coconut_tail_call_of(Just)(  #109 (line in Coconut source)
        File(  #110 (line in Coconut source)
            info.st_size,  #111 (line in Coconut source)
            lambda status, headers: responseFile(status, headers, path),  #112 (line in Coconut source)
            name,  #113 (line in Coconut source)
            etag_lookup(path),  #114 (line in Coconut source)
            Just(int(info.st_mtime))))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_file_at)  #106 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _found(etag_lookup: ETagLookup, root: str, pieces: Pieces) -> LookupResult:  #120 (line in Coconut source)
    """The file or folder at a path."""  #121 (line in Coconut source)
    path = _path_of(root, pieces)  #122 (line in Coconut source)
    if not _os.path.isdir(path):  #123 (line in Coconut source)
        return _coconut_tail_call_of(_found_file)(etag_lookup, root, pieces)  #124 (line in Coconut source)

    @_coconut_tco  #126 (line in Coconut source)
    def entry(name: str) -> Maybe[Either[Piece, File]]:  #126 (line in Coconut source)
        if _os.path.isdir(_os.path.join(path, name)):  #127 (line in Coconut source)
            return _coconut_tail_call_of(Just)(Left(Piece(name)))  #127 (line in Coconut source)
        return _coconut_tail_call_of(fmap)(Right, _file_at(etag_lookup, _os.path.join(path, name), Piece(name)))  #128 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(entry, None, lambda: {"str": lambda: str, "Maybe": lambda: Maybe, "Either": lambda: Either, "Piece": lambda: Piece, "File": lambda: File})  #126 (line in Coconut source)


    entries = [entry(name) for name in _os.listdir(path) if not name.startswith(".")]  #131 (line in Coconut source)
    return _coconut_tail_call_of(LRFolder)(Folder([*catMaybes(entries),]))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_found)  #120 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def hashOf(contents: bytes) -> bytes:  #135 (line in Coconut source)
    """The MD5 of some bytes, in base 64."""  #136 (line in Coconut source)
    return _coconut_tail_call_of((_base64.b64encode))(_hashlib.md5(contents, usedforsecurity=False).digest())  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashOf)  #135 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _hash_if_exists(path: str) -> IO[Maybe[bytes]]:  #140 (line in Coconut source)
    def hashed() -> Maybe[bytes]:  #141 (line in Coconut source)
        with open(path, "rb") as file:  #142 (line in Coconut source)
            return Just(hashOf(file.read()))  #143 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(hashed, None, lambda: {"Maybe": lambda: Maybe, "bytes": lambda: bytes})  #141 (line in Coconut source)


    return _coconut_tail_call_of(IO)(lambda: safe_call(hashed).handle(OSError, const(nothing)).unwrap())  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hash_if_exists)  #140 (line in Coconut source)


__all__ = [  #148 (line in Coconut source)
    "ETagLookup",  #149 (line in Coconut source)
    "defaultWebAppSettings",  #150 (line in Coconut source)
    "defaultFileServerSettings",  #151 (line in Coconut source)
    "webAppSettingsWithLookup"]  #152 (line in Coconut source)
