#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x59ff7596

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Hakyll/Web/Feed.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Hakyll.Web.Feed (the hakyll package): RSS, Atom, and JSON feeds.

    create("rss.xml", route(idRoute), compile_(
        loadAllSnapshots("posts/*", "content")
        >>>= recentFirst
        >>>= renderRss$(FeedConfiguration(...), bodyField("description") <> defaultContext)
    ))

Each item needs $title$, $url$, $description$, and a date (see getItemUTC).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



import re as _re  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)

from prelude.base.classes import pure  #16 (line in Coconut source)
from prelude.base.do_notation import do  #17 (line in Coconut source)
from prelude.base.types import Left  #18 (line in Coconut source)
from prelude.base.types import Right  #18 (line in Coconut source)
from prelude.Hakyll.Core.Compiler import makeItem  #19 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import asCompiler  #20 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import Compiler  #20 (line in Coconut source)
from prelude.Hakyll.Core.Compiler.Internal import compilerThrow  #20 (line in Coconut source)
from prelude.Hakyll.Core.Item import Item  #21 (line in Coconut source)
from prelude.Hakyll.Web.Template import applyTemplate  #22 (line in Coconut source)
from prelude.Hakyll.Web.Template import readTemplate  #22 (line in Coconut source)
from prelude.Hakyll.Web.Template import Template  #22 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import bodyField  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import constField  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import Context  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import dateField  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import field  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import mapContextBy  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import missingField  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import StringField  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.Context import urlField  #23 (line in Coconut source)
from prelude.Hakyll.Web.Template.List import applyJoinTemplateList  #34 (line in Coconut source)
from prelude.Text.XML import parseText  #35 (line in Coconut source)
from prelude.Text.XML import ParseSettings  #35 (line in Coconut source)

_RSS = readTemplate("""\
<?xml version="1.0" encoding="utf-8"?>
<rss version="2.0" xmlns:atom="http://www.w3.org/2005/Atom"
    xmlns:dc="http://purl.org/dc/elements/1.1/">
    <channel>
        <title>$title$</title>
        <link>$root$</link>
        <description><![CDATA[$description$]]></description>
        <atom:link href="$root$$url$" rel="self"
                   type="application/rss+xml" />
        <lastBuildDate>$updated$</lastBuildDate>
        $body$
    </channel>
</rss>
""")  #51 (line in Coconut source)

_RSS_ITEM = readTemplate("""\
<item>
    <title>$title$</title>
    <link>$root$$url$</link>
    <description><![CDATA[$description$]]></description>
    <pubDate>$published$</pubDate>
    <guid>$root$$url$</guid>
    <dc:creator>$authorName$</dc:creator>
</item>
""")  #62 (line in Coconut source)

_ATOM = readTemplate("""\
<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
    <title>$title$</title>
    <subtitle><![CDATA[$description$]]></subtitle>
    <link href="$root$$url$" rel="self" />
    <link href="$root$" />
    <id>$root$$url$</id>
    <author>
        <name>$authorName$</name>
        $if(authorEmail)$
        <email>$authorEmail$</email>
        $endif$
    </author>
    <updated>$updated$</updated>
    $body$
</feed>
""")  #81 (line in Coconut source)

_ATOM_ITEM = readTemplate("""\
<entry>
    <title>$title$</title>
    <link href="$root$$url$" />
    <id>$root$$url$</id>
    <published>$published$</published>
    <updated>$updated$</updated>
    <summary type="html"><![CDATA[$description$]]></summary>
</entry>
""")  #92 (line in Coconut source)

_JSON = readTemplate("""\
{
    "version": "https://www.jsonfeed.org/version/1.1",
    "title": "$title$",
    "description": "$description$",
    "home_page_url": "$root$",
    "feed_url": "$root$$url$",
    $if(authorName)$
    "authors": [
        {
            "name": "$authorName$"
            $if(authorEmail)$
            , "url": "mailto:$authorEmail$"
            $endif$
        }
    ],
    $endif$
    "items": [ $body$ ]
}
""")  #113 (line in Coconut source)

_JSON_ITEM = readTemplate("""\
{
    "id": "$root$$url$",
    "url": "$root$$url$",
    "content_html": "$description$",
    "title": "$title$",
    "date_published": "$published$",
    "date_modified": "$updated$"
}
""")  #124 (line in Coconut source)


class FeedConfiguration(_coconut.NamedTuple("FeedConfiguration", [("feedTitle", 'str'), ("feedDescription", 'str'), ("feedAuthorName", 'str'), ("feedAuthorEmail", 'str'), ("feedRoot", 'str')])):  #127 (line in Coconut source)
    """
    data FeedConfiguration = FeedConfiguration {
        feedTitle :: String,
        feedDescription :: String,
        feedAuthorName :: String,
        feedAuthorEmail :: String,  -- "" to leave it out
        feedRoot :: String  -- the site's URL, such as "https://example.com"
    }
    """  #142 (line in Coconut source)


    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('feedTitle', 'feedDescription', 'feedAuthorName', 'feedAuthorEmail', 'feedRoot')  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        feedTitle: str  #127 (line in Coconut source)
        feedDescription: str  #127 (line in Coconut source)
        feedAuthorName: str  #127 (line in Coconut source)
        feedAuthorEmail: str  #127 (line in Coconut source)
        feedRoot: str  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (feedTitle, feedDescription, feedAuthorName, feedAuthorEmail, feedRoot,) = _coconut.data_field_getters(5)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('feedTitle', 'feedDescription', 'feedAuthorName', 'feedAuthorEmail', 'feedRoot'))  #127 (line in Coconut source)

def _joined(contexts: _coconut.typing.Sequence[Context[T.Any]]) -> Context[T.Any]:  #145 (line in Coconut source)
    return reduce(  #145 (line in Coconut source)
        lambda x, y: x.__mappend__(y), contexts)  #146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #145 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def _with_dates(fmt: str, context: Context[str]) -> Context[str]:  #150 (line in Coconut source)
    return _coconut_tail_call_of(_joined)([  #150 (line in Coconut source)
        context, dateField("published", fmt), dateField("updated", fmt)])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_dates)  #150 (line in Coconut source)


@do  #155 (line in Coconut source)
async def _render_feed(  #156 (line in Coconut source)
    delimiter: str,  #157 (line in Coconut source)
    feed_template: Template,  #158 (line in Coconut source)
    item_template: Template,  #159 (line in Coconut source)
    config: FeedConfiguration,  #160 (line in Coconut source)
    context: Context[str],  #161 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #162 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #163 (line in Coconut source)
    author = [  #164 (line in Coconut source)
        constField("authorName", config.feedAuthorName),  #165 (line in Coconut source)
        constField("authorEmail", config.feedAuthorEmail) if config.feedAuthorEmail  #166 (line in Coconut source)
        else missingField]  #167 (line in Coconut source)
    item_context = _joined([context, constField("root", config.feedRoot), *author])  #169 (line in Coconut source)

    @do  #171 (line in Coconut source)
    async def updated() -> Compiler[str]:  #172 (line in Coconut source)
        if not items:  #173 (line in Coconut source)
            return pure("Unknown")  #174 (line in Coconut source)
        found = await asCompiler(item_context.unContext("updated", [], items[0]))  #175 (line in Coconut source)
        return (  #176 (line in Coconut source)
            pure(found.text) if (isinstance)(found, StringField)  #177 (line in Coconut source)
            else Compiler.__fail__("Hakyll.Web.Feed.renderFeed: Internal error"))  #178 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(updated, None, lambda: {"Compiler": lambda: Compiler, "str": lambda: str})  #171 (line in Coconut source)


    text = await applyJoinTemplateList(delimiter, item_template, item_context, items)  #181 (line in Coconut source)
    body = await makeItem(text)  #182 (line in Coconut source)
    return applyTemplate(feed_template, _joined([  #183 (line in Coconut source)
        bodyField("body"),  #184 (line in Coconut source)
        constField("title", config.feedTitle),  #185 (line in Coconut source)
        constField("description", config.feedDescription),  #186 (line in Coconut source)
        *author,  #187 (line in Coconut source)
        constField("root", config.feedRoot),  #188 (line in Coconut source)
        urlField("url"),  #189 (line in Coconut source)
        field("updated", lambda _: updated()),  #190 (line in Coconut source)
        missingField]),  #191 (line in Coconut source)
        body)  #192 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_feed)  #155 (line in Coconut source)


def _protected(items: _coconut.typing.Sequence[Item[str]]) -> T.List[Item[str]]:  #195 (line in Coconut source)
    return [item.__fmap__(((lambda _coconut_obj: _coconut_obj.replace("]]>", "]]&gt;")) if TYPE_CHECKING else _coconut.operator.methodcaller("replace", "]]>", "]]&gt;"))) for item in items]  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_protected)  #195 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def validateXMLFeed(item: Item[str]) -> Compiler[Item[str]]:  #200 (line in Coconut source)
    """
    validateXMLFeed :: Item String -> Compiler (Item String)
    -- fails if it isn't XML
    """  #204 (line in Coconut source)
    _coconut_case_match_to_0 = parseText(ParseSettings(), item.itemBody)  #205 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #206 (line in Coconut source)
    if TYPE_CHECKING:  #206 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #206 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #206 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #206 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #206 (line in Coconut source)
            _coconut_case_match_check_0 = True  #206 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #206 (line in Coconut source)
        return _coconut_tail_call_of(Compiler.__pure__)(item)  #207 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_sentinel  #208 (line in Coconut source)
            err = _coconut_sentinel  #208 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #208 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #208 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_1[0]  #208 (line in Coconut source)
                _coconut_case_match_check_0 = True  #208 (line in Coconut source)
        if _coconut_case_match_check_0:  #208 (line in Coconut source)
            err = _coconut_match_set_name_err  #208 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #208 (line in Coconut source)
            return _coconut_tail_call_of(compilerThrow)([  #209 (line in Coconut source)
                "Generated feed contains invalid XML (perhaps you did not escape a metadata field?)",  #210 (line in Coconut source)
                str(err)])  #211 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #205 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #205 (line in Coconut source)
                _coconut.match_already_handled()  #205 (line in Coconut source)
            else:  #205 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #205 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #205 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(validateXMLFeed)  #200 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def renderRssWithTemplatesNoValidate(  #215 (line in Coconut source)
    feed_template: Template,  #216 (line in Coconut source)
    item_template: Template,  #217 (line in Coconut source)
    config: FeedConfiguration,  #218 (line in Coconut source)
    context: Context[str],  #219 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #220 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #221 (line in Coconut source)
    """
    renderRssWithTemplatesNoValidate :: Template -> Template -> FeedConfiguration
        -> Context String -> [Item String] -> Compiler (Item String)
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_render_feed)(  #226 (line in Coconut source)
        "", feed_template, item_template, config,  #227 (line in Coconut source)
        _with_dates("%a, %d %b %Y %H:%M:%S UT", context), _protected(items))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRssWithTemplatesNoValidate)  #215 (line in Coconut source)


@_coconut_tco  #232 (line in Coconut source)
def renderRssWithTemplates(  #232 (line in Coconut source)
    feed_template: Template,  #233 (line in Coconut source)
    item_template: Template,  #234 (line in Coconut source)
    config: FeedConfiguration,  #235 (line in Coconut source)
    context: Context[str],  #236 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #237 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #238 (line in Coconut source)
    """
    renderRssWithTemplates :: Template -> Template -> FeedConfiguration
        -> Context String -> [Item String] -> Compiler (Item String)
    """  #242 (line in Coconut source)
    return _coconut_tail_call_of(renderRssWithTemplatesNoValidate(  #243 (line in Coconut source)
        feed_template, item_template, config, context, items  #244 (line in Coconut source)
        ).__bind__)(validateXMLFeed)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRssWithTemplates)  #232 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def renderAtomWithTemplatesNoValidate(  #248 (line in Coconut source)
    feed_template: Template,  #249 (line in Coconut source)
    item_template: Template,  #250 (line in Coconut source)
    config: FeedConfiguration,  #251 (line in Coconut source)
    context: Context[str],  #252 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #253 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #254 (line in Coconut source)
    """
    renderAtomWithTemplatesNoValidate :: Template -> Template -> FeedConfiguration
        -> Context String -> [Item String] -> Compiler (Item String)
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_render_feed)(  #259 (line in Coconut source)
        "", feed_template, item_template, config,  #260 (line in Coconut source)
        _with_dates("%Y-%m-%dT%H:%M:%SZ", context), _protected(items))  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAtomWithTemplatesNoValidate)  #248 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def renderAtomWithTemplates(  #265 (line in Coconut source)
    feed_template: Template,  #266 (line in Coconut source)
    item_template: Template,  #267 (line in Coconut source)
    config: FeedConfiguration,  #268 (line in Coconut source)
    context: Context[str],  #269 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #270 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #271 (line in Coconut source)
    """
    renderAtomWithTemplates :: Template -> Template -> FeedConfiguration
        -> Context String -> [Item String] -> Compiler (Item String)
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(renderAtomWithTemplatesNoValidate(  #276 (line in Coconut source)
        feed_template, item_template, config, context, items  #277 (line in Coconut source)
        ).__bind__)(validateXMLFeed)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAtomWithTemplates)  #265 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def renderJsonWithTemplates(  #281 (line in Coconut source)
    feed_template: Template,  #282 (line in Coconut source)
    item_template: Template,  #283 (line in Coconut source)
    config: FeedConfiguration,  #284 (line in Coconut source)
    context: Context[str],  #285 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #286 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #287 (line in Coconut source)
    """
    renderJsonWithTemplates :: Template -> Template -> FeedConfiguration
        -> Context String -> [Item String] -> Compiler (Item String)
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(_render_feed)(  #292 (line in Coconut source)
        ", ", feed_template, item_template, config,  #293 (line in Coconut source)
        mapContextBy(  #294 (line in Coconut source)
            (_coconut_complex_partial(_coconut.operator.eq, {1: "description"}, 2, ())), _escaped, _with_dates("%Y-%m-%dT%H:%M:%SZ", context)),  #295 (line in Coconut source)
        items)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderJsonWithTemplates)  #281 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def _escaped(text: str) -> str:  #301 (line in Coconut source)
    return _coconut_tail_call_of(_re.sub)(  #301 (line in Coconut source)
        r"[\x00-\x1f]", lambda found: "\\u%04X" % ord(found[0]),  #302 (line in Coconut source)
        text.replace("\\", "\\\\").replace('"', '\\"'))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped)  #301 (line in Coconut source)


@_coconut_tco  #307 (line in Coconut source)
def renderRss(  #307 (line in Coconut source)
    config: FeedConfiguration,  #308 (line in Coconut source)
    context: Context[str],  #309 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #310 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #311 (line in Coconut source)
    """
    renderRss :: FeedConfiguration -> Context String -> [Item String] -> Compiler (Item String)
    -- which has to be XML in the end, so escape what isn't meant as such
    """  #315 (line in Coconut source)
    return _coconut_tail_call_of(renderRssWithTemplates)(_RSS, _RSS_ITEM, config, context, items)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRss)  #307 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def renderRssNoValidate(  #319 (line in Coconut source)
    config: FeedConfiguration,  #320 (line in Coconut source)
    context: Context[str],  #321 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #322 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #323 (line in Coconut source)
    """
    renderRssNoValidate :: FeedConfiguration -> Context String -> [Item String] -> Compiler (Item String)
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(renderRssWithTemplatesNoValidate)(_RSS, _RSS_ITEM, config, context, items)  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderRssNoValidate)  #319 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def renderAtom(  #330 (line in Coconut source)
    config: FeedConfiguration,  #331 (line in Coconut source)
    context: Context[str],  #332 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #333 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #334 (line in Coconut source)
    """
    renderAtom :: FeedConfiguration -> Context String -> [Item String] -> Compiler (Item String)
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(renderAtomWithTemplates)(_ATOM, _ATOM_ITEM, config, context, items)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAtom)  #330 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def renderAtomNoValidate(  #341 (line in Coconut source)
    config: FeedConfiguration,  #342 (line in Coconut source)
    context: Context[str],  #343 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #344 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #345 (line in Coconut source)
    """
    renderAtomNoValidate :: FeedConfiguration -> Context String -> [Item String] -> Compiler (Item String)
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(renderAtomWithTemplatesNoValidate)(_ATOM, _ATOM_ITEM, config, context, items)  #349 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAtomNoValidate)  #341 (line in Coconut source)


@_coconut_tco  #352 (line in Coconut source)
def renderJson(  #352 (line in Coconut source)
    config: FeedConfiguration,  #353 (line in Coconut source)
    context: Context[str],  #354 (line in Coconut source)
    items: _coconut.typing.Sequence[Item[str]]  #355 (line in Coconut source)
    ) -> Compiler[Item[str]]:  #356 (line in Coconut source)
    """
    renderJson :: FeedConfiguration -> Context String -> [Item String] -> Compiler (Item String)
    """  #359 (line in Coconut source)
    return _coconut_tail_call_of(renderJsonWithTemplates)(_JSON, _JSON_ITEM, config, context, items)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderJson)  #352 (line in Coconut source)


__all__ = [  #363 (line in Coconut source)
    "FeedConfiguration",  #364 (line in Coconut source)
    "validateXMLFeed",  #365 (line in Coconut source)
    "renderRssWithTemplatesNoValidate",  #366 (line in Coconut source)
    "renderRssWithTemplates",  #367 (line in Coconut source)
    "renderAtomWithTemplatesNoValidate",  #368 (line in Coconut source)
    "renderAtomWithTemplates",  #369 (line in Coconut source)
    "renderJsonWithTemplates",  #370 (line in Coconut source)
    "renderRss",  #371 (line in Coconut source)
    "renderRssNoValidate",  #372 (line in Coconut source)
    "renderAtom",  #373 (line in Coconut source)
    "renderAtomNoValidate",  #374 (line in Coconut source)
    "renderJson"]  #375 (line in Coconut source)
