#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe81ddd08

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../prelude-source/tests/test_yesod_test.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for prelude.Yesod.Test."""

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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


if TYPE_CHECKING:  #3 (line in Coconut source)
    import typing as T  #3 (line in Coconut source)
else:  #3 (line in Coconut source)
    try:  #3 (line in Coconut source)
        T = _coconut.typing  #3 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #3 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #3 (line in Coconut source)

import pytest  #5 (line in Coconut source)

from prelude.base.do_notation import do  #7 (line in Coconut source)
from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.io import unIO  #8 (line in Coconut source)
from prelude.base.classes import liftA2  #9 (line in Coconut source)
from prelude.base.classes import mappend  #9 (line in Coconut source)
from prelude.base.classes import mconcat  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import error  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.RWS import RWST  #14 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #15 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #16 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #17 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import status201  #18 (line in Coconut source)
from prelude.Network.HTTP.Types import status301  #18 (line in Coconut source)
from prelude.Network.HTTP.Types import status303  #18 (line in Coconut source)
from prelude.Network.HTTP.Types import status415  #18 (line in Coconut source)
from prelude.Network.HTTP.Types import status418  #18 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #25 (line in Coconut source)
from prelude.Test.Hspec.Core.Runner import runSpec  #26 (line in Coconut source)
from prelude.Test.HUnit import HUnitFailure  #27 (line in Coconut source)
from prelude.tests.helpers import raised  #28 (line in Coconut source)
from prelude.tests.yesod_helpers import Keyed  #29 (line in Coconut source)
from prelude.Text.Blaze.Html import toHtml  #30 (line in Coconut source)
from prelude.Text.Blaze.Html.Renderer.Text import renderHtml  #31 (line in Coconut source)
from prelude.Text.HTML.DOM import parseLT  #32 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #33 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Core")  # NOQA (used by the sites)  #34 (line in Coconut source)
from prelude.Yesod.Core import *  # NOQA (used by the sites)  #34 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (used by the sites)  #34 (line in Coconut source)
from prelude.Yesod.Core.Handler import getYesod  #35 (line in Coconut source)
_coconut_star_import_1 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Form")  # NOQA (used by the sites)  #36 (line in Coconut source)
from prelude.Yesod.Form import *  # NOQA (used by the sites)  #36 (line in Coconut source)
_coconut_star_import_1.finish()  # NOQA (used by the sites)  #36 (line in Coconut source)
_coconut_star_import_2 = _coconut_star_import(_coconut.globals(), "prelude.Yesod.Test")  # NOQA (all of it is tested)  #37 (line in Coconut source)
from prelude.Yesod.Test import *  # NOQA (all of it is tested)  #37 (line in Coconut source)
_coconut_star_import_2.finish()  # NOQA (all of it is tested)  #37 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByAttrContains  #38 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByAttrEquals  #38 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByAttrExists  #38 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByClass  #38 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ById  #38 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import ByTagName  #38 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import DeepChildren  #38 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import DirectChildren  #38 (line in Coconut source)
from prelude.Yesod.Test.CssQuery import parseQuery  #38 (line in Coconut source)
from prelude.Yesod.Test.Internal import contentTypeHeaderIsUtf8  #49 (line in Coconut source)
from prelude.Yesod.Test.Internal import getBodyTextPreview  #49 (line in Coconut source)
from prelude.Yesod.Test.TransversingCSS import findAttributeBySelector  #50 (line in Coconut source)
from prelude.Yesod.Test.TransversingCSS import findBySelector  #50 (line in Coconut source)

# CSS selectors:


@pytest.mark.parametrize("query, expected", [  #55 (line in Coconut source)
    ("strong", [[DeepChildren([ByTagName("strong"),]),],]), (  #56 (line in Coconut source)
        "strong > i",  #58 (line in Coconut source)
        [[DeepChildren([ByTagName("strong"),]), DirectChildren([ByTagName("i"),])],]), (  #59 (line in Coconut source)
        " strong.bar, #foo", [  #62 (line in Coconut source)
            [DeepChildren([ByTagName("strong"), ByClass("bar")]),],  #64 (line in Coconut source)
            [DeepChildren([ById("foo"),]),]]), (  #65 (line in Coconut source)
        "[a][b=c d][e*='f]']", [[  #69 (line in Coconut source)
                DeepChildren([  #72 (line in Coconut source)
                        ByAttrExists("a"),  #74 (line in Coconut source)
                        ByAttrEquals("b", "c d"),  #75 (line in Coconut source)
                        ByAttrContains("e", "f]")]),],])])  #76 (line in Coconut source)
@_coconut_lazy_annotated  #83 (line in Coconut source)
def test_queries(query: str, expected: T.Any) -> None:  #83 (line in Coconut source)
    assert parseQuery(query) == Right(expected)  #84 (line in Coconut source)



def test_queries_that_are_not_understood() -> None:  #87 (line in Coconut source)
    assert (isinstance)(parseQuery("a:hover"), Left)  #88 (line in Coconut source)
    assert (isinstance)(findBySelector(b"<p>", "p >"), Left)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_queries_that_are_not_understood)  #87 (line in Coconut source)


@pytest.mark.parametrize("html, query, expected", [(  #92 (line in Coconut source)
        "<html><head><title>foo</title></head><body><p>Hello World</p></body></html>",  #94 (line in Coconut source)
        "body > p",  #95 (line in Coconut source)
        ["<p>Hello World</p>",]), (  #96 (line in Coconut source)
        "<html><body><br><p>Hello World</p></body></html>",  #99 (line in Coconut source)
        "body > p",  #100 (line in Coconut source)
        ["<p>Hello World</p>",]), (  #101 (line in Coconut source)
        "<input name='_token' type='hidden' value='foo'><form class='foo'><input name='_token' type='hidden' value='bar'></form>",  #104 (line in Coconut source)
        "form.foo input[name=_token][type=hidden][value]",  #105 (line in Coconut source)
        ['<input name="_token" type="hidden" value="bar" />',]),  #106 (line in Coconut source)
    ("<html><p><b><i><u>hello</u></i></b></p></html>", "p > b u", ["<u>hello</u>",]), (  #108 (line in Coconut source)
        "<html><p class='foo-bar'><b><u>hello</u></b></p></html>",  #110 (line in Coconut source)
        "p.foo-bar u",  #111 (line in Coconut source)
        ["<u>hello</u>",]),  #112 (line in Coconut source)
    ("<html><p><b><i>hello</i></b></p></html>", "p i", ["<i>hello</i>",]), (  #114 (line in Coconut source)
        "<html><p><i>a</i><b><i>b</i></b></p></html>",  #116 (line in Coconut source)
        "p > i, b",  #117 (line in Coconut source)
        ["<i>a</i>", "<b><i>b</i></b>"]), (  #118 (line in Coconut source)
        "<p id=ab>1</p><p id=cb>2</p>",  #121 (line in Coconut source)
        "[id$=b]",  #122 (line in Coconut source)
        ['<p id="ab">1</p>', '<p id="cb">2</p>']),  #123 (line in Coconut source)
    ("<p id=ab>1</p><p id=cb>2</p>", "[id^=a]", ['<p id="ab">1</p>',])])  #125 (line in Coconut source)
@_coconut_lazy_annotated  #127 (line in Coconut source)
def test_finding_by_selector(html: str, query: str, expected: _coconut.typing.Sequence[str]) -> None:  #127 (line in Coconut source)
    assert findBySelector(html.encode(), query) == Right(expected)  #128 (line in Coconut source)



def test_attributes_by_selector() -> None:  #131 (line in Coconut source)
    found = findAttributeBySelector(b"<a href=x>1</a><a>2</a>", "a", "href")  #132 (line in Coconut source)
    assert found == Right([["x",], []])  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_attributes_by_selector)  #131 (line in Coconut source)


def test_documents_as_html() -> None:  #136 (line in Coconut source)
    page = "<p>a &lt; b<br />c</p><script>1 < 2</script>"  #137 (line in Coconut source)
    shown = renderHtml(toHtml(parseLT(f"<html><body>{page}</body></html>")))  #138 (line in Coconut source)
    assert shown == f"<!DOCTYPE HTML>\n<html><body>{page}</body></html>", TYPE_CHECKING or _coconut_assert_msg('shown == f"<!DOCTYPE HTML>\\n<html><body>{page}</body></html>"', 'shown', shown)  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_documents_as_html)  #136 (line in Coconut source)


def test_bodies_that_are_text() -> None:  #142 (line in Coconut source)
    kinds = [  #143 (line in Coconut source)
        b"application/custom; charset=UTF-8",  #144 (line in Coconut source)
        b"application/custom; charset=us-ascii",  #145 (line in Coconut source)
        b"text/html",  #146 (line in Coconut source)
        b"application/json",  #147 (line in Coconut source)
        b"image/gif",  #148 (line in Coconut source)
        b"application/pdf"]  #149 (line in Coconut source)
    assert list(map(contentTypeHeaderIsUtf8, kinds)) == [True,] * 4 + [False,] * 2  #151 (line in Coconut source)
    assert getBodyTextPreview(b"x" * 2000).startswith("x" * 1024 + "... (use")  #152 (line in Coconut source)


# Pages to test:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bodies_that_are_text)  #142 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _text(s: str) -> LiteApp:  #158 (line in Coconut source)
    return _coconut_tail_call_of(dispatchTo)(HandlerFor.__pure__(toTypedContent(s)))  #158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text)  #158 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _html(s: str) -> LiteApp:  #161 (line in Coconut source)
    return _coconut_tail_call_of(_text)(s)  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_html)  #161 (line in Coconut source)


HELLO = (  #164 (line in Coconut source)
    "<html><head><title>Hello</title></head><body><p>Hello World</p>"  #165 (line in Coconut source)
    + "<p>Hello Moon and <span>O'Kon</span></p></body></html>")  #166 (line in Coconut source)


@do  #170 (line in Coconut source)
@_coconut_lazy_annotated  #171 (line in Coconut source)
async def _home() -> LiteHandler[str]:  #171 (line in Coconut source)
    foo = await lookupGetParam("foo")  #172 (line in Coconut source)
    return pure(maybe("Hello world!", (_coconut_left_section(_coconut.operator.add, "foo=")), foo))  #173 (line in Coconut source)



@do  #176 (line in Coconut source)
@_coconut_lazy_annotated  #177 (line in Coconut source)
async def _post_page() -> LiteHandler[str]:  #177 (line in Coconut source)
    foo = await lookupPostParam("foo")  #178 (line in Coconut source)
    return pure(fromMaybe("", foo)) if (isinstance)(foo, Just) else error("No foo")  #179 (line in Coconut source)



@_coconut_tco  #182 (line in Coconut source)
def _form_page(form: T.Any) -> LiteApp:  #182 (line in Coconut source)
    @do  #183 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"LiteHandler": lambda: not TYPE_CHECKING and LiteHandler, "Html": lambda: not TYPE_CHECKING and Html})  #184 (line in Coconut source)
    async def page() -> LiteHandler[Html]:  #184 (line in Coconut source)
        (found, widget), _enctype = await runFormPost(_coconut_partial(renderDivs, form))  #185 (line in Coconut source)
        _coconut_case_match_to_0 = found  #186 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #187 (line in Coconut source)
        if TYPE_CHECKING:  #187 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #187 (line in Coconut source)
            text = _coconut.unmatched  #187 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FormSuccess if TYPE_CHECKING or _coconut_type(FormSuccess) is _coconut_type else _coconut_checkable(FormSuccess)):  #187 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, FormSuccess, 'FormSuccess', 1)  # type: _coconut_matched_fields  #187 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #187 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_temp_0[0]  #187 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2):  #187 (line in Coconut source)
                    _coconut_match_set_name_text = _coconut_match_temp_1[0]  #187 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #187 (line in Coconut source)
        if _coconut_case_match_check_0:  #187 (line in Coconut source)
            text = _coconut_match_set_name_text  #187 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #187 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case FormSuccess((text, _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #187 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #187 (line in Coconut source)
            return pure(toHtml(text))  #187 (line in Coconut source)
        return defaultLayout(widget)  #188 (line in Coconut source)


    return _coconut_tail_call_of(dispatchTo)(page())  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_page)  #182 (line in Coconut source)


AFORM = liftA2(  #193 (line in Coconut source)
    (_coconut_comma_op),  #194 (line in Coconut source)
    areqMsg(textField, "Some Label", "Missing Label"),  #195 (line in Coconut source)
    areq(fileField, "Some File"))  #196 (line in Coconut source)


@do  #200 (line in Coconut source)
@_coconut_lazy_annotated  #201 (line in Coconut source)
async def _wform() -> WForm[T.Any, FormResult[T.Any]]:  #201 (line in Coconut source)
    text = await wreqMsg(textField, "Some WLabel", "Missing WLabel")  #202 (line in Coconut source)
    file = await wreq(fileField, "Some WFile")  #203 (line in Coconut source)
    return RWST.__pure__(liftA2((_coconut_comma_op), text, file))  #204 (line in Coconut source)



@_coconut_tco  #207 (line in Coconut source)
def _selection(name: str, field: Field[T.Any, T.Any]) -> LiteApp:  #207 (line in Coconut source)
    @do  #208 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"LiteHandler": lambda: not TYPE_CHECKING and LiteHandler, "Html": lambda: not TYPE_CHECKING and Html})  #209 (line in Coconut source)
    async def page() -> LiteHandler[Html]:  #209 (line in Coconut source)
        (found, widget), _enctype = await runFormPost(_coconut_partial(renderDivs, areq(field, name)))  #210 (line in Coconut source)
        return defaultLayout(mappend(  #211 (line in Coconut source)
            widget,  #212 (line in Coconut source)
            toWidget(  #213 (line in Coconut source)
                toHtml(f"chose {found.result}" if (isinstance)(found, FormSuccess) else ""))))  #214 (line in Coconut source)


    return _coconut_tail_call_of(dispatchTo)(page())  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_selection)  #207 (line in Coconut source)


COLORS = [("Red", "r"), ("Blue", "b"), ("Gray", "g")]  #221 (line in Coconut source)


@do  #224 (line in Coconut source)
@_coconut_lazy_annotated  #225 (line in Coconut source)
async def _check_type() -> LiteHandler[Unit]:  #225 (line in Coconut source)
    headers = dict((await waiRequest).requestHeaders)  #226 (line in Coconut source)
    same = headers.get(mk(b"Content-Type")) == headers.get(mk(b"Expected-Content-Type"))  #227 (line in Coconut source)
    return pure(()) if same else sendResponseStatus(status415, "")  #228 (line in Coconut source)



@do  #231 (line in Coconut source)
@_coconut_lazy_annotated  #232 (line in Coconut source)
async def _check_auth() -> LiteHandler[Unit]:  #232 (line in Coconut source)
    auth = await lookupBasicAuth  #233 (line in Coconut source)
    return pure(()) if auth == Just(("Aladdin", "OpenSesame")) else permissionDenied("")  #234 (line in Coconut source)



@_coconut_tco  #237 (line in Coconut source)
def _hobby(label: str, extra: str="") -> LiteApp:  #237 (line in Coconut source)
    return _coconut_tail_call_of(_html)(  #237 (line in Coconut source)
        f"<html><label for='hobby'>{label}</label><input type='text' name='hobby' id='hobby'>"  #238 (line in Coconut source)
        + extra + "</html>")  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hobby)  #237 (line in Coconut source)


_ANOTHER = "<label for='hobby2'>XXhobby2XX</label><input name='hobby2' id='hobby2'>"  #243 (line in Coconut source)

PAGES = liteApp(  #245 (line in Coconut source)
    onStatic("dynamic1", withDynamic(str, lambda x: dispatchTo(pure(x)))),  #246 (line in Coconut source)
    onStatic("dynamic2", onStatic("שלום", dispatchTo(waiRequest.__fmap__(  #247 (line in Coconut source)
        lambda req: req.pathInfo[1])))),  #248 (line in Coconut source)
    onStatic("post", dispatchTo(_post_page())),  #250 (line in Coconut source)
    onStatic("query", dispatchTo(waiRequest.__fmap__(  #251 (line in Coconut source)
        lambda req: req.rawQueryString.decode().lstrip("?")))),  #252 (line in Coconut source)
    onStatic("redirect301", dispatchTo(redirectWith(status301, "/redirectTarget"))),  #254 (line in Coconut source)
    onStatic("redirect303", dispatchTo(redirectWith(status303, "/redirectTarget"))),  #255 (line in Coconut source)
    onStatic("redirectTarget", _text("we have been successfully redirected")),  #256 (line in Coconut source)
    onStatic("form", _form_page(AFORM)),  #257 (line in Coconut source)
    onStatic("wform", _form_page(wFormToAForm(_wform()))),  #258 (line in Coconut source)
    onStatic("html", _html(HELLO)),  #259 (line in Coconut source)
    onStatic(  #260 (line in Coconut source)
        "link", _html('<html><body><a href="/html" id="thelink">Link!</a></body></html>')),  #261 (line in Coconut source)
    onStatic("labels", _html(  #263 (line in Coconut source)
        "<html><label><input type='checkbox' name='fooname' value='v'>Foo Bar</label></html>")),  #264 (line in Coconut source)
    onStatic("label", _hobby("XXXhobbyXXX")),  #266 (line in Coconut source)
    onStatic("label-exact", _hobby("hobby", _ANOTHER)),  #267 (line in Coconut source)
    onStatic("label-prefix", _hobby("hobbyXXX", _ANOTHER)),  #268 (line in Coconut source)
    onStatic("label-suffix", _hobby("XXXhobby", _ANOTHER)),  #269 (line in Coconut source)
    onStatic("label-two", _hobby("hobby", _ANOTHER)),  #270 (line in Coconut source)
    onStatic("label-selector", _html(  #271 (line in Coconut source)
        "<html><div><label for='h1'>hobby</label><input name='h1' id='h1'></div>"  #272 (line in Coconut source)
        + "<div id='box'><label for='h'>hobby</label><input name='hobby' id='h'></div></html>")),  #273 (line in Coconut source)
    onStatic("check-hobby", dispatchTo(  #275 (line in Coconut source)
        lookupPostParam("hobby").__fmap__(lambda x: fromMaybe("No hobby", x)))),  #276 (line in Coconut source)
    onStatic("radio", _selection("Color", radioFieldList(COLORS))),  #278 (line in Coconut source)
    onStatic("checkboxes", _selection("Colors", checkboxesFieldList(COLORS))),  #279 (line in Coconut source)
    onStatic("select", _selection("Color", selectFieldList(COLORS))),  #280 (line in Coconut source)
    onStatic("type", dispatchTo(_check_type())),  #281 (line in Coconut source)
    onStatic("auth", dispatchTo(_check_auth())),  #282 (line in Coconut source)
    onStatic("json", dispatchTo(pure(array([1,])))),  #283 (line in Coconut source)
    onStatic("json-as-text", _text("[1]")),  #284 (line in Coconut source)
    dispatchTo(_home()))  #285 (line in Coconut source)


class Lite(_coconut.NamedTuple("Lite", [("pages", 'LiteApp')]), Keyed, Yesod):  #289 (line in Coconut source)
    """LiteApp, without a log or a file for its key."""  #290 (line in Coconut source)
    __slots__ = ()  #289 (line in Coconut source)
    _coconut_is_data = True  #289 (line in Coconut source)
    __match_args__ = ('pages',)  #289 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #289 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #289 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #289 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #289 (line in Coconut source)
    def __eq__(self, other):  #289 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #289 (line in Coconut source)
    def __hash__(self):  #289 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #289 (line in Coconut source)
    if not TYPE_CHECKING:  #289 (line in Coconut source)
        pages: LiteApp  #289 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #289 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #289 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #289 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #289 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #289 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (pages,) = _coconut.data_field_getters(1)  #289 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #289 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #289 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #289 (line in Coconut source)
        __iter_getitem__ = None  #289 (line in Coconut source)
    __routeType__ = LiteAppRoute  #291 (line in Coconut source)

    @_coconut_tco  #293 (line in Coconut source)
    def __yesodDispatch__(self, env: T.Any) -> T.Any:  #293 (line in Coconut source)
        return _coconut_tail_call_of(self.pages.__yesodDispatch__)(env)  #293 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('pages',))  #293 (line in Coconut source)

LITE = Lite(PAGES)  #296 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def run(site: T.Any, *examples: YesodExample[T.Any]) -> T.Any:  #299 (line in Coconut source)
    """Runs the things to do one after another, and gives the last one's result."""  #300 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(runYesodExample(testApp(site), _last(examples)))  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(run)  #299 (line in Coconut source)


@do  #304 (line in Coconut source)
@_coconut_lazy_annotated  #305 (line in Coconut source)
async def _last(examples: _coconut.typing.Sequence[YesodExample[T.Any]]) -> YesodExample[T.Any]:  #305 (line in Coconut source)
    await do_(*examples[:-1])  #306 (line in Coconut source)
    return examples[-1]  #307 (line in Coconut source)



@_coconut_tco  #310 (line in Coconut source)
def failure(site: T.Any, *examples: YesodExample[T.Any]) -> str:  #310 (line in Coconut source)
    """What's wrong, which has to be something."""  #311 (line in Coconut source)
    exc = raised(lambda: run(site, *examples))  #312 (line in Coconut source)
    assert (isinstance)(exc, HUnitFailure)  #313 (line in Coconut source)
    return _coconut_tail_call_of(str)(exc)  #314 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(failure)  #310 (line in Coconut source)


def test_pages() -> None:  #320 (line in Coconut source)
    run(LITE, get("/"), statusIs(200), bodyEquals("Hello world!"))  #321 (line in Coconut source)
    run(LITE, get((LiteAppRoute([]), [("foo", "bar"),])), bodyEquals("foo=bar"))  #322 (line in Coconut source)
    run(LITE, post("/post"), statusIs(500))  #323 (line in Coconut source)
    run(LITE, performMethod(b"DELETE", "/"), statusIs(200))  #324 (line in Coconut source)
    run(LITE, get("http://localhost:3000/html"), bodyContains("Moon"))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_pages)  #320 (line in Coconut source)


def test_paths_in_any_script() -> None:  #328 (line in Coconut source)
    run(LITE, get("/dynamic1/שלום"), statusIs(200), bodyEquals("שלום"))  #329 (line in Coconut source)
    run(LITE, get(LiteAppRoute(["dynamic1", "שלום"])), bodyEquals("שלום"))  #330 (line in Coconut source)
    run(LITE, get("/dynamic2/שלום"), statusIs(200), bodyEquals("שלום"))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_paths_in_any_script)  #328 (line in Coconut source)


def test_parameters() -> None:  #334 (line in Coconut source)
    run(  #335 (line in Coconut source)
        LITE,  #336 (line in Coconut source)
        request(  #337 (line in Coconut source)
            setMethod(b"POST"), setUrl("/post"), addPostParam("foo", "foo+bar%41<&baz")),  #338 (line in Coconut source)
        statusIs(200),  #340 (line in Coconut source)
        bodyEquals("foo+bar%41<&baz"))  #341 (line in Coconut source)
    run(  #343 (line in Coconut source)
        LITE,  #344 (line in Coconut source)
        request(  #345 (line in Coconut source)
            setUrl("/query"),  #346 (line in Coconut source)
            addGetParam("foo", "foo+bar%41<&baz"),  #347 (line in Coconut source)
            addBareGetParam("goo+car%41<&caz")),  #348 (line in Coconut source)
        bodyEquals("foo=foo%2Bbar%2541%3C%26baz&goo%2Bcar%2541%3C%26caz"))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parameters)  #334 (line in Coconut source)


def test_content_types() -> None:  #354 (line in Coconut source)
    def status_of(*builders: RequestBuilder[T.Any]) -> int:  #355 (line in Coconut source)
        return run(  #356 (line in Coconut source)
            LITE, request(setUrl("/type"), *builders), getResponse  #357 (line in Coconut source)
            ).x.simpleStatus.statusCode  #358 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(status_of, None, lambda: {"RequestBuilder": lambda: RequestBuilder, "T": lambda: T, "int": lambda: int})  #355 (line in Coconut source)


    form = b"application/x-www-form-urlencoded"  #360 (line in Coconut source)
    plain = b"text/plain"  #361 (line in Coconut source)
    assert status_of() == 200  #362 (line in Coconut source)
    assert status_of(  #363 (line in Coconut source)
        addRequestHeader(("Expected-Content-Type", plain)),  #364 (line in Coconut source)
        addRequestHeader(("Content-Type", plain))  #365 (line in Coconut source)
        ) == 200  #366 (line in Coconut source)
    assert status_of(  #367 (line in Coconut source)
        addRequestHeader(("Expected-Content-Type", form)), addPostParam("foo", "x")  #368 (line in Coconut source)
        ) == 200  #369 (line in Coconut source)
    assert status_of(  #370 (line in Coconut source)
        addRequestHeader(("Expected-Content-Type", form)),  #371 (line in Coconut source)
        addRequestHeader(("Content-Type", plain))  #372 (line in Coconut source)
        ) == 415  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_content_types)  #354 (line in Coconut source)


def test_bodies() -> None:  #376 (line in Coconut source)
    run(LITE, postBody("/html", b"x"), statusIs(200))  #377 (line in Coconut source)
    exc = raised(lambda: run(LITE, request(setRequestBody(b"x"), addPostParam("a", "b"))))  #378 (line in Coconut source)
    assert "after setting binary content" in str(exc)  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bodies)  #376 (line in Coconut source)


def test_basic_authentication() -> None:  #382 (line in Coconut source)
    run(LITE, get("/auth"), statusIs(403))  #383 (line in Coconut source)
    run(  #384 (line in Coconut source)
        LITE,  #385 (line in Coconut source)
        request(setUrl("/auth"), addBasicAuthHeader("Aladdin", "foo")),  #386 (line in Coconut source)
        statusIs(403))  #387 (line in Coconut source)
    run(  #389 (line in Coconut source)
        LITE,  #390 (line in Coconut source)
        request(setUrl("/auth"), addBasicAuthHeader("Aladdin", "OpenSesame")),  #391 (line in Coconut source)
        statusIs(200))  #392 (line in Coconut source)


# Assertions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_authentication)  #382 (line in Coconut source)


def test_html() -> None:  #399 (line in Coconut source)
    run(  #400 (line in Coconut source)
        LITE,  #401 (line in Coconut source)
        get("/html"),  #402 (line in Coconut source)
        htmlCount("p", 2),  #403 (line in Coconut source)
        htmlAllContain("p", "Hello"),  #404 (line in Coconut source)
        htmlAllContain("span", "O'Kon"),  #405 (line in Coconut source)
        htmlAnyContain("p", "World"),  #406 (line in Coconut source)
        htmlAnyContain("p", "O'Kon"),  #407 (line in Coconut source)
        htmlNoneContain("p", "Sun"))  #408 (line in Coconut source)
    found = run(LITE, get("/html"), htmlQuery("span"))  #410 (line in Coconut source)
    assert found == [b"<span>O&#39;Kon</span>",]  #411 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_html)  #399 (line in Coconut source)


@pytest.mark.parametrize("example, expected", [(  #414 (line in Coconut source)
        statusIs(404),  #416 (line in Coconut source)
        "Expected status was 404 but received status was 200. For debugging"),  #417 (line in Coconut source)
    (bodyEquals("x"), "Expected body to equal:\n\tx\nActual is:\n\t<html>"),  #419 (line in Coconut source)
    (bodyContains("Sun"), "Expected body to contain `Sun`"),  #420 (line in Coconut source)
    (bodyNotContains("Moon"), "Expected body to not contain `Moon`"),  #421 (line in Coconut source)
    (htmlNoneContain("span", "O'Kon"), "Found 1 instances of O'Kon in span elements"),  #422 (line in Coconut source)
    (htmlAllContain("p", "Moon"), "Not all p contain Moon matches: "),  #423 (line in Coconut source)
    (htmlAnyContain("p", "Sun"), "None of p contain Sun matches: "),  #424 (line in Coconut source)
    (htmlAnyContain("b", "Sun"), "Nothing matched css query: b"),  #425 (line in Coconut source)
    (htmlCount("p", 3), "Expected 3 elements to match p, found 2"),  #426 (line in Coconut source)
    (htmlCount("p:x", 3), "p:x did not parse"),  #427 (line in Coconut source)
    (assertHeader("X-A", b"b"), 'to be "b", but it was not present'),  #428 (line in Coconut source)
    (assertNoHeader("Content-Type"), "Unexpected header"),  #429 (line in Coconut source)
    (assertEq("numbers", 1, 2), "Assertion: numbers"),  #430 (line in Coconut source)
    (assertNotEq("numbers", 1, 1), "Both arguments:  1"),  #431 (line in Coconut source)
    (assertEqual("the same", 1, 2), "the same"),  #432 (line in Coconut source)
    (clickOn("a"), "Expected exactly one match for clickOn: got []"),  #433 (line in Coconut source)
    (requireJSONResponse(int), "Expected `Content-Type: application/json`")])  #434 (line in Coconut source)
@_coconut_lazy_annotated  #436 (line in Coconut source)
def test_failures(example: YesodExample[T.Any], expected: str) -> None:  #436 (line in Coconut source)
    assert expected in failure(LITE, get("/html"), example)  #437 (line in Coconut source)



def test_there_must_be_a_response() -> None:  #440 (line in Coconut source)
    assert "There was no response" in failure(LITE, statusIs(200))  #441 (line in Coconut source)
    assert "There was no response" in failure(LITE, request(addToken))  #442 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_there_must_be_a_response)  #440 (line in Coconut source)


def test_json() -> None:  #445 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #446 (line in Coconut source)
    assert run(LITE, get("/json"), requireJSONResponse(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_0])) == [1,]  #446 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[str]  #447 (line in Coconut source)
    assert "Failed to parse JSON" in failure(  #447 (line in Coconut source)
        LITE, get("/json"), requireJSONResponse(_coconut.Annotated['_coconut.typing.Sequence[str]', _coconut_type_expr_1]))  #448 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and _coconut.typing.Sequence[int]  #450 (line in Coconut source)
    assert "Expected `Content-Type" in failure(  #450 (line in Coconut source)
        LITE, get("/json-as-text"), requireJSONResponse(_coconut.Annotated['_coconut.typing.Sequence[int]', _coconut_type_expr_2]))  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #445 (line in Coconut source)


def test_showing_pages(capsys: pytest.CaptureFixture[str]) -> None:  #455 (line in Coconut source)
    run(LITE, get("/html"), printBody, printMatches("span"))  #456 (line in Coconut source)
    assert capsys.readouterr().err == (  #457 (line in Coconut source)
        HELLO + '\n["<span>O&#39;Kon</span>"]\n')  #458 (line in Coconut source)


# Links and redirects:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_showing_pages)  #455 (line in Coconut source)


def test_links() -> None:  #465 (line in Coconut source)
    run(LITE, get("/link"), clickOn("a#thelink"), bodyEquals(HELLO))  #466 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #465 (line in Coconut source)


@pytest.mark.parametrize("status", [301, 303])  #469 (line in Coconut source)
@_coconut_lazy_annotated  #470 (line in Coconut source)
def test_redirects(status: int) -> None:  #470 (line in Coconut source)
    examples = [get(f"/redirect{status}"), statusIs(status), followRedirect]  #471 (line in Coconut source)
    assert run(LITE, *examples) == Right("/redirectTarget")  #472 (line in Coconut source)
    run(LITE, *examples, bodyContains("we have been successfully redirected"))  #473 (line in Coconut source)



def test_no_redirects() -> None:  #476 (line in Coconut source)
    assert (isinstance)(run(LITE, get("/"), followRedirect), Left)  #477 (line in Coconut source)
    assert (isinstance)(run(LITE, followRedirect), Left)  #478 (line in Coconut source)
    assert (isinstance)(run(LITE, get("/"), getLocation), Left)  #479 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_no_redirects)  #476 (line in Coconut source)


def test_locations() -> None:  #482 (line in Coconut source)
    found = run(LITE, get("/redirect303"), getLocation)  #483 (line in Coconut source)
    assert found == Right(LiteAppRoute(["redirectTarget",]))  #484 (line in Coconut source)


# Forms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_locations)  #482 (line in Coconut source)


@pytest.mark.parametrize("path, prefix", [("/form", "Some "), ("/wform", "Some W")])  #490 (line in Coconut source)
@_coconut_lazy_annotated  #491 (line in Coconut source)
def test_labels(tmp_path: T.Any, path: str, prefix: str) -> None:  #491 (line in Coconut source)
    (tmp_path / "a.txt").write_text("hello")  #492 (line in Coconut source)
    examples = lambda token: [  #493 (line in Coconut source)
        get(path),  #494 (line in Coconut source)
        statusIs(200),  #495 (line in Coconut source)
        request(  #496 (line in Coconut source)
            setMethod(b"POST"),  #497 (line in Coconut source)
            setUrl(path),  #498 (line in Coconut source)
            byLabelExact(prefix + "Label", "foo+bar%41<&baz"),  #499 (line in Coconut source)
            fileByLabelExact(prefix + "File", str(tmp_path / "a.txt"), "text/plain"),  #500 (line in Coconut source)
            token),  #501 (line in Coconut source)
        statusIs(200),  #503 (line in Coconut source)
        bodyEquals("foo+bar%41&lt;&amp;baz")]  #504 (line in Coconut source)
    run(LITE, *examples(addToken))  #506 (line in Coconut source)
    run(LITE, *examples(addToken_("body")))  #507 (line in Coconut source)
    assert "No CSRF token" in failure(LITE, *examples(addToken_("i")))  #508 (line in Coconut source)



def test_missing_values() -> None:  #511 (line in Coconut source)
    run(  #512 (line in Coconut source)
        LITE,  #513 (line in Coconut source)
        get("/form"),  #514 (line in Coconut source)
        request(setMethod(b"POST"), setUrl("/form"), addToken),  #515 (line in Coconut source)
        statusIs(200),  #516 (line in Coconut source)
        htmlAnyContain(".errors", "Missing Label"))  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_missing_values)  #511 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def _hobby_of(path: str, builder: RequestBuilder[Unit]) -> str:  #521 (line in Coconut source)
    return _coconut_tail_call_of(run(  #522 (line in Coconut source)
        LITE,  #523 (line in Coconut source)
        get(path),  #524 (line in Coconut source)
        request(setMethod(b"POST"), setUrl("/check-hobby"), builder),  #525 (line in Coconut source)
        getResponse  #526 (line in Coconut source)
        ).x.simpleBody.decode)()  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hobby_of)  #521 (line in Coconut source)


def test_ways_to_match_labels() -> None:  #530 (line in Coconut source)
    fishing = "fishing"  #531 (line in Coconut source)
    assert _hobby_of("/label", byLabelContain("hobby", fishing)) == fishing  #532 (line in Coconut source)
    assert _hobby_of("/label", byLabel("hobby", fishing)) == fishing  #533 (line in Coconut source)
    assert _hobby_of("/label-exact", byLabelExact("hobby", fishing)) == fishing  #534 (line in Coconut source)
    assert _hobby_of("/label-prefix", byLabelPrefix("hobby", fishing)) == fishing  #535 (line in Coconut source)
    assert _hobby_of("/label-suffix", byLabelSuffix("hobby", fishing)) == fishing  #536 (line in Coconut source)
    in_box = bySelectorLabelContain("#box", "hobby", fishing)  #537 (line in Coconut source)
    assert _hobby_of("/label-selector", in_box) == fishing  #538 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_ways_to_match_labels)  #530 (line in Coconut source)


@pytest.mark.parametrize("path, builder, expected", [  #541 (line in Coconut source)
    ("/label-two", byLabel("hobby", "x"), "More than one label contained hobby"),  #542 (line in Coconut source)
    ("/label", byLabel("habit", "x"), "No label contained: habit"), (  #543 (line in Coconut source)
        "/label-selector",  #545 (line in Coconut source)
        bySelectorLabelContain("div", "hobby", "x"),  #546 (line in Coconut source)
        "Multiple fragments"),  #547 (line in Coconut source)
    ("/label-selector", bySelectorLabelContain("p", "hobby", "x"), "No fragments")])  #549 (line in Coconut source)
@_coconut_lazy_annotated  #551 (line in Coconut source)
def test_wrong_labels(path: str, builder: RequestBuilder[Unit], expected: str) -> None:  #551 (line in Coconut source)
    assert expected in failure(LITE, get(path), request(setUrl("/check-hobby"), builder))  #552 (line in Coconut source)



@_coconut_tco  #555 (line in Coconut source)
def _chosen(path: str, *builders: RequestBuilder[Unit]) -> _coconut.typing.Sequence[str]:  #555 (line in Coconut source)
    """What a page with a choice says was chosen."""  #556 (line in Coconut source)
    page = run(  #557 (line in Coconut source)
        LITE,  #558 (line in Coconut source)
        get(path),  #559 (line in Coconut source)
        request(setMethod(b"POST"), setUrl(path), addToken, *builders),  #560 (line in Coconut source)
        statusIs(200),  #561 (line in Coconut source)
        getResponse  #562 (line in Coconut source)
        ).x.simpleBody.decode()  #563 (line in Coconut source)
    return _coconut_tail_call_of(page.partition("chose ")[2].partition("<")[0].strip)()  #564 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_chosen)  #555 (line in Coconut source)


def test_choices() -> None:  #567 (line in Coconut source)
    assert _chosen("/radio", chooseByLabel("Blue")) == "b"  #568 (line in Coconut source)
    assert (  #569 (line in Coconut source)
        _chosen("/checkboxes", checkByLabel("Red"), checkByLabel("Gray"))  #570 (line in Coconut source)
        == "[&#39;r&#39;, &#39;g&#39;]")  #571 (line in Coconut source)
    assert _chosen("/select", selectByLabel("Color", "Blue")) == "b"  #573 (line in Coconut source)
    assert "option &#39;Pink&#39;" not in failure(  #574 (line in Coconut source)
        LITE, get("/select"), request(selectByLabel("Color", "Pink")))  #575 (line in Coconut source)
    run(LITE, get("/labels"), request(setUrl("/labels"), checkByLabel("Foo Bar")))  #577 (line in Coconut source)


# A site with routes, and sessions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_choices)  #567 (line in Coconut source)


@mkYesodData("""
/                HomeR      GET POST
/resources       ResourcesR POST
/resources/#text ResourceR  GET
/integer         IntegerR   GET
/params          ParamsR    POST
/cookie/#text    CookieR    POST
/no-cookie       NoCookieR  GET
""")  #591 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('RoutedRoute'))  #592 (line in Coconut source)
class _coconut_union_RoutedRoute(_coconut.union_base):  #592 (line in Coconut source)
    __slots__ = ()  #592 (line in Coconut source)
    if TYPE_CHECKING:  #592 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[HomeR], _coconut.typing.Type[ResourcesR], _coconut.typing.Type[ResourceR], _coconut.typing.Type[IntegerR], _coconut.typing.Type[ParamsR], _coconut.typing.Type[CookieR], _coconut.typing.Type[NoCookieR]], ...]]'  #592 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RoutedRoute]]'  #592 (line in Coconut source)
    else:  #592 (line in Coconut source)
        _coconut_union_variants = ('HomeR', 'ResourcesR', 'ResourceR', 'IntegerR', 'ParamsR', 'CookieR', 'NoCookieR')  #592 (line in Coconut source)
class HomeR(_coconut_union_RoutedRoute, _coconut.collections.namedtuple("HomeR", ()), _coconut.union_variant):  #593 (line in Coconut source)
    __slots__ = ()  #593 (line in Coconut source)
    _coconut_is_data = True  #593 (line in Coconut source)
    __match_args__ = ()  #593 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #593 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #593 (line in Coconut source)
    def __eq__(self, other):  #593 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #593 (line in Coconut source)
    def __hash__(self):  #593 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #593 (line in Coconut source)
    if not TYPE_CHECKING:  #593 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #593 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #593 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #593 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #593 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #593 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #593 (line in Coconut source)

class ResourcesR(_coconut_union_RoutedRoute, _coconut.collections.namedtuple("ResourcesR", ()), _coconut.union_variant):  #594 (line in Coconut source)
    __slots__ = ()  #594 (line in Coconut source)
    _coconut_is_data = True  #594 (line in Coconut source)
    __match_args__ = ()  #594 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #594 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #594 (line in Coconut source)
    def __eq__(self, other):  #594 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #594 (line in Coconut source)
    def __hash__(self):  #594 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #594 (line in Coconut source)
    if not TYPE_CHECKING:  #594 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #594 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #594 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #594 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #594 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #594 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #594 (line in Coconut source)

class ResourceR(_coconut_union_RoutedRoute, _coconut.NamedTuple("ResourceR", [("text", 'str')]), _coconut.union_variant):  #595 (line in Coconut source)
    __slots__ = ()  #595 (line in Coconut source)
    _coconut_is_data = True  #595 (line in Coconut source)
    __match_args__ = ('text',)  #595 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #595 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #595 (line in Coconut source)
    def __eq__(self, other):  #595 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #595 (line in Coconut source)
    def __hash__(self):  #595 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #595 (line in Coconut source)
    if not TYPE_CHECKING:  #595 (line in Coconut source)
        text: str  #595 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #595 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #595 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #595 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #595 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #595 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #595 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #595 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #595 (line in Coconut source)
class IntegerR(_coconut_union_RoutedRoute, _coconut.collections.namedtuple("IntegerR", ()), _coconut.union_variant):  #596 (line in Coconut source)
    __slots__ = ()  #596 (line in Coconut source)
    _coconut_is_data = True  #596 (line in Coconut source)
    __match_args__ = ()  #596 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #596 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #596 (line in Coconut source)
    def __eq__(self, other):  #596 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #596 (line in Coconut source)
    def __hash__(self):  #596 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #596 (line in Coconut source)
    if not TYPE_CHECKING:  #596 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #596 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #596 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #596 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #596 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #596 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #596 (line in Coconut source)

class ParamsR(_coconut_union_RoutedRoute, _coconut.collections.namedtuple("ParamsR", ()), _coconut.union_variant):  #597 (line in Coconut source)
    __slots__ = ()  #597 (line in Coconut source)
    _coconut_is_data = True  #597 (line in Coconut source)
    __match_args__ = ()  #597 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #597 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #597 (line in Coconut source)
    def __eq__(self, other):  #597 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #597 (line in Coconut source)
    def __hash__(self):  #597 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #597 (line in Coconut source)
    if not TYPE_CHECKING:  #597 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #597 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #597 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #597 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #597 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #597 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #597 (line in Coconut source)

class CookieR(_coconut_union_RoutedRoute, _coconut.NamedTuple("CookieR", [("text", 'str')]), _coconut.union_variant):  #598 (line in Coconut source)
    __slots__ = ()  #598 (line in Coconut source)
    _coconut_is_data = True  #598 (line in Coconut source)
    __match_args__ = ('text',)  #598 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #598 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #598 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #598 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #598 (line in Coconut source)
    def __eq__(self, other):  #598 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #598 (line in Coconut source)
    def __hash__(self):  #598 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #598 (line in Coconut source)
    if not TYPE_CHECKING:  #598 (line in Coconut source)
        text: str  #598 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #598 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #598 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #598 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #598 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #598 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (text,) = _coconut.data_field_getters(1)  #598 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #598 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('text',))  #598 (line in Coconut source)
class NoCookieR(_coconut_union_RoutedRoute, _coconut.collections.namedtuple("NoCookieR", ()), _coconut.union_variant):  #599 (line in Coconut source)
    __slots__ = ()  #599 (line in Coconut source)
    _coconut_is_data = True  #599 (line in Coconut source)
    __match_args__ = ()  #599 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #599 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #599 (line in Coconut source)
    def __eq__(self, other):  #599 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #599 (line in Coconut source)
    def __hash__(self):  #599 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #599 (line in Coconut source)
    if not TYPE_CHECKING:  #599 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #599 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #599 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #599 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #599 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #599 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #599 (line in Coconut source)



if TYPE_CHECKING:  #592 (line in Coconut source)
    RoutedRoute: _coconut.typing.TypeAlias = HomeR | ResourcesR | ResourceR | IntegerR | ParamsR | CookieR | NoCookieR  #592 (line in Coconut source)
else:  #592 (line in Coconut source)
    _coconut_union_RoutedRoute.__union_variants__ = (HomeR, ResourcesR, ResourceR, IntegerR, ParamsR, CookieR, NoCookieR)  #592 (line in Coconut source)
    _coconut_union_RoutedRoute.__union__ = _coconut_union_RoutedRoute  #592 (line in Coconut source)
    RoutedRoute = _coconut_union_RoutedRoute  #592 (line in Coconut source)

@mkYesodDispatch(RoutedRoute, globals())  #602 (line in Coconut source)
class Routed(_coconut.NamedTuple("Routed", [("integer", 'int')]), Keyed, Yesod):  #603 (line in Coconut source)
    __slots__ = ()  #603 (line in Coconut source)
    _coconut_is_data = True  #603 (line in Coconut source)
    __match_args__ = ('integer',)  #603 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #603 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #603 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #603 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #603 (line in Coconut source)
    def __eq__(self, other):  #603 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #603 (line in Coconut source)
    def __hash__(self):  #603 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #603 (line in Coconut source)
    if not TYPE_CHECKING:  #603 (line in Coconut source)
        integer: int  #603 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #603 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #603 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #603 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #603 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #603 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (integer,) = _coconut.data_field_getters(1)  #603 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #603 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #603 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #603 (line in Coconut source)
        __iter_getitem__ = None  #603 (line in Coconut source)
    def __new__(cls, integer: int=0):  #603 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (integer,))  #603 (line in Coconut source)
    if not TYPE_CHECKING:  #603 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #603 (line in Coconut source)
        _field_defaults = {"integer": __new__.__defaults__[0]}  #603 (line in Coconut source)

    @_coconut_tco  #604 (line in Coconut source)
    def __yesodMiddleware__(self, handler: T.Any) -> T.Any:  #604 (line in Coconut source)
        return _coconut_tail_call_of(defaultYesodMiddleware)(defaultCsrfMiddleware(handler))  #605 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('integer',))  #605 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #608 (line in Coconut source)
if TYPE_CHECKING:  #608 (line in Coconut source)
    Handler = _coconut.TypeAliasType("Handler", 'HandlerFor[Routed, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #608 (line in Coconut source)
else:  #608 (line in Coconut source)
    Handler = _coconut_type_alias('Handler', 'HandlerFor[Routed, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #608 (line in Coconut source)



getHomeR: Handler[Html] = getMessage.__bind__(  #611 (line in Coconut source)
    lambda msg: defaultLayout(toWidget(fromMaybe(toHtml(""), msg))))  #612 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #611 (line in Coconut source)
postHomeR: Handler[str] = pure("posted")  #614 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #614 (line in Coconut source)


@do  #617 (line in Coconut source)
@_coconut_lazy_annotated  #618 (line in Coconut source)
async def postResourcesR() -> Handler[T.Any]:  #618 (line in Coconut source)
    foo = await lookupPostParam("foo")  #619 (line in Coconut source)
    url = (await getUrlRender)(ResourceR(fromMaybe("", foo)))  #620 (line in Coconut source)
    await addHeader("Location", url)  #621 (line in Coconut source)
    return sendResponseStatus(status201, "")  #622 (line in Coconut source)



@_coconut_tco  #625 (line in Coconut source)
def getResourceR(text: str) -> Handler[str]:  #625 (line in Coconut source)
    return _coconut_tail_call_of(pure)(text)  #625 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResourceR)  #625 (line in Coconut source)


getIntegerR: Handler[str] = getYesod.__fmap__(lambda site: str(site.integer))  #628 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #628 (line in Coconut source)
postParamsR: Handler[str] = runRequestBody.__fmap__(  #629 (line in Coconut source)
    lambda body: " -- ".join([f"{k}: {v}" for k, v in body[0]]))  #630 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #629 (line in Coconut source)


@_coconut_tco  #634 (line in Coconut source)
def postCookieR(text: str) -> Handler[T.Any]:  #634 (line in Coconut source)
    return _coconut_tail_call_of(setMessage(toHtml(text)).__bind__)(lambda _: redirect(HomeR()))  #635 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(postCookieR)  #634 (line in Coconut source)


getNoCookieR: Handler[T.Any] = lookupCookie("key").__bind__(  #638 (line in Coconut source)
    lambda found: pure("") if (isinstance)(found, Nothing) else invalidArgs(["a cookie",]))  #639 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #638 (line in Coconut source)


def test_tokens_in_cookies() -> None:  #643 (line in Coconut source)
    run(  #644 (line in Coconut source)
        Routed(),  #645 (line in Coconut source)
        get(HomeR()),  #646 (line in Coconut source)
        request(setMethod(b"POST"), setUrl(HomeR()), addTokenFromCookie),  #647 (line in Coconut source)
        statusIs(200))  #648 (line in Coconut source)
    run(Routed(), get(HomeR()), post(HomeR()), statusIs(403))  #650 (line in Coconut source)
    assert "failed to lookup CSRF cookie" in failure(  #651 (line in Coconut source)
        LITE, get("/"), request(addTokenFromCookie))  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tokens_in_cookies)  #643 (line in Coconut source)


def test_cookies_are_sent_back() -> None:  #656 (line in Coconut source)
    run(  #657 (line in Coconut source)
        Routed(),  #658 (line in Coconut source)
        get(HomeR()),  #659 (line in Coconut source)
        request(setMethod(b"POST"), setUrl(CookieR("Foo")), addTokenFromCookie),  #660 (line in Coconut source)
        statusIs(303),  #661 (line in Coconut source)
        get(HomeR()),  #662 (line in Coconut source)
        bodyContains("Foo"))  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cookies_are_sent_back)  #656 (line in Coconut source)


@pytest.mark.parametrize("forget", [  #667 (line in Coconut source)
    testDeleteCookie(b"key"), testClearCookies, testModifyCookies(const(_coconut_frozendict()))])  #668 (line in Coconut source)
@_coconut_lazy_annotated  #670 (line in Coconut source)
def test_cookies(forget: YesodExample[Unit]) -> None:  #670 (line in Coconut source)
    run(  #671 (line in Coconut source)
        Routed(),  #672 (line in Coconut source)
        get(NoCookieR()),  #673 (line in Coconut source)
        statusIs(200),  #674 (line in Coconut source)
        testSetCookie(SetCookie(setCookieName=b"key")),  #675 (line in Coconut source)
        get(NoCookieR()),  #676 (line in Coconut source)
        statusIs(400),  #677 (line in Coconut source)
        forget,  #678 (line in Coconut source)
        get(NoCookieR()),  #679 (line in Coconut source)
        statusIs(200))  #680 (line in Coconut source)



def test_cookies_that_are_not_sent() -> None:  #684 (line in Coconut source)
    old = UTCTime(fromGregorian(2000, 1, 1), DiffTime(0))  #685 (line in Coconut source)
    for_others = [  #686 (line in Coconut source)
        SetCookie(b"key", b"v", Just(b"/elsewhere")),  #687 (line in Coconut source)
        SetCookie(b"key", b"v", setCookieExpires=Just(old))]  #688 (line in Coconut source)
    consume(  #690 (line in Coconut source)
        (run(Routed(), testSetCookie(cookie), get(NoCookieR()), statusIs(200))  #691 (line in Coconut source)
        for cookie in for_others))  #692 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cookies_that_are_not_sent)  #684 (line in Coconut source)


def test_routes_from_locations() -> None:  #696 (line in Coconut source)
    found = run(  #697 (line in Coconut source)
        Routed(),  #698 (line in Coconut source)
        get(HomeR()),  #699 (line in Coconut source)
        request(  #700 (line in Coconut source)
            setMethod(b"POST"),  #701 (line in Coconut source)
            setUrl(ResourcesR()),  #702 (line in Coconut source)
            addPostParam("foo", "bar"),  #703 (line in Coconut source)
            addTokenFromCookie),  #704 (line in Coconut source)
        statusIs(201),  #706 (line in Coconut source)
        getLocation)  #707 (line in Coconut source)
    assert found == Right(ResourceR("bar"))  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routes_from_locations)  #696 (line in Coconut source)


def test_changing_the_site() -> None:  #712 (line in Coconut source)
    run(  #713 (line in Coconut source)
        Routed(),  #714 (line in Coconut source)
        get(IntegerR()),  #715 (line in Coconut source)
        bodyEquals("0"),  #716 (line in Coconut source)
        testModifySite(lambda site: IO.__pure__((site._replace(integer=1), ident))),  #717 (line in Coconut source)
        get(IntegerR()),  #718 (line in Coconut source)
        bodyEquals("1"))  #719 (line in Coconut source)
    assert run(Routed(5), getTestYesod) == Routed(5)  #721 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_changing_the_site)  #712 (line in Coconut source)


def test_the_order_of_parameters() -> None:  #724 (line in Coconut source)
    pairs = [("foo", "foobarbaz"), ("bar", "barbaz"), ("baz", "bazqux")]  #725 (line in Coconut source)
    run(  #726 (line in Coconut source)
        Routed(),  #727 (line in Coconut source)
        get(HomeR()),  #728 (line in Coconut source)
        request(  #729 (line in Coconut source)
            setMethod(b"POST"),  #730 (line in Coconut source)
            setUrl(ParamsR()),  #731 (line in Coconut source)
            addTokenFromCookie,  #732 (line in Coconut source)
            *starmap(addPostParam, pairs)),  #733 (line in Coconut source)
        bodyEquals(" -- ".join([f"{k}: {v}" for k, v in pairs])))  #735 (line in Coconut source)


# With Hspec:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_the_order_of_parameters)  #724 (line in Coconut source)


def test_specs() -> None:  #742 (line in Coconut source)
    @do  #743 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"YesodExample": lambda: not TYPE_CHECKING and YesodExample, "Unit": lambda: not TYPE_CHECKING and Unit})  #744 (line in Coconut source)
    async def in_steps() -> YesodExample[Unit]:  #744 (line in Coconut source)
        await get("/html")  #745 (line in Coconut source)
        response = await getResponse  #746 (line in Coconut source)
        return assertEq("status", 200, T.cast(T.Any, response).x.simpleStatus.statusCode)  #747 (line in Coconut source)


    teapot = lambda _req, respond: respond(responseLBS(status418, [], b""))  #749 (line in Coconut source)
    spec = mconcat([  #750 (line in Coconut source)
        yesodSpec(  #751 (line in Coconut source)
            LITE,  #752 (line in Coconut source)
            ydescribe(  #753 (line in Coconut source)
                "pages",  #754 (line in Coconut source)
                yit("has a home", get("/"), statusIs(200)),  #755 (line in Coconut source)
                yit("goes by what it finds", in_steps()),  #756 (line in Coconut source)
                yit("fails", get("/"), statusIs(404)))),  #757 (line in Coconut source)
        yesodSpecWithSiteGenerator(  #760 (line in Coconut source)
            IO.__pure__(Routed(3)), yit("makes a site", get(IntegerR()), bodyEquals("3"))),  #761 (line in Coconut source)
        yesodSpecApp(  #763 (line in Coconut source)
            LITE,  #764 (line in Coconut source)
            IO.__pure__(T.cast(T.Any, teapot)),  #765 (line in Coconut source)
            yit("has another app", get("/"), statusIs(418)))])  #766 (line in Coconut source)
    summary = unIO(runSpec(spec))  #769 (line in Coconut source)
    assert (summary.summaryExamples, summary.summaryFailures) == (5, 1)  #770 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_specs)  #742 (line in Coconut source)
