#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8907b712

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_wai_static.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.Wai.Application.Static and WaiAppStatic (the wai-app-static package)."""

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



import os  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)
import urllib.request  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude import IO  #9 (line in Coconut source)
from prelude import Just  #9 (line in Coconut source)
from prelude import Left  #9 (line in Coconut source)
from prelude import nothing  #9 (line in Coconut source)
from prelude import Right  #9 (line in Coconut source)
from prelude import unIO  #9 (line in Coconut source)
from prelude.Codec.Compression.GZip import compress  #10 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #11 (line in Coconut source)
from prelude.Network.HTTP.Types import status418  #12 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #13 (line in Coconut source)
from prelude.Network.Wai import Request  #13 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #13 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Network.Wai.Application.Static")  #14 (line in Coconut source)
from prelude.Network.Wai.Application.Static import *  #14 (line in Coconut source)
_coconut_star_import_0.finish()  #14 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplication  #15 (line in Coconut source)
from prelude.Network.Wai.Test import request  #16 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #16 (line in Coconut source)
from prelude.Network.Wai.Test import setRawPathInfo  #16 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #16 (line in Coconut source)
from prelude.WaiAppStatic.CmdLine import appOf  #17 (line in Coconut source)
from prelude.WaiAppStatic.CmdLine import Args  #17 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Embedded import EmbeddableEntry  #18 (line in Coconut source)
from prelude.WaiAppStatic.Storage.Embedded import mkSettings  #18 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.WaiAppStatic.Types")  #19 (line in Coconut source)
from prelude.WaiAppStatic.Types import *  #19 (line in Coconut source)
_coconut_star_import_1.finish()  #19 (line in Coconut source)

EMPTY = b'"1B2M2Y8AsgTpgAmY7PhCfg=="'  #21 (line in Coconut source)


@pytest.fixture  #24 (line in Coconut source)
@_coconut_tco  #25 (line in Coconut source)
def root(tmp_path: T.Any) -> str:  #25 (line in Coconut source)
    files = {  #26 (line in Coconut source)
        "a/b": "",  #27 (line in Coconut source)
        "index/index.html": "an index",  #28 (line in Coconut source)
        "a b/c&d?.txt": "odd",  #29 (line in Coconut source)
        ".secret": "hidden",  #30 (line in Coconut source)
        "big.txt": "x" * 3000}  #31 (line in Coconut source)
    consume(((tmp_path / path).parent.mkdir(exist_ok=True) for path in files))  #33 (line in Coconut source)
    consume(((tmp_path / path).write_text(contents) for path, contents in files.items()))  #34 (line in Coconut source)
    os.utime(tmp_path / "a/b", (1000000000, 1000000000))  #35 (line in Coconut source)
    return _coconut_tail_call_of(str)(tmp_path)  #36 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(root)  #24 (line in Coconut source)


@_coconut_tco  #39 (line in Coconut source)
def get(settings: StaticSettings, path: str, **headers: str) -> SResponse:  #39 (line in Coconut source)
    return _coconut_tail_call_of(ask)(settings, setRawPathInfo(defaultRequest, path)._replace(  #40 (line in Coconut source)
        requestHeaders=[  #41 (line in Coconut source)
            (mk(name.replace("_", "-").encode()), given.encode())  #42 (line in Coconut source)
            for name, given in headers.items()]))  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(get)  #39 (line in Coconut source)


@_coconut_tco  #48 (line in Coconut source)
def ask(settings: StaticSettings, req: Request) -> SResponse:  #48 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #48 (line in Coconut source)
        runSession(request(req), staticApp(settings)))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #48 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def header(name: str, res: SResponse) -> _coconut.typing.Optional[bytes]:  #53 (line in Coconut source)
    return _coconut_tail_call_of(dict(  #53 (line in Coconut source)
        ((str(key.original, "ascii").lower(), given) for key, given in res.simpleHeaders)  #54 (line in Coconut source)
        ).get)(name.lower())  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #53 (line in Coconut source)


def seen(res: SResponse) -> (_coconut.typing.Tuple[int, bytes]):  #58 (line in Coconut source)
    return (res.simpleStatus.statusCode, res.simpleBody)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(seen)  #58 (line in Coconut source)


def test_pieces() -> None:  #61 (line in Coconut source)
    assert toPieces(["a", ""]) == Just([Piece("a"), Piece("")]) and toPieces([]) == Just([])  #62 (line in Coconut source)
    assert [toPiece(name) for name in ("..", ".git", "a/b", "a\0")] == [nothing,] * 4  #65 (line in Coconut source)
    assert fromPiece(unsafeToPiece("..")) == ".."  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pieces)  #61 (line in Coconut source)


def test_web_app(root: str) -> None:  #69 (line in Coconut source)
    settings = defaultWebAppSettings(root)  #70 (line in Coconut source)
    codes = {path: get(settings, path).simpleStatus.statusCode for path in (  #71 (line in Coconut source)
        "..",  #72 (line in Coconut source)
        ".",  #73 (line in Coconut source)
        ".secret",  #74 (line in Coconut source)
        "a/%2e%2e/a/b",  #75 (line in Coconut source)
        "a%2f..%2fbig.txt",  #76 (line in Coconut source)
        "none",  #77 (line in Coconut source)
        "a",  #78 (line in Coconut source)
        "",  #79 (line in Coconut source)
        "a/b/",  #80 (line in Coconut source)
        "a%00",  #81 (line in Coconut source)
        ".hidden/folder.png",  #82 (line in Coconut source)
        ".hidden/haskell.png")}  #83 (line in Coconut source)
    assert codes == {  #85 (line in Coconut source)
        "..": 403,  #86 (line in Coconut source)
        ".": 403,  #87 (line in Coconut source)
        ".secret": 403,  #88 (line in Coconut source)
        "a/%2e%2e/a/b": 403,  #89 (line in Coconut source)
        "a%2f..%2fbig.txt": 403,  #90 (line in Coconut source)
        "none": 404,  #91 (line in Coconut source)
        "a": 404,  #92 (line in Coconut source)
        "": 404,  #93 (line in Coconut source)
        "a/b/": 404, "a%00": 403, ".hidden/folder.png": 200, ".hidden/haskell.png": 200}  #94 (line in Coconut source)
    res = get(settings, "a/b")  #96 (line in Coconut source)
    assert (header("ETag", res), header("Last-Modified", res)) == (EMPTY, None)  #97 (line in Coconut source)
    assert header("Cache-Control", res) == b"public, max-age=31536000"  #98 (line in Coconut source)
    assert (  #99 (line in Coconut source)
        ask(  #100 (line in Coconut source)
            settings, defaultRequest._replace(requestMethod=b"POST")  #101 (line in Coconut source)
        ).simpleStatus.statusCode  #102 (line in Coconut source)
        == 405)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_web_app)  #69 (line in Coconut source)


def test_etags(root: str) -> None:  #107 (line in Coconut source)
    tried = {given: get(defaultWebAppSettings(root), "a/b", If_None_Match=given).simpleStatus.statusCode for given in (  #108 (line in Coconut source)
        "cached",  #109 (line in Coconut source)
        "",  #110 (line in Coconut source)
        EMPTY.decode(),  #111 (line in Coconut source)
        f'"other", W/{EMPTY.decode()}',  #112 (line in Coconut source)
        EMPTY.decode().strip('"'))}  #113 (line in Coconut source)
    assert [*tried.values(),] == [200, 200, 304, 304, 304]  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_etags)  #107 (line in Coconut source)


def test_dates(root: str) -> None:  #118 (line in Coconut source)
    settings = defaultFileServerSettings(root)  #119 (line in Coconut source)
    date = "Sun, 09 Sep 2001 01:46:40 GMT"  #120 (line in Coconut source)
    tried = [  #121 (line in Coconut source)
        get(settings, "a/b", If_Modified_Since=given)  #122 (line in Coconut source)
        for given in ("123", "", "Sun, 09 Sep 2001 01:46:41 GMT", date)]  #123 (line in Coconut source)
    assert [res.simpleStatus.statusCode for res in tried] == [200, 200, 200, 304]  #125 (line in Coconut source)
    assert (  #126 (line in Coconut source)
        header("Last-Modified", tried[0]) == date.encode()  #127 (line in Coconut source)
        and header("Cache-Control", tried[3]) is None)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_dates)  #118 (line in Coconut source)


def test_redirects(root: str) -> None:  #132 (line in Coconut source)
    settings = defaultFileServerSettings(root)  #133 (line in Coconut source)
    slashed = settings._replace(ssAddTrailingSlash=True)  #134 (line in Coconut source)
    absolute = settings._replace(ssMkRedirect=lambda _, path: b"http://example.com" + path)  #135 (line in Coconut source)
    tried = [  #136 (line in Coconut source)
        (settings, "/a//b"),  #137 (line in Coconut source)
        (settings, "//a/"),  #138 (line in Coconut source)
        (absolute, "a//b/c"),  #139 (line in Coconut source)
        (slashed, "/a"),  #140 (line in Coconut source)
        (slashed, "/index"),  #141 (line in Coconut source)
        (settings._replace(ssRedirectToIndex=True), "/index"),  #142 (line in Coconut source)
        (settings._replace(ssRedirectToIndex=True), "/index/")]  #143 (line in Coconut source)
    found = [get(used, path) for used, path in tried]  #145 (line in Coconut source)
    assert all((res.simpleStatus.statusCode == 302 for res in found))  #146 (line in Coconut source)
    # (from /a//b, .. is /a/, and ../.. is /)
    assert [header("Location", res) for res in found] == [  #148 (line in Coconut source)
        b"../../a/b",  #149 (line in Coconut source)
        b"../../a/",  #150 (line in Coconut source)
        b"http://example.com/a/b/c",  #151 (line in Coconut source)
        b"/a/",  #152 (line in Coconut source)
        b"/index/",  #153 (line in Coconut source)
        b"index/index.html",  #154 (line in Coconut source)
        b"index.html"]  #155 (line in Coconut source)
    assert seen(get(slashed, "/index/")) == (200, b"an index")  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #132 (line in Coconut source)


def test_listing(root: str) -> None:  #160 (line in Coconut source)
    settings = defaultFileServerSettings(root)  #161 (line in Coconut source)
    top, inside, odd = [  #162 (line in Coconut source)
        get(settings, path).simpleBody.decode() for path in ("", "a/", "a b")]  #163 (line in Coconut source)
    assert (  #165 (line in Coconut source)
        ".secret" not in top and ">..<" not in top and '<a href="index">index</a>' in top)  #166 (line in Coconut source)
    assert "<title>root folder</title>" in top and "3,000 B" not in top and "2 KB" in top  #168 (line in Coconut source)
    assert (  #169 (line in Coconut source)
        '<img src="../.hidden/haskell.png"' in inside  #170 (line in Coconut source)
        and '<img src="../.hidden/folder.png" alt="Folder"' in inside)  #171 (line in Coconut source)
    assert (  #173 (line in Coconut source)
        '<a href="b">b</a>' in inside  #174 (line in Coconut source)
        and '<a href="..">..</a>' in inside  #175 (line in Coconut source)
        and "09-Sep-2001 01:46:40" in inside)  #176 (line in Coconut source)
    assert (  #178 (line in Coconut source)
        '<a href="a%20b/c%26d%3F.txt">c&amp;d?.txt</a>' in odd  #179 (line in Coconut source)
        and '<a href=".">root</a> / a b' in odd)  #180 (line in Coconut source)
    assert seen(get(settings, "index")) == (200, b"an index")  #182 (line in Coconut source)
    assert seen(get(settings._replace(ssListing=nothing), "a"))[0] == 403  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_listing)  #160 (line in Coconut source)


def test_not_found(root: str) -> None:  #186 (line in Coconut source)
    settings = defaultWebAppSettings(root)._replace(  #187 (line in Coconut source)
        ss404Handler=Just(  #188 (line in Coconut source)
            lambda _, respond: respond(responseLBS(status418, [], b"nothing"))))  #189 (line in Coconut source)
    assert seen(get(settings, "none")) == (418, b"nothing")  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_not_found)  #186 (line in Coconut source)


def test_embedded() -> None:  #195 (line in Coconut source)
    settings = embeddedSettings(  #196 (line in Coconut source)
        [("index.html", b"top"), ("docs/a.txt", b"some"), ("docs/deep/b.css", b"p {}")])  #197 (line in Coconut source)
    assert [seen(get(settings, path)) for path in ("", "docs/a.txt", "docs/deep/b.css", "docs/none", "docs/a.txt/")] == [  #199 (line in Coconut source)
        (200, b"top"),  #200 (line in Coconut source)
        (200, b"some"),  #201 (line in Coconut source)
        (200, b"p {}"),  #202 (line in Coconut source)
        (404, b"File not found"),  #203 (line in Coconut source)
        (404, b"File not found")]  #204 (line in Coconut source)
    listed = get(settings, "docs/").simpleBody  #206 (line in Coconut source)
    assert (  #207 (line in Coconut source)
        b'<a href="a.txt">' in listed  #208 (line in Coconut source)
        and b'<a href="deep">' in listed  #209 (line in Coconut source)
        and b"index.html" not in listed)  #210 (line in Coconut source)
    assert header("Content-Type", get(settings, "docs/deep/b.css")) == b"text/css"  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_embedded)  #195 (line in Coconut source)


def test_embeddable_entries() -> None:  #215 (line in Coconut source)
    entries = [  #216 (line in Coconut source)
        EmbeddableEntry("e1.txt", b"text/plain", Left(("Etag 1", b"A" * 1000))),  #217 (line in Coconut source)
        EmbeddableEntry("e2.txt", b"text/plain", Left(("Etag 2", b"ABC"))),  #218 (line in Coconut source)
        EmbeddableEntry("dir/e3.txt", b"xxx", Left(("", b"A" * 1000))),  #219 (line in Coconut source)
        EmbeddableEntry("e4.css", b"text/css", Right(IO(lambda: ("Etag 4", b"Q" * 2000)))),  #220 (line in Coconut source)
        EmbeddableEntry("foo/index.html", b"text/html", Right(IO(lambda: ("", b"index"))))]  #221 (line in Coconut source)
    settings = mkSettings(entries)._replace(ssIndices=[Piece("index.html"),])  #223 (line in Coconut source)
    found = [  #224 (line in Coconut source)
        get(settings, path)  #225 (line in Coconut source)
        for path in ("e1.txt", "e2.txt", "dir/e3.txt", "e4.css", "foo/")]  #226 (line in Coconut source)
    assert [(res.simpleBody, header("Content-Encoding", res), header("ETag", res)) for res in found] == [  #228 (line in Coconut source)
        (compress(b"A" * 1000), b"gzip", b'"Etag 1"'),  #229 (line in Coconut source)
        (b"ABC", None, b'"Etag 2"'),  #230 (line in Coconut source)
        (b"A" * 1000, None, None),  #231 (line in Coconut source)
        (b"Q" * 2000, None, b'"Etag 4"'),  #232 (line in Coconut source)
        (b"index", None, None)]  #233 (line in Coconut source)
    assert [header("Content-Type", res) for res in found[2:4]] == [b"xxx", b"text/css"]  #235 (line in Coconut source)
    assert (  #236 (line in Coconut source)
        get(settings, "e1.txt", If_None_Match='"Etag 1"').simpleStatus.statusCode == 304)  #237 (line in Coconut source)
    assert get(settings, "dir").simpleStatus.statusCode == 404  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_embeddable_entries)  #215 (line in Coconut source)


def test_command_and_server(root: str) -> None:  #242 (line in Coconut source)
    args = Args(root, [], 0, False, True, False, [("txt", "text/x-mine"),], "*")  #243 (line in Coconut source)

    @_coconut_tco  #245 (line in Coconut source)
    def fetched(port: int) -> IO[T.Any]:  #245 (line in Coconut source)
        def fetch() -> (_coconut.typing.Tuple[bytes, _coconut.typing.Optional[str], bytes]):  #246 (line in Coconut source)
            asked = urllib.request.Request(  #247 (line in Coconut source)
                f"http://127.0.0.1:{port}/big.txt", headers={"Range": "bytes=0-4"})  #248 (line in Coconut source)
            with urllib.request.urlopen(asked) as part, urllib.request.urlopen(  #250 (line in Coconut source)
                f"http://127.0.0.1:{port}/index/"  #251 (line in Coconut source)
                ) as page:  #252 (line in Coconut source)
                return part.read(), part.headers["Content-Type"], page.read()  #253 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(fetch, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes, "str": lambda: str})  #246 (line in Coconut source)


        return _coconut_tail_call_of(IO)(fetch)  #255 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(fetched, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #245 (line in Coconut source)


    assert unIO(withApplication(IO(lambda: appOf(args)), fetched)) == (  #257 (line in Coconut source)
        b"xxxxx", "text/x-mine", b"an index")  #258 (line in Coconut source)
    assert (  #260 (line in Coconut source)
        b"<table"  #261 (line in Coconut source)
        in get(  #262 (line in Coconut source)
            defaultFileServerSettings(root)._replace(ssIndices=[]), "index"  #263 (line in Coconut source)
        ).simpleBody)  #264 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_command_and_server)  #242 (line in Coconut source)
