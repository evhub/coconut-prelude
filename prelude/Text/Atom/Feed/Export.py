#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb13998dc

# Compiled with Coconut version 3.4.0-post_dev138
# This file was compiled from ../../../../prelude-source/Text/Atom/Feed/Export.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Atom.Feed.Export (the feed package): Atom feeds as XML.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev138', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from prelude.base.types import either  #6 (line in Coconut source)
from prelude.base.types import Just  #6 (line in Coconut source)
from prelude.base.types import Maybe  #6 (line in Coconut source)
from prelude.base.types import nothing  #6 (line in Coconut source)
from prelude.Data.XML.Types import Element  #7 (line in Coconut source)
from prelude.Data.XML.Types import Name  #7 (line in Coconut source)
from prelude.Data.XML.Types import Node  #7 (line in Coconut source)
from prelude.Data.XML.Types import NodeElement  #7 (line in Coconut source)
from prelude.Text.Atom.Feed import Category  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import Entry  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import EntryContent  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import ExternalContent  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import Feed  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import Generator  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import HTMLContent  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import HTMLString  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import InReplyTo  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import InReplyTotal  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import Link  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import MixedContent  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import Person  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import PlainContent  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import Source  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import TextContent  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import TextString  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import XHTMLContent  #8 (line in Coconut source)
from prelude.Text.Atom.Feed import XHTMLString  #8 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  #29 (line in Coconut source)

#: atom_prefix :: Maybe Text
atom_prefix: Maybe[str] = nothing  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
#: atom_thr_prefix :: Maybe Text
atom_thr_prefix: Maybe[str] = Just("thr")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)

#: atomNS :: Text
atomNS: str = "http://www.w3.org/2005/Atom"  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
#: atomThreadNS :: Text
#: -- for the elements that say what an entry is a reply to
atomThreadNS: str = "http://purl.org/syndication/thread/1.0"  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

#: xmlns_atom :: Attr
#: -- rendering declares the namespaces that are used, so nothing needs this
xmlns_atom: Attr = mkNAttr(Name("xmlns"), atomNS)  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


# The parts of XML in Atom's namespaces:


@_coconut_tco  #50 (line in Coconut source)
def atomName(name: str) -> Name:  #50 (line in Coconut source)
    """
    atomName :: Text -> Name
    """  #53 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name, Just(atomNS), atom_prefix)  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomName)  #50 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def atomAttr(name: str, value: str) -> Attr:  #57 (line in Coconut source)
    """
    atomAttr :: Text -> Text -> Attr
    """  #60 (line in Coconut source)
    return _coconut_tail_call_of(mkNAttr)(Name(name, nothing, atom_prefix), value)  #61 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomAttr)  #57 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def atomNode(name: str, nodes: _coconut.typing.Sequence[Node]) -> Element:  #64 (line in Coconut source)
    """
    atomNode :: Text -> [Node] -> Element
    """  #67 (line in Coconut source)
    return _coconut_tail_call_of(Element)(atomName(name), (), nodes)  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomNode)  #64 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def atomLeaf(name: str, text: str) -> Element:  #71 (line in Coconut source)
    """
    atomLeaf :: Text -> Text -> Element
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(atomName(name), text)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomLeaf)  #71 (line in Coconut source)


@_coconut_tco  #78 (line in Coconut source)
def atomThreadName(name: str) -> Name:  #78 (line in Coconut source)
    """
    atomThreadName :: Text -> Name
    """  #81 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name, Just(atomThreadNS), atom_thr_prefix)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomThreadName)  #78 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def atomThreadNode(name: str, nodes: _coconut.typing.Sequence[Node]) -> Element:  #85 (line in Coconut source)
    """
    atomThreadNode :: Text -> [Node] -> Element
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(Element)(atomThreadName(name), (), nodes)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomThreadNode)  #85 (line in Coconut source)


@_coconut_tco  #92 (line in Coconut source)
def atomThreadLeaf(name: str, text: str) -> Element:  #92 (line in Coconut source)
    """
    atomThreadLeaf :: Text -> Text -> Element
    """  #95 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(atomThreadName(name), text)  #96 (line in Coconut source)


# Feeds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atomThreadLeaf)  #92 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def xmlFeed(feed: Feed) -> Element:  #102 (line in Coconut source)
    """
    xmlFeed :: Feed -> Element
    """  #105 (line in Coconut source)
    return _coconut_tail_call_of(node)(atomName("feed"), feed.feedAttrs, [  #106 (line in Coconut source)
        xmlTitle(feed.feedTitle),  #107 (line in Coconut source)
        xmlId(feed.feedId),  #108 (line in Coconut source)
        xmlUpdated(feed.feedUpdated),  #109 (line in Coconut source)
        *map(xmlLink, feed.feedLinks),  #110 (line in Coconut source)
        *map(xmlAuthor, feed.feedAuthors),  #111 (line in Coconut source)
        *map(xmlCategory, feed.feedCategories),  #112 (line in Coconut source)
        *map(xmlContributor, feed.feedContributors),  #113 (line in Coconut source)
        *mb(xmlGenerator, feed.feedGenerator),  #114 (line in Coconut source)
        *mb(xmlIcon, feed.feedIcon),  #115 (line in Coconut source)
        *mb(xmlLogo, feed.feedLogo),  #116 (line in Coconut source)
        *mb(xmlRights, feed.feedRights),  #117 (line in Coconut source)
        *mb(xmlSubtitle, feed.feedSubtitle),  #118 (line in Coconut source)
        *map(xmlEntry, feed.feedEntries),  #119 (line in Coconut source)
        *feed.feedOther])  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlFeed)  #102 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def textFeed(feed: Feed) -> Maybe[str]:  #124 (line in Coconut source)
    """
    textFeed :: Feed -> Maybe Text
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(renderFeedWith)(RenderSettings(), xmlFeed, feed)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(textFeed)  #124 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def xmlEntry(entry: Entry) -> Element:  #131 (line in Coconut source)
    """
    xmlEntry :: Entry -> Element
    """  #134 (line in Coconut source)
    return _coconut_tail_call_of(node)(atomName("entry"), entry.entryAttrs, [  #135 (line in Coconut source)
        xmlId(entry.entryId),  #136 (line in Coconut source)
        xmlTitle(entry.entryTitle),  #137 (line in Coconut source)
        xmlUpdated(entry.entryUpdated),  #138 (line in Coconut source)
        *map(xmlAuthor, entry.entryAuthors),  #139 (line in Coconut source)
        *map(xmlCategory, entry.entryCategories),  #140 (line in Coconut source)
        *mb(xmlContent, entry.entryContent),  #141 (line in Coconut source)
        *map(xmlContributor, entry.entryContributor),  #142 (line in Coconut source)
        *map(xmlLink, entry.entryLinks),  #143 (line in Coconut source)
        *mb(xmlPublished, entry.entryPublished),  #144 (line in Coconut source)
        *mb(xmlRights, entry.entryRights),  #145 (line in Coconut source)
        *mb(xmlSource, entry.entrySource),  #146 (line in Coconut source)
        *mb(xmlSummary, entry.entrySummary),  #147 (line in Coconut source)
        *mb(xmlInReplyTo, entry.entryInReplyTo),  #148 (line in Coconut source)
        *mb(xmlInReplyTotal, entry.entryInReplyTotal),  #149 (line in Coconut source)
        *entry.entryOther])  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlEntry)  #131 (line in Coconut source)


if TYPE_CHECKING:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def xmlContent(content: EntryContent) -> Element:  #154 (line in Coconut source)
        """
    xmlContent :: EntryContent -> Element
    """  #154 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #154 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(PlainContent, 1)[0] or PlainContent) or _coconut.isinstance(content, _coconut.unhandled_data_type(HTMLContent, 1)[0] or HTMLContent) or _coconut.isinstance(content, _coconut.unhandled_data_type(XHTMLContent, 1)[0] or XHTMLContent) or _coconut.isinstance(content, _coconut.unhandled_data_type(MixedContent, 2)[0] or MixedContent) or _coconut.isinstance(content, _coconut.unhandled_data_type(ExternalContent, 2)[0] or ExternalContent):  #154 (line in Coconut source)
                pass  #154 (line in Coconut source)
            else:  #154 (line in Coconut source)
                _coconut.match_must_be_total(content)  #154 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, PlainContent, 'PlainContent', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, HTMLContent, 'HTMLContent', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, XHTMLContent, 'XHTMLContent', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, MixedContent, 'MixedContent', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, ExternalContent, 'ExternalContent', 2)  # type: _coconut_matched_fields  #165 (line in Coconut source)
        if _coconut.isinstance(content, PlainContent):  #159 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(PlainContent)(content))[0]  #159 (line in Coconut source)
            return xmlTextContent("content", TextString(text))  #159 (line in Coconut source)
        if _coconut.isinstance(content, HTMLContent):  #160 (line in Coconut source)
            html = _coconut.data_fields_tuple(_coconut.fields_of(HTMLContent)(content))[0]  #160 (line in Coconut source)
            return xmlTextContent("content", HTMLString(html))  #160 (line in Coconut source)
        if _coconut.isinstance(content, XHTMLContent):  #161 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XHTMLContent)(content))[0]  #161 (line in Coconut source)
            return xmlTextContent("content", XHTMLString(element))  #161 (line in Coconut source)
        if _coconut.isinstance(content, MixedContent):  #162 (line in Coconut source)
            _coconut_case_media_type_0 = _coconut.data_fields_tuple(_coconut.fields_of(MixedContent)(content))[0]  #162 (line in Coconut source)
            nodes = _coconut.data_fields_tuple(_coconut.fields_of(MixedContent)(content))[1]  #162 (line in Coconut source)
            return Element(  #162 (line in Coconut source)
                atomName("content"), mb(_coconut_partial(atomAttr, "type"), _coconut_case_media_type_0), nodes)  #163 (line in Coconut source)
        if _coconut.isinstance(content, ExternalContent):  #165 (line in Coconut source)
            _coconut_case_media_type_1 = _coconut.data_fields_tuple(_coconut.fields_of(ExternalContent)(content))[0]  #165 (line in Coconut source)
            uri = _coconut.data_fields_tuple(_coconut.fields_of(ExternalContent)(content))[1]  #165 (line in Coconut source)
            return Element(  #165 (line in Coconut source)
                atomName("content"),  #166 (line in Coconut source)
                [atomAttr("src", uri), *mb(_coconut_partial(atomAttr, "type"), _coconut_case_media_type_1)])  #167 (line in Coconut source)


        raise _coconut.NotImplementedError  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('1 content', {"content": 'EntryContent', "return": 'Element'})  #154 (line in Coconut source)
    def xmlContent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    xmlContent :: EntryContent -> Element
    """  #154 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        if not _coconut_match_check_0:  #159 (line in Coconut source)
            if _coconut_match_args_len == 1:  #159 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #159 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, PlainContent if TYPE_CHECKING or _coconut_type(PlainContent) is _coconut_type else _coconut_checkable(PlainContent)):  #159 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, PlainContent, 'PlainContent', 1)  # type: _coconut_matched_fields  #159 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #159 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #159 (line in Coconut source)
                        if not _coconut_match_kwargs:  #159 (line in Coconut source)
                            _coconut_match_check_0 = True  #159 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #159 (line in Coconut source)
                        _coconut_match_check_0 = None  #159 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, PlainContent, 'PlainContent', 1, ())  #159 (line in Coconut source)
            if _coconut_match_check_0:  #159 (line in Coconut source)
                text = _coconut_match_set_name_text  #159 (line in Coconut source)

                return _coconut_tail_call_of(xmlTextContent)("content", TextString(text))  #159 (line in Coconut source)

        if not _coconut_match_check_0:  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, HTMLContent if TYPE_CHECKING or _coconut_type(HTMLContent) is _coconut_type else _coconut_checkable(HTMLContent)):  #160 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, HTMLContent, 'HTMLContent', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_3[0]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #160 (line in Coconut source)
                        _coconut_match_check_0 = None  #160 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, HTMLContent, 'HTMLContent', 1, ())  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                html = _coconut_match_set_name_html  #160 (line in Coconut source)

                return _coconut_tail_call_of(xmlTextContent)("content", HTMLString(html))  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, XHTMLContent if TYPE_CHECKING or _coconut_type(XHTMLContent) is _coconut_type else _coconut_checkable(XHTMLContent)):  #161 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, XHTMLContent, 'XHTMLContent', 1)  # type: _coconut_matched_fields  #161 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_5[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_0 = True  #161 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #161 (line in Coconut source)
                        _coconut_match_check_0 = None  #161 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, XHTMLContent, 'XHTMLContent', 1, ())  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)
                element = _coconut_match_set_name_element  #161 (line in Coconut source)

                return _coconut_tail_call_of(xmlTextContent)("content", XHTMLString(element))  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, MixedContent if TYPE_CHECKING or _coconut_type(MixedContent) is _coconut_type else _coconut_checkable(MixedContent)):  #162 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, MixedContent, 'MixedContent', 2)  # type: _coconut_matched_fields  #162 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_media_type = _coconut_match_temp_7[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_nodes = _coconut_match_temp_7[1]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_0 = True  #162 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #162 (line in Coconut source)
                        _coconut_match_check_0 = None  #162 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, MixedContent, 'MixedContent', 2, ())  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                media_type = _coconut_match_set_name_media_type  #162 (line in Coconut source)
                nodes = _coconut_match_set_name_nodes  #162 (line in Coconut source)

                return _coconut_tail_call_of(Element)(  #162 (line in Coconut source)
                    atomName("content"), mb(_coconut_partial(atomAttr, "type"), media_type), nodes)  #163 (line in Coconut source)

        if not _coconut_match_check_0:  #165 (line in Coconut source)
            if _coconut_match_args_len == 1:  #165 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #165 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, ExternalContent if TYPE_CHECKING or _coconut_type(ExternalContent) is _coconut_type else _coconut_checkable(ExternalContent)):  #165 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, ExternalContent, 'ExternalContent', 2)  # type: _coconut_matched_fields  #165 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #165 (line in Coconut source)
                        _coconut_match_set_name_media_type = _coconut_match_temp_9[0]  #165 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_9[1]  #165 (line in Coconut source)
                        if not _coconut_match_kwargs:  #165 (line in Coconut source)
                            _coconut_match_check_0 = True  #165 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #165 (line in Coconut source)
                        _coconut_match_check_0 = None  #165 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, ExternalContent, 'ExternalContent', 2, ())  #165 (line in Coconut source)
            if _coconut_match_check_0:  #165 (line in Coconut source)
                media_type = _coconut_match_set_name_media_type  #165 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #165 (line in Coconut source)

                return _coconut_tail_call_of(Element)(  #165 (line in Coconut source)
                    atomName("content"),  #166 (line in Coconut source)
                    [atomAttr("src", uri), *mb(_coconut_partial(atomAttr, "type"), media_type)])  #167 (line in Coconut source)



        if not _coconut_match_check_0:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def xmlContent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #154 (line in Coconut source)




@_coconut_tco  #171 (line in Coconut source)
def xmlCategory(category: Category) -> Element:  #171 (line in Coconut source)
    """
    xmlCategory :: Category -> Element
    """  #174 (line in Coconut source)
    return _coconut_tail_call_of(node)(atomName("category"), [  #175 (line in Coconut source)
        atomAttr("term", category.catTerm),  #176 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "scheme"), category.catScheme),  #177 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "label"), category.catLabel)]  #178 (line in Coconut source)
        , category.catOther)  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlCategory)  #171 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def xmlLink(link: Link) -> Element:  #182 (line in Coconut source)
    """
    xmlLink :: Link -> Element
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(node)(atomName("link"), [  #186 (line in Coconut source)
        atomAttr("href", link.linkHref),  #187 (line in Coconut source)
        *mb(lambda rel: atomAttr("rel", either(ident, ident, rel)), link.linkRel),  #188 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "type"), link.linkType),  #189 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "hreflang"), link.linkHrefLang),  #190 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "title"), link.linkTitle),  #191 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "length"), link.linkLength),  #192 (line in Coconut source)
        *link.linkAttrs]  #193 (line in Coconut source)
        , link.linkOther)  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlLink)  #182 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def xmlSource(source: Source) -> Element:  #197 (line in Coconut source)
    """
    xmlSource :: Source -> Element
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(node)(atomName("source"), (), [  #201 (line in Coconut source)
        *source.sourceOther,  #202 (line in Coconut source)
        *map(xmlAuthor, source.sourceAuthors),  #203 (line in Coconut source)
        *map(xmlCategory, source.sourceCategories),  #204 (line in Coconut source)
        *mb(xmlGenerator, source.sourceGenerator),  #205 (line in Coconut source)
        *mb(xmlIcon, source.sourceIcon),  #206 (line in Coconut source)
        *mb(xmlId, source.sourceId),  #207 (line in Coconut source)
        *map(xmlLink, source.sourceLinks),  #208 (line in Coconut source)
        *mb(xmlLogo, source.sourceLogo),  #209 (line in Coconut source)
        *mb(xmlRights, source.sourceRights),  #210 (line in Coconut source)
        *mb(xmlSubtitle, source.sourceSubtitle),  #211 (line in Coconut source)
        *mb(xmlTitle, source.sourceTitle),  #212 (line in Coconut source)
        *mb(xmlUpdated, source.sourceUpdated)])  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlSource)  #197 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def xmlGenerator(generator: Generator) -> Element:  #217 (line in Coconut source)
    """
    xmlGenerator :: Generator -> Element
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(atomName("generator"), generator.genText, [  #221 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "uri"), generator.genURI),  #222 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "version"), generator.genVersion)])  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlGenerator)  #217 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def xmlAuthor(person: Person) -> Element:  #227 (line in Coconut source)
    """
    xmlAuthor :: Person -> Element
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(atomNode)("author", xmlPerson(person))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlAuthor)  #227 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def xmlContributor(person: Person) -> Element:  #234 (line in Coconut source)
    """
    xmlContributor :: Person -> Element
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(atomNode)("contributor", xmlPerson(person))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlContributor)  #234 (line in Coconut source)


def xmlPerson(person: Person) -> _coconut.typing.Sequence[Node]:  #241 (line in Coconut source)
    """
    xmlPerson :: Person -> [Node]
    """  #244 (line in Coconut source)
    return [  #245 (line in Coconut source)
        *map(NodeElement, [  #246 (line in Coconut source)
            atomLeaf("name", person.personName),  #247 (line in Coconut source)
            *mb(_coconut_partial(atomLeaf, "uri"), person.personURI),  #248 (line in Coconut source)
            *mb(_coconut_partial(atomLeaf, "email"), person.personEmail),  #249 (line in Coconut source)
            *person.personOther]),]  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlPerson)  #241 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def xmlInReplyTo(reply: InReplyTo) -> Element:  #255 (line in Coconut source)
    """
    xmlInReplyTo :: InReplyTo -> Element
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(Element)(atomThreadName("in-reply-to"), [  #259 (line in Coconut source)
        atomAttr("ref", reply.replyToRef),  #260 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "href"), reply.replyToHRef),  #261 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "type"), reply.replyToType),  #262 (line in Coconut source)
        *mb(_coconut_partial(atomAttr, "source"), reply.replyToSource),  #263 (line in Coconut source)
        *reply.replyToOther]  #264 (line in Coconut source)
        , reply.replyToContent)  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlInReplyTo)  #255 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def xmlInReplyTotal(total: InReplyTotal) -> Element:  #268 (line in Coconut source)
    """
    xmlInReplyTotal :: InReplyTotal -> Element
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(atomThreadName("total"), str(total.replyToTotal), total.replyToTotalOther)  #272 (line in Coconut source)


#: xmlId :: Text -> Element
if not TYPE_CHECKING: _coconut_lazy_annotate_def(xmlInReplyTotal)  #268 (line in Coconut source)


xmlId: _coconut.typing.Callable[[str], Element] = _coconut_partial(atomLeaf, "id")  #276 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #276 (line in Coconut source)
#: xmlIcon :: URI -> Element
xmlIcon: _coconut.typing.Callable[[str], Element] = _coconut_partial(atomLeaf, "icon")  #278 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #278 (line in Coconut source)
#: xmlLogo :: URI -> Element
xmlLogo: _coconut.typing.Callable[[str], Element] = _coconut_partial(atomLeaf, "logo")  #280 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #280 (line in Coconut source)
#: xmlUpdated :: Date -> Element
xmlUpdated: _coconut.typing.Callable[[str], Element] = _coconut_partial(atomLeaf, "updated")  #282 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #282 (line in Coconut source)
#: xmlPublished :: Date -> Element
xmlPublished: _coconut.typing.Callable[[str], Element] = _coconut_partial(atomLeaf, "published")  #284 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #284 (line in Coconut source)


if TYPE_CHECKING:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    def xmlTextContent(name: str, content: TextContent) -> Element:  #287 (line in Coconut source)
        """
    xmlTextContent :: Text -> TextContent -> Element
    """  #287 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #287 (line in Coconut source)
            if _coconut.isinstance(content, _coconut.unhandled_data_type(TextString, 1)[0] or TextString) or _coconut.isinstance(content, _coconut.unhandled_data_type(HTMLString, 1)[0] or HTMLString) or _coconut.isinstance(content, _coconut.unhandled_data_type(XHTMLString, 1)[0] or XHTMLString):  #287 (line in Coconut source)
                pass  #287 (line in Coconut source)
            else:  #287 (line in Coconut source)
                _coconut.match_must_be_total(content)  #287 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, TextString, 'TextString', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, HTMLString, 'HTMLString', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, XHTMLString, 'XHTMLString', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
        if _coconut.isinstance(content, TextString):  #292 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(TextString)(content))[0]  #292 (line in Coconut source)
            return leaf(atomName(name), text, [atomAttr("type", "text"),])  #292 (line in Coconut source)
        if _coconut.isinstance(content, HTMLString):  #293 (line in Coconut source)
            html = _coconut.data_fields_tuple(_coconut.fields_of(HTMLString)(content))[0]  #293 (line in Coconut source)
            return leaf(atomName(name), html, [atomAttr("type", "html"),])  #293 (line in Coconut source)
        if _coconut.isinstance(content, XHTMLString):  #294 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(XHTMLString)(content))[0]  #294 (line in Coconut source)
            return node(  #294 (line in Coconut source)
                atomName(name), [atomAttr("type", "xhtml"),], [element,])  #295 (line in Coconut source)


        #: xmlRights :: TextContent -> Element
        raise _coconut.NotImplementedError  #287 (line in Coconut source)
else:  #287 (line in Coconut source)
    @_coconut_tco  #287 (line in Coconut source)
    @_coconut_match_params('2 name, content', {"name": 'str', "content": 'TextContent', "return": 'Element'})  #287 (line in Coconut source)
    def xmlTextContent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #287 (line in Coconut source)
        """
    xmlTextContent :: Text -> TextContent -> Element
    """  #287 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #287 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #287 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #287 (line in Coconut source)
        if not _coconut_match_check_1:  #292 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, TextString if TYPE_CHECKING or _coconut_type(TextString) is _coconut_type else _coconut_checkable(TextString)):  #292 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, TextString, 'TextString', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_11[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_1 = True  #292 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #292 (line in Coconut source)
                        _coconut_match_check_1 = None  #292 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, TextString, 'TextString', 1, ())  #292 (line in Coconut source)
            if _coconut_match_check_1:  #292 (line in Coconut source)
                name = _coconut_match_set_name_name  #292 (line in Coconut source)
                text = _coconut_match_set_name_text  #292 (line in Coconut source)

                return _coconut_tail_call_of(leaf)(atomName(name), text, [atomAttr("type", "text"),])  #292 (line in Coconut source)

        if not _coconut_match_check_1:  #293 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #293 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #293 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, HTMLString if TYPE_CHECKING or _coconut_type(HTMLString) is _coconut_type else _coconut_checkable(HTMLString)):  #293 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, HTMLString, 'HTMLString', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_html = _coconut_match_temp_13[0]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_1 = True  #293 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #293 (line in Coconut source)
                        _coconut_match_check_1 = None  #293 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, HTMLString, 'HTMLString', 1, ())  #293 (line in Coconut source)
            if _coconut_match_check_1:  #293 (line in Coconut source)
                name = _coconut_match_set_name_name  #293 (line in Coconut source)
                html = _coconut_match_set_name_html  #293 (line in Coconut source)

                return _coconut_tail_call_of(leaf)(atomName(name), html, [atomAttr("type", "html"),])  #293 (line in Coconut source)

        if not _coconut_match_check_1:  #294 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("name" not in _coconut_match_kwargs):  #294 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_args[0]  #294 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, XHTMLString if TYPE_CHECKING or _coconut_type(XHTMLString) is _coconut_type else _coconut_checkable(XHTMLString)):  #294 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, XHTMLString, 'XHTMLString', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #294 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_15[0]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_1 = True  #294 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #294 (line in Coconut source)
                        _coconut_match_check_1 = None  #294 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_14, XHTMLString, 'XHTMLString', 1, ())  #294 (line in Coconut source)
            if _coconut_match_check_1:  #294 (line in Coconut source)
                name = _coconut_match_set_name_name  #294 (line in Coconut source)
                element = _coconut_match_set_name_element  #294 (line in Coconut source)

                return _coconut_tail_call_of(node)(  #294 (line in Coconut source)
                    atomName(name), [atomAttr("type", "xhtml"),], [element,])  #295 (line in Coconut source)




        if not _coconut_match_check_1:  #287 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def xmlTextContent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #287 (line in Coconut source)




xmlRights: _coconut.typing.Callable[[TextContent], Element] = _coconut_partial(xmlTextContent, "rights")  #300 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #300 (line in Coconut source)
#: xmlTitle :: TextContent -> Element
xmlTitle: _coconut.typing.Callable[[TextContent], Element] = _coconut_partial(xmlTextContent, "title")  #302 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #302 (line in Coconut source)
#: xmlSubtitle :: TextContent -> Element
xmlSubtitle: _coconut.typing.Callable[[TextContent], Element] = _coconut_partial(xmlTextContent, "subtitle")  #304 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #304 (line in Coconut source)
#: xmlSummary :: TextContent -> Element
xmlSummary: _coconut.typing.Callable[[TextContent], Element] = _coconut_partial(xmlTextContent, "summary")  #306 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #306 (line in Coconut source)


__all__ = [  #309 (line in Coconut source)
    "atom_prefix",  #310 (line in Coconut source)
    "atom_thr_prefix",  #311 (line in Coconut source)
    "atomNS",  #312 (line in Coconut source)
    "atomThreadNS",  #313 (line in Coconut source)
    "xmlns_atom",  #314 (line in Coconut source)
    "atomName",  #315 (line in Coconut source)
    "atomAttr",  #316 (line in Coconut source)
    "atomNode",  #317 (line in Coconut source)
    "atomLeaf",  #318 (line in Coconut source)
    "atomThreadName",  #319 (line in Coconut source)
    "atomThreadNode",  #320 (line in Coconut source)
    "atomThreadLeaf",  #321 (line in Coconut source)
    "xmlFeed",  #322 (line in Coconut source)
    "textFeed",  #323 (line in Coconut source)
    "xmlEntry",  #324 (line in Coconut source)
    "xmlContent",  #325 (line in Coconut source)
    "xmlCategory",  #326 (line in Coconut source)
    "xmlLink",  #327 (line in Coconut source)
    "xmlSource",  #328 (line in Coconut source)
    "xmlGenerator",  #329 (line in Coconut source)
    "xmlAuthor",  #330 (line in Coconut source)
    "xmlContributor",  #331 (line in Coconut source)
    "xmlPerson",  #332 (line in Coconut source)
    "xmlInReplyTo",  #333 (line in Coconut source)
    "xmlInReplyTotal",  #334 (line in Coconut source)
    "xmlId",  #335 (line in Coconut source)
    "xmlIcon",  #336 (line in Coconut source)
    "xmlLogo",  #337 (line in Coconut source)
    "xmlUpdated",  #338 (line in Coconut source)
    "xmlPublished",  #339 (line in Coconut source)
    "xmlRights",  #340 (line in Coconut source)
    "xmlTitle",  #341 (line in Coconut source)
    "xmlSubtitle",  #342 (line in Coconut source)
    "xmlSummary",  #343 (line in Coconut source)
    "xmlTextContent",  #344 (line in Coconut source)
    "mb"]  #345 (line in Coconut source)
