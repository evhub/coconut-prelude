#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x607813b1

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Text/Atom/Feed/Import.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Atom.Feed.Import (the feed package): Atom feeds from XML.

    elementFeed(toXMLElement(document.documentRoot))  # Just(Feed(...)), from Text.XML

Elements that a feed has and Atom doesn't are in the fields whose names end with Other.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



from prelude.base.classes import pure  #9 (line in Coconut source)
from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.feeds import allText  #11 (line in Coconut source)
from prelude.base.feeds import firstNamed  #11 (line in Coconut source)
from prelude.base.feeds import leafNamed  #11 (line in Coconut source)
from prelude.base.feeds import manyNamed  #11 (line in Coconut source)
from prelude.base.feeds import named  #11 (line in Coconut source)
from prelude.base.feeds import otherAttrs  #11 (line in Coconut source)
from prelude.base.feeds import otherElements  #11 (line in Coconut source)
from prelude.base.feeds import readInt  #11 (line in Coconut source)
from prelude.base.feeds import strContent  #11 (line in Coconut source)
from prelude.base.types import Just  #22 (line in Coconut source)
from prelude.base.types import Maybe  #22 (line in Coconut source)
from prelude.base.types import nothing  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #23 (line in Coconut source)
from prelude.Data.Maybe import listToMaybe  #23 (line in Coconut source)
from prelude.Data.XML.Types import attributeText  #24 (line in Coconut source)
from prelude.Data.XML.Types import Element  #24 (line in Coconut source)
from prelude.Data.XML.Types import elementChildren  #24 (line in Coconut source)
from prelude.Data.XML.Types import Name  #24 (line in Coconut source)
from prelude.Text.Atom.Feed import Category  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import Entry  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import EntryContent  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import ExternalContent  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import Feed  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import Generator  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import HTMLContent  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import HTMLString  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import InReplyTo  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import InReplyTotal  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import Link  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import MixedContent  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import Person  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import PlainContent  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import Source  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import TextContent  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import TextString  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import XHTMLContent  #25 (line in Coconut source)
from prelude.Text.Atom.Feed import XHTMLString  #25 (line in Coconut source)
from prelude.Text.Atom.Feed.Export import atomName  #46 (line in Coconut source)
from prelude.Text.Atom.Feed.Export import atomThreadName  #46 (line in Coconut source)


# Finding elements by their names in Atom's namespace:


@_coconut_tco  #52 (line in Coconut source)
def pNodes(name: str, elements: _coconut.typing.Sequence[Element]) -> _coconut.typing.Sequence[Element]:  #52 (line in Coconut source)
    """
    pNodes :: Text -> [Element] -> [Element]
    """  #55 (line in Coconut source)
    return _coconut_tail_call_of(named)(atomName(name), elements)  #56 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pNodes)  #52 (line in Coconut source)


@_coconut_tco  #59 (line in Coconut source)
def pQNodes(name: Name, elements: _coconut.typing.Sequence[Element]) -> _coconut.typing.Sequence[Element]:  #59 (line in Coconut source)
    """
    pQNodes :: Name -> [Element] -> [Element]
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(named)(name, elements)  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pQNodes)  #59 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def pNode(name: str, elements: _coconut.typing.Sequence[Element]) -> Maybe[Element]:  #66 (line in Coconut source)
    """
    pNode :: Text -> [Element] -> Maybe Element
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(firstNamed)(atomName(name), elements)  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pNode)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def pQNode(name: Name, elements: _coconut.typing.Sequence[Element]) -> Maybe[Element]:  #73 (line in Coconut source)
    """
    pQNode :: Name -> [Element] -> Maybe Element
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(firstNamed)(name, elements)  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pQNode)  #73 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def pLeaf(name: str, elements: _coconut.typing.Sequence[Element]) -> Maybe[str]:  #80 (line in Coconut source)
    """
    pLeaf :: Text -> [Element] -> Maybe Text
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(leafNamed)(atomName(name), elements)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pLeaf)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def pQLeaf(name: Name, elements: _coconut.typing.Sequence[Element]) -> Maybe[str]:  #87 (line in Coconut source)
    """
    pQLeaf :: Name -> [Element] -> Maybe Text
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(leafNamed)(name, elements)  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pQLeaf)  #87 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def pAttr(name: str, element: Element) -> Maybe[str]:  #94 (line in Coconut source)
    """
    pAttr :: Text -> Element -> Maybe Text
    -- an attribute without a namespace, or with Atom's
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of(listToMaybe)(pAttrs(name, element))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pAttr)  #94 (line in Coconut source)


def pAttrs(name: str, element: Element) -> _coconut.typing.Sequence[str]:  #102 (line in Coconut source)
    """
    pAttrs :: Text -> Element -> [Text]
    """  #105 (line in Coconut source)
    return [  #106 (line in Coconut source)
        fromMaybe("", attributeText(key, element))  #107 (line in Coconut source)
        for key, _ in element.elementAttributes  #108 (line in Coconut source)
        if key in (name, atomName(name))]  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pAttrs)  #102 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def pQAttr(name: Name, element: Element) -> Maybe[str]:  #113 (line in Coconut source)
    """
    pQAttr :: Name -> Element -> Maybe Text
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(attributeText)(name, element)  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pQAttr)  #113 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #120 (line in Coconut source)

@_coconut_tco  #123 (line in Coconut source)
def pMany(name: str, func: _coconut.typing.Callable[[Element], Maybe[_coconut_typevar_A_0]], elements: _coconut.typing.Sequence[Element]) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #120 (line in Coconut source)
    """
    pMany :: Text -> (Element -> Maybe a) -> [Element] -> [a]
    """  #123 (line in Coconut source)
    return _coconut_tail_call_of(manyNamed)(atomName(name), func, elements)  #124 (line in Coconut source)


#: children :: Element -> [Element]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(pMany)  #120 (line in Coconut source)


children: _coconut.typing.Callable[[Element], _coconut.typing.Sequence[Element]] = elementChildren  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)


# Feeds:


_PERSON = ("name", "uri", "email")  #134 (line in Coconut source)
_SOURCE = (  #135 (line in Coconut source)
    "author",  #136 (line in Coconut source)
    "category",  #137 (line in Coconut source)
    "generator",  #138 (line in Coconut source)
    "icon",  #139 (line in Coconut source)
    "id",  #140 (line in Coconut source)
    "link",  #141 (line in Coconut source)
    "logo",  #142 (line in Coconut source)
    "rights",  #143 (line in Coconut source)
    "subtitle",  #144 (line in Coconut source)
    "title",  #145 (line in Coconut source)
    "updated")  #146 (line in Coconut source)
_FEED = (*_SOURCE, "contributor", "entry")  #148 (line in Coconut source)
_ENTRY = (  #149 (line in Coconut source)
    "id",  #150 (line in Coconut source)
    "title",  #151 (line in Coconut source)
    "updated",  #152 (line in Coconut source)
    "author",  #153 (line in Coconut source)
    "category",  #154 (line in Coconut source)
    "content",  #155 (line in Coconut source)
    "contributor",  #156 (line in Coconut source)
    "link",  #157 (line in Coconut source)
    "published",  #158 (line in Coconut source)
    "rights",  #159 (line in Coconut source)
    "source",  #160 (line in Coconut source)
    "summary")  #161 (line in Coconut source)
_REPLY = ("in-reply-to", "reply-to", "total")  #163 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def _others(names: _coconut.typing.Iterable[str], elements: _coconut.typing.Sequence[Element]) -> _coconut.typing.Sequence[Element]:  #166 (line in Coconut source)
    return _coconut_tail_call_of(otherElements)(  #166 (line in Coconut source)
        map(atomName, names), elements)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_others)  #166 (line in Coconut source)


@do  #171 (line in Coconut source)
@_coconut_lazy_annotated  #172 (line in Coconut source)
async def elementFeed(element: Element) -> Maybe[Feed]:  #172 (line in Coconut source)
    """
    elementFeed :: Element -> Maybe Feed
    """  #175 (line in Coconut source)
    if element.elementName != atomName("feed"):  #176 (line in Coconut source)
        return nothing  #177 (line in Coconut source)
    es = children(element)  #178 (line in Coconut source)
    uri = await pLeaf("id", es)  #179 (line in Coconut source)
    updated = await pLeaf("updated", es)  #180 (line in Coconut source)
    return pure(Feed(  #181 (line in Coconut source)
        feedId=uri,  #182 (line in Coconut source)
        feedTitle=fromMaybe(TextString("<no-title>"), pTextContent("title", es)),  #183 (line in Coconut source)
        feedUpdated=updated,  #184 (line in Coconut source)
        feedAuthors=pMany("author", pPerson, es),  #185 (line in Coconut source)
        feedCategories=pMany("category", pCategory, es),  #186 (line in Coconut source)
        feedContributors=pMany("contributor", pPerson, es),  #187 (line in Coconut source)
        feedGenerator=pNode("generator", es).__fmap__(pGenerator),  #188 (line in Coconut source)
        feedIcon=pLeaf("icon", es),  #189 (line in Coconut source)
        feedLinks=pMany("link", pLink, es),  #190 (line in Coconut source)
        feedLogo=pLeaf("logo", es),  #191 (line in Coconut source)
        feedRights=pTextContent("rights", es),  #192 (line in Coconut source)
        feedSubtitle=pTextContent("subtitle", es),  #193 (line in Coconut source)
        feedEntries=pMany("entry", pEntry, es),  #194 (line in Coconut source)
        feedAttrs=tuple(element.elementAttributes),  #195 (line in Coconut source)
        feedOther=_others(_FEED, es)))  #196 (line in Coconut source)



@_coconut_tco  #200 (line in Coconut source)
def _type_of(element: Element) -> str:  #200 (line in Coconut source)
    return _coconut_tail_call_of(fromMaybe)("text", pAttr("type", element))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_type_of)  #200 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def _text_content(element: Element) -> Maybe[TextContent]:  #203 (line in Coconut source)
    _coconut_case_match_to_0 = (_type_of(element), children(element))  #204 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #205 (line in Coconut source)
    if not TYPE_CHECKING:  #205 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #205 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #205 (line in Coconut source)
        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #205 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #205 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "text"):  #205 (line in Coconut source)
            _coconut_case_match_check_0 = True  #205 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #205 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ("text", _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #205 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #205 (line in Coconut source)
        return _coconut_tail_call_of(Just)(TextString(strContent(element)))  #205 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #206 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #206 (line in Coconut source)
            if TYPE_CHECKING:  #206 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #206 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #206 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "html"):  #206 (line in Coconut source)
                _coconut_case_match_check_0 = True  #206 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #206 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ("html", _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #206 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #206 (line in Coconut source)
            return _coconut_tail_call_of(Just)(HTMLString(strContent(element)))  #206 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #207 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #207 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #207 (line in Coconut source)
                _coconut_match_set_name_child = _coconut.unmatched  #207 (line in Coconut source)
                child = _coconut.unmatched  #207 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "xhtml"):  #207 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_case_match_to_0[1]  #207 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 1):  #207 (line in Coconut source)
                    _coconut_match_set_name_child = _coconut_match_temp_0[0]  #207 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #207 (line in Coconut source)
            if _coconut_case_match_check_0:  #207 (line in Coconut source)
                child = _coconut_match_set_name_child  #207 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #207 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ("xhtml", [child])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #207 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #207 (line in Coconut source)
            return _coconut_tail_call_of(Just)(XHTMLString(child))  #207 (line in Coconut source)
    return nothing  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_text_content)  #203 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def pTextContent(name: str, elements: _coconut.typing.Sequence[Element]) -> Maybe[TextContent]:  #211 (line in Coconut source)
    """
    pTextContent :: Text -> [Element] -> Maybe TextContent
    -- Nothing if it isn't there, has a type that isn't known, or is XHTML
    --  that isn't one element
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(pNode(name, elements).__bind__)(_text_content)  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pTextContent)  #211 (line in Coconut source)


@do  #220 (line in Coconut source)
@_coconut_lazy_annotated  #221 (line in Coconut source)
async def pPerson(element: Element) -> Maybe[Person]:  #221 (line in Coconut source)
    """
    pPerson :: Element -> Maybe Person
    """  #224 (line in Coconut source)
    es = children(element)  #225 (line in Coconut source)
    name = await pLeaf("name", es)  #226 (line in Coconut source)
    return pure(Person(name, pLeaf("uri", es), pLeaf("email", es), _others(_PERSON, es)))  #227 (line in Coconut source)



@do  #230 (line in Coconut source)
@_coconut_lazy_annotated  #231 (line in Coconut source)
async def pCategory(element: Element) -> Maybe[Category]:  #231 (line in Coconut source)
    """
    pCategory :: Element -> Maybe Category
    """  #234 (line in Coconut source)
    term = await pAttr("term", element)  #235 (line in Coconut source)
    return pure(Category(  #236 (line in Coconut source)
        term,  #237 (line in Coconut source)
        pAttr("scheme", element),  #238 (line in Coconut source)
        pAttr("label", element),  #239 (line in Coconut source)
        tuple(children(element))))  #240 (line in Coconut source)



@_coconut_tco  #244 (line in Coconut source)
def pGenerator(element: Element) -> Generator:  #244 (line in Coconut source)
    """
    pGenerator :: Element -> Generator
    """  #247 (line in Coconut source)
    return _coconut_tail_call_of(Generator)(  #248 (line in Coconut source)
        pAttr("uri", element).__alt__(pAttr("href", element)),  #249 (line in Coconut source)
        pAttr("version", element),  #250 (line in Coconut source)
        strContent(element))  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pGenerator)  #244 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def pSource(element: Element) -> Source:  #255 (line in Coconut source)
    """
    pSource :: Element -> Source
    """  #258 (line in Coconut source)
    es = children(element)  #259 (line in Coconut source)
    return _coconut_tail_call_of(Source)(  #260 (line in Coconut source)
        sourceAuthors=pMany("author", pPerson, es),  #261 (line in Coconut source)
        sourceCategories=pMany("category", pCategory, es),  #262 (line in Coconut source)
        sourceGenerator=pNode("generator", es).__fmap__(pGenerator),  #263 (line in Coconut source)
        sourceIcon=pLeaf("icon", es),  #264 (line in Coconut source)
        sourceId=pLeaf("id", es),  #265 (line in Coconut source)
        sourceLinks=pMany("link", pLink, es),  #266 (line in Coconut source)
        sourceLogo=pLeaf("logo", es),  #267 (line in Coconut source)
        sourceRights=pTextContent("rights", es),  #268 (line in Coconut source)
        sourceSubtitle=pTextContent("subtitle", es),  #269 (line in Coconut source)
        sourceTitle=pTextContent("title", es),  #270 (line in Coconut source)
        sourceUpdated=pLeaf("updated", es),  #271 (line in Coconut source)
        sourceOther=_others(_SOURCE, es))  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pSource)  #255 (line in Coconut source)


_LINK = ("href", "rel", "type", "hreflang", "title", "length")  #276 (line in Coconut source)


@do  #279 (line in Coconut source)
@_coconut_lazy_annotated  #280 (line in Coconut source)
async def pLink(element: Element) -> Maybe[Link]:  #280 (line in Coconut source)
    """
    pLink :: Element -> Maybe Link
    """  #283 (line in Coconut source)
    uri = await pAttr("href", element)  #284 (line in Coconut source)
    return pure(Link(  #285 (line in Coconut source)
        linkHref=uri,  #286 (line in Coconut source)
        linkRel=pAttr("rel", element).__fmap__(Right),  #287 (line in Coconut source)
        linkType=pAttr("type", element),  #288 (line in Coconut source)
        linkHrefLang=pAttr("hreflang", element),  #289 (line in Coconut source)
        linkTitle=pAttr("title", element),  #290 (line in Coconut source)
        linkLength=pAttr("length", element),  #291 (line in Coconut source)
        linkAttrs=otherAttrs([*_LINK, *map(atomName, _LINK)], element),  #292 (line in Coconut source)
        linkOther=tuple(children(element))))  #293 (line in Coconut source)



@do  #297 (line in Coconut source)
@_coconut_lazy_annotated  #298 (line in Coconut source)
async def pEntry(element: Element) -> Maybe[Entry]:  #298 (line in Coconut source)
    """
    pEntry :: Element -> Maybe Entry
    """  #301 (line in Coconut source)
    es = children(element)  #302 (line in Coconut source)
    uri = await pLeaf("id", es)  #303 (line in Coconut source)
    title = await pTextContent("title", es)  #304 (line in Coconut source)
    updated = await pLeaf("updated", es).__alt__(pLeaf("published", es))  #305 (line in Coconut source)
    return pure(Entry(  #306 (line in Coconut source)
        entryId=uri,  #307 (line in Coconut source)
        entryTitle=title,  #308 (line in Coconut source)
        entryUpdated=updated,  #309 (line in Coconut source)
        entryAuthors=pMany("author", pPerson, es),  #310 (line in Coconut source)
        entryCategories=pMany("category", pCategory, es),  #311 (line in Coconut source)
        entryContent=pNode("content", es).__bind__(pContent),  #312 (line in Coconut source)
        entryContributor=pMany("contributor", pPerson, es),  #313 (line in Coconut source)
        entryLinks=pMany("link", pLink, es),  #314 (line in Coconut source)
        entryPublished=pLeaf("published", es),  #315 (line in Coconut source)
        entryRights=pTextContent("rights", es),  #316 (line in Coconut source)
        entrySource=pNode("source", es).__fmap__(pSource),  #317 (line in Coconut source)
        entrySummary=pTextContent("summary", es),  #318 (line in Coconut source)
        entryInReplyTo=pInReplyTo(es),  #319 (line in Coconut source)
        entryInReplyTotal=pInReplyTotal(es),  #320 (line in Coconut source)
        entryAttrs=tuple(element.elementAttributes),  #321 (line in Coconut source)
        entryOther=otherElements(  #322 (line in Coconut source)
            [*map(atomName, _ENTRY), *map(atomThreadName, _REPLY)], es)))  #323 (line in Coconut source)



@_coconut_tco  #328 (line in Coconut source)
def pContent(element: Element) -> Maybe[EntryContent]:  #328 (line in Coconut source)
    """
    pContent :: Element -> Maybe EntryContent
    """  #331 (line in Coconut source)
    _coconut_case_match_to_1 = (pAttr("src", element), _type_of(element), children(element))  #332 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #333 (line in Coconut source)
    if not TYPE_CHECKING:  #333 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #333 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #333 (line in Coconut source)
        if TYPE_CHECKING:  #333 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #333 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #333 (line in Coconut source)
            _coconut_match_set_name_uri = _coconut.unmatched  #333 (line in Coconut source)
            uri = _coconut.unmatched  #333 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #333 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_case_match_to_1[0]  #333 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #333 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #333 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #333 (line in Coconut source)
                    _coconut_match_set_name_uri = _coconut_match_temp_2[0]  #333 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #333 (line in Coconut source)
        if _coconut_case_match_check_1:  #333 (line in Coconut source)
            uri = _coconut_match_set_name_uri  #333 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #333 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(uri), _, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #333 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #333 (line in Coconut source)
        return _coconut_tail_call_of(Just)(ExternalContent(pAttr("type", element), uri))  #333 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #334 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #334 (line in Coconut source)
            if TYPE_CHECKING:  #334 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #334 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #334 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1], _coconut_case_match_to_1[2])  #334 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #334 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[1] == "text"):  #334 (line in Coconut source)
                _coconut_case_match_check_1 = True  #334 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #334 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, "text", _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #334 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #334 (line in Coconut source)
            return _coconut_tail_call_of(Just)(PlainContent(strContent(element)))  #334 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #335 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #335 (line in Coconut source)
            if TYPE_CHECKING:  #335 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #335 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #335 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1], _coconut_case_match_to_1[2])  #335 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #335 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[1] == "html"):  #335 (line in Coconut source)
                _coconut_case_match_check_1 = True  #335 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #335 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, "html", _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #335 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #335 (line in Coconut source)
            return _coconut_tail_call_of(Just)(HTMLContent(strContent(element)))  #335 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #336 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #336 (line in Coconut source)
            if TYPE_CHECKING:  #336 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #336 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #336 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1], _coconut_case_match_to_1[2])  #336 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #336 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[1] == "xhtml"):  #336 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_1[2]  #336 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list) or _coconut.isinstance(_coconut_match_temp_3, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_3, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_3) == 0):  #336 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #336 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_3, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_3, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_3, _coconut.str_like_types)):  #336 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, "xhtml", [])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #336 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #336 (line in Coconut source)
            return _coconut_tail_call_of(Just)(PlainContent(""))  #336 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #337 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #337 (line in Coconut source)
            if TYPE_CHECKING:  #337 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #337 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #337 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1], _coconut_case_match_to_1[2])  #337 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #337 (line in Coconut source)
                _coconut_match_set_name_child = _coconut.unmatched  #337 (line in Coconut source)
                child = _coconut.unmatched  #337 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[1] == "xhtml"):  #337 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_case_match_to_1[2]  #337 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 1):  #337 (line in Coconut source)
                    _coconut_match_set_name_child = _coconut_match_temp_4[0]  #337 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #337 (line in Coconut source)
            if _coconut_case_match_check_1:  #337 (line in Coconut source)
                child = _coconut_match_set_name_child  #337 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types) or not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #337 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, "xhtml", [child])\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #337 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #337 (line in Coconut source)
            return _coconut_tail_call_of(Just)(XHTMLContent(child))  #337 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #338 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #338 (line in Coconut source)
            if TYPE_CHECKING:  #338 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #338 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0], _coconut.unhandled_data_type(Just, 1)[0] or Just)  #338 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1], _coconut_case_match_to_1[2])  #338 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #338 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3) and (_coconut_case_match_to_1[1] == "xhtml"):  #338 (line in Coconut source)
                _coconut_case_match_check_1 = True  #338 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #338 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, "xhtml", _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #338 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #338 (line in Coconut source)
            return nothing  #338 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #339 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 3:  #339 (line in Coconut source)
            if TYPE_CHECKING:  #339 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #339 (line in Coconut source)
                assert not _coconut.isinstance(_coconut_case_match_to_1[0],  #339 (line in Coconut source)
                    _coconut.unhandled_data_type(Just, 1)[0] or Just)  #340 (line in Coconut source)
                assert _coconut_case_match_to_1[1] not in ("text", "html", "xhtml")  #339 (line in Coconut source)
                _coconut_case_match_to_1 = (_coconut_case_match_to_1[0], _coconut_case_match_to_1[1], _coconut_case_match_to_1[2])  #339 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #339 (line in Coconut source)
                _coconut_match_set_name_media_type = _coconut.unmatched  #339 (line in Coconut source)
                media_type = _coconut.unmatched  #339 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 3):  #339 (line in Coconut source)
                _coconut_match_set_name_media_type = _coconut_case_match_to_1[1]  #339 (line in Coconut source)
                _coconut_case_match_check_1 = True  #339 (line in Coconut source)
            if _coconut_case_match_check_1:  #339 (line in Coconut source)
                media_type = _coconut_match_set_name_media_type  #339 (line in Coconut source)
            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #339 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, media_type, _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #339 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #339 (line in Coconut source)
            return _coconut_tail_call_of(Just)(MixedContent(Just(media_type), tuple(element.elementNodes)))  #340 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #332 (line in Coconut source)
        if TYPE_CHECKING:  #332 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #332 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 3:  #332 (line in Coconut source)
                _coconut.match_already_handled()  #332 (line in Coconut source)
            else:  #332 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #332 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #332 (line in Coconut source)

    raise _coconut_MatchError('match (pAttr("src", element), _type_of(element), children(element)):', _coconut_case_match_to_1)  #332 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(pContent)  #328 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _in_reply_total(element: Element) -> Maybe[InReplyTotal]:  #344 (line in Coconut source)
    return _coconut_tail_call_of(readInt(allText(element)).__fmap__)(  #345 (line in Coconut source)
        lambda n: InReplyTotal(n, tuple(element.elementAttributes)))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_reply_total)  #344 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def pInReplyTotal(elements: _coconut.typing.Sequence[Element]) -> Maybe[InReplyTotal]:  #350 (line in Coconut source)
    """
    pInReplyTotal :: [Element] -> Maybe InReplyTotal
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(pQNode(atomThreadName("total"), elements).__bind__)(_in_reply_total)  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pInReplyTotal)  #350 (line in Coconut source)


_REPLY_ATTRS = ("ref", "href", "type", "source")  #357 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def _reply_attr(name: str, element: Element) -> Maybe[str]:  #360 (line in Coconut source)
    """An attribute without a namespace, as RFC 4685 says, or with one, as Haskell's has."""  #361 (line in Coconut source)
    return _coconut_tail_call_of(attributeText(name, element).__alt__)(attributeText(atomThreadName(name), element))  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_reply_attr)  #360 (line in Coconut source)


@do  #365 (line in Coconut source)
@_coconut_lazy_annotated  #366 (line in Coconut source)
async def pInReplyTo(elements: _coconut.typing.Sequence[Element]) -> Maybe[InReplyTo]:  #366 (line in Coconut source)
    """
    pInReplyTo :: [Element] -> Maybe InReplyTo
    """  #369 (line in Coconut source)
    element = await pQNode(atomThreadName("in-reply-to"), elements).__alt__(  #370 (line in Coconut source)
        pQNode(atomThreadName("reply-to"), elements))  #371 (line in Coconut source)
    ref = await _reply_attr("ref", element)  #373 (line in Coconut source)
    return pure(InReplyTo(  #374 (line in Coconut source)
        replyToRef=ref,  #375 (line in Coconut source)
        replyToHRef=_reply_attr("href", element),  #376 (line in Coconut source)
        replyToType=_reply_attr("type", element),  #377 (line in Coconut source)
        replyToSource=_reply_attr("source", element),  #378 (line in Coconut source)
        replyToOther=otherAttrs(  #379 (line in Coconut source)
            [*_REPLY_ATTRS, *map(atomThreadName, _REPLY_ATTRS)], element),  #380 (line in Coconut source)
        replyToContent=tuple(element.elementNodes)))  #382 (line in Coconut source)



__all__ = [  #386 (line in Coconut source)
    "pNodes",  #387 (line in Coconut source)
    "pQNodes",  #388 (line in Coconut source)
    "pNode",  #389 (line in Coconut source)
    "pQNode",  #390 (line in Coconut source)
    "pLeaf",  #391 (line in Coconut source)
    "pQLeaf",  #392 (line in Coconut source)
    "pAttr",  #393 (line in Coconut source)
    "pAttrs",  #394 (line in Coconut source)
    "pQAttr",  #395 (line in Coconut source)
    "pMany",  #396 (line in Coconut source)
    "children",  #397 (line in Coconut source)
    "elementFeed",  #398 (line in Coconut source)
    "pTextContent",  #399 (line in Coconut source)
    "pPerson",  #400 (line in Coconut source)
    "pCategory",  #401 (line in Coconut source)
    "pGenerator",  #402 (line in Coconut source)
    "pSource",  #403 (line in Coconut source)
    "pLink",  #404 (line in Coconut source)
    "pEntry",  #405 (line in Coconut source)
    "pContent",  #406 (line in Coconut source)
    "pInReplyTotal",  #407 (line in Coconut source)
    "pInReplyTo"]  #408 (line in Coconut source)
