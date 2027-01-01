#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x262b5a66

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_req.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.HTTP.Req: the req package's own ones for the requests that it makes, and others with Warp as the server."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
import pytest  #4 (line in Coconut source)

from prelude import IO  #6 (line in Coconut source)
from prelude import Just  #6 (line in Coconut source)
from prelude import bind  #6 (line in Coconut source)
from prelude import either  #6 (line in Coconut source)
from prelude import mconcat  #6 (line in Coconut source)
from prelude import nothing  #6 (line in Coconut source)
from prelude import pure  #6 (line in Coconut source)
from prelude import unIO  #6 (line in Coconut source)
from prelude.base.do_notation import do  #16 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #17 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #18 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #19 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #20 (line in Coconut source)
from prelude.Control.Monad.Trans.State import StateT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.State import evalStateT  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.State import get  #21 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import runExceptT  #22 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import throwE  #22 (line in Coconut source)
from prelude.Control.Retry import constantDelay  #23 (line in Coconut source)
from prelude.Control.Retry import limitRetries  #23 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #24 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #25 (line in Coconut source)
from prelude.Data.IORef import newIORef  #25 (line in Coconut source)
from prelude.Data.IORef import readIORef  #25 (line in Coconut source)
from prelude.Data.List import lookup  #26 (line in Coconut source)
from prelude.Data.Maybe import Maybe  #27 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import CookieJar  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyLBS  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import ResponseTimeoutException  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import brConsume  #28 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partBS  #36 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.HTTP.Req")  # NOQA (all of it is tested)  #37 (line in Coconut source)
from prelude.Network.HTTP.Req import *  # NOQA (all of it is tested)  #37 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #37 (line in Coconut source)
from prelude.Network.HTTP.Types import HttpVersion  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import encodePathSegments  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import status503  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import status504  #38 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #46 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #47 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #47 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplication  #48 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #49 (line in Coconut source)
from prelude.Test.QuickCheck import property as prop  #49 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckResult  #49 (line in Coconut source)
from prelude.Web.FormUrlEncoded import urlEncodeAsFormStable  #50 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #51 (line in Coconut source)
from prelude.tests.helpers import raised  #52 (line in Coconut source)


class Thing(_coconut.NamedTuple("Thing", [("flag", 'bool'), ("text", 'str')])):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ('flag', 'text')  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        flag: bool  #55 (line in Coconut source)
        text: str  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (flag, text,) = _coconut.data_field_getters(2)  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('flag', 'text'))  #55 (line in Coconut source)

base = https("httpbin.org")  #57 (line in Coconut source)


@_coconut_tco  #60 (line in Coconut source)
def made(  #60 (line in Coconut source)
    verb: HttpMethod=GET,  #61 (line in Coconut source)
    url: Url=base,  #62 (line in Coconut source)
    body: HttpBody=NoReqBody(),  #63 (line in Coconut source)
    options: Option=Option()  #64 (line in Coconut source)
    ) -> T.Any:  #65 (line in Coconut source)
    """The request, without sending it."""  #66 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runReq(defaultHttpConfig, req_(verb, url, body, options, lambda r, _: pure(r))))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(made)  #60 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def header_of(name: str, request: Request) -> T.Any:  #70 (line in Coconut source)
    return _coconut_tail_call_of(lookup)(  #70 (line in Coconut source)
        mk(name.encode()), request.requestHeaders)  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header_of)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def holds(p: T.Any) -> bool:  #75 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(quickCheckResult(prop(p))))  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(holds)  #75 (line in Coconut source)


@pytest.mark.parametrize("verb", [  #78 (line in Coconut source)
    GET, POST, HEAD, PUT, DELETE, TRACE, CONNECT, OPTIONS, PATCH])  #79 (line in Coconut source)
def test_methods(verb):  #81 (line in Coconut source)
    assert made(verb).method == verb.httpMethodName  #82 (line in Coconut source)



def test_hosts():  #85 (line in Coconut source)
    r = made(url=http("a b.org"))  #86 (line in Coconut source)
    s = made(url=https("example.org"))  #87 (line in Coconut source)
    assert (r.secure, r.port, r.host) == (False, 80, b"a%20b.org")  #88 (line in Coconut source)
    assert (s.secure, s.port, s.host) == (True, 443, b"example.org")  #89 (line in Coconut source)



def test_paths():  #92 (line in Coconut source)
    def _coconut_lambda_0(pieces: T.List[str]):  #93 (line in Coconut source)
        return (made(url=reduce((_coconut.operator.truediv), pieces, base)).path  #94 (line in Coconut source)
            == toLazyByteString(encodePathSegments(pieces)))  #95 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"T": lambda: T, "str": lambda: str})  #93 (line in Coconut source)



    assert holds(_coconut_lambda_0)  #93 (line in Coconut source)
    def _coconut_lambda_1(pieces: T.List[str]):  #97 (line in Coconut source)
        return (renderUrl(reduce((_coconut.operator.truediv), pieces, base))  #98 (line in Coconut source)
            == "https://httpbin.org" + made(url=reduce((_coconut.operator.truediv), pieces, base)).path.decode())  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None, lambda: {"T": lambda: T, "str": lambda: str})  #97 (line in Coconut source)



    assert holds(_coconut_lambda_1)  #97 (line in Coconut source)
    assert made(url=base / "n" / 5 / True).path == b"/n/5/true"  #101 (line in Coconut source)
    assert (  #102 (line in Coconut source)
        made(url=rawPiece(https("example.com") / "v1", "hash(value='foo')")).path  #103 (line in Coconut source)
        == b"/v1/hash(value='foo')")  #104 (line in Coconut source)
    assert renderUrl(rawPiece(base / "foo" / "bar/baz" / "a b", "c(d)")) == (  #106 (line in Coconut source)
        "https://httpbin.org/foo/bar%2Fbaz/a%20b/c(d)")  #107 (line in Coconut source)



@pytest.mark.parametrize("uri, path", [  #111 (line in Coconut source)
    ("https://example.org", b""),  #112 (line in Coconut source)
    ("https://example.org/", b"/"),  #113 (line in Coconut source)
    ("https://example.org/a//b/", b"/a//b/"),  #114 (line in Coconut source)
    ("https://example.org/b;c/%3B/a%20b", b"/b;c/%3B/a%20b")])  #115 (line in Coconut source)
def test_uri_paths(uri, path):  #117 (line in Coconut source)
    url, options = fromJust(useHttpsURI(uri))  #118 (line in Coconut source)
    assert made(url=url, options=options).path == path  #119 (line in Coconut source)



def test_uris():  #122 (line in Coconut source)
    assert useHttpURI("https://a.org") == nothing  #123 (line in Coconut source)
    assert useHttpsURI("http://a.org") == nothing  #124 (line in Coconut source)
    assert useURI("ftp://a.org") == nothing  #125 (line in Coconut source)
    assert (isinstance)(raised(lambda: urlQ("not a url")), ValueError)  #126 (line in Coconut source)
    url, options = urlQ("http://me%40x:pass:word@a.org:8080/b?c=d+e&flag&g=%26=#frag")  #127 (line in Coconut source)
    r = made(url=url, options=options)  #128 (line in Coconut source)
    assert renderUrl(url) == str(url) == "http://a.org/b"  #129 (line in Coconut source)
    assert (r.host, r.port, r.path, r.queryString) == (  #130 (line in Coconut source)
        b"a.org", 8080, b"/b", b"?c=d%20e&flag&g=%26%3D")  #131 (line in Coconut source)
    assert header_of("Authorization", r) == header_of(  #133 (line in Coconut source)
        "Authorization", made(options=basicAuth("me@x", "pass:word")))  #134 (line in Coconut source)



def test_bodies():  #138 (line in Coconut source)
    assert made(POST).requestBody.contents == b""  #139 (line in Coconut source)
    assert made(POST, body=ReqBodyJson(Thing(True, "é"))).requestBody.contents == (  #140 (line in Coconut source)
        '{"flag":true,"text":"é"}'.encode())  #141 (line in Coconut source)
    assert made(POST, body=ReqBodyBs(b"abc")).requestBody.contents == b"abc"  #143 (line in Coconut source)
    assert made(POST, body=ReqBodyLbs(b"abc")).requestBody.contents == b"abc"  #144 (line in Coconut source)
    params = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(param("a", 1), queryFlag("b")), param("c", "d e"))  #145 (line in Coconut source)
    assert made(POST, body=ReqBodyUrlEnc(params)).requestBody == RequestBodyLBS(  #146 (line in Coconut source)
        b"a=1&b&c=d%20e")  #147 (line in Coconut source)
    assert (  #149 (line in Coconut source)
        made(POST, body=ReqBodyUrlEnc({"a": [1, 2]})).requestBody.contents == b"a=1&a=2")  #150 (line in Coconut source)



def test_params():  #154 (line in Coconut source)
    def _coconut_lambda_2(params: T.List[(_coconut.typing.Tuple[str, Maybe[str]])]):  #155 (line in Coconut source)
        return (queryParamToList(mconcat([Option(), *(queryParam(*p) for p in params)]))  #156 (line in Coconut source)
            == params)  #157 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"T": lambda: T, "_coconut": lambda: _coconut, "str": lambda: str, "Maybe": lambda: Maybe})  #155 (line in Coconut source)



    assert holds(_coconut_lambda_2)  #155 (line in Coconut source)
    assert made(options=(_coconut_op_U3c_U3e)(param("a", True), param("a", 2))).queryString == b"?a=true&a=2"  #159 (line in Coconut source)
    assert made(POST, body=ReqBodyUrlEnc(Thing(True, "x y"))).requestBody.contents == (  #160 (line in Coconut source)
        urlEncodeAsFormStable(Thing(True, "x y")).replace(b"+", b"%20"))  #161 (line in Coconut source)



def test_headers():  #165 (line in Coconut source)
    assert (  #166 (line in Coconut source)
        header_of("X-A", made(options=(_coconut_op_U3c_U3e)(header("x-a", "1"), header("X-A", b"2"))))  #167 (line in Coconut source)
        == Just(b"1"))  #168 (line in Coconut source)
    assert header_of("Content-Type", made(  #170 (line in Coconut source)
        POST, body=ReqBodyUrlEnc({}), options=header("Content-Type", "x")  #171 (line in Coconut source)
        )) == Just(b"x")  #172 (line in Coconut source)
    assert header_of("Content-Type", made(POST, body=ReqBodyJson(1))) == Just(  #173 (line in Coconut source)
        b"application/json; charset=utf-8")  #174 (line in Coconut source)
    secret = made(options=headerRedacted("X-Key", "hidden"))  #176 (line in Coconut source)
    assert header_of("X-Key", secret) == Just(b"hidden") and "hidden" not in repr(secret)  #177 (line in Coconut source)



def test_auth():  #180 (line in Coconut source)
    basic = Just(b"Basic dXNlcjpwYXNz")  #181 (line in Coconut source)
    manual = header("Authorization", "x")  #182 (line in Coconut source)
    for_user = basicAuth("user", "pass")  #183 (line in Coconut source)
    assert [  #184 (line in Coconut source)
        header_of("Authorization", made(options=options))  #185 (line in Coconut source)
        for options in (  #186 (line in Coconut source)
            for_user, (_coconut_op_U3c_U3e)(  #187 (line in Coconut source)
            for_user, manual), (_coconut_op_U3c_U3e)(  #188 (line in Coconut source)
            manual, for_user), (_coconut_op_U3c_U3e)(  #189 (line in Coconut source)
            for_user, oAuth2Token("t")))  #190 (line in Coconut source)
        ] == [basic,] * 4  #192 (line in Coconut source)
    assert header_of("Authorization", made(options=(_coconut_op_U3c_U3e)(manual, oAuth2Bearer("t")))) == Just(  #193 (line in Coconut source)
        b"Bearer t")  #194 (line in Coconut source)
    assert header_of("Authorization", made(options=oAuth2Token(b"t"))) == Just(  #196 (line in Coconut source)
        b"token t")  #197 (line in Coconut source)
    assert (  #199 (line in Coconut source)
        header_of("Proxy-Authorization", made(options=basicProxyAuth("user", "pass")))  #200 (line in Coconut source)
        == basic)  #201 (line in Coconut source)
    signed = fromJust(  #203 (line in Coconut source)
        header_of("Authorization", made(options=oAuth1("a", "b", "c", "d"))))  #204 (line in Coconut source)
    assert signed.startswith(b"OAuth ") and b'oauth_consumer_key="a"' in signed  #206 (line in Coconut source)



def test_other_options():  #209 (line in Coconut source)
    r = made(options=mconcat([  #210 (line in Coconut source)
        port(8080),  #211 (line in Coconut source)
        decompress(_coconut_complex_partial(_coconut.operator.ne, {1: b"text/plain"}, 2, ())),  #212 (line in Coconut source)
        httpVersion(1, 0),  #213 (line in Coconut source)
        cookieJar(CookieJar([])),  #214 (line in Coconut source)
        port(1)]))  #215 (line in Coconut source)
    assert (r.port, r.decompress(b"text/plain"), r.requestVersion) == (  #217 (line in Coconut source)
        8080, False, HttpVersion(1, 0))  #218 (line in Coconut source)
    assert r.cookieJar == Just(CookieJar([]))  #220 (line in Coconut source)
    config = defaultHttpConfig._replace(  #221 (line in Coconut source)
        httpConfigProxy=Just(Proxy(b"p", 1)), httpConfigRedirectCount=3)  #222 (line in Coconut source)
    changed = unIO(  #224 (line in Coconut source)
        runReq(config, req_(GET, base, NoReqBody(), Option(), lambda x, _: pure(x))))  #225 (line in Coconut source)
    assert (changed.proxy, changed.redirectCount) == (Just(Proxy(b"p", 1)), 3)  #227 (line in Coconut source)



def test_what_types_check():  #230 (line in Coconut source)
    assert (isinstance)(raised(lambda: made(GET, body=ReqBodyJson(1))), TypeError)  #231 (line in Coconut source)
    assert (  #232 (line in Coconut source)
        (isinstance)(  #234 (line in Coconut source)
        raised(lambda: made(url=http("a"), options=basicAuth("a", "b"))),  #233 (line in Coconut source)
        ValueError))  #234 (line in Coconut source)
    assert made(url=http("a"), options=basicAuthUnsafe("a", "b")).secure is False  #236 (line in Coconut source)


# With a server:



@_coconut_tco  #242 (line in Coconut source)
def app(tries: T.Any, request: T.Any, respond: T.Any) -> T.Any:  #242 (line in Coconut source)
    _coconut_case_match_to_0 = request.rawPathInfo  #243 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #244 (line in Coconut source)
    if TYPE_CHECKING:  #244 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #244 (line in Coconut source)
    if _coconut_case_match_to_0 == b"/thing":  #244 (line in Coconut source)
        _coconut_case_match_check_0 = True  #244 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #244 (line in Coconut source)
        return _coconut_tail_call_of(respond)(  #244 (line in Coconut source)
            responseLBS(  #245 (line in Coconut source)
                status200,  #246 (line in Coconut source)
                [("X-A", b"b"), ("Set-Cookie", b"k=v")],  #247 (line in Coconut source)
                b'{"flag":true,"text":"t"}'))  #248 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #251 (line in Coconut source)
        if TYPE_CHECKING:  #251 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #251 (line in Coconut source)
        if _coconut_case_match_to_0 == b"/accept":  #251 (line in Coconut source)
            _coconut_case_match_check_0 = True  #251 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #251 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #251 (line in Coconut source)
                responseLBS(  #252 (line in Coconut source)
                    status200, [], fromJust(lookup(mk(b"Accept"), request.requestHeaders))))  #253 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #256 (line in Coconut source)
        if TYPE_CHECKING:  #256 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #256 (line in Coconut source)
        if _coconut_case_match_to_0 == b"/big":  #256 (line in Coconut source)
            _coconut_case_match_check_0 = True  #256 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #256 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"abcde" * 1000))  #256 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #257 (line in Coconut source)
        if TYPE_CHECKING:  #257 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #257 (line in Coconut source)
        if _coconut_case_match_to_0 == b"/missing":  #257 (line in Coconut source)
            _coconut_case_match_check_0 = True  #257 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #257 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"nothing here"))  #257 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #258 (line in Coconut source)
        if TYPE_CHECKING:  #258 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #258 (line in Coconut source)
        if _coconut_case_match_to_0 == b"/slow":  #258 (line in Coconut source)
            _coconut_case_match_check_0 = True  #258 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #258 (line in Coconut source)
            return _coconut_tail_call_of((bind))(threadDelay(2000000),  #258 (line in Coconut source)
                (lambda _: respond(responseLBS(status200, [], b""))))  #259 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #261 (line in Coconut source)
        if TYPE_CHECKING:  #261 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #261 (line in Coconut source)
        if _coconut_case_match_to_0 == b"/third":  #261 (line in Coconut source)
            _coconut_case_match_check_0 = True  #261 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #261 (line in Coconut source)
            return _coconut_tail_call_of((bind))(atomicModifyIORef(tries, lambda n: (n + 1, n)), (lambda n: respond(  #261 (line in Coconut source)
                responseLBS(status504 if n < 2 else status200, [], str(n).encode()))))  #262 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #264 (line in Coconut source)
        if TYPE_CHECKING:  #264 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #264 (line in Coconut source)
        if _coconut_case_match_to_0 == b"/echo":  #264 (line in Coconut source)
            _coconut_case_match_check_0 = True  #264 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #264 (line in Coconut source)
            return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(request),  #264 (line in Coconut source)
                (lambda body: respond(responseLBS(status200, [], body))))  #265 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status503, [], b""))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #242 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def served(func: _coconut.typing.Callable[[(_coconut.typing.Tuple[Url, Option])], T.Any]) -> T.Any:  #270 (line in Coconut source)
    """The result of func's action, given the server's URL and port."""  #271 (line in Coconut source)
    return _coconut_tail_call_of(unIO)((bind)(newIORef(0), (lambda tries: withApplication(  #272 (line in Coconut source)
        IO.__pure__(_coconut_partial(app, tries)), lambda n: func((http("localhost"), port(n)))))))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(served)  #270 (line in Coconut source)


quick = defaultHttpConfig._replace(  #277 (line in Coconut source)
    httpConfigRetryPolicy=(_coconut_op_U3c_U3e)(constantDelay(1000), limitRetries(3)))  #278 (line in Coconut source)


def test_responses():  #282 (line in Coconut source)
    @do  #283 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Req": lambda: not TYPE_CHECKING and Req, "T": lambda: not TYPE_CHECKING and T})  #284 (line in Coconut source)
    async def go(at) -> Req[T.Any]:  #284 (line in Coconut source)
        url, options = at  #285 (line in Coconut source)
        thing = await req(GET, url / "thing", NoReqBody(), jsonResponse(Thing), options)  #286 (line in Coconut source)
        raw = await req(GET, url / "thing", NoReqBody(), bsResponse, options)  #287 (line in Coconut source)
        none = await req(GET, url / "thing", NoReqBody(), ignoreResponse, options)  #288 (line in Coconut source)
        accepted = await req(GET, url / "accept", NoReqBody(), HttpResponse(  #289 (line in Coconut source)
            bsResponse.getHttpResponse, Just(b"text/plain"))  #290 (line in Coconut source)
            , options)  #291 (line in Coconut source)
        echo = await req(  #292 (line in Coconut source)
            POST, url / "echo", ReqBodyUrlEnc({"a": ["b",]}), lbsResponse, options)  #293 (line in Coconut source)
        parts = await reqBodyMultipart([partBS("name", b"contents"),])  #295 (line in Coconut source)
        form = await req(POST, url / "echo", parts, lbsResponse, options)  #296 (line in Coconut source)
        return pure((thing, raw, none, accepted, echo, form))  #297 (line in Coconut source)


    thing, raw, none, accepted, echo, form = served(_coconut_base_compose(go, (_coconut_partial(runReq, defaultHttpConfig), 0, False)))  #299 (line in Coconut source)
    assert responseBody(thing) == Thing(True, "t")  #300 (line in Coconut source)
    assert (responseStatusCode(thing), responseStatusMessage(thing)) == (200, b"OK")  #301 (line in Coconut source)
    assert (responseHeader(thing, "x-a"), responseHeader(thing, "x-b")) == (  #302 (line in Coconut source)
        Just(b"b"), nothing)  #303 (line in Coconut source)
    assert [cookie.cookie_name for cookie in responseCookieJar(thing).expose] == [b"k",]  #305 (line in Coconut source)
    assert responseBody(raw) == b'{"flag":true,"text":"t"}'  #306 (line in Coconut source)
    assert responseBody(none) == ()  #307 (line in Coconut source)
    assert responseBody(accepted) == b"text/plain"  #308 (line in Coconut source)
    assert responseBody(echo) == b"a=b"  #309 (line in Coconut source)
    assert b'name="name"\r\n\r\ncontents\r\n' in responseBody(form)  #310 (line in Coconut source)



@_coconut_tco  #313 (line in Coconut source)
def failure(  #313 (line in Coconut source)
    path: str,  #314 (line in Coconut source)
    response: T.Any=bsResponse,  #315 (line in Coconut source)
    config: HttpConfig=quick,  #316 (line in Coconut source)
    more: Option=Option()  #317 (line in Coconut source)
    ) -> T.Any:  #318 (line in Coconut source)
    def _coconut_lambda_builder_0():  #319 (line in Coconut source)
        if TYPE_CHECKING:  #319 (line in Coconut source)
            _coconut_lambda_3 = (lambda _coconut_lambda_arg_0: ([(runReq(  #319 (line in Coconut source)
                config, req(GET, url / path, NoReqBody(), response, (_coconut_op_U3c_U3e)(options, more)))) for  #320 (line in Coconut source)
                [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #319 (line in Coconut source)
        else:  #319 (line in Coconut source)
            @_coconut_tco  #319 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #319 (line in Coconut source)
            def _coconut_lambda_3(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #319 (line in Coconut source)
                if TYPE_CHECKING:  #319 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut.unmatched  #319 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut.unmatched  #319 (line in Coconut source)
                    url = _coconut.unmatched  #319 (line in Coconut source)
                    options = _coconut.unmatched  #319 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #319 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #319 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #319 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #319 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #319 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_temp_0[0]  #319 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_0[1]  #319 (line in Coconut source)
                if _coconut_match_kwargs:  #319 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #319 (line in Coconut source)
                url = _coconut_match_set_name_url  #319 (line in Coconut source)
                options = _coconut_match_set_name_options  #319 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #319 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((url, options))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #319 (line in Coconut source)
                return _coconut_tail_call_of(runReq)(  #319 (line in Coconut source)
                    config, req(GET, url / path, NoReqBody(), response, (_coconut_op_U3c_U3e)(options, more)))  #320 (line in Coconut source)

        return _coconut_lambda_3  #319 (line in Coconut source)
    return _coconut_tail_call_of(raised)(lambda: served(((lambda _coconut_lambda_arg_0: ([(runReq(  #319 (line in Coconut source)
        config, req(GET, url / path, NoReqBody(), response, (_coconut_op_U3c_U3e)(options, more)))) for  #320 (line in Coconut source)
        [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_builder_0())))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #313 (line in Coconut source)


def content(exc: T.Any) -> T.Any:  #324 (line in Coconut source)
    return exc.exception.content  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(content)  #324 (line in Coconut source)


def test_failures():  #327 (line in Coconut source)
    missing = failure("missing")  #328 (line in Coconut source)
    assert (isinstance)(missing, VanillaHttpException)  #329 (line in Coconut source)
    assert content(missing).body == b"nothing here"  #330 (line in Coconut source)
    assert responseStatusCode(fromJust(isStatusCodeException(missing))) == 404  #331 (line in Coconut source)
    bad = failure("missing", config=quick._replace(httpConfigBodyPreviewLength=3))  #332 (line in Coconut source)
    assert content(bad).body == b"not"  #333 (line in Coconut source)
    not_json = failure("accept", jsonResponse(int))  #334 (line in Coconut source)
    assert (  #335 (line in Coconut source)
        (isinstance)(not_json, JsonHttpException)  #336 (line in Coconut source)
        and isStatusCodeException(not_json) == nothing)  #337 (line in Coconut source)
    assert failure("big", config=quick._replace(httpConfigMaxResponseBodySize=Just(4999))) == (  #339 (line in Coconut source)
        ResponseBodyTooLargeException(4999))  #340 (line in Coconut source)
    assert (  #342 (line in Coconut source)
        failure("big", config=quick._replace(httpConfigMaxResponseBodySize=Just(5000)))  #343 (line in Coconut source)
        is None)  #344 (line in Coconut source)
    late = failure(  #346 (line in Coconut source)
        "slow",  #347 (line in Coconut source)
        config=quick._replace(httpConfigRetryPolicy=limitRetries(0)),  #348 (line in Coconut source)
        more=responseTimeout(50000))  #349 (line in Coconut source)
    assert (isinstance)(content(late), ResponseTimeoutException)  #351 (line in Coconut source)



def test_big_body():  #354 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    def _coconut_lambda_4(n: int):  #355 (line in Coconut source)
        if TYPE_CHECKING:  #355 (line in Coconut source)
            _coconut_lambda_5 = (lambda _coconut_lambda_arg_0: ([(runReq(  #355 (line in Coconut source)
                quick._replace(httpConfigBodyPreviewLength=n),  #356 (line in Coconut source)
                req(GET, url / "big", NoReqBody(), bsResponse, options))) for  #357 (line in Coconut source)
                [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #355 (line in Coconut source)
        else:  #355 (line in Coconut source)
            @_coconut_tco  #355 (line in Coconut source)
            @_coconut_match_params('1 _coconut_match_arg_0')  #355 (line in Coconut source)
            def _coconut_lambda_5(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)
                if TYPE_CHECKING:  #355 (line in Coconut source)
                    _coconut_match_set_name_url = _coconut.unmatched  #355 (line in Coconut source)
                    _coconut_match_set_name_options = _coconut.unmatched  #355 (line in Coconut source)
                    url = _coconut.unmatched  #355 (line in Coconut source)
                    options = _coconut.unmatched  #355 (line in Coconut source)
                _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

                _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
                if not (_coconut_match_args_len == 1):  #355 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #355 (line in Coconut source)
                if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #355 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_temp_1[0]  #355 (line in Coconut source)
                _coconut_match_set_name_options = _coconut_match_temp_1[1]  #355 (line in Coconut source)
                if _coconut_match_kwargs:  #355 (line in Coconut source)
                    raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)
                url = _coconut_match_set_name_url  #355 (line in Coconut source)
                options = _coconut_match_set_name_options  #355 (line in Coconut source)
                if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #355 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((url, options))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #355 (line in Coconut source)
                return _coconut_tail_call_of(runReq)(  #355 (line in Coconut source)
                    quick._replace(httpConfigBodyPreviewLength=n),  #356 (line in Coconut source)
                    req(GET, url / "big", NoReqBody(), bsResponse, options))  #357 (line in Coconut source)

        return _coconut_tail_call_of(responseBody)(served(((lambda _coconut_lambda_arg_0: ([(runReq(  #355 (line in Coconut source)
            quick._replace(httpConfigBodyPreviewLength=n),  #356 (line in Coconut source)
            req(GET, url / "big", NoReqBody(), bsResponse, options))) for  #357 (line in Coconut source)
            [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_5)))  #355 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_4, None, lambda: {"int": lambda: int})  #355 (line in Coconut source)



    for_size = _coconut_lambda_4  #355 (line in Coconut source)
    assert (  #359 (line in Coconut source)
        [for_size(n) == b"abcde" * 1000 for n in (0, 1, 1024, 5000, 9999)] == [True,] * 5)  #360 (line in Coconut source)



def test_retries():  #364 (line in Coconut source)
    seen = unIO(newIORef([]))  #365 (line in Coconut source)
    noting = quick._replace(httpConfigOnResponse=lambda request, r, preview: atomicModifyIORef(  #366 (line in Coconut source)
        seen, lambda xs: ([*xs, (request.path, responseStatusCode(r), preview)], ())))  #367 (line in Coconut source)
    if TYPE_CHECKING:  #369 (line in Coconut source)
        _coconut_lambda_6 = (lambda _coconut_lambda_arg_0: ([(runReq(  #369 (line in Coconut source)
            noting, req(GET, url / "third", NoReqBody(), bsResponse, options))) for  #370 (line in Coconut source)
            [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #369 (line in Coconut source)
    else:  #369 (line in Coconut source)
        @_coconut_tco  #369 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #369 (line in Coconut source)
        def _coconut_lambda_6(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #369 (line in Coconut source)
            if TYPE_CHECKING:  #369 (line in Coconut source)
                _coconut_match_set_name_url = _coconut.unmatched  #369 (line in Coconut source)
                _coconut_match_set_name_options = _coconut.unmatched  #369 (line in Coconut source)
                url = _coconut.unmatched  #369 (line in Coconut source)
                options = _coconut.unmatched  #369 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #369 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #369 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #369 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #369 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_args[0]  #369 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list) or _coconut.isinstance(_coconut_match_temp_2, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_2, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_2) == 2)):  #369 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #369 (line in Coconut source)
            _coconut_match_set_name_url = _coconut_match_temp_2[0]  #369 (line in Coconut source)
            _coconut_match_set_name_options = _coconut_match_temp_2[1]  #369 (line in Coconut source)
            if _coconut_match_kwargs:  #369 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #369 (line in Coconut source)
            url = _coconut_match_set_name_url  #369 (line in Coconut source)
            options = _coconut_match_set_name_options  #369 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_2, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_2, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_2, _coconut.str_like_types)):  #369 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((url, options))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #369 (line in Coconut source)
            return _coconut_tail_call_of(runReq)(  #369 (line in Coconut source)
                noting, req(GET, url / "third", NoReqBody(), bsResponse, options))  #370 (line in Coconut source)

    got = served(((lambda _coconut_lambda_arg_0: ([(runReq(  #369 (line in Coconut source)
        noting, req(GET, url / "third", NoReqBody(), bsResponse, options))) for  #370 (line in Coconut source)
        [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_6))  #369 (line in Coconut source)
    assert responseBody(got) == b"2"  #372 (line in Coconut source)
    assert unIO(readIORef(seen)) == [(b"/third", 200, b"2"),]  #373 (line in Coconut source)
    gave_up = failure(  #374 (line in Coconut source)
        "third", config=quick._replace(httpConfigRetryPolicy=limitRetries(1)))  #375 (line in Coconut source)
    assert responseStatusCode(fromJust(isStatusCodeException(gave_up))) == 504  #377 (line in Coconut source)



def test_streaming():  #380 (line in Coconut source)
    if TYPE_CHECKING:  #381 (line in Coconut source)
        _coconut_lambda_7 = (lambda _coconut_lambda_arg_0: ([(runReq(quick, reqBr(  #381 (line in Coconut source)
            GET, url / "big", NoReqBody(), options, lambda r: brConsume(r.responseBody)))) for  #382 (line in Coconut source)
            [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #381 (line in Coconut source)
    else:  #381 (line in Coconut source)
        @_coconut_tco  #381 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #381 (line in Coconut source)
        def _coconut_lambda_7(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)
            if TYPE_CHECKING:  #381 (line in Coconut source)
                _coconut_match_set_name_url = _coconut.unmatched  #381 (line in Coconut source)
                _coconut_match_set_name_options = _coconut.unmatched  #381 (line in Coconut source)
                url = _coconut.unmatched  #381 (line in Coconut source)
                options = _coconut.unmatched  #381 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #381 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #381 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_args[0]  #381 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 2)):  #381 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)
            _coconut_match_set_name_url = _coconut_match_temp_3[0]  #381 (line in Coconut source)
            _coconut_match_set_name_options = _coconut_match_temp_3[1]  #381 (line in Coconut source)
            if _coconut_match_kwargs:  #381 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)
            url = _coconut_match_set_name_url  #381 (line in Coconut source)
            options = _coconut_match_set_name_options  #381 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #381 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((url, options))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #381 (line in Coconut source)
            return _coconut_tail_call_of(runReq)(quick, reqBr(  #381 (line in Coconut source)
                GET, url / "big", NoReqBody(), options, lambda r: brConsume(r.responseBody)))  #382 (line in Coconut source)

    chunks = served(((lambda _coconut_lambda_arg_0: ([(runReq(quick, reqBr(  #381 (line in Coconut source)
        GET, url / "big", NoReqBody(), options, lambda r: brConsume(r.responseBody)))) for  #382 (line in Coconut source)
        [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_7))  #381 (line in Coconut source)
    assert b"".join(chunks) == b"abcde" * 1000  #384 (line in Coconut source)
    if TYPE_CHECKING:  #385 (line in Coconut source)
        _coconut_lambda_8 = (lambda _coconut_lambda_arg_0: ([(runReq(quick, reqCb(  #385 (line in Coconut source)
            GET, url / "nowhere", NoReqBody(), bsResponse, options,  #386 (line in Coconut source)
            lambda r: pure(r._replace(path=b"/thing"))))) for  #387 (line in Coconut source)
            [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #385 (line in Coconut source)
    else:  #385 (line in Coconut source)
        @_coconut_tco  #385 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #385 (line in Coconut source)
        def _coconut_lambda_8(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)
            if TYPE_CHECKING:  #385 (line in Coconut source)
                _coconut_match_set_name_url = _coconut.unmatched  #385 (line in Coconut source)
                _coconut_match_set_name_options = _coconut.unmatched  #385 (line in Coconut source)
                url = _coconut.unmatched  #385 (line in Coconut source)
                options = _coconut.unmatched  #385 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #385 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #385 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_args[0]  #385 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 2)):  #385 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)
            _coconut_match_set_name_url = _coconut_match_temp_4[0]  #385 (line in Coconut source)
            _coconut_match_set_name_options = _coconut_match_temp_4[1]  #385 (line in Coconut source)
            if _coconut_match_kwargs:  #385 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((url, options))', _coconut_match_args, _coconut_match_kwargs)  #385 (line in Coconut source)
            url = _coconut_match_set_name_url  #385 (line in Coconut source)
            options = _coconut_match_set_name_options  #385 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #385 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((url, options))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #385 (line in Coconut source)
            return _coconut_tail_call_of(runReq)(quick, reqCb(  #385 (line in Coconut source)
                GET, url / "nowhere", NoReqBody(), bsResponse, options,  #386 (line in Coconut source)
                lambda r: pure(r._replace(path=b"/thing"))))  #387 (line in Coconut source)

    adjusted = served(((lambda _coconut_lambda_arg_0: ([(runReq(quick, reqCb(  #385 (line in Coconut source)
        GET, url / "nowhere", NoReqBody(), bsResponse, options,  #386 (line in Coconut source)
        lambda r: pure(r._replace(path=b"/thing"))))) for  #387 (line in Coconut source)
        [url, options] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_8))  #385 (line in Coconut source)
    assert responseStatusCode(adjusted) == 200  #389 (line in Coconut source)


# In other monads:



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #395 (line in Coconut source)
if TYPE_CHECKING:  #395 (line in Coconut source)
    class _coconut_data_fields_App(_coconut.typing.Tuple['ExceptT[HttpException, IO, _coconut_typevar_A_0]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        __match_args__ = ('unApp',)  #395 (line in Coconut source)
        def __new__(cls, unApp: 'ExceptT[HttpException, IO, _coconut_typevar_A_0]'):  #395 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #395 (line in Coconut source)
        @_coconut.property  #395 (line in Coconut source)
        def unApp(self) -> 'ExceptT[HttpException, IO, _coconut_typevar_A_0]':  #395 (line in Coconut source)
            raise _coconut.NotImplementedError()  #395 (line in Coconut source)
else:  #395 (line in Coconut source)
    class _coconut_data_fields_App(_coconut.NamedTuple("App", [("unApp", 'ExceptT[HttpException, IO, _coconut_typevar_A_0]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
        __slots__ = ()  #395 (line in Coconut source)
class App(_coconut_data_fields_App[_coconut_typevar_A_0], MonadNewtype[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #395 (line in Coconut source)
    __slots__ = ()  #395 (line in Coconut source)
    _coconut_is_data = True  #395 (line in Coconut source)
    __match_args__ = ('unApp',)  #395 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #395 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #395 (line in Coconut source)
    def __eq__(self, other):  #395 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #395 (line in Coconut source)
    def __hash__(self):  #395 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #395 (line in Coconut source)
    if not TYPE_CHECKING:  #395 (line in Coconut source)
        unApp: ExceptT[HttpException, IO, _coconut_typevar_A_0]  #395 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #395 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #395 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #395 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #395 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #395 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #395 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unApp,) = _coconut.data_field_getters(1)  #395 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #395 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #395 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #395 (line in Coconut source)
        __iter_getitem__ = None  #395 (line in Coconut source)

    @staticmethod  #396 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    def __handleHttpException__(exc: HttpException) -> App[T.Any]:  #397 (line in Coconut source)
        return _coconut_tail_call_of(App.over)(throwE(exc))  #397 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unApp',))  #397 (line in Coconut source)

def test_own_monad():  #400 (line in Coconut source)
    @do  #401 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"App": lambda: not TYPE_CHECKING and App, "T": lambda: not TYPE_CHECKING and T})  #402 (line in Coconut source)
    async def go(at) -> App[T.Any]:  #402 (line in Coconut source)
        url, options = at  #403 (line in Coconut source)
        ok = await req(GET, url / "thing", NoReqBody(), jsonResponse(Thing), options)  #404 (line in Coconut source)
        await req(GET, url / ok.responseBody.text, NoReqBody(), ignoreResponse, options)  #405 (line in Coconut source)
        return pure("not reached")  #406 (line in Coconut source)


    result = served(lambda at: runExceptT(App.resolve(go(at)).unApp))  #408 (line in Coconut source)
    assert either(isStatusCodeException, const(nothing), result) != nothing  #409 (line in Coconut source)



def test_transformers():  #412 (line in Coconut source)
    @do  #413 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"StateT": lambda: not TYPE_CHECKING and StateT, "int": lambda: not TYPE_CHECKING and int, "Req": lambda: not TYPE_CHECKING and Req, "T": lambda: not TYPE_CHECKING and T})  #414 (line in Coconut source)
    async def go(at) -> StateT[int, Req, T.Any]:  #414 (line in Coconut source)
        url, options = at  #415 (line in Coconut source)
        n = await get  #416 (line in Coconut source)
        r = await req(GET, url / "thing", NoReqBody(), jsonResponse(Thing), options)  #417 (line in Coconut source)
        return pure((n, r.responseBody.text))  #418 (line in Coconut source)


    assert served(lambda at: runReq(quick, evalStateT(go(at), 5))) == (5, "t")  #420 (line in Coconut source)

    @do  #422 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"ReaderT": lambda: not TYPE_CHECKING and ReaderT, "str": lambda: not TYPE_CHECKING and str, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #423 (line in Coconut source)
    async def plain(at) -> ReaderT[str, IO, T.Any]:  #423 (line in Coconut source)
        url, options = at  #424 (line in Coconut source)
        path = await ask  #425 (line in Coconut source)
        r = await req(GET, url / path, NoReqBody(), jsonResponse(Thing), options)  #426 (line in Coconut source)
        config = await getHttpConfig  #427 (line in Coconut source)
        return pure((r.responseBody.flag, config.httpConfigRedirectCount))  #428 (line in Coconut source)


    assert served(lambda at: runReaderT(plain(at), "thing")) == (True, 10)  #430 (line in Coconut source)
