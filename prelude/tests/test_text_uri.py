#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x405962aa

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_text_uri.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.URI: the tests of Haskell's modern-uri, and its two parsers compared.
"""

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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)
from urllib.parse import unquote  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.base.classes import asTypeOf  #10 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U2a  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.Data.Either import isLeft  #15 (line in Coconut source)
from prelude.Control.Lens import over  #16 (line in Coconut source)
from prelude.Control.Lens import toListOf  #16 (line in Coconut source)
from prelude.Control.Lens import view  #16 (line in Coconut source)
from prelude.Test.QuickCheck import arbitrary  #17 (line in Coconut source)
from prelude.Test.QuickCheck import assertProperty  #17 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #17 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #17 (line in Coconut source)
from prelude.Test.QuickCheck import Gen  #17 (line in Coconut source)
from prelude.Test.QuickCheck import listOf  #17 (line in Coconut source)
from prelude.Test.QuickCheck import oneof  #17 (line in Coconut source)
from prelude.Test.QuickCheck import scale  #17 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #17 (line in Coconut source)
from prelude.Text.Megaparsec import eof  #28 (line in Coconut source)
from prelude.Text.Megaparsec import runParser  #28 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import eeof  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import elabel  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import err  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import etok  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import etoks  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import utok  #29 (line in Coconut source)
from prelude.Text.Megaparsec.Error.Builder import utoks  #29 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.URI")  # NOQA (all of it is tested)  #32 (line in Coconut source)
from prelude.Text.URI import *  # NOQA (all of it is tested)  #32 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #32 (line in Coconut source)
from prelude.Text.URI import Lens as L  #33 (line in Coconut source)
from prelude.Text.URI import QQ  #33 (line in Coconut source)
from prelude.Text.URI.Parser import parseURI  #34 (line in Coconut source)
from prelude.Text.URI.Parser import parseURIBs  #34 (line in Coconut source)
from prelude.tests.helpers import raised  #35 (line in Coconut source)


_TEST_URI = (  #38 (line in Coconut source)
    "https://mark%3A%40:secret:%40@github.com:443/mrkkrp/modern-uri%2B:@"  #39 (line in Coconut source)
    + "?foo:@=bar+:@#fragment:@")  #40 (line in Coconut source)

_uri = URI(  #43 (line in Coconut source)
    Just(QQ.scheme("https")),  #44 (line in Coconut source)
    Right(Authority(  #45 (line in Coconut source)
        Just(UserInfo(mkUsername("mark:@"), Just(mkPassword("secret:@")))),  #46 (line in Coconut source)
        QQ.host("github.com"),  #47 (line in Coconut source)
        Just(443))),  #48 (line in Coconut source)
    [mkPathPiece("mrkkrp"), mkPathPiece("modern-uri+:@")],  #50 (line in Coconut source)
    [QueryParam(mkQueryKey("foo:@"), mkQueryValue("bar :@")),],  #51 (line in Coconut source)
    Just(mkFragment("fragment:@")))  #52 (line in Coconut source)


def _error(text: str) -> T.Any:  #56 (line in Coconut source)
    """What the parser says is wrong with some text."""  #57 (line in Coconut source)
    bundle: T.Any = parseURI(text).x  #58 (line in Coconut source)
    return bundle.args[0].bundleErrors.head  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error)  #56 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _mconcat(*parts: T.Any) -> T.Any:  #62 (line in Coconut source)
    return _coconut_tail_call_of(reduce)(lambda x, y: x.__mappend__(y), parts)  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_mconcat)  #62 (line in Coconut source)


def _texts(path: _coconut.typing.Sequence[RText[PathPiece]]) -> _coconut.typing.Sequence[str]:  #65 (line in Coconut source)
    return [*map(unRText, path),]  #65 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_texts)  #65 (line in Coconut source)


def test_parse_and_render():  #68 (line in Coconut source)
    assert QQ.uri(_TEST_URI) == _uri  #69 (line in Coconut source)
    assert unIO(mkURIBs(_TEST_URI.encode())) == _uri  #70 (line in Coconut source)
    assert render(_uri) == renderStr(_uri) == str(_uri) == _TEST_URI  #71 (line in Coconut source)
    assert renderBs(_uri) == _TEST_URI.encode()  #72 (line in Coconut source)
    assert renderStr_(_uri)("!") == _TEST_URI + "!"  #73 (line in Coconut source)
    assert QQ.uri("") == emptyURI  #74 (line in Coconut source)
    assert render(emptyURI) == ""  #75 (line in Coconut source)
    empty = QueryFlag(mkQueryKey(""))  #76 (line in Coconut source)
    assert (  #77 (line in Coconut source)
        QQ.uri(_TEST_URI.replace("?", "?&"))  #78 (line in Coconut source)
        == _uri._replace(uriQuery=(empty, *_uri.uriQuery)))  #79 (line in Coconut source)



@pytest.mark.parametrize("text", [  #83 (line in Coconut source)
    "https:/fir:st/se:cond", "//host/fir:st/se:cond", "a+b.c-d:path",  #84 (line in Coconut source)
    "https://example.com/", "https://example.com", "mailto:john.smith@example.org",  #85 (line in Coconut source)
    "/.//evil.com", ".//evil.com", "data:,A%20brief%20note",  #86 (line in Coconut source)
    "data:text/plain;charset=utf-8,caf%C3%A9%20au%20lait", "cid:foo4*foo1@bar.net",  #87 (line in Coconut source)
    "file:///", "file://", "file:///etc/hosts", "http://@example.com/",  #88 (line in Coconut source)
    "http://:secret@example.com/", "http://example.com/?", "http://example.com/?a=1&",  #89 (line in Coconut source)
    "http://example.com/?a&&b", "http://example.com/?=v", "http://example.com/?a=b%3Dc",  #90 (line in Coconut source)
    "http://a/b;c=d", "http://a/b%3Bc", "http://a/x/%3A", "http://a/a@b",  #91 (line in Coconut source)
    "http://a/?a=b=c", "http://a/?q=%20", "http://a/?q=a+b%2Bc", "http://a/#%3B",  #92 (line in Coconut source)
    "mailto:a@b", "mailto:a%40b", "http://us%21er:p%3Bw@a/", "http://ex%2Cam.com/",  #93 (line in Coconut source)
    "http://i%E2%9D%A4.ws/", "http://col%C2%B7legi.cat/", "http://a,b;c=d!/",  #94 (line in Coconut source)
    "http://a:18446744073709551615", "http://104.155.144.4.sslip.io:443/", "a%3Ab/c:d",  #95 (line in Coconut source)
    "http://a//b", "a//b/", "//h//"])  #96 (line in Coconut source)
def test_kept(text):  #98 (line in Coconut source)
    """What's written again just as it was."""  #99 (line in Coconut source)
    assert render(QQ.uri(text)) == text  #100 (line in Coconut source)



def test_normalized():  #103 (line in Coconut source)
    cases = [  #104 (line in Coconut source)
        ("http://a/%7e", "http://a/~"),  #105 (line in Coconut source)
        ("http://a/%3b", "http://a/%3B"),  #106 (line in Coconut source)
        ("HTTP://Ex%2cam.COM/", "http://ex%2Cam.com/"),  #107 (line in Coconut source)
        ("http://%C3%89x.com/", "http://%C3%A9x.com/"),  #108 (line in Coconut source)
        ("http://%c3%89%2cX.com/", "http://%C3%A9%2Cx.com/"),  #109 (line in Coconut source)
        ("http://example.com:/", "http://example.com/"),  #110 (line in Coconut source)
        ("%2E:/a", None),  #111 (line in Coconut source)
        ("http://a:007/", "http://a:7/")]  #112 (line in Coconut source)
    assert [  #114 (line in Coconut source)
        str(x.x) if (isinstance)((x := parseURI(text)), Right) else None  #115 (line in Coconut source)
        for text, _ in cases  #116 (line in Coconut source)
        ] == [normal for _, normal in cases]  #117 (line in Coconut source)
    assert QQ.uri("http://a/b;c") != QQ.uri("http://a/b%3Bc")  #118 (line in Coconut source)



def test_parts():  #121 (line in Coconut source)
    assert _texts(QQ.uri("http://a/%C3%A9%c3%a9").uriPath) == ["éé",]  #122 (line in Coconut source)
    assert [_texts(QQ.uri(text).uriPath) for text in (  #123 (line in Coconut source)
        "", "/", "https://example.com", "https://example.com/", "http://a/b/", "a//b/"  #124 (line in Coconut source)
        )] == [[], ["",], [], ["",], ["b", ""], ["a", "", "b", ""]]  #125 (line in Coconut source)
    assert QQ.uri("").uriAuthority == Left(False)  #126 (line in Coconut source)
    assert QQ.uri("/").uriAuthority == Left(True)  #127 (line in Coconut source)
    assert isPathAbsolute(QQ.uri("http://a")) and not isPathAbsolute(QQ.uri("a/b"))  #128 (line in Coconut source)
    assert QQ.uri("?a=b%3Dc&d+e").uriQuery == (  #129 (line in Coconut source)
        QueryParam(mkQueryKey("a"), RText("b=c", "b%3Dc")), QueryFlag(mkQueryKey("d e")))  #130 (line in Coconut source)



@pytest.mark.parametrize("text", [  #134 (line in Coconut source)
    "::", ":a", ".:a", "1a:b", "%41:b", "http://exa%20mple.com/", "http://a%25b/",  #135 (line in Coconut source)
    "http://a%2Fb/", "http://example.com:80a", "http://[0123:4567:89ab]/",  #136 (line in Coconut source)
    "http://[0123::4567:89ab::]/", "http://[1:2:3:4:5:6:7:8:9]/", "http://[:1:2]/",  #137 (line in Coconut source)
    "http://[1:::2]/", "http://[1:2:3:4:5:6:7:1.2.3.4]/", "http://[1.2.3.4::]/",  #138 (line in Coconut source)
    "http://[::256.1.1.1]/", "http://[::01.2.3.4]/", "http://[vv.something]/",  #139 (line in Coconut source)
    "http://caf%C3@example.com/", "http://user:caf%C3@example.com/", "http://caf%C3/",  #140 (line in Coconut source)
    "http://example.com/caf%C3", "http://example.com/?caf%C3",  #141 (line in Coconut source)
    "http://example.com/?q=caf%C3", "http://example.com/#caf%C3", "a b", "a\n", "%4"])  #142 (line in Coconut source)
def test_rejected(text):  #144 (line in Coconut source)
    assert isLeft(parseURI(text)) and isLeft(parseURIBs(text.encode()))  #145 (line in Coconut source)



def test_hosts():  #148 (line in Coconut source)
    hosts = [  #149 (line in Coconut source)
        "127.0.0.1", "[0123:4567:89ab:cdef:0:0:0:0]", "[0123::4567:89ab]",  #150 (line in Coconut source)
        "[::0123:4567:89ab]", "[0123:4567:89ab::]", "[::]", "[::ffff:192.0.2.128]",  #151 (line in Coconut source)
        "[1:2:3:4:5:6:1.2.3.4]", "[va.something]", "[v1.123-456]", "localhost",  #152 (line in Coconut source)
        "юникод.рф", "", ".", "my-host.", "auth_service", "cafe\u0301.fr", ")something"]  #153 (line in Coconut source)
    assert [QQ.host(host).text for host in hosts] == hosts  #155 (line in Coconut source)
    assert QQ.host("LOCALHOST").text == "localhost"  #156 (line in Coconut source)
    assert QQ.host("\u0130stanbul").text == "i\u0307stanbul"  #157 (line in Coconut source)
    assert QQ.host("ΟΔΟΣ").text == "οδοσ"  #158 (line in Coconut source)
    assert unIO(mkHost("[::FFFF:192.0.2.128]")).text == "[::ffff:192.0.2.128]"  #159 (line in Coconut source)
    wrong = ["some@thing", "some/thing", "some thing", "[1:2]", "[vv.something]"]  #160 (line in Coconut source)
    assert [raised(lambda: unIO(mkHost(host))) for host in wrong] == [  #161 (line in Coconut source)
        RTextException(Host(), host) for host in wrong]  #162 (line in Coconut source)



def test_schemes():  #166 (line in Coconut source)
    assert [QQ.scheme(text).text for text in ("http", "HTTPS", "a+-.")] == [  #167 (line in Coconut source)
        "http", "https", "a+-."]  #168 (line in Coconut source)
    assert ((asTypeOf)(mkScheme("1http"), nothing)) == nothing  #170 (line in Coconut source)
    assert str(raised(lambda: QQ.scheme("1http"))) == (  #171 (line in Coconut source)
        'The value "1http" could not be lifted into a Scheme')  #172 (line in Coconut source)
    assert (render)(makeAbsolute(QQ.scheme("s"), QQ.uri("a%3Ab/c:d"))) == "s:a%3Ab/c:d"  #174 (line in Coconut source)
    assert makeAbsolute(QQ.scheme("s"), _uri) == _uri  #175 (line in Coconut source)



def test_spelling():  #178 (line in Coconut source)
    first = emptyURI._replace(uriPath=(mkPathPiece("fir:st"), mkPathPiece("se:cond")))  #179 (line in Coconut source)
    assert render(first) == "fir%3Ast/se:cond"  #180 (line in Coconut source)
    assert rtextSpelling(mkPathPiece("a b;c@d")) == "a%20b%3Bc@d"  #181 (line in Coconut source)
    assert rtextSpelling(mkQueryValue("a b=c")) == "a+b%3Dc"  #182 (line in Coconut source)
    assert rtextSpelling(mkFragment("a b;c")) == "a%20b;c"  #183 (line in Coconut source)
    assert rtextSpelling(mkPathPiece("\ud800")) == "%EF%BF%BD"  #184 (line in Coconut source)
    assert show([*QQ.uri("http://a/b;c").uriPath,]) == '["b;c"]'  #185 (line in Coconut source)
    encoded = QQ.uri("http://a/b%3Bc").uriPath  #186 (line in Coconut source)
    assert show([*encoded,]) == '["b;c" spelled "b%3Bc"]'  #187 (line in Coconut source)
    assert show(Just(encoded[0])) == 'Just ("b;c" spelled "b%3Bc")'  #188 (line in Coconut source)



def test_errors():  #191 (line in Coconut source)
    start = [  #192 (line in Coconut source)
        etok("#"),  #193 (line in Coconut source)
        etok("/"),  #194 (line in Coconut source)
        etoks("//"),  #195 (line in Coconut source)
        etok("?"),  #196 (line in Coconut source)
        elabel("ASCII alpha character")]  #197 (line in Coconut source)
    assert _error("что-то") == err(  #199 (line in Coconut source)
        0, _mconcat(utok("ч"), *start, elabel("path piece"), eeof))  #200 (line in Coconut source)
    in_host = [  #202 (line in Coconut source)
        etok("%"), etok("."), elabel("sub-delimiter"), elabel("unreserved character")]  #203 (line in Coconut source)
    assert _error("https://юникод.рф") == err(8, _mconcat(  #205 (line in Coconut source)
        utok("ю"), *in_host, etok("#"), etok("/"), etok(":"), etok("?"), etok("["),  #206 (line in Coconut source)
        elabel("username"), eeof))  #207 (line in Coconut source)
    assert _error("https://github.com/марк") == err(19, _mconcat(  #209 (line in Coconut source)
        utok("м"), etok("#"), etok("/"), etok("?"), elabel("path piece"), eeof))  #210 (line in Coconut source)
    assert _error("https://foo%f0bar") == err(8, _mconcat(  #212 (line in Coconut source)
        utoks("foo%f0bar"), elabel("host that can be decoded as UTF-8"), *in_host))  #213 (line in Coconut source)
    assert _error("http://a:18446744073709551616/") == err(9, _mconcat(  #215 (line in Coconut source)
        utoks("18446744073709551616"),  #216 (line in Coconut source)
        elabel("digit"),  #217 (line in Coconut source)
        elabel("port number from 0 to 18446744073709551615")))  #218 (line in Coconut source)
    assert "unexpected 'ч'" in str(raised(lambda: QQ.uri("что-то")))  #220 (line in Coconut source)
    problem = raised(lambda: unIO(mkURIBs(b"%")))  #221 (line in Coconut source)
    assert (isinstance)(problem, ParseExceptionBs)  #222 (line in Coconut source)
    assert problem == raised(lambda: unIO(mkURIBs(b"%"))) != raised(lambda: QQ.uri("%"))  #223 (line in Coconut source)



_RESOLVED = [  #226 (line in Coconut source)
    ("g:h", "g:h"),  #227 (line in Coconut source)
    ("g", "http://a/b/c/g"),  #228 (line in Coconut source)
    ("./g", "http://a/b/c/g"),  #229 (line in Coconut source)
    ("g/", "http://a/b/c/g/"),  #230 (line in Coconut source)
    ("/g", "http://a/g"),  #231 (line in Coconut source)
    ("//g", "http://g"),  #232 (line in Coconut source)
    ("?y", "http://a/b/c/d;p?y"),  #233 (line in Coconut source)
    ("g?y", "http://a/b/c/g?y"),  #234 (line in Coconut source)
    ("#s", "http://a/b/c/d;p?q#s"),  #235 (line in Coconut source)
    ("g#s", "http://a/b/c/g#s"),  #236 (line in Coconut source)
    ("g?y#s", "http://a/b/c/g?y#s"),  #237 (line in Coconut source)
    (";x", "http://a/b/c/;x"),  #238 (line in Coconut source)
    ("g;x", "http://a/b/c/g;x"),  #239 (line in Coconut source)
    ("g;x?y#s", "http://a/b/c/g;x?y#s"),  #240 (line in Coconut source)
    ("", "http://a/b/c/d;p?q"),  #241 (line in Coconut source)
    (".", "http://a/b/c/"),  #242 (line in Coconut source)
    ("./", "http://a/b/c/"),  #243 (line in Coconut source)
    ("..", "http://a/b/"),  #244 (line in Coconut source)
    ("../", "http://a/b/"),  #245 (line in Coconut source)
    ("../g", "http://a/b/g"),  #246 (line in Coconut source)
    ("../..", "http://a/"),  #247 (line in Coconut source)
    ("../../", "http://a/"),  #248 (line in Coconut source)
    ("../../g", "http://a/g"),  #249 (line in Coconut source)
    ("../../../g", "http://a/g"),  #250 (line in Coconut source)
    ("../../../../g", "http://a/g"),  #251 (line in Coconut source)
    ("/./g", "http://a/g"),  #252 (line in Coconut source)
    ("/../g", "http://a/g"),  #253 (line in Coconut source)
    ("g.", "http://a/b/c/g."),  #254 (line in Coconut source)
    (".g", "http://a/b/c/.g"),  #255 (line in Coconut source)
    ("g..", "http://a/b/c/g.."),  #256 (line in Coconut source)
    ("..g", "http://a/b/c/..g"),  #257 (line in Coconut source)
    ("./../g", "http://a/b/g"),  #258 (line in Coconut source)
    ("./g/.", "http://a/b/c/g/"),  #259 (line in Coconut source)
    ("g/./h", "http://a/b/c/g/h"),  #260 (line in Coconut source)
    ("g/../h", "http://a/b/c/h"),  #261 (line in Coconut source)
    ("g;x=1/./y", "http://a/b/c/g;x=1/y"),  #262 (line in Coconut source)
    ("g;x=1/../y", "http://a/b/c/y"),  #263 (line in Coconut source)
    ("g?y/./x", "http://a/b/c/g?y/./x"),  #264 (line in Coconut source)
    ("g?y/../x", "http://a/b/c/g?y/../x"),  #265 (line in Coconut source)
    ("g#s/./x", "http://a/b/c/g#s/./x"),  #266 (line in Coconut source)
    ("g#s/../x", "http://a/b/c/g#s/../x")]  #267 (line in Coconut source)


@pytest.mark.parametrize("reference, expected", _RESOLVED)  #271 (line in Coconut source)
def test_relativeTo(reference, expected):  #272 (line in Coconut source)
    """RFC 3986's own examples."""  #273 (line in Coconut source)
    assert relativeTo(QQ.uri(reference), QQ.uri("http://a/b/c/d;p?q")) == Just(  #274 (line in Coconut source)
        QQ.uri(expected))  #275 (line in Coconut source)



def test_relativeTo_others():  #279 (line in Coconut source)
    cases = [  #280 (line in Coconut source)
        ("http://a/b/c/", "..", "http://a/b/"),  #281 (line in Coconut source)
        ("http://a/b/c/", "", "http://a/b/c/"),  #282 (line in Coconut source)
        ("http://a/b/c/d;p?q", "?", "http://a/b/c/d;p?"),  #283 (line in Coconut source)
        ("http://a/b/c/d;p?q", "/", "http://a/"),  #284 (line in Coconut source)
        ("http://a/b/c/d;p?q", "ftp:g", "ftp:g"),  #285 (line in Coconut source)
        ("http://a/b/c/d;p?q", "a%3Ab/c:d", "http://a/b/c/a%3Ab/c:d"),  #286 (line in Coconut source)
        ("http://a/b/c/d;p?q", "./a:b", "http://a/b/c/a:b"),  #287 (line in Coconut source)
        ("http://a", "g", "http://a/g"),  #288 (line in Coconut source)
        ("http://a", "?y", "http://a?y"),  #289 (line in Coconut source)
        ("http://a", "a%3Ab", "http://a/a%3Ab"),  #290 (line in Coconut source)
        ("file:/a/b", "g", "file:/a/g"),  #291 (line in Coconut source)
        ("file:/a/b", "/g", "file:/g"),  #292 (line in Coconut source)
        ("urn:example:a", "g", "urn:g"),  #293 (line in Coconut source)
        ("urn:example:a", "#s", "urn:example:a#s"),  #294 (line in Coconut source)
        ("urn:a/b", "g", "urn:a/g"),  #295 (line in Coconut source)
        ("urn:a/b", ".", "urn:a/"),  #296 (line in Coconut source)
        ("urn:a/b", "..", "urn:/"),  #297 (line in Coconut source)
        ("urn:a/b", "../g", "urn:/g"),  #298 (line in Coconut source)
        ("urn:a/b", "../..", "urn:/"),  #299 (line in Coconut source)
        ("http://a/b/./c/../d?q", "#s", "http://a/b/./c/../d?q#s")]  #300 (line in Coconut source)
    assert [  #302 (line in Coconut source)
        relativeTo(QQ.uri(reference), QQ.uri(base)) for base, reference, _ in cases  #303 (line in Coconut source)
        ] == [Just(QQ.uri(expected)) for _, _, expected in cases]  #304 (line in Coconut source)
    assert relativeTo(_uri, QQ.uri("a/b")) == nothing  #305 (line in Coconut source)



def test_paths_like_authorities():  #308 (line in Coconut source)
    """What starts with an empty piece, and isn't an authority."""  #309 (line in Coconut source)
    path = [mkPathPiece(""), mkPathPiece("evil.com")]  #310 (line in Coconut source)
    uris = [emptyURI._replace(uriAuthority=Left(x), uriPath=path) for x in (True, False)]  #311 (line in Coconut source)
    assert [*map(render, uris),] == ["/.//evil.com", ".//evil.com"]  #312 (line in Coconut source)
    assert relativeTo(QQ.uri(".//g"), QQ.uri("urn:a")) == Just(  #313 (line in Coconut source)
        URI(Just(QQ.scheme("urn")), Left(True), [mkPathPiece("g"),]))  #314 (line in Coconut source)



def test_appendPath():  #318 (line in Coconut source)
    cases = [  #319 (line in Coconut source)
        ("http://a/pub", ["some", "dir"], "http://a/pub/some/dir"),  #320 (line in Coconut source)
        ("http://a/pub/", ["some", "dir"], "http://a/pub/some/dir"),  #321 (line in Coconut source)
        ("http://a", ["b",], "http://a/b"),  #322 (line in Coconut source)
        ("http://a/", ["b",], "http://a/b"),  #323 (line in Coconut source)
        ("http://a/b//", ["c",], "http://a/b//c"),  #324 (line in Coconut source)
        ("http://a/pub?q=1#f", ["b", ""], "http://a/pub/b/?q=1#f"),  #325 (line in Coconut source)
        ("http://a/pub/", [], "http://a/pub/"),  #326 (line in Coconut source)
        ("/", ["a",], "/a"),  #327 (line in Coconut source)
        ("", ["a:b",], "a%3Ab")]  #328 (line in Coconut source)
    assert [  #330 (line in Coconut source)
        render(appendPath([mkPathPiece(x) for x in pieces], QQ.uri(text)))  #331 (line in Coconut source)
        for text, pieces, _ in cases  #332 (line in Coconut source)
        ] == [expected for _, _, expected in cases]  #333 (line in Coconut source)



def test_lenses():  #336 (line in Coconut source)
    uri = QQ.uri("http://ann:pw@a:80/x?page=2&all&page=3")  #337 (line in Coconut source)
    page, all = QQ.queryKey("page"), QQ.queryKey("all")  #338 (line in Coconut source)
    pages = _coconut_forward_compose(L.queryParam(page), L.uriQuery)  #339 (line in Coconut source)
    assert toListOf(_coconut_forward_compose(L.unRText, pages), uri) == ["2", "3"]  #340 (line in Coconut source)
    assert view(_coconut_forward_compose(L.queryFlag(all), L.uriQuery), uri)  #341 (line in Coconut source)
    assert not view(_coconut_forward_compose(L.queryFlag(page), L.uriQuery), uri)  #342 (line in Coconut source)
    assert render(over(pages, const(mkQueryValue("a b")), uri)) == (  #343 (line in Coconut source)
        "http://ann:pw@a:80/x?page=a+b&all&page=a+b")  #344 (line in Coconut source)
    assert view(L.isPathAbsolute, uri)  #346 (line in Coconut source)
    other = over(L.uriPath, lambda path: [*path, mkPathPiece("y")], uri)  #347 (line in Coconut source)
    assert _texts(other.uriPath) == ["x", "y"]  #348 (line in Coconut source)



def test_arbitrary():  #351 (line in Coconut source)
    def same(uri: URI) -> bool:  #352 (line in Coconut source)
        return (parseURI(render(uri)) == Right(uri)  #353 (line in Coconut source)
            and parseURIBs(renderBs(uri)) == Right(uri)  #354 (line in Coconut source)
            and hash(QQ.uri(render(uri))) == hash(uri))  #355 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(same, None, lambda: {"URI": lambda: URI, "bool": lambda: bool})  #352 (line in Coconut source)


    assertProperty(same)  #358 (line in Coconut source)
    assertProperty(forAll(arbitrary(str), lambda text: (  #359 (line in Coconut source)
        unquote(rtextSpelling(mkPathPiece(text))) == unRText(mkPathPiece(text)))))  #360 (line in Coconut source)
    assertProperty(forAll(arbitrary(RText[Host]), lambda host: QQ.host(host.text) == host))  #362 (line in Coconut source)



_PIECES = [  #365 (line in Coconut source)
    "http:", "a+b.c-d:", "//", "/", "?", "#", "&", "=", "@", ":", ".", "..", "-",  #366 (line in Coconut source)
    "_", "~", "+", "!", "'", "[", "]", "::", "v1.", "0", "1", "255", "256",  #367 (line in Coconut source)
    "1.2.3.4", "99999999999999999999", "a", "Z", "%41", "%7E", "%2e", "%3A", "%3B",  #368 (line in Coconut source)
    "%2F", "%3F", "%23", "%40", "%20", "%2B", "%3D", "%26", "%25", "%c3%a9",  #369 (line in Coconut source)
    "%C3%A9", "%E2%9D%A4", "%c3", "%", "%g0", " ", "й"]  #370 (line in Coconut source)

_some: Gen[str] = scale(lambda n: n // 4, (fmap)("".join, listOf(elements(_PIECES))))  #373 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #373 (line in Coconut source)

_like_a_uri: Gen[str] = oneof([  #375 (line in Coconut source)
    _some.__fmap__(_coconut_partial((_coconut.operator.add), scheme)) for scheme in ("", "http:", "http://", "//")])  #376 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #375 (line in Coconut source)


def test_parsers_agree():  #380 (line in Coconut source)
    """The regular expression, and the grammars of text and bytes."""  #381 (line in Coconut source)

    def agree(text: str) -> bool:  #383 (line in Coconut source)
        known = parseURI(text)  #384 (line in Coconut source)
        slowly = runParser((_coconut_op_U3c_U2a)(parser, eof), "", text)  #385 (line in Coconut source)
        from_bytes = parseURIBs(text.encode())  #386 (line in Coconut source)
        return (  #387 (line in Coconut source)
            (isinstance)(known, Left) and (isinstance)(slowly, Left) and  #388 (line in Coconut source)
            (isinstance)(from_bytes, Left)  #389 (line in Coconut source)
            and (not text.isascii() or str(known.x) == str(from_bytes.x))  #390 (line in Coconut source)
            or known == slowly == from_bytes == runParser((_coconut_op_U3c_U2a)(  #391 (line in Coconut source)
                parserBs, eof), "", text.encode()))  #392 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(agree, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #383 (line in Coconut source)


    assertProperty(  #396 (line in Coconut source)
        forAll(_like_a_uri, agree), stdArgs._replace(maxSuccess=300, chatty=False))  #397 (line in Coconut source)
