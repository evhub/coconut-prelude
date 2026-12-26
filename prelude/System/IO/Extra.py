#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf97e28d1

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/System/IO/Extra.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Extra (the extra package): encodings, temporary files, and capturing
output, along with everything in System.IO.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import contextlib as _contextlib  #7 (line in Coconut source)
import io as _io  #8 (line in Coconut source)
import os as _os  #9 (line in Coconut source)
import shutil as _shutil  #10 (line in Coconut source)
import tempfile as _tempfile  #11 (line in Coconut source)

from prelude.base.classes import fmap  #13 (line in Coconut source)
from prelude.base.classes import seqM  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.io import unIO  #14 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Exception import bracket  #16 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.System.IO")  # NOQA (re-exported)  #17 (line in Coconut source)
from prelude.System.IO import *  # NOQA (re-exported)  #17 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (re-exported)  #17 (line in Coconut source)
import prelude.System.IO as _SystemIO  #18 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #21 (line in Coconut source)

@_coconut_tco  #25 (line in Coconut source)
def captureOutput(action: IO[_coconut_typevar_A_0]) -> IO[(_coconut.typing.Tuple[str, _coconut_typevar_A_0])]:  #21 (line in Coconut source)
    """
    captureOutput :: IO a -> IO (String, a)
    -- what action writes to stdout and stderr, with its result
    """  #25 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _captured(action))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(captureOutput)  #21 (line in Coconut source)


def _captured(action: IO[T.Any]) -> (_coconut.typing.Tuple[str, T.Any]):  #29 (line in Coconut source)
    buffer = _io.StringIO()  #30 (line in Coconut source)
    with _contextlib.redirect_stdout(buffer), _contextlib.redirect_stderr(buffer):  #31 (line in Coconut source)
        x = unIO(action)  #32 (line in Coconut source)
    return (buffer.getvalue(), x)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_captured)  #29 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #36 (line in Coconut source)

@_coconut_tco  #39 (line in Coconut source)
def withBuffering(handle: T.Any, mode: T.Any, action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #36 (line in Coconut source)
    """
    withBuffering :: Handle -> BufferMode -> IO a -> IO a
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(  #40 (line in Coconut source)
        hGetBuffering(handle),  #41 (line in Coconut source)
        lambda old: hSetBuffering(handle, old),  #42 (line in Coconut source)
        lambda _: (seqM)(hSetBuffering(handle, mode), action))  #43 (line in Coconut source)


# Reading and writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withBuffering)  #36 (line in Coconut source)


def _write(path: str, contents: T.Any, mode: str, encoding: _coconut.typing.Optional[str]) -> Unit:  #50 (line in Coconut source)
    with open(  #51 (line in Coconut source)
        path, mode, encoding=encoding, newline=None if encoding is None else ""  #52 (line in Coconut source)
        ) as file:  #53 (line in Coconut source)
        file.write(contents)  #54 (line in Coconut source)
    return ()  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #50 (line in Coconut source)


def _read(path: str, mode: str, encoding: _coconut.typing.Optional[str]) -> T.Any:  #58 (line in Coconut source)
    with open(  #59 (line in Coconut source)
        path, mode, encoding=encoding, newline=None if encoding is None else ""  #60 (line in Coconut source)
        ) as file:  #61 (line in Coconut source)
        return file.read()  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def readFileEncoding(encoding: TextEncoding, path: str) -> IO[str]:  #65 (line in Coconut source)
    """
    readFileEncoding :: TextEncoding -> FilePath -> IO String
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(withFile)(path, ReadMode(), lambda h: (seqM)(hSetEncoding(h, encoding), hGetContents_(h)))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFileEncoding)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def writeFileEncoding(encoding: TextEncoding, path: str, contents: str) -> IO[Unit]:  #72 (line in Coconut source)
    """
    writeFileEncoding :: TextEncoding -> FilePath -> String -> IO ()
    """  #75 (line in Coconut source)
    return _coconut_tail_call_of(withFile)(  #76 (line in Coconut source)
        path, WriteMode(), lambda h: (seqM)(hSetEncoding(h, encoding), hPutStr(h, contents)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFileEncoding)  #72 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def readFileUTF8(path: str) -> IO[str]:  #81 (line in Coconut source)
    """
    readFileUTF8 :: FilePath -> IO String
    """  #84 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read(path, "r", "utf-8"))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFileUTF8)  #81 (line in Coconut source)


@_coconut_tco  #88 (line in Coconut source)
def writeFileUTF8(path: str, contents: str) -> IO[Unit]:  #88 (line in Coconut source)
    """
    writeFileUTF8 :: FilePath -> String -> IO ()
    """  #91 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(path, contents, "w", "utf-8"))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFileUTF8)  #88 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def readFileBinary(path: str) -> IO[str]:  #95 (line in Coconut source)
    """
    readFileBinary :: FilePath -> IO String
    -- each byte as a character
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read(path, "r", "latin-1"))  #100 (line in Coconut source)


# (the prelude always reads whole files, as these do)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFileBinary)  #95 (line in Coconut source)


readFileEncoding_ = readFileEncoding  #104 (line in Coconut source)
readFileUTF8_ = readFileUTF8  #105 (line in Coconut source)
readFileBinary_ = readFileBinary  #106 (line in Coconut source)


@_coconut_tco  #109 (line in Coconut source)
def writeFileBinary(path: str, contents: str) -> IO[Unit]:  #109 (line in Coconut source)
    """
    writeFileBinary :: FilePath -> String -> IO ()
    """  #112 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _write(path, contents, "w", "latin-1"))  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFileBinary)  #109 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def fileEq(path1: str, path2: str) -> IO[bool]:  #116 (line in Coconut source)
    """
    fileEq :: FilePath -> FilePath -> IO Bool
    -- whether two files have the same contents
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _read(path1, "rb", None) == _read(path2, "rb", None))  #121 (line in Coconut source)


# Temporary files:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fileEq)  #116 (line in Coconut source)


def _new_file(parent: _coconut.typing.Optional[str]=None) -> str:  #127 (line in Coconut source)
    handle, path = _tempfile.mkstemp(dir=parent)  #128 (line in Coconut source)
    _os.close(handle)  #129 (line in Coconut source)
    return path  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_new_file)  #127 (line in Coconut source)


def _remove_file(path: str) -> Unit:  #133 (line in Coconut source)
    with _contextlib.suppress(FileNotFoundError):  #134 (line in Coconut source)
        _os.remove(path)  #135 (line in Coconut source)
    return ()  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_file)  #133 (line in Coconut source)


def _remove_dir(path: str) -> Unit:  #139 (line in Coconut source)
    _shutil.rmtree(path, ignore_errors=True)  #140 (line in Coconut source)
    return ()  #141 (line in Coconut source)


#: newTempFile :: IO (FilePath, IO ())
#: -- a new empty file, and an action to delete it
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_remove_dir)  #139 (line in Coconut source)


newTempFile: IO[(_coconut.typing.Tuple[str, IO[Unit]])] = (fmap)(  #146 (line in Coconut source)
    lambda path: (path, IO(lambda: _remove_file(path))),  #147 (line in Coconut source)
    IO(_new_file))  #146 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #146 (line in Coconut source)

#: newTempDir :: IO (FilePath, IO ())
newTempDir: IO[(_coconut.typing.Tuple[str, IO[Unit]])] = (fmap)(  #151 (line in Coconut source)
    lambda path: (path, IO(lambda: _remove_dir(path))),  #152 (line in Coconut source)
    IO(_tempfile.mkdtemp))  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)


@_coconut_tco  #156 (line in Coconut source)
def newTempFileWithin(parent: str) -> IO[(_coconut.typing.Tuple[str, IO[Unit]])]:  #156 (line in Coconut source)
    """
    newTempFileWithin :: FilePath -> IO (FilePath, IO ())
    -- newTempFile, in a directory
    """  #160 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(lambda path: (path, IO(lambda: _remove_file(path))), IO(lambda: _new_file(parent)))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTempFileWithin)  #156 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def newTempDirWithin(parent: str) -> IO[(_coconut.typing.Tuple[str, IO[Unit]])]:  #164 (line in Coconut source)
    """
    newTempDirWithin :: FilePath -> IO (FilePath, IO ())
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of((fmap))(  #168 (line in Coconut source)
        lambda path: (path, IO(lambda: _remove_dir(path))),  #169 (line in Coconut source)
        IO(lambda: _tempfile.mkdtemp(dir=parent)))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(newTempDirWithin)  #164 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #173 (line in Coconut source)

@_coconut_tco  #177 (line in Coconut source)
def withTempFile(func: _coconut.typing.Callable[[str], IO[_coconut_typevar_A_2]]) -> IO[_coconut_typevar_A_2]:  #173 (line in Coconut source)
    """
    withTempFile :: (FilePath -> IO a) -> IO a
    -- runs func on a new empty file, and then deletes it
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(newTempFile, (_coconut.operator.itemgetter((1))), _coconut_base_compose((_coconut.operator.itemgetter((0))), (func, 0, False)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempFile)  #173 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #181 (line in Coconut source)

@_coconut_tco  #185 (line in Coconut source)
def withTempDir(func: _coconut.typing.Callable[[str], IO[_coconut_typevar_A_3]]) -> IO[_coconut_typevar_A_3]:  #181 (line in Coconut source)
    """
    withTempDir :: (FilePath -> IO a) -> IO a
    -- runs func on a new empty directory, and then deletes it
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(bracket)(newTempDir, (_coconut.operator.itemgetter((1))), _coconut_base_compose((_coconut.operator.itemgetter((0))), (func, 0, False)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withTempDir)  #181 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "captureOutput",  #190 (line in Coconut source)
    "withBuffering",  #191 (line in Coconut source)
    "readFileEncoding",  #192 (line in Coconut source)
    "writeFileEncoding",  #193 (line in Coconut source)
    "readFileUTF8",  #194 (line in Coconut source)
    "writeFileUTF8",  #195 (line in Coconut source)
    "readFileBinary",  #196 (line in Coconut source)
    "readFileEncoding_",  #197 (line in Coconut source)
    "readFileUTF8_",  #198 (line in Coconut source)
    "readFileBinary_",  #199 (line in Coconut source)
    "writeFileBinary",  #200 (line in Coconut source)
    "fileEq",  #201 (line in Coconut source)
    "newTempFile",  #202 (line in Coconut source)
    "newTempDir",  #203 (line in Coconut source)
    "newTempFileWithin",  #204 (line in Coconut source)
    "newTempDirWithin",  #205 (line in Coconut source)
    "withTempFile",  #206 (line in Coconut source)
    "withTempDir"]  #207 (line in Coconut source)
__all__.extend(_SystemIO.__all__)  # NOQA (re-exported; pyright reads this form)  #209 (line in Coconut source)
