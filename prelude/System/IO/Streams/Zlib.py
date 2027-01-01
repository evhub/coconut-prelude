#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8e3dd790

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/System/IO/Streams/Zlib.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams.Zlib (the io-streams package): compressing and decompressing
as it's read or written.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)
import zlib as _zlib  #7 (line in Coconut source)

from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import TruncatedInput  #12 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import _explained  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Control.Monad import unless  #14 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #15 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #15 (line in Coconut source)
from prelude.Data.ByteString.Builder.Extra import flush  #16 (line in Coconut source)
from prelude.Data.IORef import IORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #17 (line in Coconut source)
from prelude.System.IO.Streams.Builder import builderStream  #18 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import contramap  #19 (line in Coconut source)
from prelude.System.IO.Streams.Internal import InputStream  #20 (line in Coconut source)
from prelude.System.IO.Streams.Internal import OutputStream  #20 (line in Coconut source)
from prelude.System.IO.Streams.Internal import _reading  #20 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeInputStream  #20 (line in Coconut source)
from prelude.System.IO.Streams.Internal import makeOutputStream  #20 (line in Coconut source)
from prelude.System.IO.Streams.Internal import unRead  #20 (line in Coconut source)
from prelude.System.IO.Streams.Internal import write  #20 (line in Coconut source)


# How zlib is told about the formats.
_gzip_bits = 31  #26 (line in Coconut source)
_zlib_bits = 15  #27 (line in Coconut source)

_chunk_size = 32752  #29 (line in Coconut source)


# Decompressing:


@_coconut_tco  #35 (line in Coconut source)
def gunzip(stream: InputStream[bytes]) -> IO[InputStream[bytes]]:  #35 (line in Coconut source)
    """
    gunzip :: InputStream ByteString -> IO (InputStream ByteString)
    -- also a file that's several joined together. It throws a DecompressError if
    --  the data isn't valid, or ends too early. (Haskell's gives only the first
    --  file, and doesn't notice the end.) What comes after is left in stream.
    """  #41 (line in Coconut source)
    return _coconut_tail_call_of(_inflated)(_gzip_bits, stream)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gunzip)  #35 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def decompress(stream: InputStream[bytes]) -> IO[InputStream[bytes]]:  #45 (line in Coconut source)
    """
    decompress :: InputStream ByteString -> IO (InputStream ByteString)
    -- of zlib's format
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(_inflated)(_zlib_bits, stream)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompress)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def _inflated(bits: int, stream: InputStream[bytes]) -> IO[InputStream[bytes]]:  #53 (line in Coconut source)
    @_coconut_tco  #54 (line in Coconut source)
    def fresh() -> T.Any:  #54 (line in Coconut source)
        return _coconut_tail_call_of(_zlib.decompressobj)(bits)  #54 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fresh, None, lambda: {"T": lambda: T})  #54 (line in Coconut source)


    @_coconut_tco  #56 (line in Coconut source)
    def begin(ref: IORef[T.Any], first: bool) -> IO[Maybe[bytes]]:  #56 (line in Coconut source)
        """At the start of a file, of which there's at least one (unless there's nothing at all)."""  #57 (line in Coconut source)
        return _coconut_tail_call_of(_reading)(stream, ended(ref), lambda bs: (  #58 (line in Coconut source)
            begin(ref, first) if not bs  #59 (line in Coconut source)
            else feed(ref, fresh(), bs) if first  #60 (line in Coconut source)
            else another(ref, bs)))  #61 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(begin, None, lambda: {"IORef": lambda: IORef, "T": lambda: T, "bool": lambda: bool, "IO": lambda: IO, "Maybe": lambda: Maybe, "bytes": lambda: bytes})  #56 (line in Coconut source)


    @_coconut_tco  #64 (line in Coconut source)
    def another(ref: IORef[T.Any], bs: bytes) -> IO[Maybe[bytes]]:  #64 (line in Coconut source)
        """After a file, where there might be another one."""  #65 (line in Coconut source)
        if bs == b"\x1f":  #70 (line in Coconut source)
            return _coconut_tail_call_of(_reading)(  #66 (line in Coconut source)
                stream,  #67 (line in Coconut source)
                unRead(bs, stream).__bind__(lambda _: ended(ref)),  #68 (line in Coconut source)
                lambda more: another(ref, bs + more))  #69 (line in Coconut source)
        if bits == _gzip_bits and bs.startswith(b"\x1f\x8b"):  #72 (line in Coconut source)
            return _coconut_tail_call_of(feed)(ref, fresh(), bs)  #71 (line in Coconut source)
        return _coconut_tail_call_of(unRead(bs, stream).__bind__)(lambda _: ended(ref))  #73 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(another, None, lambda: {"IORef": lambda: IORef, "T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe})  #64 (line in Coconut source)


    @_coconut_tco  #76 (line in Coconut source)
    def ended(ref: IORef[T.Any]) -> IO[Maybe[bytes]]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(writeIORef(ref, IO(lambda: nothing)).__bind__)(lambda _: pure(nothing))  #77 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ended, None, lambda: {"IORef": lambda: IORef, "T": lambda: T, "IO": lambda: IO, "Maybe": lambda: Maybe, "bytes": lambda: bytes})  #76 (line in Coconut source)


    @_coconut_tco  #79 (line in Coconut source)
    def feed(ref: IORef[T.Any], state: T.Any, bs: bytes) -> IO[Maybe[bytes]]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(IO(lambda: safe_call(state.decompress, bs, _chunk_size)).__bind__)(  #80 (line in Coconut source)
            lambda attempt: (  #81 (line in Coconut source)
                throwIO(_explained(str(attempt.error)))  #82 (line in Coconut source)
                if attempt.result is None  #83 (line in Coconut source)
                else gave(ref, state, attempt.result)))  #84 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(feed, None, lambda: {"IORef": lambda: IORef, "T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe})  #79 (line in Coconut source)


    @_coconut_tco  #88 (line in Coconut source)
    def gave(ref: IORef[T.Any], state: T.Any, out: bytes) -> IO[Maybe[bytes]]:  #88 (line in Coconut source)
        """Gives what there is, and says how to go on."""  #89 (line in Coconut source)
        rest = (  #90 (line in Coconut source)
            another(ref, state.unused_data) if state.eof and state.unused_data  #91 (line in Coconut source)
            else begin(ref, False) if state.eof  #92 (line in Coconut source)
            else feed(ref, state, state.unconsumed_tail) if state.unconsumed_tail or len(  #93 (line in Coconut source)
                out  #94 (line in Coconut source)
            ) == _chunk_size  #95 (line in Coconut source)
            else _reading(stream, throwIO(TruncatedInput()), _coconut_partial(feed, ref, state)))  #96 (line in Coconut source)
        if out:  #98 (line in Coconut source)
            return _coconut_tail_call_of(writeIORef(ref, rest).__bind__)(lambda _: pure(Just(out)))  #98 (line in Coconut source)
        return rest  #98 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(gave, None, lambda: {"IORef": lambda: IORef, "T": lambda: T, "bytes": lambda: bytes, "IO": lambda: IO, "Maybe": lambda: Maybe})  #88 (line in Coconut source)


    no_action: T.Any = None  #100 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(no_action).__bind__)(lambda ref: (  #101 (line in Coconut source)
        writeIORef(ref, begin(ref, True))  #102 (line in Coconut source)
        .__bind__(lambda _: makeInputStream(readIORef(ref).__bind__(ident)))))  #103 (line in Coconut source)


# Compressing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_inflated)  #53 (line in Coconut source)


class CompressionLevel(_coconut.NamedTuple("CompressionLevel", [("level", 'int')])):  #110 (line in Coconut source)
    """
    newtype CompressionLevel = CompressionLevel Int -- from 0 to 9
    """  #113 (line in Coconut source)


    #: defaultCompressionLevel :: CompressionLevel
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('level',)  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        level: int  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level,) = _coconut.data_field_getters(1)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level',))  #110 (line in Coconut source)

defaultCompressionLevel: CompressionLevel = CompressionLevel(5)  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def gzip(  #120 (line in Coconut source)
    level: CompressionLevel,  #121 (line in Coconut source)
    stream: OutputStream[bytes]  #122 (line in Coconut source)
    ) -> IO[OutputStream[bytes]]:  #123 (line in Coconut source)
    """
    gzip :: CompressionLevel -> OutputStream ByteString -> IO (OutputStream ByteString)
    -- writing b"" flushes it, so that everything so far can be decompressed
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(_deflated)(_gzip_bits, level, stream)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gzip)  #120 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def compress(  #131 (line in Coconut source)
    level: CompressionLevel,  #132 (line in Coconut source)
    stream: OutputStream[bytes]  #133 (line in Coconut source)
    ) -> IO[OutputStream[bytes]]:  #134 (line in Coconut source)
    """
    compress :: CompressionLevel -> OutputStream ByteString -> IO (OutputStream ByteString)
    -- in zlib's format
    """  #138 (line in Coconut source)
    return _coconut_tail_call_of(_deflated)(_zlib_bits, level, stream)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compress)  #131 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def gzipBuilder(  #142 (line in Coconut source)
    level: CompressionLevel,  #143 (line in Coconut source)
    stream: OutputStream[Builder]  #144 (line in Coconut source)
    ) -> IO[OutputStream[Builder]]:  #145 (line in Coconut source)
    """
    gzipBuilder :: CompressionLevel -> OutputStream Builder -> IO (OutputStream Builder)
    """  #148 (line in Coconut source)
    return _coconut_tail_call_of(contramap(_built, stream).__bind__(_coconut_partial(gzip, level)).__bind__)(builderStream)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(gzipBuilder)  #142 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def compressBuilder(  #152 (line in Coconut source)
    level: CompressionLevel,  #153 (line in Coconut source)
    stream: OutputStream[Builder]  #154 (line in Coconut source)
    ) -> IO[OutputStream[Builder]]:  #155 (line in Coconut source)
    """
    compressBuilder :: CompressionLevel -> OutputStream Builder -> IO (OutputStream Builder)
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(contramap(_built, stream).__bind__(_coconut_partial(compress, level)).__bind__)(builderStream)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compressBuilder)  #152 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def _built(bs: bytes) -> Builder:  #162 (line in Coconut source)
    if bs:  #162 (line in Coconut source)
        return _coconut_tail_call_of(byteString)(bs)  #162 (line in Coconut source)
    return flush  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_built)  #162 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _deflated(  #165 (line in Coconut source)
    bits: int,  #166 (line in Coconut source)
    level: CompressionLevel,  #167 (line in Coconut source)
    stream: OutputStream[bytes]  #168 (line in Coconut source)
    ) -> IO[OutputStream[bytes]]:  #169 (line in Coconut source)
    if TYPE_CHECKING:  #170 (line in Coconut source)
        @_coconut_tco  #170 (line in Coconut source)
        def step(state: T.Any, x: Maybe[bytes]) -> IO[Unit]:  #170 (line in Coconut source)

            _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #172 (line in Coconut source)
            _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
            _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
            _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #172 (line in Coconut source)
            if _coconut.is_instance(x, _coconut_case_instance_0):  #172 (line in Coconut source)
                return some(lambda: state.flush()).__bind__(lambda _: write(nothing, stream))  #173 (line in Coconut source)
            if _coconut.isinstance(x, Just) and _coconut.bool():  #174 (line in Coconut source)
                _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #174 (line in Coconut source)
                return some(lambda: state.flush(_zlib.Z_SYNC_FLUSH)).__bind__(  #175 (line in Coconut source)
                    lambda _: write(Just(b""), stream))  #176 (line in Coconut source)
            if _coconut.isinstance(x, Just):  #178 (line in Coconut source)
                bs = _coconut.data_fields_tuple(_coconut.fields_of(Just)(x))[0]  #178 (line in Coconut source)
                return some(lambda: state.compress(bs))  #178 (line in Coconut source)

            raise _coconut.NotImplementedError  #170 (line in Coconut source)
    else:  #170 (line in Coconut source)
        @_coconut_tco  #170 (line in Coconut source)
        @_coconut_match_params('2 state, x', {"state": 'T.Any', "x": 'Maybe[bytes]', "return": 'IO[Unit]'}, closure={"T": lambda: T, "Maybe": lambda: Maybe, "bytes": lambda: bytes, "IO": lambda: IO, "Unit": lambda: Unit})  #170 (line in Coconut source)
        def step(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #170 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #170 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #170 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #170 (line in Coconut source)
            if not TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_sentinel  #170 (line in Coconut source)
            if not _coconut_match_check_0:  #172 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #172 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[0]  #172 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_args[1]  #172 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #172 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #172 (line in Coconut source)
                        if _coconut_match_temp_2 is not None:  #172 (line in Coconut source)
                            if not _coconut_match_kwargs:  #172 (line in Coconut source)
                                _coconut_match_check_0 = True  #172 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_2 is None:  #172 (line in Coconut source)
                            _coconut_match_check_0 = None  #172 (line in Coconut source)
                            _coconut_match_left_out_0 = (_coconut_match_temp_1, Nothing, 'Nothing', 0, ())  #172 (line in Coconut source)
                if _coconut_match_check_0:  #172 (line in Coconut source)
                    state = _coconut_match_set_name_state  #172 (line in Coconut source)

                    return _coconut_tail_call_of(some(lambda: state.flush()).__bind__)(lambda _: write(nothing, stream))  #173 (line in Coconut source)

            if not _coconut_match_check_0:  #174 (line in Coconut source)
                if not TYPE_CHECKING:  #174 (line in Coconut source)
                    _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[1], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 2 else False  #174 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #174 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #174 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_args[0]  #174 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_args[1]  #174 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #174 (line in Coconut source)
                            _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #174 (line in Coconut source)
                            if (_coconut_match_temp_0 is not None) and (_coconut_match_temp_0[0] == b""):  #174 (line in Coconut source)
                                if not _coconut_match_kwargs:  #174 (line in Coconut source)
                                    _coconut_match_check_0 = True  #174 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_0 is None:  #174 (line in Coconut source)
                                _coconut_match_check_0 = None  #174 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_3, Just, 'Just', 1, ())  #174 (line in Coconut source)
                    if _coconut_match_check_0:  #174 (line in Coconut source)
                        state = _coconut_match_set_name_state  #174 (line in Coconut source)

                        return _coconut_tail_call_of(some(lambda: state.flush(_zlib.Z_SYNC_FLUSH)).__bind__)(  #175 (line in Coconut source)
                            lambda _: write(Just(b""), stream))  #176 (line in Coconut source)

            if not _coconut_match_check_0:  #178 (line in Coconut source)
                if TYPE_CHECKING or _coconut_case_fact_0:  #178 (line in Coconut source)
                    if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("state" not in _coconut_match_kwargs):  #178 (line in Coconut source)
                        _coconut_match_set_name_state = _coconut_match_args[0]  #178 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_args[1]  #178 (line in Coconut source)
                        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #178 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_match_temp_4 else _coconut_match_temp_4  # type: _coconut_matched_fields  #178 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #178 (line in Coconut source)
                                _coconut_match_set_name_bs = _coconut_match_temp_5[0]  #178 (line in Coconut source)
                                if not _coconut_match_kwargs:  #178 (line in Coconut source)
                                    _coconut_match_check_0 = True  #178 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #178 (line in Coconut source)
                                _coconut_match_check_0 = None  #178 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_4, Just, 'Just', 1, ())  #178 (line in Coconut source)
                    if _coconut_match_check_0:  #178 (line in Coconut source)
                        state = _coconut_match_set_name_state  #178 (line in Coconut source)
                        bs = _coconut_match_set_name_bs  #178 (line in Coconut source)

                        return _coconut_tail_call_of(some)(lambda: state.compress(bs))  #178 (line in Coconut source)


            if not _coconut_match_check_0:  #170 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def step', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #170 (line in Coconut source)




    @_coconut_tco  #180 (line in Coconut source)
    def some(compressed: _coconut.typing.Callable[[], bytes]) -> IO[Unit]:  #180 (line in Coconut source)
        """Writes compressed data, if there's any yet."""  #181 (line in Coconut source)
        return _coconut_tail_call_of(IO(compressed).__bind__)(lambda bs: unless(not bs, write(Just(bs), stream)))  #182 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(some, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "IO": lambda: IO, "Unit": lambda: Unit})  #180 (line in Coconut source)


    return _coconut_tail_call_of(IO(  #184 (line in Coconut source)
        lambda: _zlib.compressobj(max(0, min(9, level.level)), _zlib.DEFLATED, bits)  #185 (line in Coconut source)
        ).__bind__)(lambda state: makeOutputStream(_coconut_partial(step, state)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_deflated)  #165 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "gunzip",  #190 (line in Coconut source)
    "decompress",  #191 (line in Coconut source)
    "gzip",  #192 (line in Coconut source)
    "compress",  #193 (line in Coconut source)
    "gzipBuilder",  #194 (line in Coconut source)
    "compressBuilder",  #195 (line in Coconut source)
    "CompressionLevel",  #196 (line in Coconut source)
    "defaultCompressionLevel"]  #197 (line in Coconut source)
