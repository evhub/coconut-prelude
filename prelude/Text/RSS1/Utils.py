#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1a7744ff

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../prelude-source/Text/RSS1/Utils.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.RSS1.Utils (the feed package): the namespaces that an RSS 1.0 feed's names are in,
and finding elements by them.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.feeds import findChild  #8 (line in Coconut source)
from prelude.base.feeds import findChildren  #8 (line in Coconut source)
from prelude.base.feeds import otherAttrs  #8 (line in Coconut source)
from prelude.base.feeds import strContent  #8 (line in Coconut source)
from prelude.base.types import Just  #9 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Data.Maybe import catMaybes  #10 (line in Coconut source)
from prelude.Data.XML.Types import Attributes  #11 (line in Coconut source)
from prelude.Data.XML.Types import attributeText  #11 (line in Coconut source)
from prelude.Data.XML.Types import Element  #11 (line in Coconut source)
from prelude.Data.XML.Types import elementChildren  #11 (line in Coconut source)
from prelude.Data.XML.Types import Name  #11 (line in Coconut source)
from prelude.Text.DublinCore.Types import dc_element_names  #18 (line in Coconut source)

#: rss10NS :: Text
rss10NS: str = "http://purl.org/rss/1.0/"  #21 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #21 (line in Coconut source)
#: rdfPrefix, rdfNS :: Text
rdfPrefix: str = "rdf"  #23 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #23 (line in Coconut source)
rdfNS: str = "http://www.w3.org/1999/02/22-rdf-syntax-ns#"  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)
#: synPrefix, synNS :: Text
#: -- how often a feed changes
synPrefix: str = "sy"  #27 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #27 (line in Coconut source)
synNS: str = "http://purl.org/rss/1.0/modules/syndication/"  #28 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #28 (line in Coconut source)
#: taxPrefix, taxNS :: Text
#: -- topics
taxPrefix: str = "taxo"  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)
taxNS: str = "http://purl.org/rss/1.0/modules/taxonomy/"  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
#: conPrefix, conNS :: Text
#: -- an item's content
conPrefix: str = "content"  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
conNS: str = "http://purl.org/rss/1.0/modules/content/"  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
#: dcPrefix, dcNS :: Text
#: -- Dublin Core
dcPrefix: str = "dc"  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
dcNS: str = "http://purl.org/dc/elements/1.1/"  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)

if TYPE_CHECKING:  #42 (line in Coconut source)
    _MaybeNS = _coconut.TypeAliasType("_MaybeNS", '(_coconut.typing.Tuple[Maybe[str], Maybe[str]])')  # type: _coconut.typing.TypeAlias  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _MaybeNS = _coconut_type_alias('_MaybeNS', '(_coconut.typing.Tuple[Maybe[str], Maybe[str]])', _coconut.globals())  #42 (line in Coconut source)



@_coconut_tco  #45 (line in Coconut source)
def qualName(ns: _MaybeNS, name: str) -> Name:  #45 (line in Coconut source)
    """
    qualName :: (Maybe Text, Maybe Text) -> Text -> Name
    -- in a (namespace, prefix)
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name, *ns)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(qualName)  #45 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def qualName_(ns: (_coconut.typing.Tuple[str, str]), name: str) -> Name:  #53 (line in Coconut source)
    """
    qualName' :: (Text, Text) -> Text -> Name
    """  #56 (line in Coconut source)
    return _coconut_tail_call_of(Name)(name, Just(ns[0]), Just(ns[1]))  #57 (line in Coconut source)


#: rdfName :: Text -> Name
if not TYPE_CHECKING: _coconut_lazy_annotate_def(qualName_)  #53 (line in Coconut source)


rdfName: _coconut.typing.Callable[[str], Name] = _coconut_partial(qualName_, (rdfNS, rdfPrefix))  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
#: rssName :: Text -> Name
rssName: _coconut.typing.Callable[[str], Name] = _coconut_partial(qualName, (Just(rss10NS), nothing))  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
#: synName :: Text -> Name
synName: _coconut.typing.Callable[[str], Name] = _coconut_partial(qualName_, (synNS, synPrefix))  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
#: taxName :: Text -> Name
taxName: _coconut.typing.Callable[[str], Name] = _coconut_partial(qualName_, (taxNS, taxPrefix))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
#: conName :: Text -> Name
conName: _coconut.typing.Callable[[str], Name] = _coconut_partial(qualName_, (conNS, conPrefix))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
#: dcName :: Text -> Name
dcName: _coconut.typing.Callable[[str], Name] = _coconut_partial(qualName_, (dcNS, dcPrefix))  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def pQNodes(name: Name, element: Element) -> _coconut.typing.Sequence[Element]:  #74 (line in Coconut source)
    """
    pQNodes :: Name -> Element -> [Element]
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(findChildren)(name, element)  #78 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pQNodes)  #74 (line in Coconut source)


@_coconut_tco  #81 (line in Coconut source)
def pNode(name: str, element: Element) -> Maybe[Element]:  #81 (line in Coconut source)
    """
    pNode :: Text -> Element -> Maybe Element
    -- the first child with a name in RSS's namespace
    """  #85 (line in Coconut source)
    return _coconut_tail_call_of(findChild)(rssName(name), element)  #86 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pNode)  #81 (line in Coconut source)


@_coconut_tco  #89 (line in Coconut source)
def pQNode(name: Name, element: Element) -> Maybe[Element]:  #89 (line in Coconut source)
    """
    pQNode :: Name -> Element -> Maybe Element
    """  #92 (line in Coconut source)
    return _coconut_tail_call_of(findChild)(name, element)  #93 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pQNode)  #89 (line in Coconut source)


@_coconut_tco  #96 (line in Coconut source)
def pLeaf(name: str, element: Element) -> Maybe[str]:  #96 (line in Coconut source)
    """
    pLeaf :: Text -> Element -> Maybe Text
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(pNode(name, element).__fmap__)(strContent)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pLeaf)  #96 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def pQLeaf(ns: (_coconut.typing.Tuple[str, Maybe[str]]), name: str, element: Element) -> Maybe[str]:  #103 (line in Coconut source)
    """
    pQLeaf :: (Text, Maybe Text) -> Text -> Element -> Maybe Text
    """  #106 (line in Coconut source)
    return _coconut_tail_call_of(findChild(Name(name, Just(ns[0]), ns[1]), element).__fmap__)(strContent)  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pQLeaf)  #103 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def pQLeaf_(ns: (_coconut.typing.Tuple[str, str]), name: str, element: Element) -> Maybe[str]:  #110 (line in Coconut source)
    """
    pQLeaf' :: (Text, Text) -> Text -> Element -> Maybe Text
    """  #113 (line in Coconut source)
    return _coconut_tail_call_of(findChild(qualName_(ns, name), element).__fmap__)(strContent)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pQLeaf_)  #110 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def pAttr(ns: _MaybeNS, name: str, element: Element) -> Maybe[str]:  #117 (line in Coconut source)
    """
    pAttr :: (Maybe Text, Maybe Text) -> Text -> Element -> Maybe Text
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(attributeText)(qualName(ns, name), element)  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pAttr)  #117 (line in Coconut source)


@_coconut_tco  #124 (line in Coconut source)
def pAttr_(ns: (_coconut.typing.Tuple[str, str]), name: str, element: Element) -> Maybe[str]:  #124 (line in Coconut source)
    """
    pAttr' :: (Text, Text) -> Text -> Element -> Maybe Text
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of(attributeText)(qualName_(ns, name), element)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pAttr_)  #124 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #131 (line in Coconut source)

def pMany(  #131 (line in Coconut source)
    ns: _MaybeNS,  #132 (line in Coconut source)
    name: str,  #133 (line in Coconut source)
    func: _coconut.typing.Callable[[Element], Maybe[_coconut_typevar_A_0]],  #134 (line in Coconut source)
    element: Element) -> _coconut.typing.Sequence[_coconut_typevar_A_0]:  #135 (line in Coconut source)
    """
    pMany :: (Maybe Text, Maybe Text) -> Text -> (Element -> Maybe a) -> Element -> [a]
    """  #139 (line in Coconut source)
    return tuple(catMaybes(map(func, findChildren(qualName(ns, name), element))))  #140 (line in Coconut source)


#: children :: Element -> [Element]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(pMany)  #131 (line in Coconut source)


children: _coconut.typing.Callable[[Element], _coconut.typing.Sequence[Element]] = elementChildren  #144 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #144 (line in Coconut source)

#: known_rss_elts :: [Name]
known_rss_elts: _coconut.typing.Sequence[Name] = [*map(rssName, ["channel", "item", "image", "textinput"]),]  #147 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #147 (line in Coconut source)
#: known_syn_elts :: [Name]
known_syn_elts: _coconut.typing.Sequence[Name] = [  #149 (line in Coconut source)
    *map(synName, ["updateBase", "updateFrequency", "updatePeriod"]),]  #150 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
#: known_dc_elts :: [Name]
known_dc_elts: _coconut.typing.Sequence[Name] = [*map(dcName, dc_element_names),]  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
#: known_tax_elts :: [Name]
known_tax_elts: _coconut.typing.Sequence[Name] = [*map(taxName, ["topic", "topics"]),]  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
#: known_con_elts :: [Name]
known_con_elts: _coconut.typing.Sequence[Name] = [*map(conName, ["items", "item", "format", "encoding"]),]  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)

_KNOWN: T.FrozenSet[Name] = frozenset([  #159 (line in Coconut source)
    *known_rss_elts,  #160 (line in Coconut source)
    *known_syn_elts,  #161 (line in Coconut source)
    *known_dc_elts,  #162 (line in Coconut source)
    *known_tax_elts,  #163 (line in Coconut source)
    *known_con_elts])  #164 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)


def removeKnownElts(element: Element, *names: str) -> _coconut.typing.Sequence[Element]:  #168 (line in Coconut source)
    """
    removeKnownElts :: Element -> [Element]
    -- the children that aren't in fields of their own; names are of others
    --  in RSS's namespace that are (Haskell's leaves those in)
    """  #173 (line in Coconut source)
    return tuple(  #174 (line in Coconut source)
        (child for child in elementChildren(element)  #175 (line in Coconut source)
        if child.elementName not in _KNOWN  #176 (line in Coconut source)
        and child.elementName.nameNamespace != Just(dcNS)  #177 (line in Coconut source)
        and child.elementName not in map(rssName, names)))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeKnownElts)  #168 (line in Coconut source)


@_coconut_tco  #182 (line in Coconut source)
def removeKnownAttrs(element: Element) -> Attributes:  #182 (line in Coconut source)
    """
    removeKnownAttrs :: Element -> [Attr]
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(otherAttrs)([rdfName("about"),], element)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeKnownAttrs)  #182 (line in Coconut source)


__all__ = [  #189 (line in Coconut source)
    "pQNodes",  #190 (line in Coconut source)
    "pNode",  #191 (line in Coconut source)
    "pQNode",  #192 (line in Coconut source)
    "pLeaf",  #193 (line in Coconut source)
    "pQLeaf",  #194 (line in Coconut source)
    "pQLeaf_",  #195 (line in Coconut source)
    "pAttr",  #196 (line in Coconut source)
    "pAttr_",  #197 (line in Coconut source)
    "pMany",  #198 (line in Coconut source)
    "children",  #199 (line in Coconut source)
    "qualName",  #200 (line in Coconut source)
    "qualName_",  #201 (line in Coconut source)
    "rss10NS",  #202 (line in Coconut source)
    "rdfPrefix",  #203 (line in Coconut source)
    "rdfNS",  #204 (line in Coconut source)
    "synPrefix",  #205 (line in Coconut source)
    "synNS",  #206 (line in Coconut source)
    "taxPrefix",  #207 (line in Coconut source)
    "taxNS",  #208 (line in Coconut source)
    "conPrefix",  #209 (line in Coconut source)
    "conNS",  #210 (line in Coconut source)
    "dcPrefix",  #211 (line in Coconut source)
    "dcNS",  #212 (line in Coconut source)
    "rdfName",  #213 (line in Coconut source)
    "rssName",  #214 (line in Coconut source)
    "synName",  #215 (line in Coconut source)
    "taxName",  #216 (line in Coconut source)
    "conName",  #217 (line in Coconut source)
    "dcName",  #218 (line in Coconut source)
    "known_rss_elts",  #219 (line in Coconut source)
    "known_syn_elts",  #220 (line in Coconut source)
    "known_dc_elts",  #221 (line in Coconut source)
    "known_tax_elts",  #222 (line in Coconut source)
    "known_con_elts",  #223 (line in Coconut source)
    "removeKnownElts",  #224 (line in Coconut source)
    "removeKnownAttrs"]  #225 (line in Coconut source)
