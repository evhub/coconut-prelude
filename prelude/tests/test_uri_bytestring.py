#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6477da65

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_uri_bytestring.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for URI.ByteString (the uri-bytestring package), some of them that package's."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.show import show  #7 (line in Coconut source)
from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Left  #8 (line in Coconut source)
from prelude.base.types import Right  #8 (line in Coconut source)
from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Control.Lens import set_  #9 (line in Coconut source)
from prelude.Control.Lens import view  #9 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #10 (line in Coconut source)
from prelude.Text.Read import readMaybe  #11 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.URI.ByteString")  # NOQA (all of it is tested)  #12 (line in Coconut source)
from prelude.URI.ByteString import *  # NOQA (all of it is tested)  #12 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #12 (line in Coconut source)

_strict = _coconut_partial(parseURI, strictURIParserOptions)  #14 (line in Coconut source)
_lax = _coconut_partial(parseURI, laxURIParserOptions)  #15 (line in Coconut source)


@_coconut_tco  #18 (line in Coconut source)
def _on(host: bytes, user: T.Any=nothing, port: T.Any=nothing) -> T.Any:  #18 (line in Coconut source)
    return _coconut_tail_call_of(Just)(Authority(user, Host(host), port))  #19 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_on)  #18 (line in Coconut source)


@_coconut_tco  #22 (line in Coconut source)
def _uri(  #22 (line in Coconut source)
    scheme: bytes,  #23 (line in Coconut source)
    authority: T.Any,  #24 (line in Coconut source)
    path: bytes=b"",  #25 (line in Coconut source)
    query: T.Any=(),  #26 (line in Coconut source)
    fragment: T.Any=nothing  #27 (line in Coconut source)
    ) -> T.Any:  #28 (line in Coconut source)
    return _coconut_tail_call_of(Right)(URI(Scheme(scheme), authority, path, Query(list(query)), fragment))  #29 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uri)  #22 (line in Coconut source)


@pytest.mark.parametrize("text, host", [  #32 (line in Coconut source)
    (b"http://www.example.org", b"www.example.org"),  #33 (line in Coconut source)
    (b"http://192.168.1.1", b"192.168.1.1"), (  #34 (line in Coconut source)
        b"http://[FEDC:BA98:7654:3210:FEDC:BA98:7654:3210]",  #36 (line in Coconut source)
        b"FEDC:BA98:7654:3210:FEDC:BA98:7654:3210"),  #37 (line in Coconut source)
    (b"http://[1080:0:0:0:8:800:200C:417A]", b"1080:0:0:0:8:800:200C:417A"),  #39 (line in Coconut source)
    (b"http://[3ffe:2a00:100:7031::1]", b"3ffe:2a00:100:7031::1"),  #40 (line in Coconut source)
    (b"http://[::192.9.5.5]", b"::192.9.5.5"),  #41 (line in Coconut source)
    (b"http://[::FFFF:129.144.52.38]", b"::FFFF:129.144.52.38"),  #42 (line in Coconut source)
    (b"http://[::10.0.0.1]", b"::10.0.0.1"),  #43 (line in Coconut source)
    (b"http://[::]", b"::"),  #44 (line in Coconut source)
    (b"http://[2010:836B:4179::836B:4179]", b"2010:836B:4179::836B:4179"),  #45 (line in Coconut source)
    (b"http://[v1.fe80::a+en1]", b"v1.fe80::a+en1")])  #46 (line in Coconut source)
@_coconut_lazy_annotated  #48 (line in Coconut source)
def test_hosts(text: bytes, host: bytes) -> None:  #48 (line in Coconut source)
    parsed = _strict(text)  #49 (line in Coconut source)
    assert parsed == _uri(b"http", _on(host))  #50 (line in Coconut source)
    assert parsed.__fmap__(serializeURIRef_) == Right(text)  #51 (line in Coconut source)



def test_parsing() -> None:  #54 (line in Coconut source)
    example = _on(b"www.example.org")  #55 (line in Coconut source)
    named = lambda name, password: _on(b"www.example.org", Just(UserInfo(name, password)))  #56 (line in Coconut source)
    cases = [  #57 (line in Coconut source)
        (b"http://www.example.org/", _uri(b"http", example, b"/")), (  #58 (line in Coconut source)
            b"https://user:pass:wo%20rd@www.example.org?foo=bar&foo=baz+quux#frag",  #60 (line in Coconut source)
            _uri(  #61 (line in Coconut source)
                b"https", named(b"user", b"pass:wo rd"), b"",  #62 (line in Coconut source)
                [(b"foo", b"bar"), (b"foo", b"baz+quux")], Just(b"frag"))),  #63 (line in Coconut source)
        (b"https://user@www.example.org", _uri(b"https", named(b"user", b""))),  #66 (line in Coconut source)
        (b"https://@www.example.org", _uri(b"https", named(b"", b""))),  #67 (line in Coconut source)
        (b"https://::@www.example.org", _uri(b"https", named(b"", b":"))), (  #68 (line in Coconut source)
            b"http://www.example.org?foo=bar&",  #70 (line in Coconut source)
            _uri(b"http", example, b"", [(b"foo", b"bar"),])), (  #71 (line in Coconut source)
            b"http://www.google.com:80/aclk?sa=l&q=&adurl=http://www.aruba.com/hotels%3Ftid%3D122",  #74 (line in Coconut source)
            _uri(  #75 (line in Coconut source)
                b"http", _on(b"www.google.com", port=Just(Port(80))), b"/aclk", [  #76 (line in Coconut source)
                    (b"sa", b"l"),  #78 (line in Coconut source)
                    (b"q", b""),  #79 (line in Coconut source)
                    (b"adurl", b"http://www.aruba.com/hotels?tid=122")])), (  #80 (line in Coconut source)
            b"http://www.example.org/foo#bar",  #85 (line in Coconut source)
            _uri(b"http", example, b"/foo", fragment=Just(b"bar"))), (  #86 (line in Coconut source)
            b"http://www.example.org/foo#",  #89 (line in Coconut source)
            _uri(b"http", example, b"/foo", fragment=Just(b""))), (  #90 (line in Coconut source)
            b"https://www.example.org?listParam%5B%5D=foo,bar",  #93 (line in Coconut source)
            _uri(b"https", example, b"", [(b"listParam[]", b"foo,bar"),])), (  #94 (line in Coconut source)
            b"https://www.example.org#only-fragment",  #97 (line in Coconut source)
            _uri(b"https", example, fragment=Just(b"only-fragment"))), (  #98 (line in Coconut source)
            b"https://www.example.org/weird%20path",  #101 (line in Coconut source)
            _uri(b"https", example, b"/weird path")),  #102 (line in Coconut source)
        (b"http://www.example.org/.", _uri(b"http", example, b"/.")),  #104 (line in Coconut source)
        (b"http:/.", _uri(b"http", nothing, b"/.")),  #105 (line in Coconut source)
        (b"file:c:/foo", _uri(b"file", nothing, b"c:/foo")),  #106 (line in Coconut source)
        (b"file:///foo", _uri(b"file", nothing, b"/foo"))]  #107 (line in Coconut source)
    assert [_strict(text) for text, _ in cases] == [parsed for _, parsed in cases]  #109 (line in Coconut source)
    assert _lax(b"https://www.example.org?listParam[]=foo,bar") == cases[9][1]  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parsing)  #54 (line in Coconut source)


def test_failures() -> None:  #113 (line in Coconut source)
    cases = [  #114 (line in Coconut source)
        (b"$$$$://www.example.org/", MalformedScheme(NonAlphaLeading())),  #115 (line in Coconut source)
        (b"http", MalformedScheme(MissingColon())),  #116 (line in Coconut source)
        (b"http://www.example.org/foo#bar#baz", MalformedFragment()),  #117 (line in Coconut source)
        (b"https://www.example.org?listParam[]=foo,bar", MalformedQuery()),  #118 (line in Coconut source)
        (b"file:///foo/%F", MalformedPath()),  #119 (line in Coconut source)
        (b"file:///foo/?foo=%F", MalformedQuery())]  #120 (line in Coconut source)
    assert [_strict(text) for text, _ in cases] == [Left(error) for _, error in cases]  #122 (line in Coconut source)
    errors = [error for _, error in cases] + [  #123 (line in Coconut source)
        MalformedScheme(InvalidChars()),  #124 (line in Coconut source)
        OtherError("x")]  #125 (line in Coconut source)
    assert [readMaybe(show(error), URIParseError) for error in errors] == [  #127 (line in Coconut source)
        Just(e) for e in errors]  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #113 (line in Coconut source)


def test_relative() -> None:  #132 (line in Coconut source)
    parse = _coconut_partial(parseRelativeRef, strictURIParserOptions)  #133 (line in Coconut source)
    assert parse(b"verysimple") == Right(  #134 (line in Coconut source)
        RelativeRef(nothing, b"verysimple", Query([]), nothing))  #135 (line in Coconut source)
    assert parse(b"this:that/thap/sub?1=2") == Left(MalformedPath())  #137 (line in Coconut source)
    dotted = RelativeRef(  #138 (line in Coconut source)
        nothing, b"./this:that/thap/sub", Query([(b"1", b"2"),]), nothing)  #139 (line in Coconut source)
    assert parse(b"./this:that/thap/sub?1=2") == Right(dotted)  #141 (line in Coconut source)
    assert parse(b"//host/x") == Right(  #142 (line in Coconut source)
        RelativeRef(_on(b"host"), b"/x", Query([]), nothing))  #143 (line in Coconut source)
    absolute = toAbsolute(Scheme(b"http"), dotted)  #145 (line in Coconut source)
    assert (  #146 (line in Coconut source)
        absolute == URI(Scheme(b"http"), *dotted) == toAbsolute(Scheme(b"ftp"), absolute))  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_relative)  #132 (line in Coconut source)


@pytest.mark.parametrize("text", [  #151 (line in Coconut source)
    b"ftp://ftp.is.co.za/rfc/rfc1808.txt", b"http://www.ietf.org/rfc/rfc2396.txt",  #152 (line in Coconut source)
    b"mailto:John.Doe@example.com", b"news:comp.infosystems.www.servers.unix",  #153 (line in Coconut source)
    b"tel:+1-816-555-1212",  #154 (line in Coconut source)
    b"telnet://192.0.2.16:80/",  #155 (line in Coconut source)
    b"http://example.com/foo#bar%20baz",  #156 (line in Coconut source)
    b"http://example.com/foo?bar%20baz=quux",  #157 (line in Coconut source)
    b"http://example.com/foo?bar=baz%20quux#bar%20baz",  #158 (line in Coconut source)
    b"http://a%40b:c%2Fd@example.com"])  #159 (line in Coconut source)
@_coconut_lazy_annotated  #161 (line in Coconut source)
def test_round_trips(text: bytes) -> None:  #161 (line in Coconut source)
    assert _strict(text).__fmap__(serializeURIRef_) == Right(text)  #162 (line in Coconut source)



def test_serializing() -> None:  #165 (line in Coconut source)
    authority = _on(  #166 (line in Coconut source)
        b"www.example.org", Just(UserInfo(b"user", b"pass")), Just(Port(123)))  #167 (line in Coconut source)
    ref = RelativeRef(authority, b"/", Query([(b"foo", b"bar"),]), Just(b"somefragment"))  #169 (line in Coconut source)
    text = b"//user:pass@www.example.org:123/?foo=bar#somefragment"  #170 (line in Coconut source)
    assert toLazyByteString(serializeURIRef(ref)) == text  #171 (line in Coconut source)
    assert serializeURIRef_(toAbsolute(Scheme(b"http"), ref)) == b"http:" + text  #172 (line in Coconut source)
    parts = [  #173 (line in Coconut source)
        serializeUserInfo(UserInfo(b"a", b"b")), serializeFragment(Just(b"x y")),  #174 (line in Coconut source)
        serializeQuery(noNormalization, ref.rrQuery), urlEncodePath(b"/a:b c"),  #175 (line in Coconut source)
        urlEncodeQuery(b"a:b"),  #176 (line in Coconut source)
        urlEncode(b"/", b"/:"),  #177 (line in Coconut source)
        normalizeURIRef(noNormalization, ref),  #178 (line in Coconut source)
        serializeAuthority(  #179 (line in Coconut source)
            noNormalization, nothing, Authority(nothing, Host(b"h"), nothing))]  #180 (line in Coconut source)
    assert [toLazyByteString(part) for part in parts] == [  #183 (line in Coconut source)
        b"a:b@", b"#x%20y", b"?foo=bar", b"%2Fa:b%20c", b"a%3Ab", b"/%3A", text, b"//h"]  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_serializing)  #165 (line in Coconut source)


def test_normalizing() -> None:  #188 (line in Coconut source)
    ftp = noNormalization._replace(unoDefaultPorts={Scheme(b"ftp"): Port(21)})  #189 (line in Coconut source)
    of = noNormalization._replace  #190 (line in Coconut source)
    cases = [  #191 (line in Coconut source)
        (of(unoDowncaseScheme=True), b"hTtP://example.org", b"http://example.org"),  #192 (line in Coconut source)
        (of(unoDowncaseHost=True), b"http://ExAmPlE.org", b"http://example.org"),  #193 (line in Coconut source)
        (of(unoDropDefPort=True), b"http://example.org:80", b"http://example.org"),  #194 (line in Coconut source)
        (of(unoDropDefPort=True), b"https://example.org:443", b"https://example.org"),  #195 (line in Coconut source)
        (of(unoDropDefPort=True), b"http://example.org", b"http://example.org"), (  #196 (line in Coconut source)
            of(unoDropDefPort=True),  #198 (line in Coconut source)
            b"http://example.org:8000",  #199 (line in Coconut source)
            b"http://example.org:8000"), (  #200 (line in Coconut source)
            of(unoDropDefPort=True),  #203 (line in Coconut source)
            b"bogus://example.org:9999",  #204 (line in Coconut source)
            b"bogus://example.org:9999"), (  #205 (line in Coconut source)
            ftp._replace(unoDropDefPort=True),  #208 (line in Coconut source)
            b"ftp://example.org:21",  #209 (line in Coconut source)
            b"ftp://example.org"),  #210 (line in Coconut source)
        (ftp, b"ftp://example.org:21", b"ftp://example.org:21"), (  #212 (line in Coconut source)
            ftp._replace(unoDropDefPort=True),  #214 (line in Coconut source)
            b"http://example.org:80",  #215 (line in Coconut source)
            b"http://example.org:80"),  #216 (line in Coconut source)
        (httpNormalization, b"HTTP://example.org:80", b"http://example.org/"),  #218 (line in Coconut source)
        (of(unoSlashEmptyPath=True), b"http://example.org", b"http://example.org/"), (  #219 (line in Coconut source)
            of(unoSlashEmptyPath=True),  #221 (line in Coconut source)
            b"http://example.org/foo/bar",  #222 (line in Coconut source)
            b"http://example.org/foo/bar"), (  #223 (line in Coconut source)
            of(unoDropExtraSlashes=True),  #226 (line in Coconut source)
            b"http://a.org/foo//bar///baz",  #227 (line in Coconut source)
            b"http://a.org/foo/bar/baz"), (  #228 (line in Coconut source)
            of(unoSortParameters=True), b"http://a.org/foo?zulu=1&charlie=&alpha=1",  #231 (line in Coconut source)
            b"http://a.org/foo?alpha=1&charlie=&zulu=1"),  #232 (line in Coconut source)
        (rfc3986Normalization, b"http://a.org/a/b/c/./../../g", b"http://a.org/a/g"),  #234 (line in Coconut source)
        (rfc3986Normalization, b"http://a.org/a/..", b"http://a.org/"),  #235 (line in Coconut source)
        (rfc3986Normalization, b"mid:content=5/../6", b"mid:/6"),  #236 (line in Coconut source)
        (rfc3986Normalization, b"x:../a/./b/.", b"x:a/b/"), (  #237 (line in Coconut source)
            noNormalization,  #239 (line in Coconut source)
            b"http://a.org/a?foo%3abar=baz",  #240 (line in Coconut source)
            b"http://a.org/a?foo%3Abar=baz"),  #241 (line in Coconut source)
        (aggressiveNormalization, b"http://example.org/", b"http://example.org/")]  #243 (line in Coconut source)
    assert [  #245 (line in Coconut source)
        _lax(text).__fmap__(_coconut_partial(normalizeURIRef_, options)) for options, text, _ in cases  #246 (line in Coconut source)
        ] == [Right(expected) for _, _, expected in cases]  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_normalizing)  #188 (line in Coconut source)


def test_types() -> None:  #250 (line in Coconut source)
    query = Query([(b"a", b"1"),])  #251 (line in Coconut source)
    assert query.__mappend__(Query([(b"b", b"2"),])) == Query(  #252 (line in Coconut source)
        [(b"a", b"1"), (b"b", b"2")])  #253 (line in Coconut source)
    assert query.__mappend__(Query.__mempty__()) == query  #255 (line in Coconut source)
    assert readMaybe(show(query), Query) == Just(query)  #256 (line in Coconut source)
    assert Scheme(b"a") < Scheme(b"b") and httpDefaultPorts[Scheme(b"https")] == Port(  #257 (line in Coconut source)
        443)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_types)  #250 (line in Coconut source)


def test_lenses() -> None:  #262 (line in Coconut source)
    authority = Authority(Just(UserInfo(b"u", b"p")), Host(b"h"), Just(Port(1)))  #263 (line in Coconut source)
    ref = RelativeRef(Just(authority), b"/", Query([(b"a", b"b"),]), Just(b"f"))  #264 (line in Coconut source)
    uri = toAbsolute(Scheme(b"s"), ref)  #265 (line in Coconut source)
    cases: T.List[T.Any] = [  #266 (line in Coconut source)
        (schemeBSL, Scheme(b"s"), b"s"),  #267 (line in Coconut source)
        (hostBSL, Host(b"h"), b"h"),  #268 (line in Coconut source)
        (portNumberL, Port(1), 1),  #269 (line in Coconut source)
        (authorityUserInfoL, authority, Just(UserInfo(b"u", b"p"))),  #270 (line in Coconut source)
        (authorityHostL, authority, Host(b"h")),  #271 (line in Coconut source)
        (authorityPortL, authority, Just(Port(1))),  #272 (line in Coconut source)
        (uiUsernameL, UserInfo(b"u", b"p"), b"u"),  #273 (line in Coconut source)
        (uiPasswordL, UserInfo(b"u", b"p"), b"p"),  #274 (line in Coconut source)
        (queryPairsL, ref.rrQuery, [(b"a", b"b"),]), (uriSchemeL, uri, Scheme(b"s")),  #275 (line in Coconut source)
        (authorityL, uri, Just(authority)), (authorityL, ref, Just(authority)),  #276 (line in Coconut source)
        (pathL, uri, b"/"), (pathL, ref, b"/"), (queryL, uri, ref.rrQuery),  #277 (line in Coconut source)
        (queryL, ref, ref.rrQuery),  #278 (line in Coconut source)
        (fragmentL, uri, Just(b"f")),  #279 (line in Coconut source)
        (fragmentL, ref, Just(b"f"))]  #280 (line in Coconut source)
    assert [view(field, x) for field, x, _ in cases] == [found for _, _, found in cases]  #282 (line in Coconut source)
    assert (  #283 (line in Coconut source)
        [view(field, set_(field, "new", x)) for field, x, _ in cases]  #284 (line in Coconut source)
        == ["new",] * len(cases))  #285 (line in Coconut source)
    assert set_(pathL, b"/new", ref) == ref._replace(rrPath=b"/new")  #287 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_lenses)  #262 (line in Coconut source)
