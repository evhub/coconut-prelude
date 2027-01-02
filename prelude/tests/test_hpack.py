#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf0f67a31

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_hpack.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.HPACK, mostly from Haskell's http2."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude")  # NOQA (all of the Prelude)  #7 (line in Coconut source)
from prelude import *  # NOQA (all of the Prelude)  #7 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of the Prelude)  #7 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Network.HPACK")  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Network.HPACK import *  # NOQA (all of it is tested)  #9 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #9 (line in Coconut source)
from prelude.Network.HPACK.Internal import decodeHuffman  #10 (line in Coconut source)
from prelude.Network.HPACK.Internal import decodeInteger  #10 (line in Coconut source)
from prelude.Network.HPACK.Internal import encodeHuffman  #10 (line in Coconut source)
from prelude.Network.HPACK.Internal import encodeInteger  #10 (line in Coconut source)
from prelude.Network.HPACK.Internal import integerLimit  #10 (line in Coconut source)
from prelude.Network.HPACK.Table import isDynamicTableEmpty  #13 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #14 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #14 (line in Coconut source)
from prelude.Test.QuickCheck import choose  #14 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #14 (line in Coconut source)
from prelude.tests.helpers import raised  #15 (line in Coconut source)
from prelude.tests.http2_examples import BLOCKS  #16 (line in Coconut source)


def _headers(*fields: (_coconut.typing.Tuple[str, str])) -> _coconut.typing.Sequence[Header]:  #19 (line in Coconut source)
    return [(mk(name.encode()), value.encode()) for name, value in fields]  #20 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #19 (line in Coconut source)


@_coconut_tco  #23 (line in Coconut source)
def _decoder(size: int=4096) -> DynamicTable:  #23 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(newDynamicTableForDecoding(size))  #23 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoder)  #23 (line in Coconut source)


@_coconut_tco  #26 (line in Coconut source)
def _encoder(size: int=4096) -> DynamicTable:  #26 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(newDynamicTableForEncoding(size))  #26 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoder)  #26 (line in Coconut source)


@_coconut_tco  #29 (line in Coconut source)
def _decode(  #29 (line in Coconut source)
    table: DynamicTable,  #30 (line in Coconut source)
    block: bytes) -> _coconut.typing.Sequence[Header]:  #31 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(decodeHeader(table, block))  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode)  #29 (line in Coconut source)


def _decode_strictly(table: DynamicTable, block: bytes) -> _coconut.typing.Sequence[Header]:  #35 (line in Coconut source)
    return ([(token.tokenKey, value)  #37 (line in Coconut source)
            for token, value in unIO(decodeTokenHeader(table, block))[0]])  #38 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decode_strictly)  #35 (line in Coconut source)


@_coconut_tco  #43 (line in Coconut source)
def _error_of(table: DynamicTable, block: bytes) -> _coconut.typing.Optional[BaseException]:  #43 (line in Coconut source)
    return _coconut_tail_call_of(raised)(lambda: unIO(decodeTokenHeader(table, block)))  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error_of)  #43 (line in Coconut source)


def _field(flags: int, name: bytes, value: bytes) -> bytes:  #47 (line in Coconut source)
    return bytes([flags, len(name)]) + name + bytes([len(value),]) + value  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #47 (line in Coconut source)


_literal = _coconut_partial(_field, 0)  #51 (line in Coconut source)
_incremental = _coconut_partial(_field, 64)  #52 (line in Coconut source)


def _size_update(size: int) -> bytes:  #55 (line in Coconut source)
    _coconut_where_first_0, _coconut_where_rest_0 = (encodeInteger(5, size)[0], encodeInteger(5, size)[1:])  #56 (line in Coconut source)


    return bytes([32 | _coconut_where_first_0,]) + _coconut_where_rest_0  #55 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_size_update)  #55 (line in Coconut source)


_ALGORITHMS = {  #59 (line in Coconut source)
    "haskell-http2-naive": Naive(),  #60 (line in Coconut source)
    "haskell-http2-static": Static(),  #61 (line in Coconut source)
    "haskell-http2-linear": Linear()}  #62 (line in Coconut source)


@pytest.mark.parametrize("encoder", BLOCKS)  #66 (line in Coconut source)
@_coconut_lazy_annotated  #67 (line in Coconut source)
def test_blocks_of_every_encoder(encoder: str) -> None:  #67 (line in Coconut source)
    def decoded(story: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])]) -> _coconut.typing.Sequence[_coconut.typing.Sequence[Header]]:  #68 (line in Coconut source)
        _coconut_where_table_0 = _decoder()  #70 (line in Coconut source)

        return [_decode(_coconut_where_table_0, bytes.fromhex(wire)) for wire, _ in story]  #69 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(decoded, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str, "Header": lambda: Header})  #68 (line in Coconut source)


    assert [decoded(story) for story in BLOCKS[encoder]] == [  #72 (line in Coconut source)
        [_headers(*fields) for _, fields in story] for story in BLOCKS[encoder]]  #73 (line in Coconut source)



@pytest.mark.parametrize("huffman", [False, True])  #77 (line in Coconut source)
@pytest.mark.parametrize("name", _ALGORITHMS)  #78 (line in Coconut source)
@_coconut_lazy_annotated  #79 (line in Coconut source)
def test_the_same_blocks_as_haskell(name: str, huffman: bool) -> None:  #79 (line in Coconut source)
    strategy = EncodeStrategy(_ALGORITHMS[name], huffman)  #80 (line in Coconut source)
    stories = BLOCKS[name + ("-huffman" if huffman else "")]  #81 (line in Coconut source)

    def encoded(story: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, _coconut.typing.Sequence[(_coconut.typing.Tuple[str, str])]])]) -> _coconut.typing.Sequence[str]:  #83 (line in Coconut source)
        _coconut_where_table_1 = _encoder()  #86 (line in Coconut source)

        return ([unIO(encodeHeader(strategy, 9999, _coconut_where_table_1, _headers(*f))).hex() for _, f in story])  #84 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(encoded, None, lambda: {"_coconut": lambda: _coconut, "str": lambda: str})  #83 (line in Coconut source)


    assert [encoded(story) for story in stories] == [  #88 (line in Coconut source)
        [wire for wire, _ in story] for story in stories]  #89 (line in Coconut source)


# the examples of RFC 7541



_REQUEST = [(":method", "GET"), (":scheme", "http"), (":path", "/")]  #96 (line in Coconut source)
_RESPONSE = [  #97 (line in Coconut source)
    ("cache-control", "private"),  #98 (line in Coconut source)
    ("date", "Mon, 21 Oct 2013 20:13:21 GMT"),  #99 (line in Coconut source)
    ("location", "https://www.example.com")]  #100 (line in Coconut source)


def test_requests_of_the_rfc() -> None:  #104 (line in Coconut source)
    table = _decoder()  #105 (line in Coconut source)
    assert _decode(table, bytes.fromhex("828684418cf1e3c2e5f23a6ba0ab90f4ff")) == _headers(  #106 (line in Coconut source)
        *_REQUEST, (":authority", "www.example.com"))  #107 (line in Coconut source)
    assert _decode(table, bytes.fromhex("828684be5886a8eb10649cbf")) == _headers(  #109 (line in Coconut source)
        *_REQUEST, (":authority", "www.example.com"), ("cache-control", "no-cache"))  #110 (line in Coconut source)
    third = bytes.fromhex("828785bf408825a849e95ba97d7f8925a849e95bb8e8b4bf")  #112 (line in Coconut source)
    assert _decode(table, third) == _headers(  #113 (line in Coconut source)
        (":method", "GET"),  #114 (line in Coconut source)
        (":scheme", "https"),  #115 (line in Coconut source)
        (":path", "/index.html"),  #116 (line in Coconut source)
        (":authority", "www.example.com"),  #117 (line in Coconut source)
        ("custom-key", "custom-value"))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_requests_of_the_rfc)  #104 (line in Coconut source)


def test_responses_of_the_rfc() -> None:  #122 (line in Coconut source)
    table = _decoder(256)  #123 (line in Coconut source)
    first = bytes.fromhex(  #124 (line in Coconut source)
        "488264025885aec3771a4b6196d07abe941054d444a8200595040b8166e082a62d1bff6e919d29ad171863"  #125 (line in Coconut source)
        + "c78f0b97c8e9ae82ae43d3")  #126 (line in Coconut source)
    assert _decode(table, first) == _headers((":status", "302"), *_RESPONSE)  #128 (line in Coconut source)
    assert _decode(table, bytes.fromhex("4883640effc1c0bf")) == _headers(  #129 (line in Coconut source)
        (":status", "307"), *_RESPONSE)  #130 (line in Coconut source)
    third = bytes.fromhex(  #132 (line in Coconut source)
        "88c16196d07abe941054d444a8200595040b8166e084a62d1bffc05a839bd9ab77ad94e7821dd7f2e6c7b3"  #133 (line in Coconut source)
        + "35dfdfcd5b3960d5af27087f3672c1ab270fb5291f9587316065c003ed4ee5b1063d5007")  #134 (line in Coconut source)
    assert _decode(table, third) == _headers(  #136 (line in Coconut source)
        (":status", "200"),  #137 (line in Coconut source)
        ("cache-control", "private"),  #138 (line in Coconut source)
        ("date", "Mon, 21 Oct 2013 20:13:22 GMT"),  #139 (line in Coconut source)
        ("location", "https://www.example.com"),  #140 (line in Coconut source)
        ("content-encoding", "gzip"),  #141 (line in Coconut source)
        ("set-cookie", "foo=ASDJKHQKBZXOQWEOPIUAXQWEOIU; max-age=3600; version=1"))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses_of_the_rfc)  #122 (line in Coconut source)


def test_a_size_update_to_0() -> None:  #146 (line in Coconut source)
    block = bytes.fromhex(  #147 (line in Coconut source)
        "2048033430337689aa6355e580ae1697076196e4593e940b2a612c6a08017d40b571b76e042a62d1bf5f87"  #148 (line in Coconut source)
        + "497ca589d34d1f5c03313639")  #149 (line in Coconut source)
    assert _decode(_decoder(256), block) == _headers(  #151 (line in Coconut source)
        (":status", "403"),  #152 (line in Coconut source)
        ("server", "nginx/1.14.0"),  #153 (line in Coconut source)
        ("date", "Wed, 13 Feb 2019 14:57:11 GMT"),  #154 (line in Coconut source)
        ("content-type", "text/html"),  #155 (line in Coconut source)
        ("content-length", "169"))  #156 (line in Coconut source)


# decoding


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_a_size_update_to_0)  #146 (line in Coconut source)


def test_an_entry_larger_than_the_table() -> None:  #163 (line in Coconut source)
    sent, received = _encoder(64), _decoder(64)  #164 (line in Coconut source)
    headers = _headers(  #165 (line in Coconut source)
        ("custom-key", "custom-value"),  #166 (line in Coconut source)
        ("l" + "o" * 42 + "g-key", "l" + "o" * 42 + "g-value"))  #167 (line in Coconut source)
    block = unIO(encodeHeader(defaultEncodeStrategy, 4096, sent, headers))  #169 (line in Coconut source)
    assert _decode(received, block) == headers  #170 (line in Coconut source)
    assert unIO(isDynamicTableEmpty(sent))  #171 (line in Coconut source)
    assert unIO(isDynamicTableEmpty(received))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_an_entry_larger_than_the_table)  #163 (line in Coconut source)


def test_the_newest_entry_stays() -> None:  #175 (line in Coconut source)
    block = bytes([0x3F, 9, 0x40, 1, 0x61, 0, 0x40, 1, 0x62, 0, 0xBE])  #176 (line in Coconut source)
    assert _decode(_decoder(), block) == _headers(("a", ""), ("b", ""), ("b", ""))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_newest_entry_stays)  #175 (line in Coconut source)


def test_truncated_blocks() -> None:  #180 (line in Coconut source)
    whole = _field(64, b"abc", b"def")  #181 (line in Coconut source)
    blocks = [  #182 (line in Coconut source)
        *[whole[:n] for n in range(1, len(whole))],  #183 (line in Coconut source)
        b"\x3f",  # a size update  #184 (line in Coconut source)
        b"\xff",  # an index  #185 (line in Coconut source)
        b"\x40\x81",  # a name of one byte, in Huffman's code  #186 (line in Coconut source)
        b"\x40\xff\x80\xff\xff\xff\x03\xff"]  # one of 1 GB  #187 (line in Coconut source)
    assert [type(_error_of(_decoder(), block)) for block in blocks] == (  #189 (line in Coconut source)
        [HeaderBlockTruncated,] * len(blocks))  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_truncated_blocks)  #180 (line in Coconut source)


@pytest.mark.parametrize("huffman", [False, True])  #194 (line in Coconut source)
@_coconut_lazy_annotated  #195 (line in Coconut source)
def test_a_long_value(huffman: bool) -> None:  #195 (line in Coconut source)
    headers = _headers(("x-long", "a" * 5000))  #196 (line in Coconut source)
    strategy = EncodeStrategy(Linear(), huffman)  #197 (line in Coconut source)
    block = unIO(encodeHeader(strategy, 8192, _encoder(), headers))  #198 (line in Coconut source)
    assert _decode(_decoder(), block) == headers  #199 (line in Coconut source)
    assert _decode_strictly(_decoder(), block) == headers  #200 (line in Coconut source)
    small = raised(lambda: unIO(encodeHeader(strategy, 100, _encoder(), headers)))  #201 (line in Coconut source)
    assert (isinstance)(small, BufferOverrun)  #202 (line in Coconut source)



def test_blocks_without_fields() -> None:  #205 (line in Coconut source)
    blocks = [b"", b"\x20", b"\x3f\xe1\x1f"]  #206 (line in Coconut source)
    assert [_decode(_decoder(), block) for block in blocks] == [[], [], []]  #207 (line in Coconut source)
    assert [_decode_strictly(_decoder(), block) for block in blocks] == [[], [], []]  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocks_without_fields)  #205 (line in Coconut source)


@pytest.mark.parametrize(  #211 (line in Coconut source)
    "fields, error", [  #212 (line in Coconut source)
        (_literal(b"X-Upper", b"1"), IllegalHeaderName),  #214 (line in Coconut source)
        (_literal(b":unknown", b"1"), IllegalHeaderName),  #215 (line in Coconut source)
        (_literal(b":path", b"/") * 2, IllegalHeaderName),  #216 (line in Coconut source)
        (_literal(b"a", b"1") + _literal(b":path", b"/"), IllegalHeaderName),  #217 (line in Coconut source)
        (_literal(b"", b"1"), IllegalHeaderName),  #218 (line in Coconut source)
        (b"".join([_literal(b"f%d" % i, b"v") for i in range(1, 203)]), TooLargeHeader)])  #219 (line in Coconut source)
@_coconut_lazy_annotated  #222 (line in Coconut source)
def test_malformed_fields(fields: bytes, error: T.Any) -> None:  #222 (line in Coconut source)
    table = _decoder()  #223 (line in Coconut source)
    assert (isinstance)(_error_of(table, fields + _incremental(b"x-after", b"2")), error)  #224 (line in Coconut source)
    # the rest of the block counts all the same
    assert _decode_strictly(table, b"\xbe") == _headers(("x-after", "2"))  #226 (line in Coconut source)



def test_errors() -> None:  #229 (line in Coconut source)
    assert _error_of(_decoder(), b"\xbe") == IndexOverrun(62)  #230 (line in Coconut source)
    assert _error_of(_decoder(), b"\x80") == IndexOverrun(0)  #231 (line in Coconut source)
    assert _error_of(_decoder(), _size_update(4097)) == TooLargeTableSize()  #232 (line in Coconut source)
    update_later = _literal(b"a", b"1") + _size_update(0)  #233 (line in Coconut source)
    assert _error_of(_decoder(), update_later) == IllegalTableSizeUpdate()  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #229 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _big(name: str, n: int) -> _coconut.typing.Sequence[Header]:  #237 (line in Coconut source)
    return _coconut_tail_call_of(_headers)(*[(name, "a" * 4000),] * n)  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_big)  #237 (line in Coconut source)


def _limited(limit: int) -> DynamicTable:  #240 (line in Coconut source)
    _coconut_where_table_2 = _decoder()  #241 (line in Coconut source)
    unIO(setHeaderListSizeLimit(Just(limit), _coconut_where_table_2))  #242 (line in Coconut source)


    return _coconut_where_table_2  #240 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limited)  #240 (line in Coconut source)


def test_the_limit_of_a_list() -> None:  #245 (line in Coconut source)
    # (the second of these is 20 fields in little more than 4000 bytes)
    blocks = [  #247 (line in Coconut source)
        unIO(encodeHeader(defaultEncodeStrategy, 131072, _encoder(), _big(name, 20)))  #248 (line in Coconut source)
        for name in ("cookie", "x-big")]  #249 (line in Coconut source)
    assert len(blocks[1]) < 4100  #251 (line in Coconut source)
    assert (  #252 (line in Coconut source)
        [_error_of(_limited(65536), block) for block in blocks] == [TooLargeHeader(),] * 2)  #253 (line in Coconut source)
    few = unIO(  #255 (line in Coconut source)
        encodeHeader(defaultEncodeStrategy, 131072, _encoder(), _big("cookie", 5)))  #256 (line in Coconut source)
    assert _decode_strictly(_limited(65536), few) == _headers(  #258 (line in Coconut source)
        ("cookie", "; ".join(["a" * 4000,] * 5)))  #259 (line in Coconut source)
    assert len(_decode_strictly(_decoder(), blocks[0])) == 1  #261 (line in Coconut source)
    assert _error_of(_limited(100), _literal(b":path", b"a" * 80)) == TooLargeHeader()  #262 (line in Coconut source)
    two = _literal(b"x-a", b"1") + _literal(b"x-b", b"2")  #263 (line in Coconut source)
    assert _decode_strictly(_limited(72), two) == _headers(("x-a", "1"), ("x-b", "2"))  #264 (line in Coconut source)
    assert _error_of(_limited(71), two) == TooLargeHeader()  #265 (line in Coconut source)
    assert _error_of(_limited(0), _literal(b"x-a", b"1")) == TooLargeHeader()  #266 (line in Coconut source)
    assert unIO(getHeaderListSizeLimit(_limited(71))) == Just(71)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_limit_of_a_list)  #245 (line in Coconut source)


def test_what_a_block_over_the_limit_adds() -> None:  #270 (line in Coconut source)
    table = _limited(100)  #271 (line in Coconut source)
    block = _literal(b"x-big", b"a" * 80) + _incremental(b"x-after", b"2")  #272 (line in Coconut source)
    assert _error_of(table, block) == TooLargeHeader()  #273 (line in Coconut source)
    assert _decode_strictly(table, b"\xbe") == _headers(("x-after", "2"))  #274 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_a_block_over_the_limit_adds)  #270 (line in Coconut source)


def test_size_updates_one_after_another() -> None:  #277 (line in Coconut source)
    table = _decoder()  #278 (line in Coconut source)
    unIO(decodeHeader(table, _incremental(b"aa", b"x") + _incremental(b"bb", b"y")))  #279 (line in Coconut source)
    updates = _size_update(40) + _size_update(4096)  #280 (line in Coconut source)
    assert _decode(table, updates + b"\xbe") == _headers(("bb", "y"))  #281 (line in Coconut source)
    assert _error_of(table, b"\xbf") == IndexOverrun(63)  #282 (line in Coconut source)
    unIO(decodeHeader(table, _incremental(b"cc", b"z")))  #283 (line in Coconut source)
    assert _decode(table, b"\xbe\xbf") == _headers(("cc", "z"), ("bb", "y"))  #284 (line in Coconut source)
    many = (_size_update(4095) + _size_update(4096)) * 1000  #285 (line in Coconut source)
    assert _decode(table, many + b"\xbe") == _headers(("cc", "z"))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_size_updates_one_after_another)  #277 (line in Coconut source)


@pytest.mark.parametrize("size", [0, 33, 40, 63, 64, 100, 127, 1023])  #289 (line in Coconut source)
@pytest.mark.parametrize("huffman", [False, True])  #290 (line in Coconut source)
@_coconut_lazy_annotated  #291 (line in Coconut source)
def test_small_tables(size: int, huffman: bool) -> None:  #291 (line in Coconut source)
    sent, received = _encoder(size), _decoder(size)  #292 (line in Coconut source)
    blocks = [  #293 (line in Coconut source)
        _headers(("aa", "x")),  #294 (line in Coconut source)
        _headers(("bb", "y")),  #295 (line in Coconut source)
        _headers(("aa", "x")),  #296 (line in Coconut source)
        _headers(("cc", ""), ("aa", "x")),  #297 (line in Coconut source)
        _headers(("dd", "z"), ("bb", "y"), ("cc", "")),  #298 (line in Coconut source)
        *[_headers((f"k{i}", "v")) for i in range(41)]  #299 (line in Coconut source)
        ] * 3  #300 (line in Coconut source)

    @_coconut_tco  #302 (line in Coconut source)
    def sent_and_received(headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Sequence[Header]:  #302 (line in Coconut source)
        _coconut_where_block_0 = unIO(  #305 (line in Coconut source)
            encodeHeader(EncodeStrategy(Linear(), huffman), 4096, sent, headers))  #306 (line in Coconut source)

        return _coconut_tail_call_of(_decode)(  #302 (line in Coconut source)
            received, _coconut_where_block_0)  #303 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sent_and_received, None, lambda: {"_coconut": lambda: _coconut, "Header": lambda: Header})  #302 (line in Coconut source)


    assert [sent_and_received(headers) for headers in blocks] == blocks  #309 (line in Coconut source)


# encoding



_X_KEY = _incremental(b"x-key", b"value")  #315 (line in Coconut source)


@pytest.mark.parametrize(  #318 (line in Coconut source)
    "limits, updates", [  #319 (line in Coconut source)
        ([0, 4096], [0, 4096]),  # the smallest of them, and the last  #321 (line in Coconut source)
        ([100, 0, 50], [0, 50]),  #322 (line in Coconut source)
        ([0,], [0,]),  #323 (line in Coconut source)
        ([4096, 0], [0,]), ([8192,], [4096,]),  # no more than its own size  #324 (line in Coconut source)
        ([0, 8192], [0, 4096]), ([], [])])  #326 (line in Coconut source)
@_coconut_lazy_annotated  #330 (line in Coconut source)
def test_new_limits(limits: _coconut.typing.Sequence[int], updates: _coconut.typing.Sequence[int]) -> None:  #330 (line in Coconut source)
    table = _encoder()  #331 (line in Coconut source)
    consume(map(lambda limit: unIO(setLimitForEncoding(limit, table)), limits))  #332 (line in Coconut source)
    encode = lambda: unIO(  #333 (line in Coconut source)
        encodeHeader(defaultEncodeStrategy, 99, table, _headers(("x-key", "value"))))  #334 (line in Coconut source)
    assert encode() == b"".join(map(_size_update, updates)) + _X_KEY  #336 (line in Coconut source)
    assert encode() in (_X_KEY, b"\xbe")  #337 (line in Coconut source)



def test_what_a_limit_evicts() -> None:  #340 (line in Coconut source)
    sent, received = _encoder(), _decoder()  #341 (line in Coconut source)
    headers = _headers(("x-key", "value"))  #342 (line in Coconut source)

    @_coconut_tco  #344 (line in Coconut source)
    def size() -> int:  #344 (line in Coconut source)
        block = unIO(encodeHeader(defaultEncodeStrategy, 99, sent, headers))  #345 (line in Coconut source)
        assert _decode(received, block) == headers  #346 (line in Coconut source)
        return _coconut_tail_call_of(len)(block)  #347 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(size, None, lambda: {"int": lambda: int})  #344 (line in Coconut source)


    assert (size(), size()) == (len(_X_KEY), 1)  #349 (line in Coconut source)
    unIO((seqM)(setLimitForEncoding(0, sent), setLimitForEncoding(4096, sent)))  #350 (line in Coconut source)
    assert (size(), size()) == (len(_X_KEY) + 4, 1)  #351 (line in Coconut source)


# strings and numbers


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_a_limit_evicts)  #340 (line in Coconut source)


@pytest.mark.parametrize(  #357 (line in Coconut source)
    "text, code", [  #358 (line in Coconut source)
        (b"", ""),  #360 (line in Coconut source)
        (b"www.example.com", "f1e3c2e5f23a6ba0ab90f4ff"),  #361 (line in Coconut source)
        (b"no-cache", "a8eb10649cbf"),  #362 (line in Coconut source)
        (b"custom-key", "25a849e95ba97d7f"),  #363 (line in Coconut source)
        (b"private", "aec3771a4b"), (  #364 (line in Coconut source)
            b"Mon, 21 Oct 2013 20:13:21 GMT",  #366 (line in Coconut source)
            "d07abe941054d444a8200595040b8166e082a62d1bff"),  #367 (line in Coconut source)
        (b"gzip", "9bd9ab"),  #369 (line in Coconut source)
        (b"\x09", "ffffea")])  #370 (line in Coconut source)
@_coconut_lazy_annotated  #373 (line in Coconut source)
def test_huffman(text: bytes, code: str) -> None:  #373 (line in Coconut source)
    assert encodeHuffman(text).hex() == code  #374 (line in Coconut source)
    assert decodeHuffman(bytes.fromhex(code)) == text  #375 (line in Coconut source)



def test_huffman_both_ways() -> None:  #378 (line in Coconut source)
    assertProperty(  #379 (line in Coconut source)
        forAll(arbitrary(bytes), lambda bs: decodeHuffman(encodeHuffman(bs)) == bs))  #380 (line in Coconut source)
    assert decodeHuffman(encodeHuffman(b"a" * 6000)) == b"a" * 6000  #382 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_huffman_both_ways)  #378 (line in Coconut source)


def test_huffman_errors() -> None:  #385 (line in Coconut source)
    codes = ["ff", "ffffeaff", "ffffffff", "00"]  #386 (line in Coconut source)
    assert [raised(lambda: decodeHuffman(bytes.fromhex(code))) for code in codes] == (  #387 (line in Coconut source)
        [TooLongEos(), TooLongEos(), EosInTheMiddle(), IllegalEos()])  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_huffman_errors)  #385 (line in Coconut source)


def test_integers() -> None:  #392 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def both_ways(n: int) -> T.Any:  #393 (line in Coconut source)
        return _coconut_tail_call_of(forAll)(  #394 (line in Coconut source)
            choose((0, integerLimit)),  #395 (line in Coconut source)
            lambda i: decodeInteger(n, *_split(encodeInteger(n, i))) == i)  #396 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(both_ways, None, lambda: {"int": lambda: int, "T": lambda: T})  #393 (line in Coconut source)


    consume(map(lambda n: assertProperty(both_ways(n)), range(1, 9)))  #399 (line in Coconut source)
    assert decodeInteger(7, *_split(encodeInteger(7, integerLimit))) == integerLimit  #400 (line in Coconut source)
    codes = [  #401 (line in Coconut source)
        encodeInteger(7, integerLimit + 1)[1:],  #402 (line in Coconut source)
        b"\x80" * 8 + b"\0",  #403 (line in Coconut source)
        b"\x83" + b"\xff" * 8 + b"\x01"]  #404 (line in Coconut source)
    assert [raised(lambda: decodeInteger(7, 127, code)) for code in codes] == (  #406 (line in Coconut source)
        [TooLargeInteger(),] * 3)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_integers)  #392 (line in Coconut source)


def _split(code: bytes) -> (_coconut.typing.Tuple[int, bytes]):  #411 (line in Coconut source)
    return (code[0], code[1:])  #411 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_split)  #411 (line in Coconut source)
