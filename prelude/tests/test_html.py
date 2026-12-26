#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf4e0573f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_html.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.HTML.DOM and TagStream: most of these are from html-conduit's own tests."""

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



if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)
from pathlib import Path  #4 (line in Coconut source)

from prelude import unIO  #6 (line in Coconut source)
from prelude import _coconut_op_U3e_U3d_U3e  #7 (line in Coconut source)
from prelude.Data.Conduit import runConduitPure  #8 (line in Coconut source)
from prelude.Data.Conduit import fuse  #8 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #9 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheck  #10 (line in Coconut source)
from prelude.Text.HTML.DOM import parseBSChunks  #11 (line in Coconut source)
from prelude.Text.HTML.DOM import parseLBS  #11 (line in Coconut source)
from prelude.Text.HTML.DOM import parseLT  #11 (line in Coconut source)
from prelude.Text.HTML.DOM import parseSTChunks  #11 (line in Coconut source)
from prelude.Text.HTML.DOM import readFile  #11 (line in Coconut source)
from prelude.Text.HTML.DOM import sinkDoc  #11 (line in Coconut source)
from prelude.Text.HTML.DOM import sinkDocText  #11 (line in Coconut source)
from prelude.Text.HTML.TagStream import Comment  #14 (line in Coconut source)
from prelude.Text.HTML.TagStream import Incomplete  #14 (line in Coconut source)
from prelude.Text.HTML.TagStream import Special  #14 (line in Coconut source)
from prelude.Text.HTML.TagStream import TagClose  #14 (line in Coconut source)
from prelude.Text.HTML.TagStream import TagOpen  #14 (line in Coconut source)
from prelude.Text.HTML.TagStream import Text  #14 (line in Coconut source)
from prelude.Text.HTML.TagStream import tokens  #14 (line in Coconut source)
from prelude.Text.XML import Document  #23 (line in Coconut source)
from prelude.Text.XML import Element  #23 (line in Coconut source)
from prelude.Text.XML import ParseSettings  #23 (line in Coconut source)
from prelude.Text.XML import Prologue  #23 (line in Coconut source)
from prelude.Text.XML import RenderSettings  #23 (line in Coconut source)
from prelude.Text.XML import parseText_  #23 (line in Coconut source)
from prelude.Text.XML import renderText  #23 (line in Coconut source)
from prelude.Text.XML.Cursor import attribute  #32 (line in Coconut source)
from prelude.Text.XML.Cursor import content  #32 (line in Coconut source)
from prelude.Text.XML.Cursor import descendant  #32 (line in Coconut source)
from prelude.Text.XML.Cursor import element  #32 (line in Coconut source)
from prelude.Text.XML.Cursor import fromDocument  #32 (line in Coconut source)
from prelude.Text.XML.Cursor import laxElement  #32 (line in Coconut source)


@_coconut_tco  #42 (line in Coconut source)
def _xml(text: str) -> Document:  #42 (line in Coconut source)
    return _coconut_tail_call_of(parseText_)(ParseSettings(), text)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xml)  #42 (line in Coconut source)


def test_parses() -> None:  #45 (line in Coconut source)
    cases = {  #46 (line in Coconut source)
        "<foo><bar>baz</bar></foo>": "<foo><bar>baz</bar></foo>",  #47 (line in Coconut source)
        "<foo><bar>baz</foo>": "<foo><bar>baz</bar></foo>",  #48 (line in Coconut source)
        "<foo><bar><img>foo</foo>": "<foo><bar><img/>foo</bar></foo>",  #49 (line in Coconut source)
        "<foo><bar>baz&gt;</foo>": "<foo><bar>baz&gt;</bar></foo>",  #50 (line in Coconut source)
        "<foo><bar>baz&nbsp;</foo>": "<foo><bar>baz&#160;</bar></foo>",  #51 (line in Coconut source)
        "<foo><bar>baz&#160;</foo>": "<foo><bar>baz&#160;</bar></foo>",  #52 (line in Coconut source)
        "<foo><bar>baz&#x160;</foo>": "<foo><bar>baz&#x160;</bar></foo>",  #53 (line in Coconut source)
        "<foo><bar>baz&foobar;</foo>": "<foo><bar>baz&amp;foobar;</bar></foo>",  #54 (line in Coconut source)
        "<foo><bar>baz&foobar;</foo><foo>": "<html><foo><bar>baz&amp;foobar;</bar></foo><foo/></html>",  #55 (line in Coconut source)
        "<foo>  hello</foo>": "<foo>  hello</foo>",  #56 (line in Coconut source)
        "<b><bR><p>Hello</p><BR>done</b>": "<b><bR/><p>Hello</p><BR/>done</b>",  #57 (line in Coconut source)
        "<p>Hello &amp;gt; World</p>": "<p>Hello &amp;gt; World</p>",  #58 (line in Coconut source)
        '<br title="Mac &amp; Cheese">': '<br title="Mac &amp; Cheese"/>',  #59 (line in Coconut source)
        '<br title="Mac &amp;amp; Cheese">': '<br title="Mac &amp;amp; Cheese"/>',  #60 (line in Coconut source)
        "<script>hello <> world</script>": "<script>hello &lt;&gt; world</script>",  #61 (line in Coconut source)
        "<script>hello > world": "<script>hello &gt; world</script>",  #62 (line in Coconut source)
        "<script>hello &amp; world": "<script>hello &amp;amp; world</script>",  #63 (line in Coconut source)
        '<a href="https://example.com?a=b&#038;c=d">link</a>': '<a href="https://example.com?a=b&amp;c=d">link</a>',  #64 (line in Coconut source)
        # and some that aren't in its tests
        "<DIV>a</div><!-- b -->": "<DIV>a</DIV>",  #66 (line in Coconut source)
        "<p>a</b></i>c</p>": "<p>ac</p>",  #67 (line in Coconut source)
        "<style>a > b {}</STYLE >": "<style>a &gt; b {}</style>",  #68 (line in Coconut source)
        "<a href=/x?a=1&copy=2&amp;b=3 disabled x='&copy'>&copy &amp</a>":  #69 (line in Coconut source)
        "<a href='/x?a=1&amp;copy=2&amp;b=3' disabled='' x='\u00a9'>\u00a9 &amp;</a>",  #70 (line in Coconut source)
        "a &lt; b": "<html>a &lt; b</html>",  #71 (line in Coconut source)
        "": "<html/>"}  #72 (line in Coconut source)
    assert {html: parseLT(html) for html in cases} == {  #74 (line in Coconut source)
        html: _xml(xml) for html, xml in cases.items()}  #75 (line in Coconut source)
    page = "<html><head><title>foo</title></head><body><p>Hello World</p></body></html>"  #77 (line in Coconut source)
    doctype = '<?xml version="1.0" encoding="UTF-8"?>\n<!DOCTYPE html PUBLIC "-//W3C//DTD XHTML 1.0 Strict//EN" "x">\n'  #78 (line in Coconut source)
    assert parseLBS((doctype + page).encode()) == parseLT(page) == _xml(page)  #79 (line in Coconut source)
    assert (  #80 (line in Coconut source)
        parseLT("\ufeff<p>")  #81 (line in Coconut source)
        == parseLT("<p>")  #82 (line in Coconut source)
        == Document(Prologue(), Element("p", {}, [])))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parses)  #45 (line in Coconut source)


def test_chunks(tmp_path: Path) -> None:  #87 (line in Coconut source)
    html = (  #88 (line in Coconut source)
        "<!DOCTYPE html><p class='a b' id=\"c&amp;\">caf\u00e9 &eacute;<br/>&nbsp;<script>if (a < b && c) {}</script><!-- - -- -->"  #89 (line in Coconut source)
        ) * 3  #90 (line in Coconut source)
    whole = parseLT(html)  #91 (line in Coconut source)
    encoded = html.encode()  #92 (line in Coconut source)
    assert [  #93 (line in Coconut source)
        parseSTChunks((html[i:i + n] for i in range(0, len(html), n))) == whole  #94 (line in Coconut source)
        for n in (1, 2, 7)  #95 (line in Coconut source)
        ] == [True,] * 3  #96 (line in Coconut source)
    assert parseBSChunks((encoded[i:i + 1] for i in range(len(encoded)))) == whole  #97 (line in Coconut source)
    assert parseBSChunks([b"<foo>\xc2", b"\xa0</foo>"]) == _xml("<foo>&#xa0;</foo>")  #98 (line in Coconut source)
    assert (  #99 (line in Coconut source)
        runConduitPure(fuse(yieldMany([encoded[:50], encoded[50:]]), sinkDoc)) == whole)  #100 (line in Coconut source)
    assert runConduitPure(fuse(yieldMany([html[:20], html[20:]]), sinkDocText)) == whole  #102 (line in Coconut source)
    (tmp_path / "page.html").write_bytes(encoded)  #103 (line in Coconut source)
    assert unIO(readFile(str(tmp_path / "page.html"))) == whole  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_chunks)  #87 (line in Coconut source)


def test_tokens() -> None:  #107 (line in Coconut source)
    assert list(tokens("<!DOCTYPE html><p class=x a='\\'' b>1 &lt; 2<br/></p >< a<!--c--><b c='")) == [  #108 (line in Coconut source)
        Special("DOCTYPE", "html"),  #109 (line in Coconut source)
        TagOpen("p", {"class": "x", "a": "'", "b": ""}, False),  #110 (line in Coconut source)
        Text("1 < 2"),  #111 (line in Coconut source)
        TagOpen("br", {}, True),  #112 (line in Coconut source)
        TagClose("p"),  #113 (line in Coconut source)
        TagOpen("", {"a<!--c--": ""}, False),  #114 (line in Coconut source)
        Incomplete("<b c='")]  #115 (line in Coconut source)
    assert list(tokens("a<!-- b > --><script></script>c")) == [  #117 (line in Coconut source)
        Text("a"),  #118 (line in Coconut source)
        Comment(" b > "),  #119 (line in Coconut source)
        TagOpen("script", {}, False),  #120 (line in Coconut source)
        TagClose("script"),  #121 (line in Coconut source)
        Text("c")]  #122 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tokens)  #107 (line in Coconut source)


def test_anything() -> None:  #126 (line in Coconut source)
    def terminates(parts: T.List[str]) -> bool:  #127 (line in Coconut source)
        return (isinstance)(parseSTChunks(parts), Document)  #128 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(terminates, None, lambda: {"T": lambda: T, "str": lambda: str, "bool": lambda: bool})  #127 (line in Coconut source)


    unIO(quickCheck(terminates))  #130 (line in Coconut source)
    pieces = [  #131 (line in Coconut source)
        "<", ">", "a", " ", "'", '"', "=", "/", "!", "-", "&", ";", "script", "\\", "?"]  #132 (line in Coconut source)
    strange = [  #134 (line in Coconut source)
        "".join((pieces[(i * k + k * k) % len(pieces)] for i in range(12)))  #135 (line in Coconut source)
        for k in range(300)]  #136 (line in Coconut source)
    # (what's read is the same however it's divided)
    assert [parseLT(s) == parseSTChunks(s) for s in strange] == [True,] * len(strange)  #139 (line in Coconut source)
    # nor does it take long to give up on what doesn't end
    assert parseLT("<a " + "b" * 20000 + " c='" + "\\d" * 20000) == Document(  #141 (line in Coconut source)
        Prologue(), Element("html", {}, []))  #142 (line in Coconut source)
    assert (isinstance)(parseLT("<b>" * 20000), Document)  #144 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_anything)  #126 (line in Coconut source)


def test_cursor() -> None:  #147 (line in Coconut source)
    page = fromDocument(  #148 (line in Coconut source)
        parseLT("<body><A HREF='x'>one</A><p><a href='y'>two</a><a>three</a>"))  #149 (line in Coconut source)
    assert (((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)(descendant, element("a")), attribute("href")))(page)) == ["y",]  #151 (line in Coconut source)
    assert (((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)((_coconut_op_U3e_U3d_U3e)(descendant, laxElement("a")), descendant), content))(page)) == [  #152 (line in Coconut source)
        "one", "two", "three"]  #153 (line in Coconut source)
    rendered = renderText(RenderSettings(), parseLT("<p>Cats &amp; dogs<br>Mice"))  #155 (line in Coconut source)
    assert rendered == '<?xml version="1.0" encoding="UTF-8"?><p>Cats &amp; dogs<br/>Mice</p>', TYPE_CHECKING or _coconut_assert_msg('rendered == \'<?xml version="1.0" encoding="UTF-8"?><p>Cats &amp; dogs<br/>Mice</p>\'', 'rendered', rendered)  #156 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cursor)  #147 (line in Coconut source)
