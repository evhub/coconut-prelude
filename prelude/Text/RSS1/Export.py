#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x7cd5822b

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../prelude-source/Text/RSS1/Export.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.RSS1.Export (the feed package): RSS 1.0 feeds as XML.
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



from prelude.base.feeds import Attr  #5 (line in Coconut source)
from prelude.base.feeds import leaf  #5 (line in Coconut source)
from prelude.base.feeds import mb  #5 (line in Coconut source)
from prelude.base.feeds import mkNAttr  #5 (line in Coconut source)
from prelude.base.feeds import node  #5 (line in Coconut source)
from prelude.base.feeds import renderFeedWith  #5 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.Data.XML.Types import Element  #7 (line in Coconut source)
from prelude.Data.XML.Types import Name  #7 (line in Coconut source)
from prelude.Text.DublinCore.Types import DCItem  #8 (line in Coconut source)
from prelude.Text.DublinCore.Types import infoToTag  #8 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Channel  #9 (line in Coconut source)
from prelude.Text.RSS1.Syntax import ContentInfo  #9 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Feed  #9 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Image  #9 (line in Coconut source)
from prelude.Text.RSS1.Syntax import Item  #9 (line in Coconut source)
from prelude.Text.RSS1.Syntax import TaxonomyTopic  #9 (line in Coconut source)
from prelude.Text.RSS1.Syntax import TextInputInfo  #9 (line in Coconut source)
from prelude.Text.RSS1.Syntax import UpdatePeriod  #9 (line in Coconut source)
from prelude.Text.RSS1.Utils import conName  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import conNS  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import conPrefix  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import dcName  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import dcNS  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import dcPrefix  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import rdfName  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import rdfNS  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import rdfPrefix  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import rssName  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import synName  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import synNS  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import synPrefix  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import taxName  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import taxNS  #19 (line in Coconut source)
from prelude.Text.RSS1.Utils import taxPrefix  #19 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  #37 (line in Coconut source)

#: the settings with every namespace of RSS 1.0 declared on the outermost element
rss1Settings: RenderSettings = RenderSettings(rsNamespaces=(  #40 (line in Coconut source)
    (rdfPrefix, rdfNS),  #41 (line in Coconut source)
    (synPrefix, synNS),  #42 (line in Coconut source)
    (taxPrefix, taxNS),  #43 (line in Coconut source)
    (conPrefix, conNS),  #44 (line in Coconut source)
    (dcPrefix, dcNS)))  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)


@_coconut_tco  #49 (line in Coconut source)
def _about(uri: str) -> Attr:  #49 (line in Coconut source)
    return _coconut_tail_call_of(mkNAttr)(rdfName("about"), uri)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_about)  #49 (line in Coconut source)


@_coconut_tco  #52 (line in Coconut source)
def _resource(name: Name, uri: str) -> Element:  #52 (line in Coconut source)
    """An element that only refers to something."""  #53 (line in Coconut source)
    return _coconut_tail_call_of(node)(name, [mkNAttr(rdfName("resource"), uri),])  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resource)  #52 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _rss(name: str, text: str) -> Element:  #57 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(rssName(name), text)  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rss)  #57 (line in Coconut source)


def _collected(name: Name, container: str, members: _coconut.typing.Sequence[Element]) -> _coconut.typing.Sequence[Element]:  #60 (line in Coconut source)
    """An element with an RDF container (a Bag or a Seq), if there's anything in it."""  #61 (line in Coconut source)
    return [node(name, (), [node(rdfName(container), (), members),]),] if members else []  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_collected)  #60 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def _topics(uris: _coconut.typing.Sequence[str]) -> _coconut.typing.Sequence[Element]:  #65 (line in Coconut source)
    return _coconut_tail_call_of(_collected)(  #65 (line in Coconut source)
        taxName("topics"), "Bag", [*map(_coconut_partial(_resource, rdfName("li")), uris),])  #66 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_topics)  #65 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def xmlFeed(feed: Feed) -> Element:  #70 (line in Coconut source)
    """
    xmlFeed :: Feed -> Element
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(node)(rdfName("RDF"), feed.feedAttrs, [  #74 (line in Coconut source)
        _channel(feed.feedChannel),  #75 (line in Coconut source)
        *mb(_image, feed.feedImage),  #76 (line in Coconut source)
        *map(_item, feed.feedItems),  #77 (line in Coconut source)
        *mb(_text_input, feed.feedTextInput),  #78 (line in Coconut source)
        *map(_topic, feed.feedTopics),  #79 (line in Coconut source)
        *feed.feedOther])  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlFeed)  #70 (line in Coconut source)


@_coconut_tco  #84 (line in Coconut source)
def textFeed(feed: Feed) -> Maybe[str]:  #84 (line in Coconut source)
    """
    textFeed :: Feed -> Maybe Text
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(renderFeedWith)(rss1Settings, xmlFeed, feed)  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textFeed)  #84 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def _channel(channel: Channel) -> Element:  #91 (line in Coconut source)
    return _coconut_tail_call_of(node)(  #91 (line in Coconut source)
        rssName("channel"),  #92 (line in Coconut source)
        [_about(channel.channelURI), *channel.channelAttrs], [  #93 (line in Coconut source)
            _rss("title", channel.channelTitle),  #95 (line in Coconut source)
            _rss("link", channel.channelLink),  #96 (line in Coconut source)
            _rss("description", channel.channelDesc),  #97 (line in Coconut source)
            *mb(_coconut_partial(_resource, rssName("textinput")), channel.channelTextInputURI),  #98 (line in Coconut source)
            *mb(_coconut_partial(_resource, rssName("image")), channel.channelImageURI),  #99 (line in Coconut source)
            *_collected(  #100 (line in Coconut source)
                rssName("items"),  #101 (line in Coconut source)
                "Seq",  #102 (line in Coconut source)
                [*map(_coconut_partial(_resource, rdfName("li")), channel.channelItemURIs),]),  #103 (line in Coconut source)
            *map(_dc, channel.channelDC),  #105 (line in Coconut source)
            *mb(_update_period, channel.channelUpdatePeriod),  #106 (line in Coconut source)
            *mb(lambda n: leaf(synName("updateFrequency"), str(n)), channel.channelUpdateFreq),  #107 (line in Coconut source)
            *mb(_coconut_partial(leaf, synName("updateBase")), channel.channelUpdateBase),  #108 (line in Coconut source)
            *_contents(channel.channelContent),  #109 (line in Coconut source)
            *_topics(channel.channelTopics),  #110 (line in Coconut source)
            *channel.channelOther])  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_channel)  #91 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def _image(image: Image) -> Element:  #116 (line in Coconut source)
    return _coconut_tail_call_of(node)(  #116 (line in Coconut source)
        rssName("image"),  #117 (line in Coconut source)
        [_about(image.imageURI), *image.imageAttrs], [  #118 (line in Coconut source)
            _rss("title", image.imageTitle),  #120 (line in Coconut source)
            _rss("url", image.imageURL),  #121 (line in Coconut source)
            _rss("link", image.imageLink),  #122 (line in Coconut source)
            *map(_dc, image.imageDC),  #123 (line in Coconut source)
            *image.imageOther])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_image)  #116 (line in Coconut source)


@_coconut_tco  #129 (line in Coconut source)
def _text_input(info: TextInputInfo) -> Element:  #129 (line in Coconut source)
    return _coconut_tail_call_of(node)(  #129 (line in Coconut source)
        rssName("textinput"),  #130 (line in Coconut source)
        [_about(info.textInputURI), *info.textInputAttrs], [  #131 (line in Coconut source)
            _rss("title", info.textInputTitle),  #133 (line in Coconut source)
            _rss("description", info.textInputDesc),  #134 (line in Coconut source)
            _rss("name", info.textInputName),  #135 (line in Coconut source)
            _rss("link", info.textInputLink),  #136 (line in Coconut source)
            *map(_dc, info.textInputDC),  #137 (line in Coconut source)
            *info.textInputOther])  #138 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_input)  #129 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _item(item: Item) -> Element:  #143 (line in Coconut source)
    return _coconut_tail_call_of(node)(  #143 (line in Coconut source)
        rssName("item"),  #144 (line in Coconut source)
        [_about(item.itemURI), *item.itemAttrs], [  #145 (line in Coconut source)
            _rss("title", item.itemTitle),  #147 (line in Coconut source)
            _rss("link", item.itemLink),  #148 (line in Coconut source)
            *mb(_coconut_partial(_rss, "description"), item.itemDesc),  #149 (line in Coconut source)
            *map(_dc, item.itemDC),  #150 (line in Coconut source)
            *_topics(item.itemTopics),  #151 (line in Coconut source)
            *_contents(item.itemContent),  #152 (line in Coconut source)
            *item.itemOther])  #153 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item)  #143 (line in Coconut source)


@_coconut_tco  #158 (line in Coconut source)
def _topic(topic: TaxonomyTopic) -> Element:  #158 (line in Coconut source)
    return _coconut_tail_call_of(node)(  #158 (line in Coconut source)
        taxName("topic"),  #159 (line in Coconut source)
        [_about(topic.taxonomyURI),], [  #160 (line in Coconut source)
            leaf(taxName("link"), topic.taxonomyLink),  #162 (line in Coconut source)
            *mb(_coconut_partial(_rss, "title"), topic.taxonomyTitle),  #163 (line in Coconut source)
            *mb(_coconut_partial(_rss, "description"), topic.taxonomyDesc),  #164 (line in Coconut source)
            *_topics(topic.taxonomyTopics),  #165 (line in Coconut source)
            *map(_dc, topic.taxonomyDC),  #166 (line in Coconut source)
            *topic.taxonomyOther])  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_topic)  #158 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _dc(item: DCItem) -> Element:  #172 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(dcName(infoToTag(item.dcElt)), item.dcText)  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dc)  #172 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _update_period(period: UpdatePeriod) -> Element:  #175 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(  #175 (line in Coconut source)
        synName("updatePeriod"), type(period).__name__.removeprefix("Update_").lower())  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_update_period)  #175 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _contents(contents: _coconut.typing.Sequence[ContentInfo]) -> _coconut.typing.Sequence[Element]:  #180 (line in Coconut source)
    return _coconut_tail_call_of(_collected)(  #180 (line in Coconut source)
        conName("items"),  #181 (line in Coconut source)
        "Bag",  #182 (line in Coconut source)
        [node(rdfName("li"), (), [_content(content),]) for content in contents])  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_contents)  #180 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _content(content: ContentInfo) -> Element:  #187 (line in Coconut source)
    return _coconut_tail_call_of(node)(  #187 (line in Coconut source)
        conName("item"),  #188 (line in Coconut source)
        mb(_about, content.contentURI), [  #189 (line in Coconut source)
            *mb(_coconut_partial(_resource, conName("format")), content.contentFormat),  #191 (line in Coconut source)
            *mb(_coconut_partial(_resource, conName("encoding")), content.contentEncoding),  #192 (line in Coconut source)
            *mb(_coconut_partial(leaf, rdfName("value")), content.contentValue)])  #193 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #187 (line in Coconut source)


__all__ = [  #198 (line in Coconut source)
    "xmlFeed",  #199 (line in Coconut source)
    "textFeed",  #200 (line in Coconut source)
    "rss1Settings"]  #201 (line in Coconut source)
