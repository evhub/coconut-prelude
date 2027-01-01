#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcf7b7927

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Text/RSS/Export.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.RSS.Export (the feed package): RSS 2.0 feeds as XML.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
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



from prelude.base.feeds import leaf  #5 (line in Coconut source)
from prelude.base.feeds import mb  #5 (line in Coconut source)
from prelude.base.feeds import mkAttr  #5 (line in Coconut source)
from prelude.base.feeds import node  #5 (line in Coconut source)
from prelude.base.feeds import renderFeedWith  #5 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.Data.XML.Types import Element  #7 (line in Coconut source)
from prelude.Data.XML.Types import Name  #7 (line in Coconut source)
from prelude.Data.XML.Types import Node  #7 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSS  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSCategory  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSChannel  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSCloud  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSEnclosure  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSGuid  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSImage  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSItem  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSSource  #8 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSTextInput  #8 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  #20 (line in Coconut source)

#: where RSS's content:encoded is from
contentNS: str = "http://purl.org/rss/1.0/modules/content/"  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)
#: content:encoded, which most feeds have an item's content in
contentEncoded: Name = Name("encoded", Just(contentNS), Just("content"))  #25 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #25 (line in Coconut source)


@_coconut_tco  #28 (line in Coconut source)
def qualName(name: str) -> Name:  #28 (line in Coconut source)
    """
    qualName :: Text -> Name
    -- without a namespace, as all of RSS 2.0's are
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qualName)  #28 (line in Coconut source)


@_coconut_tco  #36 (line in Coconut source)
def qualNode(name: str, nodes: _coconut.typing.Sequence[Node]) -> Element:  #36 (line in Coconut source)
    """
    qualNode :: Text -> [Node] -> Element
    """  #39 (line in Coconut source)
    return _coconut_tail_call_of(Element)(Name(name), (), nodes)  #40 (line in Coconut source)


#: xmlAttr :: Text -> Text -> Attr
if not TYPE_CHECKING: _coconut_lazy_annotate_def(qualNode)  #36 (line in Coconut source)


xmlAttr = mkAttr  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def xmlLeaf(name: str, text: str) -> Element:  #47 (line in Coconut source)
    """
    xmlLeaf :: Text -> Text -> Element
    """  #50 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(Name(name), text)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlLeaf)  #47 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _number(name: str, n: int) -> Element:  #54 (line in Coconut source)
    return _coconut_tail_call_of(xmlLeaf)(name, str(n))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #54 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def xmlRSS(feed: RSS) -> Element:  #57 (line in Coconut source)
    """
    xmlRSS :: RSS -> Element
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(node)(  #61 (line in Coconut source)
        Name("rss"),  #62 (line in Coconut source)
        [mkAttr("version", feed.rssVersion), *feed.rssAttrs],  #63 (line in Coconut source)
        [xmlChannel(feed.rssChannel), *feed.rssOther])  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlRSS)  #57 (line in Coconut source)


@_coconut_tco  #68 (line in Coconut source)
def textRSS(feed: RSS) -> Maybe[str]:  #68 (line in Coconut source)
    """
    textRSS :: RSS -> Maybe Text
    """  #71 (line in Coconut source)
    return _coconut_tail_call_of(renderFeedWith)(RenderSettings(), xmlRSS, feed)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textRSS)  #68 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def xmlChannel(channel: RSSChannel) -> Element:  #75 (line in Coconut source)
    """
    xmlChannel :: RSSChannel -> Element
    """  #78 (line in Coconut source)
    return _coconut_tail_call_of(node)(Name("channel"), (), [  #79 (line in Coconut source)
        xmlLeaf("title", channel.rssTitle),  #80 (line in Coconut source)
        xmlLeaf("link", channel.rssLink),  #81 (line in Coconut source)
        xmlLeaf("description", channel.rssDescription),  #82 (line in Coconut source)
        *map(xmlItem, channel.rssItems),  #83 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "language"), channel.rssLanguage),  #84 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "copyright"), channel.rssCopyright),  #85 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "managingEditor"), channel.rssEditor),  #86 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "webMaster"), channel.rssWebMaster),  #87 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "pubDate"), channel.rssPubDate),  #88 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "lastBuildDate"), channel.rssLastUpdate),  #89 (line in Coconut source)
        *map(xmlCategory, channel.rssCategories),  #90 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "generator"), channel.rssGenerator),  #91 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "docs"), channel.rssDocs),  #92 (line in Coconut source)
        *mb(xmlCloud, channel.rssCloud),  #93 (line in Coconut source)
        *mb(_coconut_partial(_number, "ttl"), channel.rssTTL),  #94 (line in Coconut source)
        *mb(xmlImage, channel.rssImage),  #95 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "rating"), channel.rssRating),  #96 (line in Coconut source)
        *mb(xmlTextInput, channel.rssTextInput),  #97 (line in Coconut source)
        *mb(xmlSkipHours, channel.rssSkipHours),  #98 (line in Coconut source)
        *mb(xmlSkipDays, channel.rssSkipDays),  #99 (line in Coconut source)
        *channel.rssChannelOther])  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlChannel)  #75 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def xmlItem(item: RSSItem) -> Element:  #104 (line in Coconut source)
    """
    xmlItem :: RSSItem -> Element
    -- whose content is written as content:encoded (Haskell's leaves it out)
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(node)(Name("item"), item.rssItemAttrs, [  #109 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "title"), item.rssItemTitle),  #110 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "link"), item.rssItemLink),  #111 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "description"), item.rssItemDescription),  #112 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "author"), item.rssItemAuthor),  #113 (line in Coconut source)
        *map(xmlCategory, item.rssItemCategories),  #114 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "comments"), item.rssItemComments),  #115 (line in Coconut source)
        *mb(_coconut_partial(leaf, contentEncoded), item.rssItemContent),  #116 (line in Coconut source)
        *mb(xmlEnclosure, item.rssItemEnclosure),  #117 (line in Coconut source)
        *mb(xmlGuid, item.rssItemGuid),  #118 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "pubDate"), item.rssItemPubDate),  #119 (line in Coconut source)
        *mb(xmlSource, item.rssItemSource),  #120 (line in Coconut source)
        *item.rssItemOther])  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlItem)  #104 (line in Coconut source)


@_coconut_tco  #125 (line in Coconut source)
def xmlSource(source: RSSSource) -> Element:  #125 (line in Coconut source)
    """
    xmlSource :: RSSSource -> Element
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(Name("source"), source.rssSourceTitle, [  #129 (line in Coconut source)
        mkAttr("url", source.rssSourceURL), *source.rssSourceAttrs])  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlSource)  #125 (line in Coconut source)


@_coconut_tco  #134 (line in Coconut source)
def xmlEnclosure(enclosure: RSSEnclosure) -> Element:  #134 (line in Coconut source)
    """
    xmlEnclosure :: RSSEnclosure -> Element
    """  #137 (line in Coconut source)
    return _coconut_tail_call_of(node)(Name("enclosure"), [  #138 (line in Coconut source)
        mkAttr("url", enclosure.rssEnclosureURL),  #139 (line in Coconut source)
        mkAttr("type", enclosure.rssEnclosureType),  #140 (line in Coconut source)
        *mb(lambda n: mkAttr("length", str(n)), enclosure.rssEnclosureLength),  #141 (line in Coconut source)
        *enclosure.rssEnclosureAttrs])  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlEnclosure)  #134 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def xmlCategory(category: RSSCategory) -> Element:  #146 (line in Coconut source)
    """
    xmlCategory :: RSSCategory -> Element
    """  #149 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(Name("category"), category.rssCategoryValue, [  #150 (line in Coconut source)
        *mb(_coconut_partial(mkAttr, "domain"), category.rssCategoryDomain), *category.rssCategoryAttrs])  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlCategory)  #146 (line in Coconut source)


@_coconut_tco  #155 (line in Coconut source)
def xmlGuid(guid: RSSGuid) -> Element:  #155 (line in Coconut source)
    """
    xmlGuid :: RSSGuid -> Element
    """  #158 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(Name("guid"), guid.rssGuidValue, [  #159 (line in Coconut source)
        *mb(  #160 (line in Coconut source)
            lambda permanent: mkAttr("isPermaLink", "true" if permanent else "false"),  #161 (line in Coconut source)
            guid.rssGuidPermanentURL),  #162 (line in Coconut source)
        *guid.rssGuidAttrs])  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlGuid)  #155 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def xmlImage(image: RSSImage) -> Element:  #168 (line in Coconut source)
    """
    xmlImage :: RSSImage -> Element
    """  #171 (line in Coconut source)
    return _coconut_tail_call_of(node)(Name("image"), (), [  #172 (line in Coconut source)
        xmlLeaf("url", image.rssImageURL),  #173 (line in Coconut source)
        xmlLeaf("title", image.rssImageTitle),  #174 (line in Coconut source)
        xmlLeaf("link", image.rssImageLink),  #175 (line in Coconut source)
        *mb(_coconut_partial(_number, "width"), image.rssImageWidth),  #176 (line in Coconut source)
        *mb(_coconut_partial(_number, "height"), image.rssImageHeight),  #177 (line in Coconut source)
        *mb(_coconut_partial(xmlLeaf, "description"), image.rssImageDesc),  #178 (line in Coconut source)
        *image.rssImageOther])  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlImage)  #168 (line in Coconut source)


@_coconut_tco  #183 (line in Coconut source)
def xmlCloud(cloud: RSSCloud) -> Element:  #183 (line in Coconut source)
    """
    xmlCloud :: RSSCloud -> Element
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(node)(Name("cloud"), [  #187 (line in Coconut source)
        *mb(_coconut_partial(mkAttr, "domain"), cloud.rssCloudDomain),  #188 (line in Coconut source)
        *mb(_coconut_partial(mkAttr, "port"), cloud.rssCloudPort),  #189 (line in Coconut source)
        *mb(_coconut_partial(mkAttr, "path"), cloud.rssCloudPath),  #190 (line in Coconut source)
        *mb(_coconut_partial(mkAttr, "registerProcedure"), cloud.rssCloudRegisterProcedure),  #191 (line in Coconut source)
        *mb(_coconut_partial(mkAttr, "protocol"), cloud.rssCloudProtocol),  #192 (line in Coconut source)
        *cloud.rssCloudAttrs])  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlCloud)  #183 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def xmlTextInput(text_input: RSSTextInput) -> Element:  #197 (line in Coconut source)
    """
    xmlTextInput :: RSSTextInput -> Element
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(node)(Name("textInput"), text_input.rssTextInputAttrs, [  #201 (line in Coconut source)
        xmlLeaf("title", text_input.rssTextInputTitle),  #202 (line in Coconut source)
        xmlLeaf("description", text_input.rssTextInputDesc),  #203 (line in Coconut source)
        xmlLeaf("name", text_input.rssTextInputName),  #204 (line in Coconut source)
        xmlLeaf("link", text_input.rssTextInputLink),  #205 (line in Coconut source)
        *text_input.rssTextInputOther])  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlTextInput)  #197 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def xmlSkipHours(hours: _coconut.typing.Sequence[int]) -> Element:  #210 (line in Coconut source)
    """
    xmlSkipHours :: [Integer] -> Element
    """  #213 (line in Coconut source)
    return _coconut_tail_call_of(node)(Name("skipHours"), (), [*map(_coconut_partial(_number, "hour"), hours),])  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlSkipHours)  #210 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def xmlSkipDays(days: _coconut.typing.Sequence[str]) -> Element:  #217 (line in Coconut source)
    """
    xmlSkipDays :: [Text] -> Element
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(node)(Name("skipDays"), (), [*map(_coconut_partial(xmlLeaf, "day"), days),])  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlSkipDays)  #217 (line in Coconut source)


__all__ = [  #224 (line in Coconut source)
    "qualNode",  #225 (line in Coconut source)
    "qualName",  #226 (line in Coconut source)
    "xmlRSS",  #227 (line in Coconut source)
    "textRSS",  #228 (line in Coconut source)
    "xmlChannel",  #229 (line in Coconut source)
    "xmlItem",  #230 (line in Coconut source)
    "xmlSource",  #231 (line in Coconut source)
    "xmlEnclosure",  #232 (line in Coconut source)
    "xmlCategory",  #233 (line in Coconut source)
    "xmlGuid",  #234 (line in Coconut source)
    "xmlImage",  #235 (line in Coconut source)
    "xmlCloud",  #236 (line in Coconut source)
    "xmlTextInput",  #237 (line in Coconut source)
    "xmlSkipHours",  #238 (line in Coconut source)
    "xmlSkipDays",  #239 (line in Coconut source)
    "xmlAttr",  #240 (line in Coconut source)
    "xmlLeaf",  #241 (line in Coconut source)
    "mb"]  #242 (line in Coconut source)
