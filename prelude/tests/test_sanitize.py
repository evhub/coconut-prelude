#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x93304f1d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_sanitize.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for prelude.Text.HTML.SanitizeXSS, prelude.Text.CSS, and
prelude.Text.Email, mostly from the Haskell packages' own.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U24_U3e  #11 (line in Coconut source)
from prelude.base.read import read  #12 (line in Coconut source)
from prelude.base.show import show  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Left  #14 (line in Coconut source)
from prelude.base.types import Right  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.Text.Lazy.Builder import toLazyText  #15 (line in Coconut source)
from prelude.Test.QuickCheck import forAll  #16 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #16 (line in Coconut source)
from prelude.Test.QuickCheck import listOf1  #16 (line in Coconut source)
from prelude.Test.QuickCheck import elements  #16 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #16 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #16 (line in Coconut source)
from prelude.Text.CSS.Parse import LeafBlock  #24 (line in Coconut source)
from prelude.Text.CSS.Parse import NestedBlock  #24 (line in Coconut source)
from prelude.Text.CSS.Parse import parseAttr  #24 (line in Coconut source)
from prelude.Text.CSS.Parse import parseAttrs  #24 (line in Coconut source)
from prelude.Text.CSS.Parse import parseBlock  #24 (line in Coconut source)
from prelude.Text.CSS.Parse import parseBlocks  #24 (line in Coconut source)
from prelude.Text.CSS.Parse import parseNestedBlocks  #24 (line in Coconut source)
from prelude.Text.CSS.Render import renderBlocks  #33 (line in Coconut source)
from prelude.Text.CSS.Render import renderNestedBlocks  #33 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.Email.Validate")  # NOQA (all of it is tested)  #34 (line in Coconut source)
from prelude.Text.Email.Validate import *  # NOQA (all of it is tested)  #34 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (all of it is tested)  #34 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Text.HTML.SanitizeXSS")  # NOQA (all of it is tested)  #35 (line in Coconut source)
from prelude.Text.HTML.SanitizeXSS import *  # NOQA (all of it is tested)  #35 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (all of it is tested)  #35 (line in Coconut source)
from prelude.Text.HTML.SanitizeXSS.Css import allowedCssAttributeValue  #36 (line in Coconut source)
from prelude.Text.HTML.SanitizeXSS.Css import sanitizeCSS  #36 (line in Coconut source)
from prelude.tests.email_examples import EXAMPLES  #37 (line in Coconut source)


# HTML:


BIG = (  #43 (line in Coconut source)
    " <a href='http://safe.com'>safe</a><a href='unsafe://hack.com'>anchor</a> "  #44 (line in Coconut source)
    + "<img src='evil://evil.com' /> <unsafe></foo> <bar /> <br></br> "  #45 (line in Coconut source)
    + "<b>Unbalanced</div><img src='http://safe.com'>")  #46 (line in Coconut source)
SAFE = ' <a href="http://safe.com">safe</a><a>anchor</a> <img />   <br /> <b>Unbalanced'  #48 (line in Coconut source)


@pytest.mark.parametrize("html, expected", [  #51 (line in Coconut source)
    ("text&nbsp;more text", "text&nbsp;more text"),  #52 (line in Coconut source)
    (BIG, SAFE + '</div><img src="http://safe.com">'),  #53 (line in Coconut source)
    ('<a href="foo">bar</a>', '<a href="foo">bar</a>'),  #54 (line in Coconut source)
    ("<script src=//ha.ckers.org/.j></script>", ""),  #55 (line in Coconut source)
    ("<script><iframe></iframe>alert(1)</script>after", "after"),  #56 (line in Coconut source)
    ("<script>never closed", ""),  #57 (line in Coconut source)
    ("<script><script></script>1</script>2", "12"),  #58 (line in Coconut source)
    ("<object classid=clsid:ae24fdae><param name=url value=javascript:x></object>", ""), (  #59 (line in Coconut source)
        '<embed src="data:image/svg+xml;base64,PHN2Zy" AllowScriptAccess="always"></embed>',  #61 (line in Coconut source)
        ""),  #62 (line in Coconut source)
    ("<IMG src=javascript:alert('XSS') />", "<img />"),  #64 (line in Coconut source)
    ("<a href='JavaScript:evil()' onclick='evil()'>x</a>", "<a>x</a>"),  #65 (line in Coconut source)
    ("<a href='HTTP://ok.com/\u00e9 x'>x</a>", '<a href="HTTP://ok.com/\u00e9 x">x</a>'),  #66 (line in Coconut source)
    ("<p style=''></p>", "<p></p>"), (  #67 (line in Coconut source)
        '<p style="letter-spacing:foo-bar;text-align:10million"></p>',  #69 (line in Coconut source)
        '<p style="letter-spacing:foo-bar;text-align:10million"></p>'), (  #70 (line in Coconut source)
        '<p style="letter-spacing:foo url();text-align:url(http://example.com)"></p>',  #73 (line in Coconut source)
        '<p style="letter-spacing:foo "></p>'),  #74 (line in Coconut source)
    ('<p style="anything:foo-bar;other-stuff:10million"></p>', "<p></p>"),  #76 (line in Coconut source)
    ('<p style="background:foo-bar;border:10million"></p>', "<p></p>"), (  #77 (line in Coconut source)
        '<p style="background:1;border-foo:10px"></p>',  #79 (line in Coconut source)
        '<p style="background:1;border-foo:10px"></p>')])  #80 (line in Coconut source)
@_coconut_lazy_annotated  #83 (line in Coconut source)
def test_sanitize(html: str, expected: str) -> None:  #83 (line in Coconut source)
    assert sanitize(html) == expected  #84 (line in Coconut source)
    assert sanitizeXSS(html) == expected  #85 (line in Coconut source)



@pytest.mark.parametrize("html, expected", [  #88 (line in Coconut source)
    (BIG, SAFE + '<div></div><img src="http://safe.com"></b>'),  #89 (line in Coconut source)
    ("<a>foo", "<a>foo</a>"),  #90 (line in Coconut source)
    ("<img><hr/>", "<img><hr />"),  #91 (line in Coconut source)
    ("<img></img>", "<img />"),  #92 (line in Coconut source)
    ("<i>hello<b>world</i>", "<i>hello<b>world<i></i></b></i>"),  #93 (line in Coconut source)
    ("</p>", "<p></p>")])  #94 (line in Coconut source)
@_coconut_lazy_annotated  #96 (line in Coconut source)
def test_sanitize_balance(html: str, expected: str) -> None:  #96 (line in Coconut source)
    assert sanitizeBalance(html) == expected  #97 (line in Coconut source)



def test_deeply_nested_html() -> None:  #100 (line in Coconut source)
    assert sanitizeBalance("<b>" * 20000) == "<b>" * 20000 + "</b>" * 20000  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deeply_nested_html)  #100 (line in Coconut source)


@pytest.mark.parametrize("html, expected", [  #104 (line in Coconut source)
    ("<p><custtag></custtag></p>", "<p><custtag></custtag></p>"),  #105 (line in Coconut source)
    ("<p><weird></weird></p>", "<p></p>"),  #106 (line in Coconut source)
    ('<p custattr="foo"></p>', '<p custattr="foo"></p>'),  #107 (line in Coconut source)
    ('<p weird="bar"></p>', "<p></p>")])  #108 (line in Coconut source)
@_coconut_lazy_annotated  #110 (line in Coconut source)
def test_custom_tags(html: str, expected: str) -> None:  #110 (line in Coconut source)
    custom = _coconut_lambda_partial(safeTagsCustom,  #111 (line in Coconut source)
        lambda name: name == "custtag" or safeTagName(name),  #112 (line in Coconut source)
        lambda attr: Just(attr) if attr[0] == "custattr" else sanitizeAttribute(attr))  #113 (line in Coconut source)
    assert filterTags(custom, html) == expected  #115 (line in Coconut source)



def test_custom_clearing() -> None:  #118 (line in Coconut source)
    assert filterTags(  #119 (line in Coconut source)
        _coconut_partial(clearTagsCustom, (_coconut_complex_partial(_coconut.operator.eq, {1: "b"}, 2, ()))), "<b>x<b>y</b></b><i>z</i>"  #120 (line in Coconut source)
        ) == "<b></b><i>z</i>"  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_custom_clearing)  #118 (line in Coconut source)


@pytest.mark.parametrize("uri, is_fine", [  #124 (line in Coconut source)
    ("relative/path?x#y", True),  #125 (line in Coconut source)
    ("https://x", True),  #126 (line in Coconut source)
    ("mailto:a@b", True),  #127 (line in Coconut source)
    ("javascript:x", False),  #128 (line in Coconut source)
    ("data:text/html,x", False),  #129 (line in Coconut source)
    ("http://[", False)])  #130 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
def test_sanitary_uris(uri: str, is_fine: bool) -> None:  #132 (line in Coconut source)
    assert sanitaryURI(uri) == is_fine  #133 (line in Coconut source)



@pytest.mark.parametrize("value, is_allowed", [  #136 (line in Coconut source)
    ("#abc", True),  #137 (line in Coconut source)
    ("#123", True),  #138 (line in Coconut source)
    ("#xyz", False),  #139 (line in Coconut source)
    ("abc", False),  #140 (line in Coconut source)
    ("123abc", False),  #141 (line in Coconut source)
    ("rgb(1,3,3)", True),  #142 (line in Coconut source)
    ("rgb(1%,3%,3%)", True),  #143 (line in Coconut source)
    ("rgb()", False),  #144 (line in Coconut source)
    ("10 px", True),  #145 (line in Coconut source)
    ("1.25em", True),  #146 (line in Coconut source)
    ("10 abc", False),  #147 (line in Coconut source)
    ("solid", True)])  #148 (line in Coconut source)
@_coconut_lazy_annotated  #150 (line in Coconut source)
def test_css_values(value: str, is_allowed: bool) -> None:  #150 (line in Coconut source)
    assert allowedCssAttributeValue(value) == is_allowed  #151 (line in Coconut source)



@pytest.mark.parametrize("css, expected", [  #154 (line in Coconut source)
    ("color: red; behavior: url(evil.htc)", "color:red"),  #155 (line in Coconut source)
    ("color: URL(x)red", "color:red"),  #156 (line in Coconut source)
    ("color: url (x", ""),  #157 (line in Coconut source)
    ("color: url url(x)", "color:url "),  #158 (line in Coconut source)
    ("color: uurl(x)rl(y)z", "color:z"),  #159 (line in Coconut source)
    ("color: u\\72l(x)", ""),  #160 (line in Coconut source)
    ("margin: 1px 2em auto; padding: evil", "margin:1px 2em auto"),  #161 (line in Coconut source)
    ("fill: x; : y; color:", "fill:x"),  #162 (line in Coconut source)
    ("}{", "")])  #163 (line in Coconut source)
@_coconut_lazy_annotated  #165 (line in Coconut source)
def test_css(css: str, expected: str) -> None:  #165 (line in Coconut source)
    assert sanitizeCSS(css) == expected  #166 (line in Coconut source)


# CSS:



def test_attributes() -> None:  #172 (line in Coconut source)
    both = Right([("foo", "bar"), ("baz", "bin")])  #173 (line in Coconut source)
    assert parseAttr("   foo   : bar   ") == Right(("foo", "bar"))  #174 (line in Coconut source)
    assert parseAttrs(" foo: bar ;  baz : bin  ") == both  #175 (line in Coconut source)
    assert parseAttrs(" foo: bar ;  baz : bin  ;") == both  #176 (line in Coconut source)
    assert parseAttrs(" foo: bar ; /* ignored */ baz : bin  ;") == both  #177 (line in Coconut source)
    assert parseAttrs("") == Right([])  #178 (line in Coconut source)
    assert (isinstance)(parseAttr("foo"), Left)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_attributes)  #172 (line in Coconut source)


def test_blocks() -> None:  #182 (line in Coconut source)
    css = (  #183 (line in Coconut source)
        "foo{fooK1:fooV1;/*ignored*/fooK2:fooV2               }\n\n/*ignored*/"  #184 (line in Coconut source)
        + "bar{barK1:barV1;/*ignored*/barK2:barV2               ;}\n\n/*ignored*/")  #185 (line in Coconut source)
    foo = ("foo", [("fooK1", "fooV1"), ("fooK2", "fooV2")])  #187 (line in Coconut source)
    bar = ("bar", [("barK1", "barV1"), ("barK2", "barV2")])  #188 (line in Coconut source)
    assert parseBlock(css) == Right(foo)  #189 (line in Coconut source)
    assert parseBlocks(css) == Right([foo, bar])  #190 (line in Coconut source)
    assert parseNestedBlocks(css) == Right([LeafBlock(foo), LeafBlock(bar)])  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_blocks)  #182 (line in Coconut source)


def test_media_queries() -> None:  #194 (line in Coconut source)
    css = (  #195 (line in Coconut source)
        "@media print {* {text-shadow: none !important; color: #000 !important; } "  #196 (line in Coconut source)
        + "a, a:visited { text-decoration: underline; }} b {}")  #197 (line in Coconut source)
    found = [  #199 (line in Coconut source)
        NestedBlock("@media print", [  #200 (line in Coconut source)
            LeafBlock(("*", [  #201 (line in Coconut source)
                ("text-shadow", "none !important"), ("color", "#000 !important")])),  #202 (line in Coconut source)
            LeafBlock(("a, a:visited", [("text-decoration", "underline"),]))]),  #204 (line in Coconut source)
        LeafBlock(("b", []))]  #206 (line in Coconut source)
    assert parseBlocks(css) == Right([])  #208 (line in Coconut source)
    assert parseNestedBlocks(css) == Right(found)  #209 (line in Coconut source)
    assert toLazyText(renderNestedBlocks(found)) == (  #210 (line in Coconut source)
        "@media print{*{text-shadow:none !important;color:#000 !important}"  #211 (line in Coconut source)
        + "a, a:visited{text-decoration:underline}}b{}")  #212 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_media_queries)  #194 (line in Coconut source)


def test_rendered_blocks_are_read_back() -> None:  #216 (line in Coconut source)
    word = (_coconut_op_U3c_U24_U3e)("".join, listOf1(elements("AZaz09-_")))  #217 (line in Coconut source)
    attr = word.__bind__(lambda a: word.__fmap__(lambda b: (a, b)))  #218 (line in Coconut source)
    block = word.__bind__(  #219 (line in Coconut source)
        lambda name: listOf1(attr).__fmap__(lambda attrs: (name, attrs)))  #220 (line in Coconut source)
    law = forAll(  #222 (line in Coconut source)
        listOf1(block),  #223 (line in Coconut source)
        lambda blocks: parseBlocks(toLazyText(renderBlocks(blocks))) == Right(blocks))  #224 (line in Coconut source)
    assert isSuccess(  #226 (line in Coconut source)
        unIO(quickCheckWithResult(stdArgs._replace(chatty=False, maxSuccess=30), law)))  #227 (line in Coconut source)


# E-mail addresses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_rendered_blocks_are_read_back)  #216 (line in Coconut source)


@pytest.mark.parametrize("part", range(4))  #234 (line in Coconut source)
@_coconut_lazy_annotated  #235 (line in Coconut source)
def test_email_examples(part: int) -> None:  #235 (line in Coconut source)
    examples = EXAMPLES[part::4]  #236 (line in Coconut source)
    assert [s for s, is_valid, _ in examples if isValid(s) != is_valid] == []  #237 (line in Coconut source)
    assert [  #238 (line in Coconut source)
        s  #239 (line in Coconut source)
        for s, _, why in examples  #240 (line in Coconut source)
        if why is not None and why not in T.cast(T.Any, validate(s)).x  #241 (line in Coconut source)
        ] == []  #242 (line in Coconut source)
    found = [T.cast(T.Any, emailAddress(s)).x for s, is_valid, _ in examples if is_valid]  #243 (line in Coconut source)
    assert [emailAddress(a.toByteString()) for a in found] == list(map(Just, found))  #244 (line in Coconut source)
    assert [read(show(a), EmailAddress) for a in found] == found  #245 (line in Coconut source)



def test_email_lengths() -> None:  #248 (line in Coconut source)
    domain = b".".join([b"x" * 9,] * 25)  #249 (line in Coconut source)
    assert [  #250 (line in Coconut source)
        isValid(s)  #251 (line in Coconut source)
        for s in (  #252 (line in Coconut source)
            b"1234@" + domain,  #253 (line in Coconut source)
            b"1234@" + domain + b".",  #254 (line in Coconut source)
            b"12345@" + domain,  #255 (line in Coconut source)
            b"x" * 64 + b"@x",  #256 (line in Coconut source)
            b"x" * 65 + b"@x")  #257 (line in Coconut source)
        ] == [True, True, False, True, False]  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_email_lengths)  #248 (line in Coconut source)


def test_emails() -> None:  #262 (line in Coconut source)
    assert canonicalizeEmail("foo@bar.com.") == Just(b"foo@bar.com")  #263 (line in Coconut source)
    assert canonicalizeEmail("spaces. are. allowed@example.com") == Just(  #264 (line in Coconut source)
        b"spaces.are.allowed@example.com")  #265 (line in Coconut source)
    assert canonicalizeEmail("no") == nothing  #267 (line in Coconut source)
    assert (isinstance)(validate("not.good"), Left)  #268 (line in Coconut source)
    address = unsafeEmailAddress(b"local", b"domain.com")  #269 (line in Coconut source)
    assert (localPart(address), domainPart(address)) == (b"local", b"domain.com")  #270 (line in Coconut source)
    assert show(address) == show(toByteString(address)) == '"local@domain.com"'  #271 (line in Coconut source)
    assert str(address) == "local@domain.com"  #272 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_emails)  #262 (line in Coconut source)
