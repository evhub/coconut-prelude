#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xff147f3d

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_handles.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for System.IO's handle operations."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
import io  #4 (line in Coconut source)
import os  #5 (line in Coconut source)
import subprocess  #6 (line in Coconut source)
import sys  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Unit  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude import do  #9 (line in Coconut source)
from prelude import show  #9 (line in Coconut source)
from prelude.System.IO import AbsoluteSeek  #10 (line in Coconut source)
from prelude.System.IO import RelativeSeek  #10 (line in Coconut source)
from prelude.System.IO import SeekFromEnd  #10 (line in Coconut source)
from prelude.System.IO import ReadMode  #10 (line in Coconut source)
from prelude.System.IO import WriteMode  #10 (line in Coconut source)
from prelude.System.IO import ReadWriteMode  #10 (line in Coconut source)
from prelude.System.IO import NoBuffering  #10 (line in Coconut source)
from prelude.System.IO import LineBuffering  #10 (line in Coconut source)
from prelude.System.IO import BlockBuffering  #10 (line in Coconut source)
from prelude.System.IO import TextEncoding  #10 (line in Coconut source)
from prelude.System.IO import NewlineMode  #10 (line in Coconut source)
from prelude.System.IO import LF  #10 (line in Coconut source)
from prelude.System.IO import CRLF  #10 (line in Coconut source)
from prelude.System.IO import latin1  #10 (line in Coconut source)
from prelude.System.IO import utf8  #10 (line in Coconut source)
from prelude.System.IO import utf8_bom  #10 (line in Coconut source)
from prelude.System.IO import utf16le  #10 (line in Coconut source)
from prelude.System.IO import mkTextEncoding  #10 (line in Coconut source)
from prelude.System.IO import universalNewlineMode  #10 (line in Coconut source)
from prelude.System.IO import noNewlineTranslation  #10 (line in Coconut source)
from prelude.System.IO import getChar  #10 (line in Coconut source)
from prelude.System.IO import getLine  #10 (line in Coconut source)
from prelude.System.IO import getContents  #10 (line in Coconut source)
from prelude.System.IO import isEOF  #10 (line in Coconut source)
from prelude.System.IO import readFile  #10 (line in Coconut source)
from prelude.System.IO import writeFile  #10 (line in Coconut source)
from prelude.System.IO import openFile  #10 (line in Coconut source)
from prelude.System.IO import openTempFile  #10 (line in Coconut source)
from prelude.System.IO import openBinaryTempFile  #10 (line in Coconut source)
from prelude.System.IO import withFile  #10 (line in Coconut source)
from prelude.System.IO import withBinaryFile  #10 (line in Coconut source)
from prelude.System.IO import hClose  #10 (line in Coconut source)
from prelude.System.IO import hFileSize  #10 (line in Coconut source)
from prelude.System.IO import hFlush  #10 (line in Coconut source)
from prelude.System.IO import hGetBuffering  #10 (line in Coconut source)
from prelude.System.IO import hGetChar  #10 (line in Coconut source)
from prelude.System.IO import hGetContents  #10 (line in Coconut source)
from prelude.System.IO import hGetEncoding  #10 (line in Coconut source)
from prelude.System.IO import hGetLine  #10 (line in Coconut source)
from prelude.System.IO import hGetPosn  #10 (line in Coconut source)
from prelude.System.IO import hIsClosed  #10 (line in Coconut source)
from prelude.System.IO import hIsEOF  #10 (line in Coconut source)
from prelude.System.IO import hIsOpen  #10 (line in Coconut source)
from prelude.System.IO import hIsReadable  #10 (line in Coconut source)
from prelude.System.IO import hIsSeekable  #10 (line in Coconut source)
from prelude.System.IO import hIsTerminalDevice  #10 (line in Coconut source)
from prelude.System.IO import hIsWritable  #10 (line in Coconut source)
from prelude.System.IO import hLookAhead  #10 (line in Coconut source)
from prelude.System.IO import hPutStr  #10 (line in Coconut source)
from prelude.System.IO import hReady  #10 (line in Coconut source)
from prelude.System.IO import hSeek  #10 (line in Coconut source)
from prelude.System.IO import hSetBinaryMode  #10 (line in Coconut source)
from prelude.System.IO import hSetBuffering  #10 (line in Coconut source)
from prelude.System.IO import hSetEncoding  #10 (line in Coconut source)
from prelude.System.IO import hSetFileSize  #10 (line in Coconut source)
from prelude.System.IO import hSetNewlineMode  #10 (line in Coconut source)
from prelude.System.IO import hSetPosn  #10 (line in Coconut source)
from prelude.System.IO import hShow  #10 (line in Coconut source)
from prelude.System.IO import hTell  #10 (line in Coconut source)
from prelude.System.IO import hWaitForInput  #10 (line in Coconut source)
from prelude.System.IO.Error import isEOFError  #72 (line in Coconut source)
from prelude.System.IO.Error import isIllegalOperation  #72 (line in Coconut source)
from prelude.System.IO.Error import ioeGetErrorType  #72 (line in Coconut source)
from prelude.base.ioerror import InvalidArgument  #73 (line in Coconut source)
from prelude.base.ioerror import UnsupportedOperation  #73 (line in Coconut source)
from prelude.tests.helpers import raised  #74 (line in Coconut source)


@_coconut_tco  # type: ignore  #77 (line in Coconut source)
def error_type(action: IO[T.Any]) -> T.Any:  # type: ignore  #77 (line in Coconut source)
    return _coconut_tail_call_of((ioeGetErrorType))(raised(_coconut_implicit_lambda(lambda _=None: unIO(action))))  # type: ignore  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(error_type)  # type: ignore  #77 (line in Coconut source)


def test_read_write_mode_creates(tmp_path):  #80 (line in Coconut source)
    path = str(tmp_path / "new")  #81 (line in Coconut source)
    unIO(withFile(path, ReadWriteMode(), _coconut_complex_partial(hPutStr, {1: "hello"}, 2, ())))  #82 (line in Coconut source)
    assert unIO(withFile(path, ReadWriteMode(), hGetLine)) == "hello"  #83 (line in Coconut source)



def test_seeking(tmp_path: T.Any) -> None:  #86 (line in Coconut source)
    path = str(tmp_path / "f.txt")  #87 (line in Coconut source)
    unIO(writeFile(path, "hello world\n"))  #88 (line in Coconut source)

    @do  #90 (line in Coconut source)
    async def read_around(h: T.Any) -> IO[T.List[T.Any]]:  #91 (line in Coconut source)
        size = await hFileSize(h)  #92 (line in Coconut source)
        await hSeek(h, AbsoluteSeek(), 6)  #93 (line in Coconut source)
        world = await hGetLine(h)  #94 (line in Coconut source)
        await hSeek(h, SeekFromEnd(), -6)  #95 (line in Coconut source)
        w = await hLookAhead(h)  #96 (line in Coconut source)
        posn = await hGetPosn(h)  #97 (line in Coconut source)
        await hSeek(h, RelativeSeek(), 1)  #98 (line in Coconut source)
        o = await hGetChar(h)  #99 (line in Coconut source)
        await hSetPosn(posn)  #100 (line in Coconut source)
        pos = await hTell(h)  #101 (line in Coconut source)
        eof = await hIsEOF(h)  #102 (line in Coconut source)
        rest = await hGetContents(h)  #103 (line in Coconut source)
        at_end = await hIsEOF(h)  #104 (line in Coconut source)
        return IO.__pure__([size, world, w, o, pos, eof, rest, at_end])  #105 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_around, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #90 (line in Coconut source)


    expected = [12, "world", "w", "o", 6, False, "world\n", True]  #107 (line in Coconut source)
    assert unIO(withFile(path, ReadMode(), read_around)) == expected  #108 (line in Coconut source)
    assert (  #109 (line in Coconut source)
        error_type(withFile(path, ReadMode(), _coconut_complex_partial(hSeek, {1: AbsoluteSeek(), 2: -1}, 3, ())))  #110 (line in Coconut source)
        == InvalidArgument())  #111 (line in Coconut source)
    assert (  #113 (line in Coconut source)
        unIO(  #114 (line in Coconut source)
            withBinaryFile(  #115 (line in Coconut source)
                path,  #116 (line in Coconut source)
                ReadMode(),  #117 (line in Coconut source)
                lambda h: hSeek(h, SeekFromEnd(), -3).__bind__(lambda _: hGetContents(h))))  #118 (line in Coconut source)
        == b"ld\n")  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_seeking)  #86 (line in Coconut source)


def test_file_size(tmp_path: T.Any) -> None:  #125 (line in Coconut source)
    path = str(tmp_path / "f.txt")  #126 (line in Coconut source)
    unIO(writeFile(path, "hello world"))  #127 (line in Coconut source)
    unIO(withFile(path, ReadWriteMode(), _coconut_complex_partial(hSetFileSize, {1: 5}, 2, ())))  #128 (line in Coconut source)
    assert unIO(readFile(path)) == "hello"  #129 (line in Coconut source)
    # what's been written counts, even if it's still in the buffer
    assert (  #131 (line in Coconut source)
        unIO(  #132 (line in Coconut source)
            withFile(  #133 (line in Coconut source)
                path, WriteMode(), lambda h: hPutStr(h, "abc").__bind__(lambda _: hFileSize(h))))  #134 (line in Coconut source)
        == 3)  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_size)  #125 (line in Coconut source)


def test_handle_properties(tmp_path: T.Any) -> None:  #141 (line in Coconut source)
    path = str(tmp_path / "f.txt")  #142 (line in Coconut source)
    h = unIO(openFile(path, WriteMode()))  #143 (line in Coconut source)
    queries = [  #144 (line in Coconut source)
        hIsOpen, hIsClosed, hIsReadable, hIsWritable, hIsSeekable, hIsTerminalDevice]  #145 (line in Coconut source)
    assert [unIO(query(h)) for query in queries] == [  #147 (line in Coconut source)
        True, False, False, True, True, False]  #148 (line in Coconut source)
    assert unIO(hShow(h)) == f"{{loc={path},type=writable,buffering=block (default)}}"  #150 (line in Coconut source)
    unIO(hClose(h))  #151 (line in Coconut source)
    assert (unIO(hIsOpen(h)), unIO(hIsClosed(h))) == (False, True)  #152 (line in Coconut source)
    assert unIO(hShow(h)) == f"{{loc={path},type=closed}}"  #153 (line in Coconut source)
    # closing twice is fine, but nothing else is
    unIO(hClose(h))  #155 (line in Coconut source)
    closed_ops = [  #156 (line in Coconut source)
        hGetLine(h),  #157 (line in Coconut source)
        hGetContents(h),  #158 (line in Coconut source)
        hPutStr(h, "x"),  #159 (line in Coconut source)
        hIsEOF(h),  #160 (line in Coconut source)
        hFlush(h),  #161 (line in Coconut source)
        hTell(h),  #162 (line in Coconut source)
        hIsReadable(h)]  #163 (line in Coconut source)
    errs = [raised(_coconut_implicit_lambda(lambda _=None: unIO(op))) for op in closed_ops]  #165 (line in Coconut source)
    assert all((isIllegalOperation(err) for err in errs))  # type: ignore  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_handle_properties)  #141 (line in Coconut source)


def test_buffering(tmp_path: T.Any) -> None:  #169 (line in Coconut source)
    path = str(tmp_path / "f.txt")  #170 (line in Coconut source)

    @do  #172 (line in Coconut source)
    async def sizes(h: T.Any) -> IO[T.List[T.Any]]:  #173 (line in Coconut source)
        default = await hGetBuffering(h)  #174 (line in Coconut source)
        await hPutStr(h, "a\n")  #175 (line in Coconut source)
        blocked = await IO(lambda: os.path.getsize(path))  #176 (line in Coconut source)
        await hSetBuffering(h, LineBuffering())  #177 (line in Coconut source)
        await hPutStr(h, "b\nc")  #178 (line in Coconut source)
        await hPutStr(h, "d")  #179 (line in Coconut source)
        lined = await IO(lambda: os.path.getsize(path))  #180 (line in Coconut source)
        await hSetBuffering(h, NoBuffering())  #181 (line in Coconut source)
        await hPutStr(h, "e")  #182 (line in Coconut source)
        unbuffered = await IO(lambda: os.path.getsize(path))  #183 (line in Coconut source)
        mode = await hGetBuffering(h)  #184 (line in Coconut source)
        return IO.__pure__([default, blocked, lined >= 4, unbuffered, mode])  #185 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sizes, None, lambda: {"T": lambda: T, "IO": lambda: IO})  #172 (line in Coconut source)


    assert unIO(withFile(path, WriteMode(), sizes)) == [  #187 (line in Coconut source)
        BlockBuffering(nothing), 0, True, 7, NoBuffering()]  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_buffering)  #169 (line in Coconut source)


def test_encodings(tmp_path: T.Any) -> None:  #192 (line in Coconut source)
    path = str(tmp_path / "f.txt")  #193 (line in Coconut source)

    @_coconut_tco  #195 (line in Coconut source)
    def write_as(encoding: TextEncoding) -> bytes:  #195 (line in Coconut source)
        unIO(  #196 (line in Coconut source)
            withFile(  #197 (line in Coconut source)
                path,  #198 (line in Coconut source)
                WriteMode(),  #199 (line in Coconut source)
                lambda h: hSetEncoding(h, encoding).__bind__(lambda _: hPutStr(h, "é"))))  #200 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withBinaryFile(path, ReadMode(), hGetContents))  # type: ignore  #203 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_as, None, lambda: {"TextEncoding": lambda: TextEncoding, "bytes": lambda: bytes})  #195 (line in Coconut source)


    assert [write_as(enc) for enc in (utf8, latin1, utf16le, utf8_bom)] == [  #205 (line in Coconut source)
        b"\xc3\xa9", b"\xe9", b"\xe9\x00", b"\xef\xbb\xbf\xc3\xa9"]  #206 (line in Coconut source)
    assert unIO(withFile(path, WriteMode(), lambda h: hSetEncoding(h, utf8).__bind__(lambda _: hGetEncoding(h)))).x.codec == "utf-8"  # type: ignore  #208 (line in Coconut source)
    assert unIO(withBinaryFile(path, ReadMode(), hGetEncoding)) == nothing  #209 (line in Coconut source)
    ascii_ignore = unIO(mkTextEncoding("ASCII//IGNORE"))  #210 (line in Coconut source)
    assert show(ascii_ignore) == "ASCII//IGNORE"  #211 (line in Coconut source)
    assert write_as(ascii_ignore) == b""  #212 (line in Coconut source)
    assert error_type(mkTextEncoding("no-such-encoding")) == InvalidArgument()  #213 (line in Coconut source)
    assert error_type(mkTextEncoding("UTF-8//NOPE")) == InvalidArgument()  #214 (line in Coconut source)
    assert (  #215 (line in Coconut source)
        error_type(withBinaryFile(path, ReadMode(), _coconut_complex_partial(hSetEncoding, {1: utf8}, 2, ())))  #216 (line in Coconut source)
        == UnsupportedOperation())  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_encodings)  #192 (line in Coconut source)


def test_newlines_and_binary_mode(tmp_path: T.Any) -> None:  #221 (line in Coconut source)
    path = str(tmp_path / "f.txt")  #222 (line in Coconut source)

    @_coconut_tco  #224 (line in Coconut source)
    def write_with(mode: NewlineMode) -> bytes:  #224 (line in Coconut source)
        unIO(  #225 (line in Coconut source)
            withFile(  #226 (line in Coconut source)
                path,  #227 (line in Coconut source)
                WriteMode(),  #228 (line in Coconut source)
                lambda h: hSetNewlineMode(h, mode).__bind__(lambda _: hPutStr(h, "a\nb"))))  #229 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withBinaryFile(path, ReadMode(), hGetContents))  # type: ignore  #232 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write_with, None, lambda: {"NewlineMode": lambda: NewlineMode, "bytes": lambda: bytes})  #224 (line in Coconut source)


    @_coconut_tco  #234 (line in Coconut source)
    def read_with(setup: _coconut.typing.Callable[[T.Any], IO[Unit]]) -> str:  #234 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(withFile(path, ReadMode(), lambda h: setup(h).__bind__(lambda _: hGetContents(h))))  #235 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read_with, None, lambda: {"_coconut": lambda: _coconut, "T": lambda: T, "IO": lambda: IO, "Unit": lambda: Unit, "str": lambda: str})  #234 (line in Coconut source)


    assert write_with(noNewlineTranslation) == b"a\nb"  #237 (line in Coconut source)
    assert write_with(NewlineMode(LF(), CRLF())) == b"a\r\nb"  #238 (line in Coconut source)
    assert read_with(_coconut_complex_partial(hSetNewlineMode, {1: universalNewlineMode}, 2, ())) == "a\nb"  #239 (line in Coconut source)
    assert read_with(_coconut_complex_partial(hSetNewlineMode, {1: noNewlineTranslation}, 2, ())) == "a\r\nb"  #240 (line in Coconut source)
    assert read_with(_coconut_complex_partial(hSetBinaryMode, {1: True}, 2, ())) == "a\r\nb"  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_newlines_and_binary_mode)  #221 (line in Coconut source)


def test_temp_files(tmp_path: T.Any) -> None:  #244 (line in Coconut source)
    path, h = unIO(openTempFile(str(tmp_path), "foo.ext"))  #245 (line in Coconut source)
    assert os.path.dirname(path) == str(tmp_path)  #246 (line in Coconut source)
    assert os.path.basename(path).startswith("foo") and path.endswith(".ext")  #247 (line in Coconut source)
    unIO(hPutStr(h, "text"))  #248 (line in Coconut source)
    unIO(hSeek(h, AbsoluteSeek(), 0))  #249 (line in Coconut source)
    assert unIO(hGetContents(h)) == "text"  #250 (line in Coconut source)
    unIO(hClose(h))  #251 (line in Coconut source)
    path2, h2 = unIO(openBinaryTempFile(str(tmp_path), "foo.ext"))  #252 (line in Coconut source)
    unIO(hPutStr(h2, b"\x00"))  # type: ignore  #253 (line in Coconut source)
    unIO(hClose(h2))  #254 (line in Coconut source)
    assert path2 != path and os.path.getsize(path2) == 1  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temp_files)  #244 (line in Coconut source)


def test_pipes_can_be_looked_ahead() -> None:  #258 (line in Coconut source)
    r, w = os.pipe()  #259 (line in Coconut source)
    reader, writer = os.fdopen(r), os.fdopen(w, "w")  #260 (line in Coconut source)

    @do  #262 (line in Coconut source)
    async def talk() -> IO[T.List[T.Any]]:  #263 (line in Coconut source)
        await hSetBuffering(writer, NoBuffering())  #264 (line in Coconut source)
        nothing_yet = await hReady(reader)  #265 (line in Coconut source)
        still_nothing = await hWaitForInput(reader, 10)  #266 (line in Coconut source)
        await hPutStr(writer, "ab\ncd\n")  #267 (line in Coconut source)
        ready = await hReady(reader)  #268 (line in Coconut source)
        ab = await hGetLine(reader)  #269 (line in Coconut source)
        # the second line has already been read into Python's buffer
        ready2 = await hReady(reader)  #271 (line in Coconut source)
        eof = await hIsEOF(reader)  #272 (line in Coconut source)
        c = await hLookAhead(reader)  #273 (line in Coconut source)
        cd = await hGetLine(reader)  #274 (line in Coconut source)
        done = await hReady(reader)  #275 (line in Coconut source)
        await hPutStr(writer, "\nrest")  #276 (line in Coconut source)
        newline = await hLookAhead(reader)  #277 (line in Coconut source)
        blank = await hGetLine(reader)  #278 (line in Coconut source)
        await hClose(writer)  #279 (line in Coconut source)
        r_ = await hGetChar(reader)  #280 (line in Coconut source)
        rest = await hGetContents(reader)  #281 (line in Coconut source)
        end = await hIsEOF(reader)  #282 (line in Coconut source)
        return IO.__pure__([  #283 (line in Coconut source)
                nothing_yet,  #285 (line in Coconut source)
                still_nothing,  #286 (line in Coconut source)
                ready,  #287 (line in Coconut source)
                ab,  #288 (line in Coconut source)
                ready2,  #289 (line in Coconut source)
                eof,  #290 (line in Coconut source)
                c,  #291 (line in Coconut source)
                cd,  #292 (line in Coconut source)
                done,  #293 (line in Coconut source)
                newline,  #294 (line in Coconut source)
                blank,  #295 (line in Coconut source)
                r_,  #296 (line in Coconut source)
                rest,  #297 (line in Coconut source)
                end])  #298 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"IO": lambda: IO, "T": lambda: T})  #262 (line in Coconut source)


    assert unIO(talk()) == [  #302 (line in Coconut source)
        False,  #303 (line in Coconut source)
        False,  #304 (line in Coconut source)
        True,  #305 (line in Coconut source)
        "ab",  #306 (line in Coconut source)
        True,  #307 (line in Coconut source)
        False,  #308 (line in Coconut source)
        "c",  #309 (line in Coconut source)
        "cd",  #310 (line in Coconut source)
        False,  #311 (line in Coconut source)
        "\n",  #312 (line in Coconut source)
        "",  #313 (line in Coconut source)
        "r",  #314 (line in Coconut source)
        "est",  #315 (line in Coconut source)
        True]  #316 (line in Coconut source)
    at_end = [  #318 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: unIO(op)))  #319 (line in Coconut source)
        for op in (  #320 (line in Coconut source)
            hGetLine(reader), hGetChar(reader), hLookAhead(reader), hReady(reader))]  #321 (line in Coconut source)
    assert all((isEOFError(err) for err in at_end))  # type: ignore  #324 (line in Coconut source)
    reader.close()  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pipes_can_be_looked_ahead)  #258 (line in Coconut source)


def run_program(body: str, stdin_text: str) -> str:  #328 (line in Coconut source)
    return subprocess.run([  #329 (line in Coconut source)
            sys.executable,  #331 (line in Coconut source)
            "-c",  #332 (line in Coconut source)
            "from prelude import *\nfrom prelude.System.IO import *\n" + body],  #333 (line in Coconut source)
        input=stdin_text,  #335 (line in Coconut source)
        capture_output=True,  #336 (line in Coconut source)
        text=True,  #337 (line in Coconut source)
        check=True,  #338 (line in Coconut source)
        env={**os.environ, "PYTHONPATH": os.pathsep.join(sys.path)}  #339 (line in Coconut source)
        ).stdout  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run_program)  #328 (line in Coconut source)


def test_isEOF_on_piped_stdin() -> None:  #343 (line in Coconut source)
    # isEOF has to see the lines that are already in Python's text buffer
    loop = """
def lines_until_eof(acc):
    return isEOF.__bind__(lambda eof: pure(acc) if eof else getLine.__bind__(lambda l: lines_until_eof(acc + [l])))
unIO(print(unIO(lines_until_eof([]))))
"""  #349 (line in Coconut source)
    assert run_program(loop, "a\n\nb\nc") == '["a","","b","c"]\n'  #350 (line in Coconut source)
    assert run_program(loop, "") == "[]\n"  #351 (line in Coconut source)
    mixed = "unIO(print((unIO(getLine), unIO(isEOF), unIO(getChar), unIO(getContents))))"  #352 (line in Coconut source)
    assert run_program(mixed, "a\nbcd\n") == '("a",False,"b","cd\\n")\n'  #353 (line in Coconut source)
    # bytes can be read after isEOF, as long as no text has been
    assert run_program(  #355 (line in Coconut source)
        "import prelude.Data.ByteString as BS\nunIO(print((unIO(isEOF), unIO(BS.getLine))))",  #356 (line in Coconut source)
        "ab\n"  #357 (line in Coconut source)
        ) == '(False,"ab")\n'  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_isEOF_on_piped_stdin)  #343 (line in Coconut source)


def test_reading_past_the_end() -> None:  #361 (line in Coconut source)
    old = sys.stdin  #362 (line in Coconut source)
    try:  #363 (line in Coconut source)
        sys.stdin = io.StringIO("x")  # NOQA (standing in for the real stdin)  #364 (line in Coconut source)
        assert unIO(getChar) == "x"  #365 (line in Coconut source)
        assert isEOFError(raised(_coconut_implicit_lambda(lambda _=None: unIO(getChar))))  # type: ignore  #366 (line in Coconut source)
        assert isEOFError(raised(_coconut_implicit_lambda(lambda _=None: unIO(getLine))))  # type: ignore  #367 (line in Coconut source)
        assert unIO(getContents) == ""  #368 (line in Coconut source)
        assert unIO(isEOF)  #369 (line in Coconut source)
    finally:  #370 (line in Coconut source)
        sys.stdin = old  # NOQA (standing in for the real stdin)  #371 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reading_past_the_end)  #361 (line in Coconut source)
