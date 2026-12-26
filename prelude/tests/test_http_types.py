#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd44eb4db

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_http_types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.HTTP.Types."""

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



from prelude.Prelude import Just  #3 (line in Coconut source)
from prelude.Prelude import Left  #3 (line in Coconut source)
from prelude.Prelude import Right  #3 (line in Coconut source)
from prelude.Prelude import fromEnum  #3 (line in Coconut source)
from prelude.Prelude import maxBound  #3 (line in Coconut source)
from prelude.Prelude import minBound  #3 (line in Coconut source)
from prelude.Prelude import nothing  #3 (line in Coconut source)
from prelude.Prelude import show  #3 (line in Coconut source)
from prelude.Prelude import toEnum  #3 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #14 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #15 (line in Coconut source)
from prelude.Data.List import lookup  #16 (line in Coconut source)
from prelude.Network.HTTP.Types import ByteRangeFrom  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import ByteRangeFromTo  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import ByteRangeSuffix  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import GET  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import HttpVersion  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import PATCH  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import QE  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import QN  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import Status  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import StdMethod  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import decodePath  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import decodePathSegments  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import encodePath  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import encodePathSegments  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import encodePathSegmentsRelative  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import extractPath  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import hContentType  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import http11  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import mkStatus  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import notFound404  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import parseByteRanges  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import parseMethod  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import parseQuery  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import parseQueryReplacePlus  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import parseQueryText  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import parseSimpleQuery  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import renderByteRange  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import renderByteRanges  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import renderMethod  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import renderQuery  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import renderQueryPartialEscape  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import renderQueryText  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import renderSimpleQuery  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import statusIsClientError  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import statusIsServerError  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import statusIsSuccessful  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import toQuery  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import urlDecode  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import urlEncode  #17 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #56 (line in Coconut source)


def test_status() -> None:  #59 (line in Coconut source)
    assert status404 is notFound404, TYPE_CHECKING or _coconut_assert_msg('status404 is notFound404', 'status404', status404, 'notFound404', notFound404)  #60 (line in Coconut source)
    assert Status(404, b"Nope") == notFound404 and hash(Status(404)) == hash(notFound404)  #61 (line in Coconut source)
    assert show(status200) == 'Status {statusCode = 200, statusMessage = "OK"}'  #62 (line in Coconut source)
    assert (  #63 (line in Coconut source)
        statusIsClientError(status404)  #64 (line in Coconut source)
        and not statusIsServerError(status404)  #65 (line in Coconut source)
        and statusIsSuccessful(status200))  #66 (line in Coconut source)
    assert status200 < status404, TYPE_CHECKING or _coconut_assert_msg('status200 < status404', 'status200', status200, 'status404', status404)  #68 (line in Coconut source)
    assert (  #69 (line in Coconut source)
        toEnum(404, Status).statusMessage == b"Not Found" and fromEnum(status404) == 404)  #70 (line in Coconut source)
    assert (minBound(Status).statusCode, maxBound(Status).statusCode) == (100, 511)  #72 (line in Coconut source)
    assert toEnum(299, Status) == mkStatus(299, b"")  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_status)  #59 (line in Coconut source)


def test_method_version_header() -> None:  #76 (line in Coconut source)
    assert parseMethod(b"GET") == Right(GET()) and parseMethod(b"BREW") == Left(b"BREW")  #77 (line in Coconut source)
    assert (  #78 (line in Coconut source)
        renderMethod(Right(PATCH())) == b"PATCH"  #79 (line in Coconut source)
        and renderMethod(Left(b"BREW")) == b"BREW")  #80 (line in Coconut source)
    assert minBound(StdMethod) == GET() and maxBound(StdMethod) == PATCH()  #82 (line in Coconut source)
    assert show(http11) == "HTTP/1.1" and http11 > HttpVersion(1, 0)  #83 (line in Coconut source)
    assert lookup(mk(b"content-TYPE"), [(hContentType, b"text/html"),]) == Just(  #84 (line in Coconut source)
        b"text/html")  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_method_version_header)  #76 (line in Coconut source)


def test_byte_ranges() -> None:  #89 (line in Coconut source)
    cases = [  #90 (line in Coconut source)
        (b"error", nothing),  #91 (line in Coconut source)
        (b"bytes=0-499", Just([ByteRangeFromTo(0, 499),])),  #92 (line in Coconut source)
        (b"bytes=500-999", Just([ByteRangeFromTo(500, 999),])),  #93 (line in Coconut source)
        (b"bytes=-500", Just([ByteRangeSuffix(500),])),  #94 (line in Coconut source)
        (b"bytes=9500-", Just([ByteRangeFrom(9500),])),  #95 (line in Coconut source)
        (b"bytes=0-0,-1", Just([ByteRangeFromTo(0, 0), ByteRangeSuffix(1)])), (  #96 (line in Coconut source)
            b"bytes=500-600,601-999",  #98 (line in Coconut source)
            Just([ByteRangeFromTo(500, 600), ByteRangeFromTo(601, 999)])), (  #99 (line in Coconut source)
            b"bytes=500-700,601-999",  #102 (line in Coconut source)
            Just([ByteRangeFromTo(500, 700), ByteRangeFromTo(601, 999)])),  #103 (line in Coconut source)
        (b"bytes=5-3", nothing),  #105 (line in Coconut source)
        (b"bytes=", nothing),  #106 (line in Coconut source)
        (b"bytes=1", nothing)]  #107 (line in Coconut source)
    assert [parseByteRanges(s) for s, _ in cases] == [expected for _, expected in cases]  #109 (line in Coconut source)
    assert renderByteRange(ByteRangeFrom(2048)) == b"2048-"  #110 (line in Coconut source)
    assert (  #111 (line in Coconut source)
        renderByteRanges([ByteRangeFrom(2048), ByteRangeSuffix(20)])  #112 (line in Coconut source)
        == b"bytes=2048-,-20")  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_byte_ranges)  #89 (line in Coconut source)


def test_queries() -> None:  #117 (line in Coconut source)
    query = [(b"a", Just(b"1")), (b"b", nothing), (b"c", Just(b"x y"))]  #118 (line in Coconut source)
    assert parseQuery(b"?a=1&b&c=x+y") == query == parseQuery(b"a=1;b;c=x%20y")  #119 (line in Coconut source)
    assert (  #120 (line in Coconut source)
        parseQuery(b"") == []  #121 (line in Coconut source)
        and parseQuery(b"&") == [(b"", nothing),]  #122 (line in Coconut source)
        and parseQuery(b"a&") == [(b"a", nothing),])  #123 (line in Coconut source)
    assert parseQueryReplacePlus(False, b"a+b=1+2") == [(b"a+b", Just(b"1+2")),]  #125 (line in Coconut source)
    assert renderQuery(True, query) == b"?a=1&b&c=x%20y" and renderQuery(True, []) == b""  #126 (line in Coconut source)
    assert renderQuery(False, query) == b"a=1&b&c=x%20y"  #127 (line in Coconut source)
    assert renderSimpleQuery(True, [(b"q", b"a&b"),]) == b"?q=a%26b"  #128 (line in Coconut source)
    assert parseSimpleQuery(b"a&b=") == [(b"a", b""), (b"b", b"")]  #129 (line in Coconut source)
    assert parseQueryText(b"k=%D7%A9&bad=%FF") == [  #130 (line in Coconut source)
        ("k", Just("ש")), ("bad", Just("\ufffd"))]  #131 (line in Coconut source)
    assert (toLazyByteString)(renderQueryText(True, [("k", Just("ש")),])) == b"?k=%D7%A9"  #133 (line in Coconut source)
    said = 'They said: "שלום"'.encode()  #134 (line in Coconut source)
    assert renderQueryPartialEscape(True, [(b"a", [QN(b"x:z + "), QE(said)]),]) == (  #135 (line in Coconut source)
        b"?a=x:z + They%20said%3A%20%22%D7%A9%D7%9C%D7%95%D7%9D%22")  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_queries)  #117 (line in Coconut source)


def test_query_like() -> None:  #140 (line in Coconut source)
    assert toQuery([("a", "1"), ("b", Just("2")), ("c", nothing)]) == [  #141 (line in Coconut source)
        (b"a", Just(b"1")), (b"b", Just(b"2")), (b"c", nothing)]  #142 (line in Coconut source)
    assert toQuery([Just((b"a", b"1")), nothing]) == [(b"a", Just(b"1")),]  #144 (line in Coconut source)
    assert toQuery({"a": "é"}) == [(b"a", Just("é".encode())),]  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_query_like)  #140 (line in Coconut source)


def test_urls() -> None:  #148 (line in Coconut source)
    assert (  #149 (line in Coconut source)
        urlEncode(True, b"a b/~:%") == b"a%20b%2F~%3A%25"  #150 (line in Coconut source)
        and urlEncode(False, b"a b/~:%") == b"a%20b%2F~:%25")  #151 (line in Coconut source)
    assert (  #153 (line in Coconut source)
        urlDecode(True, b"a+b%20c%Q%4") == b"a b c%Q%4"  #154 (line in Coconut source)
        and urlDecode(False, b"a+b%2b") == b"a+b+")  #155 (line in Coconut source)
    def _coconut_lambda_0(s: bytes, query: bool):  #158 (line in Coconut source)
        return urlDecode(query, urlEncode(query, s)) == s  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None,  #157 (line in Coconut source)
        lambda: {"bytes": lambda: bytes, "bool": lambda: bool})  #158 (line in Coconut source)



    assertProperty(_coconut_lambda_0)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urls)  #148 (line in Coconut source)


def test_paths() -> None:  #162 (line in Coconut source)
    assert (  #163 (line in Coconut source)
        (toLazyByteString)(encodePathSegments(["foo", "bar1", "~baz"]))  #164 (line in Coconut source)
        == b"/foo/bar1/~baz")  #165 (line in Coconut source)
    assert (  #167 (line in Coconut source)
        (toLazyByteString)(encodePathSegments(["foo bar", "baz/bin"]))  #168 (line in Coconut source)
        == b"/foo%20bar/baz%2Fbin")  #169 (line in Coconut source)
    assert (  #171 (line in Coconut source)
        (toLazyByteString)(encodePathSegments(["שלום",])) == b"/%D7%A9%D7%9C%D7%95%D7%9D")  #172 (line in Coconut source)
    assert (toLazyByteString)(encodePathSegmentsRelative(["a", "b c"])) == b"a/b%20c"  #174 (line in Coconut source)
    assert [decodePathSegments(p) for p in (b"", b"/", b"/a", b"a/", b"/a%2Fb//c")] == [  #175 (line in Coconut source)
        [], [], ["a",], ["a", ""], ["a/b", "", "c"]]  #176 (line in Coconut source)
    assert decodePath(b"/a%20b/c?d=e") == (["a b", "c"], [(b"d", Just(b"e")),])  #178 (line in Coconut source)
    assert (toLazyByteString)(encodePath(["a b",], [(b"d", Just(b"e")),])) == b"/a%20b?d=e"  #179 (line in Coconut source)
    assert [  #180 (line in Coconut source)
        extractPath(url)  #181 (line in Coconut source)
        for url in (  #182 (line in Coconut source)
            b"/path",  #183 (line in Coconut source)
            b"http://example.com:8080/path",  #184 (line in Coconut source)
            b"http://example.com",  #185 (line in Coconut source)
            b"",  #186 (line in Coconut source)
            b"www.google.com/some/path")  #187 (line in Coconut source)
        ] == [b"/path", b"/path", b"/", b"/", b"www.google.com/some/path"]  #189 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths)  #162 (line in Coconut source)
