#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x60e7db3c

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../prelude-source/tests/test_binary_builder.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the builders, Data.Binary, and the rest of the text and bytestring packages."""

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



import io as _io  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #5 (line in Coconut source)
from fractions import Fraction  #6 (line in Coconut source)

import prelude.Data.Binary as Bin  #8 (line in Coconut source)
import prelude.Data.Binary.Builder as BinB  #9 (line in Coconut source)
import prelude.Data.ByteString as B  #10 (line in Coconut source)
import prelude.Data.ByteString.Builder as BB  #11 (line in Coconut source)
import prelude.Data.ByteString.Builder.Extra as BE  #12 (line in Coconut source)
import prelude.Data.ByteString.Builder.RealFloat as BR  #13 (line in Coconut source)
import prelude.Data.ByteString.Char8 as C  #14 (line in Coconut source)
import prelude.Data.ByteString.Lazy.Char8 as LC  #15 (line in Coconut source)
import prelude.Data.ByteString.Short as SB  #16 (line in Coconut source)
import prelude.Data.Text as Tx  #17 (line in Coconut source)
import prelude.Data.Text.Encoding as TE  #18 (line in Coconut source)
import prelude.Data.Text.Encoding.Error as TEE  #19 (line in Coconut source)
import prelude.Data.Text.IO.Utf8 as U8  #20 (line in Coconut source)
import prelude.Data.Text.Lazy as TL  #21 (line in Coconut source)
import prelude.Data.Text.Lazy.Builder as TB  #22 (line in Coconut source)
from prelude import Just  #23 (line in Coconut source)
from prelude import nothing  #23 (line in Coconut source)
from prelude import Maybe  #23 (line in Coconut source)
from prelude import Either  #23 (line in Coconut source)
from prelude import Left  #23 (line in Coconut source)
from prelude import Right  #23 (line in Coconut source)
from prelude import unIO  #23 (line in Coconut source)
from prelude import mempty  #23 (line in Coconut source)
from prelude import mconcat  #23 (line in Coconut source)
from prelude import mapM_  #23 (line in Coconut source)
from prelude import pure  #23 (line in Coconut source)
from prelude import alt  #23 (line in Coconut source)
from prelude import Ordering  #23 (line in Coconut source)
from prelude import lt  #23 (line in Coconut source)
from prelude import gt  #23 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #40 (line in Coconut source)
from prelude import _coconut_op_U21_U3f  #40 (line in Coconut source)
from prelude.Control.Monad import replicateM  #41 (line in Coconut source)
from prelude.Control.Monad.State import State  #42 (line in Coconut source)
from prelude.Control.Monad.State import runState  #42 (line in Coconut source)
from prelude.Data.Binary.Get import Get  #43 (line in Coconut source)
from prelude.Data.Binary.Get import Decoder  #43 (line in Coconut source)
from prelude.Data.Binary.Get import Partial  #43 (line in Coconut source)
from prelude.Data.Binary.Get import Done  #43 (line in Coconut source)
from prelude.Data.Binary.Get import Fail  #43 (line in Coconut source)
from prelude.Data.Binary.Get import runGet  #43 (line in Coconut source)
from prelude.Data.Binary.Get import runGetOrFail  #43 (line in Coconut source)
from prelude.Data.Binary.Get import runGetState  #43 (line in Coconut source)
from prelude.Data.Binary.Get import runGetIncremental  #43 (line in Coconut source)
from prelude.Data.Binary.Get import pushChunk  #43 (line in Coconut source)
from prelude.Data.Binary.Get import pushChunks  #43 (line in Coconut source)
from prelude.Data.Binary.Get import pushEndOfInput  #43 (line in Coconut source)
from prelude.Data.Binary.Get import getWord8  #43 (line in Coconut source)
from prelude.Data.Binary.Get import getWord16be  #43 (line in Coconut source)
from prelude.Data.Binary.Get import getInt32le  #43 (line in Coconut source)
from prelude.Data.Binary.Get import getDoublebe  #43 (line in Coconut source)
from prelude.Data.Binary.Get import getFloatle  #43 (line in Coconut source)
from prelude.Data.Binary.Get import getByteString  #43 (line in Coconut source)
from prelude.Data.Binary.Get import getLazyByteStringNul  #43 (line in Coconut source)
from prelude.Data.Binary.Get import getRemainingLazyByteString  #43 (line in Coconut source)
from prelude.Data.Binary.Get import isEmpty  #43 (line in Coconut source)
from prelude.Data.Binary.Get import bytesRead  #43 (line in Coconut source)
from prelude.Data.Binary.Get import remaining  #43 (line in Coconut source)
from prelude.Data.Binary.Get import isolate  #43 (line in Coconut source)
from prelude.Data.Binary.Get import lookAhead  #43 (line in Coconut source)
from prelude.Data.Binary.Get import lookAheadM  #43 (line in Coconut source)
from prelude.Data.Binary.Get import lookAheadE  #43 (line in Coconut source)
from prelude.Data.Binary.Get import label  #43 (line in Coconut source)
from prelude.Data.Binary.Get import skip  #43 (line in Coconut source)
from prelude.Data.Binary.Put import Put  #74 (line in Coconut source)
from prelude.Data.Binary.Put import PutM  #74 (line in Coconut source)
from prelude.Data.Binary.Put import runPut  #74 (line in Coconut source)
from prelude.Data.Binary.Put import runPutM  #74 (line in Coconut source)
from prelude.Data.Binary.Put import putWord8  #74 (line in Coconut source)
from prelude.Data.Binary.Put import putWord16be  #74 (line in Coconut source)
from prelude.Data.Binary.Put import putInt32le  #74 (line in Coconut source)
from prelude.Data.Binary.Put import putDoublebe  #74 (line in Coconut source)
from prelude.Data.Binary.Put import putFloatle  #74 (line in Coconut source)
from prelude.Data.Binary.Put import putByteString  #74 (line in Coconut source)
from prelude.Data.Binary.Put import putStringUtf8  #74 (line in Coconut source)
from prelude.Data.Int import Int  #87 (line in Coconut source)
from prelude.Data.Int import Int16  #87 (line in Coconut source)
from prelude.Data.List.NonEmpty import NonEmpty  #88 (line in Coconut source)
from prelude.Data.Sequence import Seq  #89 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.Int import decimal  #90 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.Int import hexadecimal  #90 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import formatRealFloat  #91 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import realFloat  #91 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Exponent  #91 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Fixed  #91 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder.RealFloat import Generic  #91 (line in Coconut source)
from prelude.Data.Word import Word8  #92 (line in Coconut source)
from prelude.Data.Word import Word32  #92 (line in Coconut source)
from prelude.System.IO.Error import isDoesNotExistError  #93 (line in Coconut source)
from prelude.tests.helpers import raised  #94 (line in Coconut source)


@_coconut_tco  #97 (line in Coconut source)
def built(builder: BB.Builder) -> bytes:  #97 (line in Coconut source)
    return _coconut_tail_call_of(BB.toLazyByteString)(builder)  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(built)  #97 (line in Coconut source)


def test_bytestring_builder() -> None:  #100 (line in Coconut source)
    assert (  #101 (line in Coconut source)
        built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BB.word8(1), BB.word16BE(258)), BB.word32LE(1)), BB.int16LE(-2))) == b"\x01\x01\x02\x01\0\0\0\xfe\xff")  #102 (line in Coconut source)
    assert built((_coconut_op_U3c_U3e)(BB.doubleBE(1.5), BB.floatLE(-2.0))) == b"\x3f\xf8\0\0\0\0\0\0" + b"\0\0\0\xc0"  #104 (line in Coconut source)
    assert built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BB.char7("\xe9"), BB.string8("\u0141b")), BB.charUtf8("\xe9"))) == b"iAb\xc3\xa9"  #105 (line in Coconut source)
    assert built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BB.intDec(-42), BB.wordHex(255)), BB.word16HexFixed(255)), BB.int8HexFixed(-1))) == b"-42ff00ffff"  #106 (line in Coconut source)
    assert built((_coconut_op_U3c_U3e)(BB.doubleHexFixed(1.5), BB.byteStringHex(b"\x01\xab"))) == b"3ff800000000000001ab"  #107 (line in Coconut source)
    assert built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BB.doubleDec(1e7), BB.char7(" ")), BB.doubleDec(0.1))) == b"1.0e7 0.1"  #108 (line in Coconut source)
# a single only has the digits it needs, though the double nearest to it has more
    assert built(BB.floatDec(0.10000000149011612)) == b"0.1"  #110 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: BB.word8(256))), OverflowError)  #111 (line in Coconut source)
    assert built(BE.word16Host(1)) in (b"\0\x01", b"\x01\0") and built(BE.flush) == b""  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytestring_builder)  #100 (line in Coconut source)


def test_builders_are_monoids() -> None:  #115 (line in Coconut source)
    a, b = BB.char7("a"), BB.char7("b")  #116 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(a, b)), a) == (_coconut_op_U3c_U3e)(a, ((_coconut_op_U3c_U3e)(b, a))) and (_coconut_op_U3c_U3e)(a, mempty) == a and (_coconut_op_U3c_U3e)(mempty, a) == a  #117 (line in Coconut source)
    assert mconcat([a, b]) == BB.string7("ab") != BB.string7("ba") and hash((_coconut_op_U3c_U3e)(a, b)) == hash(BB.string7("ab"))  #118 (line in Coconut source)
# 100,000 pieces appended on either side don't overflow the stack or take quadratic time
    digits = [BB.intDec(n % 10) for n in range(100000)]  #120 (line in Coconut source)
    assert built(reduce((_coconut_op_U3c_U3e), digits)) == built(reduce(lambda acc, d: (_coconut_op_U3c_U3e)(d, acc), digits[::-1])) == b"0123456789" * 10000  #121 (line in Coconut source)
    out = _io.BytesIO()  #122 (line in Coconut source)
    unIO(BB.hPutBuilder(out, (_coconut_op_U3c_U3e)(a, b)))  #123 (line in Coconut source)
    assert out.getvalue() == b"ab"  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builders_are_monoids)  #115 (line in Coconut source)


def test_float_formats() -> None:  #127 (line in Coconut source)
    fmt = lambda f, x: built(BR.formatDouble(f, x))  #128 (line in Coconut source)
    assert [fmt(f, 12345.678) for f in (BR.standard(1), BR.standardDefaultPrecision, BR.scientific, BR.generic)] == [  #129 (line in Coconut source)
        b"12345.7", b"12345.678", b"1.2345678e4", b"12345.678"]  #130 (line in Coconut source)
    assert built(BR.formatFloat(BR.scientific, 0.1)) == b"1.0e-1"  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_float_formats)  #127 (line in Coconut source)


def test_text_builder() -> None:  #135 (line in Coconut source)
    row = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(decimal(-5), TB.singleton(",")), hexadecimal(255)), TB.fromText(",")), realFloat(0.01))  #136 (line in Coconut source)
    assert TB.toLazyText(row) == "-5,ff,1.0e-2" == TB.toLazyTextWith(16, row)  #137 (line in Coconut source)
    assert [TB.toLazyText(formatRealFloat(f, Just(2), 1234.5)) for f in (Exponent(), Fixed(), Generic())] == [  #138 (line in Coconut source)
        "1.23e3", "1234.50", "1234.50"]  #139 (line in Coconut source)
    assert "negative" in str(raised(_coconut_implicit_lambda(lambda _=None: hexadecimal(-1))))  #141 (line in Coconut source)
    assert TL.toChunks("ab") == ["ab",] and TL.toChunks("") == [] and TL.fromChunks(["a", "b"]) == "ab"  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_builder)  #135 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def packet() -> Get[(_coconut.typing.Tuple[int, bytes])]:  #145 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(lambda kind: getWord16be.__bind__(lambda size: getByteString(size).__fmap__(lambda payload: (kind, payload))))  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packet)  #145 (line in Coconut source)


def test_get() -> None:  #149 (line in Coconut source)
    assert runGet(packet(), b"\x01\0\x03abcd") == (1, b"abc")  #150 (line in Coconut source)
    assert runGetOrFail(packet(), b"\x01\0\x03abcd") == Right((b"d", 6, (1, b"abc")))  #151 (line in Coconut source)
    assert runGetOrFail(packet(), b"\x01\0\x03ab") == Left((b"ab", 3, "not enough bytes"))  #152 (line in Coconut source)
    assert "Data.Binary.Get.runGet at position 3: not enough bytes" in str(  #153 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: runGet(packet(), b"\x01\0\x03ab"))))  #154 (line in Coconut source)
    assert runGetState(getWord8, b"\x05rest", 10) == (5, b"rest", 11)  #156 (line in Coconut source)
    assert runGet(getInt32le, b"\xfe\xff\xff\xff") == -2  #157 (line in Coconut source)
    assert runGet(getDoublebe, b"\x3f\xf8\0\0\0\0\0\0") == 1.5 and runGet(getFloatle, b"\0\0\0\xc0") == -2.0  #158 (line in Coconut source)
    assert runGet(getLazyByteStringNul.__bind__(lambda a: getRemainingLazyByteString.__fmap__(lambda b: (a, b))), b"ab\0cd") == (  #159 (line in Coconut source)
        b"ab", b"cd")  #160 (line in Coconut source)
    assert runGet(replicateM(3, getWord8), b"\x01\x02\x03") == [1, 2, 3]  #162 (line in Coconut source)
    assert runGet(skip(1).__bind__(_coconut_implicit_lambda(lambda _=None: remaining)), b"abc") == 2  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get)  #149 (line in Coconut source)


def test_get_combinators() -> None:  #166 (line in Coconut source)
    fails = getWord8.__bind__(_coconut_implicit_lambda(lambda _=None: Get.__fail__("no")))  #167 (line in Coconut source)
    assert runGet((alt)(fails, getWord16be), b"\x01\x02") == 258  #168 (line in Coconut source)
    assert runGet(lookAhead(getWord8).__bind__(lambda a: getWord8.__fmap__(lambda b: (a, b))), b"\x07") == (7, 7)  #169 (line in Coconut source)
    maybe_a: Get[Maybe[int]] = getWord8.__fmap__(lambda x: Just(x) if x == 97 else nothing)  #170 (line in Coconut source)
    assert [runGet(lookAheadM(maybe_a).__bind__(_coconut_implicit_lambda(lambda _=None: bytesRead)), bs) for bs in (b"a", b"b")] == [1, 0]  #171 (line in Coconut source)
    either_a: Get[Either[int, int]] = getWord8.__fmap__(lambda x: Right(x) if x == 97 else Left(x))  #172 (line in Coconut source)
    assert [runGet(lookAheadE(either_a).__bind__(_coconut_implicit_lambda(lambda _=None: bytesRead)), bs) for bs in (b"a", b"b")] == [1, 0]  #173 (line in Coconut source)
    assert runGetOrFail(label("outer", label("inner", fails)), b"\x01") == Left((b"", 1, "no\ninner\nouter"))  #174 (line in Coconut source)
    assert runGet(isEmpty, b"") is True and runGet(isEmpty, b"a") is False  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_combinators)  #166 (line in Coconut source)


def test_isolate() -> None:  #178 (line in Coconut source)
    both = lambda m: m.__bind__(lambda x: getRemainingLazyByteString.__fmap__(lambda rest: (x, rest)))  #179 (line in Coconut source)
    assert runGet(both(isolate(2, getRemainingLazyByteString)), b"abcd") == (b"ab", b"cd")  #180 (line in Coconut source)
# bytesRead counts from the start of the isolate, and isEmpty is about its end
    inner = getWord8.__bind__(_coconut_implicit_lambda(lambda _=None: bytesRead.__bind__(lambda n: isEmpty.__fmap__(lambda e: (n, e)))))  #182 (line in Coconut source)
    assert runGet(skip(1).__bind__(_coconut_implicit_lambda(lambda _=None: isolate(1, inner))), b"abc") == (1, True)  #183 (line in Coconut source)
    assert runGetOrFail(isolate(1, getWord16be), b"abc") == Left((b"abc", 0, "not enough bytes"))  #184 (line in Coconut source)
    assert runGetOrFail(isolate(2, getWord8), b"abc") == Left(  #185 (line in Coconut source)
        (b"bc", 1, "isolate: the decoder consumed 1 bytes which is less than the expected 2 bytes"))  #186 (line in Coconut source)
    assert runGetOrFail(isolate(-1, getWord8), b"abc") == Left((b"abc", 0, "isolate: negative size"))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_isolate)  #178 (line in Coconut source)


def done(decoder: Decoder) -> (_coconut.typing.Tuple[bytes, int, T.Any]):  #191 (line in Coconut source)
    _coconut_match_to_0 = decoder  #192 (line in Coconut source)
    _coconut_match_check_0 = False  #192 (line in Coconut source)
    if TYPE_CHECKING:  #192 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut_sentinel  #192 (line in Coconut source)
        _coconut_match_set_name_offset = _coconut_sentinel  #192 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #192 (line in Coconut source)
        rest = _coconut_sentinel  #192 (line in Coconut source)
        offset = _coconut_sentinel  #192 (line in Coconut source)
        x = _coconut_sentinel  #192 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Done):  #192 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Done, 'Done', 3)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #192 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #192 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut_match_temp_0[1]  #192 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[2]  #192 (line in Coconut source)
            _coconut_match_check_0 = True  #192 (line in Coconut source)
    if _coconut_match_check_0:  #192 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #192 (line in Coconut source)
        offset = _coconut_match_set_name_offset  #192 (line in Coconut source)
        x = _coconut_match_set_name_x  #192 (line in Coconut source)
    if _coconut_match_check_0:  #192 (line in Coconut source)
        return (rest, offset, x)  #193 (line in Coconut source)
    elif TYPE_CHECKING:  #193 (line in Coconut source)
        try: assert not _coconut.isinstance(decoder, _coconut.unhandled_data_type(Done, 3)[0] or Done)  #193 (line in Coconut source)
        finally: pass  #193 (line in Coconut source)
    raise AssertionError(decoder)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(done)  #191 (line in Coconut source)


def test_incremental_get() -> None:  #197 (line in Coconut source)
    start = runGetIncremental(packet())  #198 (line in Coconut source)
    assert (isinstance)(start, Partial)  #199 (line in Coconut source)
    assert done(pushChunks(start, [b"\x01", b"\0", b"", b"\x03a", b"bcd"])) == (b"d", 6, (1, b"abc"))  #200 (line in Coconut source)
# a Partial decoder can be resumed more than once
    one = pushChunk(start, b"\x01\0\x01")  #202 (line in Coconut source)
    assert [done(pushChunk(one, bs)) for bs in (b"a", b"bc")] == [(b"", 4, (1, b"a")), (b"c", 4, (1, b"b"))]  #203 (line in Coconut source)
    assert pushEndOfInput(one) == Fail(b"", 3, "not enough bytes")  #204 (line in Coconut source)
# going back to input from several chunks ago
    second = runGetIncremental((alt)(getByteString(3).__bind__(_coconut_implicit_lambda(lambda _=None: Get.__fail__("no"))), getByteString(4)))  #206 (line in Coconut source)
    assert done(pushChunks(second, [b"a", b"b", b"c", b"d"])) == (b"", 4, b"abcd")  #207 (line in Coconut source)
    assert done(pushEndOfInput(pushChunk(runGetIncremental(isEmpty), b""))) == (b"", 0, True)  #208 (line in Coconut source)
    assert done(pushChunk(pushChunk(runGetIncremental(getWord8), b"a"), b"b")) == (b"b", 1, 97)  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_incremental_get)  #197 (line in Coconut source)


def test_get_is_stack_safe() -> None:  #212 (line in Coconut source)
    @_coconut_tco  #213 (line in Coconut source)
    def total(n: int, acc: int) -> Get[int]:  #213 (line in Coconut source)
        if n:  #214 (line in Coconut source)
            return _coconut_tail_call_of(getWord8.__bind__)(lambda x: total(n - 1, acc + x))  #214 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(acc)  #214 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(total, None, lambda: {"int": lambda: int, "Get": lambda: Get})  #213 (line in Coconut source)


    assert runGet(total(50000, 0), b"\x01" * 50000) == 50000  #216 (line in Coconut source)
    left = reduce(lambda m, _: m.__bind__(lambda x: getWord8.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))), range(20000), getWord8)  #217 (line in Coconut source)
    assert runGet(left, b"\x01" * 20001) == 20001  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_is_stack_safe)  #212 (line in Coconut source)


def test_put() -> None:  #221 (line in Coconut source)
    header = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(putWord8(1), putWord16be(3)), putByteString(b"abc"))  #222 (line in Coconut source)
    assert runPut(header) == b"\x01\0\x03abc"  #223 (line in Coconut source)
    assert runPutM(putWord8(1).__bind__(_coconut_implicit_lambda(lambda _=None: PutM.__pure__("result")))) == ("result", b"\x01")  #224 (line in Coconut source)
    assert runPut(mapM_(putWord8, [1, 2, 3])) == b"\x01\x02\x03" and runPut(pure(())) == b"" == runPut(mempty)  #225 (line in Coconut source)
    assert runPut((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(putInt32le(-2), putDoublebe(1.5)), putFloatle(-2.0)), putStringUtf8("\xe9"))) == (  #226 (line in Coconut source)
        b"\xfe\xff\xff\xff\x3f\xf8\0\0\0\0\0\0\0\0\0\xc0\xc3\xa9")  #227 (line in Coconut source)
    assert built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BinB.singleton(1), BinB.putWord16be(2)), BinB.empty)) == b"\x01\0\x02"  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_put)  #221 (line in Coconut source)


size = lambda n: n.to_bytes(8, "big")  #232 (line in Coconut source)


def test_binary_format() -> None:  #235 (line in Coconut source)
    assert Bin.encode(5) == b"\0" + b"\0\0\0\x05" and Bin.encode(-1) == b"\0" + b"\xff" * 4  #236 (line in Coconut source)
# a bigger Integer is its sign and its bytes, the lowest first
    assert Bin.encode(2**32) == b"\x01\x01" + size(5) + b"\0\0\0\0\x01"  #238 (line in Coconut source)
    assert Bin.encode(-(2**32)) == b"\x01\xff" + size(5) + b"\0\0\0\0\x01"  #239 (line in Coconut source)
    assert Bin.encode(Int(5)) == size(5) and Bin.encode(Word8(5)) == b"\x05" and Bin.encode(Int16(-2)) == b"\xff\xfe"  #240 (line in Coconut source)
    assert Bin.encode("h\xe9") == size(3) + b"h\xc3\xa9" and Bin.encode(b"ab") == size(2) + b"ab"  #241 (line in Coconut source)
    assert Bin.encode((True, None, Word8(1))) == b"\x01\x01" and Bin.encode([True,]) == size(1) + b"\x01"  #242 (line in Coconut source)
    assert Bin.encode(Just(False)) == b"\x01\0" and Bin.encode(nothing) == b"\0" == Bin.encode(lt)  #243 (line in Coconut source)
    assert (  #244 (line in Coconut source)
        Bin.encode(Right(True)) == b"\x01\x01"  #245 (line in Coconut source)
        and Bin.encode({Word8(2): True, Word8(1): False}) == size(2) + b"\x01\0\x02\x01")  #246 (line in Coconut source)
# 1.5 == 6755399441055744 * 2**-52
    assert Bin.encode(1.5) == Bin.encode(6755399441055744) + (-52).to_bytes(8, "big", signed=True)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_format)  #235 (line in Coconut source)


class Point(_coconut.typing.NamedTuple("Point", [("x", 'Word8'), ("y", 'Word8')])):  #252 (line in Coconut source)
    __slots__ = ()  #252 (line in Coconut source)
    _coconut_is_data = True  #252 (line in Coconut source)
    __match_args__ = ('x', 'y')  #252 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #252 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #252 (line in Coconut source)
    def __eq__(self, other):  #252 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #252 (line in Coconut source)
    def __hash__(self):  #252 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #252 (line in Coconut source)
    if not TYPE_CHECKING:  #252 (line in Coconut source)
        x: Word8  #252 (line in Coconut source)
        y: Word8  #252 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #252 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #252 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #252 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #252 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #252 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #252 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #252 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #252 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #255 (line in Coconut source)
    __slots__ = ()  #255 (line in Coconut source)
    if TYPE_CHECKING:  #255 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Polygon], _coconut.typing.Type[NoShape]], ...]]'  #255 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #255 (line in Coconut source)
    else:  #255 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Polygon', 'NoShape')  #255 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #255 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.typing.NamedTuple("Circle", [("center", 'Point'), ("radius", 'float')]), _coconut.union_variant):  #256 (line in Coconut source)
    __slots__ = ()  #256 (line in Coconut source)
    _coconut_is_data = True  #256 (line in Coconut source)
    __match_args__ = ('center', 'radius')  #256 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #256 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #256 (line in Coconut source)
    def __eq__(self, other):  #256 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #256 (line in Coconut source)
    def __hash__(self):  #256 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #256 (line in Coconut source)
    if not TYPE_CHECKING:  #256 (line in Coconut source)
        center: Point  #256 (line in Coconut source)
        radius: float  #256 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #256 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #256 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #256 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #256 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #256 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (center, radius,) = _coconut.data_field_getters(2)  #256 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #256 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('center', 'radius'))  #256 (line in Coconut source)
class Polygon(_coconut_union_Shape, _coconut.typing.NamedTuple("Polygon", [("points", 'T.List[Point]'), ("name", 'Maybe[str]')]), _coconut.union_variant):  #257 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    _coconut_is_data = True  #257 (line in Coconut source)
    __match_args__ = ('points', 'name')  #257 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #257 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #257 (line in Coconut source)
    def __eq__(self, other):  #257 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #257 (line in Coconut source)
    def __hash__(self):  #257 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #257 (line in Coconut source)
    if not TYPE_CHECKING:  #257 (line in Coconut source)
        points: T.List[Point]  #257 (line in Coconut source)
        name: Maybe[str]  #257 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #257 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #257 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #257 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #257 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #257 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (points, name,) = _coconut.data_field_getters(2)  #257 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #257 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('points', 'name'))  #257 (line in Coconut source)
class NoShape(_coconut_union_Shape, _coconut.collections.namedtuple("NoShape", ()), _coconut.union_variant):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ()  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)



if TYPE_CHECKING:  #255 (line in Coconut source)
    Shape = Circle | Polygon | NoShape  #255 (line in Coconut source)
else:  #255 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Polygon, NoShape)  #255 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #255 (line in Coconut source)
    Shape = _coconut_union_Shape  #255 (line in Coconut source)

if TYPE_CHECKING:  #261 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, Maybe[str]])')  # type: _coconut.typing.TypeAlias  #261 (line in Coconut source)
else:  #261 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, Maybe[str]])', _coconut.globals())  #261 (line in Coconut source)



values: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = [  #264 (line in Coconut source)
    (int, 0),  #265 (line in Coconut source)
    (int, 2**31),  #266 (line in Coconut source)
    (int, -(2**31)),  #267 (line in Coconut source)
    (int, -(10**30)),  #268 (line in Coconut source)
    (Word32, Word32(2**32 - 1)),  #269 (line in Coconut source)
    (float, -0.1),  #270 (line in Coconut source)
    (float, 0.0),  #271 (line in Coconut source)
    (str, "\u3042\U0001f600"),  #272 (line in Coconut source)
    (Pair, (1, Just("a"))),  #273 (line in Coconut source)
    (T.List[Pair], [(1, nothing), (2, Just(""))]),  #274 (line in Coconut source)
    (T.Tuple[int, ...], (1, 2, 3)),  #275 (line in Coconut source)
    (T.Mapping[str, T.List[int]], _coconut_frozendict({"a": [1,], "b": []})),  #276 (line in Coconut source)
    (T.FrozenSet[int], frozenset({3, 1, 2})),  #277 (line in Coconut source)
    (Either[int, str], Left(1)),  #278 (line in Coconut source)
    (Either[int, str], Right("a")),  #279 (line in Coconut source)
    (Fraction, Fraction(-3, 7)),  #280 (line in Coconut source)
    (NonEmpty[int], NonEmpty(1, [2, 3])),  #281 (line in Coconut source)
    (Seq[int], Seq(1, 2, 3)),  #282 (line in Coconut source)
    (Ordering, gt),  #283 (line in Coconut source)
    (Shape, Circle(Point(Word8(1), Word8(2)), 1.5)),  #284 (line in Coconut source)
    (Shape, Polygon([Point(Word8(1), Word8(2)),], Just("p"))),  #285 (line in Coconut source)
    (Shape, NoShape()),  #286 (line in Coconut source)
    (type(None), None)]  #287 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #264 (line in Coconut source)


def test_binary_round_trips() -> None:  #291 (line in Coconut source)
# (without its type, a tuple is a Haskell tuple, whose size isn't encoded)
    untyped = [(tp, x) for tp, x in values if tp != T.Tuple[int, ...]]  #293 (line in Coconut source)
    assert [Bin.decode(tp, Bin.encode(x)) for tp, x in untyped] == [x for _, x in untyped]  #294 (line in Coconut source)
    assert [Bin.decode(tp, Bin.encode(x, tp)) for tp, x in values] == [x for _, x in values]  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_round_trips)  #291 (line in Coconut source)


def test_binary_of_data_types() -> None:  #298 (line in Coconut source)
# a field is encoded as the type it's annotated with, and a union's variant is numbered
    one: T.Any = 1  #300 (line in Coconut source)
    assert Bin.encode(Point(one, Word8(2))) == b"\x01\x02" == Bin.encode((1, 2), T.Tuple[Word8, Word8])  #301 (line in Coconut source)
    assert Bin.encode(NoShape()) == b"\x02"  #302 (line in Coconut source)
    assert Bin.decodeOrFail(Shape, b"\x03") == Left((b"", 1, "Unknown encoding for constructor"))  #303 (line in Coconut source)
    assert Bin.decodeOrFail(bool, b"\x02rest") == Left((b"rest", 1, "Could not map value 2 to Bool"))  #304 (line in Coconut source)
    assert Bin.decodeOrFail(T.List[int], size(10)) == Left((b"", 8, "not enough bytes"))  #305 (line in Coconut source)
    assert (  #306 (line in Coconut source)
        (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Bin.encode(object()))), TypeError) and  #307 (line in Coconut source)
        (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Bin.decode(T.Any, b""))), TypeError))  #308 (line in Coconut source)
    numbers = [*range(20000),]  #310 (line in Coconut source)
    assert Bin.decode(T.List[int], Bin.encode(numbers)) == numbers  #311 (line in Coconut source)
    assert runPut(Bin.putList([True,])) == size(1) + b"\x01"  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_of_data_types)  #298 (line in Coconut source)


class Celsius():  #315 (line in Coconut source)
    """A type with its own format."""  #316 (line in Coconut source)

    def __init__(self, degrees: int) -> None:  #318 (line in Coconut source)
        self.degrees = degrees  # NOQA (initialization)  #319 (line in Coconut source)


    @_coconut_tco  #321 (line in Coconut source)
    def __putBinary__(self) -> Put:  #321 (line in Coconut source)
        return _coconut_tail_call_of(putWord8)(self.degrees + 100)  #321 (line in Coconut source)


    @staticmethod  #323 (line in Coconut source)
    @_coconut_tco  #324 (line in Coconut source)
    def __getBinary__() -> Get[T.Any]:  #324 (line in Coconut source)
        return _coconut_tail_call_of(getWord8.__fmap__)(lambda n: Celsius(n - 100))  #324 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #324 (line in Coconut source)

def test_binary_instances() -> None:  #327 (line in Coconut source)
    assert Bin.encode([Celsius(20),]) == size(1) + b"\x78"  #328 (line in Coconut source)
    assert Bin.decode(T.List[Celsius], size(1) + b"\x78")[0].degrees == 20  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_instances)  #327 (line in Coconut source)


def test_binary_files(tmp_path: T.Any) -> None:  #332 (line in Coconut source)
    path = str(tmp_path / "data")  #333 (line in Coconut source)
    unIO(Bin.encodeFile(path, {"a": 1}))  #334 (line in Coconut source)
    assert unIO(Bin.decodeFile(T.Mapping[str, int], path)) == {"a": 1}  #335 (line in Coconut source)
    assert unIO(Bin.decodeFileOrFail(bool, path)) == Right(False)  #336 (line in Coconut source)
    assert isDoesNotExistError(T.cast(T.Any, raised(_coconut_implicit_lambda(lambda _=None: unIO(Bin.decodeFile(int, path + "x"))))))  #337 (line in Coconut source)
    unIO(U8.writeFile(path, "\xe9\r\n"))  #338 (line in Coconut source)
    unIO(U8.appendFile(path, "b"))  #339 (line in Coconut source)
    assert unIO(U8.readFile(path)) == "\xe9\r\nb" and unIO(B.readFile(path)) == b"\xc3\xa9\r\nb"  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_files)  #332 (line in Coconut source)


def test_text_gaps() -> None:  #343 (line in Coconut source)
# the examples in Data.Text's documentation
    counting = lambda step: (lambda c: State(lambda i: (ord(c) == i, i + step)))  #345 (line in Coconut source)
    assert runState(Tx.spanM(counting(1), "abcefg"), 97) == (("abc", "efg"), 101)  #346 (line in Coconut source)
    assert runState(Tx.spanEndM(counting(-1), "tuvxyz"), 122) == (("tuv", "xyz"), 118)  #347 (line in Coconut source)
    assert Tx.splitOnNE("aaa", "aaaXaaaXaaaXaaa") == NonEmpty("", ["X", "X", "X", ""])  #348 (line in Coconut source)
    assert Tx.splitNE((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), "abc") == NonEmpty("a", ["c",]) and Tx.initsNE("ab") == NonEmpty("", ["a", "ab"])  #349 (line in Coconut source)
    assert Tx.tailsNE("ab") == NonEmpty("ab", ["b", ""]) and Tx.show([1,]) == "[1]"  #350 (line in Coconut source)
    assert (Tx.measureOff(2, "\xe9ab"), Tx.measureOff(5, "ab"), Tx.measureOff(0, "")) == (3, -2, 0)  #351 (line in Coconut source)
    assert Tx.foldlM_(lambda acc, c: Just(acc + c) if c != "x" else nothing, "", "ab") == Just("ab")  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_gaps)  #343 (line in Coconut source)


def test_text_encoding() -> None:  #355 (line in Coconut source)
    bad = b"a\xffb\xe3\x81"  #356 (line in Coconut source)
    assert TE.decodeUtf8With(TEE.lenientDecode, bad) == "a\ufffdb\ufffd" == TE.decodeUtf8Lenient(bad)  #357 (line in Coconut source)
    assert TE.decodeUtf8With(TEE.ignore, bad) == "ab" and TE.decodeUtf8With(TEE.replace("?"), bad) == "a?b?"  #358 (line in Coconut source)
    assert "'\\xff'" in str(raised(_coconut_implicit_lambda(lambda _=None: TE.decodeUtf8With(TEE.strictDecode, bad))))  #359 (line in Coconut source)
    assert (  #360 (line in Coconut source)
        TE.decodeUtf16BE(TE.encodeUtf16BE("a\U0001f600"))  #361 (line in Coconut source)
        == "a\U0001f600"  #362 (line in Coconut source)
        == TE.decodeUtf32BE(TE.encodeUtf32BE("a\U0001f600")))  #363 (line in Coconut source)
    assert TE.decodeASCII_(b"ab") == Just("ab") and TE.decodeASCII_(bad) == nothing  #365 (line in Coconut source)
    assert TE.decodeASCIIPrefix(bad) == ("a", Just((0xff, b"b\xe3\x81"))) and TE.decodeASCIIPrefix(b"ab") == (  #366 (line in Coconut source)
        "ab", nothing)  #367 (line in Coconut source)
    assert (  #369 (line in Coconut source)
        built((_coconut_op_U3c_U3e)(TE.encodeUtf8Builder("\xe9"), TE.encodeUtf8BuilderEscaped(lambda b: BB.wordHex(b), "a\xe9")))  #370 (line in Coconut source)
        == b"\xc3\xa961\xc3\xa9")  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_encoding)  #355 (line in Coconut source)


def test_streaming_utf8() -> None:  #375 (line in Coconut source)
    whole = "a\xe9\u3042\U0001f600z".encode("utf-8")  #376 (line in Coconut source)
    first = TE.streamDecodeUtf8(whole[:5])  #377 (line in Coconut source)
    assert (first.text, first.undecoded) == ("a\xe9", b"\xe3\x81")  #378 (line in Coconut source)
    second = first.more(whole[5:8])  #379 (line in Coconut source)
    assert (second.text, second.undecoded, second.more(whole[8:]).text) == ("\u3042", b"\xf0\x9f", "\U0001f600z")  #380 (line in Coconut source)
# every way to split the input gives the same text
    halves = [(TE.streamDecodeUtf8(whole[:n]), whole[n:]) for n in range(len(whole) + 1)]  #382 (line in Coconut source)
    assert all((d.text + d.more(rest).text == whole.decode("utf-8") for d, rest in halves))  #383 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: TE.streamDecodeUtf8(b"\xff"))), TEE.UnicodeException)  #384 (line in Coconut source)
    state = TE.Utf8State(b"\xe3")  #385 (line in Coconut source)
    assert TE.validateUtf8Chunk(b"a\xe3") == (1, Just(state))  #386 (line in Coconut source)
    assert (  #387 (line in Coconut source)
        TE.validateUtf8More(state, b"\x81\x82b") == (3, Just(TE.startUtf8State))  #388 (line in Coconut source)
        and TE.validateUtf8More(state, b"b") == (-1, nothing))  #389 (line in Coconut source)
    text, rest, after = TE.decodeUtf8More(state, b"\x81\x82b\xff")  #391 (line in Coconut source)
    assert (TE.strictBuilderToText(text), rest, after) == ("\u3042b", b"\xff", nothing)  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streaming_utf8)  #375 (line in Coconut source)


def test_bytestring_gaps() -> None:  #395 (line in Coconut source)
    assert C.readInt8(b"-128 rest") == Just((-128, b" rest")) and C.readInt8(b"128") == nothing  #396 (line in Coconut source)
    assert C.readWord8(b"255") == Just((255, b"")) and C.readWord8(b"256") == nothing == C.readWord8(b"-1")  #397 (line in Coconut source)
    assert (  #398 (line in Coconut source)
        C.readNatural(b"99999999999999999999x") == Just((99999999999999999999, b"x"))  #399 (line in Coconut source)
        and C.readNatural(b"-1") == nothing)  #400 (line in Coconut source)
    assert B.initsNE(b"ab") == NonEmpty(b"", [b"a", b"ab"]) and B.tailsNE(b"a") == NonEmpty(b"a", [b"",])  #402 (line in Coconut source)
    assert (_coconut_op_U21_U3f)(b"abc", 1) == Just(98) and (_coconut_op_U21_U3f)(b"abc", 3) == nothing  #403 (line in Coconut source)
    assert unIO(B.toFilePath(unIO(B.fromFilePath("\xe9")))) == "\xe9"  #404 (line in Coconut source)
    assert LC.fromChunks([b"a", b"b"]) == b"ab" and LC.foldlChunks(lambda acc, c: acc + len(c), 0, b"ab") == 2  #405 (line in Coconut source)
    assert SB.toShort(b"ab") == b"ab" and SB.length(b"ab") == 2  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytestring_gaps)  #395 (line in Coconut source)


def test_nonblocking_reads() -> None:  #409 (line in Coconut source)
    read_fd, write_fd = os.pipe()  #410 (line in Coconut source)
    with open(read_fd, "rb") as r, open(write_fd, "wb", buffering=0) as w:  #411 (line in Coconut source)
        assert unIO(B.hGetNonBlocking(r, 5)) == b""  #412 (line in Coconut source)
        w.write(b"abcdefg")  #413 (line in Coconut source)
        assert unIO(B.hGetNonBlocking(r, 5)) == b"abcde" and unIO(B.hGetNonBlocking(r, 5)) == b"fg"  #414 (line in Coconut source)
        assert os.get_blocking(read_fd)  #415 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonblocking_reads)  #409 (line in Coconut source)
