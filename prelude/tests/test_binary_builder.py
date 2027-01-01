#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8d366457

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_binary_builder.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for the builders, Data.Binary, and the rest of the text and bytestring packages."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import io as _io  #3 (line in Coconut source)
import os  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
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
from prelude.Data.Word import Word8  #98 (line in Coconut source)
from prelude.Data.Word import Word32  #98 (line in Coconut source)
from prelude.System.IO.Error import isDoesNotExistError  #99 (line in Coconut source)
from prelude.tests.helpers import raised  #100 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def built(builder: BB.Builder) -> bytes:  #103 (line in Coconut source)
    return _coconut_tail_call_of(BB.toLazyByteString)(builder)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(built)  #103 (line in Coconut source)


def test_bytestring_builder() -> None:  #106 (line in Coconut source)
    assert (  #107 (line in Coconut source)
        built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BB.word8(1), BB.word16BE(258)), BB.word32LE(1)), BB.int16LE(-2)))  #108 (line in Coconut source)
        == b"\x01\x01\x02\x01\0\0\0\xfe\xff")  #109 (line in Coconut source)
    assert (  #111 (line in Coconut source)
        built((_coconut_op_U3c_U3e)(BB.doubleBE(1.5), BB.floatLE(-2.0)))  #112 (line in Coconut source)
        == b"\x3f\xf8\0\0\0\0\0\0" + b"\0\0\0\xc0")  #113 (line in Coconut source)
    assert (  #115 (line in Coconut source)
        built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BB.char7("\xe9"), BB.string8("\u0141b")), BB.charUtf8("\xe9")))  #116 (line in Coconut source)
        == b"iAb\xc3\xa9")  #117 (line in Coconut source)
    assert (  #119 (line in Coconut source)
        built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #120 (line in Coconut source)
            BB.intDec(-42),  #121 (line in Coconut source)
            BB.wordHex(255)),  #122 (line in Coconut source)
            BB.word16HexFixed(255)),  #123 (line in Coconut source)
            BB.int8HexFixed(-1)))  #124 (line in Coconut source)
        == b"-42ff00ffff")  #126 (line in Coconut source)
    assert (  #128 (line in Coconut source)
        built((_coconut_op_U3c_U3e)(BB.doubleHexFixed(1.5), BB.byteStringHex(b"\x01\xab")))  #129 (line in Coconut source)
        == b"3ff800000000000001ab")  #130 (line in Coconut source)
    assert built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BB.doubleDec(1e7), BB.char7(" ")), BB.doubleDec(0.1))) == b"1.0e7 0.1"  #132 (line in Coconut source)
    # a single only has the digits it needs, though the double nearest to it has more
    assert built(BB.floatDec(0.10000000149011612)) == b"0.1"  #134 (line in Coconut source)
    assert (_coconut.isinstance)(raised(_coconut_implicit_lambda(lambda _=None: BB.word8(256))), OverflowError)  #135 (line in Coconut source)
    assert built(BE.word16Host(1)) in (b"\0\x01", b"\x01\0") and built(BE.flush) == b""  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytestring_builder)  #106 (line in Coconut source)


def test_builders_are_monoids() -> None:  #139 (line in Coconut source)
    a, b = BB.char7("a"), BB.char7("b")  #140 (line in Coconut source)
    assert (_coconut_op_U3c_U3e)(((_coconut_op_U3c_U3e)(a, b)), a) == (_coconut_op_U3c_U3e)(a, ((_coconut_op_U3c_U3e)(b, a))) and (_coconut_op_U3c_U3e)(a, mempty) == a and (_coconut_op_U3c_U3e)(mempty, a) == a  #141 (line in Coconut source)
    assert (  #142 (line in Coconut source)
        mconcat([a, b]) == BB.string7("ab") != BB.string7("ba")  #143 (line in Coconut source)
        and hash((_coconut_op_U3c_U3e)(a, b)) == hash(BB.string7("ab")))  #144 (line in Coconut source)
    # 100,000 pieces appended on either side don't overflow the stack or take quadratic time
    digits = [BB.intDec(n % 10) for n in range(100000)]  #147 (line in Coconut source)
    assert (  #148 (line in Coconut source)
        built(reduce((_coconut_op_U3c_U3e), digits))  #149 (line in Coconut source)
        == built(reduce(lambda acc, d: (_coconut_op_U3c_U3e)(d, acc), digits[::-1]))  #150 (line in Coconut source)
        == b"0123456789" * 10000)  #151 (line in Coconut source)
    out = _io.BytesIO()  #153 (line in Coconut source)
    unIO(BB.hPutBuilder(out, (_coconut_op_U3c_U3e)(a, b)))  #154 (line in Coconut source)
    assert out.getvalue() == b"ab"  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_builders_are_monoids)  #139 (line in Coconut source)


def test_float_formats() -> None:  #158 (line in Coconut source)
    fmt = lambda f, x: built(BR.formatDouble(f, x))  #159 (line in Coconut source)
    assert [fmt(f, 12345.678) for f in (BR.standard(1), BR.standardDefaultPrecision, BR.scientific, BR.generic)] == [  #160 (line in Coconut source)
        b"12345.7", b"12345.678", b"1.2345678e4", b"12345.678"]  #161 (line in Coconut source)
    assert built(BR.formatFloat(BR.scientific, 0.1)) == b"1.0e-1"  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_float_formats)  #158 (line in Coconut source)


def test_text_builder() -> None:  #166 (line in Coconut source)
    row = ((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(  #167 (line in Coconut source)
        decimal(-5),  #168 (line in Coconut source)
        TB.singleton(",")),  #169 (line in Coconut source)
        hexadecimal(255)),  #170 (line in Coconut source)
        TB.fromText(",")),  #171 (line in Coconut source)
        realFloat(0.01)))  #172 (line in Coconut source)
    assert TB.toLazyText(row) == "-5,ff,1.0e-2" == TB.toLazyTextWith(16, row)  #174 (line in Coconut source)
    assert [TB.toLazyText(formatRealFloat(f, Just(2), 1234.5)) for f in (Exponent(), Fixed(), Generic())] == [  #175 (line in Coconut source)
        "1.23e3", "1234.50", "1234.50"]  #176 (line in Coconut source)
    assert "negative" in str(raised(_coconut_implicit_lambda(lambda _=None: hexadecimal(-1))))  #178 (line in Coconut source)
    assert (  #179 (line in Coconut source)
        TL.toChunks("ab") == ["ab",]  #180 (line in Coconut source)
        and TL.toChunks("") == []  #181 (line in Coconut source)
        and TL.fromChunks(["a", "b"]) == "ab")  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_builder)  #166 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def packet() -> Get[(_coconut.typing.Tuple[int, bytes])]:  #186 (line in Coconut source)
    return _coconut_tail_call_of(getWord8.__bind__)(  #187 (line in Coconut source)
        lambda kind: getWord16be.__bind__(  #188 (line in Coconut source)
            lambda size: getByteString(size).__fmap__(lambda payload: (kind, payload))))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packet)  #186 (line in Coconut source)


def test_get() -> None:  #194 (line in Coconut source)
    assert runGet(packet(), b"\x01\0\x03abcd") == (1, b"abc")  #195 (line in Coconut source)
    assert runGetOrFail(packet(), b"\x01\0\x03abcd") == Right((b"d", 6, (1, b"abc")))  #196 (line in Coconut source)
    assert runGetOrFail(packet(), b"\x01\0\x03ab") == Left(  #197 (line in Coconut source)
        (b"ab", 3, "not enough bytes"))  #198 (line in Coconut source)
    assert "Data.Binary.Get.runGet at position 3: not enough bytes" in str(  #200 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: runGet(packet(), b"\x01\0\x03ab"))))  #201 (line in Coconut source)
    assert runGetState(getWord8, b"\x05rest", 10) == (5, b"rest", 11)  #203 (line in Coconut source)
    assert runGet(getInt32le, b"\xfe\xff\xff\xff") == -2  #204 (line in Coconut source)
    assert (  #205 (line in Coconut source)
        runGet(getDoublebe, b"\x3f\xf8\0\0\0\0\0\0") == 1.5  #206 (line in Coconut source)
        and runGet(getFloatle, b"\0\0\0\xc0") == -2.0)  #207 (line in Coconut source)
    assert runGet(getLazyByteStringNul.__bind__(lambda a: getRemainingLazyByteString.__fmap__(lambda b: (a, b))), b"ab\0cd") == (  #209 (line in Coconut source)
        b"ab", b"cd")  #210 (line in Coconut source)
    assert runGet(replicateM(3, getWord8), b"\x01\x02\x03") == [1, 2, 3]  #212 (line in Coconut source)
    assert runGet(skip(1).__bind__(_coconut_implicit_lambda(lambda _=None: remaining)), b"abc") == 2  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get)  #194 (line in Coconut source)


def test_get_combinators() -> None:  #216 (line in Coconut source)
    fails = getWord8.__bind__(_coconut_implicit_lambda(lambda _=None: Get.__fail__("no")))  #217 (line in Coconut source)
    assert runGet((alt)(fails, getWord16be), b"\x01\x02") == 258  #218 (line in Coconut source)
    assert (  #219 (line in Coconut source)
        runGet(  #220 (line in Coconut source)
            lookAhead(getWord8).__bind__(lambda a: getWord8.__fmap__(lambda b: (a, b))), b"\x07")  #221 (line in Coconut source)
        == (7, 7))  #223 (line in Coconut source)
    maybe_a: Get[Maybe[int]] = getWord8.__fmap__(lambda x: Just(x) if x == 97 else nothing)  #225 (line in Coconut source)
    assert (  #226 (line in Coconut source)
        [runGet(lookAheadM(maybe_a).__bind__(_coconut_implicit_lambda(lambda _=None: bytesRead)), bs) for bs in (b"a", b"b")]  #227 (line in Coconut source)
        == [1, 0])  #228 (line in Coconut source)
    either_a: Get[Either[int, int]] = getWord8.__fmap__(  #230 (line in Coconut source)
        lambda x: Right(x) if x == 97 else Left(x))  #231 (line in Coconut source)
    assert (  #233 (line in Coconut source)
        [runGet(lookAheadE(either_a).__bind__(_coconut_implicit_lambda(lambda _=None: bytesRead)), bs) for bs in (b"a", b"b")]  #234 (line in Coconut source)
        == [1, 0])  #235 (line in Coconut source)
    assert runGetOrFail(label("outer", label("inner", fails)), b"\x01") == Left(  #237 (line in Coconut source)
        (b"", 1, "no\ninner\nouter"))  #238 (line in Coconut source)
    assert runGet(isEmpty, b"") is True and runGet(isEmpty, b"a") is False  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_combinators)  #216 (line in Coconut source)


def test_isolate() -> None:  #243 (line in Coconut source)
    both = lambda m: m.__bind__(  #244 (line in Coconut source)
        lambda x: getRemainingLazyByteString.__fmap__(lambda rest: (x, rest)))  #245 (line in Coconut source)
    assert runGet(both(isolate(2, getRemainingLazyByteString)), b"abcd") == (  #247 (line in Coconut source)
        b"ab", b"cd")  #248 (line in Coconut source)
    # bytesRead counts from the start of the isolate, and isEmpty is about its end
    inner = getWord8.__bind__(_coconut_implicit_lambda(lambda _=None:  #251 (line in Coconut source)
        bytesRead.__bind__(  #252 (line in Coconut source)
            lambda n: isEmpty.__fmap__(lambda e: (n, e)))))  #253 (line in Coconut source)
    assert runGet(skip(1).__bind__(_coconut_implicit_lambda(lambda _=None: isolate(1, inner))), b"abc") == (1, True)  #256 (line in Coconut source)
    assert runGetOrFail(isolate(1, getWord16be), b"abc") == Left(  #257 (line in Coconut source)
        (b"abc", 0, "not enough bytes"))  #258 (line in Coconut source)
    assert runGetOrFail(isolate(2, getWord8), b"abc") == Left((  #260 (line in Coconut source)
            b"bc",  #262 (line in Coconut source)
            1,  #263 (line in Coconut source)
            "isolate: the decoder consumed 1 bytes which is less than the expected 2 bytes"))  #264 (line in Coconut source)
    assert runGetOrFail(isolate(-1, getWord8), b"abc") == Left(  #267 (line in Coconut source)
        (b"abc", 0, "isolate: negative size"))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_isolate)  #243 (line in Coconut source)


def done(decoder: Decoder) -> (_coconut.typing.Tuple[bytes, int, T.Any]):  #272 (line in Coconut source)
    _coconut_match_to_0 = decoder  #273 (line in Coconut source)
    _coconut_match_check_0 = False  #273 (line in Coconut source)
    if TYPE_CHECKING:  #273 (line in Coconut source)
        _coconut_match_set_name_rest = _coconut.unmatched  #273 (line in Coconut source)
        _coconut_match_set_name_offset = _coconut.unmatched  #273 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #273 (line in Coconut source)
        rest = _coconut.unmatched  #273 (line in Coconut source)
        offset = _coconut.unmatched  #273 (line in Coconut source)
        x = _coconut.unmatched  #273 (line in Coconut source)
    if _coconut.isinstance(_coconut_match_to_0, Done if TYPE_CHECKING or _coconut_type(Done) is _coconut_type else _coconut_checkable(Done)):  #273 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_match_to_0, Done, 'Done', 3)  # type: _coconut_matched_fields  #273 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #273 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_match_temp_0[0]  #273 (line in Coconut source)
            _coconut_match_set_name_offset = _coconut_match_temp_0[1]  #273 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[2]  #273 (line in Coconut source)
            _coconut_match_check_0 = True  #273 (line in Coconut source)
    if _coconut_match_check_0:  #273 (line in Coconut source)
        rest = _coconut_match_set_name_rest  #273 (line in Coconut source)
        offset = _coconut_match_set_name_offset  #273 (line in Coconut source)
        x = _coconut_match_set_name_x  #273 (line in Coconut source)
    if _coconut_match_check_0:  #273 (line in Coconut source)
        return (rest, offset, x)  #274 (line in Coconut source)
    elif TYPE_CHECKING:  #274 (line in Coconut source)
        assert not _coconut.isinstance(decoder, _coconut.unhandled_data_type(Done, 3)[0] or Done)  #274 (line in Coconut source)
    raise AssertionError(decoder)  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(done)  #272 (line in Coconut source)


def test_incremental_get() -> None:  #278 (line in Coconut source)
    start = runGetIncremental(packet())  #279 (line in Coconut source)
    assert (isinstance)(start, Partial)  #280 (line in Coconut source)
    assert done(pushChunks(start, [b"\x01", b"\0", b"", b"\x03a", b"bcd"])) == (  #281 (line in Coconut source)
        b"d", 6, (1, b"abc"))  #282 (line in Coconut source)
    # a Partial decoder can be resumed more than once
    one = pushChunk(start, b"\x01\0\x01")  #285 (line in Coconut source)
    assert [done(pushChunk(one, bs)) for bs in (b"a", b"bc")] == [  #286 (line in Coconut source)
        (b"", 4, (1, b"a")), (b"c", 4, (1, b"b"))]  #287 (line in Coconut source)
    assert pushEndOfInput(one) == Fail(b"", 3, "not enough bytes")  #289 (line in Coconut source)
    # going back to input from several chunks ago
    second = runGetIncremental(  #291 (line in Coconut source)
        (alt)(getByteString(3).__bind__(_coconut_implicit_lambda(lambda _=None: Get.__fail__("no"))), getByteString(4)))  #292 (line in Coconut source)
    assert done(pushChunks(second, [b"a", b"b", b"c", b"d"])) == (b"", 4, b"abcd")  #294 (line in Coconut source)
    assert done(pushEndOfInput(pushChunk(runGetIncremental(isEmpty), b""))) == (  #295 (line in Coconut source)
        b"", 0, True)  #296 (line in Coconut source)
    assert done(pushChunk(pushChunk(runGetIncremental(getWord8), b"a"), b"b")) == (  #298 (line in Coconut source)
        b"b", 1, 97)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_incremental_get)  #278 (line in Coconut source)


def test_get_is_stack_safe() -> None:  #303 (line in Coconut source)
    @_coconut_tco  #304 (line in Coconut source)
    def total(n: int, acc: int) -> Get[int]:  #304 (line in Coconut source)
        if n:  #305 (line in Coconut source)
            return _coconut_tail_call_of(getWord8.__bind__)(lambda x: total(n - 1, acc + x))  #305 (line in Coconut source)
        return _coconut_tail_call_of(Get.__pure__)(acc)  #305 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(total, None, lambda: {"int": lambda: int, "Get": lambda: Get})  #304 (line in Coconut source)


    assert runGet(total(50000, 0), b"\x01" * 50000) == 50000  #307 (line in Coconut source)
    left = reduce(  #308 (line in Coconut source)
        lambda m, _: m.__bind__(lambda x: getWord8.__fmap__((_coconut_complex_partial(_coconut.operator.add, {1: x}, 2, ())))), range(20000), getWord8)  #309 (line in Coconut source)
    assert runGet(left, b"\x01" * 20001) == 20001  #311 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_get_is_stack_safe)  #303 (line in Coconut source)


def test_put() -> None:  #314 (line in Coconut source)
    header = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(putWord8(1), putWord16be(3)), putByteString(b"abc"))  #315 (line in Coconut source)
    assert runPut(header) == b"\x01\0\x03abc"  #316 (line in Coconut source)
    assert runPutM(putWord8(1).__bind__(_coconut_implicit_lambda(lambda _=None: PutM.__pure__("result")))) == (  #317 (line in Coconut source)
        "result", b"\x01")  #318 (line in Coconut source)
    assert (  #320 (line in Coconut source)
        runPut(mapM_(putWord8, [1, 2, 3])) == b"\x01\x02\x03"  #321 (line in Coconut source)
        and runPut(pure(())) == b"" == runPut(mempty))  #322 (line in Coconut source)
    assert runPut((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(putInt32le(-2), putDoublebe(1.5)), putFloatle(-2.0)), putStringUtf8("\xe9"))) == (  #324 (line in Coconut source)
        b"\xfe\xff\xff\xff\x3f\xf8\0\0\0\0\0\0\0\0\0\xc0\xc3\xa9")  #325 (line in Coconut source)
    assert built((_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(BinB.singleton(1), BinB.putWord16be(2)), BinB.empty)) == b"\x01\0\x02"  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_put)  #314 (line in Coconut source)


size = lambda n: n.to_bytes(8, "big")  #330 (line in Coconut source)


def test_binary_format() -> None:  #333 (line in Coconut source)
    assert (  #334 (line in Coconut source)
        Bin.encode(5) == b"\0" + b"\0\0\0\x05" and Bin.encode(-1) == b"\0" + b"\xff" * 4)  #335 (line in Coconut source)
    # a bigger Integer is its sign and its bytes, the lowest first
    assert Bin.encode(2**32) == b"\x01\x01" + size(5) + b"\0\0\0\0\x01"  #338 (line in Coconut source)
    assert Bin.encode(-(2**32)) == b"\x01\xff" + size(5) + b"\0\0\0\0\x01"  #339 (line in Coconut source)
    assert (  #340 (line in Coconut source)
        Bin.encode(Int(5)) == size(5)  #341 (line in Coconut source)
        and Bin.encode(Word8(5)) == b"\x05"  #342 (line in Coconut source)
        and Bin.encode(Int16(-2)) == b"\xff\xfe")  #343 (line in Coconut source)
    assert (  #345 (line in Coconut source)
        Bin.encode("h\xe9") == size(3) + b"h\xc3\xa9"  #346 (line in Coconut source)
        and Bin.encode(b"ab") == size(2) + b"ab")  #347 (line in Coconut source)
    assert (  #349 (line in Coconut source)
        Bin.encode((True, None, Word8(1))) == b"\x01\x01"  #350 (line in Coconut source)
        and Bin.encode([True,]) == size(1) + b"\x01")  #351 (line in Coconut source)
    assert (  #353 (line in Coconut source)
        Bin.encode(Just(False)) == b"\x01\0"  #354 (line in Coconut source)
        and Bin.encode(nothing) == b"\0" == Bin.encode(lt))  #355 (line in Coconut source)
    assert (  #357 (line in Coconut source)
        Bin.encode(Right(True)) == b"\x01\x01"  #358 (line in Coconut source)
        and Bin.encode({Word8(2): True, Word8(1): False}) == size(2) + b"\x01\0\x02\x01")  #359 (line in Coconut source)
    # 1.5 == 6755399441055744 * 2**-52
    assert Bin.encode(1.5) == Bin.encode(6755399441055744) + (-52).to_bytes(  #362 (line in Coconut source)
        8, "big", signed=True)  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_format)  #333 (line in Coconut source)


class Point(_coconut.NamedTuple("Point", [("x", 'Word8'), ("y", 'Word8')])):  #367 (line in Coconut source)
    __slots__ = ()  #367 (line in Coconut source)
    _coconut_is_data = True  #367 (line in Coconut source)
    __match_args__ = ('x', 'y')  #367 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #367 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #367 (line in Coconut source)
    def __eq__(self, other):  #367 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #367 (line in Coconut source)
    def __hash__(self):  #367 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #367 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        x: Word8  #367 (line in Coconut source)
        y: Word8  #367 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #367 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #367 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #367 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #367 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #367 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (x, y,) = _coconut.data_field_getters(2)  #367 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #367 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('x', 'y'))  #367 (line in Coconut source)


class _coconut_union_Shape(_coconut.union_base):  #370 (line in Coconut source)
    __slots__ = ()  #370 (line in Coconut source)
    if TYPE_CHECKING:  #370 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Circle], _coconut.typing.Type[Polygon], _coconut.typing.Type[NoShape]], ...]]'  #370 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Shape]]'  #370 (line in Coconut source)
    else:  #370 (line in Coconut source)
        _coconut_union_variants = ('Circle', 'Polygon', 'NoShape')  #370 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Shape = _coconut.class_named(_coconut_py_str('Shape'))(_coconut_union_Shape)  #370 (line in Coconut source)
class Circle(_coconut_union_Shape, _coconut.NamedTuple("Circle", [("center", 'Point'), ("radius", 'float')]), _coconut.union_variant):  #371 (line in Coconut source)
    __slots__ = ()  #371 (line in Coconut source)
    _coconut_is_data = True  #371 (line in Coconut source)
    __match_args__ = ('center', 'radius')  #371 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #371 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #371 (line in Coconut source)
    def __eq__(self, other):  #371 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #371 (line in Coconut source)
    def __hash__(self):  #371 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #371 (line in Coconut source)
    if not TYPE_CHECKING:  #371 (line in Coconut source)
        center: Point  #371 (line in Coconut source)
        radius: float  #371 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #371 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #371 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #371 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #371 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #371 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (center, radius,) = _coconut.data_field_getters(2)  #371 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #371 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('center', 'radius'))  #371 (line in Coconut source)
class Polygon(_coconut_union_Shape, _coconut.NamedTuple("Polygon", [("points", 'T.List[Point]'), ("name", 'Maybe[str]')]), _coconut.union_variant):  #372 (line in Coconut source)
    __slots__ = ()  #372 (line in Coconut source)
    _coconut_is_data = True  #372 (line in Coconut source)
    __match_args__ = ('points', 'name')  #372 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #372 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #372 (line in Coconut source)
    def __eq__(self, other):  #372 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #372 (line in Coconut source)
    def __hash__(self):  #372 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #372 (line in Coconut source)
    if not TYPE_CHECKING:  #372 (line in Coconut source)
        points: T.List[Point]  #372 (line in Coconut source)
        name: Maybe[str]  #372 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #372 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #372 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #372 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #372 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #372 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (points, name,) = _coconut.data_field_getters(2)  #372 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #372 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('points', 'name'))  #372 (line in Coconut source)
class NoShape(_coconut_union_Shape, _coconut.collections.namedtuple("NoShape", ()), _coconut.union_variant):  #373 (line in Coconut source)
    __slots__ = ()  #373 (line in Coconut source)
    _coconut_is_data = True  #373 (line in Coconut source)
    __match_args__ = ()  #373 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #373 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #373 (line in Coconut source)
    def __eq__(self, other):  #373 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #373 (line in Coconut source)
    def __hash__(self):  #373 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #373 (line in Coconut source)
    if not TYPE_CHECKING:  #373 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #373 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #373 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #373 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #373 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #373 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #373 (line in Coconut source)



if TYPE_CHECKING:  #370 (line in Coconut source)
    Shape: _coconut.typing.TypeAlias = Circle | Polygon | NoShape  #370 (line in Coconut source)
else:  #370 (line in Coconut source)
    _coconut_union_Shape.__union_variants__ = (Circle, Polygon, NoShape)  #370 (line in Coconut source)
    _coconut_union_Shape.__union__ = _coconut_union_Shape  #370 (line in Coconut source)
    Shape = _coconut_union_Shape  #370 (line in Coconut source)

if TYPE_CHECKING:  #376 (line in Coconut source)
    Pair = _coconut.TypeAliasType("Pair", '(_coconut.typing.Tuple[int, Maybe[str]])')  # type: _coconut.typing.TypeAlias  #376 (line in Coconut source)
else:  #376 (line in Coconut source)
    Pair = _coconut_type_alias('Pair', '(_coconut.typing.Tuple[int, Maybe[str]])', _coconut.globals())  #376 (line in Coconut source)



values: T.List[(_coconut.typing.Tuple[T.Any, T.Any])] = [  #379 (line in Coconut source)
    (int, 0),  #380 (line in Coconut source)
    (int, 2**31),  #381 (line in Coconut source)
    (int, -(2**31)),  #382 (line in Coconut source)
    (int, -(10**30)),  #383 (line in Coconut source)
    (Word32, Word32(2**32 - 1)),  #384 (line in Coconut source)
    (float, -0.1),  #385 (line in Coconut source)
    (float, 0.0),  #386 (line in Coconut source)
    (str, "\u3042\U0001f600"),  #387 (line in Coconut source)
    (Pair, (1, Just("a"))),  #388 (line in Coconut source)
    (T.List[Pair], [(1, nothing), (2, Just(""))]),  #389 (line in Coconut source)
    (T.Tuple[int, ...], (1, 2, 3)),  #390 (line in Coconut source)
    (T.Mapping[str, T.List[int]], _coconut_frozendict({"a": [1,], "b": []})),  #391 (line in Coconut source)
    (T.FrozenSet[int], frozenset({3, 1, 2})),  #392 (line in Coconut source)
    (Either[int, str], Left(1)),  #393 (line in Coconut source)
    (Either[int, str], Right("a")),  #394 (line in Coconut source)
    (Fraction, Fraction(-3, 7)),  #395 (line in Coconut source)
    (NonEmpty[int], NonEmpty(1, [2, 3])),  #396 (line in Coconut source)
    (Seq[int], Seq(1, 2, 3)),  #397 (line in Coconut source)
    (Ordering, gt),  #398 (line in Coconut source)
    (Shape, Circle(Point(Word8(1), Word8(2)), 1.5)),  #399 (line in Coconut source)
    (Shape, Polygon([Point(Word8(1), Word8(2)),], Just("p"))),  #400 (line in Coconut source)
    (Shape, NoShape()),  #401 (line in Coconut source)
    (type(None), None)]  #402 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #379 (line in Coconut source)


def test_binary_round_trips() -> None:  #406 (line in Coconut source)
    # (without its type, a tuple is a Haskell tuple, whose size isn't encoded)
    untyped = [(tp, x) for tp, x in values if tp != T.Tuple[int, ...]]  #408 (line in Coconut source)
    assert [Bin.decode(tp, Bin.encode(x)) for tp, x in untyped] == [  #409 (line in Coconut source)
        x for _, x in untyped]  #410 (line in Coconut source)
    assert [Bin.decode(tp, Bin.encode(x, tp)) for tp, x in values] == [  #412 (line in Coconut source)
        x for _, x in values]  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_round_trips)  #406 (line in Coconut source)


def test_binary_of_data_types() -> None:  #417 (line in Coconut source)
    # a field is encoded as the type it's annotated with, and a union's variant is numbered
    one: T.Any = 1  #419 (line in Coconut source)
    assert (  #420 (line in Coconut source)
        Bin.encode(Point(one, Word8(2)))  #421 (line in Coconut source)
        == b"\x01\x02"  #422 (line in Coconut source)
        == Bin.encode((1, 2), T.Tuple[Word8, Word8]))  #423 (line in Coconut source)
    assert Bin.encode(NoShape()) == b"\x02"  #425 (line in Coconut source)
    assert Bin.decodeOrFail(Shape, b"\x03") == Left(  #426 (line in Coconut source)
        (b"", 1, "Unknown encoding for constructor"))  #427 (line in Coconut source)
    assert Bin.decodeOrFail(bool, b"\x02rest") == Left(  #429 (line in Coconut source)
        (b"rest", 1, "Could not map value 2 to Bool"))  #430 (line in Coconut source)
    assert Bin.decodeOrFail(T.List[int], size(10)) == Left((b"", 8, "not enough bytes"))  #432 (line in Coconut source)
    assert ((_coconut.isinstance)(  #433 (line in Coconut source)
        raised(_coconut_implicit_lambda(lambda _=None: Bin.encode(object()))), TypeError)  #434 (line in Coconut source)
        and (_coconut.isinstance)(raised(_coconut_implicit_lambda(lambda _=None: Bin.decode(T.Any, b""))), TypeError))  #435 (line in Coconut source)
    numbers = [*range(20000),]  #437 (line in Coconut source)
    assert Bin.decode(T.List[int], Bin.encode(numbers)) == numbers  #438 (line in Coconut source)
    assert runPut(Bin.putList([True,])) == size(1) + b"\x01"  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_of_data_types)  #417 (line in Coconut source)


class Celsius():  #442 (line in Coconut source)
    """A type with its own format."""  #443 (line in Coconut source)

    def __init__(self, degrees: int) -> None:  #445 (line in Coconut source)
        self.degrees = degrees  # NOQA (initialization)  #446 (line in Coconut source)


    @_coconut_tco  #448 (line in Coconut source)
    def __putBinary__(self) -> Put:  #448 (line in Coconut source)
        return _coconut_tail_call_of(putWord8)(self.degrees + 100)  #448 (line in Coconut source)


    @staticmethod  #450 (line in Coconut source)
    @_coconut_tco  #451 (line in Coconut source)
    def __getBinary__() -> Get[T.Any]:  #451 (line in Coconut source)
        return _coconut_tail_call_of(getWord8.__fmap__)(lambda n: Celsius(n - 100))  #451 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #451 (line in Coconut source)

def test_binary_instances() -> None:  #454 (line in Coconut source)
    assert Bin.encode([Celsius(20),]) == size(1) + b"\x78"  #455 (line in Coconut source)
    assert Bin.decode(T.List[Celsius], size(1) + b"\x78")[0].degrees == 20  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_instances)  #454 (line in Coconut source)


def test_binary_files(tmp_path: T.Any) -> None:  #459 (line in Coconut source)
    path = str(tmp_path / "data")  #460 (line in Coconut source)
    unIO(Bin.encodeFile(path, {"a": 1}))  #461 (line in Coconut source)
    assert unIO(Bin.decodeFile(T.Mapping[str, int], path)) == {"a": 1}  #462 (line in Coconut source)
    assert unIO(Bin.decodeFileOrFail(bool, path)) == Right(False)  #463 (line in Coconut source)
    assert isDoesNotExistError(  #464 (line in Coconut source)
        T.cast(T.Any, raised(_coconut_implicit_lambda(lambda _=None: unIO(Bin.decodeFile(int, path + "x"))))))  #465 (line in Coconut source)
    unIO(U8.writeFile(path, "\xe9\r\n"))  #467 (line in Coconut source)
    unIO(U8.appendFile(path, "b"))  #468 (line in Coconut source)
    assert (  #469 (line in Coconut source)
        unIO(U8.readFile(path)) == "\xe9\r\nb"  #470 (line in Coconut source)
        and unIO(B.readFile(path)) == b"\xc3\xa9\r\nb")  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_binary_files)  #459 (line in Coconut source)


def test_text_gaps() -> None:  #475 (line in Coconut source)
    # the examples in Data.Text's documentation
    counting = lambda step: (lambda c: State(lambda i: (ord(c) == i, i + step)))  #477 (line in Coconut source)
    assert runState(Tx.spanM(counting(1), "abcefg"), 97) == (("abc", "efg"), 101)  #478 (line in Coconut source)
    assert runState(Tx.spanEndM(counting(-1), "tuvxyz"), 122) == (("tuv", "xyz"), 118)  #479 (line in Coconut source)
    assert Tx.splitOnNE("aaa", "aaaXaaaXaaaXaaa") == NonEmpty("", ["X", "X", "X", ""])  #480 (line in Coconut source)
    assert (  #481 (line in Coconut source)
        Tx.splitNE((_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ())), "abc") == NonEmpty("a", ["c",])  #482 (line in Coconut source)
        and Tx.initsNE("ab") == NonEmpty("", ["a", "ab"]))  #483 (line in Coconut source)
    assert Tx.tailsNE("ab") == NonEmpty("ab", ["b", ""]) and Tx.show([1,]) == "[1]"  #485 (line in Coconut source)
    assert (  #486 (line in Coconut source)
        (Tx.measureOff(2, "\xe9ab"), Tx.measureOff(5, "ab"), Tx.measureOff(0, ""))  #487 (line in Coconut source)
        == (3, -2, 0))  #488 (line in Coconut source)
    assert (  #490 (line in Coconut source)
        Tx.foldlM_(lambda acc, c: Just(acc + c) if c != "x" else nothing, "", "ab")  #491 (line in Coconut source)
        == Just("ab"))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_gaps)  #475 (line in Coconut source)


def test_text_encoding() -> None:  #496 (line in Coconut source)
    bad = b"a\xffb\xe3\x81"  #497 (line in Coconut source)
    assert (  #498 (line in Coconut source)
        TE.decodeUtf8With(TEE.lenientDecode, bad)  #499 (line in Coconut source)
        == "a\ufffdb\ufffd"  #500 (line in Coconut source)
        == TE.decodeUtf8Lenient(bad))  #501 (line in Coconut source)
    assert (  #503 (line in Coconut source)
        TE.decodeUtf8With(TEE.ignore, bad) == "ab"  #504 (line in Coconut source)
        and TE.decodeUtf8With(TEE.replace("?"), bad) == "a?b?")  #505 (line in Coconut source)
    assert "'\\xff'" in str(raised(_coconut_implicit_lambda(lambda _=None: TE.decodeUtf8With(TEE.strictDecode, bad))))  #507 (line in Coconut source)
    assert (  #508 (line in Coconut source)
        TE.decodeUtf16BE(TE.encodeUtf16BE("a\U0001f600"))  #509 (line in Coconut source)
        == "a\U0001f600"  #510 (line in Coconut source)
        == TE.decodeUtf32BE(TE.encodeUtf32BE("a\U0001f600")))  #511 (line in Coconut source)
    assert TE.decodeASCII_(b"ab") == Just("ab") and TE.decodeASCII_(bad) == nothing  #513 (line in Coconut source)
    assert TE.decodeASCIIPrefix(bad) == ("a", Just((0xff, b"b\xe3\x81"))) and TE.decodeASCIIPrefix(b"ab") == (  #514 (line in Coconut source)
        "ab", nothing)  #515 (line in Coconut source)
    assert (  #517 (line in Coconut source)
        built((_coconut_op_U3c_U3e)(  #518 (line in Coconut source)
            TE.encodeUtf8Builder("\xe9"),  #519 (line in Coconut source)
            TE.encodeUtf8BuilderEscaped(lambda b: BB.wordHex(b), "a\xe9")))  #520 (line in Coconut source)
        == b"\xc3\xa961\xc3\xa9")  #522 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_text_encoding)  #496 (line in Coconut source)


def test_streaming_utf8() -> None:  #526 (line in Coconut source)
    whole = "a\xe9\u3042\U0001f600z".encode("utf-8")  #527 (line in Coconut source)
    first = TE.streamDecodeUtf8(whole[:5])  #528 (line in Coconut source)
    assert (first.text, first.undecoded) == ("a\xe9", b"\xe3\x81")  #529 (line in Coconut source)
    second = first.more(whole[5:8])  #530 (line in Coconut source)
    assert (second.text, second.undecoded, second.more(whole[8:]).text) == (  #531 (line in Coconut source)
        "\u3042", b"\xf0\x9f", "\U0001f600z")  #532 (line in Coconut source)
    # every way to split the input gives the same text
    halves = [(TE.streamDecodeUtf8(whole[:n]), whole[n:]) for n in range(len(whole) + 1)]  #535 (line in Coconut source)
    assert all((d.text + d.more(rest).text == whole.decode("utf-8") for d, rest in halves))  #536 (line in Coconut source)
    assert (isinstance)(raised(_coconut_implicit_lambda(lambda _=None: TE.streamDecodeUtf8(b"\xff"))), TEE.UnicodeException)  #537 (line in Coconut source)
    state = TE.Utf8State(b"\xe3")  #538 (line in Coconut source)
    assert TE.validateUtf8Chunk(b"a\xe3") == (1, Just(state))  #539 (line in Coconut source)
    assert (  #540 (line in Coconut source)
        TE.validateUtf8More(state, b"\x81\x82b") == (3, Just(TE.startUtf8State))  #541 (line in Coconut source)
        and TE.validateUtf8More(state, b"b") == (-1, nothing))  #542 (line in Coconut source)
    text, rest, after = TE.decodeUtf8More(state, b"\x81\x82b\xff")  #544 (line in Coconut source)
    assert (TE.strictBuilderToText(text), rest, after) == ("\u3042b", b"\xff", nothing)  #545 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streaming_utf8)  #526 (line in Coconut source)


def test_bytestring_gaps() -> None:  #548 (line in Coconut source)
    assert (  #549 (line in Coconut source)
        C.readInt8(b"-128 rest") == Just((-128, b" rest"))  #550 (line in Coconut source)
        and C.readInt8(b"128") == nothing)  #551 (line in Coconut source)
    assert (  #553 (line in Coconut source)
        C.readWord8(b"255") == Just((255, b""))  #554 (line in Coconut source)
        and C.readWord8(b"256") == nothing == C.readWord8(b"-1"))  #555 (line in Coconut source)
    assert (  #557 (line in Coconut source)
        C.readNatural(b"99999999999999999999x") == Just((99999999999999999999, b"x"))  #558 (line in Coconut source)
        and C.readNatural(b"-1") == nothing)  #559 (line in Coconut source)
    assert (  #561 (line in Coconut source)
        B.initsNE(b"ab") == NonEmpty(b"", [b"a", b"ab"])  #562 (line in Coconut source)
        and B.tailsNE(b"a") == NonEmpty(b"a", [b"",]))  #563 (line in Coconut source)
    assert (_coconut_op_U21_U3f)(b"abc", 1) == Just(98) and (_coconut_op_U21_U3f)(b"abc", 3) == nothing  #565 (line in Coconut source)
    assert unIO(B.toFilePath(unIO(B.fromFilePath("\xe9")))) == "\xe9"  #566 (line in Coconut source)
    assert (  #567 (line in Coconut source)
        LC.fromChunks([b"a", b"b"]) == b"ab"  #568 (line in Coconut source)
        and LC.foldlChunks(lambda acc, c: acc + len(c), 0, b"ab") == 2)  #569 (line in Coconut source)
    assert SB.toShort(b"ab") == b"ab" and SB.length(b"ab") == 2  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytestring_gaps)  #548 (line in Coconut source)


def test_nonblocking_reads() -> None:  #574 (line in Coconut source)
    read_fd, write_fd = os.pipe()  #575 (line in Coconut source)
    with open(read_fd, "rb") as r, open(write_fd, "wb", buffering=0) as w:  #576 (line in Coconut source)
        assert unIO(B.hGetNonBlocking(r, 5)) == b""  #577 (line in Coconut source)
        w.write(b"abcdefg")  #578 (line in Coconut source)
        assert (  #579 (line in Coconut source)
            unIO(B.hGetNonBlocking(r, 5)) == b"abcde"  #580 (line in Coconut source)
            and unIO(B.hGetNonBlocking(r, 5)) == b"fg")  #581 (line in Coconut source)
        assert os.get_blocking(read_fd)  #583 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nonblocking_reads)  #574 (line in Coconut source)
