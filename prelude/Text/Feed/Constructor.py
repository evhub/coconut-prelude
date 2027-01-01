#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5c65e6e0

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/Feed/Constructor.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Feed.Constructor (the feed package): making a feed of any kind.

    item = (
        newItem(RSSKind())
        |> withItemTitle$("One")
        |> withItemLink$("https://example.com/1")
        |> withItemDescription$("The first.")
    )
    feed = (
        newFeed(RSSKind())
        |> withFeedTitle$("Notes")
        |> withFeedHome$("https://example.com/")
        |> addItem$(item)
    )
    textFeed(feed)  # from Text.Feed.Export

Each with... function gives a changed copy, so the same steps make an Atom feed from
newFeed(AtomKind()). An XMLFeed is taken to be like RSS.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



if TYPE_CHECKING:  #22 (line in Coconut source)
    import typing as T  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    try:  #22 (line in Coconut source)
        T = _coconut.typing  #22 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #22 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #22 (line in Coconut source)

from prelude.base.feeds import findChild  #24 (line in Coconut source)
from prelude.base.feeds import leaf  #24 (line in Coconut source)
from prelude.base.feeds import mb  #24 (line in Coconut source)
from prelude.base.feeds import mkAttr  #24 (line in Coconut source)
from prelude.base.feeds import node  #24 (line in Coconut source)
from prelude.base.feeds import strContent  #24 (line in Coconut source)
from prelude.base.types import Just  #25 (line in Coconut source)
from prelude.base.types import Left  #25 (line in Coconut source)
from prelude.base.types import Maybe  #25 (line in Coconut source)
from prelude.base.types import maybe  #25 (line in Coconut source)
from prelude.base.types import nothing  #25 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #26 (line in Coconut source)
from prelude.Data.XML.Types import Element  #27 (line in Coconut source)
from prelude.Data.XML.Types import isElement  #27 (line in Coconut source)
from prelude.Data.XML.Types import Name  #27 (line in Coconut source)
from prelude.Data.XML.Types import Node  #27 (line in Coconut source)
from prelude.Data.XML.Types import NodeElement  #27 (line in Coconut source)
import prelude.Text.Atom.Feed as _Atom  #28 (line in Coconut source)
from prelude.Text.Atom.Feed import HTMLContent  #29 (line in Coconut source)
from prelude.Text.Atom.Feed import TextString  #29 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Creator  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Date  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Identifier  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Language  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Relation  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Rights  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Source  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DC_Subject  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DCInfo  #30 (line in Coconut source)
from prelude.Text.DublinCore.Types import DCItem  #30 (line in Coconut source)
from prelude.Text.Feed.Query import _rel  #42 (line in Coconut source)
from prelude.Text.Feed.Types import AtomFeed  #43 (line in Coconut source)
from prelude.Text.Feed.Types import AtomItem  #43 (line in Coconut source)
from prelude.Text.Feed.Types import AtomKind  #43 (line in Coconut source)
from prelude.Text.Feed.Types import Feed  #43 (line in Coconut source)
from prelude.Text.Feed.Types import FeedKind  #43 (line in Coconut source)
from prelude.Text.Feed.Types import Item  #43 (line in Coconut source)
from prelude.Text.Feed.Types import RDFKind  #43 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Feed  #43 (line in Coconut source)
from prelude.Text.Feed.Types import RSS1Item  #43 (line in Coconut source)
from prelude.Text.Feed.Types import RSSFeed  #43 (line in Coconut source)
from prelude.Text.Feed.Types import RSSItem  #43 (line in Coconut source)
from prelude.Text.Feed.Types import RSSKind  #43 (line in Coconut source)
from prelude.Text.Feed.Types import XMLFeed  #43 (line in Coconut source)
from prelude.Text.Feed.Types import XMLItem  #43 (line in Coconut source)
import prelude.Text.RSS.Syntax as _RSS  #59 (line in Coconut source)
import prelude.Text.RSS1.Syntax as _RSS1  #60 (line in Coconut source)
from prelude.Text.RSS1.Utils import conName  #61 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #63 (line in Coconut source)
if TYPE_CHECKING:  #63 (line in Coconut source)
    FeedSetter = _coconut.TypeAliasType("FeedSetter", '_coconut.typing.Callable[[_coconut_typevar_A_0, Feed], Feed]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #63 (line in Coconut source)
else:  #63 (line in Coconut source)
    FeedSetter = _coconut_type_alias('FeedSetter', '_coconut.typing.Callable[[_coconut_typevar_A_0, Feed], Feed]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #63 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #64 (line in Coconut source)
if TYPE_CHECKING:  #64 (line in Coconut source)
    ItemSetter = _coconut.TypeAliasType("ItemSetter", '_coconut.typing.Callable[[_coconut_typevar_A_1, Item], Item]', type_params=(_coconut_typevar_A_1,))  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    ItemSetter = _coconut_type_alias('ItemSetter', '_coconut.typing.Callable[[_coconut_typevar_A_1, Item], Item]', _coconut.globals(), None, None, (_coconut_typevar_A_1,))  #64 (line in Coconut source)



# Changing each kind of thing:


@_coconut_tco  #70 (line in Coconut source)
def _channel(feed: _RSS.RSS, **changes: T.Any) -> Feed:  #70 (line in Coconut source)
    return _coconut_tail_call_of(RSSFeed)(  #70 (line in Coconut source)
        feed._replace(rssChannel=feed.rssChannel._replace(**changes)))  #71 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_channel)  #70 (line in Coconut source)


@_coconut_tco  #75 (line in Coconut source)
def _channel1(feed: _RSS1.Feed, **changes: T.Any) -> Feed:  #75 (line in Coconut source)
    return _coconut_tail_call_of(RSS1Feed)(  #75 (line in Coconut source)
        feed._replace(feedChannel=feed.feedChannel._replace(**changes)))  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_channel1)  #75 (line in Coconut source)


def _set_dc(info: DCInfo, text: str, items: _coconut.typing.Sequence[DCItem]) -> _coconut.typing.Sequence[DCItem]:  #80 (line in Coconut source)
    """Changes the first item about something, or adds one."""  #81 (line in Coconut source)
    found = next((i for i, item in enumerate(items) if item.dcElt == info), None)  #82 (line in Coconut source)
    return (  #83 (line in Coconut source)
        [DCItem(info, text), *items] if found is None  #84 (line in Coconut source)
        else [*items[:found], DCItem(info, text), *items[found + 1:]])  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_dc)  #80 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def _channel_dc(feed: _RSS1.Feed, info: DCInfo, text: str) -> Feed:  #89 (line in Coconut source)
    return _coconut_tail_call_of(_channel1)(  #89 (line in Coconut source)
        feed, channelDC=_set_dc(info, text, feed.feedChannel.channelDC))  #90 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_channel_dc)  #89 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _item_dc(item: _RSS1.Item, info: DCInfo, text: str) -> Item:  #94 (line in Coconut source)
    return _coconut_tail_call_of(RSS1Item)(  #94 (line in Coconut source)
        item._replace(itemDC=_set_dc(info, text, item.itemDC)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item_dc)  #94 (line in Coconut source)


def _is_named(name: Name, child: Node) -> bool:  #99 (line in Coconut source)
    return any(  #99 (line in Coconut source)
        (element.elementName == name for element in isElement(child)))  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_named)  #99 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _set_child(new: Element, element: Element) -> Element:  #104 (line in Coconut source)
    """Puts a child in the place of the ones that have its name, or after the others."""  #105 (line in Coconut source)
    nodes = element.elementNodes  #106 (line in Coconut source)
    index = next(  #107 (line in Coconut source)
        (i for i, child in enumerate(nodes) if _is_named(new.elementName, child)),  #108 (line in Coconut source)
        len(nodes))  #109 (line in Coconut source)
    return _coconut_tail_call_of(element._replace)(elementNodes=(  #111 (line in Coconut source)
        *nodes[:index],  #112 (line in Coconut source)
        NodeElement(new),  #113 (line in Coconut source)
        *(child for child in nodes[index:] if not _is_named(new.elementName, child))))  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_child)  #104 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _add_children(new: _coconut.typing.Sequence[Element], element: Element) -> Element:  #118 (line in Coconut source)
    return _coconut_tail_call_of(element._replace)(  #118 (line in Coconut source)
        elementNodes=(*element.elementNodes, *map(NodeElement, new)))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_children)  #118 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _in_channel(change: _coconut.typing.Callable[[Element], Element], feed: Element) -> Feed:  #123 (line in Coconut source)
    return _coconut_tail_call_of(XMLFeed)(  #123 (line in Coconut source)
        feed._replace(elementNodes=tuple(  #124 (line in Coconut source)
            (NodeElement(change(child.element))  #125 (line in Coconut source)
            if (isinstance)(child, NodeElement) and child.element.elementName == "channel"  #126 (line in Coconut source)
            else child  #127 (line in Coconut source)
            for child in feed.elementNodes))))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_channel)  #123 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _set_in_channel(name: str, text: str, feed: Element) -> Feed:  #133 (line in Coconut source)
    return _coconut_tail_call_of(_in_channel)(_coconut_partial(  #133 (line in Coconut source)
        _set_child, leaf(Name(name), text)), feed)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_in_channel)  #133 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _set_in_item(name: str, text: str, item: Element) -> Item:  #138 (line in Coconut source)
    return _coconut_tail_call_of(XMLItem)(  #138 (line in Coconut source)
        _set_child(leaf(Name(name), text), item))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_in_item)  #138 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _link(  #143 (line in Coconut source)
    rel: str,  #144 (line in Coconut source)
    url: str,  #145 (line in Coconut source)
    media_type: Maybe[str]=nothing) -> _Atom.Link:  #146 (line in Coconut source)
    return _coconut_tail_call_of(_Atom.Link)(  #147 (line in Coconut source)
        url, Just(Left(rel)), media_type)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_link)  #143 (line in Coconut source)


def _set_link(link: _Atom.Link, links: _coconut.typing.Sequence[_Atom.Link]) -> _coconut.typing.Sequence[_Atom.Link]:  #152 (line in Coconut source)
    """Puts a link first, in place of any with the same relation."""  #153 (line in Coconut source)
    return [link, *(other for other in links if _rel(other) != _rel(link))]  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_link)  #152 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _xml_category(category: (_coconut.typing.Tuple[str, Maybe[str]])) -> Element:  #157 (line in Coconut source)
    return _coconut_tail_call_of(leaf)(  #157 (line in Coconut source)
        Name("category"), category[0], mb(_coconut_partial(mkAttr, "domain"), category[1]))  #158 (line in Coconut source)


# Feeds:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_xml_category)  #157 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def newFeed(kind: FeedKind) -> Feed:  #165 (line in Coconut source)
        """
    newFeed :: FeedKind -> Feed
    -- with values that say they haven't been filled in, where there have to be some
    """  #165 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #165 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(AtomKind, 0)[0] or AtomKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(RSSKind, 1)[0] or RSSKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(RDFKind, 1)[0] or RDFKind):  #165 (line in Coconut source)
                pass  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #165 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, AtomKind, 'AtomKind', 0)  # type: _coconut_matched_fields  #171 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, RSSKind, 'RSSKind', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, RDFKind, 'RDFKind', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(AtomKind, _coconut.typing.cast(AtomKind, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #171 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_0):  #171 (line in Coconut source)
            return AtomFeed(_Atom.nullFeed(  #171 (line in Coconut source)
                "feed-id-not-filled-in",  #172 (line in Coconut source)
                TextString("dummy-title"),  #173 (line in Coconut source)
                "dummy-and-bogus-update-date"))  #174 (line in Coconut source)
        if _coconut.isinstance(kind, RSSKind):  #176 (line in Coconut source)
            _coconut_case_version_0 = _coconut.data_fields_tuple(_coconut.fields_of(RSSKind)(kind))[0]  #176 (line in Coconut source)
            return RSSFeed(  #176 (line in Coconut source)
                _RSS.nullRSS("dummy-title", "default-channel-url")._replace(  #177 (line in Coconut source)
                    rssVersion=fromMaybe("2.0", _coconut_case_version_0)))  #178 (line in Coconut source)
        if _coconut.isinstance(kind, RDFKind):  #181 (line in Coconut source)
            _coconut_case_version_1 = _coconut.data_fields_tuple(_coconut.fields_of(RDFKind)(kind))[0]  #181 (line in Coconut source)
            return RSS1Feed(  #181 (line in Coconut source)
                _RSS1.nullFeed("default-channel-url", "dummy-title")._replace(  #182 (line in Coconut source)
                    feedVersion=fromMaybe("1.0", _coconut_case_version_1)))  #183 (line in Coconut source)


        #: feedFromRSS :: RSS -> Feed
        raise _coconut.NotImplementedError  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'FeedKind', "return": 'Feed'})  #165 (line in Coconut source)
    def newFeed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #165 (line in Coconut source)
        """
    newFeed :: FeedKind -> Feed
    -- with values that say they haven't been filled in, where there have to be some
    """  #165 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #165 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #165 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #165 (line in Coconut source)
        if not _coconut_match_check_0:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, AtomKind if TYPE_CHECKING or _coconut_type(AtomKind) is _coconut_type else _coconut_checkable(AtomKind)):  #171 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, AtomKind, 'AtomKind', 0)  # type: _coconut_matched_fields  #171 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #171 (line in Coconut source)
                        _coconut_match_check_0 = None  #171 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, AtomKind, 'AtomKind', 0, ())  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(_Atom.nullFeed(  #171 (line in Coconut source)
                    "feed-id-not-filled-in",  #172 (line in Coconut source)
                    TextString("dummy-title"),  #173 (line in Coconut source)
                    "dummy-and-bogus-update-date"))  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, RSSKind if TYPE_CHECKING or _coconut_type(RSSKind) is _coconut_type else _coconut_checkable(RSSKind)):  #176 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, RSSKind, 'RSSKind', 1)  # type: _coconut_matched_fields  #176 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_3[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #176 (line in Coconut source)
                        _coconut_match_check_0 = None  #176 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, RSSKind, 'RSSKind', 1, ())  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                version = _coconut_match_set_name_version  #176 (line in Coconut source)

                return _coconut_tail_call_of(RSSFeed)(  #176 (line in Coconut source)
                    _RSS.nullRSS("dummy-title", "default-channel-url")._replace(  #177 (line in Coconut source)
                        rssVersion=fromMaybe("2.0", version)))  #178 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, RDFKind if TYPE_CHECKING or _coconut_type(RDFKind) is _coconut_type else _coconut_checkable(RDFKind)):  #181 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, RDFKind, 'RDFKind', 1)  # type: _coconut_matched_fields  #181 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_version = _coconut_match_temp_5[0]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_0 = True  #181 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #181 (line in Coconut source)
                        _coconut_match_check_0 = None  #181 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, RDFKind, 'RDFKind', 1, ())  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                version = _coconut_match_set_name_version  #181 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Feed)(  #181 (line in Coconut source)
                    _RSS1.nullFeed("default-channel-url", "dummy-title")._replace(  #182 (line in Coconut source)
                        feedVersion=fromMaybe("1.0", version)))  #183 (line in Coconut source)




        if not _coconut_match_check_0:  #165 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def newFeed', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #165 (line in Coconut source)




feedFromRSS: _coconut.typing.Callable[[_RSS.RSS], Feed] = RSSFeed  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
#: feedFromAtom :: Atom.Feed -> Feed
feedFromAtom: _coconut.typing.Callable[[_Atom.Feed], Feed] = AtomFeed  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
#: feedFromRDF :: RSS1.Feed -> Feed
feedFromRDF: _coconut.typing.Callable[[_RSS1.Feed], Feed] = RSS1Feed  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)
#: feedFromXML :: Element -> Feed
feedFromXML: _coconut.typing.Callable[[Element], Feed] = XMLFeed  #195 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #195 (line in Coconut source)


if TYPE_CHECKING:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    def getFeedKind(feed: Feed) -> FeedKind:  #198 (line in Coconut source)
        """
    getFeedKind :: Feed -> FeedKind
    """  #198 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #198 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #198 (line in Coconut source)
                pass  #198 (line in Coconut source)
            else:  #198 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #198 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #203 (line in Coconut source)
            return AtomKind()  #203 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #204 (line in Coconut source)
            _coconut_case_f_0 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #204 (line in Coconut source)
            return RSSKind(nothing if _coconut_case_f_0.rssVersion == "2.0" else Just(_coconut_case_f_0.rssVersion))  #204 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #205 (line in Coconut source)
            _coconut_case_f_1 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #205 (line in Coconut source)
            return RDFKind(  #205 (line in Coconut source)
                nothing if _coconut_case_f_1.feedVersion == "1.0" else Just(_coconut_case_f_1.feedVersion))  #206 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #208 (line in Coconut source)
            return RSSKind(Just("2.0"))  #208 (line in Coconut source)


        raise _coconut.NotImplementedError  #198 (line in Coconut source)
else:  #198 (line in Coconut source)
    @_coconut_tco  #198 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'FeedKind'})  #198 (line in Coconut source)
    def getFeedKind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #198 (line in Coconut source)
        """
    getFeedKind :: Feed -> FeedKind
    """  #198 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #198 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #198 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #198 (line in Coconut source)
        if not _coconut_match_check_1:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #203 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #203 (line in Coconut source)
                        if not _coconut_match_kwargs:  #203 (line in Coconut source)
                            _coconut_match_check_1 = True  #203 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #203 (line in Coconut source)
                        _coconut_match_check_1 = None  #203 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, AtomFeed, 'AtomFeed', 1, ())  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)

                return _coconut_tail_call_of(AtomKind)()  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            if _coconut_match_args_len == 1:  #204 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #204 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #204 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #204 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #204 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_9[0]  #204 (line in Coconut source)
                        if not _coconut_match_kwargs:  #204 (line in Coconut source)
                            _coconut_match_check_1 = True  #204 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #204 (line in Coconut source)
                        _coconut_match_check_1 = None  #204 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, RSSFeed, 'RSSFeed', 1, ())  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                f = _coconut_match_set_name_f  #204 (line in Coconut source)

                return _coconut_tail_call_of(RSSKind)(nothing if f.rssVersion == "2.0" else Just(f.rssVersion))  #204 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            if _coconut_match_args_len == 1:  #205 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0]  #205 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #205 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #205 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #205 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_11[0]  #205 (line in Coconut source)
                        if not _coconut_match_kwargs:  #205 (line in Coconut source)
                            _coconut_match_check_1 = True  #205 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #205 (line in Coconut source)
                        _coconut_match_check_1 = None  #205 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_10, RSS1Feed, 'RSS1Feed', 1, ())  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                f = _coconut_match_set_name_f  #205 (line in Coconut source)

                return _coconut_tail_call_of(RDFKind)(  #205 (line in Coconut source)
                    nothing if f.feedVersion == "1.0" else Just(f.feedVersion))  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_12, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #208 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #208 (line in Coconut source)
                    if _coconut_match_temp_13 is not None:  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_1 = True  #208 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  #208 (line in Coconut source)
                        _coconut_match_check_1 = None  #208 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_12, XMLFeed, 'XMLFeed', 1, ())  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)

                return _coconut_tail_call_of(RSSKind)(Just("2.0"))  #208 (line in Coconut source)



        if not _coconut_match_check_1:  #198 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getFeedKind', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #198 (line in Coconut source)




if TYPE_CHECKING:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    def addItem(item: Item, feed: Feed) -> Feed:  #211 (line in Coconut source)
        """
    addItem :: Item -> Feed -> Feed
    -- puts an item first; one of another kind has to go through
    --  Text.Feed.Translate's translateItemTo before
    """  #211 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem) and _coconut.isinstance(feed, AtomFeed):  #218 (line in Coconut source)
            entry = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #218 (line in Coconut source)
            _coconut_case_f_2 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #218 (line in Coconut source)
            return AtomFeed(  #218 (line in Coconut source)
                _coconut_case_f_2._replace(feedEntries=[entry, *_coconut_case_f_2.feedEntries]))  #219 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem) and _coconut.isinstance(feed, RSSFeed):  #221 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #221 (line in Coconut source)
            _coconut_case_f_3 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #221 (line in Coconut source)
            return _channel(  #221 (line in Coconut source)
                _coconut_case_f_3, rssItems=[_coconut_case_item_0, *_coconut_case_f_3.rssChannel.rssItems])  #222 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item) and _coconut.isinstance(feed, RSS1Feed):  #224 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #224 (line in Coconut source)
            _coconut_case_f_4 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #224 (line in Coconut source)
            return RSS1Feed(_coconut_case_f_4._replace(  #224 (line in Coconut source)
                feedItems=[_coconut_case_item_1, *_coconut_case_f_4.feedItems],  #225 (line in Coconut source)
                feedChannel=_coconut_case_f_4.feedChannel._replace(  #226 (line in Coconut source)
                    channelItemURIs=[_coconut_case_item_1.itemURI, *_coconut_case_f_4.feedChannel.channelItemURIs])))  #227 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem) and _coconut.isinstance(feed, XMLFeed):  #230 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #230 (line in Coconut source)
            _coconut_case_f_5 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #230 (line in Coconut source)
            return _in_channel(_coconut_partial(_add_first, _coconut_case_item_2), _coconut_case_f_5)  #230 (line in Coconut source)
        _coconut_case_item_3 = _coconut_case_feed_0 = _coconut_sentinel  #231 (line in Coconut source)
        raise ValueError(  #232 (line in Coconut source)
            f"addItem: can't add an item of kind {getItemKind(_coconut_case_item_3)} to a feed of kind {getFeedKind(_coconut_case_feed_0)}")  #233 (line in Coconut source)


else:  #211 (line in Coconut source)
    @_coconut_tco  #211 (line in Coconut source)
    @_coconut_match_params('0 item, feed', {"item": 'Item', "feed": 'Feed', "return": 'Feed'})  #211 (line in Coconut source)
    def addItem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #211 (line in Coconut source)
        """
    addItem :: Item -> Feed -> Feed
    -- puts an item first; one of another kind has to go through
    --  Text.Feed.Translate's translateItemTo before
    """  #211 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #211 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #211 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #211 (line in Coconut source)
        if not _coconut_match_check_2:  #218 (line in Coconut source)
            if _coconut_match_args_len == 2:  #218 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0]  #218 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #218 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_14, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem))) and (_coconut.isinstance(_coconut_match_temp_15, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed))):  #218 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #218 (line in Coconut source)
                    if (_coconut_match_temp_16 is not None) and (_coconut_match_temp_17 is not None):  #218 (line in Coconut source)
                        _coconut_match_set_name_entry = _coconut_match_temp_16[0]  #218 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_17[0]  #218 (line in Coconut source)
                        if not _coconut_match_kwargs:  #218 (line in Coconut source)
                            _coconut_match_check_2 = True  #218 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #218 (line in Coconut source)
                        _coconut_match_check_2 = None  #218 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, AtomItem, 'AtomItem', 1, ())  #218 (line in Coconut source)
            if _coconut_match_check_2:  #218 (line in Coconut source)
                entry = _coconut_match_set_name_entry  #218 (line in Coconut source)
                f = _coconut_match_set_name_f  #218 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(  #218 (line in Coconut source)
                    f._replace(feedEntries=[entry, *f.feedEntries]))  #219 (line in Coconut source)

        if not _coconut_match_check_2:  #221 (line in Coconut source)
            if _coconut_match_args_len == 2:  #221 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #221 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #221 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem))) and (_coconut.isinstance(_coconut_match_temp_19, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed))):  #221 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_19, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_21 is not None):  #221 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_20[0]  #221 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_21[0]  #221 (line in Coconut source)
                        if not _coconut_match_kwargs:  #221 (line in Coconut source)
                            _coconut_match_check_2 = True  #221 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #221 (line in Coconut source)
                        _coconut_match_check_2 = None  #221 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, RSSItem, 'RSSItem', 1, ())  #221 (line in Coconut source)
            if _coconut_match_check_2:  #221 (line in Coconut source)
                item = _coconut_match_set_name_item  #221 (line in Coconut source)
                f = _coconut_match_set_name_f  #221 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(  #221 (line in Coconut source)
                    f, rssItems=[item, *f.rssChannel.rssItems])  #222 (line in Coconut source)

        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if _coconut_match_args_len == 2:  #224 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #224 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[1]  #224 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_22, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item))) and (_coconut.isinstance(_coconut_match_temp_23, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed))):  #224 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_22, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_23, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #224 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_24[0]  #224 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_25[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_2 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #224 (line in Coconut source)
                        _coconut_match_check_2 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, RSS1Item, 'RSS1Item', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                item = _coconut_match_set_name_item  #224 (line in Coconut source)
                f = _coconut_match_set_name_f  #224 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Feed)(f._replace(  #224 (line in Coconut source)
                    feedItems=[item, *f.feedItems],  #225 (line in Coconut source)
                    feedChannel=f.feedChannel._replace(  #226 (line in Coconut source)
                        channelItemURIs=[item.itemURI, *f.feedChannel.channelItemURIs])))  #227 (line in Coconut source)

        if not _coconut_match_check_2:  #230 (line in Coconut source)
            if _coconut_match_args_len == 2:  #230 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #230 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1]  #230 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_26, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem))) and (_coconut.isinstance(_coconut_match_temp_27, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed))):  #230 (line in Coconut source)
                    _coconut_match_temp_28 = _coconut_match_fields(_coconut_match_temp_26, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_27, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #230 (line in Coconut source)
                    if (_coconut_match_temp_28 is not None) and (_coconut_match_temp_29 is not None):  #230 (line in Coconut source)
                        _coconut_match_set_name_item = _coconut_match_temp_28[0]  #230 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_29[0]  #230 (line in Coconut source)
                        if not _coconut_match_kwargs:  #230 (line in Coconut source)
                            _coconut_match_check_2 = True  #230 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_28 is None:  #230 (line in Coconut source)
                        _coconut_match_check_2 = None  #230 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_26, XMLItem, 'XMLItem', 1, ())  #230 (line in Coconut source)
            if _coconut_match_check_2:  #230 (line in Coconut source)
                item = _coconut_match_set_name_item  #230 (line in Coconut source)
                f = _coconut_match_set_name_f  #230 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(_coconut_partial(_add_first, item), f)  #230 (line in Coconut source)

        if not _coconut_match_check_2:  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("item" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("feed" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("item")  #231 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("feed")  #231 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_30  #231 (line in Coconut source)
                _coconut_match_set_name_feed = _coconut_match_temp_31  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_2 = True  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)
                item = _coconut_match_set_name_item  #231 (line in Coconut source)
                feed = _coconut_match_set_name_feed  #231 (line in Coconut source)

                raise ValueError(  #232 (line in Coconut source)
                    f"addItem: can't add an item of kind {getItemKind(item)} to a feed of kind {getFeedKind(feed)}")  #233 (line in Coconut source)



        if not _coconut_match_check_2:  #211 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addItem', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #211 (line in Coconut source)




@_coconut_tco  #237 (line in Coconut source)
def _add_first(item: Element, channel: Element) -> Element:  #237 (line in Coconut source)
    """Adds an item before the others."""  #238 (line in Coconut source)
    nodes = channel.elementNodes  #239 (line in Coconut source)
    index = next(  #240 (line in Coconut source)
        (i for i, child in enumerate(nodes) if _is_named(item.elementName, child)),  #241 (line in Coconut source)
        len(nodes))  #242 (line in Coconut source)
    return _coconut_tail_call_of(channel._replace)(  #244 (line in Coconut source)
        elementNodes=(*nodes[:index], NodeElement(item), *nodes[index:]))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_add_first)  #237 (line in Coconut source)


@_coconut_tco  #249 (line in Coconut source)
def _without_items(channel: Element) -> Element:  #249 (line in Coconut source)
    return _coconut_tail_call_of(channel._replace)(elementNodes=tuple(  #249 (line in Coconut source)
        (child for child in channel.elementNodes if not _is_named(Name("item"), child))))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_without_items)  #249 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def _emptied(feed: Feed) -> Feed:  #254 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #254 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #254 (line in Coconut source)
                pass  #254 (line in Coconut source)
            else:  #254 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #254 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #256 (line in Coconut source)
            _coconut_case_f_6 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #256 (line in Coconut source)
            return AtomFeed(_coconut_case_f_6._replace(feedEntries=()))  #256 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #257 (line in Coconut source)
            _coconut_case_f_7 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #257 (line in Coconut source)
            return _channel(_coconut_case_f_7, rssItems=())  #257 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #258 (line in Coconut source)
            _coconut_case_f_8 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #258 (line in Coconut source)
            return _channel1(_coconut_case_f_8._replace(feedItems=()), channelItemURIs=())  #258 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #259 (line in Coconut source)
            _coconut_case_f_9 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #259 (line in Coconut source)
            return _in_channel(_without_items, _coconut_case_f_9)  #259 (line in Coconut source)


        raise _coconut.NotImplementedError  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    @_coconut_match_params('1 feed', {"feed": 'Feed', "return": 'Feed'})  #254 (line in Coconut source)
    def _emptied(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        if not _coconut_match_check_3:  #256 (line in Coconut source)
            if _coconut_match_args_len == 1:  #256 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #256 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_32, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #256 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_32, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #256 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #256 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_33[0]  #256 (line in Coconut source)
                        if not _coconut_match_kwargs:  #256 (line in Coconut source)
                            _coconut_match_check_3 = True  #256 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #256 (line in Coconut source)
                        _coconut_match_check_3 = None  #256 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_32, AtomFeed, 'AtomFeed', 1, ())  #256 (line in Coconut source)
            if _coconut_match_check_3:  #256 (line in Coconut source)
                f = _coconut_match_set_name_f  #256 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(feedEntries=()))  #256 (line in Coconut source)

        if not _coconut_match_check_3:  #257 (line in Coconut source)
            if _coconut_match_args_len == 1:  #257 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #257 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #257 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_34, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #257 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #257 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_35[0]  #257 (line in Coconut source)
                        if not _coconut_match_kwargs:  #257 (line in Coconut source)
                            _coconut_match_check_3 = True  #257 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #257 (line in Coconut source)
                        _coconut_match_check_3 = None  #257 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_34, RSSFeed, 'RSSFeed', 1, ())  #257 (line in Coconut source)
            if _coconut_match_check_3:  #257 (line in Coconut source)
                f = _coconut_match_set_name_f  #257 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(f, rssItems=())  #257 (line in Coconut source)

        if not _coconut_match_check_3:  #258 (line in Coconut source)
            if _coconut_match_args_len == 1:  #258 (line in Coconut source)
                _coconut_match_temp_36 = _coconut_match_args[0]  #258 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_36, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #258 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_fields(_coconut_match_temp_36, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #258 (line in Coconut source)
                    if _coconut_match_temp_37 is not None:  #258 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_37[0]  #258 (line in Coconut source)
                        if not _coconut_match_kwargs:  #258 (line in Coconut source)
                            _coconut_match_check_3 = True  #258 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_37 is None:  #258 (line in Coconut source)
                        _coconut_match_check_3 = None  #258 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_36, RSS1Feed, 'RSS1Feed', 1, ())  #258 (line in Coconut source)
            if _coconut_match_check_3:  #258 (line in Coconut source)
                f = _coconut_match_set_name_f  #258 (line in Coconut source)

                return _coconut_tail_call_of(_channel1)(f._replace(feedItems=()), channelItemURIs=())  #258 (line in Coconut source)

        if not _coconut_match_check_3:  #259 (line in Coconut source)
            if _coconut_match_args_len == 1:  #259 (line in Coconut source)
                _coconut_match_temp_38 = _coconut_match_args[0]  #259 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_38, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #259 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_fields(_coconut_match_temp_38, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #259 (line in Coconut source)
                    if _coconut_match_temp_39 is not None:  #259 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_39[0]  #259 (line in Coconut source)
                        if not _coconut_match_kwargs:  #259 (line in Coconut source)
                            _coconut_match_check_3 = True  #259 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_39 is None:  #259 (line in Coconut source)
                        _coconut_match_check_3 = None  #259 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_38, XMLFeed, 'XMLFeed', 1, ())  #259 (line in Coconut source)
            if _coconut_match_check_3:  #259 (line in Coconut source)
                f = _coconut_match_set_name_f  #259 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(_without_items, f)  #259 (line in Coconut source)



        if not _coconut_match_check_3:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _emptied', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #254 (line in Coconut source)




def withFeedItems(items: _coconut.typing.Sequence[Item], feed: Feed) -> Feed:  #262 (line in Coconut source)
    """
    withFeedItems :: FeedSetter [Item]
    -- in place of the ones it has
    """  #266 (line in Coconut source)
    return reduce(lambda changed, item: addItem(item, changed), reversed(items), _emptied(feed))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFeedItems)  #262 (line in Coconut source)


if TYPE_CHECKING:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    def withFeedTitle(title: str, feed: Feed) -> Feed:  #270 (line in Coconut source)
        """
    withFeedTitle :: FeedSetter Text
    """  #270 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_3() -> None:  #270 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #270 (line in Coconut source)
                pass  #270 (line in Coconut source)
            else:  #270 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #270 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        _coconut_case_fields_22 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #275 (line in Coconut source)
            _coconut_case_f_10 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #275 (line in Coconut source)
            return AtomFeed(_coconut_case_f_10._replace(feedTitle=TextString(title)))  #275 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #276 (line in Coconut source)
            _coconut_case_f_11 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #276 (line in Coconut source)
            return _channel(_coconut_case_f_11, rssTitle=title)  #276 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #277 (line in Coconut source)
            _coconut_case_f_12 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #277 (line in Coconut source)
            return _channel1(_coconut_case_f_12, channelTitle=title)  #277 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #278 (line in Coconut source)
            _coconut_case_f_13 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #278 (line in Coconut source)
            return _set_in_channel("title", title, _coconut_case_f_13)  #278 (line in Coconut source)


        raise _coconut.NotImplementedError  #270 (line in Coconut source)
else:  #270 (line in Coconut source)
    @_coconut_tco  #270 (line in Coconut source)
    @_coconut_match_params('2 title, feed', {"title": 'str', "feed": 'Feed', "return": 'Feed'})  #270 (line in Coconut source)
    def withFeedTitle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #270 (line in Coconut source)
        """
    withFeedTitle :: FeedSetter Text
    """  #270 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #270 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #270 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #270 (line in Coconut source)
        if not _coconut_match_check_4:  #275 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("title" not in _coconut_match_kwargs):  #275 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #275 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #275 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_40, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #275 (line in Coconut source)
                    _coconut_match_temp_41 = _coconut_match_fields(_coconut_match_temp_40, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_41 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_41[0]  #275 (line in Coconut source)
                        if not _coconut_match_kwargs:  #275 (line in Coconut source)
                            _coconut_match_check_4 = True  #275 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_41 is None:  #275 (line in Coconut source)
                        _coconut_match_check_4 = None  #275 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_40, AtomFeed, 'AtomFeed', 1, ())  #275 (line in Coconut source)
            if _coconut_match_check_4:  #275 (line in Coconut source)
                title = _coconut_match_set_name_title  #275 (line in Coconut source)
                f = _coconut_match_set_name_f  #275 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(feedTitle=TextString(title)))  #275 (line in Coconut source)

        if not _coconut_match_check_4:  #276 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("title" not in _coconut_match_kwargs):  #276 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #276 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[1]  #276 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_42, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #276 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_fields(_coconut_match_temp_42, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                    if _coconut_match_temp_43 is not None:  #276 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_43[0]  #276 (line in Coconut source)
                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                            _coconut_match_check_4 = True  #276 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_43 is None:  #276 (line in Coconut source)
                        _coconut_match_check_4 = None  #276 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_42, RSSFeed, 'RSSFeed', 1, ())  #276 (line in Coconut source)
            if _coconut_match_check_4:  #276 (line in Coconut source)
                title = _coconut_match_set_name_title  #276 (line in Coconut source)
                f = _coconut_match_set_name_f  #276 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(f, rssTitle=title)  #276 (line in Coconut source)

        if not _coconut_match_check_4:  #277 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("title" not in _coconut_match_kwargs):  #277 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #277 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[1]  #277 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_44, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #277 (line in Coconut source)
                    _coconut_match_temp_45 = _coconut_match_fields(_coconut_match_temp_44, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
                    if _coconut_match_temp_45 is not None:  #277 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_45[0]  #277 (line in Coconut source)
                        if not _coconut_match_kwargs:  #277 (line in Coconut source)
                            _coconut_match_check_4 = True  #277 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_45 is None:  #277 (line in Coconut source)
                        _coconut_match_check_4 = None  #277 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_44, RSS1Feed, 'RSS1Feed', 1, ())  #277 (line in Coconut source)
            if _coconut_match_check_4:  #277 (line in Coconut source)
                title = _coconut_match_set_name_title  #277 (line in Coconut source)
                f = _coconut_match_set_name_f  #277 (line in Coconut source)

                return _coconut_tail_call_of(_channel1)(f, channelTitle=title)  #277 (line in Coconut source)

        if not _coconut_match_check_4:  #278 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("title" not in _coconut_match_kwargs):  #278 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #278 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_46, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #278 (line in Coconut source)
                    _coconut_match_temp_47 = _coconut_match_fields(_coconut_match_temp_46, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    if _coconut_match_temp_47 is not None:  #278 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_47[0]  #278 (line in Coconut source)
                        if not _coconut_match_kwargs:  #278 (line in Coconut source)
                            _coconut_match_check_4 = True  #278 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_47 is None:  #278 (line in Coconut source)
                        _coconut_match_check_4 = None  #278 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_46, XMLFeed, 'XMLFeed', 1, ())  #278 (line in Coconut source)
            if _coconut_match_check_4:  #278 (line in Coconut source)
                title = _coconut_match_set_name_title  #278 (line in Coconut source)
                f = _coconut_match_set_name_f  #278 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_channel)("title", title, f)  #278 (line in Coconut source)



        if not _coconut_match_check_4:  #270 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedTitle', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #270 (line in Coconut source)




if TYPE_CHECKING:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def withFeedHome(url: str, feed: Feed) -> Feed:  #281 (line in Coconut source)
        """
    withFeedHome :: FeedSetter URLString
    -- where the feed itself is
    """  #281 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_4() -> None:  #281 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #281 (line in Coconut source)
                pass  #281 (line in Coconut source)
            else:  #281 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #281 (line in Coconut source)
        _coconut_case_fields_23 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
        _coconut_case_fields_24 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        _coconut_case_fields_25 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        _coconut_case_fields_26 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #287 (line in Coconut source)
            _coconut_case_f_14 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #287 (line in Coconut source)
            return AtomFeed(_coconut_case_f_14._replace(  #287 (line in Coconut source)
                feedLinks=_set_link(  #288 (line in Coconut source)
                    _link("self", url, Just("application/atom+xml")), _coconut_case_f_14.feedLinks)))  #289 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #292 (line in Coconut source)
            _coconut_case_f_15 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #292 (line in Coconut source)
            return _channel(_coconut_case_f_15, rssLink=url)  #292 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #293 (line in Coconut source)
            _coconut_case_f_16 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #293 (line in Coconut source)
            return _channel1(_coconut_case_f_16, channelURI=url)  #293 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #294 (line in Coconut source)
            _coconut_case_f_17 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #294 (line in Coconut source)
            return _set_in_channel("link", url, _coconut_case_f_17)  #294 (line in Coconut source)


        raise _coconut.NotImplementedError  #281 (line in Coconut source)
else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('2 url, feed', {"url": 'str', "feed": 'Feed', "return": 'Feed'})  #281 (line in Coconut source)
    def withFeedHome(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """
    withFeedHome :: FeedSetter URLString
    -- where the feed itself is
    """  #281 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #281 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
        if not _coconut_match_check_5:  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #287 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #287 (line in Coconut source)
                _coconut_match_temp_48 = _coconut_match_args[1]  #287 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_48, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #287 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_fields(_coconut_match_temp_48, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #287 (line in Coconut source)
                    if _coconut_match_temp_49 is not None:  #287 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_49[0]  #287 (line in Coconut source)
                        if not _coconut_match_kwargs:  #287 (line in Coconut source)
                            _coconut_match_check_5 = True  #287 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_49 is None:  #287 (line in Coconut source)
                        _coconut_match_check_5 = None  #287 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_48, AtomFeed, 'AtomFeed', 1, ())  #287 (line in Coconut source)
            if _coconut_match_check_5:  #287 (line in Coconut source)
                url = _coconut_match_set_name_url  #287 (line in Coconut source)
                f = _coconut_match_set_name_f  #287 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(  #287 (line in Coconut source)
                    feedLinks=_set_link(  #288 (line in Coconut source)
                        _link("self", url, Just("application/atom+xml")), f.feedLinks)))  #289 (line in Coconut source)

        if not _coconut_match_check_5:  #292 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #292 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[1]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_50, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #292 (line in Coconut source)
                    _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    if _coconut_match_temp_51 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_51[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_5 = True  #292 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #292 (line in Coconut source)
                        _coconut_match_check_5 = None  #292 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_50, RSSFeed, 'RSSFeed', 1, ())  #292 (line in Coconut source)
            if _coconut_match_check_5:  #292 (line in Coconut source)
                url = _coconut_match_set_name_url  #292 (line in Coconut source)
                f = _coconut_match_set_name_f  #292 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(f, rssLink=url)  #292 (line in Coconut source)

        if not _coconut_match_check_5:  #293 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #293 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #293 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_52, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #293 (line in Coconut source)
                    _coconut_match_temp_53 = _coconut_match_fields(_coconut_match_temp_52, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                    if _coconut_match_temp_53 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_53[0]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_5 = True  #293 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_53 is None:  #293 (line in Coconut source)
                        _coconut_match_check_5 = None  #293 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_52, RSS1Feed, 'RSS1Feed', 1, ())  #293 (line in Coconut source)
            if _coconut_match_check_5:  #293 (line in Coconut source)
                url = _coconut_match_set_name_url  #293 (line in Coconut source)
                f = _coconut_match_set_name_f  #293 (line in Coconut source)

                return _coconut_tail_call_of(_channel1)(f, channelURI=url)  #293 (line in Coconut source)

        if not _coconut_match_check_5:  #294 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #294 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #294 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_54, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #294 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_fields(_coconut_match_temp_54, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #294 (line in Coconut source)
                    if _coconut_match_temp_55 is not None:  #294 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_55[0]  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_5 = True  #294 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_55 is None:  #294 (line in Coconut source)
                        _coconut_match_check_5 = None  #294 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_54, XMLFeed, 'XMLFeed', 1, ())  #294 (line in Coconut source)
            if _coconut_match_check_5:  #294 (line in Coconut source)
                url = _coconut_match_set_name_url  #294 (line in Coconut source)
                f = _coconut_match_set_name_f  #294 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_channel)("link", url, f)  #294 (line in Coconut source)



        if not _coconut_match_check_5:  #281 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedHome', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #281 (line in Coconut source)




if TYPE_CHECKING:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    def withFeedHTML(url: str, feed: Feed) -> Feed:  #297 (line in Coconut source)
        """
    withFeedHTML :: FeedSetter URLString
    -- the page that the feed is about
    """  #297 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_5() -> None:  #297 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #297 (line in Coconut source)
                pass  #297 (line in Coconut source)
            else:  #297 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #297 (line in Coconut source)
        _coconut_case_fields_27 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
        _coconut_case_fields_28 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
        _coconut_case_fields_29 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
        _coconut_case_fields_30 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #303 (line in Coconut source)
            _coconut_case_f_18 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #303 (line in Coconut source)
            return AtomFeed(_coconut_case_f_18._replace(  #303 (line in Coconut source)
                feedLinks=_set_link(_link("alternate", url, Just("text/html")), _coconut_case_f_18.feedLinks)))  #304 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #306 (line in Coconut source)
            _coconut_case_f_19 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #306 (line in Coconut source)
            return _channel(_coconut_case_f_19, rssLink=url)  #306 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #307 (line in Coconut source)
            _coconut_case_f_20 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #307 (line in Coconut source)
            return _channel1(_coconut_case_f_20, channelLink=url)  #307 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #308 (line in Coconut source)
            _coconut_case_f_21 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #308 (line in Coconut source)
            return _set_in_channel("link", url, _coconut_case_f_21)  #308 (line in Coconut source)


        raise _coconut.NotImplementedError  #297 (line in Coconut source)
else:  #297 (line in Coconut source)
    @_coconut_tco  #297 (line in Coconut source)
    @_coconut_match_params('2 url, feed', {"url": 'str', "feed": 'Feed', "return": 'Feed'})  #297 (line in Coconut source)
    def withFeedHTML(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #297 (line in Coconut source)
        """
    withFeedHTML :: FeedSetter URLString
    -- the page that the feed is about
    """  #297 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #297 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #297 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #297 (line in Coconut source)
        if not _coconut_match_check_6:  #303 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #303 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #303 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1]  #303 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_56, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #303 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #303 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #303 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_57[0]  #303 (line in Coconut source)
                        if not _coconut_match_kwargs:  #303 (line in Coconut source)
                            _coconut_match_check_6 = True  #303 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #303 (line in Coconut source)
                        _coconut_match_check_6 = None  #303 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_56, AtomFeed, 'AtomFeed', 1, ())  #303 (line in Coconut source)
            if _coconut_match_check_6:  #303 (line in Coconut source)
                url = _coconut_match_set_name_url  #303 (line in Coconut source)
                f = _coconut_match_set_name_f  #303 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(  #303 (line in Coconut source)
                    feedLinks=_set_link(_link("alternate", url, Just("text/html")), f.feedLinks)))  #304 (line in Coconut source)

        if not _coconut_match_check_6:  #306 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #306 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #306 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[1]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_58, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #306 (line in Coconut source)
                    _coconut_match_temp_59 = _coconut_match_fields(_coconut_match_temp_58, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #306 (line in Coconut source)
                    if _coconut_match_temp_59 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_59[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_6 = True  #306 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_59 is None:  #306 (line in Coconut source)
                        _coconut_match_check_6 = None  #306 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_58, RSSFeed, 'RSSFeed', 1, ())  #306 (line in Coconut source)
            if _coconut_match_check_6:  #306 (line in Coconut source)
                url = _coconut_match_set_name_url  #306 (line in Coconut source)
                f = _coconut_match_set_name_f  #306 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(f, rssLink=url)  #306 (line in Coconut source)

        if not _coconut_match_check_6:  #307 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #307 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #307 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[1]  #307 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #307 (line in Coconut source)
                    _coconut_match_temp_61 = _coconut_match_fields(_coconut_match_temp_60, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #307 (line in Coconut source)
                    if _coconut_match_temp_61 is not None:  #307 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_61[0]  #307 (line in Coconut source)
                        if not _coconut_match_kwargs:  #307 (line in Coconut source)
                            _coconut_match_check_6 = True  #307 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_61 is None:  #307 (line in Coconut source)
                        _coconut_match_check_6 = None  #307 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_60, RSS1Feed, 'RSS1Feed', 1, ())  #307 (line in Coconut source)
            if _coconut_match_check_6:  #307 (line in Coconut source)
                url = _coconut_match_set_name_url  #307 (line in Coconut source)
                f = _coconut_match_set_name_f  #307 (line in Coconut source)

                return _coconut_tail_call_of(_channel1)(f, channelLink=url)  #307 (line in Coconut source)

        if not _coconut_match_check_6:  #308 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #308 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #308 (line in Coconut source)
                _coconut_match_temp_62 = _coconut_match_args[1]  #308 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_62, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #308 (line in Coconut source)
                    _coconut_match_temp_63 = _coconut_match_fields(_coconut_match_temp_62, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #308 (line in Coconut source)
                    if _coconut_match_temp_63 is not None:  #308 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_63[0]  #308 (line in Coconut source)
                        if not _coconut_match_kwargs:  #308 (line in Coconut source)
                            _coconut_match_check_6 = True  #308 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_63 is None:  #308 (line in Coconut source)
                        _coconut_match_check_6 = None  #308 (line in Coconut source)
                        _coconut_match_left_out_6 = (_coconut_match_temp_62, XMLFeed, 'XMLFeed', 1, ())  #308 (line in Coconut source)
            if _coconut_match_check_6:  #308 (line in Coconut source)
                url = _coconut_match_set_name_url  #308 (line in Coconut source)
                f = _coconut_match_set_name_f  #308 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_channel)("link", url, f)  #308 (line in Coconut source)



        if not _coconut_match_check_6:  #297 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedHTML', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #297 (line in Coconut source)




if TYPE_CHECKING:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    def withFeedDescription(description: str, feed: Feed) -> Feed:  #311 (line in Coconut source)
        """
    withFeedDescription :: FeedSetter Text
    """  #311 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_6() -> None:  #311 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #311 (line in Coconut source)
                pass  #311 (line in Coconut source)
            else:  #311 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #311 (line in Coconut source)
        _coconut_case_fields_31 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
        _coconut_case_fields_32 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
        _coconut_case_fields_33 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #320 (line in Coconut source)
        _coconut_case_fields_34 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #316 (line in Coconut source)
            _coconut_case_f_22 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #316 (line in Coconut source)
            return AtomFeed(  #316 (line in Coconut source)
                _coconut_case_f_22._replace(feedSubtitle=Just(TextString(description))))  #317 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #319 (line in Coconut source)
            _coconut_case_f_23 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #319 (line in Coconut source)
            return _channel(_coconut_case_f_23, rssDescription=description)  #319 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #320 (line in Coconut source)
            _coconut_case_f_24 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #320 (line in Coconut source)
            return _channel1(_coconut_case_f_24, channelDesc=description)  #320 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #321 (line in Coconut source)
            _coconut_case_f_25 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #321 (line in Coconut source)
            return _set_in_channel("description", description, _coconut_case_f_25)  #321 (line in Coconut source)


        raise _coconut.NotImplementedError  #311 (line in Coconut source)
else:  #311 (line in Coconut source)
    @_coconut_tco  #311 (line in Coconut source)
    @_coconut_match_params('2 description, feed', {"description": 'str', "feed": 'Feed', "return": 'Feed'})  #311 (line in Coconut source)
    def withFeedDescription(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #311 (line in Coconut source)
        """
    withFeedDescription :: FeedSetter Text
    """  #311 (line in Coconut source)

        _coconut_match_check_7 = False  # type: _coconut.bool  #311 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #311 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #311 (line in Coconut source)
        if not _coconut_match_check_7:  #316 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #316 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #316 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1]  #316 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_64, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #316 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_64, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #316 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #316 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_65[0]  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_7 = True  #316 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #316 (line in Coconut source)
                        _coconut_match_check_7 = None  #316 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_64, AtomFeed, 'AtomFeed', 1, ())  #316 (line in Coconut source)
            if _coconut_match_check_7:  #316 (line in Coconut source)
                description = _coconut_match_set_name_description  #316 (line in Coconut source)
                f = _coconut_match_set_name_f  #316 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(  #316 (line in Coconut source)
                    f._replace(feedSubtitle=Just(TextString(description))))  #317 (line in Coconut source)

        if not _coconut_match_check_7:  #319 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #319 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #319 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[1]  #319 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #319 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #319 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #319 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_67[0]  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_7 = True  #319 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #319 (line in Coconut source)
                        _coconut_match_check_7 = None  #319 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_66, RSSFeed, 'RSSFeed', 1, ())  #319 (line in Coconut source)
            if _coconut_match_check_7:  #319 (line in Coconut source)
                description = _coconut_match_set_name_description  #319 (line in Coconut source)
                f = _coconut_match_set_name_f  #319 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(f, rssDescription=description)  #319 (line in Coconut source)

        if not _coconut_match_check_7:  #320 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #320 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #320 (line in Coconut source)
                _coconut_match_temp_68 = _coconut_match_args[1]  #320 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_68, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #320 (line in Coconut source)
                    _coconut_match_temp_69 = _coconut_match_fields(_coconut_match_temp_68, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #320 (line in Coconut source)
                    if _coconut_match_temp_69 is not None:  #320 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_69[0]  #320 (line in Coconut source)
                        if not _coconut_match_kwargs:  #320 (line in Coconut source)
                            _coconut_match_check_7 = True  #320 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_69 is None:  #320 (line in Coconut source)
                        _coconut_match_check_7 = None  #320 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_68, RSS1Feed, 'RSS1Feed', 1, ())  #320 (line in Coconut source)
            if _coconut_match_check_7:  #320 (line in Coconut source)
                description = _coconut_match_set_name_description  #320 (line in Coconut source)
                f = _coconut_match_set_name_f  #320 (line in Coconut source)

                return _coconut_tail_call_of(_channel1)(f, channelDesc=description)  #320 (line in Coconut source)

        if not _coconut_match_check_7:  #321 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #321 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #321 (line in Coconut source)
                _coconut_match_temp_70 = _coconut_match_args[1]  #321 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_70, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #321 (line in Coconut source)
                    _coconut_match_temp_71 = _coconut_match_fields(_coconut_match_temp_70, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #321 (line in Coconut source)
                    if _coconut_match_temp_71 is not None:  #321 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_71[0]  #321 (line in Coconut source)
                        if not _coconut_match_kwargs:  #321 (line in Coconut source)
                            _coconut_match_check_7 = True  #321 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_71 is None:  #321 (line in Coconut source)
                        _coconut_match_check_7 = None  #321 (line in Coconut source)
                        _coconut_match_left_out_7 = (_coconut_match_temp_70, XMLFeed, 'XMLFeed', 1, ())  #321 (line in Coconut source)
            if _coconut_match_check_7:  #321 (line in Coconut source)
                description = _coconut_match_set_name_description  #321 (line in Coconut source)
                f = _coconut_match_set_name_f  #321 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_channel)("description", description, f)  #321 (line in Coconut source)



        if not _coconut_match_check_7:  #311 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedDescription', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_7 is None and _coconut_match_left_out_7)  #311 (line in Coconut source)




if TYPE_CHECKING:  #324 (line in Coconut source)
    @_coconut_tco  #324 (line in Coconut source)
    def withFeedPubDate(date: str, feed: Feed) -> Feed:  #324 (line in Coconut source)
        """
    withFeedPubDate :: FeedSetter Text
    -- see Text.Feed.Util for how to write it
    """  #324 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_7() -> None:  #324 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #324 (line in Coconut source)
                pass  #324 (line in Coconut source)
            else:  #324 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #324 (line in Coconut source)
        _coconut_case_fields_35 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        _coconut_case_fields_36 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
        _coconut_case_fields_37 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        _coconut_case_fields_38 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #333 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #330 (line in Coconut source)
            _coconut_case_f_26 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #330 (line in Coconut source)
            return AtomFeed(_coconut_case_f_26._replace(feedUpdated=date))  #330 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #331 (line in Coconut source)
            _coconut_case_f_27 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #331 (line in Coconut source)
            return _channel(_coconut_case_f_27, rssPubDate=Just(date))  #331 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #332 (line in Coconut source)
            _coconut_case_f_28 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #332 (line in Coconut source)
            return _channel_dc(_coconut_case_f_28, DC_Date(), date)  #332 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #333 (line in Coconut source)
            _coconut_case_f_29 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #333 (line in Coconut source)
            return _set_in_channel("pubDate", date, _coconut_case_f_29)  #333 (line in Coconut source)


        raise _coconut.NotImplementedError  #324 (line in Coconut source)
else:  #324 (line in Coconut source)
    @_coconut_tco  #324 (line in Coconut source)
    @_coconut_match_params('2 date, feed', {"date": 'str', "feed": 'Feed', "return": 'Feed'})  #324 (line in Coconut source)
    def withFeedPubDate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #324 (line in Coconut source)
        """
    withFeedPubDate :: FeedSetter Text
    -- see Text.Feed.Util for how to write it
    """  #324 (line in Coconut source)

        _coconut_match_check_8 = False  # type: _coconut.bool  #324 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #324 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #324 (line in Coconut source)
        if not _coconut_match_check_8:  #330 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #330 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #330 (line in Coconut source)
                _coconut_match_temp_72 = _coconut_match_args[1]  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_72, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #330 (line in Coconut source)
                    _coconut_match_temp_73 = _coconut_match_fields(_coconut_match_temp_72, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                    if _coconut_match_temp_73 is not None:  #330 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_73[0]  #330 (line in Coconut source)
                        if not _coconut_match_kwargs:  #330 (line in Coconut source)
                            _coconut_match_check_8 = True  #330 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_73 is None:  #330 (line in Coconut source)
                        _coconut_match_check_8 = None  #330 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_72, AtomFeed, 'AtomFeed', 1, ())  #330 (line in Coconut source)
            if _coconut_match_check_8:  #330 (line in Coconut source)
                date = _coconut_match_set_name_date  #330 (line in Coconut source)
                f = _coconut_match_set_name_f  #330 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(feedUpdated=date))  #330 (line in Coconut source)

        if not _coconut_match_check_8:  #331 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #331 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #331 (line in Coconut source)
                _coconut_match_temp_74 = _coconut_match_args[1]  #331 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_74, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #331 (line in Coconut source)
                    _coconut_match_temp_75 = _coconut_match_fields(_coconut_match_temp_74, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
                    if _coconut_match_temp_75 is not None:  #331 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_75[0]  #331 (line in Coconut source)
                        if not _coconut_match_kwargs:  #331 (line in Coconut source)
                            _coconut_match_check_8 = True  #331 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_75 is None:  #331 (line in Coconut source)
                        _coconut_match_check_8 = None  #331 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_74, RSSFeed, 'RSSFeed', 1, ())  #331 (line in Coconut source)
            if _coconut_match_check_8:  #331 (line in Coconut source)
                date = _coconut_match_set_name_date  #331 (line in Coconut source)
                f = _coconut_match_set_name_f  #331 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(f, rssPubDate=Just(date))  #331 (line in Coconut source)

        if not _coconut_match_check_8:  #332 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #332 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #332 (line in Coconut source)
                _coconut_match_temp_76 = _coconut_match_args[1]  #332 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_76, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #332 (line in Coconut source)
                    _coconut_match_temp_77 = _coconut_match_fields(_coconut_match_temp_76, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                    if _coconut_match_temp_77 is not None:  #332 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_77[0]  #332 (line in Coconut source)
                        if not _coconut_match_kwargs:  #332 (line in Coconut source)
                            _coconut_match_check_8 = True  #332 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_77 is None:  #332 (line in Coconut source)
                        _coconut_match_check_8 = None  #332 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_76, RSS1Feed, 'RSS1Feed', 1, ())  #332 (line in Coconut source)
            if _coconut_match_check_8:  #332 (line in Coconut source)
                date = _coconut_match_set_name_date  #332 (line in Coconut source)
                f = _coconut_match_set_name_f  #332 (line in Coconut source)

                return _coconut_tail_call_of(_channel_dc)(f, DC_Date(), date)  #332 (line in Coconut source)

        if not _coconut_match_check_8:  #333 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #333 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #333 (line in Coconut source)
                _coconut_match_temp_78 = _coconut_match_args[1]  #333 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_78, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #333 (line in Coconut source)
                    _coconut_match_temp_79 = _coconut_match_fields(_coconut_match_temp_78, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #333 (line in Coconut source)
                    if _coconut_match_temp_79 is not None:  #333 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_79[0]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_8 = True  #333 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_79 is None:  #333 (line in Coconut source)
                        _coconut_match_check_8 = None  #333 (line in Coconut source)
                        _coconut_match_left_out_8 = (_coconut_match_temp_78, XMLFeed, 'XMLFeed', 1, ())  #333 (line in Coconut source)
            if _coconut_match_check_8:  #333 (line in Coconut source)
                date = _coconut_match_set_name_date  #333 (line in Coconut source)
                f = _coconut_match_set_name_f  #333 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_channel)("pubDate", date, f)  #333 (line in Coconut source)



        if not _coconut_match_check_8:  #324 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedPubDate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_8 is None and _coconut_match_left_out_8)  #324 (line in Coconut source)




if TYPE_CHECKING:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    def withFeedLastUpdate(date: str, feed: Feed) -> Feed:  #336 (line in Coconut source)
        """
    withFeedLastUpdate :: FeedSetter DateString
    """  #336 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_8() -> None:  #336 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #336 (line in Coconut source)
                pass  #336 (line in Coconut source)
            else:  #336 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #336 (line in Coconut source)
        _coconut_case_fields_39 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        _coconut_case_fields_40 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
        _coconut_case_fields_41 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        _coconut_case_fields_42 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #341 (line in Coconut source)
            _coconut_case_f_30 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #341 (line in Coconut source)
            return AtomFeed(_coconut_case_f_30._replace(feedUpdated=date))  #341 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #342 (line in Coconut source)
            _coconut_case_f_31 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #342 (line in Coconut source)
            return _channel(_coconut_case_f_31, rssLastUpdate=Just(date))  #342 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #343 (line in Coconut source)
            _coconut_case_f_32 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #343 (line in Coconut source)
            return _channel_dc(_coconut_case_f_32, DC_Date(), date)  #343 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #344 (line in Coconut source)
            _coconut_case_f_33 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #344 (line in Coconut source)
            return _set_in_channel("lastBuildDate", date, _coconut_case_f_33)  #344 (line in Coconut source)


        raise _coconut.NotImplementedError  #336 (line in Coconut source)
else:  #336 (line in Coconut source)
    @_coconut_tco  #336 (line in Coconut source)
    @_coconut_match_params('2 date, feed', {"date": 'str', "feed": 'Feed', "return": 'Feed'})  #336 (line in Coconut source)
    def withFeedLastUpdate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #336 (line in Coconut source)
        """
    withFeedLastUpdate :: FeedSetter DateString
    """  #336 (line in Coconut source)

        _coconut_match_check_9 = False  # type: _coconut.bool  #336 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #336 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #336 (line in Coconut source)
        if not _coconut_match_check_9:  #341 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #341 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #341 (line in Coconut source)
                _coconut_match_temp_80 = _coconut_match_args[1]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_80, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #341 (line in Coconut source)
                    _coconut_match_temp_81 = _coconut_match_fields(_coconut_match_temp_80, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if _coconut_match_temp_81 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_81[0]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_9 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_81 is None:  #341 (line in Coconut source)
                        _coconut_match_check_9 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_80, AtomFeed, 'AtomFeed', 1, ())  #341 (line in Coconut source)
            if _coconut_match_check_9:  #341 (line in Coconut source)
                date = _coconut_match_set_name_date  #341 (line in Coconut source)
                f = _coconut_match_set_name_f  #341 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(feedUpdated=date))  #341 (line in Coconut source)

        if not _coconut_match_check_9:  #342 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #342 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #342 (line in Coconut source)
                _coconut_match_temp_82 = _coconut_match_args[1]  #342 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_82, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #342 (line in Coconut source)
                    _coconut_match_temp_83 = _coconut_match_fields(_coconut_match_temp_82, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #342 (line in Coconut source)
                    if _coconut_match_temp_83 is not None:  #342 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_83[0]  #342 (line in Coconut source)
                        if not _coconut_match_kwargs:  #342 (line in Coconut source)
                            _coconut_match_check_9 = True  #342 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_83 is None:  #342 (line in Coconut source)
                        _coconut_match_check_9 = None  #342 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_82, RSSFeed, 'RSSFeed', 1, ())  #342 (line in Coconut source)
            if _coconut_match_check_9:  #342 (line in Coconut source)
                date = _coconut_match_set_name_date  #342 (line in Coconut source)
                f = _coconut_match_set_name_f  #342 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(f, rssLastUpdate=Just(date))  #342 (line in Coconut source)

        if not _coconut_match_check_9:  #343 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #343 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #343 (line in Coconut source)
                _coconut_match_temp_84 = _coconut_match_args[1]  #343 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_84, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #343 (line in Coconut source)
                    _coconut_match_temp_85 = _coconut_match_fields(_coconut_match_temp_84, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #343 (line in Coconut source)
                    if _coconut_match_temp_85 is not None:  #343 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_85[0]  #343 (line in Coconut source)
                        if not _coconut_match_kwargs:  #343 (line in Coconut source)
                            _coconut_match_check_9 = True  #343 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_85 is None:  #343 (line in Coconut source)
                        _coconut_match_check_9 = None  #343 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_84, RSS1Feed, 'RSS1Feed', 1, ())  #343 (line in Coconut source)
            if _coconut_match_check_9:  #343 (line in Coconut source)
                date = _coconut_match_set_name_date  #343 (line in Coconut source)
                f = _coconut_match_set_name_f  #343 (line in Coconut source)

                return _coconut_tail_call_of(_channel_dc)(f, DC_Date(), date)  #343 (line in Coconut source)

        if not _coconut_match_check_9:  #344 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #344 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #344 (line in Coconut source)
                _coconut_match_temp_86 = _coconut_match_args[1]  #344 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_86, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #344 (line in Coconut source)
                    _coconut_match_temp_87 = _coconut_match_fields(_coconut_match_temp_86, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #344 (line in Coconut source)
                    if _coconut_match_temp_87 is not None:  #344 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_87[0]  #344 (line in Coconut source)
                        if not _coconut_match_kwargs:  #344 (line in Coconut source)
                            _coconut_match_check_9 = True  #344 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_87 is None:  #344 (line in Coconut source)
                        _coconut_match_check_9 = None  #344 (line in Coconut source)
                        _coconut_match_left_out_9 = (_coconut_match_temp_86, XMLFeed, 'XMLFeed', 1, ())  #344 (line in Coconut source)
            if _coconut_match_check_9:  #344 (line in Coconut source)
                date = _coconut_match_set_name_date  #344 (line in Coconut source)
                f = _coconut_match_set_name_f  #344 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_channel)("lastBuildDate", date, f)  #344 (line in Coconut source)



        if not _coconut_match_check_9:  #336 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedLastUpdate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_9 is None and _coconut_match_left_out_9)  #336 (line in Coconut source)




@_coconut_tco  #347 (line in Coconut source)
def withFeedDate(date: str, feed: Feed) -> Feed:  #347 (line in Coconut source)
    """
    withFeedDate :: FeedSetter DateString
    -- as both of its dates
    """  #351 (line in Coconut source)
    return _coconut_tail_call_of(withFeedPubDate)(date, withFeedLastUpdate(date, feed))  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFeedDate)  #347 (line in Coconut source)


if TYPE_CHECKING:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    def withFeedLogoLink(image: str, link: str, feed: Feed) -> Feed:  #355 (line in Coconut source)
        """
    withFeedLogoLink :: URLString -> FeedSetter URLString
    -- an image, and what it links to, which Atom has no place for (Haskell's
    --  makes that the address of the feed)
    """  #355 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_9() -> None:  #355 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #355 (line in Coconut source)
                pass  #355 (line in Coconut source)
            else:  #355 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #355 (line in Coconut source)
        _coconut_case_fields_43 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
        _coconut_case_fields_44 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
        _coconut_case_fields_45 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #366 (line in Coconut source)
        _coconut_case_fields_46 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #362 (line in Coconut source)
            _coconut_case_f_34 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #362 (line in Coconut source)
            return AtomFeed(_coconut_case_f_34._replace(feedLogo=Just(image)))  #362 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #363 (line in Coconut source)
            _coconut_case_f_35 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #363 (line in Coconut source)
            return _channel(  #363 (line in Coconut source)
                _coconut_case_f_35, rssImage=Just(_RSS.nullImage(image, _coconut_case_f_35.rssChannel.rssTitle, link)))  #364 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #366 (line in Coconut source)
            _coconut_case_f_36 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #366 (line in Coconut source)
            return _channel1(  #366 (line in Coconut source)
                _coconut_case_f_36._replace(  #367 (line in Coconut source)
                    feedImage=Just(_RSS1.nullImage(image, _coconut_case_f_36.feedChannel.channelTitle, link))),  #368 (line in Coconut source)
                channelImageURI=Just(image))  #370 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #372 (line in Coconut source)
            _coconut_case_f_37 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #372 (line in Coconut source)
            return _in_channel(  #372 (line in Coconut source)
                lambda channel: _set_child(node(Name("image"), (), [  #373 (line in Coconut source)
                    leaf(Name("url"), image),  #374 (line in Coconut source)
                    leaf(Name("title"), maybe("", strContent, findChild("title", channel))),  #375 (line in Coconut source)
                    leaf(Name("link"), link)]),  #376 (line in Coconut source)
                channel), _coconut_case_f_37)  #377 (line in Coconut source)


        raise _coconut.NotImplementedError  #355 (line in Coconut source)
else:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    @_coconut_match_params('3 image, link, feed', {"image": 'str', "link": 'str', "feed": 'Feed', "return": 'Feed'})  #355 (line in Coconut source)
    def withFeedLogoLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)
        """
    withFeedLogoLink :: URLString -> FeedSetter URLString
    -- an image, and what it links to, which Atom has no place for (Haskell's
    --  makes that the address of the feed)
    """  #355 (line in Coconut source)

        _coconut_match_check_10 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        if not _coconut_match_check_10:  #362 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("image" not in _coconut_match_kwargs):  #362 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_args[0]  #362 (line in Coconut source)
                _coconut_match_temp_88 = _coconut_match_args[2]  #362 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_88, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #362 (line in Coconut source)
                    _coconut_match_temp_89 = _coconut_match_fields(_coconut_match_temp_88, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
                    if _coconut_match_temp_89 is not None:  #362 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_89[0]  #362 (line in Coconut source)
                        if not _coconut_match_kwargs:  #362 (line in Coconut source)
                            _coconut_match_check_10 = True  #362 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_89 is None:  #362 (line in Coconut source)
                        _coconut_match_check_10 = None  #362 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_88, AtomFeed, 'AtomFeed', 1, ())  #362 (line in Coconut source)
            if _coconut_match_check_10:  #362 (line in Coconut source)
                image = _coconut_match_set_name_image  #362 (line in Coconut source)
                f = _coconut_match_set_name_f  #362 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(feedLogo=Just(image)))  #362 (line in Coconut source)

        if not _coconut_match_check_10:  #363 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("image" not in _coconut_match_kwargs) and ("link" not in _coconut_match_kwargs):  #363 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_args[0]  #363 (line in Coconut source)
                _coconut_match_set_name_link = _coconut_match_args[1]  #363 (line in Coconut source)
                _coconut_match_temp_90 = _coconut_match_args[2]  #363 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_90, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #363 (line in Coconut source)
                    _coconut_match_temp_91 = _coconut_match_fields(_coconut_match_temp_90, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #363 (line in Coconut source)
                    if _coconut_match_temp_91 is not None:  #363 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_91[0]  #363 (line in Coconut source)
                        if not _coconut_match_kwargs:  #363 (line in Coconut source)
                            _coconut_match_check_10 = True  #363 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_91 is None:  #363 (line in Coconut source)
                        _coconut_match_check_10 = None  #363 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_90, RSSFeed, 'RSSFeed', 1, ())  #363 (line in Coconut source)
            if _coconut_match_check_10:  #363 (line in Coconut source)
                image = _coconut_match_set_name_image  #363 (line in Coconut source)
                link = _coconut_match_set_name_link  #363 (line in Coconut source)
                f = _coconut_match_set_name_f  #363 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(  #363 (line in Coconut source)
                    f, rssImage=Just(_RSS.nullImage(image, f.rssChannel.rssTitle, link)))  #364 (line in Coconut source)

        if not _coconut_match_check_10:  #366 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("image" not in _coconut_match_kwargs) and ("link" not in _coconut_match_kwargs):  #366 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_args[0]  #366 (line in Coconut source)
                _coconut_match_set_name_link = _coconut_match_args[1]  #366 (line in Coconut source)
                _coconut_match_temp_92 = _coconut_match_args[2]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_92, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #366 (line in Coconut source)
                    _coconut_match_temp_93 = _coconut_match_fields(_coconut_match_temp_92, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #366 (line in Coconut source)
                    if _coconut_match_temp_93 is not None:  #366 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_93[0]  #366 (line in Coconut source)
                        if not _coconut_match_kwargs:  #366 (line in Coconut source)
                            _coconut_match_check_10 = True  #366 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_93 is None:  #366 (line in Coconut source)
                        _coconut_match_check_10 = None  #366 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_92, RSS1Feed, 'RSS1Feed', 1, ())  #366 (line in Coconut source)
            if _coconut_match_check_10:  #366 (line in Coconut source)
                image = _coconut_match_set_name_image  #366 (line in Coconut source)
                link = _coconut_match_set_name_link  #366 (line in Coconut source)
                f = _coconut_match_set_name_f  #366 (line in Coconut source)

                return _coconut_tail_call_of(_channel1)(  #366 (line in Coconut source)
                    f._replace(  #367 (line in Coconut source)
                        feedImage=Just(_RSS1.nullImage(image, f.feedChannel.channelTitle, link))),  #368 (line in Coconut source)
                    channelImageURI=Just(image))  #370 (line in Coconut source)

        if not _coconut_match_check_10:  #372 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("image" not in _coconut_match_kwargs) and ("link" not in _coconut_match_kwargs):  #372 (line in Coconut source)
                _coconut_match_set_name_image = _coconut_match_args[0]  #372 (line in Coconut source)
                _coconut_match_set_name_link = _coconut_match_args[1]  #372 (line in Coconut source)
                _coconut_match_temp_94 = _coconut_match_args[2]  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_94, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #372 (line in Coconut source)
                    _coconut_match_temp_95 = _coconut_match_fields(_coconut_match_temp_94, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #372 (line in Coconut source)
                    if _coconut_match_temp_95 is not None:  #372 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_95[0]  #372 (line in Coconut source)
                        if not _coconut_match_kwargs:  #372 (line in Coconut source)
                            _coconut_match_check_10 = True  #372 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_95 is None:  #372 (line in Coconut source)
                        _coconut_match_check_10 = None  #372 (line in Coconut source)
                        _coconut_match_left_out_10 = (_coconut_match_temp_94, XMLFeed, 'XMLFeed', 1, ())  #372 (line in Coconut source)
            if _coconut_match_check_10:  #372 (line in Coconut source)
                image = _coconut_match_set_name_image  #372 (line in Coconut source)
                link = _coconut_match_set_name_link  #372 (line in Coconut source)
                f = _coconut_match_set_name_f  #372 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(  #372 (line in Coconut source)
                    lambda channel: _set_child(node(Name("image"), (), [  #373 (line in Coconut source)
                        leaf(Name("url"), image),  #374 (line in Coconut source)
                        leaf(Name("title"), maybe("", strContent, findChild("title", channel))),  #375 (line in Coconut source)
                        leaf(Name("link"), link)]),  #376 (line in Coconut source)
                    channel),  #377 (line in Coconut source)
                    f)  #378 (line in Coconut source)



        if not _coconut_match_check_10:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedLogoLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_10 is None and _coconut_match_left_out_10)  #355 (line in Coconut source)




_LANG = Name("lang", Just("http://www.w3.org/XML/1998/namespace"), Just("xml"))  #382 (line in Coconut source)


if TYPE_CHECKING:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    def withFeedLanguage(language: str, feed: Feed) -> Feed:  #385 (line in Coconut source)
        """
    withFeedLanguage :: FeedSetter Text
    """  #385 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_10() -> None:  #385 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #385 (line in Coconut source)
                pass  #385 (line in Coconut source)
            else:  #385 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #385 (line in Coconut source)
        _coconut_case_fields_47 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #390 (line in Coconut source)
        _coconut_case_fields_48 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #394 (line in Coconut source)
        _coconut_case_fields_49 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
        _coconut_case_fields_50 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #396 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #390 (line in Coconut source)
            _coconut_case_f_38 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #390 (line in Coconut source)
            return AtomFeed(_coconut_case_f_38._replace(feedAttrs=[  #390 (line in Coconut source)
                (_LANG, mkAttr("lang", language)[1]),  #391 (line in Coconut source)
                *((name, value) for name, value in _coconut_case_f_38.feedAttrs if name.nameLocalName != "lang")]))  #392 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #394 (line in Coconut source)
            _coconut_case_f_39 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #394 (line in Coconut source)
            return _channel(_coconut_case_f_39, rssLanguage=Just(language))  #394 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #395 (line in Coconut source)
            _coconut_case_f_40 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #395 (line in Coconut source)
            return _channel_dc(_coconut_case_f_40, DC_Language(), language)  #395 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #396 (line in Coconut source)
            _coconut_case_f_41 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #396 (line in Coconut source)
            return _set_in_channel("language", language, _coconut_case_f_41)  #396 (line in Coconut source)


        raise _coconut.NotImplementedError  #385 (line in Coconut source)
else:  #385 (line in Coconut source)
    @_coconut_tco  #385 (line in Coconut source)
    @_coconut_match_params('2 language, feed', {"language": 'str', "feed": 'Feed', "return": 'Feed'})  #385 (line in Coconut source)
    def withFeedLanguage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #385 (line in Coconut source)
        """
    withFeedLanguage :: FeedSetter Text
    """  #385 (line in Coconut source)

        _coconut_match_check_11 = False  # type: _coconut.bool  #385 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #385 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #385 (line in Coconut source)
        if not _coconut_match_check_11:  #390 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("language" not in _coconut_match_kwargs):  #390 (line in Coconut source)
                _coconut_match_set_name_language = _coconut_match_args[0]  #390 (line in Coconut source)
                _coconut_match_temp_96 = _coconut_match_args[1]  #390 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_96, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #390 (line in Coconut source)
                    _coconut_match_temp_97 = _coconut_match_fields(_coconut_match_temp_96, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #390 (line in Coconut source)
                    if _coconut_match_temp_97 is not None:  #390 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_97[0]  #390 (line in Coconut source)
                        if not _coconut_match_kwargs:  #390 (line in Coconut source)
                            _coconut_match_check_11 = True  #390 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_97 is None:  #390 (line in Coconut source)
                        _coconut_match_check_11 = None  #390 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_96, AtomFeed, 'AtomFeed', 1, ())  #390 (line in Coconut source)
            if _coconut_match_check_11:  #390 (line in Coconut source)
                language = _coconut_match_set_name_language  #390 (line in Coconut source)
                f = _coconut_match_set_name_f  #390 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(feedAttrs=[  #390 (line in Coconut source)
                    (_LANG, mkAttr("lang", language)[1]),  #391 (line in Coconut source)
                    *((name, value) for name, value in f.feedAttrs if name.nameLocalName != "lang")]))  #392 (line in Coconut source)

        if not _coconut_match_check_11:  #394 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("language" not in _coconut_match_kwargs):  #394 (line in Coconut source)
                _coconut_match_set_name_language = _coconut_match_args[0]  #394 (line in Coconut source)
                _coconut_match_temp_98 = _coconut_match_args[1]  #394 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_98, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #394 (line in Coconut source)
                    _coconut_match_temp_99 = _coconut_match_fields(_coconut_match_temp_98, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #394 (line in Coconut source)
                    if _coconut_match_temp_99 is not None:  #394 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_99[0]  #394 (line in Coconut source)
                        if not _coconut_match_kwargs:  #394 (line in Coconut source)
                            _coconut_match_check_11 = True  #394 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_99 is None:  #394 (line in Coconut source)
                        _coconut_match_check_11 = None  #394 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_98, RSSFeed, 'RSSFeed', 1, ())  #394 (line in Coconut source)
            if _coconut_match_check_11:  #394 (line in Coconut source)
                language = _coconut_match_set_name_language  #394 (line in Coconut source)
                f = _coconut_match_set_name_f  #394 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(f, rssLanguage=Just(language))  #394 (line in Coconut source)

        if not _coconut_match_check_11:  #395 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("language" not in _coconut_match_kwargs):  #395 (line in Coconut source)
                _coconut_match_set_name_language = _coconut_match_args[0]  #395 (line in Coconut source)
                _coconut_match_temp_100 = _coconut_match_args[1]  #395 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_100, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #395 (line in Coconut source)
                    _coconut_match_temp_101 = _coconut_match_fields(_coconut_match_temp_100, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #395 (line in Coconut source)
                    if _coconut_match_temp_101 is not None:  #395 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_101[0]  #395 (line in Coconut source)
                        if not _coconut_match_kwargs:  #395 (line in Coconut source)
                            _coconut_match_check_11 = True  #395 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_101 is None:  #395 (line in Coconut source)
                        _coconut_match_check_11 = None  #395 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_100, RSS1Feed, 'RSS1Feed', 1, ())  #395 (line in Coconut source)
            if _coconut_match_check_11:  #395 (line in Coconut source)
                language = _coconut_match_set_name_language  #395 (line in Coconut source)
                f = _coconut_match_set_name_f  #395 (line in Coconut source)

                return _coconut_tail_call_of(_channel_dc)(f, DC_Language(), language)  #395 (line in Coconut source)

        if not _coconut_match_check_11:  #396 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("language" not in _coconut_match_kwargs):  #396 (line in Coconut source)
                _coconut_match_set_name_language = _coconut_match_args[0]  #396 (line in Coconut source)
                _coconut_match_temp_102 = _coconut_match_args[1]  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_102, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #396 (line in Coconut source)
                    _coconut_match_temp_103 = _coconut_match_fields(_coconut_match_temp_102, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #396 (line in Coconut source)
                    if _coconut_match_temp_103 is not None:  #396 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_103[0]  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_11 = True  #396 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_103 is None:  #396 (line in Coconut source)
                        _coconut_match_check_11 = None  #396 (line in Coconut source)
                        _coconut_match_left_out_11 = (_coconut_match_temp_102, XMLFeed, 'XMLFeed', 1, ())  #396 (line in Coconut source)
            if _coconut_match_check_11:  #396 (line in Coconut source)
                language = _coconut_match_set_name_language  #396 (line in Coconut source)
                f = _coconut_match_set_name_f  #396 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_channel)("language", language, f)  #396 (line in Coconut source)



        if not _coconut_match_check_11:  #385 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedLanguage', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_11 is None and _coconut_match_left_out_11)  #385 (line in Coconut source)




@_coconut_tco  #399 (line in Coconut source)
def _atom_category(category: (_coconut.typing.Tuple[str, Maybe[str]])) -> _Atom.Category:  #399 (line in Coconut source)
    return _coconut_tail_call_of(_Atom.newCategory(category[0])._replace)(catScheme=category[1])  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_atom_category)  #399 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def _rss_category(category: (_coconut.typing.Tuple[str, Maybe[str]])) -> _RSS.RSSCategory:  #403 (line in Coconut source)
    return _coconut_tail_call_of(_RSS.RSSCategory)(  #403 (line in Coconut source)
        category[1], (), category[0])  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_rss_category)  #403 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _dc_subject(category: (_coconut.typing.Tuple[str, Maybe[str]])) -> DCItem:  #408 (line in Coconut source)
    return _coconut_tail_call_of(DCItem)(  #408 (line in Coconut source)
        DC_Subject(), category[0])  #409 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dc_subject)  #408 (line in Coconut source)


if TYPE_CHECKING:  #413 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    def withFeedCategories(categories: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])], feed: Feed) -> Feed:  #413 (line in Coconut source)
        """
    withFeedCategories :: FeedSetter [(Text, Maybe Text)]
    -- added to the ones it has; each can come with what it's a category of
    """  #413 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_11() -> None:  #413 (line in Coconut source)
            if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #413 (line in Coconut source)
                pass  #413 (line in Coconut source)
            else:  #413 (line in Coconut source)
                _coconut.match_must_be_total(feed)  #413 (line in Coconut source)
        _coconut_case_fields_51 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #419 (line in Coconut source)
        _coconut_case_fields_52 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
        _coconut_case_fields_53 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        _coconut_case_fields_54 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed):  #419 (line in Coconut source)
            _coconut_case_f_42 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #419 (line in Coconut source)
            return AtomFeed(_coconut_case_f_42._replace(  #419 (line in Coconut source)
                feedCategories=[*map(_atom_category, categories), *_coconut_case_f_42.feedCategories]))  #420 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed):  #422 (line in Coconut source)
            _coconut_case_f_43 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #422 (line in Coconut source)
            return _channel(  #422 (line in Coconut source)
                _coconut_case_f_43,  #423 (line in Coconut source)
                rssCategories=[*map(_rss_category, categories), *_coconut_case_f_43.rssChannel.rssCategories])  #424 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed):  #426 (line in Coconut source)
            _coconut_case_f_44 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #426 (line in Coconut source)
            return _channel1(  #426 (line in Coconut source)
                _coconut_case_f_44, channelDC=[*map(_dc_subject, categories), *_coconut_case_f_44.feedChannel.channelDC])  #427 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed):  #429 (line in Coconut source)
            _coconut_case_f_45 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #429 (line in Coconut source)
            return _in_channel(  #429 (line in Coconut source)
                _coconut_partial(_add_children, [*map(_xml_category, categories),]), _coconut_case_f_45)  #430 (line in Coconut source)


        raise _coconut.NotImplementedError  #413 (line in Coconut source)
else:  #413 (line in Coconut source)
    @_coconut_tco  #413 (line in Coconut source)
    @_coconut_match_params('2 categories, feed', {"categories": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])]', "feed": 'Feed', "return": 'Feed'})  #413 (line in Coconut source)
    def withFeedCategories(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #413 (line in Coconut source)
        """
    withFeedCategories :: FeedSetter [(Text, Maybe Text)]
    -- added to the ones it has; each can come with what it's a category of
    """  #413 (line in Coconut source)

        _coconut_match_check_12 = False  # type: _coconut.bool  #413 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #413 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #413 (line in Coconut source)
        if not _coconut_match_check_12:  #419 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("categories" not in _coconut_match_kwargs):  #419 (line in Coconut source)
                _coconut_match_set_name_categories = _coconut_match_args[0]  #419 (line in Coconut source)
                _coconut_match_temp_104 = _coconut_match_args[1]  #419 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_104, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed)):  #419 (line in Coconut source)
                    _coconut_match_temp_105 = _coconut_match_fields(_coconut_match_temp_104, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #419 (line in Coconut source)
                    if _coconut_match_temp_105 is not None:  #419 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_105[0]  #419 (line in Coconut source)
                        if not _coconut_match_kwargs:  #419 (line in Coconut source)
                            _coconut_match_check_12 = True  #419 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_105 is None:  #419 (line in Coconut source)
                        _coconut_match_check_12 = None  #419 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_104, AtomFeed, 'AtomFeed', 1, ())  #419 (line in Coconut source)
            if _coconut_match_check_12:  #419 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #419 (line in Coconut source)
                f = _coconut_match_set_name_f  #419 (line in Coconut source)

                return _coconut_tail_call_of(AtomFeed)(f._replace(  #419 (line in Coconut source)
                    feedCategories=[*map(_atom_category, categories), *f.feedCategories]))  #420 (line in Coconut source)

        if not _coconut_match_check_12:  #422 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("categories" not in _coconut_match_kwargs):  #422 (line in Coconut source)
                _coconut_match_set_name_categories = _coconut_match_args[0]  #422 (line in Coconut source)
                _coconut_match_temp_106 = _coconut_match_args[1]  #422 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_106, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed)):  #422 (line in Coconut source)
                    _coconut_match_temp_107 = _coconut_match_fields(_coconut_match_temp_106, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #422 (line in Coconut source)
                    if _coconut_match_temp_107 is not None:  #422 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_107[0]  #422 (line in Coconut source)
                        if not _coconut_match_kwargs:  #422 (line in Coconut source)
                            _coconut_match_check_12 = True  #422 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_107 is None:  #422 (line in Coconut source)
                        _coconut_match_check_12 = None  #422 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_106, RSSFeed, 'RSSFeed', 1, ())  #422 (line in Coconut source)
            if _coconut_match_check_12:  #422 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #422 (line in Coconut source)
                f = _coconut_match_set_name_f  #422 (line in Coconut source)

                return _coconut_tail_call_of(_channel)(  #422 (line in Coconut source)
                    f,  #423 (line in Coconut source)
                    rssCategories=[*map(_rss_category, categories), *f.rssChannel.rssCategories])  #424 (line in Coconut source)

        if not _coconut_match_check_12:  #426 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("categories" not in _coconut_match_kwargs):  #426 (line in Coconut source)
                _coconut_match_set_name_categories = _coconut_match_args[0]  #426 (line in Coconut source)
                _coconut_match_temp_108 = _coconut_match_args[1]  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_108, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed)):  #426 (line in Coconut source)
                    _coconut_match_temp_109 = _coconut_match_fields(_coconut_match_temp_108, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    if _coconut_match_temp_109 is not None:  #426 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_109[0]  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_12 = True  #426 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_109 is None:  #426 (line in Coconut source)
                        _coconut_match_check_12 = None  #426 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_108, RSS1Feed, 'RSS1Feed', 1, ())  #426 (line in Coconut source)
            if _coconut_match_check_12:  #426 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #426 (line in Coconut source)
                f = _coconut_match_set_name_f  #426 (line in Coconut source)

                return _coconut_tail_call_of(_channel1)(  #426 (line in Coconut source)
                    f, channelDC=[*map(_dc_subject, categories), *f.feedChannel.channelDC])  #427 (line in Coconut source)

        if not _coconut_match_check_12:  #429 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("categories" not in _coconut_match_kwargs):  #429 (line in Coconut source)
                _coconut_match_set_name_categories = _coconut_match_args[0]  #429 (line in Coconut source)
                _coconut_match_temp_110 = _coconut_match_args[1]  #429 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_110, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed)):  #429 (line in Coconut source)
                    _coconut_match_temp_111 = _coconut_match_fields(_coconut_match_temp_110, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #429 (line in Coconut source)
                    if _coconut_match_temp_111 is not None:  #429 (line in Coconut source)
                        _coconut_match_set_name_f = _coconut_match_temp_111[0]  #429 (line in Coconut source)
                        if not _coconut_match_kwargs:  #429 (line in Coconut source)
                            _coconut_match_check_12 = True  #429 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_111 is None:  #429 (line in Coconut source)
                        _coconut_match_check_12 = None  #429 (line in Coconut source)
                        _coconut_match_left_out_12 = (_coconut_match_temp_110, XMLFeed, 'XMLFeed', 1, ())  #429 (line in Coconut source)
            if _coconut_match_check_12:  #429 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #429 (line in Coconut source)
                f = _coconut_match_set_name_f  #429 (line in Coconut source)

                return _coconut_tail_call_of(_in_channel)(_coconut_partial(  #429 (line in Coconut source)
                    _add_children, [*map(_xml_category, categories),]), f)  #430 (line in Coconut source)



        if not _coconut_match_check_12:  #413 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedCategories', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_12 is None and _coconut_match_left_out_12)  #413 (line in Coconut source)




if TYPE_CHECKING:  #434 (line in Coconut source)
    @_coconut_tco  #434 (line in Coconut source)
    def withFeedGenerator(generator: (_coconut.typing.Tuple[str, Maybe[str]]), feed: Feed) -> Feed:  #434 (line in Coconut source)
        """
    withFeedGenerator :: FeedSetter (Text, Maybe URLString)
    """  #434 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_12() -> None:  #434 (line in Coconut source)
            if _coconut.isinstance(generator, _coconut.tuple) and _coconut.len(generator) == 2:  #434 (line in Coconut source)
                if _coconut.isinstance(feed, _coconut.unhandled_data_type(AtomFeed, 1)[0] or AtomFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSSFeed, 1)[0] or RSSFeed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(RSS1Feed, 1)[0] or RSS1Feed) or _coconut.isinstance(feed, _coconut.unhandled_data_type(XMLFeed, 1)[0] or XMLFeed):  #434 (line in Coconut source)
                    pass  #434 (line in Coconut source)
                else:  #434 (line in Coconut source)
                    _coconut.match_must_be_total(feed)  #434 (line in Coconut source)
            else:  #434 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(generator, generator if not _coconut.isinstance(generator, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #434 (line in Coconut source)
        _coconut_case_fields_55 = _coconut_match_fields(None, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
        _coconut_case_fields_56 = _coconut_match_fields(None, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #442 (line in Coconut source)
        _coconut_case_fields_57 = _coconut_match_fields(None, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #443 (line in Coconut source)
        _coconut_case_fields_58 = _coconut_match_fields(None, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #444 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((generator,)))  #439 (line in Coconut source)
        _coconut_case_item_4 = generator  #439 (line in Coconut source)
        if _coconut.isinstance(feed, AtomFeed) and _coconut.bool():  #439 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _coconut.abc.Sequence)  #439 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_4) == 2  #439 (line in Coconut source)
            _coconut_case_name_0 = _coconut_case_item_4[0]  # pyright: ignore[reportGeneralTypeIssues]  #439 (line in Coconut source)
            uri = _coconut_case_item_4[1]  # pyright: ignore[reportGeneralTypeIssues]  #439 (line in Coconut source)
            _coconut_case_f_46 = _coconut.data_fields_tuple(_coconut.fields_of(AtomFeed)(feed))[0]  #439 (line in Coconut source)
            return AtomFeed(  #439 (line in Coconut source)
                _coconut_case_f_46._replace(feedGenerator=Just(_Atom.Generator(genURI=uri, genText=_coconut_case_name_0))))  #440 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((generator,)))  #442 (line in Coconut source)
        _coconut_case_item_5 = generator  #442 (line in Coconut source)
        if _coconut.isinstance(feed, RSSFeed) and _coconut.bool():  #442 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #442 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 2  #442 (line in Coconut source)
            _coconut_case_name_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #442 (line in Coconut source)
            _coconut_case_f_47 = _coconut.data_fields_tuple(_coconut.fields_of(RSSFeed)(feed))[0]  #442 (line in Coconut source)
            return _channel(_coconut_case_f_47, rssGenerator=Just(_coconut_case_name_1))  #442 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((generator,)))  #443 (line in Coconut source)
        _coconut_case_item_6 = generator  #443 (line in Coconut source)
        if _coconut.isinstance(feed, RSS1Feed) and _coconut.bool():  #443 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _coconut.abc.Sequence)  #443 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_6) == 2  #443 (line in Coconut source)
            _coconut_case_name_2 = _coconut_case_item_6[0]  # pyright: ignore[reportGeneralTypeIssues]  #443 (line in Coconut source)
            _coconut_case_f_48 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Feed)(feed))[0]  #443 (line in Coconut source)
            return _channel_dc(_coconut_case_f_48, DC_Source(), _coconut_case_name_2)  #443 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((generator,)))  #444 (line in Coconut source)
        _coconut_case_item_7 = generator  #444 (line in Coconut source)
        if _coconut.isinstance(feed, XMLFeed) and _coconut.bool():  #444 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #444 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 2  #444 (line in Coconut source)
            _coconut_case_name_3 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #444 (line in Coconut source)
            _coconut_case_f_49 = _coconut.data_fields_tuple(_coconut.fields_of(XMLFeed)(feed))[0]  #444 (line in Coconut source)
            return _set_in_channel("generator", _coconut_case_name_3, _coconut_case_f_49)  #444 (line in Coconut source)


        # Items:


        raise _coconut.NotImplementedError  #434 (line in Coconut source)
else:  #434 (line in Coconut source)
    @_coconut_tco  #434 (line in Coconut source)
    @_coconut_match_params('2 generator, feed', {"generator": '(_coconut.typing.Tuple[str, Maybe[str]])', "feed": 'Feed', "return": 'Feed'})  #434 (line in Coconut source)
    def withFeedGenerator(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #434 (line in Coconut source)
        """
    withFeedGenerator :: FeedSetter (Text, Maybe URLString)
    """  #434 (line in Coconut source)

        _coconut_match_check_13 = False  # type: _coconut.bool  #434 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #434 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #434 (line in Coconut source)
        if not _coconut_match_check_13:  #439 (line in Coconut source)
            if not TYPE_CHECKING:  #439 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 2 else -1  #439 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #439 (line in Coconut source)
                if _coconut_match_args_len == 2:  #439 (line in Coconut source)
                    _coconut_match_temp_112 = _coconut_match_args[0]  #439 (line in Coconut source)
                    _coconut_match_temp_113 = _coconut_match_args[1]  #439 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_112, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_112, _coconut.list) or _coconut.isinstance(_coconut_match_temp_112, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_112, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_112) == 2) and (_coconut.isinstance(_coconut_match_temp_113, AtomFeed if TYPE_CHECKING or _coconut_type(AtomFeed) is _coconut_type else _coconut_checkable(AtomFeed))):  #439 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_112[0]  #439 (line in Coconut source)
                        _coconut_match_set_name_uri = _coconut_match_temp_112[1]  #439 (line in Coconut source)
                        _coconut_match_temp_114 = _coconut_match_fields(_coconut_match_temp_113, AtomFeed, 'AtomFeed', 1)  # type: _coconut_matched_fields  #439 (line in Coconut source)
                        if _coconut_match_temp_114 is not None:  #439 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_114[0]  #439 (line in Coconut source)
                            if not _coconut_match_kwargs:  #439 (line in Coconut source)
                                _coconut_match_check_13 = True  #439 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_114 is None:  #439 (line in Coconut source)
                            _coconut_match_check_13 = None  #439 (line in Coconut source)
                            _coconut_match_left_out_13 = (_coconut_match_temp_113, AtomFeed, 'AtomFeed', 1, ())  #439 (line in Coconut source)
                if _coconut_match_check_13:  #439 (line in Coconut source)
                    name = _coconut_match_set_name_name  #439 (line in Coconut source)
                    uri = _coconut_match_set_name_uri  #439 (line in Coconut source)
                    f = _coconut_match_set_name_f  #439 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_112, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_112, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_112, _coconut.str_like_types)):  #439 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, uri), AtomFeed(f))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #439 (line in Coconut source)

                    return _coconut_tail_call_of(AtomFeed)(  #439 (line in Coconut source)
                        f._replace(feedGenerator=Just(_Atom.Generator(genURI=uri, genText=name))))  #440 (line in Coconut source)

        if not _coconut_match_check_13:  #442 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #442 (line in Coconut source)
                if _coconut_match_args_len == 2:  #442 (line in Coconut source)
                    _coconut_match_temp_115 = _coconut_match_args[0]  #442 (line in Coconut source)
                    _coconut_match_temp_116 = _coconut_match_args[1]  #442 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_115, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_115, _coconut.list) or _coconut.isinstance(_coconut_match_temp_115, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_115, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_115) == 2) and (_coconut.isinstance(_coconut_match_temp_116, RSSFeed if TYPE_CHECKING or _coconut_type(RSSFeed) is _coconut_type else _coconut_checkable(RSSFeed))):  #442 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_115[0]  #442 (line in Coconut source)
                        _coconut_match_temp_117 = _coconut_match_fields(_coconut_match_temp_116, RSSFeed, 'RSSFeed', 1)  # type: _coconut_matched_fields  #442 (line in Coconut source)
                        if _coconut_match_temp_117 is not None:  #442 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_117[0]  #442 (line in Coconut source)
                            if not _coconut_match_kwargs:  #442 (line in Coconut source)
                                _coconut_match_check_13 = True  #442 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_117 is None:  #442 (line in Coconut source)
                            _coconut_match_check_13 = None  #442 (line in Coconut source)
                            _coconut_match_left_out_13 = (_coconut_match_temp_116, RSSFeed, 'RSSFeed', 1, ())  #442 (line in Coconut source)
                if _coconut_match_check_13:  #442 (line in Coconut source)
                    name = _coconut_match_set_name_name  #442 (line in Coconut source)
                    f = _coconut_match_set_name_f  #442 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_115, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_115, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_115, _coconut.str_like_types)):  #442 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, _), RSSFeed(f))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #442 (line in Coconut source)

                    return _coconut_tail_call_of(_channel)(f, rssGenerator=Just(name))  #442 (line in Coconut source)

        if not _coconut_match_check_13:  #443 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #443 (line in Coconut source)
                if _coconut_match_args_len == 2:  #443 (line in Coconut source)
                    _coconut_match_temp_118 = _coconut_match_args[0]  #443 (line in Coconut source)
                    _coconut_match_temp_119 = _coconut_match_args[1]  #443 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_118, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_118, _coconut.list) or _coconut.isinstance(_coconut_match_temp_118, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_118, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_118) == 2) and (_coconut.isinstance(_coconut_match_temp_119, RSS1Feed if TYPE_CHECKING or _coconut_type(RSS1Feed) is _coconut_type else _coconut_checkable(RSS1Feed))):  #443 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_118[0]  #443 (line in Coconut source)
                        _coconut_match_temp_120 = _coconut_match_fields(_coconut_match_temp_119, RSS1Feed, 'RSS1Feed', 1)  # type: _coconut_matched_fields  #443 (line in Coconut source)
                        if _coconut_match_temp_120 is not None:  #443 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_120[0]  #443 (line in Coconut source)
                            if not _coconut_match_kwargs:  #443 (line in Coconut source)
                                _coconut_match_check_13 = True  #443 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_120 is None:  #443 (line in Coconut source)
                            _coconut_match_check_13 = None  #443 (line in Coconut source)
                            _coconut_match_left_out_13 = (_coconut_match_temp_119, RSS1Feed, 'RSS1Feed', 1, ())  #443 (line in Coconut source)
                if _coconut_match_check_13:  #443 (line in Coconut source)
                    name = _coconut_match_set_name_name  #443 (line in Coconut source)
                    f = _coconut_match_set_name_f  #443 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_118, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_118, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_118, _coconut.str_like_types)):  #443 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, _), RSS1Feed(f))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #443 (line in Coconut source)

                    return _coconut_tail_call_of(_channel_dc)(f, DC_Source(), name)  #443 (line in Coconut source)

        if not _coconut_match_check_13:  #444 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #444 (line in Coconut source)
                if _coconut_match_args_len == 2:  #444 (line in Coconut source)
                    _coconut_match_temp_121 = _coconut_match_args[0]  #444 (line in Coconut source)
                    _coconut_match_temp_122 = _coconut_match_args[1]  #444 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_121, _coconut.list) or _coconut.isinstance(_coconut_match_temp_121, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_121, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_121) == 2) and (_coconut.isinstance(_coconut_match_temp_122, XMLFeed if TYPE_CHECKING or _coconut_type(XMLFeed) is _coconut_type else _coconut_checkable(XMLFeed))):  #444 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_121[0]  #444 (line in Coconut source)
                        _coconut_match_temp_123 = _coconut_match_fields(_coconut_match_temp_122, XMLFeed, 'XMLFeed', 1)  # type: _coconut_matched_fields  #444 (line in Coconut source)
                        if _coconut_match_temp_123 is not None:  #444 (line in Coconut source)
                            _coconut_match_set_name_f = _coconut_match_temp_123[0]  #444 (line in Coconut source)
                            if not _coconut_match_kwargs:  #444 (line in Coconut source)
                                _coconut_match_check_13 = True  #444 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_123 is None:  #444 (line in Coconut source)
                            _coconut_match_check_13 = None  #444 (line in Coconut source)
                            _coconut_match_left_out_13 = (_coconut_match_temp_122, XMLFeed, 'XMLFeed', 1, ())  #444 (line in Coconut source)
                if _coconut_match_check_13:  #444 (line in Coconut source)
                    name = _coconut_match_set_name_name  #444 (line in Coconut source)
                    f = _coconut_match_set_name_f  #444 (line in Coconut source)
                    if _coconut_match_check_13 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_121, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_121, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_121, _coconut.str_like_types)):  #444 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((name, _), XMLFeed(f))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #444 (line in Coconut source)

                    return _coconut_tail_call_of(_set_in_channel)("generator", name, f)  #444 (line in Coconut source)






        if not _coconut_match_check_13:  #434 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withFeedGenerator', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_13 is None and _coconut_match_left_out_13)  #434 (line in Coconut source)




if TYPE_CHECKING:  #450 (line in Coconut source)
    @_coconut_tco  #450 (line in Coconut source)
    def newItem(kind: FeedKind) -> Item:  #450 (line in Coconut source)
        """
    newItem :: FeedKind -> Item
    """  #450 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_13() -> None:  #450 (line in Coconut source)
            if _coconut.isinstance(kind, _coconut.unhandled_data_type(AtomKind, 0)[0] or AtomKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(RSSKind, 1)[0] or RSSKind) or _coconut.isinstance(kind, _coconut.unhandled_data_type(RDFKind, 1)[0] or RDFKind):  #450 (line in Coconut source)
                pass  #450 (line in Coconut source)
            else:  #450 (line in Coconut source)
                _coconut.match_must_be_total(kind)  #450 (line in Coconut source)
        _coconut_case_fields_59 = _coconut_match_fields(None, AtomKind, 'AtomKind', 0)  # type: _coconut_matched_fields  #455 (line in Coconut source)
        _coconut_case_fields_60 = _coconut_match_fields(None, RSSKind, 'RSSKind', 1)  # type: _coconut_matched_fields  #460 (line in Coconut source)
        _coconut_case_fields_61 = _coconut_match_fields(None, RDFKind, 'RDFKind', 1)  # type: _coconut_matched_fields  #461 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(AtomKind, _coconut.typing.cast(AtomKind, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #455 (line in Coconut source)
        if _coconut.is_instance(kind, _coconut_case_instance_1):  #455 (line in Coconut source)
            return AtomItem(_Atom.nullEntry(  #455 (line in Coconut source)
                "entry-id-not-filled-in",  #456 (line in Coconut source)
                TextString("dummy-entry-title"),  #457 (line in Coconut source)
                "dummy-and-bogus-entry-update-date"))  #458 (line in Coconut source)
        if _coconut.isinstance(kind, RSSKind):  #460 (line in Coconut source)
            return RSSItem(_RSS.nullItem("dummy-rss-item-title"))  #460 (line in Coconut source)
        if _coconut.isinstance(kind, RDFKind):  #461 (line in Coconut source)
            return RSS1Item(  #461 (line in Coconut source)
                _RSS1.nullItem("dummy-item-uri", "dummy-item-title", "dummy-item-link"))  #462 (line in Coconut source)


        raise _coconut.NotImplementedError  #450 (line in Coconut source)
else:  #450 (line in Coconut source)
    @_coconut_tco  #450 (line in Coconut source)
    @_coconut_match_params('1 kind', {"kind": 'FeedKind', "return": 'Item'})  #450 (line in Coconut source)
    def newItem(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #450 (line in Coconut source)
        """
    newItem :: FeedKind -> Item
    """  #450 (line in Coconut source)

        _coconut_match_check_14 = False  # type: _coconut.bool  #450 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #450 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #450 (line in Coconut source)
        if not _coconut_match_check_14:  #455 (line in Coconut source)
            if _coconut_match_args_len == 1:  #455 (line in Coconut source)
                _coconut_match_temp_124 = _coconut_match_args[0]  #455 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_124, AtomKind if TYPE_CHECKING or _coconut_type(AtomKind) is _coconut_type else _coconut_checkable(AtomKind)):  #455 (line in Coconut source)
                    _coconut_match_temp_125 = _coconut_match_fields(_coconut_match_temp_124, AtomKind, 'AtomKind', 0)  # type: _coconut_matched_fields  #455 (line in Coconut source)
                    if _coconut_match_temp_125 is not None:  #455 (line in Coconut source)
                        if not _coconut_match_kwargs:  #455 (line in Coconut source)
                            _coconut_match_check_14 = True  #455 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_125 is None:  #455 (line in Coconut source)
                        _coconut_match_check_14 = None  #455 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_124, AtomKind, 'AtomKind', 0, ())  #455 (line in Coconut source)
            if _coconut_match_check_14:  #455 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(_Atom.nullEntry(  #455 (line in Coconut source)
                    "entry-id-not-filled-in",  #456 (line in Coconut source)
                    TextString("dummy-entry-title"),  #457 (line in Coconut source)
                    "dummy-and-bogus-entry-update-date"))  #458 (line in Coconut source)

        if not _coconut_match_check_14:  #460 (line in Coconut source)
            if _coconut_match_args_len == 1:  #460 (line in Coconut source)
                _coconut_match_temp_126 = _coconut_match_args[0]  #460 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_126, RSSKind if TYPE_CHECKING or _coconut_type(RSSKind) is _coconut_type else _coconut_checkable(RSSKind)):  #460 (line in Coconut source)
                    _coconut_match_temp_127 = _coconut_match_fields(_coconut_match_temp_126, RSSKind, 'RSSKind', 1)  # type: _coconut_matched_fields  #460 (line in Coconut source)
                    if _coconut_match_temp_127 is not None:  #460 (line in Coconut source)
                        if not _coconut_match_kwargs:  #460 (line in Coconut source)
                            _coconut_match_check_14 = True  #460 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_127 is None:  #460 (line in Coconut source)
                        _coconut_match_check_14 = None  #460 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_126, RSSKind, 'RSSKind', 1, ())  #460 (line in Coconut source)
            if _coconut_match_check_14:  #460 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(_RSS.nullItem("dummy-rss-item-title"))  #460 (line in Coconut source)

        if not _coconut_match_check_14:  #461 (line in Coconut source)
            if _coconut_match_args_len == 1:  #461 (line in Coconut source)
                _coconut_match_temp_128 = _coconut_match_args[0]  #461 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_128, RDFKind if TYPE_CHECKING or _coconut_type(RDFKind) is _coconut_type else _coconut_checkable(RDFKind)):  #461 (line in Coconut source)
                    _coconut_match_temp_129 = _coconut_match_fields(_coconut_match_temp_128, RDFKind, 'RDFKind', 1)  # type: _coconut_matched_fields  #461 (line in Coconut source)
                    if _coconut_match_temp_129 is not None:  #461 (line in Coconut source)
                        if not _coconut_match_kwargs:  #461 (line in Coconut source)
                            _coconut_match_check_14 = True  #461 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_129 is None:  #461 (line in Coconut source)
                        _coconut_match_check_14 = None  #461 (line in Coconut source)
                        _coconut_match_left_out_14 = (_coconut_match_temp_128, RDFKind, 'RDFKind', 1, ())  #461 (line in Coconut source)
            if _coconut_match_check_14:  #461 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(  #461 (line in Coconut source)
                    _RSS1.nullItem("dummy-item-uri", "dummy-item-title", "dummy-item-link"))  #462 (line in Coconut source)



        if not _coconut_match_check_14:  #450 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def newItem', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_14 is None and _coconut_match_left_out_14)  #450 (line in Coconut source)




if TYPE_CHECKING:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    def getItemKind(item: Item) -> FeedKind:  #466 (line in Coconut source)
        """
    getItemKind :: Item -> FeedKind
    """  #466 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_14() -> None:  #466 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #466 (line in Coconut source)
                pass  #466 (line in Coconut source)
            else:  #466 (line in Coconut source)
                _coconut.match_must_be_total(item)  #466 (line in Coconut source)
        _coconut_case_fields_62 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #471 (line in Coconut source)
        _coconut_case_fields_63 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #472 (line in Coconut source)
        _coconut_case_fields_64 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #473 (line in Coconut source)
        _coconut_case_fields_65 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #474 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #471 (line in Coconut source)
            return AtomKind()  #471 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #472 (line in Coconut source)
            return RSSKind(Just("2.0"))  #472 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #473 (line in Coconut source)
            return RDFKind(Just("1.0"))  #473 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #474 (line in Coconut source)
            return RSSKind(Just("2.0"))  #474 (line in Coconut source)


        #: atomEntryToItem :: Atom.Entry -> Item
        raise _coconut.NotImplementedError  #466 (line in Coconut source)
else:  #466 (line in Coconut source)
    @_coconut_tco  #466 (line in Coconut source)
    @_coconut_match_params('1 item', {"item": 'Item', "return": 'FeedKind'})  #466 (line in Coconut source)
    def getItemKind(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #466 (line in Coconut source)
        """
    getItemKind :: Item -> FeedKind
    """  #466 (line in Coconut source)

        _coconut_match_check_15 = False  # type: _coconut.bool  #466 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #466 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #466 (line in Coconut source)
        if not _coconut_match_check_15:  #471 (line in Coconut source)
            if _coconut_match_args_len == 1:  #471 (line in Coconut source)
                _coconut_match_temp_130 = _coconut_match_args[0]  #471 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_130, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #471 (line in Coconut source)
                    _coconut_match_temp_131 = _coconut_match_fields(_coconut_match_temp_130, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #471 (line in Coconut source)
                    if _coconut_match_temp_131 is not None:  #471 (line in Coconut source)
                        if not _coconut_match_kwargs:  #471 (line in Coconut source)
                            _coconut_match_check_15 = True  #471 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_131 is None:  #471 (line in Coconut source)
                        _coconut_match_check_15 = None  #471 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_130, AtomItem, 'AtomItem', 1, ())  #471 (line in Coconut source)
            if _coconut_match_check_15:  #471 (line in Coconut source)

                return _coconut_tail_call_of(AtomKind)()  #471 (line in Coconut source)

        if not _coconut_match_check_15:  #472 (line in Coconut source)
            if _coconut_match_args_len == 1:  #472 (line in Coconut source)
                _coconut_match_temp_132 = _coconut_match_args[0]  #472 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_132, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #472 (line in Coconut source)
                    _coconut_match_temp_133 = _coconut_match_fields(_coconut_match_temp_132, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #472 (line in Coconut source)
                    if _coconut_match_temp_133 is not None:  #472 (line in Coconut source)
                        if not _coconut_match_kwargs:  #472 (line in Coconut source)
                            _coconut_match_check_15 = True  #472 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_133 is None:  #472 (line in Coconut source)
                        _coconut_match_check_15 = None  #472 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_132, RSSItem, 'RSSItem', 1, ())  #472 (line in Coconut source)
            if _coconut_match_check_15:  #472 (line in Coconut source)

                return _coconut_tail_call_of(RSSKind)(Just("2.0"))  #472 (line in Coconut source)

        if not _coconut_match_check_15:  #473 (line in Coconut source)
            if _coconut_match_args_len == 1:  #473 (line in Coconut source)
                _coconut_match_temp_134 = _coconut_match_args[0]  #473 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_134, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #473 (line in Coconut source)
                    _coconut_match_temp_135 = _coconut_match_fields(_coconut_match_temp_134, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #473 (line in Coconut source)
                    if _coconut_match_temp_135 is not None:  #473 (line in Coconut source)
                        if not _coconut_match_kwargs:  #473 (line in Coconut source)
                            _coconut_match_check_15 = True  #473 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_135 is None:  #473 (line in Coconut source)
                        _coconut_match_check_15 = None  #473 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_134, RSS1Item, 'RSS1Item', 1, ())  #473 (line in Coconut source)
            if _coconut_match_check_15:  #473 (line in Coconut source)

                return _coconut_tail_call_of(RDFKind)(Just("1.0"))  #473 (line in Coconut source)

        if not _coconut_match_check_15:  #474 (line in Coconut source)
            if _coconut_match_args_len == 1:  #474 (line in Coconut source)
                _coconut_match_temp_136 = _coconut_match_args[0]  #474 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_136, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #474 (line in Coconut source)
                    _coconut_match_temp_137 = _coconut_match_fields(_coconut_match_temp_136, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #474 (line in Coconut source)
                    if _coconut_match_temp_137 is not None:  #474 (line in Coconut source)
                        if not _coconut_match_kwargs:  #474 (line in Coconut source)
                            _coconut_match_check_15 = True  #474 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_137 is None:  #474 (line in Coconut source)
                        _coconut_match_check_15 = None  #474 (line in Coconut source)
                        _coconut_match_left_out_15 = (_coconut_match_temp_136, XMLItem, 'XMLItem', 1, ())  #474 (line in Coconut source)
            if _coconut_match_check_15:  #474 (line in Coconut source)

                return _coconut_tail_call_of(RSSKind)(Just("2.0"))  #474 (line in Coconut source)




        if not _coconut_match_check_15:  #466 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getItemKind', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_15 is None and _coconut_match_left_out_15)  #466 (line in Coconut source)




atomEntryToItem: _coconut.typing.Callable[[_Atom.Entry], Item] = AtomItem  #478 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #478 (line in Coconut source)
#: rssItemToItem :: RSS.RSSItem -> Item
rssItemToItem: _coconut.typing.Callable[[_RSS.RSSItem], Item] = RSSItem  #480 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #480 (line in Coconut source)
#: rdfItemToItem :: RSS1.Item -> Item
rdfItemToItem: _coconut.typing.Callable[[_RSS1.Item], Item] = RSS1Item  #482 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #482 (line in Coconut source)


if TYPE_CHECKING:  #485 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    def withItemTitle(title: str, item: Item) -> Item:  #485 (line in Coconut source)
        """
    withItemTitle :: ItemSetter Text
    """  #485 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_15() -> None:  #485 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #485 (line in Coconut source)
                pass  #485 (line in Coconut source)
            else:  #485 (line in Coconut source)
                _coconut.match_must_be_total(item)  #485 (line in Coconut source)
        _coconut_case_fields_66 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #490 (line in Coconut source)
        _coconut_case_fields_67 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #491 (line in Coconut source)
        _coconut_case_fields_68 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
        _coconut_case_fields_69 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #493 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #490 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #490 (line in Coconut source)
            return AtomItem(e._replace(entryTitle=TextString(title)))  #490 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #491 (line in Coconut source)
            _coconut_case_i_0 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #491 (line in Coconut source)
            return RSSItem(_coconut_case_i_0._replace(rssItemTitle=Just(title)))  #491 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #492 (line in Coconut source)
            _coconut_case_i_1 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #492 (line in Coconut source)
            return RSS1Item(_coconut_case_i_1._replace(itemTitle=title))  #492 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #493 (line in Coconut source)
            _coconut_case_i_2 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #493 (line in Coconut source)
            return _set_in_item("title", title, _coconut_case_i_2)  #493 (line in Coconut source)


        raise _coconut.NotImplementedError  #485 (line in Coconut source)
else:  #485 (line in Coconut source)
    @_coconut_tco  #485 (line in Coconut source)
    @_coconut_match_params('2 title, item', {"title": 'str', "item": 'Item', "return": 'Item'})  #485 (line in Coconut source)
    def withItemTitle(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #485 (line in Coconut source)
        """
    withItemTitle :: ItemSetter Text
    """  #485 (line in Coconut source)

        _coconut_match_check_16 = False  # type: _coconut.bool  #485 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #485 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #485 (line in Coconut source)
        if not _coconut_match_check_16:  #490 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("title" not in _coconut_match_kwargs):  #490 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #490 (line in Coconut source)
                _coconut_match_temp_138 = _coconut_match_args[1]  #490 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_138, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #490 (line in Coconut source)
                    _coconut_match_temp_139 = _coconut_match_fields(_coconut_match_temp_138, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #490 (line in Coconut source)
                    if _coconut_match_temp_139 is not None:  #490 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_139[0]  #490 (line in Coconut source)
                        if not _coconut_match_kwargs:  #490 (line in Coconut source)
                            _coconut_match_check_16 = True  #490 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_139 is None:  #490 (line in Coconut source)
                        _coconut_match_check_16 = None  #490 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_138, AtomItem, 'AtomItem', 1, ())  #490 (line in Coconut source)
            if _coconut_match_check_16:  #490 (line in Coconut source)
                title = _coconut_match_set_name_title  #490 (line in Coconut source)
                e = _coconut_match_set_name_e  #490 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(e._replace(entryTitle=TextString(title)))  #490 (line in Coconut source)

        if not _coconut_match_check_16:  #491 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("title" not in _coconut_match_kwargs):  #491 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #491 (line in Coconut source)
                _coconut_match_temp_140 = _coconut_match_args[1]  #491 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_140, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #491 (line in Coconut source)
                    _coconut_match_temp_141 = _coconut_match_fields(_coconut_match_temp_140, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #491 (line in Coconut source)
                    if _coconut_match_temp_141 is not None:  #491 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_141[0]  #491 (line in Coconut source)
                        if not _coconut_match_kwargs:  #491 (line in Coconut source)
                            _coconut_match_check_16 = True  #491 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_141 is None:  #491 (line in Coconut source)
                        _coconut_match_check_16 = None  #491 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_140, RSSItem, 'RSSItem', 1, ())  #491 (line in Coconut source)
            if _coconut_match_check_16:  #491 (line in Coconut source)
                title = _coconut_match_set_name_title  #491 (line in Coconut source)
                i = _coconut_match_set_name_i  #491 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(i._replace(rssItemTitle=Just(title)))  #491 (line in Coconut source)

        if not _coconut_match_check_16:  #492 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("title" not in _coconut_match_kwargs):  #492 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #492 (line in Coconut source)
                _coconut_match_temp_142 = _coconut_match_args[1]  #492 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_142, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #492 (line in Coconut source)
                    _coconut_match_temp_143 = _coconut_match_fields(_coconut_match_temp_142, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #492 (line in Coconut source)
                    if _coconut_match_temp_143 is not None:  #492 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_143[0]  #492 (line in Coconut source)
                        if not _coconut_match_kwargs:  #492 (line in Coconut source)
                            _coconut_match_check_16 = True  #492 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_143 is None:  #492 (line in Coconut source)
                        _coconut_match_check_16 = None  #492 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_142, RSS1Item, 'RSS1Item', 1, ())  #492 (line in Coconut source)
            if _coconut_match_check_16:  #492 (line in Coconut source)
                title = _coconut_match_set_name_title  #492 (line in Coconut source)
                i = _coconut_match_set_name_i  #492 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(i._replace(itemTitle=title))  #492 (line in Coconut source)

        if not _coconut_match_check_16:  #493 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("title" not in _coconut_match_kwargs):  #493 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #493 (line in Coconut source)
                _coconut_match_temp_144 = _coconut_match_args[1]  #493 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_144, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #493 (line in Coconut source)
                    _coconut_match_temp_145 = _coconut_match_fields(_coconut_match_temp_144, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #493 (line in Coconut source)
                    if _coconut_match_temp_145 is not None:  #493 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_145[0]  #493 (line in Coconut source)
                        if not _coconut_match_kwargs:  #493 (line in Coconut source)
                            _coconut_match_check_16 = True  #493 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_145 is None:  #493 (line in Coconut source)
                        _coconut_match_check_16 = None  #493 (line in Coconut source)
                        _coconut_match_left_out_16 = (_coconut_match_temp_144, XMLItem, 'XMLItem', 1, ())  #493 (line in Coconut source)
            if _coconut_match_check_16:  #493 (line in Coconut source)
                title = _coconut_match_set_name_title  #493 (line in Coconut source)
                i = _coconut_match_set_name_i  #493 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_item)("title", title, i)  #493 (line in Coconut source)



        if not _coconut_match_check_16:  #485 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemTitle', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_16 is None and _coconut_match_left_out_16)  #485 (line in Coconut source)




if TYPE_CHECKING:  #496 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    def withItemLink(url: str, item: Item) -> Item:  #496 (line in Coconut source)
        """
    withItemLink :: ItemSetter URLString
    """  #496 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_16() -> None:  #496 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #496 (line in Coconut source)
                pass  #496 (line in Coconut source)
            else:  #496 (line in Coconut source)
                _coconut.match_must_be_total(item)  #496 (line in Coconut source)
        _coconut_case_fields_70 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
        _coconut_case_fields_71 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #504 (line in Coconut source)
        _coconut_case_fields_72 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #505 (line in Coconut source)
        _coconut_case_fields_73 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #501 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #501 (line in Coconut source)
            return AtomItem(  #501 (line in Coconut source)
                e._replace(entryLinks=_set_link(_link("alternate", url), e.entryLinks)))  #502 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #504 (line in Coconut source)
            _coconut_case_i_3 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #504 (line in Coconut source)
            return RSSItem(_coconut_case_i_3._replace(rssItemLink=Just(url)))  #504 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #505 (line in Coconut source)
            _coconut_case_i_4 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #505 (line in Coconut source)
            return RSS1Item(_coconut_case_i_4._replace(itemLink=url))  #505 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #506 (line in Coconut source)
            _coconut_case_i_5 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #506 (line in Coconut source)
            return _set_in_item("link", url, _coconut_case_i_5)  #506 (line in Coconut source)


        raise _coconut.NotImplementedError  #496 (line in Coconut source)
else:  #496 (line in Coconut source)
    @_coconut_tco  #496 (line in Coconut source)
    @_coconut_match_params('2 url, item', {"url": 'str', "item": 'Item', "return": 'Item'})  #496 (line in Coconut source)
    def withItemLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #496 (line in Coconut source)
        """
    withItemLink :: ItemSetter URLString
    """  #496 (line in Coconut source)

        _coconut_match_check_17 = False  # type: _coconut.bool  #496 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #496 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #496 (line in Coconut source)
        if not _coconut_match_check_17:  #501 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #501 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #501 (line in Coconut source)
                _coconut_match_temp_146 = _coconut_match_args[1]  #501 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_146, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #501 (line in Coconut source)
                    _coconut_match_temp_147 = _coconut_match_fields(_coconut_match_temp_146, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #501 (line in Coconut source)
                    if _coconut_match_temp_147 is not None:  #501 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_147[0]  #501 (line in Coconut source)
                        if not _coconut_match_kwargs:  #501 (line in Coconut source)
                            _coconut_match_check_17 = True  #501 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_147 is None:  #501 (line in Coconut source)
                        _coconut_match_check_17 = None  #501 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_146, AtomItem, 'AtomItem', 1, ())  #501 (line in Coconut source)
            if _coconut_match_check_17:  #501 (line in Coconut source)
                url = _coconut_match_set_name_url  #501 (line in Coconut source)
                e = _coconut_match_set_name_e  #501 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(  #501 (line in Coconut source)
                    e._replace(entryLinks=_set_link(_link("alternate", url), e.entryLinks)))  #502 (line in Coconut source)

        if not _coconut_match_check_17:  #504 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #504 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #504 (line in Coconut source)
                _coconut_match_temp_148 = _coconut_match_args[1]  #504 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_148, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #504 (line in Coconut source)
                    _coconut_match_temp_149 = _coconut_match_fields(_coconut_match_temp_148, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #504 (line in Coconut source)
                    if _coconut_match_temp_149 is not None:  #504 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_149[0]  #504 (line in Coconut source)
                        if not _coconut_match_kwargs:  #504 (line in Coconut source)
                            _coconut_match_check_17 = True  #504 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_149 is None:  #504 (line in Coconut source)
                        _coconut_match_check_17 = None  #504 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_148, RSSItem, 'RSSItem', 1, ())  #504 (line in Coconut source)
            if _coconut_match_check_17:  #504 (line in Coconut source)
                url = _coconut_match_set_name_url  #504 (line in Coconut source)
                i = _coconut_match_set_name_i  #504 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(i._replace(rssItemLink=Just(url)))  #504 (line in Coconut source)

        if not _coconut_match_check_17:  #505 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #505 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #505 (line in Coconut source)
                _coconut_match_temp_150 = _coconut_match_args[1]  #505 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_150, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #505 (line in Coconut source)
                    _coconut_match_temp_151 = _coconut_match_fields(_coconut_match_temp_150, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #505 (line in Coconut source)
                    if _coconut_match_temp_151 is not None:  #505 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_151[0]  #505 (line in Coconut source)
                        if not _coconut_match_kwargs:  #505 (line in Coconut source)
                            _coconut_match_check_17 = True  #505 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_151 is None:  #505 (line in Coconut source)
                        _coconut_match_check_17 = None  #505 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_150, RSS1Item, 'RSS1Item', 1, ())  #505 (line in Coconut source)
            if _coconut_match_check_17:  #505 (line in Coconut source)
                url = _coconut_match_set_name_url  #505 (line in Coconut source)
                i = _coconut_match_set_name_i  #505 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(i._replace(itemLink=url))  #505 (line in Coconut source)

        if not _coconut_match_check_17:  #506 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #506 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #506 (line in Coconut source)
                _coconut_match_temp_152 = _coconut_match_args[1]  #506 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_152, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #506 (line in Coconut source)
                    _coconut_match_temp_153 = _coconut_match_fields(_coconut_match_temp_152, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #506 (line in Coconut source)
                    if _coconut_match_temp_153 is not None:  #506 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_153[0]  #506 (line in Coconut source)
                        if not _coconut_match_kwargs:  #506 (line in Coconut source)
                            _coconut_match_check_17 = True  #506 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_153 is None:  #506 (line in Coconut source)
                        _coconut_match_check_17 = None  #506 (line in Coconut source)
                        _coconut_match_left_out_17 = (_coconut_match_temp_152, XMLItem, 'XMLItem', 1, ())  #506 (line in Coconut source)
            if _coconut_match_check_17:  #506 (line in Coconut source)
                url = _coconut_match_set_name_url  #506 (line in Coconut source)
                i = _coconut_match_set_name_i  #506 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_item)("link", url, i)  #506 (line in Coconut source)



        if not _coconut_match_check_17:  #496 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_17 is None and _coconut_match_left_out_17)  #496 (line in Coconut source)




if TYPE_CHECKING:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    def withItemPubDate(date: str, item: Item) -> Item:  #509 (line in Coconut source)
        """
    withItemPubDate :: ItemSetter DateString
    """  #509 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_17() -> None:  #509 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #509 (line in Coconut source)
                pass  #509 (line in Coconut source)
            else:  #509 (line in Coconut source)
                _coconut.match_must_be_total(item)  #509 (line in Coconut source)
        _coconut_case_fields_74 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #514 (line in Coconut source)
        _coconut_case_fields_75 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
        _coconut_case_fields_76 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #516 (line in Coconut source)
        _coconut_case_fields_77 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #514 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #514 (line in Coconut source)
            return AtomItem(e._replace(entryUpdated=date))  #514 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #515 (line in Coconut source)
            _coconut_case_i_6 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #515 (line in Coconut source)
            return RSSItem(_coconut_case_i_6._replace(rssItemPubDate=Just(date)))  #515 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #516 (line in Coconut source)
            _coconut_case_i_7 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #516 (line in Coconut source)
            return _item_dc(_coconut_case_i_7, DC_Date(), date)  #516 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #517 (line in Coconut source)
            _coconut_case_i_8 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #517 (line in Coconut source)
            return _set_in_item("pubDate", date, _coconut_case_i_8)  #517 (line in Coconut source)


        #: withItemDate :: ItemSetter DateString
        raise _coconut.NotImplementedError  #509 (line in Coconut source)
else:  #509 (line in Coconut source)
    @_coconut_tco  #509 (line in Coconut source)
    @_coconut_match_params('2 date, item', {"date": 'str', "item": 'Item', "return": 'Item'})  #509 (line in Coconut source)
    def withItemPubDate(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #509 (line in Coconut source)
        """
    withItemPubDate :: ItemSetter DateString
    """  #509 (line in Coconut source)

        _coconut_match_check_18 = False  # type: _coconut.bool  #509 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #509 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #509 (line in Coconut source)
        if not _coconut_match_check_18:  #514 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #514 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #514 (line in Coconut source)
                _coconut_match_temp_154 = _coconut_match_args[1]  #514 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_154, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #514 (line in Coconut source)
                    _coconut_match_temp_155 = _coconut_match_fields(_coconut_match_temp_154, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #514 (line in Coconut source)
                    if _coconut_match_temp_155 is not None:  #514 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_155[0]  #514 (line in Coconut source)
                        if not _coconut_match_kwargs:  #514 (line in Coconut source)
                            _coconut_match_check_18 = True  #514 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_155 is None:  #514 (line in Coconut source)
                        _coconut_match_check_18 = None  #514 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_154, AtomItem, 'AtomItem', 1, ())  #514 (line in Coconut source)
            if _coconut_match_check_18:  #514 (line in Coconut source)
                date = _coconut_match_set_name_date  #514 (line in Coconut source)
                e = _coconut_match_set_name_e  #514 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(e._replace(entryUpdated=date))  #514 (line in Coconut source)

        if not _coconut_match_check_18:  #515 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #515 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #515 (line in Coconut source)
                _coconut_match_temp_156 = _coconut_match_args[1]  #515 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_156, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #515 (line in Coconut source)
                    _coconut_match_temp_157 = _coconut_match_fields(_coconut_match_temp_156, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #515 (line in Coconut source)
                    if _coconut_match_temp_157 is not None:  #515 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_157[0]  #515 (line in Coconut source)
                        if not _coconut_match_kwargs:  #515 (line in Coconut source)
                            _coconut_match_check_18 = True  #515 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_157 is None:  #515 (line in Coconut source)
                        _coconut_match_check_18 = None  #515 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_156, RSSItem, 'RSSItem', 1, ())  #515 (line in Coconut source)
            if _coconut_match_check_18:  #515 (line in Coconut source)
                date = _coconut_match_set_name_date  #515 (line in Coconut source)
                i = _coconut_match_set_name_i  #515 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(i._replace(rssItemPubDate=Just(date)))  #515 (line in Coconut source)

        if not _coconut_match_check_18:  #516 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #516 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #516 (line in Coconut source)
                _coconut_match_temp_158 = _coconut_match_args[1]  #516 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_158, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #516 (line in Coconut source)
                    _coconut_match_temp_159 = _coconut_match_fields(_coconut_match_temp_158, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #516 (line in Coconut source)
                    if _coconut_match_temp_159 is not None:  #516 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_159[0]  #516 (line in Coconut source)
                        if not _coconut_match_kwargs:  #516 (line in Coconut source)
                            _coconut_match_check_18 = True  #516 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_159 is None:  #516 (line in Coconut source)
                        _coconut_match_check_18 = None  #516 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_158, RSS1Item, 'RSS1Item', 1, ())  #516 (line in Coconut source)
            if _coconut_match_check_18:  #516 (line in Coconut source)
                date = _coconut_match_set_name_date  #516 (line in Coconut source)
                i = _coconut_match_set_name_i  #516 (line in Coconut source)

                return _coconut_tail_call_of(_item_dc)(i, DC_Date(), date)  #516 (line in Coconut source)

        if not _coconut_match_check_18:  #517 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("date" not in _coconut_match_kwargs):  #517 (line in Coconut source)
                _coconut_match_set_name_date = _coconut_match_args[0]  #517 (line in Coconut source)
                _coconut_match_temp_160 = _coconut_match_args[1]  #517 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_160, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #517 (line in Coconut source)
                    _coconut_match_temp_161 = _coconut_match_fields(_coconut_match_temp_160, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #517 (line in Coconut source)
                    if _coconut_match_temp_161 is not None:  #517 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_161[0]  #517 (line in Coconut source)
                        if not _coconut_match_kwargs:  #517 (line in Coconut source)
                            _coconut_match_check_18 = True  #517 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_161 is None:  #517 (line in Coconut source)
                        _coconut_match_check_18 = None  #517 (line in Coconut source)
                        _coconut_match_left_out_18 = (_coconut_match_temp_160, XMLItem, 'XMLItem', 1, ())  #517 (line in Coconut source)
            if _coconut_match_check_18:  #517 (line in Coconut source)
                date = _coconut_match_set_name_date  #517 (line in Coconut source)
                i = _coconut_match_set_name_i  #517 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_item)("pubDate", date, i)  #517 (line in Coconut source)




        if not _coconut_match_check_18:  #509 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemPubDate', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_18 is None and _coconut_match_left_out_18)  #509 (line in Coconut source)




withItemDate: _coconut.typing.Callable[[str, Item], Item] = withItemPubDate  #521 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #521 (line in Coconut source)


if TYPE_CHECKING:  #524 (line in Coconut source)
    @_coconut_tco  #524 (line in Coconut source)
    def withItemAuthor(author: str, item: Item) -> Item:  #524 (line in Coconut source)
        """
    withItemAuthor :: ItemSetter Text
    """  #524 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_18() -> None:  #524 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #524 (line in Coconut source)
                pass  #524 (line in Coconut source)
            else:  #524 (line in Coconut source)
                _coconut.match_must_be_total(item)  #524 (line in Coconut source)
        _coconut_case_fields_78 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #529 (line in Coconut source)
        _coconut_case_fields_79 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #530 (line in Coconut source)
        _coconut_case_fields_80 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #531 (line in Coconut source)
        _coconut_case_fields_81 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #529 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #529 (line in Coconut source)
            return AtomItem(e._replace(entryAuthors=[_Atom.Person(author),]))  #529 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #530 (line in Coconut source)
            _coconut_case_i_9 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #530 (line in Coconut source)
            return RSSItem(_coconut_case_i_9._replace(rssItemAuthor=Just(author)))  #530 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #531 (line in Coconut source)
            _coconut_case_i_10 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #531 (line in Coconut source)
            return _item_dc(_coconut_case_i_10, DC_Creator(), author)  #531 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #532 (line in Coconut source)
            _coconut_case_i_11 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #532 (line in Coconut source)
            return _set_in_item("author", author, _coconut_case_i_11)  #532 (line in Coconut source)


        raise _coconut.NotImplementedError  #524 (line in Coconut source)
else:  #524 (line in Coconut source)
    @_coconut_tco  #524 (line in Coconut source)
    @_coconut_match_params('2 author, item', {"author": 'str', "item": 'Item', "return": 'Item'})  #524 (line in Coconut source)
    def withItemAuthor(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #524 (line in Coconut source)
        """
    withItemAuthor :: ItemSetter Text
    """  #524 (line in Coconut source)

        _coconut_match_check_19 = False  # type: _coconut.bool  #524 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #524 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #524 (line in Coconut source)
        if not _coconut_match_check_19:  #529 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("author" not in _coconut_match_kwargs):  #529 (line in Coconut source)
                _coconut_match_set_name_author = _coconut_match_args[0]  #529 (line in Coconut source)
                _coconut_match_temp_162 = _coconut_match_args[1]  #529 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_162, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #529 (line in Coconut source)
                    _coconut_match_temp_163 = _coconut_match_fields(_coconut_match_temp_162, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #529 (line in Coconut source)
                    if _coconut_match_temp_163 is not None:  #529 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_163[0]  #529 (line in Coconut source)
                        if not _coconut_match_kwargs:  #529 (line in Coconut source)
                            _coconut_match_check_19 = True  #529 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_163 is None:  #529 (line in Coconut source)
                        _coconut_match_check_19 = None  #529 (line in Coconut source)
                        _coconut_match_left_out_19 = (_coconut_match_temp_162, AtomItem, 'AtomItem', 1, ())  #529 (line in Coconut source)
            if _coconut_match_check_19:  #529 (line in Coconut source)
                author = _coconut_match_set_name_author  #529 (line in Coconut source)
                e = _coconut_match_set_name_e  #529 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(e._replace(entryAuthors=[_Atom.Person(author),]))  #529 (line in Coconut source)

        if not _coconut_match_check_19:  #530 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("author" not in _coconut_match_kwargs):  #530 (line in Coconut source)
                _coconut_match_set_name_author = _coconut_match_args[0]  #530 (line in Coconut source)
                _coconut_match_temp_164 = _coconut_match_args[1]  #530 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_164, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #530 (line in Coconut source)
                    _coconut_match_temp_165 = _coconut_match_fields(_coconut_match_temp_164, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #530 (line in Coconut source)
                    if _coconut_match_temp_165 is not None:  #530 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_165[0]  #530 (line in Coconut source)
                        if not _coconut_match_kwargs:  #530 (line in Coconut source)
                            _coconut_match_check_19 = True  #530 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_165 is None:  #530 (line in Coconut source)
                        _coconut_match_check_19 = None  #530 (line in Coconut source)
                        _coconut_match_left_out_19 = (_coconut_match_temp_164, RSSItem, 'RSSItem', 1, ())  #530 (line in Coconut source)
            if _coconut_match_check_19:  #530 (line in Coconut source)
                author = _coconut_match_set_name_author  #530 (line in Coconut source)
                i = _coconut_match_set_name_i  #530 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(i._replace(rssItemAuthor=Just(author)))  #530 (line in Coconut source)

        if not _coconut_match_check_19:  #531 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("author" not in _coconut_match_kwargs):  #531 (line in Coconut source)
                _coconut_match_set_name_author = _coconut_match_args[0]  #531 (line in Coconut source)
                _coconut_match_temp_166 = _coconut_match_args[1]  #531 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_166, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #531 (line in Coconut source)
                    _coconut_match_temp_167 = _coconut_match_fields(_coconut_match_temp_166, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #531 (line in Coconut source)
                    if _coconut_match_temp_167 is not None:  #531 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_167[0]  #531 (line in Coconut source)
                        if not _coconut_match_kwargs:  #531 (line in Coconut source)
                            _coconut_match_check_19 = True  #531 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_167 is None:  #531 (line in Coconut source)
                        _coconut_match_check_19 = None  #531 (line in Coconut source)
                        _coconut_match_left_out_19 = (_coconut_match_temp_166, RSS1Item, 'RSS1Item', 1, ())  #531 (line in Coconut source)
            if _coconut_match_check_19:  #531 (line in Coconut source)
                author = _coconut_match_set_name_author  #531 (line in Coconut source)
                i = _coconut_match_set_name_i  #531 (line in Coconut source)

                return _coconut_tail_call_of(_item_dc)(i, DC_Creator(), author)  #531 (line in Coconut source)

        if not _coconut_match_check_19:  #532 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("author" not in _coconut_match_kwargs):  #532 (line in Coconut source)
                _coconut_match_set_name_author = _coconut_match_args[0]  #532 (line in Coconut source)
                _coconut_match_temp_168 = _coconut_match_args[1]  #532 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_168, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #532 (line in Coconut source)
                    _coconut_match_temp_169 = _coconut_match_fields(_coconut_match_temp_168, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #532 (line in Coconut source)
                    if _coconut_match_temp_169 is not None:  #532 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_169[0]  #532 (line in Coconut source)
                        if not _coconut_match_kwargs:  #532 (line in Coconut source)
                            _coconut_match_check_19 = True  #532 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_169 is None:  #532 (line in Coconut source)
                        _coconut_match_check_19 = None  #532 (line in Coconut source)
                        _coconut_match_left_out_19 = (_coconut_match_temp_168, XMLItem, 'XMLItem', 1, ())  #532 (line in Coconut source)
            if _coconut_match_check_19:  #532 (line in Coconut source)
                author = _coconut_match_set_name_author  #532 (line in Coconut source)
                i = _coconut_match_set_name_i  #532 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_item)("author", author, i)  #532 (line in Coconut source)



        if not _coconut_match_check_19:  #524 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemAuthor', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_19 is None and _coconut_match_left_out_19)  #524 (line in Coconut source)




if TYPE_CHECKING:  #535 (line in Coconut source)
    @_coconut_tco  #535 (line in Coconut source)
    def withItemCommentLink(url: str, item: Item) -> Item:  #535 (line in Coconut source)
        """
    withItemCommentLink :: ItemSetter Text
    """  #535 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_19() -> None:  #535 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #535 (line in Coconut source)
                pass  #535 (line in Coconut source)
            else:  #535 (line in Coconut source)
                _coconut.match_must_be_total(item)  #535 (line in Coconut source)
        _coconut_case_fields_82 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #540 (line in Coconut source)
        _coconut_case_fields_83 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #543 (line in Coconut source)
        _coconut_case_fields_84 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #544 (line in Coconut source)
        _coconut_case_fields_85 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #545 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #540 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #540 (line in Coconut source)
            return AtomItem(  #540 (line in Coconut source)
                e._replace(entryLinks=_set_link(_link("replies", url), e.entryLinks)))  #541 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #543 (line in Coconut source)
            _coconut_case_i_12 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #543 (line in Coconut source)
            return RSSItem(_coconut_case_i_12._replace(rssItemComments=Just(url)))  #543 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #544 (line in Coconut source)
            _coconut_case_i_13 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #544 (line in Coconut source)
            return _item_dc(_coconut_case_i_13, DC_Relation(), url)  #544 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #545 (line in Coconut source)
            _coconut_case_i_14 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #545 (line in Coconut source)
            return _set_in_item("comments", url, _coconut_case_i_14)  #545 (line in Coconut source)


        raise _coconut.NotImplementedError  #535 (line in Coconut source)
else:  #535 (line in Coconut source)
    @_coconut_tco  #535 (line in Coconut source)
    @_coconut_match_params('2 url, item', {"url": 'str', "item": 'Item', "return": 'Item'})  #535 (line in Coconut source)
    def withItemCommentLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #535 (line in Coconut source)
        """
    withItemCommentLink :: ItemSetter Text
    """  #535 (line in Coconut source)

        _coconut_match_check_20 = False  # type: _coconut.bool  #535 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #535 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #535 (line in Coconut source)
        if not _coconut_match_check_20:  #540 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #540 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #540 (line in Coconut source)
                _coconut_match_temp_170 = _coconut_match_args[1]  #540 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_170, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #540 (line in Coconut source)
                    _coconut_match_temp_171 = _coconut_match_fields(_coconut_match_temp_170, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #540 (line in Coconut source)
                    if _coconut_match_temp_171 is not None:  #540 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_171[0]  #540 (line in Coconut source)
                        if not _coconut_match_kwargs:  #540 (line in Coconut source)
                            _coconut_match_check_20 = True  #540 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_171 is None:  #540 (line in Coconut source)
                        _coconut_match_check_20 = None  #540 (line in Coconut source)
                        _coconut_match_left_out_20 = (_coconut_match_temp_170, AtomItem, 'AtomItem', 1, ())  #540 (line in Coconut source)
            if _coconut_match_check_20:  #540 (line in Coconut source)
                url = _coconut_match_set_name_url  #540 (line in Coconut source)
                e = _coconut_match_set_name_e  #540 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(  #540 (line in Coconut source)
                    e._replace(entryLinks=_set_link(_link("replies", url), e.entryLinks)))  #541 (line in Coconut source)

        if not _coconut_match_check_20:  #543 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #543 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #543 (line in Coconut source)
                _coconut_match_temp_172 = _coconut_match_args[1]  #543 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_172, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #543 (line in Coconut source)
                    _coconut_match_temp_173 = _coconut_match_fields(_coconut_match_temp_172, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #543 (line in Coconut source)
                    if _coconut_match_temp_173 is not None:  #543 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_173[0]  #543 (line in Coconut source)
                        if not _coconut_match_kwargs:  #543 (line in Coconut source)
                            _coconut_match_check_20 = True  #543 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_173 is None:  #543 (line in Coconut source)
                        _coconut_match_check_20 = None  #543 (line in Coconut source)
                        _coconut_match_left_out_20 = (_coconut_match_temp_172, RSSItem, 'RSSItem', 1, ())  #543 (line in Coconut source)
            if _coconut_match_check_20:  #543 (line in Coconut source)
                url = _coconut_match_set_name_url  #543 (line in Coconut source)
                i = _coconut_match_set_name_i  #543 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(i._replace(rssItemComments=Just(url)))  #543 (line in Coconut source)

        if not _coconut_match_check_20:  #544 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #544 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #544 (line in Coconut source)
                _coconut_match_temp_174 = _coconut_match_args[1]  #544 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_174, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #544 (line in Coconut source)
                    _coconut_match_temp_175 = _coconut_match_fields(_coconut_match_temp_174, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #544 (line in Coconut source)
                    if _coconut_match_temp_175 is not None:  #544 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_175[0]  #544 (line in Coconut source)
                        if not _coconut_match_kwargs:  #544 (line in Coconut source)
                            _coconut_match_check_20 = True  #544 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_175 is None:  #544 (line in Coconut source)
                        _coconut_match_check_20 = None  #544 (line in Coconut source)
                        _coconut_match_left_out_20 = (_coconut_match_temp_174, RSS1Item, 'RSS1Item', 1, ())  #544 (line in Coconut source)
            if _coconut_match_check_20:  #544 (line in Coconut source)
                url = _coconut_match_set_name_url  #544 (line in Coconut source)
                i = _coconut_match_set_name_i  #544 (line in Coconut source)

                return _coconut_tail_call_of(_item_dc)(i, DC_Relation(), url)  #544 (line in Coconut source)

        if not _coconut_match_check_20:  #545 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("url" not in _coconut_match_kwargs):  #545 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #545 (line in Coconut source)
                _coconut_match_temp_176 = _coconut_match_args[1]  #545 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_176, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #545 (line in Coconut source)
                    _coconut_match_temp_177 = _coconut_match_fields(_coconut_match_temp_176, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #545 (line in Coconut source)
                    if _coconut_match_temp_177 is not None:  #545 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_177[0]  #545 (line in Coconut source)
                        if not _coconut_match_kwargs:  #545 (line in Coconut source)
                            _coconut_match_check_20 = True  #545 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_177 is None:  #545 (line in Coconut source)
                        _coconut_match_check_20 = None  #545 (line in Coconut source)
                        _coconut_match_left_out_20 = (_coconut_match_temp_176, XMLItem, 'XMLItem', 1, ())  #545 (line in Coconut source)
            if _coconut_match_check_20:  #545 (line in Coconut source)
                url = _coconut_match_set_name_url  #545 (line in Coconut source)
                i = _coconut_match_set_name_i  #545 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_item)("comments", url, i)  #545 (line in Coconut source)



        if not _coconut_match_check_20:  #535 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemCommentLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_20 is None and _coconut_match_left_out_20)  #535 (line in Coconut source)




if TYPE_CHECKING:  #548 (line in Coconut source)
    @_coconut_tco  #548 (line in Coconut source)
    def withItemEnclosure(url: str, media_type: Maybe[str], length: Maybe[int], item: Item) -> Item:  #548 (line in Coconut source)
        """
    withItemEnclosure :: Text -> Maybe Text -> ItemSetter (Maybe Integer)
    -- attaches a file, by its address, type, and length in bytes
    """  #548 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_20() -> None:  #548 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #548 (line in Coconut source)
                pass  #548 (line in Coconut source)
            else:  #548 (line in Coconut source)
                _coconut.match_must_be_total(item)  #548 (line in Coconut source)
        _coconut_case_fields_86 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #554 (line in Coconut source)
        _coconut_case_fields_87 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #558 (line in Coconut source)
        _coconut_case_fields_88 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
        _coconut_case_fields_89 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #554 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #554 (line in Coconut source)
            return AtomItem(e._replace(entryLinks=[  #554 (line in Coconut source)
                _link("enclosure", url, media_type)._replace(linkLength=length.__fmap__(str)),  #555 (line in Coconut source)
                *e.entryLinks]))  #556 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #558 (line in Coconut source)
            _coconut_case_i_15 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #558 (line in Coconut source)
            return RSSItem(_coconut_case_i_15._replace(rssItemEnclosure=Just(  #558 (line in Coconut source)
                _RSS.nullEnclosure(url, length, fromMaybe("text/html", media_type)))))  #559 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #561 (line in Coconut source)
            _coconut_case_i_16 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #561 (line in Coconut source)
            return RSS1Item(_coconut_case_i_16._replace(itemContent=[  #561 (line in Coconut source)
                _RSS1.ContentInfo(Just(url), media_type), *_coconut_case_i_16.itemContent]))  #562 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #564 (line in Coconut source)
            _coconut_case_i_17 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #564 (line in Coconut source)
            return XMLItem(_set_child(  #564 (line in Coconut source)
                node(Name("enclosure"), [  #565 (line in Coconut source)
                    mkAttr("url", url),  #566 (line in Coconut source)
                    mkAttr("length", str(fromMaybe(0, length))),  #567 (line in Coconut source)
                    mkAttr("type", fromMaybe("text/html", media_type))]), _coconut_case_i_17))  #568 (line in Coconut source)


        raise _coconut.NotImplementedError  #548 (line in Coconut source)
else:  #548 (line in Coconut source)
    @_coconut_tco  #548 (line in Coconut source)
    @_coconut_match_params('4 url, media_type, length, item', {"url": 'str', "media_type": 'Maybe[str]', "length": 'Maybe[int]', "item": 'Item', "return": 'Item'})  #548 (line in Coconut source)
    def withItemEnclosure(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #548 (line in Coconut source)
        """
    withItemEnclosure :: Text -> Maybe Text -> ItemSetter (Maybe Integer)
    -- attaches a file, by its address, type, and length in bytes
    """  #548 (line in Coconut source)

        _coconut_match_check_21 = False  # type: _coconut.bool  #548 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #548 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #548 (line in Coconut source)
        if not _coconut_match_check_21:  #554 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("url" not in _coconut_match_kwargs) and ("media_type" not in _coconut_match_kwargs) and ("length" not in _coconut_match_kwargs):  #554 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #554 (line in Coconut source)
                _coconut_match_set_name_media_type = _coconut_match_args[1]  #554 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_match_args[2]  #554 (line in Coconut source)
                _coconut_match_temp_178 = _coconut_match_args[3]  #554 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_178, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #554 (line in Coconut source)
                    _coconut_match_temp_179 = _coconut_match_fields(_coconut_match_temp_178, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #554 (line in Coconut source)
                    if _coconut_match_temp_179 is not None:  #554 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_179[0]  #554 (line in Coconut source)
                        if not _coconut_match_kwargs:  #554 (line in Coconut source)
                            _coconut_match_check_21 = True  #554 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_179 is None:  #554 (line in Coconut source)
                        _coconut_match_check_21 = None  #554 (line in Coconut source)
                        _coconut_match_left_out_21 = (_coconut_match_temp_178, AtomItem, 'AtomItem', 1, ())  #554 (line in Coconut source)
            if _coconut_match_check_21:  #554 (line in Coconut source)
                url = _coconut_match_set_name_url  #554 (line in Coconut source)
                media_type = _coconut_match_set_name_media_type  #554 (line in Coconut source)
                length = _coconut_match_set_name_length  #554 (line in Coconut source)
                e = _coconut_match_set_name_e  #554 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(e._replace(entryLinks=[  #554 (line in Coconut source)
                    _link("enclosure", url, media_type)._replace(linkLength=length.__fmap__(str)),  #555 (line in Coconut source)
                    *e.entryLinks]))  #556 (line in Coconut source)

        if not _coconut_match_check_21:  #558 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("url" not in _coconut_match_kwargs) and ("media_type" not in _coconut_match_kwargs) and ("length" not in _coconut_match_kwargs):  #558 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #558 (line in Coconut source)
                _coconut_match_set_name_media_type = _coconut_match_args[1]  #558 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_match_args[2]  #558 (line in Coconut source)
                _coconut_match_temp_180 = _coconut_match_args[3]  #558 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_180, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #558 (line in Coconut source)
                    _coconut_match_temp_181 = _coconut_match_fields(_coconut_match_temp_180, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #558 (line in Coconut source)
                    if _coconut_match_temp_181 is not None:  #558 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_181[0]  #558 (line in Coconut source)
                        if not _coconut_match_kwargs:  #558 (line in Coconut source)
                            _coconut_match_check_21 = True  #558 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_181 is None:  #558 (line in Coconut source)
                        _coconut_match_check_21 = None  #558 (line in Coconut source)
                        _coconut_match_left_out_21 = (_coconut_match_temp_180, RSSItem, 'RSSItem', 1, ())  #558 (line in Coconut source)
            if _coconut_match_check_21:  #558 (line in Coconut source)
                url = _coconut_match_set_name_url  #558 (line in Coconut source)
                media_type = _coconut_match_set_name_media_type  #558 (line in Coconut source)
                length = _coconut_match_set_name_length  #558 (line in Coconut source)
                i = _coconut_match_set_name_i  #558 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(i._replace(rssItemEnclosure=Just(  #558 (line in Coconut source)
                    _RSS.nullEnclosure(url, length, fromMaybe("text/html", media_type)))))  #559 (line in Coconut source)

        if not _coconut_match_check_21:  #561 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("url" not in _coconut_match_kwargs) and ("media_type" not in _coconut_match_kwargs):  #561 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #561 (line in Coconut source)
                _coconut_match_set_name_media_type = _coconut_match_args[1]  #561 (line in Coconut source)
                _coconut_match_temp_182 = _coconut_match_args[3]  #561 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_182, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #561 (line in Coconut source)
                    _coconut_match_temp_183 = _coconut_match_fields(_coconut_match_temp_182, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #561 (line in Coconut source)
                    if _coconut_match_temp_183 is not None:  #561 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_183[0]  #561 (line in Coconut source)
                        if not _coconut_match_kwargs:  #561 (line in Coconut source)
                            _coconut_match_check_21 = True  #561 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_183 is None:  #561 (line in Coconut source)
                        _coconut_match_check_21 = None  #561 (line in Coconut source)
                        _coconut_match_left_out_21 = (_coconut_match_temp_182, RSS1Item, 'RSS1Item', 1, ())  #561 (line in Coconut source)
            if _coconut_match_check_21:  #561 (line in Coconut source)
                url = _coconut_match_set_name_url  #561 (line in Coconut source)
                media_type = _coconut_match_set_name_media_type  #561 (line in Coconut source)
                i = _coconut_match_set_name_i  #561 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(i._replace(itemContent=[  #561 (line in Coconut source)
                    _RSS1.ContentInfo(Just(url), media_type), *i.itemContent]))  #562 (line in Coconut source)

        if not _coconut_match_check_21:  #564 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len == 4) and ("url" not in _coconut_match_kwargs) and ("media_type" not in _coconut_match_kwargs) and ("length" not in _coconut_match_kwargs):  #564 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[0]  #564 (line in Coconut source)
                _coconut_match_set_name_media_type = _coconut_match_args[1]  #564 (line in Coconut source)
                _coconut_match_set_name_length = _coconut_match_args[2]  #564 (line in Coconut source)
                _coconut_match_temp_184 = _coconut_match_args[3]  #564 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_184, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #564 (line in Coconut source)
                    _coconut_match_temp_185 = _coconut_match_fields(_coconut_match_temp_184, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #564 (line in Coconut source)
                    if _coconut_match_temp_185 is not None:  #564 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_185[0]  #564 (line in Coconut source)
                        if not _coconut_match_kwargs:  #564 (line in Coconut source)
                            _coconut_match_check_21 = True  #564 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_185 is None:  #564 (line in Coconut source)
                        _coconut_match_check_21 = None  #564 (line in Coconut source)
                        _coconut_match_left_out_21 = (_coconut_match_temp_184, XMLItem, 'XMLItem', 1, ())  #564 (line in Coconut source)
            if _coconut_match_check_21:  #564 (line in Coconut source)
                url = _coconut_match_set_name_url  #564 (line in Coconut source)
                media_type = _coconut_match_set_name_media_type  #564 (line in Coconut source)
                length = _coconut_match_set_name_length  #564 (line in Coconut source)
                i = _coconut_match_set_name_i  #564 (line in Coconut source)

                return _coconut_tail_call_of(XMLItem)(_set_child(  #564 (line in Coconut source)
                    node(Name("enclosure"), [  #565 (line in Coconut source)
                        mkAttr("url", url),  #566 (line in Coconut source)
                        mkAttr("length", str(fromMaybe(0, length))),  #567 (line in Coconut source)
                        mkAttr("type", fromMaybe("text/html", media_type))]), i))  #568 (line in Coconut source)



        if not _coconut_match_check_21:  #548 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemEnclosure', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_21 is None and _coconut_match_left_out_21)  #548 (line in Coconut source)




if TYPE_CHECKING:  #574 (line in Coconut source)
    @_coconut_tco  #574 (line in Coconut source)
    def withItemFeedLink(title: str, url: str, item: Item) -> Item:  #574 (line in Coconut source)
        """
    withItemFeedLink :: Text -> ItemSetter Text
    -- the title and the address of the feed that it's from, which RSS 1.0
    --  has no place for (Haskell's changes the item's title there)
    """  #574 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_21() -> None:  #574 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #574 (line in Coconut source)
                pass  #574 (line in Coconut source)
            else:  #574 (line in Coconut source)
                _coconut.match_must_be_total(item)  #574 (line in Coconut source)
        _coconut_case_fields_90 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #581 (line in Coconut source)
        _coconut_case_fields_91 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #584 (line in Coconut source)
        _coconut_case_fields_92 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #587 (line in Coconut source)
        _coconut_case_fields_93 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #588 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #581 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #581 (line in Coconut source)
            return AtomItem(e._replace(entrySource=Just(  #581 (line in Coconut source)
                _Atom.Source(sourceId=Just(url), sourceTitle=Just(TextString(title))))))  #582 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #584 (line in Coconut source)
            _coconut_case_i_18 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #584 (line in Coconut source)
            return RSSItem(  #584 (line in Coconut source)
                _coconut_case_i_18._replace(rssItemSource=Just(_RSS.nullSource(url, title))))  #585 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #587 (line in Coconut source)
            _coconut_case_i_19 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #587 (line in Coconut source)
            return RSS1Item(_coconut_case_i_19)  #587 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #588 (line in Coconut source)
            _coconut_case_i_20 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #588 (line in Coconut source)
            return XMLItem(  #588 (line in Coconut source)
                _set_child(leaf(Name("source"), title, [mkAttr("url", url),]), _coconut_case_i_20))  #589 (line in Coconut source)


        raise _coconut.NotImplementedError  #574 (line in Coconut source)
else:  #574 (line in Coconut source)
    @_coconut_tco  #574 (line in Coconut source)
    @_coconut_match_params('3 title, url, item', {"title": 'str', "url": 'str', "item": 'Item', "return": 'Item'})  #574 (line in Coconut source)
    def withItemFeedLink(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #574 (line in Coconut source)
        """
    withItemFeedLink :: Text -> ItemSetter Text
    -- the title and the address of the feed that it's from, which RSS 1.0
    --  has no place for (Haskell's changes the item's title there)
    """  #574 (line in Coconut source)

        _coconut_match_check_22 = False  # type: _coconut.bool  #574 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #574 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #574 (line in Coconut source)
        if not _coconut_match_check_22:  #581 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("title" not in _coconut_match_kwargs) and ("url" not in _coconut_match_kwargs):  #581 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #581 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[1]  #581 (line in Coconut source)
                _coconut_match_temp_186 = _coconut_match_args[2]  #581 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_186, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #581 (line in Coconut source)
                    _coconut_match_temp_187 = _coconut_match_fields(_coconut_match_temp_186, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #581 (line in Coconut source)
                    if _coconut_match_temp_187 is not None:  #581 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_187[0]  #581 (line in Coconut source)
                        if not _coconut_match_kwargs:  #581 (line in Coconut source)
                            _coconut_match_check_22 = True  #581 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_187 is None:  #581 (line in Coconut source)
                        _coconut_match_check_22 = None  #581 (line in Coconut source)
                        _coconut_match_left_out_22 = (_coconut_match_temp_186, AtomItem, 'AtomItem', 1, ())  #581 (line in Coconut source)
            if _coconut_match_check_22:  #581 (line in Coconut source)
                title = _coconut_match_set_name_title  #581 (line in Coconut source)
                url = _coconut_match_set_name_url  #581 (line in Coconut source)
                e = _coconut_match_set_name_e  #581 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(e._replace(entrySource=Just(  #581 (line in Coconut source)
                    _Atom.Source(sourceId=Just(url), sourceTitle=Just(TextString(title))))))  #582 (line in Coconut source)

        if not _coconut_match_check_22:  #584 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("title" not in _coconut_match_kwargs) and ("url" not in _coconut_match_kwargs):  #584 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #584 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[1]  #584 (line in Coconut source)
                _coconut_match_temp_188 = _coconut_match_args[2]  #584 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_188, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #584 (line in Coconut source)
                    _coconut_match_temp_189 = _coconut_match_fields(_coconut_match_temp_188, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #584 (line in Coconut source)
                    if _coconut_match_temp_189 is not None:  #584 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_189[0]  #584 (line in Coconut source)
                        if not _coconut_match_kwargs:  #584 (line in Coconut source)
                            _coconut_match_check_22 = True  #584 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_189 is None:  #584 (line in Coconut source)
                        _coconut_match_check_22 = None  #584 (line in Coconut source)
                        _coconut_match_left_out_22 = (_coconut_match_temp_188, RSSItem, 'RSSItem', 1, ())  #584 (line in Coconut source)
            if _coconut_match_check_22:  #584 (line in Coconut source)
                title = _coconut_match_set_name_title  #584 (line in Coconut source)
                url = _coconut_match_set_name_url  #584 (line in Coconut source)
                i = _coconut_match_set_name_i  #584 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(  #584 (line in Coconut source)
                    i._replace(rssItemSource=Just(_RSS.nullSource(url, title))))  #585 (line in Coconut source)

        if not _coconut_match_check_22:  #587 (line in Coconut source)
            if _coconut_match_args_len == 3:  #587 (line in Coconut source)
                _coconut_match_temp_190 = _coconut_match_args[2]  #587 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_190, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #587 (line in Coconut source)
                    _coconut_match_temp_191 = _coconut_match_fields(_coconut_match_temp_190, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #587 (line in Coconut source)
                    if _coconut_match_temp_191 is not None:  #587 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_191[0]  #587 (line in Coconut source)
                        if not _coconut_match_kwargs:  #587 (line in Coconut source)
                            _coconut_match_check_22 = True  #587 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_191 is None:  #587 (line in Coconut source)
                        _coconut_match_check_22 = None  #587 (line in Coconut source)
                        _coconut_match_left_out_22 = (_coconut_match_temp_190, RSS1Item, 'RSS1Item', 1, ())  #587 (line in Coconut source)
            if _coconut_match_check_22:  #587 (line in Coconut source)
                i = _coconut_match_set_name_i  #587 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(i)  #587 (line in Coconut source)

        if not _coconut_match_check_22:  #588 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("title" not in _coconut_match_kwargs) and ("url" not in _coconut_match_kwargs):  #588 (line in Coconut source)
                _coconut_match_set_name_title = _coconut_match_args[0]  #588 (line in Coconut source)
                _coconut_match_set_name_url = _coconut_match_args[1]  #588 (line in Coconut source)
                _coconut_match_temp_192 = _coconut_match_args[2]  #588 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_192, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #588 (line in Coconut source)
                    _coconut_match_temp_193 = _coconut_match_fields(_coconut_match_temp_192, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #588 (line in Coconut source)
                    if _coconut_match_temp_193 is not None:  #588 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_193[0]  #588 (line in Coconut source)
                        if not _coconut_match_kwargs:  #588 (line in Coconut source)
                            _coconut_match_check_22 = True  #588 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_193 is None:  #588 (line in Coconut source)
                        _coconut_match_check_22 = None  #588 (line in Coconut source)
                        _coconut_match_left_out_22 = (_coconut_match_temp_192, XMLItem, 'XMLItem', 1, ())  #588 (line in Coconut source)
            if _coconut_match_check_22:  #588 (line in Coconut source)
                title = _coconut_match_set_name_title  #588 (line in Coconut source)
                url = _coconut_match_set_name_url  #588 (line in Coconut source)
                i = _coconut_match_set_name_i  #588 (line in Coconut source)

                return _coconut_tail_call_of(XMLItem)(  #588 (line in Coconut source)
                    _set_child(leaf(Name("source"), title, [mkAttr("url", url),]), i))  #589 (line in Coconut source)



        if not _coconut_match_check_22:  #574 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemFeedLink', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_22 is None and _coconut_match_left_out_22)  #574 (line in Coconut source)




if TYPE_CHECKING:  #593 (line in Coconut source)
    @_coconut_tco  #593 (line in Coconut source)
    def withItemId(is_url: bool, uri: str, item: Item) -> Item:  #593 (line in Coconut source)
        """
    withItemId :: Bool -> ItemSetter Text
    -- and whether it's a URL
    """  #593 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_22() -> None:  #593 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #593 (line in Coconut source)
                pass  #593 (line in Coconut source)
            else:  #593 (line in Coconut source)
                _coconut.match_must_be_total(item)  #593 (line in Coconut source)
        _coconut_case_fields_94 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #599 (line in Coconut source)
        _coconut_case_fields_95 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #600 (line in Coconut source)
        _coconut_case_fields_96 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #603 (line in Coconut source)
        _coconut_case_fields_97 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #604 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #599 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #599 (line in Coconut source)
            return AtomItem(e._replace(entryId=uri))  #599 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #600 (line in Coconut source)
            _coconut_case_i_21 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #600 (line in Coconut source)
            return RSSItem(  #600 (line in Coconut source)
                _coconut_case_i_21._replace(rssItemGuid=Just(_RSS.RSSGuid(Just(is_url), (), uri))))  #601 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #603 (line in Coconut source)
            _coconut_case_i_22 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #603 (line in Coconut source)
            return _item_dc(_coconut_case_i_22, DC_Identifier(), uri)  #603 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #604 (line in Coconut source)
            _coconut_case_i_23 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #604 (line in Coconut source)
            return XMLItem(_set_child(  #604 (line in Coconut source)
                leaf(Name("guid"), uri, [mkAttr("isPermaLink", "true" if is_url else "false"),]), _coconut_case_i_23))  #605 (line in Coconut source)


        raise _coconut.NotImplementedError  #593 (line in Coconut source)
else:  #593 (line in Coconut source)
    @_coconut_tco  #593 (line in Coconut source)
    @_coconut_match_params('3 is_url, uri, item', {"is_url": 'bool', "uri": 'str', "item": 'Item', "return": 'Item'})  #593 (line in Coconut source)
    def withItemId(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #593 (line in Coconut source)
        """
    withItemId :: Bool -> ItemSetter Text
    -- and whether it's a URL
    """  #593 (line in Coconut source)

        _coconut_match_check_23 = False  # type: _coconut.bool  #593 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #593 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #593 (line in Coconut source)
        if not _coconut_match_check_23:  #599 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("uri" not in _coconut_match_kwargs):  #599 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_args[1]  #599 (line in Coconut source)
                _coconut_match_temp_194 = _coconut_match_args[2]  #599 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_194, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #599 (line in Coconut source)
                    _coconut_match_temp_195 = _coconut_match_fields(_coconut_match_temp_194, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #599 (line in Coconut source)
                    if _coconut_match_temp_195 is not None:  #599 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_195[0]  #599 (line in Coconut source)
                        if not _coconut_match_kwargs:  #599 (line in Coconut source)
                            _coconut_match_check_23 = True  #599 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_195 is None:  #599 (line in Coconut source)
                        _coconut_match_check_23 = None  #599 (line in Coconut source)
                        _coconut_match_left_out_23 = (_coconut_match_temp_194, AtomItem, 'AtomItem', 1, ())  #599 (line in Coconut source)
            if _coconut_match_check_23:  #599 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #599 (line in Coconut source)
                e = _coconut_match_set_name_e  #599 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(e._replace(entryId=uri))  #599 (line in Coconut source)

        if not _coconut_match_check_23:  #600 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("is_url" not in _coconut_match_kwargs) and ("uri" not in _coconut_match_kwargs):  #600 (line in Coconut source)
                _coconut_match_set_name_is_url = _coconut_match_args[0]  #600 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_args[1]  #600 (line in Coconut source)
                _coconut_match_temp_196 = _coconut_match_args[2]  #600 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_196, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #600 (line in Coconut source)
                    _coconut_match_temp_197 = _coconut_match_fields(_coconut_match_temp_196, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #600 (line in Coconut source)
                    if _coconut_match_temp_197 is not None:  #600 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_197[0]  #600 (line in Coconut source)
                        if not _coconut_match_kwargs:  #600 (line in Coconut source)
                            _coconut_match_check_23 = True  #600 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_197 is None:  #600 (line in Coconut source)
                        _coconut_match_check_23 = None  #600 (line in Coconut source)
                        _coconut_match_left_out_23 = (_coconut_match_temp_196, RSSItem, 'RSSItem', 1, ())  #600 (line in Coconut source)
            if _coconut_match_check_23:  #600 (line in Coconut source)
                is_url = _coconut_match_set_name_is_url  #600 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #600 (line in Coconut source)
                i = _coconut_match_set_name_i  #600 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(  #600 (line in Coconut source)
                    i._replace(rssItemGuid=Just(_RSS.RSSGuid(Just(is_url), (), uri))))  #601 (line in Coconut source)

        if not _coconut_match_check_23:  #603 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("uri" not in _coconut_match_kwargs):  #603 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_args[1]  #603 (line in Coconut source)
                _coconut_match_temp_198 = _coconut_match_args[2]  #603 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_198, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #603 (line in Coconut source)
                    _coconut_match_temp_199 = _coconut_match_fields(_coconut_match_temp_198, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #603 (line in Coconut source)
                    if _coconut_match_temp_199 is not None:  #603 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_199[0]  #603 (line in Coconut source)
                        if not _coconut_match_kwargs:  #603 (line in Coconut source)
                            _coconut_match_check_23 = True  #603 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_199 is None:  #603 (line in Coconut source)
                        _coconut_match_check_23 = None  #603 (line in Coconut source)
                        _coconut_match_left_out_23 = (_coconut_match_temp_198, RSS1Item, 'RSS1Item', 1, ())  #603 (line in Coconut source)
            if _coconut_match_check_23:  #603 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #603 (line in Coconut source)
                i = _coconut_match_set_name_i  #603 (line in Coconut source)

                return _coconut_tail_call_of(_item_dc)(i, DC_Identifier(), uri)  #603 (line in Coconut source)

        if not _coconut_match_check_23:  #604 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("is_url" not in _coconut_match_kwargs) and ("uri" not in _coconut_match_kwargs):  #604 (line in Coconut source)
                _coconut_match_set_name_is_url = _coconut_match_args[0]  #604 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_args[1]  #604 (line in Coconut source)
                _coconut_match_temp_200 = _coconut_match_args[2]  #604 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_200, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #604 (line in Coconut source)
                    _coconut_match_temp_201 = _coconut_match_fields(_coconut_match_temp_200, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #604 (line in Coconut source)
                    if _coconut_match_temp_201 is not None:  #604 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_201[0]  #604 (line in Coconut source)
                        if not _coconut_match_kwargs:  #604 (line in Coconut source)
                            _coconut_match_check_23 = True  #604 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_201 is None:  #604 (line in Coconut source)
                        _coconut_match_check_23 = None  #604 (line in Coconut source)
                        _coconut_match_left_out_23 = (_coconut_match_temp_200, XMLItem, 'XMLItem', 1, ())  #604 (line in Coconut source)
            if _coconut_match_check_23:  #604 (line in Coconut source)
                is_url = _coconut_match_set_name_is_url  #604 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #604 (line in Coconut source)
                i = _coconut_match_set_name_i  #604 (line in Coconut source)

                return _coconut_tail_call_of(XMLItem)(_set_child(  #604 (line in Coconut source)
                    leaf(Name("guid"), uri, [mkAttr("isPermaLink", "true" if is_url else "false"),]), i))  #605 (line in Coconut source)



        if not _coconut_match_check_23:  #593 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemId', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_23 is None and _coconut_match_left_out_23)  #593 (line in Coconut source)




if TYPE_CHECKING:  #610 (line in Coconut source)
    @_coconut_tco  #610 (line in Coconut source)
    def withItemCategories(categories: _coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])], item: Item) -> Item:  #610 (line in Coconut source)
        """
    withItemCategories :: ItemSetter [(Text, Maybe Text)]
    -- added to the ones it has
    """  #610 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_23() -> None:  #610 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #610 (line in Coconut source)
                pass  #610 (line in Coconut source)
            else:  #610 (line in Coconut source)
                _coconut.match_must_be_total(item)  #610 (line in Coconut source)
        _coconut_case_fields_98 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #616 (line in Coconut source)
        _coconut_case_fields_99 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
        _coconut_case_fields_100 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #622 (line in Coconut source)
        _coconut_case_fields_101 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #616 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #616 (line in Coconut source)
            return AtomItem(e._replace(  #616 (line in Coconut source)
                entryCategories=[*map(_atom_category, categories), *e.entryCategories]))  #617 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #619 (line in Coconut source)
            _coconut_case_i_24 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #619 (line in Coconut source)
            return RSSItem(_coconut_case_i_24._replace(  #619 (line in Coconut source)
                rssItemCategories=[*map(_rss_category, categories), *_coconut_case_i_24.rssItemCategories]))  #620 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #622 (line in Coconut source)
            _coconut_case_i_25 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #622 (line in Coconut source)
            return RSS1Item(  #622 (line in Coconut source)
                _coconut_case_i_25._replace(itemDC=[*map(_dc_subject, categories), *_coconut_case_i_25.itemDC]))  #623 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #625 (line in Coconut source)
            _coconut_case_i_26 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #625 (line in Coconut source)
            return XMLItem(  #625 (line in Coconut source)
                _add_children([*map(_xml_category, categories),], _coconut_case_i_26))  #626 (line in Coconut source)


        raise _coconut.NotImplementedError  #610 (line in Coconut source)
else:  #610 (line in Coconut source)
    @_coconut_tco  #610 (line in Coconut source)
    @_coconut_match_params('2 categories, item', {"categories": '_coconut.typing.Sequence[(_coconut.typing.Tuple[str, Maybe[str]])]', "item": 'Item', "return": 'Item'})  #610 (line in Coconut source)
    def withItemCategories(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #610 (line in Coconut source)
        """
    withItemCategories :: ItemSetter [(Text, Maybe Text)]
    -- added to the ones it has
    """  #610 (line in Coconut source)

        _coconut_match_check_24 = False  # type: _coconut.bool  #610 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #610 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #610 (line in Coconut source)
        if not _coconut_match_check_24:  #616 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("categories" not in _coconut_match_kwargs):  #616 (line in Coconut source)
                _coconut_match_set_name_categories = _coconut_match_args[0]  #616 (line in Coconut source)
                _coconut_match_temp_202 = _coconut_match_args[1]  #616 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_202, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #616 (line in Coconut source)
                    _coconut_match_temp_203 = _coconut_match_fields(_coconut_match_temp_202, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #616 (line in Coconut source)
                    if _coconut_match_temp_203 is not None:  #616 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_203[0]  #616 (line in Coconut source)
                        if not _coconut_match_kwargs:  #616 (line in Coconut source)
                            _coconut_match_check_24 = True  #616 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_203 is None:  #616 (line in Coconut source)
                        _coconut_match_check_24 = None  #616 (line in Coconut source)
                        _coconut_match_left_out_24 = (_coconut_match_temp_202, AtomItem, 'AtomItem', 1, ())  #616 (line in Coconut source)
            if _coconut_match_check_24:  #616 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #616 (line in Coconut source)
                e = _coconut_match_set_name_e  #616 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(e._replace(  #616 (line in Coconut source)
                    entryCategories=[*map(_atom_category, categories), *e.entryCategories]))  #617 (line in Coconut source)

        if not _coconut_match_check_24:  #619 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("categories" not in _coconut_match_kwargs):  #619 (line in Coconut source)
                _coconut_match_set_name_categories = _coconut_match_args[0]  #619 (line in Coconut source)
                _coconut_match_temp_204 = _coconut_match_args[1]  #619 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_204, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #619 (line in Coconut source)
                    _coconut_match_temp_205 = _coconut_match_fields(_coconut_match_temp_204, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #619 (line in Coconut source)
                    if _coconut_match_temp_205 is not None:  #619 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_205[0]  #619 (line in Coconut source)
                        if not _coconut_match_kwargs:  #619 (line in Coconut source)
                            _coconut_match_check_24 = True  #619 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_205 is None:  #619 (line in Coconut source)
                        _coconut_match_check_24 = None  #619 (line in Coconut source)
                        _coconut_match_left_out_24 = (_coconut_match_temp_204, RSSItem, 'RSSItem', 1, ())  #619 (line in Coconut source)
            if _coconut_match_check_24:  #619 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #619 (line in Coconut source)
                i = _coconut_match_set_name_i  #619 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(i._replace(  #619 (line in Coconut source)
                    rssItemCategories=[*map(_rss_category, categories), *i.rssItemCategories]))  #620 (line in Coconut source)

        if not _coconut_match_check_24:  #622 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("categories" not in _coconut_match_kwargs):  #622 (line in Coconut source)
                _coconut_match_set_name_categories = _coconut_match_args[0]  #622 (line in Coconut source)
                _coconut_match_temp_206 = _coconut_match_args[1]  #622 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_206, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #622 (line in Coconut source)
                    _coconut_match_temp_207 = _coconut_match_fields(_coconut_match_temp_206, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #622 (line in Coconut source)
                    if _coconut_match_temp_207 is not None:  #622 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_207[0]  #622 (line in Coconut source)
                        if not _coconut_match_kwargs:  #622 (line in Coconut source)
                            _coconut_match_check_24 = True  #622 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_207 is None:  #622 (line in Coconut source)
                        _coconut_match_check_24 = None  #622 (line in Coconut source)
                        _coconut_match_left_out_24 = (_coconut_match_temp_206, RSS1Item, 'RSS1Item', 1, ())  #622 (line in Coconut source)
            if _coconut_match_check_24:  #622 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #622 (line in Coconut source)
                i = _coconut_match_set_name_i  #622 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(  #622 (line in Coconut source)
                    i._replace(itemDC=[*map(_dc_subject, categories), *i.itemDC]))  #623 (line in Coconut source)

        if not _coconut_match_check_24:  #625 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("categories" not in _coconut_match_kwargs):  #625 (line in Coconut source)
                _coconut_match_set_name_categories = _coconut_match_args[0]  #625 (line in Coconut source)
                _coconut_match_temp_208 = _coconut_match_args[1]  #625 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_208, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #625 (line in Coconut source)
                    _coconut_match_temp_209 = _coconut_match_fields(_coconut_match_temp_208, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #625 (line in Coconut source)
                    if _coconut_match_temp_209 is not None:  #625 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_209[0]  #625 (line in Coconut source)
                        if not _coconut_match_kwargs:  #625 (line in Coconut source)
                            _coconut_match_check_24 = True  #625 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_209 is None:  #625 (line in Coconut source)
                        _coconut_match_check_24 = None  #625 (line in Coconut source)
                        _coconut_match_left_out_24 = (_coconut_match_temp_208, XMLItem, 'XMLItem', 1, ())  #625 (line in Coconut source)
            if _coconut_match_check_24:  #625 (line in Coconut source)
                categories = _coconut_match_set_name_categories  #625 (line in Coconut source)
                i = _coconut_match_set_name_i  #625 (line in Coconut source)

                return _coconut_tail_call_of(XMLItem)(  #625 (line in Coconut source)
                    _add_children([*map(_xml_category, categories),], i))  #626 (line in Coconut source)



        if not _coconut_match_check_24:  #610 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemCategories', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_24 is None and _coconut_match_left_out_24)  #610 (line in Coconut source)




if TYPE_CHECKING:  #630 (line in Coconut source)
    @_coconut_tco  #630 (line in Coconut source)
    def withItemDescription(description: str, item: Item) -> Item:  #630 (line in Coconut source)
        """
    withItemDescription :: ItemSetter Text
    """  #630 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_24() -> None:  #630 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #630 (line in Coconut source)
                pass  #630 (line in Coconut source)
            else:  #630 (line in Coconut source)
                _coconut.match_must_be_total(item)  #630 (line in Coconut source)
        _coconut_case_fields_102 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #635 (line in Coconut source)
        _coconut_case_fields_103 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #638 (line in Coconut source)
        _coconut_case_fields_104 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #641 (line in Coconut source)
        _coconut_case_fields_105 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #642 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #635 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #635 (line in Coconut source)
            return AtomItem(  #635 (line in Coconut source)
                e._replace(entrySummary=Just(TextString(description))))  #636 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #638 (line in Coconut source)
            _coconut_case_i_27 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #638 (line in Coconut source)
            return RSSItem(  #638 (line in Coconut source)
                _coconut_case_i_27._replace(rssItemDescription=Just(description)))  #639 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #641 (line in Coconut source)
            _coconut_case_i_28 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #641 (line in Coconut source)
            return RSS1Item(_coconut_case_i_28._replace(itemDesc=Just(description)))  #641 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #642 (line in Coconut source)
            _coconut_case_i_29 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #642 (line in Coconut source)
            return _set_in_item("description", description, _coconut_case_i_29)  #642 (line in Coconut source)


        raise _coconut.NotImplementedError  #630 (line in Coconut source)
else:  #630 (line in Coconut source)
    @_coconut_tco  #630 (line in Coconut source)
    @_coconut_match_params('2 description, item', {"description": 'str', "item": 'Item', "return": 'Item'})  #630 (line in Coconut source)
    def withItemDescription(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #630 (line in Coconut source)
        """
    withItemDescription :: ItemSetter Text
    """  #630 (line in Coconut source)

        _coconut_match_check_25 = False  # type: _coconut.bool  #630 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #630 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #630 (line in Coconut source)
        if not _coconut_match_check_25:  #635 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #635 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #635 (line in Coconut source)
                _coconut_match_temp_210 = _coconut_match_args[1]  #635 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_210, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #635 (line in Coconut source)
                    _coconut_match_temp_211 = _coconut_match_fields(_coconut_match_temp_210, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #635 (line in Coconut source)
                    if _coconut_match_temp_211 is not None:  #635 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_211[0]  #635 (line in Coconut source)
                        if not _coconut_match_kwargs:  #635 (line in Coconut source)
                            _coconut_match_check_25 = True  #635 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_211 is None:  #635 (line in Coconut source)
                        _coconut_match_check_25 = None  #635 (line in Coconut source)
                        _coconut_match_left_out_25 = (_coconut_match_temp_210, AtomItem, 'AtomItem', 1, ())  #635 (line in Coconut source)
            if _coconut_match_check_25:  #635 (line in Coconut source)
                description = _coconut_match_set_name_description  #635 (line in Coconut source)
                e = _coconut_match_set_name_e  #635 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(  #635 (line in Coconut source)
                    e._replace(entrySummary=Just(TextString(description))))  #636 (line in Coconut source)

        if not _coconut_match_check_25:  #638 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #638 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #638 (line in Coconut source)
                _coconut_match_temp_212 = _coconut_match_args[1]  #638 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_212, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #638 (line in Coconut source)
                    _coconut_match_temp_213 = _coconut_match_fields(_coconut_match_temp_212, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #638 (line in Coconut source)
                    if _coconut_match_temp_213 is not None:  #638 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_213[0]  #638 (line in Coconut source)
                        if not _coconut_match_kwargs:  #638 (line in Coconut source)
                            _coconut_match_check_25 = True  #638 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_213 is None:  #638 (line in Coconut source)
                        _coconut_match_check_25 = None  #638 (line in Coconut source)
                        _coconut_match_left_out_25 = (_coconut_match_temp_212, RSSItem, 'RSSItem', 1, ())  #638 (line in Coconut source)
            if _coconut_match_check_25:  #638 (line in Coconut source)
                description = _coconut_match_set_name_description  #638 (line in Coconut source)
                i = _coconut_match_set_name_i  #638 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(  #638 (line in Coconut source)
                    i._replace(rssItemDescription=Just(description)))  #639 (line in Coconut source)

        if not _coconut_match_check_25:  #641 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #641 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #641 (line in Coconut source)
                _coconut_match_temp_214 = _coconut_match_args[1]  #641 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_214, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #641 (line in Coconut source)
                    _coconut_match_temp_215 = _coconut_match_fields(_coconut_match_temp_214, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #641 (line in Coconut source)
                    if _coconut_match_temp_215 is not None:  #641 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_215[0]  #641 (line in Coconut source)
                        if not _coconut_match_kwargs:  #641 (line in Coconut source)
                            _coconut_match_check_25 = True  #641 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_215 is None:  #641 (line in Coconut source)
                        _coconut_match_check_25 = None  #641 (line in Coconut source)
                        _coconut_match_left_out_25 = (_coconut_match_temp_214, RSS1Item, 'RSS1Item', 1, ())  #641 (line in Coconut source)
            if _coconut_match_check_25:  #641 (line in Coconut source)
                description = _coconut_match_set_name_description  #641 (line in Coconut source)
                i = _coconut_match_set_name_i  #641 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(i._replace(itemDesc=Just(description)))  #641 (line in Coconut source)

        if not _coconut_match_check_25:  #642 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("description" not in _coconut_match_kwargs):  #642 (line in Coconut source)
                _coconut_match_set_name_description = _coconut_match_args[0]  #642 (line in Coconut source)
                _coconut_match_temp_216 = _coconut_match_args[1]  #642 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_216, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #642 (line in Coconut source)
                    _coconut_match_temp_217 = _coconut_match_fields(_coconut_match_temp_216, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #642 (line in Coconut source)
                    if _coconut_match_temp_217 is not None:  #642 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_217[0]  #642 (line in Coconut source)
                        if not _coconut_match_kwargs:  #642 (line in Coconut source)
                            _coconut_match_check_25 = True  #642 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_217 is None:  #642 (line in Coconut source)
                        _coconut_match_check_25 = None  #642 (line in Coconut source)
                        _coconut_match_left_out_25 = (_coconut_match_temp_216, XMLItem, 'XMLItem', 1, ())  #642 (line in Coconut source)
            if _coconut_match_check_25:  #642 (line in Coconut source)
                description = _coconut_match_set_name_description  #642 (line in Coconut source)
                i = _coconut_match_set_name_i  #642 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_item)("description", description, i)  #642 (line in Coconut source)



        if not _coconut_match_check_25:  #630 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemDescription', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_25 is None and _coconut_match_left_out_25)  #630 (line in Coconut source)




if TYPE_CHECKING:  #645 (line in Coconut source)
    @_coconut_tco  #645 (line in Coconut source)
    def withItemContent(html: str, item: Item) -> Item:  #645 (line in Coconut source)
        """
    withItemContent :: ItemSetter Text
    -- all of the item, as HTML (this isn't in Haskell's module)
    """  #645 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_25() -> None:  #645 (line in Coconut source)
            if _coconut.isinstance(item, _coconut.unhandled_data_type(AtomItem, 1)[0] or AtomItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSSItem, 1)[0] or RSSItem) or _coconut.isinstance(item, _coconut.unhandled_data_type(RSS1Item, 1)[0] or RSS1Item) or _coconut.isinstance(item, _coconut.unhandled_data_type(XMLItem, 1)[0] or XMLItem):  #645 (line in Coconut source)
                pass  #645 (line in Coconut source)
            else:  #645 (line in Coconut source)
                _coconut.match_must_be_total(item)  #645 (line in Coconut source)
        _coconut_case_fields_106 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #651 (line in Coconut source)
        _coconut_case_fields_107 = _coconut_match_fields(None, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #652 (line in Coconut source)
        _coconut_case_fields_108 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #653 (line in Coconut source)
        _coconut_case_fields_109 = _coconut_match_fields(None, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #657 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #651 (line in Coconut source)
            _coconut_case_e_0 = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #651 (line in Coconut source)
            return AtomItem(_coconut_case_e_0._replace(entryContent=Just(HTMLContent(html))))  #651 (line in Coconut source)
        if _coconut.isinstance(item, RSSItem):  #652 (line in Coconut source)
            _coconut_case_i_30 = _coconut.data_fields_tuple(_coconut.fields_of(RSSItem)(item))[0]  #652 (line in Coconut source)
            return RSSItem(_coconut_case_i_30._replace(rssItemContent=Just(html)))  #652 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #653 (line in Coconut source)
            _coconut_case_i_31 = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #653 (line in Coconut source)
            return RSS1Item(_coconut_case_i_31._replace(itemOther=[  #653 (line in Coconut source)
                leaf(conName("encoded"), html),  #654 (line in Coconut source)
                *(e for e in _coconut_case_i_31.itemOther if e.elementName != conName("encoded"))]))  #655 (line in Coconut source)
        if _coconut.isinstance(item, XMLItem):  #657 (line in Coconut source)
            _coconut_case_i_32 = _coconut.data_fields_tuple(_coconut.fields_of(XMLItem)(item))[0]  #657 (line in Coconut source)
            return _set_in_item("content", html, _coconut_case_i_32)  #657 (line in Coconut source)


        raise _coconut.NotImplementedError  #645 (line in Coconut source)
else:  #645 (line in Coconut source)
    @_coconut_tco  #645 (line in Coconut source)
    @_coconut_match_params('2 html, item', {"html": 'str', "item": 'Item', "return": 'Item'})  #645 (line in Coconut source)
    def withItemContent(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #645 (line in Coconut source)
        """
    withItemContent :: ItemSetter Text
    -- all of the item, as HTML (this isn't in Haskell's module)
    """  #645 (line in Coconut source)

        _coconut_match_check_26 = False  # type: _coconut.bool  #645 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #645 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #645 (line in Coconut source)
        if not _coconut_match_check_26:  #651 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("html" not in _coconut_match_kwargs):  #651 (line in Coconut source)
                _coconut_match_set_name_html = _coconut_match_args[0]  #651 (line in Coconut source)
                _coconut_match_temp_218 = _coconut_match_args[1]  #651 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_218, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #651 (line in Coconut source)
                    _coconut_match_temp_219 = _coconut_match_fields(_coconut_match_temp_218, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #651 (line in Coconut source)
                    if _coconut_match_temp_219 is not None:  #651 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_219[0]  #651 (line in Coconut source)
                        if not _coconut_match_kwargs:  #651 (line in Coconut source)
                            _coconut_match_check_26 = True  #651 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_219 is None:  #651 (line in Coconut source)
                        _coconut_match_check_26 = None  #651 (line in Coconut source)
                        _coconut_match_left_out_26 = (_coconut_match_temp_218, AtomItem, 'AtomItem', 1, ())  #651 (line in Coconut source)
            if _coconut_match_check_26:  #651 (line in Coconut source)
                html = _coconut_match_set_name_html  #651 (line in Coconut source)
                e = _coconut_match_set_name_e  #651 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(e._replace(entryContent=Just(HTMLContent(html))))  #651 (line in Coconut source)

        if not _coconut_match_check_26:  #652 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("html" not in _coconut_match_kwargs):  #652 (line in Coconut source)
                _coconut_match_set_name_html = _coconut_match_args[0]  #652 (line in Coconut source)
                _coconut_match_temp_220 = _coconut_match_args[1]  #652 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_220, RSSItem if TYPE_CHECKING or _coconut_type(RSSItem) is _coconut_type else _coconut_checkable(RSSItem)):  #652 (line in Coconut source)
                    _coconut_match_temp_221 = _coconut_match_fields(_coconut_match_temp_220, RSSItem, 'RSSItem', 1)  # type: _coconut_matched_fields  #652 (line in Coconut source)
                    if _coconut_match_temp_221 is not None:  #652 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_221[0]  #652 (line in Coconut source)
                        if not _coconut_match_kwargs:  #652 (line in Coconut source)
                            _coconut_match_check_26 = True  #652 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_221 is None:  #652 (line in Coconut source)
                        _coconut_match_check_26 = None  #652 (line in Coconut source)
                        _coconut_match_left_out_26 = (_coconut_match_temp_220, RSSItem, 'RSSItem', 1, ())  #652 (line in Coconut source)
            if _coconut_match_check_26:  #652 (line in Coconut source)
                html = _coconut_match_set_name_html  #652 (line in Coconut source)
                i = _coconut_match_set_name_i  #652 (line in Coconut source)

                return _coconut_tail_call_of(RSSItem)(i._replace(rssItemContent=Just(html)))  #652 (line in Coconut source)

        if not _coconut_match_check_26:  #653 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("html" not in _coconut_match_kwargs):  #653 (line in Coconut source)
                _coconut_match_set_name_html = _coconut_match_args[0]  #653 (line in Coconut source)
                _coconut_match_temp_222 = _coconut_match_args[1]  #653 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_222, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #653 (line in Coconut source)
                    _coconut_match_temp_223 = _coconut_match_fields(_coconut_match_temp_222, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #653 (line in Coconut source)
                    if _coconut_match_temp_223 is not None:  #653 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_223[0]  #653 (line in Coconut source)
                        if not _coconut_match_kwargs:  #653 (line in Coconut source)
                            _coconut_match_check_26 = True  #653 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_223 is None:  #653 (line in Coconut source)
                        _coconut_match_check_26 = None  #653 (line in Coconut source)
                        _coconut_match_left_out_26 = (_coconut_match_temp_222, RSS1Item, 'RSS1Item', 1, ())  #653 (line in Coconut source)
            if _coconut_match_check_26:  #653 (line in Coconut source)
                html = _coconut_match_set_name_html  #653 (line in Coconut source)
                i = _coconut_match_set_name_i  #653 (line in Coconut source)

                return _coconut_tail_call_of(RSS1Item)(i._replace(itemOther=[  #653 (line in Coconut source)
                    leaf(conName("encoded"), html),  #654 (line in Coconut source)
                    *(e for e in i.itemOther if e.elementName != conName("encoded"))]))  #655 (line in Coconut source)

        if not _coconut_match_check_26:  #657 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("html" not in _coconut_match_kwargs):  #657 (line in Coconut source)
                _coconut_match_set_name_html = _coconut_match_args[0]  #657 (line in Coconut source)
                _coconut_match_temp_224 = _coconut_match_args[1]  #657 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_224, XMLItem if TYPE_CHECKING or _coconut_type(XMLItem) is _coconut_type else _coconut_checkable(XMLItem)):  #657 (line in Coconut source)
                    _coconut_match_temp_225 = _coconut_match_fields(_coconut_match_temp_224, XMLItem, 'XMLItem', 1)  # type: _coconut_matched_fields  #657 (line in Coconut source)
                    if _coconut_match_temp_225 is not None:  #657 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_225[0]  #657 (line in Coconut source)
                        if not _coconut_match_kwargs:  #657 (line in Coconut source)
                            _coconut_match_check_26 = True  #657 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_225 is None:  #657 (line in Coconut source)
                        _coconut_match_check_26 = None  #657 (line in Coconut source)
                        _coconut_match_left_out_26 = (_coconut_match_temp_224, XMLItem, 'XMLItem', 1, ())  #657 (line in Coconut source)
            if _coconut_match_check_26:  #657 (line in Coconut source)
                html = _coconut_match_set_name_html  #657 (line in Coconut source)
                i = _coconut_match_set_name_i  #657 (line in Coconut source)

                return _coconut_tail_call_of(_set_in_item)("content", html, i)  #657 (line in Coconut source)



        if not _coconut_match_check_26:  #645 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemContent', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_26 is None and _coconut_match_left_out_26)  #645 (line in Coconut source)




if TYPE_CHECKING:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    def withItemRights(rights: str, item: Item) -> Item:  #660 (line in Coconut source)
        """
    withItemRights :: ItemSetter Text
    -- which only Atom and RSS 1.0 have a place for
    """  #660 (line in Coconut source)

        _coconut_case_fields_110 = _coconut_match_fields(None, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #666 (line in Coconut source)
        _coconut_case_fields_111 = _coconut_match_fields(None, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #669 (line in Coconut source)
        if _coconut.isinstance(item, AtomItem):  #666 (line in Coconut source)
            e = _coconut.data_fields_tuple(_coconut.fields_of(AtomItem)(item))[0]  #666 (line in Coconut source)
            return AtomItem(  #666 (line in Coconut source)
                e._replace(entryRights=Just(TextString(rights))))  #667 (line in Coconut source)
        if _coconut.isinstance(item, RSS1Item):  #669 (line in Coconut source)
            i = _coconut.data_fields_tuple(_coconut.fields_of(RSS1Item)(item))[0]  #669 (line in Coconut source)
            return _item_dc(i, DC_Rights(), rights)  #669 (line in Coconut source)
        return item  #670 (line in Coconut source)


else:  #660 (line in Coconut source)
    @_coconut_tco  #660 (line in Coconut source)
    @_coconut_match_params('0 rights, item', {"rights": 'str', "item": 'Item', "return": 'Item'})  #660 (line in Coconut source)
    def withItemRights(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #660 (line in Coconut source)
        """
    withItemRights :: ItemSetter Text
    -- which only Atom and RSS 1.0 have a place for
    """  #660 (line in Coconut source)

        _coconut_match_check_27 = False  # type: _coconut.bool  #660 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #660 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #660 (line in Coconut source)
        if not _coconut_match_check_27:  #666 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rights" not in _coconut_match_kwargs):  #666 (line in Coconut source)
                _coconut_match_set_name_rights = _coconut_match_args[0]  #666 (line in Coconut source)
                _coconut_match_temp_226 = _coconut_match_args[1]  #666 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_226, AtomItem if TYPE_CHECKING or _coconut_type(AtomItem) is _coconut_type else _coconut_checkable(AtomItem)):  #666 (line in Coconut source)
                    _coconut_match_temp_227 = _coconut_match_fields(_coconut_match_temp_226, AtomItem, 'AtomItem', 1)  # type: _coconut_matched_fields  #666 (line in Coconut source)
                    if _coconut_match_temp_227 is not None:  #666 (line in Coconut source)
                        _coconut_match_set_name_e = _coconut_match_temp_227[0]  #666 (line in Coconut source)
                        if not _coconut_match_kwargs:  #666 (line in Coconut source)
                            _coconut_match_check_27 = True  #666 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_227 is None:  #666 (line in Coconut source)
                        _coconut_match_check_27 = None  #666 (line in Coconut source)
                        _coconut_match_left_out_27 = (_coconut_match_temp_226, AtomItem, 'AtomItem', 1, ())  #666 (line in Coconut source)
            if _coconut_match_check_27:  #666 (line in Coconut source)
                rights = _coconut_match_set_name_rights  #666 (line in Coconut source)
                e = _coconut_match_set_name_e  #666 (line in Coconut source)

                return _coconut_tail_call_of(AtomItem)(  #666 (line in Coconut source)
                    e._replace(entryRights=Just(TextString(rights))))  #667 (line in Coconut source)

        if not _coconut_match_check_27:  #669 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rights" not in _coconut_match_kwargs):  #669 (line in Coconut source)
                _coconut_match_set_name_rights = _coconut_match_args[0]  #669 (line in Coconut source)
                _coconut_match_temp_228 = _coconut_match_args[1]  #669 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_228, RSS1Item if TYPE_CHECKING or _coconut_type(RSS1Item) is _coconut_type else _coconut_checkable(RSS1Item)):  #669 (line in Coconut source)
                    _coconut_match_temp_229 = _coconut_match_fields(_coconut_match_temp_228, RSS1Item, 'RSS1Item', 1)  # type: _coconut_matched_fields  #669 (line in Coconut source)
                    if _coconut_match_temp_229 is not None:  #669 (line in Coconut source)
                        _coconut_match_set_name_i = _coconut_match_temp_229[0]  #669 (line in Coconut source)
                        if not _coconut_match_kwargs:  #669 (line in Coconut source)
                            _coconut_match_check_27 = True  #669 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_229 is None:  #669 (line in Coconut source)
                        _coconut_match_check_27 = None  #669 (line in Coconut source)
                        _coconut_match_left_out_27 = (_coconut_match_temp_228, RSS1Item, 'RSS1Item', 1, ())  #669 (line in Coconut source)
            if _coconut_match_check_27:  #669 (line in Coconut source)
                rights = _coconut_match_set_name_rights  #669 (line in Coconut source)
                i = _coconut_match_set_name_i  #669 (line in Coconut source)

                return _coconut_tail_call_of(_item_dc)(i, DC_Rights(), rights)  #669 (line in Coconut source)

        if not _coconut_match_check_27:  #670 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("item" in _coconut_match_kwargs)):  #670 (line in Coconut source)
                _coconut_match_temp_230 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("item")  #670 (line in Coconut source)
                _coconut_match_set_name_item = _coconut_match_temp_230  #670 (line in Coconut source)
                if not _coconut_match_kwargs:  #670 (line in Coconut source)
                    _coconut_match_check_27 = True  #670 (line in Coconut source)
            if _coconut_match_check_27:  #670 (line in Coconut source)
                item = _coconut_match_set_name_item  #670 (line in Coconut source)

                return item  #670 (line in Coconut source)



        if not _coconut_match_check_27:  #660 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def withItemRights', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_27 is None and _coconut_match_left_out_27)  #660 (line in Coconut source)




__all__ = [  #673 (line in Coconut source)
    "newFeed",  #674 (line in Coconut source)
    "feedFromRSS",  #675 (line in Coconut source)
    "feedFromAtom",  #676 (line in Coconut source)
    "feedFromRDF",  #677 (line in Coconut source)
    "feedFromXML",  #678 (line in Coconut source)
    "getFeedKind",  #679 (line in Coconut source)
    "FeedSetter",  #680 (line in Coconut source)
    "addItem",  #681 (line in Coconut source)
    "withFeedTitle",  #682 (line in Coconut source)
    "withFeedHome",  #683 (line in Coconut source)
    "withFeedHTML",  #684 (line in Coconut source)
    "withFeedDescription",  #685 (line in Coconut source)
    "withFeedPubDate",  #686 (line in Coconut source)
    "withFeedLastUpdate",  #687 (line in Coconut source)
    "withFeedDate",  #688 (line in Coconut source)
    "withFeedLogoLink",  #689 (line in Coconut source)
    "withFeedLanguage",  #690 (line in Coconut source)
    "withFeedCategories",  #691 (line in Coconut source)
    "withFeedGenerator",  #692 (line in Coconut source)
    "withFeedItems",  #693 (line in Coconut source)
    "newItem",  #694 (line in Coconut source)
    "getItemKind",  #695 (line in Coconut source)
    "atomEntryToItem",  #696 (line in Coconut source)
    "rssItemToItem",  #697 (line in Coconut source)
    "rdfItemToItem",  #698 (line in Coconut source)
    "ItemSetter",  #699 (line in Coconut source)
    "withItemTitle",  #700 (line in Coconut source)
    "withItemLink",  #701 (line in Coconut source)
    "withItemPubDate",  #702 (line in Coconut source)
    "withItemDate",  #703 (line in Coconut source)
    "withItemAuthor",  #704 (line in Coconut source)
    "withItemCommentLink",  #705 (line in Coconut source)
    "withItemEnclosure",  #706 (line in Coconut source)
    "withItemFeedLink",  #707 (line in Coconut source)
    "withItemId",  #708 (line in Coconut source)
    "withItemCategories",  #709 (line in Coconut source)
    "withItemDescription",  #710 (line in Coconut source)
    "withItemContent",  #711 (line in Coconut source)
    "withItemRights"]  #712 (line in Coconut source)
