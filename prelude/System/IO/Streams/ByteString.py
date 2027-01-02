#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x96ca9bbd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/System/IO/Streams/ByteString.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.ByteString (the io-streams package): streams of bytes, in
pieces of any sizes.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



import time as _time  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.classes import bind  #9 (line in Coconut source)
from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import error  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Control.Exception import throwIO  #12 (line in Coconut source)
from prelude.Control.Monad import unless  #13 (line in Coconut source)
from prelude.Control.Monad import when  #13 (line in Coconut source)
from prelude.Data.ByteString.Char8 import break_  #14 (line in Coconut source)
from prelude.Data.ByteString.Char8 import span  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #15 (line in Coconut source)
from prelude.Data.IORef import newIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #15 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import filter  #16 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import intersperse  #16 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import outputFoldM  #16 (line in Coconut source)
from prelude.System.IO.Streams.Internal import InputStream  #17 (line in Coconut source)
from prelude.System.IO.Streams.Internal import OutputStream  #17 (line in Coconut source)
from prelude.System.IO.Streams.Internal import _reading  #17 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeInputStream  #17 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeOutputStream  #17 (line in Coconut source)
from prelude.System.IO.Streams.Internal import unRead  #17 (line in Coconut source)
from prelude.System.IO.Streams.Internal import write  #17 (line in Coconut source)
from prelude.System.IO.Streams.List import fromList  #20 (line in Coconut source)
from prelude.System.IO.Streams.List import writeList  #20 (line in Coconut source)


# Exceptions:


class TooManyBytesReadException(Exception):  #26 (line in Coconut source)
    """data TooManyBytesReadException"""  #27 (line in Coconut source)

    def __str__(self) -> str:  #29 (line in Coconut source)
        return "Too many bytes read"  #29 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #29 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #29 (line in Coconut source)

class TooFewBytesWrittenException(Exception):  #32 (line in Coconut source)
    """data TooFewBytesWrittenException"""  #33 (line in Coconut source)

    def __str__(self) -> str:  #35 (line in Coconut source)
        return "Too few bytes written"  #35 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #35 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #35 (line in Coconut source)

class TooManyBytesWrittenException(Exception):  #38 (line in Coconut source)
    """data TooManyBytesWrittenException"""  #39 (line in Coconut source)

    def __str__(self) -> str:  #41 (line in Coconut source)
        return "Too many bytes written"  #41 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #41 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #41 (line in Coconut source)

class ReadTooShortException(Exception):  #44 (line in Coconut source)
    """data ReadTooShortException -- with how many bytes there should have been"""  #45 (line in Coconut source)

    def __str__(self) -> str:  #47 (line in Coconut source)
        return f"Short read, expected {self.args[0]} bytes"  #47 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #47 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #47 (line in Coconut source)

class RateTooSlowException(Exception):  #50 (line in Coconut source)
    """data RateTooSlowException"""  #51 (line in Coconut source)

    def __str__(self) -> str:  #53 (line in Coconut source)
        return "Input rate too slow"  #53 (line in Coconut source)


    # From and to bytes:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #53 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #53 (line in Coconut source)

@_coconut_tco  #59 (line in Coconut source)
def fromByteString(bs: bytes) -> IO[InputStream[bytes]]:  #59 (line in Coconut source)
    """
    fromByteString :: ByteString -> IO (InputStream ByteString)
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(fromList)([bs,])  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromByteString)  #59 (line in Coconut source)


_chunk_size = 32752  #66 (line in Coconut source)


@_coconut_tco  #69 (line in Coconut source)
def fromLazyByteString(bs: bytes) -> IO[InputStream[bytes]]:  #69 (line in Coconut source)
    """
    fromLazyByteString :: ByteString -> IO (InputStream ByteString)
    -- in pieces
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(fromList)(_pieces(bs))  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromLazyByteString)  #69 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def writeLazyByteString(bs: bytes, stream: OutputStream[bytes]) -> IO[Unit]:  #77 (line in Coconut source)
    """
    writeLazyByteString :: ByteString -> OutputStream ByteString -> IO ()
    -- in pieces
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(writeList)(_pieces(bs), stream)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeLazyByteString)  #77 (line in Coconut source)


def _pieces(bs: bytes) -> _coconut.typing.Iterable[bytes]:  #85 (line in Coconut source)
    return (map)(lambda i: bs[i:i + _chunk_size], range(0, len(bs), _chunk_size))  #86 (line in Coconut source)


# Counting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def countInput(stream: InputStream[bytes]) -> IO[(_coconut.typing.Tuple[InputStream[bytes], IO[int]])]:  #92 (line in Coconut source)
    """
    countInput :: InputStream ByteString -> IO (InputStream ByteString, IO Int64)
    -- an action that says how many bytes have been read
    """  #96 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(0).__fmap__)(lambda ref: (  #97 (line in Coconut source)
        InputStream(  #98 (line in Coconut source)
            _reading(  #99 (line in Coconut source)
                stream,  #100 (line in Coconut source)
                IO(lambda: nothing),  #101 (line in Coconut source)
                lambda bs: (bind)(modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: len(bs)}, 2, ()))), (lambda _: pure(Just(bs))))),  #102 (line in Coconut source)
            _coconut_partial(_put_back, ref, -1, stream)),  #104 (line in Coconut source)
        readIORef(ref)))  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countInput)  #92 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def _put_back(  #110 (line in Coconut source)
    ref: IORef[int],  #111 (line in Coconut source)
    sign: int,  #112 (line in Coconut source)
    stream: InputStream[bytes],  #113 (line in Coconut source)
    bs: bytes  #114 (line in Coconut source)
    ) -> IO[Unit]:  #115 (line in Coconut source)
    """Puts bytes back into the stream below, and counts them."""  #116 (line in Coconut source)
    return _coconut_tail_call_of(unRead(bs, stream).__bind__)(lambda _: modifyIORef(ref, (_coconut_complex_partial(_coconut.operator.add, {1: sign * len(bs)}, 2, ()))))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put_back)  #110 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def countOutput(stream: OutputStream[bytes]) -> IO[(_coconut.typing.Tuple[OutputStream[bytes], IO[int]])]:  #120 (line in Coconut source)
    """
    countOutput :: OutputStream ByteString -> IO (OutputStream ByteString, IO Int64)
    -- an action that says how many bytes have been written since the last time
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(outputFoldM)((lambda n, bs: IO(lambda: n + len(bs))), 0, stream)  #125 (line in Coconut source)


# Reading only so much:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(countOutput)  #120 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def takeBytes(n: int, stream: InputStream[bytes]) -> IO[InputStream[bytes]]:  #131 (line in Coconut source)
    """
    takeBytes :: Int64 -> InputStream ByteString -> IO (InputStream ByteString)
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(_taking)(n, IO(lambda: nothing), stream)  #135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeBytes)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def takeExactly(n: int, stream: InputStream[bytes]) -> IO[InputStream[bytes]]:  #138 (line in Coconut source)
    """
    takeExactly :: Int64 -> InputStream ByteString -> IO (InputStream ByteString)
    -- like takeBytes, but throws a ReadTooShortException if there aren't that many
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_taking)(n, throwIO(ReadTooShortException(n)), stream)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeExactly)  #138 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _taking(  #146 (line in Coconut source)
    n: int,  #147 (line in Coconut source)
    at_end: IO[Maybe[bytes]],  #148 (line in Coconut source)
    stream: InputStream[bytes]  #149 (line in Coconut source)
    ) -> IO[InputStream[bytes]]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(n).__fmap__)(lambda ref: InputStream(  #151 (line in Coconut source)
        readIORef(ref).__bind__(lambda k: IO(lambda: nothing) if k <= 0 else _reading(  #152 (line in Coconut source)
            stream, at_end, _coconut_partial(_some_of, ref, stream, k))),  #153 (line in Coconut source)
        _coconut_partial(_put_back, ref, 1, stream)))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_taking)  #146 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _some_of(  #159 (line in Coconut source)
    ref: IORef[int],  #160 (line in Coconut source)
    stream: InputStream[bytes],  #161 (line in Coconut source)
    k: int,  #162 (line in Coconut source)
    bs: bytes  #163 (line in Coconut source)
    ) -> IO[Maybe[bytes]]:  #164 (line in Coconut source)
    """The first k of some bytes, putting back the rest."""  #165 (line in Coconut source)
    return _coconut_tail_call_of(unless(len(bs) <= k, unRead(bs[k:], stream)).__bind__(  #166 (line in Coconut source)
        lambda _: writeIORef(ref, max(0, k - len(bs)))  #167 (line in Coconut source)
        ).__bind__)(lambda _: pure(Just(bs[:k])))  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_some_of)  #159 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def throwIfProducesMoreThan(  #171 (line in Coconut source)
    n: int,  #172 (line in Coconut source)
    stream: InputStream[bytes]  #173 (line in Coconut source)
    ) -> IO[InputStream[bytes]]:  #174 (line in Coconut source)
    """
    throwIfProducesMoreThan :: Int64 -> InputStream ByteString -> IO (InputStream ByteString)
    -- throws a TooManyBytesReadException when more than n bytes are read
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(n).__fmap__)(lambda ref: InputStream(  #179 (line in Coconut source)
        _reading(  #180 (line in Coconut source)
            stream,  #181 (line in Coconut source)
            IO(lambda: nothing),  #182 (line in Coconut source)
            lambda bs: readIORef(ref).__bind__(lambda k: (  #183 (line in Coconut source)
                throwIO(TooManyBytesReadException())  #184 (line in Coconut source)
                if bs and k <= 0  #185 (line in Coconut source)
                else _some_of(ref, stream, k, bs)))),  #186 (line in Coconut source)
        _coconut_partial(_put_back, ref, 1, stream)))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIfProducesMoreThan)  #171 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def readExactly(n: int, stream: InputStream[bytes]) -> IO[bytes]:  #193 (line in Coconut source)
    """
    readExactly :: Int -> InputStream ByteString -> IO ByteString
    -- throws a ReadTooShortException if there aren't that many
    """  #197 (line in Coconut source)

    @_coconut_tco  #199 (line in Coconut source)
    def go(k: int, pieces: T.Tuple[bytes, ...]) -> IO[bytes]:  #199 (line in Coconut source)
        if k <= 0:  #200 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: b"".join(pieces))  #200 (line in Coconut source)
        return _coconut_tail_call_of(_reading)(  #200 (line in Coconut source)
            stream,  #201 (line in Coconut source)
            throwIO(ReadTooShortException(n)),  #202 (line in Coconut source)
            lambda bs: go(k - len(bs), (*pieces, bs)) if len(bs) <= k else (  #203 (line in Coconut source)
                unRead(bs[k:], stream).__bind__(lambda _: pure(b"".join((*pieces, bs[:k]))))))  #204 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO})  #199 (line in Coconut source)


    return _coconut_tail_call_of(go)(n, ())  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readExactly)  #193 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def takeBytesWhile(pred: _coconut.typing.Callable[[str], bool], stream: InputStream[bytes]) -> IO[Maybe[bytes]]:  #211 (line in Coconut source)
    """
    takeBytesWhile :: (Char -> Bool) -> InputStream ByteString -> IO (Maybe ByteString)
    -- nothing only if the stream has ended
    """  #215 (line in Coconut source)

    @_coconut_tco  #217 (line in Coconut source)
    def go(done: T.Tuple[bytes, ...]) -> IO[Maybe[bytes]]:  #217 (line in Coconut source)
        return _coconut_tail_call_of(_reading)(  #217 (line in Coconut source)
            stream,  #218 (line in Coconut source)
            IO(lambda: Just(b"".join(done)) if done else nothing),  #219 (line in Coconut source)
            lambda bs: more(done, *span(pred, bs)))  #220 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe})  #217 (line in Coconut source)


    @_coconut_tco  #223 (line in Coconut source)
    def more(done: T.Tuple[bytes, ...], good: bytes, rest: bytes) -> IO[Maybe[bytes]]:  #223 (line in Coconut source)
        if not rest:  #224 (line in Coconut source)
            return _coconut_tail_call_of(go)((*done, good))  #224 (line in Coconut source)
        return _coconut_tail_call_of(unRead(rest, stream).__bind__)(lambda _: pure(Just(b"".join((*done, good)))))  #225 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(more, None, lambda: {"T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe})  #223 (line in Coconut source)


    return _coconut_tail_call_of(go)(())  #228 (line in Coconut source)


# Splitting:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(takeBytesWhile)  #211 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def splitOn(pred: _coconut.typing.Callable[[str], bool], stream: InputStream[bytes]) -> IO[InputStream[bytes]]:  #234 (line in Coconut source)
    """
    splitOn :: (Char -> Bool) -> InputStream ByteString -> IO (InputStream ByteString)
    -- what's between the characters that pred is true of
    """  #238 (line in Coconut source)

    @_coconut_tco  #240 (line in Coconut source)
    def go(done: T.Tuple[bytes, ...]) -> IO[Maybe[bytes]]:  #240 (line in Coconut source)
        return _coconut_tail_call_of(_reading)(  #240 (line in Coconut source)
            stream,  #241 (line in Coconut source)
            IO(lambda: Just(b"".join(done)) if any(done) else nothing),  #242 (line in Coconut source)
            lambda bs: more(done, *break_(pred, bs)))  #243 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(go, None, lambda: {"T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe})  #240 (line in Coconut source)


    @_coconut_tco  #246 (line in Coconut source)
    def more(done: T.Tuple[bytes, ...], piece: bytes, rest: bytes) -> IO[Maybe[bytes]]:  #246 (line in Coconut source)
        if not rest:  #247 (line in Coconut source)
            return _coconut_tail_call_of(go)((*done, piece))  #247 (line in Coconut source)
        return _coconut_tail_call_of(when(len(rest) > 1, unRead(rest[1:], stream)).__bind__)(  #248 (line in Coconut source)
                lambda _: pure(Just(b"".join((*done, piece)))))  #249 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(more, None, lambda: {"T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe})  #246 (line in Coconut source)


    return _coconut_tail_call_of(makeInputStream)(go(()))  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(splitOn)  #234 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def lines(stream: InputStream[bytes]) -> IO[InputStream[bytes]]:  #256 (line in Coconut source)
    """
    lines :: InputStream ByteString -> IO (InputStream ByteString)
    """  #259 (line in Coconut source)
    return _coconut_tail_call_of(splitOn)((_coconut_complex_partial(_coconut.operator.eq, {1: "\n"}, 2, ())), stream)  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines)  #256 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def words(stream: InputStream[bytes]) -> IO[InputStream[bytes]]:  #263 (line in Coconut source)
    """
    words :: InputStream ByteString -> IO (InputStream ByteString)
    -- (Only ASCII's spaces count. Haskell also splits at the byte 160, which
    --  is a part of letters such as "à" in UTF-8.)
    """  #268 (line in Coconut source)
    return _coconut_tail_call_of(splitOn((_coconut_complex_partial(_coconut_in, {1: " \t\n\r\f\v"}, 2, ())), stream).__bind__)(_coconut_builtin_partial(filter, bool))  #269 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(words)  #263 (line in Coconut source)


@_coconut_tco  #272 (line in Coconut source)
def unlines(stream: OutputStream[bytes]) -> IO[OutputStream[bytes]]:  #272 (line in Coconut source)
    """
    unlines :: OutputStream ByteString -> IO (OutputStream ByteString)
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(makeOutputStream)(lambda x: write(x, stream).__bind__(  #276 (line in Coconut source)
        lambda _: when(x != nothing, write(Just(b"\n"), stream))))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unlines)  #272 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def unwords(stream: OutputStream[bytes]) -> IO[OutputStream[bytes]]:  #281 (line in Coconut source)
    """
    unwords :: OutputStream ByteString -> IO (OutputStream ByteString)
    """  #284 (line in Coconut source)
    return _coconut_tail_call_of(intersperse)(b" ", stream)  #285 (line in Coconut source)


# Writing only so much:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unwords)  #281 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _limited(  #291 (line in Coconut source)
    n: int,  #292 (line in Coconut source)
    at_end: _coconut.typing.Callable[[int], IO[Unit]],  #293 (line in Coconut source)
    too_many: _coconut.typing.Callable[[int, bytes], IO[Unit]],  #294 (line in Coconut source)
    stream: OutputStream[bytes]  #295 (line in Coconut source)
    ) -> IO[OutputStream[bytes]]:  #296 (line in Coconut source)
    """A stream that can be written n bytes to, and what to do about more, and at the end."""  #297 (line in Coconut source)

    if TYPE_CHECKING:  #299 (line in Coconut source)
        @_coconut_tco  #299 (line in Coconut source)
        def go(ref: IORef[int], k: int, x: Maybe[bytes]) -> IO[Unit]:  #299 (line in Coconut source)

            def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #299 (line in Coconut source)
                if _coconut.isinstance(x, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(x, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #299 (line in Coconut source)
                    pass  #299 (line in Coconut source)
                else:  #299 (line in Coconut source)
                    _coconut.match_must_be_total(x)  #299 (line in Coconut source)
            _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #301 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_0):  #301 (line in Coconut source)
                return at_end(k).__bind__(lambda _: write(nothing, stream))  #301 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #302 (line in Coconut source)
                bs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #302 (line in Coconut source)
                _coconut_case_x_0 = x  #303 (line in Coconut source)
                return (writeIORef(ref, max(0, k - len(bs))).__bind__(  #303 (line in Coconut source)
                        lambda _: too_many(k, bs) if len(bs) > k else write(_coconut_case_x_0, stream)))  #304 (line in Coconut source)

            raise _coconut.NotImplementedError  #299 (line in Coconut source)
    else:  #299 (line in Coconut source)
        @_coconut_tco  #299 (line in Coconut source)
        @_coconut_match_params('0 ref, k, x', {"ref": 'IORef[int]', "k": 'int', "x": 'Maybe[bytes]', "return": 'IO[Unit]'}, closure={"IORef": lambda: IORef, "int": lambda: int, "Maybe": lambda: Maybe, "bytes": lambda: bytes, "IO": lambda: IO, "Unit": lambda: Unit})  #299 (line in Coconut source)
        def go(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #299 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #299 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #299 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #299 (line in Coconut source)
            if not _coconut_match_check_0:  #301 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("k" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                    _coconut_match_set_name_k = _coconut_match_args[1]  #301 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #301 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #301 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #301 (line in Coconut source)
                            if not _coconut_match_kwargs:  #301 (line in Coconut source)
                                _coconut_match_check_0 = True  #301 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #301 (line in Coconut source)
                            _coconut_match_check_0 = None  #301 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #301 (line in Coconut source)
                if _coconut_match_check_0:  #301 (line in Coconut source)
                    k = _coconut_match_set_name_k  #301 (line in Coconut source)

                    return _coconut_tail_call_of(at_end(k).__bind__)(lambda _: write(nothing, stream))  #301 (line in Coconut source)

            if not _coconut_match_check_0:  #302 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("ref" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("k" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("x" in _coconut_match_kwargs)):  #302 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("ref")  #302 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("k")  #302 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("x")  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #302 (line in Coconut source)
                        _coconut_match_set_name_ref = _coconut_match_temp_2  #302 (line in Coconut source)
                        _coconut_match_set_name_k = _coconut_match_temp_3  #302 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4  #302 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1)  # type: _coconut_matched_fields  #302 (line in Coconut source)
                        if _coconut_match_temp_5 is not None:  #302 (line in Coconut source)
                            _coconut_match_set_name_bs = _coconut_match_temp_5[0]  #302 (line in Coconut source)
                            if not _coconut_match_kwargs:  #302 (line in Coconut source)
                                _coconut_match_check_0 = True  #302 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #302 (line in Coconut source)
                            _coconut_match_check_0 = None  #302 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #302 (line in Coconut source)
                if _coconut_match_check_0:  #302 (line in Coconut source)
                    ref = _coconut_match_set_name_ref  #302 (line in Coconut source)
                    k = _coconut_match_set_name_k  #302 (line in Coconut source)
                    x = _coconut_match_set_name_x  #302 (line in Coconut source)
                    bs = _coconut_match_set_name_bs  #302 (line in Coconut source)

                    return _coconut_tail_call_of(writeIORef(ref, max(0, k - len(bs))).__bind__)(  #303 (line in Coconut source)
                            lambda _: too_many(k, bs) if len(bs) > k else write(x, stream))  #304 (line in Coconut source)


            if not _coconut_match_check_0:  #299 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def go', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #299 (line in Coconut source)




    return _coconut_tail_call_of(newIORef(n).__bind__)(lambda ref: makeOutputStream(  #308 (line in Coconut source)
        lambda x: readIORef(ref).__bind__(lambda k: go(ref, k, x))))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limited)  #291 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def giveBytes(n: int, stream: OutputStream[bytes]) -> IO[OutputStream[bytes]]:  #313 (line in Coconut source)
    """
    giveBytes :: Int64 -> OutputStream ByteString -> IO (OutputStream ByteString)
    -- writes the first n bytes, and ignores the rest
    """  #317 (line in Coconut source)
    return _coconut_tail_call_of(_limited)(  #318 (line in Coconut source)
        n,  #319 (line in Coconut source)
        lambda _: IO(lambda: ()),  #320 (line in Coconut source)
        (lambda k, bs: when(k > 0, write(Just(bs[:k]), stream))),  #321 (line in Coconut source)
        stream)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(giveBytes)  #313 (line in Coconut source)


@_coconut_tco  #326 (line in Coconut source)
def giveExactly(n: int, stream: OutputStream[bytes]) -> IO[OutputStream[bytes]]:  #326 (line in Coconut source)
    """
    giveExactly :: Int64 -> OutputStream ByteString -> IO (OutputStream ByteString)
    -- throws a TooFewBytesWrittenException or a TooManyBytesWrittenException
    --  unless n bytes are written
    """  #331 (line in Coconut source)
    return _coconut_tail_call_of(_limited)(  #332 (line in Coconut source)
        n,  #333 (line in Coconut source)
        lambda k: throwIO(TooFewBytesWrittenException()) if k > 0 else IO(lambda: ()),  #334 (line in Coconut source)
        (lambda _, _bs: throwIO(TooManyBytesWrittenException())),  #335 (line in Coconut source)
        stream)  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(giveExactly)  #326 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def throwIfConsumesMoreThan(  #340 (line in Coconut source)
    n: int,  #341 (line in Coconut source)
    stream: OutputStream[bytes]  #342 (line in Coconut source)
    ) -> IO[OutputStream[bytes]]:  #343 (line in Coconut source)
    """
    throwIfConsumesMoreThan :: Int64 -> OutputStream ByteString -> IO (OutputStream ByteString)
    -- throws a TooManyBytesWrittenException if more than n bytes are written
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(_limited)(  #348 (line in Coconut source)
        n,  #349 (line in Coconut source)
        lambda _: IO(lambda: ()),  #350 (line in Coconut source)
        (lambda _, _bs: throwIO(TooManyBytesWrittenException())),  #351 (line in Coconut source)
        stream)  #352 (line in Coconut source)


# Timing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIfConsumesMoreThan)  #340 (line in Coconut source)


@_coconut_tco  #359 (line in Coconut source)
def throwIfTooSlow(  #359 (line in Coconut source)
    bump: IO[Unit],  #360 (line in Coconut source)
    minRate: float,  #361 (line in Coconut source)
    minSeconds: float,  #362 (line in Coconut source)
    stream: InputStream[bytes]  #363 (line in Coconut source)
    ) -> IO[InputStream[bytes]]:  #364 (line in Coconut source)
    """
    throwIfTooSlow
        :: IO () -> Double -> Int -> InputStream ByteString -> IO (InputStream ByteString)
    -- throws a RateTooSlowException if fewer than minRate bytes a second have
    --  been read, minSeconds or more after the start. Runs bump each time that
    --  there's something, such as to put off a timeout.
    """  #371 (line in Coconut source)

    @_coconut_tco  #373 (line in Coconut source)
    def checked(  #373 (line in Coconut source)
        start: float,  #374 (line in Coconut source)
        total_ref: IORef[int],  #375 (line in Coconut source)
        bs: bytes,  #376 (line in Coconut source)
        before: int  #377 (line in Coconut source)
        ) -> IO[Maybe[bytes]]:  #378 (line in Coconut source)
        elapsed, total = _time.monotonic() - start, before + len(bs)  #379 (line in Coconut source)
        too_slow = elapsed > minSeconds + 1 and total / (elapsed - minSeconds) < minRate  #380 (line in Coconut source)
        if too_slow:  #381 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(RateTooSlowException())  #381 (line in Coconut source)
        return _coconut_tail_call_of(bump.__bind__(lambda _: writeIORef(total_ref, total)).__bind__)(  #382 (line in Coconut source)
                lambda _: pure(Just(bs)))  #383 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(checked, None,  #373 (line in Coconut source)
        lambda: {"float": lambda: float,  #374 (line in Coconut source)
        "IORef": lambda: IORef, "int": lambda: int, "bytes": lambda: bytes,  #375 (line in Coconut source)
        "IO": lambda: IO, "Maybe": lambda: Maybe})  #378 (line in Coconut source)


    return _coconut_tail_call_of(bump.__bind__(lambda _: IO(_time.monotonic)).__bind__)(lambda start: newIORef(0).__fmap__(  #387 (line in Coconut source)
        lambda total_ref: InputStream(  #388 (line in Coconut source)
            _reading(  #389 (line in Coconut source)
                stream,  #390 (line in Coconut source)
                IO(lambda: nothing),  #391 (line in Coconut source)
                lambda bs: readIORef(total_ref).__bind__(lambda before: IO(lambda: ()).__bind__(  #392 (line in Coconut source)
                    lambda _: checked(start, total_ref, bs, before)))),  #393 (line in Coconut source)
            _coconut_partial(_put_back, total_ref, -1, stream))))  #396 (line in Coconut source)


# Searching:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(throwIfTooSlow)  #359 (line in Coconut source)


class _coconut_union_MatchInfo(_coconut.union_base):  #404 (line in Coconut source)
    """
    data MatchInfo = Match ByteString | NoMatch ByteString
    """  #407 (line in Coconut source)
    __slots__ = ()  #404 (line in Coconut source)
    if TYPE_CHECKING:  #404 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Match], _coconut.typing.Type[NoMatch]], ...]]'  #404 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_MatchInfo]]'  #404 (line in Coconut source)
    else:  #404 (line in Coconut source)
        _coconut_union_variants = ('Match', 'NoMatch')  #404 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_MatchInfo = _coconut.class_named(_coconut_py_str('MatchInfo'))(_coconut_union_MatchInfo)  #404 (line in Coconut source)
class Match(_coconut_union_MatchInfo, _coconut.NamedTuple("Match", [("found", 'bytes')]), _coconut.union_variant):  #408 (line in Coconut source)
    __slots__ = ()  #408 (line in Coconut source)
    _coconut_is_data = True  #408 (line in Coconut source)
    __match_args__ = ('found',)  #408 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #408 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #408 (line in Coconut source)
    def __eq__(self, other):  #408 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #408 (line in Coconut source)
    def __hash__(self):  #408 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #408 (line in Coconut source)
    if not TYPE_CHECKING:  #408 (line in Coconut source)
        found: bytes  #408 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #408 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #408 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #408 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #408 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #408 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (found,) = _coconut.data_field_getters(1)  #408 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #408 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('found',))  #408 (line in Coconut source)
class NoMatch(_coconut_union_MatchInfo, _coconut.NamedTuple("NoMatch", [("between", 'bytes')]), _coconut.union_variant):  #409 (line in Coconut source)
    __slots__ = ()  #409 (line in Coconut source)
    _coconut_is_data = True  #409 (line in Coconut source)
    __match_args__ = ('between',)  #409 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #409 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #409 (line in Coconut source)
    def __eq__(self, other):  #409 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #409 (line in Coconut source)
    def __hash__(self):  #409 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #409 (line in Coconut source)
    if not TYPE_CHECKING:  #409 (line in Coconut source)
        between: bytes  #409 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #409 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #409 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #409 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #409 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #409 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (between,) = _coconut.data_field_getters(1)  #409 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #409 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('between',))  #409 (line in Coconut source)


if TYPE_CHECKING:  #404 (line in Coconut source)
    MatchInfo: _coconut.typing.TypeAlias = Match | NoMatch  #404 (line in Coconut source)
else:  #404 (line in Coconut source)
    _coconut_union_MatchInfo.__union_variants__ = (Match, NoMatch)  #404 (line in Coconut source)
    _coconut_union_MatchInfo.__union__ = _coconut_union_MatchInfo  #404 (line in Coconut source)
    MatchInfo = _coconut_union_MatchInfo  #404 (line in Coconut source)

@_coconut_tco  #412 (line in Coconut source)
def search(needle: bytes, stream: InputStream[bytes]) -> IO[InputStream[MatchInfo]]:  #412 (line in Coconut source)
    """
    search :: ByteString -> InputStream ByteString -> IO (InputStream MatchInfo)
    -- where needle is, and what's in between, which can be in several pieces
    """  #416 (line in Coconut source)
    if not needle:  #417 (line in Coconut source)
        error("System.IO.Streams.ByteString.search: nothing to look for")  #418 (line in Coconut source)
    keep = len(needle) - 1  #419 (line in Coconut source)

    @_coconut_tco  #421 (line in Coconut source)
    def found(ref: T.Any, seen: bytes) -> IO[Maybe[MatchInfo]]:  #421 (line in Coconut source)
        """Reads on after some bytes, which don't have needle in them."""  #422 (line in Coconut source)
        return _coconut_tail_call_of(_reading)(  #423 (line in Coconut source)
            stream,  #424 (line in Coconut source)
            IO(lambda: Just(NoMatch(seen)) if seen else nothing).__bind__(  #425 (line in Coconut source)
                lambda x: (bind)(writeIORef(ref, b""), (lambda _: pure(x)))),  #426 (line in Coconut source)
            lambda bs: looked(ref, seen + bs))  #428 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(found, None, lambda: {"T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe, "MatchInfo": lambda: MatchInfo})  #421 (line in Coconut source)


    @_coconut_tco  #431 (line in Coconut source)
    def looked(ref: T.Any, seen: bytes) -> IO[Maybe[MatchInfo]]:  #431 (line in Coconut source)
        i = seen.find(needle)  #432 (line in Coconut source)
        if i == 0:  #433 (line in Coconut source)
            return _coconut_tail_call_of(giving)(ref, Match(needle), seen[len(needle):])  #434 (line in Coconut source)
        end = i if i > 0 else len(seen) - keep  #435 (line in Coconut source)
        if end > 0:  #437 (line in Coconut source)
            return _coconut_tail_call_of(giving)(ref, NoMatch(seen[:end]), seen[end:])  #437 (line in Coconut source)
        return _coconut_tail_call_of(found)(ref, seen)  #437 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(looked, None, lambda: {"T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe, "MatchInfo": lambda: MatchInfo})  #431 (line in Coconut source)


    @_coconut_tco  #440 (line in Coconut source)
    def giving(ref: T.Any, x: MatchInfo, rest: bytes) -> IO[Maybe[MatchInfo]]:  #440 (line in Coconut source)
        return _coconut_tail_call_of(writeIORef(ref, rest).__bind__)(lambda _: pure(Just(x)))  #441 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(giving, None, lambda: {"T": lambda: T, "MatchInfo": lambda: MatchInfo, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe})  #440 (line in Coconut source)


    return _coconut_tail_call_of(newIORef(b"").__bind__)(  #443 (line in Coconut source)
        lambda ref: makeInputStream(readIORef(ref).__bind__(_coconut_partial(looked, ref))))  #444 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(search)  #412 (line in Coconut source)


__all__ = [  #448 (line in Coconut source)
    "countInput",  #449 (line in Coconut source)
    "countOutput",  #450 (line in Coconut source)
    "fromByteString",  #451 (line in Coconut source)
    "fromLazyByteString",  #452 (line in Coconut source)
    "readExactly",  #453 (line in Coconut source)
    "takeBytesWhile",  #454 (line in Coconut source)
    "writeLazyByteString",  #455 (line in Coconut source)
    "splitOn",  #456 (line in Coconut source)
    "lines",  #457 (line in Coconut source)
    "unlines",  #458 (line in Coconut source)
    "words",  #459 (line in Coconut source)
    "unwords",  #460 (line in Coconut source)
    "giveBytes",  #461 (line in Coconut source)
    "giveExactly",  #462 (line in Coconut source)
    "takeBytes",  #463 (line in Coconut source)
    "takeExactly",  #464 (line in Coconut source)
    "throwIfConsumesMoreThan",  #465 (line in Coconut source)
    "throwIfProducesMoreThan",  #466 (line in Coconut source)
    "throwIfTooSlow",  #467 (line in Coconut source)
    "MatchInfo",  #468 (line in Coconut source)
    "Match",  #469 (line in Coconut source)
    "NoMatch",  #470 (line in Coconut source)
    "search",  #471 (line in Coconut source)
    "RateTooSlowException",  #472 (line in Coconut source)
    "ReadTooShortException",  #473 (line in Coconut source)
    "TooManyBytesReadException",  #474 (line in Coconut source)
    "TooManyBytesWrittenException",  #475 (line in Coconut source)
    "TooFewBytesWrittenException"]  #476 (line in Coconut source)
