#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xeb790dbb

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Text/RSS/Import.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.RSS.Import (the feed package): RSS 2.0 feeds from XML.

    elementToRSS(toXMLElement(document.documentRoot))  # Just(RSS(...)), from Text.XML

Elements that a feed has and RSS doesn't are in the fields whose names end with Other.
Dublin Core's elements are used where RSS's own are missing.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.feeds import firstNamed  #12 (line in Coconut source)
from prelude.base.feeds import leafNamed  #12 (line in Coconut source)
from prelude.base.feeds import manyNamed  #12 (line in Coconut source)
from prelude.base.feeds import named  #12 (line in Coconut source)
from prelude.base.feeds import otherAttrs  #12 (line in Coconut source)
from prelude.base.feeds import otherElements  #12 (line in Coconut source)
from prelude.base.feeds import readInt  #12 (line in Coconut source)
from prelude.base.feeds import strContent  #12 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #23 (line in Coconut source)
from prelude.Data.XML.Types import attributeText  #24 (line in Coconut source)
from prelude.Data.XML.Types import Element  #24 (line in Coconut source)
from prelude.Data.XML.Types import elementChildren  #24 (line in Coconut source)
from prelude.Data.XML.Types import Name  #24 (line in Coconut source)
from prelude.Text.RSS.Export import contentEncoded  #25 (line in Coconut source)
from prelude.Text.RSS.Export import qualName  #25 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSS  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSCategory  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSChannel  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSCloud  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSEnclosure  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSGuid  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSImage  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSItem  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSSource  #26 (line in Coconut source)
from prelude.Text.RSS.Syntax import RSSTextInput  #26 (line in Coconut source)


# Finding elements by their names:


#: pNodes :: Text -> [Element] -> [Element]
pNodes: _coconut.typing.Callable[[str, _coconut.typing.Sequence[Element]], _coconut.typing.Sequence[Element]] = named  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
#: pQNodes :: Name -> [Element] -> [Element]
pQNodes: _coconut.typing.Callable[[Name, _coconut.typing.Sequence[Element]], _coconut.typing.Sequence[Element]] = named  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
#: pNode :: Text -> [Element] -> Maybe Element
pNode: _coconut.typing.Callable[[str, _coconut.typing.Sequence[Element]], Maybe[Element]] = firstNamed  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
#: pQNode :: Name -> [Element] -> Maybe Element
pQNode: _coconut.typing.Callable[[Name, _coconut.typing.Sequence[Element]], Maybe[Element]] = firstNamed  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
#: pLeaf :: Text -> [Element] -> Maybe Text
pLeaf: _coconut.typing.Callable[[str, _coconut.typing.Sequence[Element]], Maybe[str]] = leafNamed  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
#: pQLeaf :: Name -> [Element] -> Maybe Text
pQLeaf: _coconut.typing.Callable[[Name, _coconut.typing.Sequence[Element]], Maybe[str]] = leafNamed  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
#: pAttr :: Text -> Element -> Maybe Text
pAttr: _coconut.typing.Callable[[str, Element], Maybe[str]] = attributeText  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
#: pMany :: Text -> (Element -> Maybe a) -> [Element] -> [a]
pMany = manyNamed  #58 (line in Coconut source)
#: children :: Element -> [Element]
children: _coconut.typing.Callable[[Element], _coconut.typing.Sequence[Element]] = elementChildren  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def dcName(name: str) -> Name:  #63 (line in Coconut source)
    """
    dcName :: Text -> Name
    -- a Dublin Core element's
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name, Just("http://purl.org/dc/elements/1.1/"), Just("dc"))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(dcName)  #63 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def _leaf_or_dc(name: str, dc_name: str, elements: _coconut.typing.Sequence[Element]) -> Maybe[str]:  #71 (line in Coconut source)
    return _coconut_tail_call_of(pLeaf(name, elements).__alt__)(pQLeaf(dcName(dc_name), elements))  #72 (line in Coconut source)


# Feeds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaf_or_dc)  #71 (line in Coconut source)


_CHANNEL = (  #79 (line in Coconut source)
    "title",  #80 (line in Coconut source)
    "link",  #81 (line in Coconut source)
    "description",  #82 (line in Coconut source)
    "item",  #83 (line in Coconut source)
    "language",  #84 (line in Coconut source)
    "copyright",  #85 (line in Coconut source)
    "managingEditor",  #86 (line in Coconut source)
    "webMaster",  #87 (line in Coconut source)
    "pubDate",  #88 (line in Coconut source)
    "lastBuildDate",  #89 (line in Coconut source)
    "category",  #90 (line in Coconut source)
    "generator",  #91 (line in Coconut source)
    "docs",  #92 (line in Coconut source)
    "cloud",  #93 (line in Coconut source)
    "ttl",  #94 (line in Coconut source)
    "image",  #95 (line in Coconut source)
    "rating",  #96 (line in Coconut source)
    "textInput",  #97 (line in Coconut source)
    "skipHours",  #98 (line in Coconut source)
    "skipDays")  #99 (line in Coconut source)
_ITEM = (  #101 (line in Coconut source)
    "title",  #102 (line in Coconut source)
    "link",  #103 (line in Coconut source)
    "description",  #104 (line in Coconut source)
    "author",  #105 (line in Coconut source)
    "category",  #106 (line in Coconut source)
    "comments",  #107 (line in Coconut source)
    "content",  #108 (line in Coconut source)
    contentEncoded,  #109 (line in Coconut source)
    "enclosure",  #110 (line in Coconut source)
    "guid",  #111 (line in Coconut source)
    "pubDate",  #112 (line in Coconut source)
    "source")  #113 (line in Coconut source)


@do  #117 (line in Coconut source)
@_coconut_lazy_annotated  #118 (line in Coconut source)
async def elementToRSS(element: Element) -> Maybe[RSS]:  #118 (line in Coconut source)
    """
    elementToRSS :: Element -> Maybe RSS
    """  #121 (line in Coconut source)
    if element.elementName != "rss":  #122 (line in Coconut source)
        return nothing  #123 (line in Coconut source)
    es = children(element)  #124 (line in Coconut source)
    version = await pAttr("version", element)  #125 (line in Coconut source)
    channel = await pNode("channel", es).__bind__(elementToChannel)  #126 (line in Coconut source)
    return pure(RSS(  #127 (line in Coconut source)
        rssVersion=version,  #128 (line in Coconut source)
        rssAttrs=otherAttrs(["version",], element),  #129 (line in Coconut source)
        rssChannel=channel,  #130 (line in Coconut source)
        rssOther=otherElements(["channel",], es)))  #131 (line in Coconut source)



@do  #135 (line in Coconut source)
@_coconut_lazy_annotated  #136 (line in Coconut source)
async def elementToChannel(element: Element) -> Maybe[RSSChannel]:  #136 (line in Coconut source)
    """
    elementToChannel :: Element -> Maybe RSSChannel
    """  #139 (line in Coconut source)
    if element.elementName != "channel":  #140 (line in Coconut source)
        return nothing  #141 (line in Coconut source)
    es = children(element)  #142 (line in Coconut source)
    title = await pLeaf("title", es)  #143 (line in Coconut source)
    link = await pLeaf("link", es)  #144 (line in Coconut source)
    return pure(RSSChannel(  #145 (line in Coconut source)
        rssTitle=title,  #146 (line in Coconut source)
        rssLink=link,  #147 (line in Coconut source)
        rssDescription=fromMaybe(title, pLeaf("description", es)),  #148 (line in Coconut source)
        rssItems=pMany("item", elementToItem, es),  #149 (line in Coconut source)
        rssLanguage=_leaf_or_dc("language", "language", es),  #150 (line in Coconut source)
        rssCopyright=pLeaf("copyright", es),  #151 (line in Coconut source)
        rssEditor=_leaf_or_dc("managingEditor", "creator", es),  #152 (line in Coconut source)
        rssWebMaster=pLeaf("webMaster", es),  #153 (line in Coconut source)
        rssPubDate=_leaf_or_dc("pubDate", "date", es),  #154 (line in Coconut source)
        rssLastUpdate=_leaf_or_dc("lastBuildDate", "date", es),  #155 (line in Coconut source)
        rssCategories=pMany("category", elementToCategory, es),  #156 (line in Coconut source)
        rssGenerator=_leaf_or_dc("generator", "source", es),  #157 (line in Coconut source)
        rssDocs=pLeaf("docs", es),  #158 (line in Coconut source)
        rssCloud=pNode("cloud", es).__bind__(elementToCloud),  #159 (line in Coconut source)
        rssTTL=pLeaf("ttl", es).__bind__(readInt),  #160 (line in Coconut source)
        rssImage=pNode("image", es).__bind__(elementToImage),  #161 (line in Coconut source)
        rssRating=pLeaf("rating", es),  #162 (line in Coconut source)
        rssTextInput=pNode("textInput", es).__bind__(elementToTextInput),  #163 (line in Coconut source)
        rssSkipHours=pNode("skipHours", es).__bind__(elementToSkipHours),  #164 (line in Coconut source)
        rssSkipDays=pNode("skipDays", es).__bind__(elementToSkipDays),  #165 (line in Coconut source)
        rssChannelOther=otherElements(_CHANNEL, es)))  #166 (line in Coconut source)



@do  #170 (line in Coconut source)
@_coconut_lazy_annotated  #171 (line in Coconut source)
async def elementToImage(element: Element) -> Maybe[RSSImage]:  #171 (line in Coconut source)
    """
    elementToImage :: Element -> Maybe RSSImage
    """  #174 (line in Coconut source)
    if element.elementName != "image":  #175 (line in Coconut source)
        return nothing  #176 (line in Coconut source)
    es = children(element)  #177 (line in Coconut source)
    url = await pLeaf("url", es)  #178 (line in Coconut source)
    title = await pLeaf("title", es)  #179 (line in Coconut source)
    link = await pLeaf("link", es)  #180 (line in Coconut source)
    return pure(RSSImage(  #181 (line in Coconut source)
        rssImageURL=url,  #182 (line in Coconut source)
        rssImageTitle=title,  #183 (line in Coconut source)
        rssImageLink=link,  #184 (line in Coconut source)
        rssImageWidth=pLeaf("width", es).__bind__(readInt),  #185 (line in Coconut source)
        rssImageHeight=pLeaf("height", es).__bind__(readInt),  #186 (line in Coconut source)
        rssImageDesc=pLeaf("description", es),  #187 (line in Coconut source)
        rssImageOther=otherElements(  #188 (line in Coconut source)
            ["url", "title", "link", "width", "height", "description"], es)))  #189 (line in Coconut source)



@_coconut_tco  #194 (line in Coconut source)
def elementToCategory(element: Element) -> Maybe[RSSCategory]:  #194 (line in Coconut source)
    """
    elementToCategory :: Element -> Maybe RSSCategory
    """  #197 (line in Coconut source)
    if element.elementName == "category":  #204 (line in Coconut source)
        return _coconut_tail_call_of(Just)(RSSCategory(  #199 (line in Coconut source)
                rssCategoryDomain=pAttr("domain", element),  #200 (line in Coconut source)
                rssCategoryAttrs=otherAttrs(["domain",], element),  #201 (line in Coconut source)
                rssCategoryValue=strContent(element)))  #202 (line in Coconut source)
    return nothing  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToCategory)  #194 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def elementToCloud(element: Element) -> Maybe[RSSCloud]:  #208 (line in Coconut source)
    """
    elementToCloud :: Element -> Maybe RSSCloud
    """  #211 (line in Coconut source)
    if element.elementName == "cloud":  #223 (line in Coconut source)
        return _coconut_tail_call_of(Just)(RSSCloud(  #213 (line in Coconut source)
                rssCloudDomain=pAttr("domain", element),  #214 (line in Coconut source)
                rssCloudPort=pAttr("port", element),  #215 (line in Coconut source)
                rssCloudPath=pAttr("path", element),  #216 (line in Coconut source)
                rssCloudRegisterProcedure=pAttr("registerProcedure", element),  #217 (line in Coconut source)
                rssCloudProtocol=pAttr("protocol", element),  #218 (line in Coconut source)
                rssCloudAttrs=otherAttrs(  #219 (line in Coconut source)
                    ["domain", "port", "path", "registerProcedure", "protocol"], element)))  #220 (line in Coconut source)
    return nothing  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToCloud)  #208 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def elementToItem(element: Element) -> Maybe[RSSItem]:  #227 (line in Coconut source)
    """
    elementToItem :: Element -> Maybe RSSItem
    """  #230 (line in Coconut source)
    if element.elementName != "item":  #231 (line in Coconut source)
        return nothing  #232 (line in Coconut source)
    es = children(element)  #233 (line in Coconut source)
    return _coconut_tail_call_of(Just)(RSSItem(  #234 (line in Coconut source)
        rssItemTitle=pLeaf("title", es),  #235 (line in Coconut source)
        rssItemLink=pLeaf("link", es),  #236 (line in Coconut source)
        rssItemDescription=pLeaf("description", es),  #237 (line in Coconut source)
        rssItemAuthor=_leaf_or_dc("author", "creator", es),  #238 (line in Coconut source)
        rssItemCategories=pMany("category", elementToCategory, es),  #239 (line in Coconut source)
        rssItemComments=pLeaf("comments", es),  #240 (line in Coconut source)
        rssItemContent=pLeaf("content", es).__alt__(pQLeaf(contentEncoded, es)),  #241 (line in Coconut source)
        rssItemEnclosure=pNode("enclosure", es).__bind__(elementToEnclosure),  #242 (line in Coconut source)
        rssItemGuid=pNode("guid", es).__bind__(elementToGuid),  #243 (line in Coconut source)
        rssItemPubDate=_leaf_or_dc("pubDate", "date", es),  #244 (line in Coconut source)
        rssItemSource=pNode("source", es).__bind__(elementToSource),  #245 (line in Coconut source)
        rssItemAttrs=tuple(element.elementAttributes),  #246 (line in Coconut source)
        rssItemOther=otherElements(_ITEM, es)))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToItem)  #227 (line in Coconut source)


@do  #251 (line in Coconut source)
@_coconut_lazy_annotated  #252 (line in Coconut source)
async def elementToSource(element: Element) -> Maybe[RSSSource]:  #252 (line in Coconut source)
    """
    elementToSource :: Element -> Maybe RSSSource
    """  #255 (line in Coconut source)
    if element.elementName != "source":  #256 (line in Coconut source)
        return nothing  #257 (line in Coconut source)
    url = await pAttr("url", element)  #258 (line in Coconut source)
    return pure(RSSSource(url, otherAttrs(["url",], element), strContent(element)))  #259 (line in Coconut source)



@do  #262 (line in Coconut source)
@_coconut_lazy_annotated  #263 (line in Coconut source)
async def elementToEnclosure(element: Element) -> Maybe[RSSEnclosure]:  #263 (line in Coconut source)
    """
    elementToEnclosure :: Element -> Maybe RSSEnclosure
    """  #266 (line in Coconut source)
    if element.elementName != "enclosure":  #267 (line in Coconut source)
        return nothing  #268 (line in Coconut source)
    url = await pAttr("url", element)  #269 (line in Coconut source)
    media_type = await pAttr("type", element)  #270 (line in Coconut source)
    return pure(RSSEnclosure(  #271 (line in Coconut source)
        rssEnclosureURL=url,  #272 (line in Coconut source)
        rssEnclosureLength=pAttr("length", element).__bind__(readInt),  #273 (line in Coconut source)
        rssEnclosureType=media_type,  #274 (line in Coconut source)
        rssEnclosureAttrs=otherAttrs(["url", "type", "length"], element)))  #275 (line in Coconut source)



@_coconut_tco  #279 (line in Coconut source)
def elementToGuid(element: Element) -> Maybe[RSSGuid]:  #279 (line in Coconut source)
    """
    elementToGuid :: Element -> Maybe RSSGuid
    """  #282 (line in Coconut source)
    if element.elementName == "guid":  #289 (line in Coconut source)
        return _coconut_tail_call_of(Just)(RSSGuid(  #284 (line in Coconut source)
                rssGuidPermanentURL=pAttr("isPermaLink", element).__bind__(readBool),  #285 (line in Coconut source)
                rssGuidAttrs=otherAttrs(["isPermaLink",], element),  #286 (line in Coconut source)
                rssGuidValue=strContent(element)))  #287 (line in Coconut source)
    return nothing  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToGuid)  #279 (line in Coconut source)


@do  #293 (line in Coconut source)
@_coconut_lazy_annotated  #294 (line in Coconut source)
async def elementToTextInput(element: Element) -> Maybe[RSSTextInput]:  #294 (line in Coconut source)
    """
    elementToTextInput :: Element -> Maybe RSSTextInput
    """  #297 (line in Coconut source)
    if element.elementName != "textInput":  #298 (line in Coconut source)
        return nothing  #299 (line in Coconut source)
    es = children(element)  #300 (line in Coconut source)
    title = await pLeaf("title", es)  #301 (line in Coconut source)
    description = await pLeaf("description", es)  #302 (line in Coconut source)
    name = await pLeaf("name", es)  #303 (line in Coconut source)
    link = await pLeaf("link", es)  #304 (line in Coconut source)
    return pure(RSSTextInput(  #305 (line in Coconut source)
        rssTextInputTitle=title,  #306 (line in Coconut source)
        rssTextInputDesc=description,  #307 (line in Coconut source)
        rssTextInputName=name,  #308 (line in Coconut source)
        rssTextInputLink=link,  #309 (line in Coconut source)
        rssTextInputAttrs=tuple(element.elementAttributes),  #310 (line in Coconut source)
        rssTextInputOther=otherElements(["title", "description", "name", "link"], es)))  #311 (line in Coconut source)



@_coconut_tco  #315 (line in Coconut source)
def elementToSkipHours(element: Element) -> Maybe[_coconut.typing.Sequence[int]]:  #315 (line in Coconut source)
    """
    elementToSkipHours :: Element -> Maybe [Integer]
    """  #318 (line in Coconut source)
    if element.elementName == "skipHours":  #321 (line in Coconut source)
        return _coconut_tail_call_of(Just)(pMany("hour", lambda hour: readInt(strContent(hour)), children(element)))  #320 (line in Coconut source)
    return nothing  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToSkipHours)  #315 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def elementToSkipDays(element: Element) -> Maybe[_coconut.typing.Sequence[str]]:  #325 (line in Coconut source)
    """
    elementToSkipDays :: Element -> Maybe [Text]
    """  #328 (line in Coconut source)
    if element.elementName == "skipDays":  #331 (line in Coconut source)
        return _coconut_tail_call_of(Just)(pMany("day", lambda day: Just(strContent(day)), children(element)))  #330 (line in Coconut source)
    return nothing  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToSkipDays)  #325 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def readBool(s: str) -> Maybe[bool]:  #335 (line in Coconut source)
    """
    readBool :: Text -> Maybe Bool
    """  #338 (line in Coconut source)
    _coconut_case_match_to_0 = s.strip()  #339 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #340 (line in Coconut source)
    if TYPE_CHECKING:  #340 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #340 (line in Coconut source)
    if _coconut_case_match_to_0 == "true":  #340 (line in Coconut source)
        _coconut_case_match_check_0 = True  #340 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #340 (line in Coconut source)
        return _coconut_tail_call_of(Just)(True)  #340 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #341 (line in Coconut source)
        if TYPE_CHECKING:  #341 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #341 (line in Coconut source)
        if _coconut_case_match_to_0 == "false":  #341 (line in Coconut source)
            _coconut_case_match_check_0 = True  #341 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #341 (line in Coconut source)
            return _coconut_tail_call_of(Just)(False)  #341 (line in Coconut source)
    return nothing  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readBool)  #335 (line in Coconut source)


__all__ = [  #345 (line in Coconut source)
    "pNodes",  #346 (line in Coconut source)
    "pQNodes",  #347 (line in Coconut source)
    "pNode",  #348 (line in Coconut source)
    "pQNode",  #349 (line in Coconut source)
    "pLeaf",  #350 (line in Coconut source)
    "pQLeaf",  #351 (line in Coconut source)
    "pAttr",  #352 (line in Coconut source)
    "pMany",  #353 (line in Coconut source)
    "children",  #354 (line in Coconut source)
    "qualName",  #355 (line in Coconut source)
    "dcName",  #356 (line in Coconut source)
    "elementToRSS",  #357 (line in Coconut source)
    "elementToChannel",  #358 (line in Coconut source)
    "elementToImage",  #359 (line in Coconut source)
    "elementToCategory",  #360 (line in Coconut source)
    "elementToCloud",  #361 (line in Coconut source)
    "elementToItem",  #362 (line in Coconut source)
    "elementToSource",  #363 (line in Coconut source)
    "elementToEnclosure",  #364 (line in Coconut source)
    "elementToGuid",  #365 (line in Coconut source)
    "elementToTextInput",  #366 (line in Coconut source)
    "elementToSkipHours",  #367 (line in Coconut source)
    "elementToSkipDays",  #368 (line in Coconut source)
    "readInt",  #369 (line in Coconut source)
    "readBool"]  #370 (line in Coconut source)
