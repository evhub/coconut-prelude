#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9347a357

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_zlib_clock.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the zlib and clock packages."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



import gzip  #3 (line in Coconut source)
import zlib  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import IO  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import do  #8 (line in Coconut source)
from prelude import fromEnum  #8 (line in Coconut source)
from prelude import maxBound  #8 (line in Coconut source)
from prelude import minBound  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import toEnum  #8 (line in Coconut source)
from prelude.Codec.Compression import GZip  #9 (line in Coconut source)
from prelude.Codec.Compression import Zlib  #9 (line in Coconut source)
from prelude.Codec.Compression.Zlib import Raw  #10 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import CompressionStrategy  #11 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import decompress  #11 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import defaultDecompressParams as anyParams  #11 (line in Coconut source)
from prelude.Codec.Compression.Zlib.Internal import gzipOrZlibFormat  #11 (line in Coconut source)
from prelude.System.Clock import Clock  #14 (line in Coconut source)
from prelude.System.Clock import Monotonic  #14 (line in Coconut source)
from prelude.System.Clock import ProcessCPUTime  #14 (line in Coconut source)
from prelude.System.Clock import Realtime  #14 (line in Coconut source)
from prelude.System.Clock import ThreadCPUTime  #14 (line in Coconut source)
from prelude.System.Clock import TimeSpec  #14 (line in Coconut source)
from prelude.System.Clock import diffTimeSpec  #14 (line in Coconut source)
from prelude.System.Clock import fromNanoSecs  #14 (line in Coconut source)
from prelude.System.Clock import getRes  #14 (line in Coconut source)
from prelude.System.Clock import getTime  #14 (line in Coconut source)
from prelude.System.Clock import normalize  #14 (line in Coconut source)
from prelude.System.Clock import toNanoSecs  #14 (line in Coconut source)
from prelude.System.Clock.Seconds import Seconds  #28 (line in Coconut source)
from prelude.System.Clock import Seconds as S  #29 (line in Coconut source)
from prelude.tests.helpers import raised  #30 (line in Coconut source)

contents = b"the same words, " * 100  #32 (line in Coconut source)


def test_formats() -> None:  #35 (line in Coconut source)
    assert [m.decompress(m.compress(contents)) for m in (GZip, Zlib, Raw)] == [contents,] * 3  #36 (line in Coconut source)
    assert (gzip.decompress(GZip.compress(contents)), zlib.decompress(Zlib.compress(contents))) == (contents, contents)  #37 (line in Coconut source)
    assert zlib.decompress(Raw.compress(contents), -15) == contents  #38 (line in Coconut source)
    assert [m.decompress(m.compress(b"")) for m in (GZip, Zlib, Raw)] == [b"",] * 3  #39 (line in Coconut source)
    assert [decompress(gzipOrZlibFormat, anyParams, m.compress(contents)) for m in (GZip, Zlib)] == [contents,] * 2  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_formats)  #35 (line in Coconut source)


def test_gzip_members() -> None:  #43 (line in Coconut source)
    joined = GZip.compress(b"one ") + GZip.compress(b"two")  #44 (line in Coconut source)
    assert GZip.decompress(joined) == b"one two"  #45 (line in Coconut source)
    assert GZip.decompress(joined + b"\0\0") == b"one two"  #46 (line in Coconut source)
    assert GZip.decompressWith(GZip.defaultDecompressParams._replace(decompressAllMembers=False), joined) == b"one "  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gzip_members)  #43 (line in Coconut source)


def test_parameters() -> None:  #50 (line in Coconut source)
    params = GZip.defaultCompressParams  #51 (line in Coconut source)
    sizes = [  #52 (line in Coconut source)
        len(Zlib.compressWith(params._replace(compressLevel=level), contents))  #53 (line in Coconut source)
        for level in (Zlib.noCompression, Zlib.bestCompression)]  #54 (line in Coconut source)
    assert sizes[0] > len(contents) > sizes[1]  #56 (line in Coconut source)
    strategies: _coconut.typing.Sequence[CompressionStrategy] = [  #57 (line in Coconut source)
        GZip.defaultStrategy, GZip.filteredStrategy, GZip.huffmanOnlyStrategy, GZip.rleStrategy, GZip.fixedStrategy]  #58 (line in Coconut source)
    assert (  #60 (line in Coconut source)
        [Raw.decompress(Raw.compressWith(params._replace(compressStrategy=s), contents)) for s in strategies]  #61 (line in Coconut source)
        == [contents,] * 5)  #62 (line in Coconut source)
    small = params._replace(compressWindowBits=GZip.windowBits(9), compressMemoryLevel=GZip.minMemoryLevel)  #64 (line in Coconut source)
    assert GZip.decompress(GZip.compressWith(small, contents)) == contents  #65 (line in Coconut source)
    assert [type(raised(thunk)).__name__ for thunk in (  #66 (line in Coconut source)
        lambda: GZip.compressionLevel(10), lambda: GZip.windowBits(8), lambda: GZip.memoryLevel(0)  #67 (line in Coconut source)
        )] == ["ErrorCall",] * 3  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parameters)  #50 (line in Coconut source)


def test_dictionaries() -> None:  #71 (line in Coconut source)
    compressed = Zlib.compressWith(  #72 (line in Coconut source)
        Zlib.defaultCompressParams._replace(compressDictionary=Just(b"the same words")), contents)  #73 (line in Coconut source)
    given = lambda d: Zlib.decompressWith(Zlib.defaultDecompressParams._replace(decompressDictionary=Just(d)), compressed)  #75 (line in Coconut source)
    assert given(b"the same words") == contents  #76 (line in Coconut source)
    assert (isinstance)(raised(lambda: given(b"others")), Zlib.DictionaryMismatch)  #77 (line in Coconut source)
    assert (isinstance)(raised(lambda: Zlib.decompress(compressed)), Zlib.DictionaryRequired)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dictionaries)  #71 (line in Coconut source)


def test_decompress_errors() -> None:  #81 (line in Coconut source)
    assert (  #82 (line in Coconut source)
        str(raised(lambda: GZip.decompress(GZip.compress(contents)[:-3])))  #83 (line in Coconut source)
        == "Codec.Compression.Zlib: premature end of compressed data stream")  #84 (line in Coconut source)
    assert str(raised(lambda: GZip.decompress(b"not compressed"))) == (  #86 (line in Coconut source)
        "Codec.Compression.Zlib: compressed data stream format error (incorrect header check)")  #87 (line in Coconut source)
    with pytest.raises(GZip.TruncatedInput):  #89 (line in Coconut source)
        GZip.decompress(b"")  #90 (line in Coconut source)


# System.Clock:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_decompress_errors)  #81 (line in Coconut source)


def test_timespec() -> None:  #96 (line in Coconut source)
    assert (fromNanoSecs(1500000000), toNanoSecs(TimeSpec(1, 5))) == (TimeSpec(1, 500000000), 1000000005)  #97 (line in Coconut source)
    assert tuple(normalize(TimeSpec(1, -1))) == (0, 999999999)  #98 (line in Coconut source)
    assert TimeSpec(0, 1000000000) == TimeSpec(1, 0) and hash(TimeSpec(0, 1000000000)) == hash(TimeSpec(1, 0))  #99 (line in Coconut source)
    assert (TimeSpec(1, 5) + 10, TimeSpec(1, 0) - TimeSpec(2, 1), 2 * TimeSpec(1, 1)) == (  #100 (line in Coconut source)
        TimeSpec(1, 15), TimeSpec(-2, 999999999), TimeSpec(2, 2))  #101 (line in Coconut source)
    assert (diffTimeSpec(TimeSpec(1, 0), TimeSpec(2, 1)), abs(TimeSpec(-1, 0))) == (TimeSpec(1, 1), TimeSpec(1, 0))  #103 (line in Coconut source)
    assert TimeSpec(0, 2000000000) > TimeSpec(1, 5) >= TimeSpec(1, 5)  #104 (line in Coconut source)
    assert (fromEnum(TimeSpec(1, 1)), toEnum(5, TimeSpec)) == (1000000001, TimeSpec(0, 5))  #105 (line in Coconut source)
    assert show(TimeSpec(1, 5)) == "TimeSpec 1 5"  #106 (line in Coconut source)
    assert (minBound(Clock), fromEnum(maxBound(Clock))) == (Monotonic(), 5)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timespec)  #96 (line in Coconut source)


def test_clocks() -> None:  #110 (line in Coconut source)
    clocks: _coconut.typing.Sequence[Clock] = [Monotonic(), Realtime(), ProcessCPUTime(), ThreadCPUTime()]  #111 (line in Coconut source)

    @do  #113 (line in Coconut source)
    async def twice(clock: Clock) -> IO[(_coconut.typing.Tuple[TimeSpec, TimeSpec, TimeSpec])]:  #114 (line in Coconut source)
        first = await getTime(clock)  #115 (line in Coconut source)
        second = await getTime(clock)  #116 (line in Coconut source)
        res = await getRes(clock)  #117 (line in Coconut source)
        return pure((first, second, res))  #118 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(twice, None, lambda: {"Clock": lambda: Clock, "IO": lambda: IO, "_coconut": lambda: _coconut, "TimeSpec": lambda: TimeSpec})  #113 (line in Coconut source)


    times = [unIO(twice(clock)) for clock in clocks]  #120 (line in Coconut source)
    assert all((first <= second and 0 < toNanoSecs(res) <= 10**9 for first, second, res in times))  #121 (line in Coconut source)
    assert unIO(getTime(Realtime())).sec > 1600000000  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_clocks)  #110 (line in Coconut source)


def test_seconds() -> None:  #125 (line in Coconut source)
    half = S.fromNanoSecs(1500000000)  #126 (line in Coconut source)
    assert (half, half * 2, half / 3) == (Seconds("1.5"), 3, Seconds("0.5"))  #127 (line in Coconut source)
    assert (half.toTimeSpec, S.fromTimeSpec(TimeSpec(1, 5)), S.toNanoSecs(half)) == (  #128 (line in Coconut source)
        TimeSpec(1, 500000000), Seconds("1.000000005"), 1500000000)  #129 (line in Coconut source)
    assert (S.diffTimeSpec(Seconds(1), half), show(half)) == (Seconds("0.5"), "1.500000000")  #131 (line in Coconut source)
    assert unIO(S.getTime(Realtime())) > 1600000000 and unIO(S.getRes(Monotonic())) < 1  #132 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_seconds)  #125 (line in Coconut source)
