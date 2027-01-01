#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x72ea582a

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/System/IO/Streams/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
System.IO.Streams (the io-streams package): input and output as streams of
values, which are read and written in IO, one at a time.

    import prelude.System.IO.Streams as Streams

    @do
    async def countLines(file: InputStream[bytes]) -> IO[int]:
        lines = await Streams.lines(file)
        return Streams.fold(((n, _) => n + 1), 0, lines)

    Streams.withFileAsInput("words.txt", countLines)

An InputStream gives Just(x) each time that it's read, and nothing at the end,
and a value can be put back with unRead. An OutputStream is written Just(x) and,
at the end, nothing. Functions such as map, gunzip, and lines make a stream from
another one, without reading any of it yet, and connect joins the two kinds. To
make one of your own, give makeInputStream what reads a value, or fromGenerator
a do block that uses yield_:

    @do
    async def countdown(n) -> Generator[int, Unit]:
        if n == 0:
            return pure(())
        await yield_(n)
        return countdown(n - 1)

Many names are the same as builtins, so import it qualified. In a stream of
bytes, how they're split into pieces doesn't mean anything, but writing b"" asks
for what's been written so far to be sent on. prelude.System.IO.Streams.Concurrent
has streams between threads, Attoparsec parses them, and Debug shows what goes
through them.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, fmap, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, isinstance, issubclass, max, min, reversed, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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



from prelude.System.IO.Streams.Core import InputStream  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import OutputStream  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import makeInputStream  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import makeOutputStream  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import read  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import unRead  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import peek  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import write  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import writeTo  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import atEOF  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import connect  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import connectTo  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import supply  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import supplyTo  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import appendInputStream  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import concatInputStreams  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import lockingInputStream  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import lockingOutputStream  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import nullInput  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import nullOutput  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import Generator  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import fromGenerator  #35 (line in Coconut source)
from prelude.System.IO.Streams.Core import yield_  #35 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import countInput  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import countOutput  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import fromByteString  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import fromLazyByteString  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import readExactly  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import takeBytesWhile  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import writeLazyByteString  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import splitOn  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import lines  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import unlines  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import words  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import unwords  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import giveBytes  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import giveExactly  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import takeBytes  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import takeExactly  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import throwIfConsumesMoreThan  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import throwIfProducesMoreThan  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import throwIfTooSlow  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import MatchInfo  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import Match  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import NoMatch  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import search  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import RateTooSlowException  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import ReadTooShortException  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import TooManyBytesReadException  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import TooManyBytesWrittenException  #60 (line in Coconut source)
from prelude.System.IO.Streams.ByteString import TooFewBytesWrittenException  #60 (line in Coconut source)
from prelude.System.IO.Streams.Builder import builderStream  #90 (line in Coconut source)
from prelude.System.IO.Streams.Builder import builderStreamWithBufferSize  #90 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import inputFoldM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import outputFoldM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import fold  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import foldM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import fold_  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import foldM_  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import any  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import all  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import maximum  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import minimum  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import unfoldM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import map  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import mapM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import mapM_  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import mapMaybe  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import contramap  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import contramapM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import contramapM_  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import contramapMaybe  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import filter  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import filterM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import filterOutput  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import filterOutputM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import give  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import take  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import drop  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import ignore  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import zip  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import zipWith  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import zipWithM  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import unzip  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import contraunzip  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import intersperse  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import skipToEof  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import ignoreEof  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import atEndOfInput  #93 (line in Coconut source)
from prelude.System.IO.Streams.Combinators import atEndOfOutput  #93 (line in Coconut source)
from prelude.System.IO.Streams.File import withFileAsInput  #132 (line in Coconut source)
from prelude.System.IO.Streams.File import withFileAsInputStartingAt  #132 (line in Coconut source)
from prelude.System.IO.Streams.File import unsafeWithFileAsInputStartingAt  #132 (line in Coconut source)
from prelude.System.IO.Streams.File import withFileAsOutput  #132 (line in Coconut source)
from prelude.System.IO.Streams.File import withFileAsOutputExt  #132 (line in Coconut source)
from prelude.System.IO.Streams.Handle import handleToInputStream  #139 (line in Coconut source)
from prelude.System.IO.Streams.Handle import handleToOutputStream  #139 (line in Coconut source)
from prelude.System.IO.Streams.Handle import handleToStreams  #139 (line in Coconut source)
from prelude.System.IO.Streams.Handle import inputStreamToHandle  #139 (line in Coconut source)
from prelude.System.IO.Streams.Handle import outputStreamToHandle  #139 (line in Coconut source)
from prelude.System.IO.Streams.Handle import streamPairToHandle  #139 (line in Coconut source)
from prelude.System.IO.Streams.Handle import stdin  #139 (line in Coconut source)
from prelude.System.IO.Streams.Handle import stdout  #139 (line in Coconut source)
from prelude.System.IO.Streams.Handle import stderr  #139 (line in Coconut source)
from prelude.System.IO.Streams.List import fromList  #150 (line in Coconut source)
from prelude.System.IO.Streams.List import toList  #150 (line in Coconut source)
from prelude.System.IO.Streams.List import outputToList  #150 (line in Coconut source)
from prelude.System.IO.Streams.List import writeList  #150 (line in Coconut source)
from prelude.System.IO.Streams.List import chunkList  #150 (line in Coconut source)
from prelude.System.IO.Streams.List import chunkListWith  #150 (line in Coconut source)
from prelude.System.IO.Streams.List import concatLists  #150 (line in Coconut source)
from prelude.System.IO.Streams.List import listOutputStream  #150 (line in Coconut source)
from prelude.System.IO.Streams.Network import socketToStreams  #160 (line in Coconut source)
from prelude.System.IO.Streams.Network import socketToStreamsWithBufferSize  #160 (line in Coconut source)
from prelude.System.IO.Streams.Process import runInteractiveCommand  #163 (line in Coconut source)
from prelude.System.IO.Streams.Process import runInteractiveProcess  #163 (line in Coconut source)
from prelude.System.IO.Streams.Text import decodeUtf8  #166 (line in Coconut source)
from prelude.System.IO.Streams.Text import decodeUtf8With  #166 (line in Coconut source)
from prelude.System.IO.Streams.Text import encodeUtf8  #166 (line in Coconut source)
from prelude.System.IO.Streams.Vector import fromVector  #169 (line in Coconut source)
from prelude.System.IO.Streams.Vector import toVector  #169 (line in Coconut source)
from prelude.System.IO.Streams.Vector import outputToVector  #169 (line in Coconut source)
from prelude.System.IO.Streams.Vector import toMutableVector  #169 (line in Coconut source)
from prelude.System.IO.Streams.Vector import outputToMutableVector  #169 (line in Coconut source)
from prelude.System.IO.Streams.Vector import writeVector  #169 (line in Coconut source)
from prelude.System.IO.Streams.Vector import chunkVector  #169 (line in Coconut source)
from prelude.System.IO.Streams.Vector import vectorOutputStream  #169 (line in Coconut source)
from prelude.System.IO.Streams.Vector import mutableVectorOutputStream  #169 (line in Coconut source)
from prelude.System.IO.Streams.Zlib import gunzip  #180 (line in Coconut source)
from prelude.System.IO.Streams.Zlib import decompress  #180 (line in Coconut source)
from prelude.System.IO.Streams.Zlib import gzip  #180 (line in Coconut source)
from prelude.System.IO.Streams.Zlib import compress  #180 (line in Coconut source)
from prelude.System.IO.Streams.Zlib import gzipBuilder  #180 (line in Coconut source)
from prelude.System.IO.Streams.Zlib import compressBuilder  #180 (line in Coconut source)
from prelude.System.IO.Streams.Zlib import CompressionLevel  #180 (line in Coconut source)
from prelude.System.IO.Streams.Zlib import defaultCompressionLevel  #180 (line in Coconut source)


__all__ = [  #192 (line in Coconut source)
    "InputStream",  #193 (line in Coconut source)
    "OutputStream",  #194 (line in Coconut source)
    "makeInputStream",  #195 (line in Coconut source)
    "makeOutputStream",  #196 (line in Coconut source)
    "read",  #197 (line in Coconut source)
    "unRead",  #198 (line in Coconut source)
    "peek",  #199 (line in Coconut source)
    "write",  #200 (line in Coconut source)
    "writeTo",  #201 (line in Coconut source)
    "atEOF",  #202 (line in Coconut source)
    "connect",  #203 (line in Coconut source)
    "connectTo",  #204 (line in Coconut source)
    "supply",  #205 (line in Coconut source)
    "supplyTo",  #206 (line in Coconut source)
    "appendInputStream",  #207 (line in Coconut source)
    "concatInputStreams",  #208 (line in Coconut source)
    "lockingInputStream",  #209 (line in Coconut source)
    "lockingOutputStream",  #210 (line in Coconut source)
    "nullInput",  #211 (line in Coconut source)
    "nullOutput",  #212 (line in Coconut source)
    "Generator",  #213 (line in Coconut source)
    "fromGenerator",  #214 (line in Coconut source)
    "yield_",  #215 (line in Coconut source)
    "countInput",  #216 (line in Coconut source)
    "countOutput",  #217 (line in Coconut source)
    "fromByteString",  #218 (line in Coconut source)
    "fromLazyByteString",  #219 (line in Coconut source)
    "readExactly",  #220 (line in Coconut source)
    "takeBytesWhile",  #221 (line in Coconut source)
    "writeLazyByteString",  #222 (line in Coconut source)
    "splitOn",  #223 (line in Coconut source)
    "lines",  #224 (line in Coconut source)
    "unlines",  #225 (line in Coconut source)
    "words",  #226 (line in Coconut source)
    "unwords",  #227 (line in Coconut source)
    "giveBytes",  #228 (line in Coconut source)
    "giveExactly",  #229 (line in Coconut source)
    "takeBytes",  #230 (line in Coconut source)
    "takeExactly",  #231 (line in Coconut source)
    "throwIfConsumesMoreThan",  #232 (line in Coconut source)
    "throwIfProducesMoreThan",  #233 (line in Coconut source)
    "throwIfTooSlow",  #234 (line in Coconut source)
    "MatchInfo",  #235 (line in Coconut source)
    "Match",  #236 (line in Coconut source)
    "NoMatch",  #237 (line in Coconut source)
    "search",  #238 (line in Coconut source)
    "RateTooSlowException",  #239 (line in Coconut source)
    "ReadTooShortException",  #240 (line in Coconut source)
    "TooManyBytesReadException",  #241 (line in Coconut source)
    "TooManyBytesWrittenException",  #242 (line in Coconut source)
    "TooFewBytesWrittenException",  #243 (line in Coconut source)
    "builderStream",  #244 (line in Coconut source)
    "builderStreamWithBufferSize",  #245 (line in Coconut source)
    "inputFoldM",  #246 (line in Coconut source)
    "outputFoldM",  #247 (line in Coconut source)
    "fold",  #248 (line in Coconut source)
    "foldM",  #249 (line in Coconut source)
    "fold_",  #250 (line in Coconut source)
    "foldM_",  #251 (line in Coconut source)
    "any",  #252 (line in Coconut source)
    "all",  #253 (line in Coconut source)
    "maximum",  #254 (line in Coconut source)
    "minimum",  #255 (line in Coconut source)
    "unfoldM",  #256 (line in Coconut source)
    "map",  #257 (line in Coconut source)
    "mapM",  #258 (line in Coconut source)
    "mapM_",  #259 (line in Coconut source)
    "mapMaybe",  #260 (line in Coconut source)
    "contramap",  #261 (line in Coconut source)
    "contramapM",  #262 (line in Coconut source)
    "contramapM_",  #263 (line in Coconut source)
    "contramapMaybe",  #264 (line in Coconut source)
    "filter",  #265 (line in Coconut source)
    "filterM",  #266 (line in Coconut source)
    "filterOutput",  #267 (line in Coconut source)
    "filterOutputM",  #268 (line in Coconut source)
    "give",  #269 (line in Coconut source)
    "take",  #270 (line in Coconut source)
    "drop",  #271 (line in Coconut source)
    "ignore",  #272 (line in Coconut source)
    "zip",  #273 (line in Coconut source)
    "zipWith",  #274 (line in Coconut source)
    "zipWithM",  #275 (line in Coconut source)
    "unzip",  #276 (line in Coconut source)
    "contraunzip",  #277 (line in Coconut source)
    "intersperse",  #278 (line in Coconut source)
    "skipToEof",  #279 (line in Coconut source)
    "ignoreEof",  #280 (line in Coconut source)
    "atEndOfInput",  #281 (line in Coconut source)
    "atEndOfOutput",  #282 (line in Coconut source)
    "withFileAsInput",  #283 (line in Coconut source)
    "withFileAsInputStartingAt",  #284 (line in Coconut source)
    "unsafeWithFileAsInputStartingAt",  #285 (line in Coconut source)
    "withFileAsOutput",  #286 (line in Coconut source)
    "withFileAsOutputExt",  #287 (line in Coconut source)
    "handleToInputStream",  #288 (line in Coconut source)
    "handleToOutputStream",  #289 (line in Coconut source)
    "handleToStreams",  #290 (line in Coconut source)
    "inputStreamToHandle",  #291 (line in Coconut source)
    "outputStreamToHandle",  #292 (line in Coconut source)
    "streamPairToHandle",  #293 (line in Coconut source)
    "stdin",  #294 (line in Coconut source)
    "stdout",  #295 (line in Coconut source)
    "stderr",  #296 (line in Coconut source)
    "fromList",  #297 (line in Coconut source)
    "toList",  #298 (line in Coconut source)
    "outputToList",  #299 (line in Coconut source)
    "writeList",  #300 (line in Coconut source)
    "chunkList",  #301 (line in Coconut source)
    "chunkListWith",  #302 (line in Coconut source)
    "concatLists",  #303 (line in Coconut source)
    "listOutputStream",  #304 (line in Coconut source)
    "socketToStreams",  #305 (line in Coconut source)
    "socketToStreamsWithBufferSize",  #306 (line in Coconut source)
    "runInteractiveCommand",  #307 (line in Coconut source)
    "runInteractiveProcess",  #308 (line in Coconut source)
    "decodeUtf8",  #309 (line in Coconut source)
    "decodeUtf8With",  #310 (line in Coconut source)
    "encodeUtf8",  #311 (line in Coconut source)
    "fromVector",  #312 (line in Coconut source)
    "toVector",  #313 (line in Coconut source)
    "outputToVector",  #314 (line in Coconut source)
    "toMutableVector",  #315 (line in Coconut source)
    "outputToMutableVector",  #316 (line in Coconut source)
    "writeVector",  #317 (line in Coconut source)
    "chunkVector",  #318 (line in Coconut source)
    "vectorOutputStream",  #319 (line in Coconut source)
    "mutableVectorOutputStream",  #320 (line in Coconut source)
    "gunzip",  #321 (line in Coconut source)
    "decompress",  #322 (line in Coconut source)
    "gzip",  #323 (line in Coconut source)
    "compress",  #324 (line in Coconut source)
    "gzipBuilder",  #325 (line in Coconut source)
    "compressBuilder",  #326 (line in Coconut source)
    "CompressionLevel",  #327 (line in Coconut source)
    "defaultCompressionLevel"]  #328 (line in Coconut source)
