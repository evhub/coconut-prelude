#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd764a98f

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_tagsoup.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Text.HTML.TagSoup, mostly the tagsoup package's own."""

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



import random  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
_coconut_star_import_0 = _coconut_star_import(_coconut.globals(), "prelude.Text.HTML.TagSoup")  # NOQA (every name)  #7 (line in Coconut source)
from prelude.Text.HTML.TagSoup import *  # NOQA (every name)  #7 (line in Coconut source)
_coconut_star_import_0.finish()  # NOQA (every name)  #7 (line in Coconut source)
from prelude.Text.HTML.TagSoup import _coconut_op_U7e_U3d_U3d  #8 (line in Coconut source)
from prelude.Text.HTML.TagSoup import _coconut_op_U7e_U2f_U3d  #8 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Entity import escapeXML  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Entity import lookupNamedEntity  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Entity import lookupNumericEntity  #9 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Match import anyAttrLit  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Match import anyAttrNameLit  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Match import getTagContent  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Match import tagOpenLit  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Match import tagOpenNameLit  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Match import tagText  #14 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Tree import TagBranch  #22 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Tree import TagLeaf  #22 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Tree import flattenTree  #22 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Tree import parseTree  #22 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Tree import renderTree  #22 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Tree import transformTree  #22 (line in Coconut source)
from prelude.Text.HTML.TagSoup.Tree import universeTree  #22 (line in Coconut source)
from prelude.Text.StringLike import castString  #31 (line in Coconut source)
from prelude.Text.StringLike import cons  #31 (line in Coconut source)
from prelude.Text.StringLike import strMap  #31 (line in Coconut source)
from prelude.Text.StringLike import uncons  #31 (line in Coconut source)
from prelude.tests.helpers import raised  #32 (line in Coconut source)


def test_parse() -> None:  #35 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[str, T.List[Tag[str]]])] = [  #36 (line in Coconut source)
        ("<!DOCTYPE TEST>", [TagOpen("!DOCTYPE", [("TEST", ""),]),]),  #37 (line in Coconut source)
        ('<test "foo bar">', [TagOpen("test", [('"foo', ""), ('bar"', "")]),]),  #38 (line in Coconut source)
        ('<test baz "foo">', [TagOpen("test", [("baz", ""), ('"foo"', "")]),]), (  #39 (line in Coconut source)
            "<test bar=''' />",  #41 (line in Coconut source)
            [TagOpen("test", [("bar", ""), ("'", "")]), TagClose("test")]),  #42 (line in Coconut source)
        ("<test2 ''>", [TagOpen("test2", [("''", ""),]),]),  #44 (line in Coconut source)
        ("</test foo>", [TagClose("test"),]),  #45 (line in Coconut source)
        ("<test/>", [TagOpen("test", []), TagClose("test")]),  #46 (line in Coconut source)
        ("<test1 a = b>", [TagOpen("test1", [("a", "b"),]),]),  #47 (line in Coconut source)
        ("hello &amp; world", [TagText("hello & world"),]),  #48 (line in Coconut source)
        ("hello &#64; world", [TagText("hello @ world"),]),  #49 (line in Coconut source)
        ("hello &#X40; world", [TagText("hello @ world"),]),  #50 (line in Coconut source)
        ("hello &haskell; world", [TagText("hello &haskell; world"),]),  #51 (line in Coconut source)
        ("hello \n\t world", [TagText("hello \n\t world"),]), (  #52 (line in Coconut source)
            "<a href=http://www.google.com>",  #54 (line in Coconut source)
            [TagOpen("a", [("href", "http://www.google.com"),]),]),  #55 (line in Coconut source)
        ('<foo bar="bar&#54;baz">', [TagOpen("foo", [("bar", "bar6baz"),]),]),  #57 (line in Coconut source)
        ('<foo bar="bar&amp;baz">', [TagOpen("foo", [("bar", "bar&baz"),]),]),  #58 (line in Coconut source)
        ("hey &how are you", [TagText("hey &how are you"),]),  #59 (line in Coconut source)
        ("hey &how; are you", [TagText("hey &how; are you"),]),  #60 (line in Coconut source)
        ("hey &amp are you", [TagText("hey & are you"),]),  #61 (line in Coconut source)
        ("&nwarr;x&ngeqq;", [TagText("\u2196x\u2267\u0338"),]),  #62 (line in Coconut source)
        ("test &#10933649; test", [TagText("test ? test"),]), (  #63 (line in Coconut source)
            '<a href="series.php?view=single&ID=72710">',  #65 (line in Coconut source)
            [TagOpen("a", [("href", "series.php?view=single&ID=72710"),]),]), (  #66 (line in Coconut source)
            '<!DOCTYPE HTML PUBLIC "-//W3C//DTD HTML 4.01//EN" "http://www.w3.org/TR/html4/strict.dtd">',  #69 (line in Coconut source)
            [TagOpen("!DOCTYPE", [  #70 (line in Coconut source)
                ("HTML", ""), ("PUBLIC", ""), ("", "-//W3C//DTD HTML 4.01//EN"),  #71 (line in Coconut source)
                ("", "http://www.w3.org/TR/html4/strict.dtd")]),]), (  #72 (line in Coconut source)
            "<a title='foo'bar' href=correct>text", [  #76 (line in Coconut source)
                TagOpen("a", [("title", "foo"), ("bar'", ""), ("href", "correct")]),  #78 (line in Coconut source)
                TagText("text")]), (  #79 (line in Coconut source)
            "<test><![CDATA[Anything goes, <em>even hidden markup</em> &amp; entities]]> but this is outside</test>", [  #83 (line in Coconut source)
                TagOpen("test", []),  #85 (line in Coconut source)
                TagText(  #86 (line in Coconut source)
                    "Anything goes, <em>even hidden markup</em> &amp; entities but this is outside"),  #87 (line in Coconut source)
                TagClose("test")]),  #89 (line in Coconut source)
        ('<a \r\n href="url">', [TagOpen("a", [("href", "url"),]),]), (  #92 (line in Coconut source)
            "<a href='random.php'><img src='strips/130307.jpg' alt='nukular bish'' title='' /></a>", [  #94 (line in Coconut source)
                TagOpen("a", [("href", "random.php"),]),  #96 (line in Coconut source)
                TagOpen(  #97 (line in Coconut source)
                    "img", [  #98 (line in Coconut source)
                        ("src", "strips/130307.jpg"),  #100 (line in Coconut source)
                        ("alt", "nukular bish"),  #101 (line in Coconut source)
                        ("'", ""),  #102 (line in Coconut source)
                        ("title", "")]),  #103 (line in Coconut source)
                TagClose("img"), TagClose("a")]), (  #106 (line in Coconut source)
            "<p>some text</p\n<img alt='&lt; &yyy; &gt;' src=\"abc.gif\">",  #110 (line in Coconut source)
            [TagOpen("p", []), TagText("some text"), TagClose("p")]), (  #111 (line in Coconut source)
            "<script> if (x<bomb) </script>",  #114 (line in Coconut source)
            [TagOpen("script", []), TagText(" if (x<bomb) "), TagClose("script")]),  #115 (line in Coconut source)
        ("<script> if (x<bomb) ", [TagOpen("script", []), TagText(" if (x<bomb) ")]), (  #117 (line in Coconut source)
            "<SCRIPT language=foo> if (x<bomb) </SCRIPT>", [  #119 (line in Coconut source)
                TagOpen("SCRIPT", [("language", "foo"),]),  #121 (line in Coconut source)
                TagText(" if (x<bomb) "),  #122 (line in Coconut source)
                TagClose("SCRIPT")]), (  #123 (line in Coconut source)
            "<script /><test>",  #127 (line in Coconut source)
            [TagOpen("script", []), TagClose("script"), TagOpen("test", [])]),  #128 (line in Coconut source)
        ("one &mid; two", [TagText("one \u2223 two"),]),  #130 (line in Coconut source)
        ("one &mid two", [TagText("one &mid two"),]),  #131 (line in Coconut source)
        ("one &micro two", [TagText("one \xb5 two"),]),  #132 (line in Coconut source)
        ("<!-- a -- b --->", [TagComment(" a -- b -"),]),  #133 (line in Coconut source)
        ("", [])]  #134 (line in Coconut source)
    assert [(page, parseTags(page)) for page, tags in cases if parseTags(page) != tags] == []  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parse)  #35 (line in Coconut source)


def test_positions() -> None:  #139 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def tags(page: str) -> T.List[Tag[str]]:  #140 (line in Coconut source)
        return _coconut_tail_call_of(parseTagsOptions)(  #140 (line in Coconut source)
            ParseOptions(optTagPosition=True), page)  #141 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(tags, None, lambda: {"str": lambda: str, "T": lambda: T, "Tag": lambda: Tag})  #140 (line in Coconut source)


    a = [TagPosition(1, 1), TagOpen("a", [])]  #144 (line in Coconut source)
    div = [TagPosition(1, 1), TagOpen("div", [])]  #145 (line in Coconut source)
    cases: T.List[(_coconut.typing.Tuple[str, T.List[Tag[str]]])] = [(  #146 (line in Coconut source)
            "<a>&</a>",  #148 (line in Coconut source)
            [*a, TagPosition(1, 4), TagText("&"), TagPosition(1, 5), TagClose("a")]),  #149 (line in Coconut source)
        ("<a>&#z", [*a, TagPosition(1, 4), TagText("&#z")]),  #151 (line in Coconut source)
        ("<a>&xz", [*a, TagPosition(1, 4), TagText("&xz")]),  #152 (line in Coconut source)
        ("<a>&", [*a, TagPosition(1, 4), TagText("&")]),  #153 (line in Coconut source)
        ("<a>&1", [*a, TagPosition(1, 4), TagText("&1")]),  #154 (line in Coconut source)
        ("<a>&amp;", [*a, TagPosition(1, 4), TagText("&")]), (  #155 (line in Coconut source)
            "<div><!--foo-->bar</div>", [  #157 (line in Coconut source)
                *div,  #159 (line in Coconut source)
                TagPosition(1, 6),  #160 (line in Coconut source)
                TagComment("foo"),  #161 (line in Coconut source)
                TagPosition(1, 16),  #162 (line in Coconut source)
                TagText("bar"),  #163 (line in Coconut source)
                TagPosition(1, 19),  #164 (line in Coconut source)
                TagClose("div")]),  #165 (line in Coconut source)
        ("<div><?foo</div>", [*div, TagPosition(1, 6), TagOpen("?foo<", [("div", ""),])]), (  #168 (line in Coconut source)
            "<div><?</div>",  #170 (line in Coconut source)
            [*div, TagPosition(1, 6), TagText("<?"), TagPosition(1, 8), TagClose("div")]),  #171 (line in Coconut source)
        ("<div><!</div>", [*div, TagPosition(1, 6), TagComment("</div")]),  #173 (line in Coconut source)
        ("<![CDATA[x]]>", [TagPosition(1, 10), TagText("x")]),  #174 (line in Coconut source)
        ("<!html>", [TagPosition(1, 1), TagOpen("!html", [])]), (  #175 (line in Coconut source)
            "\n\t<b>",  #177 (line in Coconut source)
            [TagPosition(1, 1), TagText("\n\t"), TagPosition(2, 9), TagOpen("b", [])])]  #178 (line in Coconut source)
    assert [tags(page) for page, _ in cases] == [found for _, found in cases]  #181 (line in Coconut source)
    assert parseTagsOptions(ParseOptions(True, True), "neil &foo bar") == [  #182 (line in Coconut source)
        TagPosition(1, 1),  #183 (line in Coconut source)
        TagText("neil &foo bar"),  #184 (line in Coconut source)
        TagPosition(1, 6),  #185 (line in Coconut source)
        TagWarning("Unknown entity: foo"),  #186 (line in Coconut source)
        TagPosition(1, 6), TagWarning('Expected ";"')]  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_positions)  #139 (line in Coconut source)


def test_options() -> None:  #191 (line in Coconut source)
    generator = random.Random(1)  #192 (line in Coconut source)
    pieces = [  #193 (line in Coconut source)
        "<",  #194 (line in Coconut source)
        ">",  #195 (line in Coconut source)
        "/",  #196 (line in Coconut source)
        "&",  #197 (line in Coconut source)
        ";",  #198 (line in Coconut source)
        "#",  #199 (line in Coconut source)
        "x",  #200 (line in Coconut source)
        "'",  #201 (line in Coconut source)
        '"',  #202 (line in Coconut source)
        "=",  #203 (line in Coconut source)
        "?",  #204 (line in Coconut source)
        "!",  #205 (line in Coconut source)
        "-",  #206 (line in Coconut source)
        "--",  #207 (line in Coconut source)
        " ",  #208 (line in Coconut source)
        "a",  #209 (line in Coconut source)
        "amp",  #210 (line in Coconut source)
        "script",  #211 (line in Coconut source)
        "<b",  #212 (line in Coconut source)
        "</b",  #213 (line in Coconut source)
        "1", "\n", "[CDATA[", "]]>"]  #214 (line in Coconut source)
    pages = [  #216 (line in Coconut source)
        "".join(generator.choices(pieces, k=generator.randrange(20)))  #217 (line in Coconut source)
        for _ in range(1500)]  #218 (line in Coconut source)

    def is_right(options: ParseOptions, page: str) -> bool:  #221 (line in Coconut source)
        tags = parseTagsOptions(options, page)  #222 (line in Coconut source)
        others = [tag for tag in tags if not (isTagPosition(tag) or isTagWarning(tag))]  #223 (line in Coconut source)
        return (  #224 (line in Coconut source)
            (not options.optTagTextMerge or not any(  #225 (line in Coconut source)
                (isTagText(one) and isTagText(two) for one, two in zip(others, others[1:]))))  #226 (line in Coconut source)
            and (options.optTagWarning or not any(map(isTagWarning, tags)))  #228 (line in Coconut source)
            and (  #229 (line in Coconut source)
                all(  #230 (line in Coconut source)
                    (isTagPosition(tag) == (i % 2 == 0) for i, tag in enumerate(tags))  #231 (line in Coconut source)
                ) and len(tags) % 2 == 0  #232 (line in Coconut source)
                if options.optTagPosition else not any(map(isTagPosition, tags))))  #233 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_right, None, lambda: {"ParseOptions": lambda: ParseOptions, "str": lambda: str, "bool": lambda: bool})  #221 (line in Coconut source)


    options = [  #237 (line in Coconut source)
        ParseOptions(p, w, optTagTextMerge=m)  #238 (line in Coconut source)
        for p in (True, False)  #239 (line in Coconut source)
        for w in (True, False)  #240 (line in Coconut source)
        for m in (True, False)]  #241 (line in Coconut source)
    assert ([  #243 (line in Coconut source)
            (page, option)  #245 (line in Coconut source)
            for page in pages  #246 (line in Coconut source)
            for option in options  #247 (line in Coconut source)
            if not is_right(option, page)]  #248 (line in Coconut source)
        == [])  #250 (line in Coconut source)
    # what's written is read back as the same thing
    rendered = [renderTags(parseTags(page)) for page in pages]  #253 (line in Coconut source)
    assert [page for page in rendered if renderTags(parseTags(page)) != page] == []  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #191 (line in Coconut source)


def test_render() -> None:  #257 (line in Coconut source)
    cases = [  #258 (line in Coconut source)
        ("<test>", "<test>"),  #259 (line in Coconut source)
        ("<br></br>", "<br />"),  #260 (line in Coconut source)
        ("<br><b>", "<br><b>"),  #261 (line in Coconut source)
        ("<br>", "<br>"),  #262 (line in Coconut source)
        ("<script></script>", "<script></script>"),  #263 (line in Coconut source)
        ("<script>1<2</script>1<2", "<script>1<2</script>1&lt;2"),  #264 (line in Coconut source)
        ("hello & world", "hello &amp; world"),  #265 (line in Coconut source)
        ("<a href=test>", '<a href="test">'),  #266 (line in Coconut source)
        ("<a href?>", "<a href?>"),  #267 (line in Coconut source)
        ("<?xml foo?>", "<?xml foo ?>"),  #268 (line in Coconut source)
        ("<!-- neil -->", "<!-- neil -->"),  #269 (line in Coconut source)
        ('<a test="a&apos;b">', '<a test="a&#39;b">')]  #270 (line in Coconut source)
    assert [renderTags(parseTags(page)) for page, _ in cases] == [  #272 (line in Coconut source)
        html for _, html in cases]  #273 (line in Coconut source)
    assert (  #275 (line in Coconut source)
        escapeHTML("this is a &\" <test> '")  #276 (line in Coconut source)
        == "this is a &amp;&quot; &lt;test&gt; &#39;")  #277 (line in Coconut source)
    assert (  #279 (line in Coconut source)
        renderTagsOptions(RenderOptions(optMinimize=const(True)), parseTags("<p a></p>"))  #280 (line in Coconut source)
        == "<p a />")  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_render)  #257 (line in Coconut source)


def test_bytes() -> None:  #285 (line in Coconut source)
    page = "<p>caf\xe9 &rarr; ".encode() + b"\xff</p>"  #286 (line in Coconut source)
    tags = parseTags(page)  #287 (line in Coconut source)
    assert tags == [  #288 (line in Coconut source)
        TagOpen(b"p", []), TagText("caf\xe9 \u2192 ".encode() + b"\xff"), TagClose(b"p")]  #289 (line in Coconut source)
    assert renderTags(tags) == page.replace(b"&rarr;", "\u2192".encode())  #291 (line in Coconut source)
    assert (_coconut_op_U7e_U3d_U3d)(tags[0], "<p>") and innerText(tags) == tags[1][0]  #292 (line in Coconut source)
    assert (castString(str, b"a"), cons("\xe9", b"a"), uncons("ab"), uncons(b"")) == (  #293 (line in Coconut source)
        "a", b"\xc3\xa9a", Just(("a", "b")), nothing)  #294 (line in Coconut source)
    assert strMap(((lambda _coconut_obj: _coconut_obj.upper()) if TYPE_CHECKING else _coconut.operator.methodcaller("upper")), "\xe9".encode()) == "\xc9".encode()  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_bytes)  #285 (line in Coconut source)


def test_entities() -> None:  #299 (line in Coconut source)
    assert [lookupNumericEntity(x) for x in ("65", "x41", "X4e", "Haskell", "", "89439085908539082")] == [  #300 (line in Coconut source)
        Just("A"), Just("A"), Just("N"), nothing, nothing, nothing]  #301 (line in Coconut source)
    assert (lookupNamedEntity("amp"), lookupNamedEntity("haskell")) == (  #303 (line in Coconut source)
        Just("&"), nothing)  #304 (line in Coconut source)
    assert escapeXML("hello & world") == "hello &amp; world"  #306 (line in Coconut source)
    mine = parseOptionsEntities(lambda name: Just("!") if name == "me;" else nothing)  #307 (line in Coconut source)
    assert parseTagsOptions(mine, "<a b='&me;'>&me; &amp;") == [  #308 (line in Coconut source)
        TagOpen("a", [("b", "!"),]), TagText("! &amp;")]  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_entities)  #299 (line in Coconut source)


def test_combinators() -> None:  #313 (line in Coconut source)
    assert ((_coconut_op_U7e_U3d_U3d)(  #314 (line in Coconut source)
        TagText("test"), TagText(""))  #315 (line in Coconut source)
        and (_coconut_op_U7e_U3d_U3d)(TagText("test"), TagText("test"))  #316 (line in Coconut source)
        and (_coconut_op_U7e_U3d_U3d)(TagText("test"), "test"))  #317 (line in Coconut source)
    assert (_coconut_op_U7e_U2f_U3d)(TagText("test"), TagText("soup"))  #319 (line in Coconut source)
    assert (_coconut_op_U7e_U3d_U3d)(TagOpen("test", []), "<test>") and (_coconut_op_U7e_U2f_U3d)(TagOpen("test", []), "<soup>")  #320 (line in Coconut source)
    assert (_coconut_op_U7e_U3d_U3d)(TagComment("foo"), "<!--foo-->") and (_coconut_op_U7e_U2f_U3d)(TagComment("bar"), "<!--foo-->")  #321 (line in Coconut source)
    link = TagOpen("a", [("href", "/"), ("class", "x")])  #322 (line in Coconut source)
    assert [(_coconut_op_U7e_U3d_U3d)(link, html) for html in ("<a href>", "<a class=x>", "<a class=y>", "<a id>")] == [  #323 (line in Coconut source)
        True, True, False, False]  #324 (line in Coconut source)
    assert (isinstance)(raised(lambda: (_coconut_op_U7e_U3d_U3d)(link, "<a><b>")), Exception)  #326 (line in Coconut source)
    page = "<ul><li class=new>One <b>1</b></li><li>Two</li><li class=new>Three</li></ul>"  #327 (line in Coconut source)
    tags = parseTags(page)  #328 (line in Coconut source)
    items = sections((_coconut_complex_partial(_coconut_op_U7e_U3d_U3d, {1: "<li class=new>"}, 2, ())), tags)  #329 (line in Coconut source)
    assert (  #330 (line in Coconut source)
        [innerText(list(takewhile(lambda tag: (_coconut_op_U7e_U2f_U3d)(tag, "</li>"), item))) for item in items]  #331 (line in Coconut source)
        == ["One 1", "Three"])  #332 (line in Coconut source)
    assert (  #334 (line in Coconut source)
        sections((_coconut_complex_partial(_coconut.operator.eq, {1: "c"}, 2, ())), "abcbcde") == ["cbcde", "cde"]  #335 (line in Coconut source)
        and partitions((_coconut_complex_partial(_coconut.operator.eq, {1: "c"}, 2, ())), "abcbcde") == ["cb", "cde"])  #336 (line in Coconut source)
    assert (  #338 (line in Coconut source)
        (fromAttrib("href", link), fromAttrib("id", link), fromTagText(TagText("t")))  #339 (line in Coconut source)
        == ("/", "", "t"))  #340 (line in Coconut source)
    assert canonicalizeTags(parseTags("<!doctype html><P Class=A>x</P>")) == [  #342 (line in Coconut source)
        TagOpen("!DOCTYPE", [("html", ""),]),  #343 (line in Coconut source)
        TagOpen("p", [("class", "A"),]),  #344 (line in Coconut source)
        TagText("x"),  #345 (line in Coconut source)
        TagClose("p")]  #346 (line in Coconut source)
    assert tagText(const(True), TagText("test")) and tagOpenNameLit(  #348 (line in Coconut source)
        "table", TagOpen("table", [("id", "name"),]))  #349 (line in Coconut source)
    table = TagOpen("table", [("id", "name"),])  #351 (line in Coconut source)
    assert tagOpenLit("table", _coconut_partial(anyAttrLit, ("id", "name")), table) and tagOpenLit(  #352 (line in Coconut source)
        "table", _coconut_partial(anyAttrNameLit, "id"), table)  #353 (line in Coconut source)
    assert getTagContent("li", const(True), tags) == [  #355 (line in Coconut source)
        TagText("One "), TagOpen("b", []), TagText("1"), TagClose("b")]  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combinators)  #313 (line in Coconut source)


def test_tree() -> None:  #360 (line in Coconut source)
    page = "<p>a<b c=1>d</b><br>e</p></i>f"  #361 (line in Coconut source)
    trees = parseTree(page)  #362 (line in Coconut source)
    assert trees == [  #363 (line in Coconut source)
        TagBranch("p", [], [  #364 (line in Coconut source)
            TagLeaf(TagText("a")),  #365 (line in Coconut source)
            TagBranch("b", [("c", "1"),], [TagLeaf(TagText("d")),]),  #366 (line in Coconut source)
            TagLeaf(TagOpen("br", [])),  #367 (line in Coconut source)
            TagLeaf(TagText("e"))]),  #368 (line in Coconut source)
        TagLeaf(TagClose("i")), TagLeaf(TagText("f"))]  #370 (line in Coconut source)
    assert flattenTree(trees) == parseTags(page) and renderTree(trees) == page.replace(  #372 (line in Coconut source)
        "1", '"1"')  #373 (line in Coconut source)
    assert len(universeTree(trees)) == 8  #375 (line in Coconut source)
    without_b = transformTree(  #376 (line in Coconut source)
        lambda tree: tree.inside if (isinstance)(tree, TagBranch) and tree.name == "b" else [  #377 (line in Coconut source)
            tree,],  #378 (line in Coconut source)
        trees)  #380 (line in Coconut source)
    assert renderTree(without_b) == "<p>ad<br>e</p></i>f"  #382 (line in Coconut source)
    # an end that nothing began makes leaves of everything before it
    assert parseTree("<a></b></a>") == [TagLeaf(tag) for tag in parseTags("<a></b></a>")]  #384 (line in Coconut source)
    assert parseTree("<a><b></a>") == [TagBranch("a", [], [TagLeaf(TagOpen("b", [])),]),]  #385 (line in Coconut source)
    assert (  #386 (line in Coconut source)
        renderTree([tree.__fmap__(str.upper) for tree in trees[:1]])  #387 (line in Coconut source)
        == '<P>A<B C="1">D</B><BR>E</P>')  #388 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tree)  #360 (line in Coconut source)
