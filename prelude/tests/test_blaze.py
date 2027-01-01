#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe16722fa

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_blaze.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Tests for Text.Blaze (mostly blaze-markup's and blaze-html's own, in Haskell).
"""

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



if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)

import pytest  #7 (line in Coconut source)

from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mconcat  #9 (line in Coconut source)
from prelude.base.classes import mempty  #9 (line in Coconut source)
from prelude.base.classes import seqM  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.foldable import mapM_  #12 (line in Coconut source)
from prelude.base.foldable import sequence_  #12 (line in Coconut source)
from prelude.base.io import unIO  #13 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #14 (line in Coconut source)
from prelude.Data.IORef import newIORef  #14 (line in Coconut source)
from prelude.Data.IORef import readIORef  #14 (line in Coconut source)
from prelude.Test.QuickCheck import isSuccess  #15 (line in Coconut source)
from prelude.Test.QuickCheck import quickCheckWithResult  #15 (line in Coconut source)
from prelude.Test.QuickCheck import stdArgs  #15 (line in Coconut source)
from prelude.Text.Blaze.Html import Html  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import contents  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import customAttribute  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import dataAttribute  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedToHtml  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import preEscapedToValue  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import string  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import stringComment  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import toValue  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import unsafeByteString  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import _coconut_op_U21  #16 (line in Coconut source)
from prelude.Text.Blaze.Html import _coconut_op_U21_U3f  #16 (line in Coconut source)
import prelude.Text.Blaze.Html.Renderer.Pretty as Pretty  #31 (line in Coconut source)
import prelude.Text.Blaze.Html.Renderer.String as String  #32 (line in Coconut source)
import prelude.Text.Blaze.Html.Renderer.Text as Text  #33 (line in Coconut source)
import prelude.Text.Blaze.Html.Renderer.Utf8 as Utf8  #34 (line in Coconut source)
import prelude.Text.Blaze.Html4.Strict as Html4  #35 (line in Coconut source)
import prelude.Text.Blaze.Html5 as H  #36 (line in Coconut source)
import prelude.Text.Blaze.Html5.Attributes as A  #37 (line in Coconut source)
import prelude.Text.Blaze.XHtml1.Transitional as XHtml1  #38 (line in Coconut source)
import prelude.Text.Blaze.XHtml5 as X  #39 (line in Coconut source)
from prelude.Text.Blaze.Internal import customLeaf  #40 (line in Coconut source)
from prelude.Text.Blaze.Internal import customParent  #40 (line in Coconut source)
from prelude.Text.Blaze.Internal import external  #40 (line in Coconut source)
from prelude.Text.Blaze.Internal import null  #40 (line in Coconut source)
from prelude.tests.helpers import raised  #46 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def _law(prop: T.Any) -> bool:  #49 (line in Coconut source)
    return _coconut_tail_call_of(isSuccess)(unIO(quickCheckWithResult(stdArgs._replace(chatty=False), prop)))  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_law)  #49 (line in Coconut source)


@do  #53 (line in Coconut source)
@_coconut_lazy_annotated  #54 (line in Coconut source)
async def _conditional() -> Html:  #54 (line in Coconut source)
    await ((_coconut_op_U21_U3f)(H.p, (4 > 1, A.class_("foo"))))("Hello")  #55 (line in Coconut source)
    return ((_coconut_op_U21_U3f)((_coconut_op_U21_U3f)(H.p, (False, A.class_("bar"))), (True, A.id("2nd"))))("World")  #56 (line in Coconut source)



@do  #59 (line in Coconut source)
@_coconut_lazy_annotated  #60 (line in Coconut source)
async def _divided() -> Html:  #60 (line in Coconut source)
    await H.p("banana")  #61 (line in Coconut source)
    return H.span("banana")  #62 (line in Coconut source)



CASES: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, T.Any])] = [(  #65 (line in Coconut source)
        '<div id="foo"><p>banana</p><span>banana</span></div>',  #67 (line in Coconut source)
        ((_coconut_op_U21)(H.div, A.id("foo")))(_divided())), (  #68 (line in Coconut source)
        '<div id="foo"><p>banana</p><span>banana</span></div>',  #71 (line in Coconut source)
        H.div(A.id("foo"), H.p("banana"), H.span("banana"))),  #72 (line in Coconut source)
    ('<img src="foo.png" alt="bar">', (_coconut_op_U21)((_coconut_op_U21)(H.img, A.src("foo.png")), A.alt("bar"))),  #74 (line in Coconut source)
    ("&quot;&amp;&quot;", toHtml('"&"')),  #75 (line in Coconut source)
    ("&lt;img&gt;", toHtml("<img>")),  #76 (line in Coconut source)
    ("&quot;&#39;&quot;", toHtml("\"'\"")),  #77 (line in Coconut source)
    ('<img src="&amp;">', (_coconut_op_U21)(H.img, A.src("&"))),  #78 (line in Coconut source)
    ("<u>hello</u>", H.u("hello")),  #79 (line in Coconut source)
    ("<3 Haskell", preEscapedToHtml("<3 Haskell")), (  #80 (line in Coconut source)
        """<p class="'&!;">bad</p>""",  #82 (line in Coconut source)
        ((_coconut_op_U21)(H.p, A.class_(preEscapedToValue("'&!;"))))("bad")),  #83 (line in Coconut source)
    ('<span id="&amp;">λ</span>', ((_coconut_op_U21)(H.span, A.id("&")))("λ")),  #85 (line in Coconut source)
    ("$6, €7.01, £75", toHtml("$6, €7.01, £75")), (  #86 (line in Coconut source)
        "<li>4</li><li>5</li><li>6</li>",  #88 (line in Coconut source)
        mapM_(H.li, [4, 5, 6])),  #89 (line in Coconut source)
    ("<br><img><area>", sequence_([H.br, H.img, H.area])), (  #91 (line in Coconut source)
        '<p data-foo="bar">A paragraph</p>',  #93 (line in Coconut source)
        ((_coconut_op_U21)(H.p, dataAttribute("foo", "bar")))("A paragraph")),  #94 (line in Coconut source)
    ("<p>Hello</p>", ((_coconut_op_U21)(H.p, A.id("x").__mempty__()))("Hello")), (  #96 (line in Coconut source)
        '<img src="foo.png" alt="foo">', (_coconut_op_U21)(  #98 (line in Coconut source)
        H.img, ((mappend)(A.src("foo.png"), A.alt("foo"))))),  #99 (line in Coconut source)
    ("12345678910", mconcat(list(map(toHtml, range(1, 11))))), (  #101 (line in Coconut source)
        '<img src="funny-picture-4.png">', (_coconut_op_U21)(  #103 (line in Coconut source)
        H.img, A.src((mappend)((mappend)(toValue("funny-picture-"), toValue(4)), ".png")))),  #104 (line in Coconut source)
    ("<p>A paragraph</p>", customParent("p", "A paragraph")),  #106 (line in Coconut source)
    ('<img src="foo.png">', (_coconut_op_U21)(customLeaf("img", False), A.src("foo.png"))),  #107 (line in Coconut source)
    ("<img />", customLeaf("img", True)), (  #108 (line in Coconut source)
        '<p dojoType="select">A paragraph</p>',  #110 (line in Coconut source)
        ((_coconut_op_U21)(H.p, customAttribute("dojoType", "select")))("A paragraph")),  #111 (line in Coconut source)
    ('<p class="foo">Hello</p><p id="2nd">World</p>', _conditional()),  #113 (line in Coconut source)
    ("<script>1 < 2 && '3'</script>", H.script("1 < 2 && '3'")),  #114 (line in Coconut source)
    ("<script></script>", H.script("</script>")),  #115 (line in Coconut source)
    ("<br /><hr>", (mappend)(X.br, H.hr)),  #116 (line in Coconut source)
    ("<br /><center>x</center>", (mappend)(XHtml1.br, XHtml1.center("x"))),  #117 (line in Coconut source)
    ("True1.0e-2", toHtml((list)((map)(toHtml, [True, 1.0e-2]))))]  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)


@pytest.mark.parametrize("i", range(len(CASES)))  #122 (line in Coconut source)
@_coconut_lazy_annotated  #123 (line in Coconut source)
def test_rendering(i: int) -> None:  #123 (line in Coconut source)
    expected, html = CASES[i]  #124 (line in Coconut source)
    assert Text.renderHtml(html) == expected  #125 (line in Coconut source)
    assert Utf8.renderHtml(html) == expected.encode()  #126 (line in Coconut source)
    assert String.renderHtml(html) == expected  #127 (line in Coconut source)



def test_contents_and_null() -> None:  #130 (line in Coconut source)
    html = H.div(  #131 (line in Coconut source)
        ((_coconut_op_U21)(H.p, A.id("para")))("Hello "),  #132 (line in Coconut source)
        stringComment("Test test"), (_coconut_op_U21)(  #133 (line in Coconut source)
        H.img, A.name("An image")),  #134 (line in Coconut source)
        H.p("World!"))  #135 (line in Coconut source)
    assert Text.renderHtml(contents(html)) == "Hello World!"  #137 (line in Coconut source)
    assert null((seqM)((seqM)(toHtml(""), toHtml("")), mempty))  #138 (line in Coconut source)
    assert not null((mappend)((mappend)(toHtml(""), toHtml("")), H.p("a")))  #139 (line in Coconut source)
    commented = H.div("Hello ", stringComment("Test"), " World!")  #140 (line in Coconut source)
    assert Text.renderHtml(commented) == "<div>Hello <!-- Test --> World!</div>"  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_contents_and_null)  #130 (line in Coconut source)


def test_bytes() -> None:  #144 (line in Coconut source)
    euro = unsafeByteString("€<".encode())  #145 (line in Coconut source)
    assert Text.renderHtml(euro) == "€<"  #146 (line in Coconut source)
    assert String.renderHtml(euro) == "â\x82¬<"  #147 (line in Coconut source)
    assert Utf8.renderHtml(unsafeByteString(b"\xff\x00")) == b"\xff\x00"  #148 (line in Coconut source)
    assert Text.renderHtmlWith(const(""), H.p(euro)) == "<p></p>"  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytes)  #144 (line in Coconut source)


def test_pretty() -> None:  #152 (line in Coconut source)
    html = H.ul(A.class_("x"), H.li("one"), H.li(H.br, stringComment("c")))  #153 (line in Coconut source)
    assert Pretty.renderHtml(html) == """<ul class="x">
    <li>
        one
    </li>
    <li>
        <br>
        <!-- c -->
    </li>
</ul>
"""  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pretty)  #152 (line in Coconut source)


def test_document() -> None:  #166 (line in Coconut source)
    page = H.docTypeHtml(H.head(H.title("T")), H.body("B"))  #167 (line in Coconut source)
    assert Text.renderHtml(page) == (  #168 (line in Coconut source)
        "<!DOCTYPE HTML>\n<html><head><title>T</title></head><body>B</body></html>")  #169 (line in Coconut source)
    assert Text.renderHtml(Html4.docType) == (  #171 (line in Coconut source)
        '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN"\n'  #172 (line in Coconut source)
        + '    "http://www.w3.org/TR/html4/strict.dtd">\n')  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_document)  #166 (line in Coconut source)


def test_long_markup() -> None:  #177 (line in Coconut source)
    row = H.tr(H.td("x"))  #178 (line in Coconut source)
    table = H.table(*[row for _ in range(20000)])  #179 (line in Coconut source)
    assert len(Text.renderHtml(table)) == 20000 * 19 + 15  #180 (line in Coconut source)
    assert len(Text.renderHtml(mapM_(H.li, range(10000)))) == 128890  #181 (line in Coconut source)
    assert (len)((Text.renderHtml)(contents(table))) == 20000  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_long_markup)  #177 (line in Coconut source)


def test_errors() -> None:  #185 (line in Coconut source)
    assert "ToMarkup" in str(raised(lambda: H.p(None)))  #186 (line in Coconut source)
    assert "ToMarkup" in str(raised(lambda: toHtml(Just(1))))  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #185 (line in Coconut source)


def test_laws() -> None:  #190 (line in Coconut source)
    def escapes(s: str) -> bool:  #191 (line in Coconut source)
        return not any((c in Text.renderHtml(string(s)) for c in "\"'<>"))  #192 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(escapes, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #191 (line in Coconut source)


    def ends_nothing(s: str) -> bool:  #194 (line in Coconut source)
        return "</" not in Text.renderHtml(external(string(s)))  #195 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ends_nothing, None, lambda: {"str": lambda: str, "bool": lambda: bool})  #194 (line in Coconut source)


    def keeps_bytes(b: bytes) -> bool:  #197 (line in Coconut source)
        return Utf8.renderHtml(unsafeByteString(b)) == b  #197 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(keeps_bytes, None, lambda: {"bytes": lambda: bytes, "bool": lambda: bool})  #197 (line in Coconut source)


    assert _law(escapes)  #199 (line in Coconut source)
    assert _law(ends_nothing)  #200 (line in Coconut source)
    assert _law(keeps_bytes)  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_laws)  #190 (line in Coconut source)


def test_send() -> None:  #204 (line in Coconut source)
    sent = unIO(newIORef([]))  #205 (line in Coconut source)
    unIO(Utf8.renderHtmlToByteStringIO(lambda b: modifyIORef(sent, (_coconut_complex_partial(_coconut.operator.add, {1: [b,]}, 2, ()))), H.p("x")))  #206 (line in Coconut source)
    assert unIO(readIORef(sent)) == [b"<p>x</p>",]  #207 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_send)  #204 (line in Coconut source)
