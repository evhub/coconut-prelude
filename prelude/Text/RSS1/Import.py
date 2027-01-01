#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x43bd1623

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Text/RSS1/Import.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.RSS1.Import (the feed package): RSS 1.0 feeds from XML.

    elementToFeed(toXMLElement(document.documentRoot))  # Just(Feed(...)), from Text.XML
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



from prelude.base.classes import pure  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.feeds import findChild  #9 (line in Coconut source)
from prelude.base.feeds import findChildren  #9 (line in Coconut source)
from prelude.base.feeds import readInt  #9 (line in Coconut source)
from prelude.base.feeds import strContent  #9 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #11 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #11 (line in Coconut source)
from prelude.Data.XML.Types import attributeText  #12 (line in Coconut source)
from prelude.Data.XML.Types import Element  #12 (line in Coconut source)
from prelude.Text.DublinCore.Types import DCItem  #13 (line in Coconut source)
from prelude.Text.DublinCore.Types import tagToInfo  #13 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Channel  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import ContentInfo  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Feed  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Image  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Item  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import TaxonomyTopic  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import TextInputInfo  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Update_Daily  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Update_Hourly  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Update_Monthly  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Update_Weekly  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Update_Yearly  #14 (line in Coconut source)
from prelude.Text.RSS1.Syntax import UpdatePeriod  #14 (line in Coconut source)
from prelude.Text.RSS1.Utils import children  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import conName  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import dcNS  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import pLeaf  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import pNode  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import rdfName  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import removeKnownAttrs  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import removeKnownElts  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import rssName  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import synName  #29 (line in Coconut source)
from prelude.Text.RSS1.Utils import taxName  #29 (line in Coconut source)


@_coconut_tco  #44 (line in Coconut source)
def _about(element: Element) -> Maybe[str]:  #44 (line in Coconut source)
    return _coconut_tail_call_of(attributeText)(rdfName("about"), element)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_about)  #44 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _reference(element: Element) -> str:  #47 (line in Coconut source)
    """The URI of what an element refers to, which can also be its text."""  #48 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)(strContent(element), attributeText(rdfName("resource"), element))  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reference)  #47 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _members(container: str, element: Element) -> _coconut.typing.Sequence[Element]:  #52 (line in Coconut source)
    """What's in an RDF container (a Bag or a Seq) that's in an element."""  #53 (line in Coconut source)
    return _coconut_tail_call_of(maybe)((), _coconut_partial(findChildren, rdfName("li")), findChild(rdfName(container), element))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_members)  #52 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _uris(container: str, element: Maybe[Element]) -> _coconut.typing.Sequence[str]:  #57 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #57 (line in Coconut source)
        (), lambda found: tuple(map(_reference, _members(container, found))), element)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_uris)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def _topics(element: Element) -> _coconut.typing.Sequence[str]:  #62 (line in Coconut source)
    return _coconut_tail_call_of(_uris)(  #62 (line in Coconut source)
        "Bag", findChild(taxName("topics"), element))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_topics)  #62 (line in Coconut source)


@do  #67 (line in Coconut source)
@_coconut_lazy_annotated  #68 (line in Coconut source)
async def elementToFeed(element: Element) -> Maybe[Feed]:  #68 (line in Coconut source)
    """
    elementToFeed :: Element -> Maybe Feed
    """  #71 (line in Coconut source)
    if element.elementName != rdfName("RDF"):  #72 (line in Coconut source)
        return nothing  #73 (line in Coconut source)
    channel = await pNode("channel", element).__bind__(_to_channel)  #74 (line in Coconut source)
    return pure(Feed(  #75 (line in Coconut source)
        feedVersion="1.0",  #76 (line in Coconut source)
        feedChannel=channel,  #77 (line in Coconut source)
        feedImage=pNode("image", element).__bind__(_to_image),  #78 (line in Coconut source)
        feedItems=tuple(  #79 (line in Coconut source)
            catMaybes(map(_to_item, findChildren(rssName("item"), element)))),  #80 (line in Coconut source)
        feedTextInput=pNode("textinput", element).__bind__(_to_text_input),  #82 (line in Coconut source)
        feedTopics=tuple(  #83 (line in Coconut source)
            catMaybes(map(_to_topic, findChildren(taxName("topic"), element)))),  #84 (line in Coconut source)
        feedOther=removeKnownElts(element),  #86 (line in Coconut source)
        feedAttrs=removeKnownAttrs(element)))  #87 (line in Coconut source)



@do  #91 (line in Coconut source)
@_coconut_lazy_annotated  #92 (line in Coconut source)
async def _to_channel(element: Element) -> Maybe[Channel]:  #92 (line in Coconut source)
    uri = await _about(element)  #93 (line in Coconut source)
    title = await pLeaf("title", element)  #94 (line in Coconut source)
    link = await pLeaf("link", element)  #95 (line in Coconut source)
    description = await pLeaf("description", element)  #96 (line in Coconut source)
    return pure(Channel(  #97 (line in Coconut source)
        channelURI=uri,  #98 (line in Coconut source)
        channelTitle=title,  #99 (line in Coconut source)
        channelLink=link,  #100 (line in Coconut source)
        channelDesc=description,  #101 (line in Coconut source)
        channelImageURI=pNode("image", element).__fmap__(_reference),  #102 (line in Coconut source)
        channelItemURIs=_uris("Seq", pNode("items", element)),  #103 (line in Coconut source)
        channelTextInputURI=pNode("textinput", element).__fmap__(_reference),  #104 (line in Coconut source)
        channelDC=_dc_items(element),  #105 (line in Coconut source)
        channelUpdatePeriod=_syn("updatePeriod", element).__fmap__(_to_period),  #106 (line in Coconut source)
        channelUpdateFreq=_syn("updateFrequency", element).__bind__(readInt),  #107 (line in Coconut source)
        channelUpdateBase=_syn("updateBase", element),  #108 (line in Coconut source)
        channelContent=_contents(element),  #109 (line in Coconut source)
        channelTopics=_topics(element),  #110 (line in Coconut source)
        channelOther=removeKnownElts(element, "title", "link", "description", "items"),  #111 (line in Coconut source)
        channelAttrs=removeKnownAttrs(element)))  #112 (line in Coconut source)



@_coconut_tco  #116 (line in Coconut source)
def _syn(name: str, element: Element) -> Maybe[str]:  #116 (line in Coconut source)
    return _coconut_tail_call_of(findChild(synName(name), element).__fmap__)(strContent)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_syn)  #116 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def _to_period(s: str) -> UpdatePeriod:  #121 (line in Coconut source)
    """Haskell's gives hourly for what isn't a period too."""  #122 (line in Coconut source)
    _coconut_case_match_to_0 = s.strip()  #123 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #124 (line in Coconut source)
    if TYPE_CHECKING:  #124 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #124 (line in Coconut source)
    if _coconut_case_match_to_0 == "daily":  #124 (line in Coconut source)
        _coconut_case_match_check_0 = True  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #124 (line in Coconut source)
        return _coconut_tail_call_of(Update_Daily)()  #124 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #125 (line in Coconut source)
        if TYPE_CHECKING:  #125 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #125 (line in Coconut source)
        if _coconut_case_match_to_0 == "weekly":  #125 (line in Coconut source)
            _coconut_case_match_check_0 = True  #125 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #125 (line in Coconut source)
            return _coconut_tail_call_of(Update_Weekly)()  #125 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #126 (line in Coconut source)
        if TYPE_CHECKING:  #126 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #126 (line in Coconut source)
        if _coconut_case_match_to_0 == "monthly":  #126 (line in Coconut source)
            _coconut_case_match_check_0 = True  #126 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #126 (line in Coconut source)
            return _coconut_tail_call_of(Update_Monthly)()  #126 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #127 (line in Coconut source)
        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #127 (line in Coconut source)
        if _coconut_case_match_to_0 == "yearly":  #127 (line in Coconut source)
            _coconut_case_match_check_0 = True  #127 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #127 (line in Coconut source)
            return _coconut_tail_call_of(Update_Yearly)()  #127 (line in Coconut source)
    return _coconut_tail_call_of(Update_Hourly)()  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_period)  #121 (line in Coconut source)


@do  #131 (line in Coconut source)
@_coconut_lazy_annotated  #132 (line in Coconut source)
async def _to_image(element: Element) -> Maybe[Image]:  #132 (line in Coconut source)
    uri = await _about(element)  #133 (line in Coconut source)
    title = await pLeaf("title", element)  #134 (line in Coconut source)
    url = await pLeaf("url", element)  #135 (line in Coconut source)
    link = await pLeaf("link", element)  #136 (line in Coconut source)
    return pure(Image(  #137 (line in Coconut source)
        imageURI=uri,  #138 (line in Coconut source)
        imageTitle=title,  #139 (line in Coconut source)
        imageURL=url,  #140 (line in Coconut source)
        imageLink=link,  #141 (line in Coconut source)
        imageDC=_dc_items(element),  #142 (line in Coconut source)
        imageOther=removeKnownElts(element, "title", "url", "link"),  #143 (line in Coconut source)
        imageAttrs=removeKnownAttrs(element)))  #144 (line in Coconut source)



@do  #148 (line in Coconut source)
@_coconut_lazy_annotated  #149 (line in Coconut source)
async def _to_text_input(element: Element) -> Maybe[TextInputInfo]:  #149 (line in Coconut source)
    uri = await _about(element)  #150 (line in Coconut source)
    title = await pLeaf("title", element)  #151 (line in Coconut source)
    description = await pLeaf("description", element)  #152 (line in Coconut source)
    name = await pLeaf("name", element)  #153 (line in Coconut source)
    link = await pLeaf("link", element)  #154 (line in Coconut source)
    return pure(TextInputInfo(  #155 (line in Coconut source)
        textInputURI=uri,  #156 (line in Coconut source)
        textInputTitle=title,  #157 (line in Coconut source)
        textInputDesc=description,  #158 (line in Coconut source)
        textInputName=name,  #159 (line in Coconut source)
        textInputLink=link,  #160 (line in Coconut source)
        textInputDC=_dc_items(element),  #161 (line in Coconut source)
        textInputOther=removeKnownElts(element, "title", "description", "name", "link"),  #162 (line in Coconut source)
        textInputAttrs=removeKnownAttrs(element)))  #163 (line in Coconut source)



@do  #167 (line in Coconut source)
@_coconut_lazy_annotated  #168 (line in Coconut source)
async def _to_item(element: Element) -> Maybe[Item]:  #168 (line in Coconut source)
    uri = await _about(element)  #169 (line in Coconut source)
    title = await pLeaf("title", element)  #170 (line in Coconut source)
    link = await pLeaf("link", element)  #171 (line in Coconut source)
    return pure(Item(  #172 (line in Coconut source)
        itemURI=uri,  #173 (line in Coconut source)
        itemTitle=title,  #174 (line in Coconut source)
        itemLink=link,  #175 (line in Coconut source)
        itemDesc=pLeaf("description", element),  #176 (line in Coconut source)
        itemDC=_dc_items(element),  #177 (line in Coconut source)
        itemTopics=_topics(element),  #178 (line in Coconut source)
        itemContent=_contents(element),  #179 (line in Coconut source)
        itemOther=removeKnownElts(element, "title", "link", "description"),  #180 (line in Coconut source)
        itemAttrs=removeKnownAttrs(element)))  #181 (line in Coconut source)



@do  #185 (line in Coconut source)
@_coconut_lazy_annotated  #186 (line in Coconut source)
async def _to_topic(element: Element) -> Maybe[TaxonomyTopic]:  #186 (line in Coconut source)
    uri = await _about(element)  #187 (line in Coconut source)
    link = await (  #188 (line in Coconut source)
        findChild(taxName("link"), element).__alt__(pNode("link", element)))  #189 (line in Coconut source)
    return pure(TaxonomyTopic(  #191 (line in Coconut source)
        taxonomyURI=uri,  #192 (line in Coconut source)
        taxonomyLink=strContent(link),  #193 (line in Coconut source)
        taxonomyTitle=pLeaf("title", element),  #194 (line in Coconut source)
        taxonomyDesc=pLeaf("description", element),  #195 (line in Coconut source)
        taxonomyTopics=_topics(element),  #196 (line in Coconut source)
        taxonomyDC=_dc_items(element),  #197 (line in Coconut source)
        taxonomyOther=tuple(  #198 (line in Coconut source)
            (child for child in removeKnownElts(element, "title", "link", "description")  #199 (line in Coconut source)
            if child.elementName != taxName("link")))))  #200 (line in Coconut source)



def _dc_items(element: Element) -> _coconut.typing.Sequence[DCItem]:  #205 (line in Coconut source)
    return tuple(  #205 (line in Coconut source)
        (DCItem(tagToInfo(child.elementName.nameLocalName), strContent(child))  #206 (line in Coconut source)
        for child in children(element)  #207 (line in Coconut source)
        if child.elementName.nameNamespace == Just(dcNS)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dc_items)  #205 (line in Coconut source)


def _contents(element: Element) -> _coconut.typing.Sequence[ContentInfo]:  #212 (line in Coconut source)
    """
    An element's content:items, which are in a Bag, or, as Haskell's writes an item's, right
    in the element.
    """  #216 (line in Coconut source)
    listed = [  #217 (line in Coconut source)
        content  #218 (line in Coconut source)
        for items in findChildren(conName("items"), element)  #219 (line in Coconut source)
        for member in _members("Bag", items)  #220 (line in Coconut source)
        for content in findChildren(conName("item"), member)]  #221 (line in Coconut source)
    return tuple(map(_to_content, [*listed, *findChildren(conName("item"), element)]))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #212 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def _to_content(element: Element) -> ContentInfo:  #226 (line in Coconut source)
    return _coconut_tail_call_of(ContentInfo)(  #226 (line in Coconut source)
        contentURI=_about(element),  #227 (line in Coconut source)
        contentFormat=findChild(conName("format"), element).__fmap__(_reference),  #228 (line in Coconut source)
        contentEncoding=findChild(conName("encoding"), element).__fmap__(_reference),  #229 (line in Coconut source)
        contentValue=findChild(rdfName("value"), element).__fmap__(strContent))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_content)  #226 (line in Coconut source)


__all__ = [  #234 (line in Coconut source)
    "elementToFeed",]  #235 (line in Coconut source)
