#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe418a254

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_commonmark.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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

if TYPE_CHECKING:  #1 (line in Coconut source)
    import typing as T  #1 (line in Coconut source)
else:  #1 (line in Coconut source)
    try:  #1 (line in Coconut source)
        T = _coconut.typing  #1 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #1 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #1 (line in Coconut source)
import pytest  #2 (line in Coconut source)

from prelude import Either  #4 (line in Coconut source)
from prelude import Left  #4 (line in Coconut source)
from prelude import Right  #4 (line in Coconut source)
from prelude import error  #4 (line in Coconut source)
from prelude import Just  #4 (line in Coconut source)
from prelude import mconcat  #4 (line in Coconut source)
from prelude import mempty  #4 (line in Coconut source)
from prelude import nothing  #4 (line in Coconut source)
from prelude import _coconut_op_U3c_U3e  #4 (line in Coconut source)
from prelude.Commonmark import Html  #5 (line in Coconut source)
from prelude.Commonmark import RangedHtml  #5 (line in Coconut source)
from prelude.Commonmark import addAttribute  #5 (line in Coconut source)
from prelude.Commonmark import commonmark  #5 (line in Coconut source)
from prelude.Commonmark import commonmarkWith  #5 (line in Coconut source)
from prelude.Commonmark import defaultSyntaxSpec  #5 (line in Coconut source)
from prelude.Commonmark import escapeHtml  #5 (line in Coconut source)
from prelude.Commonmark import escapeURI  #5 (line in Coconut source)
from prelude.Commonmark import htmlBlock  #5 (line in Coconut source)
from prelude.Commonmark import htmlInline  #5 (line in Coconut source)
from prelude.Commonmark import htmlText  #5 (line in Coconut source)
from prelude.Commonmark import parseCommonmarkWith  #5 (line in Coconut source)
from prelude.Commonmark import renderHtml  #5 (line in Coconut source)
from prelude.Commonmark import runWithSourceMap  #5 (line in Coconut source)
from prelude.Commonmark import toPlainText  #5 (line in Coconut source)
from prelude.Commonmark import tokenize  #5 (line in Coconut source)
from prelude.Commonmark import untokenize  #5 (line in Coconut source)
from prelude.Commonmark import withSourceMap  #5 (line in Coconut source)
from prelude.Commonmark.Extensions import TitleAfterPipe  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import TitleBeforePipe  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import alertSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import attributesSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import autoIdentifiersAsciiSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import autoIdentifiersSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import autolinkSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import bracketedSpanSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import definitionListSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import emojiSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import fancyListSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import fencedDivSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import footnoteSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import gfmExtensions  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import hardLineBreaksSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import implicitHeadingReferencesSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import mathSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import pipeTableSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import rawAttributeSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import rebaseRelativePathsSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import smartPunctuationSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import strikethroughSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import subscriptSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import superscriptSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import taskListSpec  #25 (line in Coconut source)
from prelude.Commonmark.Extensions import wikilinksSpec  #25 (line in Coconut source)
from prelude.Commonmark.Entity import lookupEntity  #53 (line in Coconut source)
from prelude.Commonmark.Inlines import FormattingSpec  #54 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import LinkInfo  #55 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import emptyReferenceMap  #55 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import insertReference  #55 (line in Coconut source)
from prelude.Commonmark.ReferenceMap import lookupReference  #55 (line in Coconut source)
from prelude.Commonmark.Syntax import SyntaxSpec  #56 (line in Coconut source)
from prelude.Text.Parsec import ParseError  #57 (line in Coconut source)
from prelude.Text.Emoji import aliasesFromEmoji  #58 (line in Coconut source)
from prelude.Text.Emoji import emojiFromAlias  #58 (line in Coconut source)
from prelude.Text.Emoji import replaceEmojis  #58 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #61 (line in Coconut source)

@_coconut_tco  #61 (line in Coconut source)
def parsed(result: Either[ParseError, _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #61 (line in Coconut source)
    _coconut_case_match_to_0 = result  #62 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #63 (line in Coconut source)
    if TYPE_CHECKING:  #63 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #63 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #63 (line in Coconut source)
        x = _coconut_sentinel  #63 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #63 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #63 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #63 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #63 (line in Coconut source)
            _coconut_case_match_check_0 = True  #63 (line in Coconut source)
    if _coconut_case_match_check_0:  #63 (line in Coconut source)
        x = _coconut_match_set_name_x  #63 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #63 (line in Coconut source)
        return x  #63 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #64 (line in Coconut source)
        if TYPE_CHECKING:  #64 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #64 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #64 (line in Coconut source)
            err = _coconut_sentinel  #64 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #64 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #64 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #64 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #64 (line in Coconut source)
                _coconut_case_match_check_0 = True  #64 (line in Coconut source)
        if _coconut_case_match_check_0:  #64 (line in Coconut source)
            err = _coconut_match_set_name_err  #64 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #64 (line in Coconut source)
            return _coconut_tail_call_of(error)(str(err))  #64 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #62 (line in Coconut source)
        if TYPE_CHECKING:  #62 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #62 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #62 (line in Coconut source)
                _coconut.match_already_handled()  #62 (line in Coconut source)
            else:  #62 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #62 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #62 (line in Coconut source)

    raise _coconut_MatchError('match result:', _coconut_case_match_to_0)  #62 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(parsed)  #61 (line in Coconut source)


@_coconut_tco  #67 (line in Coconut source)
def html(text: str, *specs: SyntaxSpec) -> str:  #67 (line in Coconut source)
    return _coconut_tail_call_of(renderHtml)(parsed(commonmarkWith(Html, T.cast(SyntaxSpec, mconcat([*specs, defaultSyntaxSpec])), "test", text)))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(html)  #67 (line in Coconut source)


@pytest.mark.parametrize(  #71 (line in Coconut source)
    "text, expected", [  #72 (line in Coconut source)
        ("", ""),  #74 (line in Coconut source)
        ("Hello\nthere", "<p>Hello\nthere</p>\n"),  #75 (line in Coconut source)
        ("# One\n\n### Three ###\n####### Seven", "<h1>One</h1>\n<h3>Three</h3>\n<p>####### Seven</p>\n"),  #76 (line in Coconut source)
        ("Title\n=====\nLess\n---", "<h1>Title</h1>\n<h2>Less</h2>\n"),  #77 (line in Coconut source)
        ("* * *\n___\n--\n", "<hr />\n<hr />\n<p>--</p>\n"),  #78 (line in Coconut source)
        ("    a\tb\n\n      c\n\nd", "<pre><code>a\tb\n\n  c\n</code></pre>\n<p>d</p>\n"),  #79 (line in Coconut source)
        ("```py x\na < b\n```\n", '<pre><code class="language-py">a &lt; b\n</code></pre>\n'),  #80 (line in Coconut source)
        ("~~~\n```\n~~~~\nafter", "<pre><code>```\n</code></pre>\n<p>after</p>\n"),  #81 (line in Coconut source)
        ("> a\nb\n> > c\n", "<blockquote>\n<p>a\nb</p>\n<blockquote>\n<p>c</p>\n</blockquote>\n</blockquote>\n"),  #82 (line in Coconut source)
        ("- a\n- b\n", "<ul>\n<li>a\n</li>\n<li>b\n</li>\n</ul>\n"),  #83 (line in Coconut source)
        ("- a\n\n- b\n", "<ul>\n<li>\n<p>a</p>\n</li>\n<li>\n<p>b</p>\n</li>\n</ul>\n"), (  #84 (line in Coconut source)
            "3. a\n4. b\n5) c\n",  #86 (line in Coconut source)
            '<ol start="3">\n<li>a\n</li>\n<li>b\n</li>\n</ol>\n<ol start="5">\n<li>c\n</li>\n</ol>\n'),  #87 (line in Coconut source)
        ("- a\n  - b\n\n      c", "<ul>\n<li>a\n<ul>\n<li>\n<p>b</p>\n<p>c</p>\n</li>\n</ul>\n</li>\n</ul>\n"),  #89 (line in Coconut source)
        ("a\n2. b", "<p>a\n2. b</p>\n"),  #90 (line in Coconut source)
        ("<div>\n*a*\n\n*b*\n</div>", "<div>\n*a*\n<p><em>b</em></p>\n</div>"),  #91 (line in Coconut source)
        ("<!-- a\n\n*b* -->\n*c*", "<!-- a\n\n*b* -->\n<p><em>c</em></p>\n"),  #92 (line in Coconut source)
        ("[a]: /x 'T'\n[b]:\n<y z>\ntext [A] and [c][b]",  #93 (line in Coconut source)
         '<p>text <a href="/x" title="T">A</a> and <a href="y%20z">c</a></p>\n')])  #94 (line in Coconut source)
def test_blocks(text, expected):  #97 (line in Coconut source)
    assert html(text) == expected  #98 (line in Coconut source)



@pytest.mark.parametrize(  #101 (line in Coconut source)
    "text, expected", [(  #102 (line in Coconut source)
            "*a* _b_ **c** __d__ ***e***",  #105 (line in Coconut source)
            "<em>a</em> <em>b</em> <strong>c</strong> <strong>d</strong> <em><strong>e</strong></em>"),  #106 (line in Coconut source)
        ("snake_case_name a*b*c * d *", "snake_case_name a<em>b</em>c * d *"),  #108 (line in Coconut source)
        ("**a *b** c*", "<em><em>a <em>b</em></em> c</em>"),  #109 (line in Coconut source)
        ("`` a ` b `` and `c", "<code>a ` b</code> and `c"),  #110 (line in Coconut source)
        (r"\*a\* \q &amp; &copy; &#65; &nope;", r"*a* \q &amp; © A &amp;nope;"),  #111 (line in Coconut source)
        ("[a *b*](/u \"t\") ![i *j*](k)", '<a href="/u" title="t">a <em>b</em></a> <img src="k" alt="i j" />'),  #112 (line in Coconut source)
        ("[a](/x(y)z) [b](<c d>) [c]( ) [d](", '<a href="/x(y)z">a</a> <a href="c%20d">b</a> <a href="">c</a> [d]('),  #113 (line in Coconut source)
        ("[out [in](/a)](/b)", '[out <a href="/a">in</a>](/b)'),  #114 (line in Coconut source)
        ("*a [b*](c)", '*a <a href="c">b*</a>'), (  #115 (line in Coconut source)
            "<https://a.b/?q=1&r> <me@here.org> <b title='x'> < c",  #117 (line in Coconut source)
            '<a href="https://a.b/?q=1&amp;r">https://a.b/?q=1&amp;r</a> <a href="mailto:me@here.org">me@here.org</a> <b title=\'x\'> &lt; c'),  #118 (line in Coconut source)
        ("a  \nb\\\nc\nd", "a<br />\nb<br />\nc\nd"),  #120 (line in Coconut source)
        ("a\0b", "a�b")])  #121 (line in Coconut source)
def test_inlines(text, expected):  #124 (line in Coconut source)
    assert html(text) == f"<p>{expected}</p>\n"  #125 (line in Coconut source)



@pytest.mark.parametrize(  #128 (line in Coconut source)
    "spec, text, expected", [  #129 (line in Coconut source)
        (smartPunctuationSpec, "\"It's\" 'a' -- b---c...", "<p>“It’s” ‘a’ – b—c…</p>\n"),  #131 (line in Coconut source)
        (strikethroughSpec, "~~a~~ ~b~", "<p><del>a</del> ~b~</p>\n"),  #132 (line in Coconut source)
        ((_coconut_op_U3c_U3e)(superscriptSpec, subscriptSpec), "x^2^ H~2~O", "<p>x<sup>2</sup> H<sub>2</sub>O</p>\n"),  #133 (line in Coconut source)
        (mathSpec, "$x_{a$b}$ $5 and $6",  #134 (line in Coconut source)
         '<p><span class="math inline">\\(x_{a$b}\\)</span> $5 and $6</p>\n'),  #135 (line in Coconut source)
        (mathSpec, "$$a\\$b$$", '<p><span class="math display">\\[a\\$b\\]</span></p>\n'),  #136 (line in Coconut source)
        (emojiSpec, ":smile: :nope:", '<p><span class="emoji" data-emoji="smile">😄</span> :nope:</p>\n'),  #137 (line in Coconut source)
        (hardLineBreaksSpec, "a\nb", "<p>a<br />\nb</p>\n"),  #138 (line in Coconut source)
        (autolinkSpec, "see www.a.org/b_c, (http://x.y) or z@w.net.",  #139 (line in Coconut source)
         '<p>see <a href="http://www.a.org/b_c">www.a.org/b_c</a>, (<a href="http://x.y">http://x.y</a>)'  #140 (line in Coconut source)
         + ' or <a href="mailto:z@w.net">z@w.net</a>.</p>\n'),  #141 (line in Coconut source)
        (wikilinksSpec(TitleBeforePipe()), "[[a b|c]]", '<p><a class="wikilink" href="c">a b</a></p>\n'),  #142 (line in Coconut source)
        (wikilinksSpec(TitleAfterPipe()), "[[a b|c]]", '<p><a class="wikilink" href="a%20b">c</a></p>\n'),  #143 (line in Coconut source)
        (fancyListSpec, "(iv) a\n(v) b\n\nB.  c",  #144 (line in Coconut source)
         '<ol start="4" type="i">\n<li>a\n</li>\n<li>b\n</li>\n</ol>\n<ol start="2" type="A">\n<li>c\n</li>\n</ol>\n'),  #145 (line in Coconut source)
        (definitionListSpec, "a\n: b\n\nc\n\n~ d",  #146 (line in Coconut source)
         "<dl>\n<dt>a</dt>\n<dd>\nb\n</dd>\n<dt>c</dt>\n<dd>\n<p>d</p>\n</dd>\n</dl>\n"),  #147 (line in Coconut source)
        (definitionListSpec, "a\n: b\n: c", "<dl>\n<dt>a</dt>\n<dd>b\n</dd>\n<dd>c\n</dd>\n</dl>\n"),  #148 (line in Coconut source)
        (pipeTableSpec, "a|b\n:-|-:\n1 \\| 2|*c*\nd",  #149 (line in Coconut source)
         '<table>\n<thead>\n<tr>\n<th style="text-align: left;">a</th>\n<th style="text-align: right;">b</th>\n</tr>\n'  #150 (line in Coconut source)
         + '</thead>\n<tbody>\n<tr>\n<td style="text-align: left;">1 | 2</td>\n<td style="text-align: right;"><em>c</em></td>\n'  #151 (line in Coconut source)
         + "</tr>\n</tbody>\n</table>\n<p>d</p>\n"),  #152 (line in Coconut source)
        (taskListSpec, "- [x] a\n- [ ] b\n- c",  #153 (line in Coconut source)
         '<ul class="task-list">\n<li><input type="checkbox" disabled="" checked="" />a\n</li>\n'  #154 (line in Coconut source)
         + '<li><input type="checkbox" disabled="" />b\n</li>\n</ul>\n<ul>\n<li>c\n</li>\n</ul>\n'),  #155 (line in Coconut source)
        (footnoteSpec, "a[^n] [^m]\n\n[^n]: b *c*\n",  #156 (line in Coconut source)
         '<p>a<sup class="footnote-ref"><a href="#fn-n" id="fnref-n">1</a></sup> [^m]</p>\n<section class="footnotes">\n'  #157 (line in Coconut source)
         + '<div class="footnote" id="fn-n">\n<div class="footnote-number">\n<a href="#fnref-n">1</a>\n</div>\n'  #158 (line in Coconut source)
         + '<div class="footnote-contents">\n<p>b <em>c</em></p>\n</div>\n</div>\n</section>\n'),  #159 (line in Coconut source)
        (attributesSpec, "# A {#b .c}\n\n`x`{k=v} [l](m){.n}\n\n{.o}\np",  #160 (line in Coconut source)
         '<h1 id="b" class="c">A</h1>\n<p><code data-k="v">x</code> <a class="n" href="m">l</a></p>\n<p class="o">p</p>\n'),  #161 (line in Coconut source)
        (fencedDivSpec, "::: a\nb\n:::: {#c}\nd\n::::\n:::\ne",  #162 (line in Coconut source)
         '<div class="a">\n<p>b</p>\n<div id="c">\n<p>d</p>\n</div>\n</div>\n<p>e</p>\n'),  #163 (line in Coconut source)
        (bracketedSpanSpec, "[a *b*]{.c}", '<p><span class="c">a <em>b</em></span></p>\n'),  #164 (line in Coconut source)
        (rawAttributeSpec, "`<b>`{=html} `c`{=tex}\n\n```{=html}\n<hr>\n```", "<p><b> </p>\n<hr>\n"),  #165 (line in Coconut source)
        ((_coconut_op_U3c_U3e)(autoIdentifiersSpec, implicitHeadingReferencesSpec), "# Où est *A*? :-)\n\n[où est *A*? :-)]\n\n# Où est A",  #166 (line in Coconut source)
         '<h1 id="où-est-a--">Où est <em>A</em>? :-)</h1>\n<p><a href="#o%C3%B9-est-a--">où est <em>A</em>? :-)</a></p>\n'  #167 (line in Coconut source)
         + '<h1 id="où-est-a">Où est A</h1>\n'),  #168 (line in Coconut source)
        (autoIdentifiersAsciiSpec, "# Où\n# Ou", '<h1 id="ou">Où</h1>\n<h1 id="ou-1">Ou</h1>\n')])  #169 (line in Coconut source)
def test_extensions(spec, text, expected):  #172 (line in Coconut source)
    assert html(text, spec) == expected  #173 (line in Coconut source)



def test_alerts():  #176 (line in Coconut source)
    shown = html("> [!TIP]\n> a\n", alertSpec)  #177 (line in Coconut source)
    assert shown.startswith('<div class="alert alert-tip">\n<p class="alert-title">\n<svg viewBox="0 0 16 16"')  #178 (line in Coconut source)
    assert shown.endswith("Tip</p>\n<p>a</p>\n</div>\n")  #179 (line in Coconut source)
    assert html("> [!OTHER]\n", alertSpec) == "<blockquote>\n<p>[!OTHER]</p>\n</blockquote>\n"  #180 (line in Coconut source)



def test_github():  #183 (line in Coconut source)
    text = "# A b\n\n- [x] ~~c~~ :+1:\n\n|d|\n|-|\n|www.e.f|\n"  #184 (line in Coconut source)
    shown = html(text, gfmExtensions)  #185 (line in Coconut source)
    assert '<h1 id="a-b">' in shown, _coconut_assert_msg('\'<h1 id="a-b">\' in shown', 'shown', shown)  #186 (line in Coconut source)
    assert "<del>c</del>" in shown and 'data-emoji="+1"' in shown  #187 (line in Coconut source)
    assert '<td><a href="http://www.e.f">www.e.f</a></td>' in shown, _coconut_assert_msg('\'<td><a href="http://www.e.f">www.e.f</a></td>\' in shown', 'shown', shown)  #188 (line in Coconut source)



def test_footnotes_that_use_each_other():  #191 (line in Coconut source)
    text = "[^a]\n\n[^a]: x[^b]\n\n[^b]: y[^a]\n"  #192 (line in Coconut source)
    shown = html(text, footnoteSpec, footnoteSpec)  #193 (line in Coconut source)
    assert shown.count('<section class="footnotes">') == 1  #194 (line in Coconut source)
    assert shown.count('<div class="footnote" id=') == 2  #195 (line in Coconut source)
    assert shown.count('href="#fn-a"') == 2 and shown.count('href="#fn-b"') == 1  #196 (line in Coconut source)
# (a note in itself is only text)
    assert "<p>x[^a]</p>" in html("[^a]\n\n[^a]: x[^a]\n", footnoteSpec)  #198 (line in Coconut source)



def test_several_files():  #201 (line in Coconut source)
    toks = tokenize("one/a.md", "[x](y.md) [z]\n\n") + tokenize(  #202 (line in Coconut source)
        "two/b.md", "[z]: w.png\n\n![i](j.png) [k](/l) [m](http://n)\n")  #203 (line in Coconut source)
    done = parsed(parseCommonmarkWith(Html, (_coconut_op_U3c_U3e)(rebaseRelativePathsSpec, defaultSyntaxSpec), toks))  #205 (line in Coconut source)
    assert renderHtml(done) == (  #206 (line in Coconut source)
        '<p><a href="one/y.md">x</a> <a href="two/w.png">z</a></p>\n'  #207 (line in Coconut source)
        + '<p><img src="two/j.png" alt="i" /> <a href="/l">k</a> <a href="http://n">m</a></p>\n')  #208 (line in Coconut source)



def test_source_positions():  #212 (line in Coconut source)
    done = parsed(commonmark(RangedHtml, "f", "> *a*\n> b\n"))  #213 (line in Coconut source)
    assert renderHtml(done) == (  #214 (line in Coconut source)
        '<blockquote data-sourcepos="f@1:1-3:1">\n<p data-sourcepos="f@1:3-2:1;2:3-3:1"><em data-sourcepos="f@1:3-1:6">'  #215 (line in Coconut source)
        + '<span data-sourcepos="f@1:4-1:5">a</span></em>\n<span data-sourcepos="f@2:3-2:4">b</span></p>\n</blockquote>\n')  #216 (line in Coconut source)



def test_source_map():  #220 (line in Coconut source)
    syntax = (_coconut_op_U3c_U3e)((_coconut_op_U3c_U3e)(pipeTableSpec, mathSpec), defaultSyntaxSpec)  #221 (line in Coconut source)
    done, found = runWithSourceMap(  #222 (line in Coconut source)
        parsed(commonmarkWith(withSourceMap(Html), syntax, "", "# *a*\n\n|b|\n|-|\n|$c$|\n")))  #223 (line in Coconut source)
    assert renderHtml(done).startswith("<h1><em>a</em></h1>\n<table>")  #225 (line in Coconut source)
    names = {(pos.sourceLine, pos.sourceColumn): both for pos, both in found.unSourceMap.items()}  #226 (line in Coconut source)
    assert names[1, 1] == (("heading1",), ())  #227 (line in Coconut source)
    assert names[1, 3] == (("emph",), ())  #228 (line in Coconut source)
    assert names[1, 4] == (("str",), ())  #229 (line in Coconut source)
    assert names[1, 5] == ((), ("str",))  #230 (line in Coconut source)
    assert names[1, 6] == ((), ("emph",))  #231 (line in Coconut source)
    assert names[5, 2] == (("inlineMath",), ())  #232 (line in Coconut source)



def test_a_type_of_your_own():  #235 (line in Coconut source)
    class Words(_coconut.collections.namedtuple("Words", ('words',))):  #236 (line in Coconut source)
        __slots__ = ()  #236 (line in Coconut source)
        _coconut_is_data = True  #236 (line in Coconut source)
        __match_args__ = ('words',)  #236 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #236 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #236 (line in Coconut source)
        def __eq__(self, other):  #236 (line in Coconut source)
            return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #236 (line in Coconut source)
        def __hash__(self):  #236 (line in Coconut source)
            return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #236 (line in Coconut source)
        if not TYPE_CHECKING:  #236 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #236 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #236 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #236 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #236 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #236 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (words,) = _coconut.data_field_getters(1)  #236 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #236 (line in Coconut source)

        @_coconut_tco  #237 (line in Coconut source)
        def __mappend__(self, other):  #237 (line in Coconut source)
            return _coconut_tail_call_of(Words)(self.words + other.words)  #237 (line in Coconut source)


        @staticmethod  #239 (line in Coconut source)
        @_coconut_tco  #240 (line in Coconut source)
        def __mempty__():  #240 (line in Coconut source)
            return _coconut_tail_call_of(Words)(())  #240 (line in Coconut source)


        @staticmethod  #242 (line in Coconut source)
        @_coconut_tco  #243 (line in Coconut source)
        def __inlineText__(text):  #243 (line in Coconut source)
            return _coconut_tail_call_of(Words)((text,) if text.isalpha() else ())  #243 (line in Coconut source)


        @staticmethod  #245 (line in Coconut source)
        @_coconut_tco  #246 (line in Coconut source)
        def __entity__(_text):  #246 (line in Coconut source)
            return _coconut_tail_call_of(Words)(())  #246 (line in Coconut source)


        @staticmethod  #248 (line in Coconut source)
        @_coconut_tco  #249 (line in Coconut source)
        def __escapedChar__(_char):  #249 (line in Coconut source)
            return _coconut_tail_call_of(Words)(())  #249 (line in Coconut source)


        @staticmethod  #251 (line in Coconut source)
        @_coconut_tco  #252 (line in Coconut source)
        def __lineBreak__():  #252 (line in Coconut source)
            return _coconut_tail_call_of(Words)(())  #252 (line in Coconut source)


        @staticmethod  #254 (line in Coconut source)
        @_coconut_tco  #255 (line in Coconut source)
        def __softBreak__():  #255 (line in Coconut source)
            return _coconut_tail_call_of(Words)(())  #255 (line in Coconut source)


        @staticmethod  #257 (line in Coconut source)
        @_coconut_tco  #258 (line in Coconut source)
        def __code__(_text):  #258 (line in Coconut source)
            return _coconut_tail_call_of(Words)(())  #258 (line in Coconut source)


        @_coconut_tco  #260 (line in Coconut source)
        def __emph__(self):  #260 (line in Coconut source)
            return _coconut_tail_call_of(Words)(tuple((word.upper() for word in self.words)))  #260 (line in Coconut source)


        def __link__(self, _target, _title):  #262 (line in Coconut source)
            return self  #262 (line in Coconut source)


        @staticmethod  #264 (line in Coconut source)
        def __paragraph__(inlines):  #265 (line in Coconut source)
            return inlines  #265 (line in Coconut source)


        @staticmethod  #267 (line in Coconut source)
        def __heading__(_level, inlines):  #268 (line in Coconut source)
            return inlines  #268 (line in Coconut source)


    assert parsed(commonmark(Words, "", "# a *b*\n\n[c](d) `e` f")) == Words(("a", "B", "c", "f"))  #270 (line in Coconut source)



def test_syntax_of_your_own():  #273 (line in Coconut source)
    marked = SyntaxSpec(syntaxFormattingSpecs=[  #274 (line in Coconut source)
        FormattingSpec("=", True, True, nothing, Just(lambda x: htmlInline("mark", x)), "="),])  #275 (line in Coconut source)
    assert html("==a *b*== =c=", marked) == "<p><mark>a <em>b</em></mark> =c=</p>\n"  #277 (line in Coconut source)
# what's done with one and two of the same character can come from two extensions
    single = SyntaxSpec(  #279 (line in Coconut source)
        syntaxFormattingSpecs=[FormattingSpec("=", True, False, Just(lambda x: htmlInline("i", x)), nothing, "="),])  #280 (line in Coconut source)
    assert html("=a= ==b==", (_coconut_op_U3c_U3e)(single, marked)) == "<p><i>a</i> <mark>b</mark></p>\n"  #282 (line in Coconut source)
    assert html("a", (_coconut_op_U3c_U3e)(mempty, SyntaxSpec())) == "<p>a</p>\n"  #283 (line in Coconut source)



def test_pieces():  #286 (line in Coconut source)
    assert untokenize(tokenize("", "a  b\r\nc\td-é")) == "a  b\r\nc\td-é"  #287 (line in Coconut source)
    assert [tok.tokContents for tok in tokenize("", "ab 12, c")] == ["ab", " ", "12", ",", " ", "c", ""]  #288 (line in Coconut source)
    assert (  #289 (line in Coconut source)
        lookupEntity("amp;") == Just("&") and lookupEntity("#x41;") == Just("A") and lookupEntity("what;") == nothing)  #290 (line in Coconut source)
    refs = insertReference("Foo  bar", LinkInfo("a", ""), insertReference("x", 3, emptyReferenceMap))  #292 (line in Coconut source)
    assert lookupReference(LinkInfo, "foo BAR", refs) == Just(LinkInfo("a", ""))  #293 (line in Coconut source)
    assert lookupReference(int, "x", refs) == Just(3) and lookupReference(str, "x", refs) == nothing  #294 (line in Coconut source)
    assert escapeHtml("<a & \"b\">") == "&lt;a &amp; &quot;b&quot;&gt;"  #295 (line in Coconut source)
    assert escapeURI("/a b?c=é&d") == "/a%20b?c=%C3%A9&d"  #296 (line in Coconut source)
    assert renderHtml(addAttribute(("class", "a"), addAttribute(("class", "b"), htmlBlock("p", htmlText("<"))))) == (  #297 (line in Coconut source)
        '<p class="a b">&lt;</p>\n')  #298 (line in Coconut source)
    assert toPlainText(parsed(commonmark(Html, "", "a *b* `c` ![d](e)"))) == "a b c d"  #300 (line in Coconut source)



def test_long_and_deep():  #303 (line in Coconut source)
    assert len(html("*a **a " * 300 + "b" + " a** a*" * 300)) > 6000  #304 (line in Coconut source)
    assert html("[" * 1000 + "a" + "]" * 1000) == "<p>" + "[" * 1000 + "a" + "]" * 1000 + "</p>\n"  #305 (line in Coconut source)
    assert html(">" * 1500 + "a").count("<blockquote>") == 1500  #306 (line in Coconut source)
    assert html("a " * 20000).count("a") == 20000  #307 (line in Coconut source)
    assert html("![[]()" * 500).count('<a href="">') == 500  #308 (line in Coconut source)



def test_emojis():  #311 (line in Coconut source)
    assert emojiFromAlias("100") == Just("💯") and emojiFromAlias("saotehusatnoeus") == nothing  #312 (line in Coconut source)
    assert emojiFromAlias("rage") == emojiFromAlias("pout") == Just("😡")  #313 (line in Coconut source)
    assert aliasesFromEmoji("😡") == Just(["rage", "pout"]) and aliasesFromEmoji("oo") == nothing  #314 (line in Coconut source)
    assert replaceEmojis(lambda emoji, names: f"{names[0]}({emoji})", "myα→ 😡 is 💯") == "myα→ rage(😡) is 100(💯)"  #315 (line in Coconut source)
