#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4d444ef6

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Text/XML/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.XML (the xml-conduit package): whole XML documents, as trees.

    document = parseText_(ParseSettings(), '<a href="/?x=1&amp;y=2">1 &lt; <b>2</b></a>')
    document.documentRoot.elementAttributes["href"] == "/?x=1&y=2"
    renderText(RenderSettings(), Document(Prologue(), Element("p", {"class": "x"}, ["Hi, ", Element("em", {}, ["you"])])))
    # '<?xml version="1.0" encoding="UTF-8"?><p class="x">Hi, <em>you</em></p>'

A name can be written as a str, "p" or "{http://www.w3.org/1999/xhtml}p", and text and
elements can be put right in an Element's nodes. To find things in a document, see
Text.XML.Cursor; for files that are too large to keep, Text.XML.Stream.Parse and
.Render; and to keep references to entities that aren't known, Text.XML.Unresolved.

Haskell's settings have a default, def; here that's ParseSettings() or
RenderSettings(), which take whatever should be different.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
            _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
            if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #18 (line in Coconut source)

from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import either  #22 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #24 (line in Coconut source)
from prelude.Data.XML.Types import Content  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import ContentEntity  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import Doctype  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import ExternalID  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import Instruction  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import MiscComment  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import MiscInstruction  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import Miscellaneous  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import Name  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import Prologue  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import PublicID  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import SystemID  # NOQA (re-exported)  #25 (line in Coconut source)
from prelude.Data.XML.Types import toName  # NOQA (re-exported)  #25 (line in Coconut source)
import prelude.Data.ByteString as _B  #41 (line in Coconut source)
import prelude.Data.XML.Types as _X  #42 (line in Coconut source)
import prelude.Text.XML.Unresolved as _U  #43 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import ParseSettings  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  # NOQA (re-exported)  #44 (line in Coconut source)
from prelude.Text.XML.Stream.Parse import decodeHtmlEntities  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Text.XML.Stream.Parse import decodeXmlEntities  # NOQA (re-exported)  #45 (line in Coconut source)
from prelude.Text.XML.Stream.Render import orderAttrs  # NOQA (re-exported)  #46 (line in Coconut source)
from prelude.Text.XML.Unresolved import _trying  #47 (line in Coconut source)
from prelude.base.deriving import deriving  #48 (line in Coconut source)
from prelude.base.deriving import Ord  #48 (line in Coconut source)
from prelude.base.deriving import Read  #48 (line in Coconut source)


class Attributes(dict[Name, str]):  #51 (line in Coconut source)
    """
    type Attributes = Map Name Text
    -- the attributes of an element, that can be looked up by strs too
    """  #55 (line in Coconut source)

    @_coconut_tco  #57 (line in Coconut source)
    def __getitem__(self, name: _coconut.typing.Union[Name, str]) -> str:  #57 (line in Coconut source)
        return _coconut_tail_call_of(dict.__getitem__)(self, T.cast(Name, name))  #57 (line in Coconut source)


    @_coconut_tco  #59 (line in Coconut source)
    def get(self, name: _coconut.typing.Union[Name, str], default: T.Any=None) -> T.Any:  #59 (line in Coconut source)
        return _coconut_tail_call_of(dict.get)(self, T.cast(Name, name), default)  #59 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #59 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

class Element(_coconut.typing.NamedTuple("Element", [("elementName", 'Name'), ("elementAttributes", 'Attributes'), ("elementNodes", '_coconut.typing.Sequence[Node]')])):  #62 (line in Coconut source)
    """
    data Element = Element {elementName :: Name, elementAttributes :: Map Name Text, elementNodes :: [Node]}
    """  #65 (line in Coconut source)

    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('elementName', 'elementAttributes', 'elementNodes')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        elementName: Name  #62 (line in Coconut source)
        elementAttributes: Attributes  #62 (line in Coconut source)
        elementNodes: _coconut.typing.Sequence[Node]  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elementName, elementAttributes, elementNodes,) = _coconut.data_field_getters(3)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)

    def __new__(  #67 (line in Coconut source)
        cls,  #68 (line in Coconut source)
        elementName: _coconut.typing.Union[Name, str],  #69 (line in Coconut source)
        elementAttributes: T.Mapping[T.Any, str]=frozendict(),  #70 (line in Coconut source)
        elementNodes: _coconut.typing.Iterable[(_coconut.typing.Union[Node, Element, str])]=(),  #71 (line in Coconut source)
        ) -> Element:  #72 (line in Coconut source)
        return makedata(cls, toName(elementName), Attributes({toName(name): value for name, value in elementAttributes.items()}), list(map(toNode, elementNodes)))  # type: ignore  #73 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elementName', 'elementAttributes', 'elementNodes'))  # type: ignore  #73 (line in Coconut source)

@deriving(Ord, Read)  #81 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Node'))  #82 (line in Coconut source)
class _coconut_union_Node(_coconut.union_base):  #82 (line in Coconut source)
    """
    data Node = NodeElement Element | NodeInstruction Instruction | NodeContent Text | NodeComment Text
    """  #85 (line in Coconut source)
    __slots__ = ()  #82 (line in Coconut source)
    if TYPE_CHECKING:  #82 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NodeElement], _coconut.typing.Type[NodeInstruction], _coconut.typing.Type[NodeContent], _coconut.typing.Type[NodeComment]], ...]]'  #82 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #82 (line in Coconut source)
    else:  #82 (line in Coconut source)
        _coconut_union_variants = ('NodeElement', 'NodeInstruction', 'NodeContent', 'NodeComment')  #82 (line in Coconut source)
class NodeElement(_coconut_union_Node, _coconut.typing.NamedTuple("NodeElement", [("element", 'Element')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('element',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        element: Element  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #86 (line in Coconut source)
class NodeInstruction(_coconut_union_Node, _coconut.typing.NamedTuple("NodeInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('instruction',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        instruction: Instruction  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #87 (line in Coconut source)
class NodeContent(_coconut_union_Node, _coconut.typing.NamedTuple("NodeContent", [("content", 'str')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('content',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        content: str  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #88 (line in Coconut source)
class NodeComment(_coconut_union_Node, _coconut.typing.NamedTuple("NodeComment", [("comment", 'str')]), _coconut.union_variant):  #89 (line in Coconut source)
    __slots__ = ()  #89 (line in Coconut source)
    _coconut_is_data = True  #89 (line in Coconut source)
    __match_args__ = ('comment',)  #89 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #89 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #89 (line in Coconut source)
    def __eq__(self, other):  #89 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #89 (line in Coconut source)
    def __hash__(self):  #89 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #89 (line in Coconut source)
    if not TYPE_CHECKING:  #89 (line in Coconut source)
        comment: str  #89 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #89 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #89 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #89 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #89 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #89 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #89 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #89 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #89 (line in Coconut source)


if TYPE_CHECKING:  #82 (line in Coconut source)
    Node = NodeElement | NodeInstruction | NodeContent | NodeComment  #82 (line in Coconut source)
else:  #82 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (NodeElement, NodeInstruction, NodeContent, NodeComment)  #82 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #82 (line in Coconut source)
    Node = _coconut_union_Node  #82 (line in Coconut source)

if TYPE_CHECKING:  #92 (line in Coconut source)
    def toNode(x: _coconut.typing.Union[Node, Element, str]) -> Node:  #92 (line in Coconut source)
        """
    toNode :: IsString Node => String -> Node
    -- a node from text, or from an element; nodes stay as they are
    """  #92 (line in Coconut source)

        if _coconut.isinstance(x, str):  #98 (line in Coconut source)
            _coconut_case_x_0 = x  #98 (line in Coconut source)
            return NodeContent(_coconut_case_x_0)  #98 (line in Coconut source)
        if _coconut.isinstance(x, Element):  #99 (line in Coconut source)
            _coconut_case_x_1 = x  #99 (line in Coconut source)
            return NodeElement(_coconut_case_x_1)  #99 (line in Coconut source)
        node = x  #100 (line in Coconut source)
        return node  #100 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Node, Element, str]', "return": 'Node'})  #92 (line in Coconut source)
    def toNode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """
    toNode :: IsString Node => String -> Node
    -- a node from text, or from an element; nodes stay as they are
    """  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)

                return NodeContent(x)  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #99 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Element):  #99 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                x = _coconut_match_set_name_x  #99 (line in Coconut source)

                return NodeElement(x)  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("node" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("node")  #100 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_2  #100 (line in Coconut source)
                if not _coconut_match_kwargs:  #100 (line in Coconut source)
                    _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                node = _coconut_match_set_name_node  #100 (line in Coconut source)

                return node  #100 (line in Coconut source)



        if _coconut_match_check_0 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toNode:', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




class Document(_coconut.typing.NamedTuple("Document", [("documentPrologue", 'Prologue'), ("documentRoot", 'Element'), ("documentEpilogue", '_coconut.typing.Sequence[Miscellaneous]')])):  #103 (line in Coconut source)
    """
    data Document = Document {documentPrologue :: Prologue, documentRoot :: Element, documentEpilogue :: [Miscellaneous]}
    """  #106 (line in Coconut source)


    __slots__ = ()  #103 (line in Coconut source)
    _coconut_is_data = True  #103 (line in Coconut source)
    __match_args__ = ('documentPrologue', 'documentRoot', 'documentEpilogue')  #103 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #103 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #103 (line in Coconut source)
    def __eq__(self, other):  #103 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #103 (line in Coconut source)
    def __hash__(self):  #103 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        documentPrologue: Prologue  #103 (line in Coconut source)
        documentRoot: Element  #103 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]  #103 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #103 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #103 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #103 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #103 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #103 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (documentPrologue, documentRoot, documentEpilogue,) = _coconut.data_field_getters(3)  #103 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #103 (line in Coconut source)
    def __new__(cls, documentPrologue: Prologue, documentRoot: Element, documentEpilogue: _coconut.typing.Sequence[Miscellaneous]=()):  #103 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (documentPrologue, documentRoot, documentEpilogue))  #103 (line in Coconut source)
    if not TYPE_CHECKING:  #103 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #103 (line in Coconut source)
        _field_defaults = {"documentEpilogue": __new__.__defaults__[0]}  #103 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('documentPrologue', 'documentRoot', 'documentEpilogue'))  #103 (line in Coconut source)

class UnresolvedEntityException(Exception):  #109 (line in Coconut source)
    """
    data UnresolvedEntityException = UnresolvedEntityException (Set Text)
    -- the names of entities that it's not known what they stand for
    """  #113 (line in Coconut source)

    def __init__(self, entities: T.FrozenSet[str]) -> None:  #115 (line in Coconut source)
        super().__init__(entities)  #116 (line in Coconut source)
        self.entities = entities  # NOQA (an exception's fields)  #117 (line in Coconut source)


    def __str__(self) -> str:  #119 (line in Coconut source)
        return f"Unresolved entities: {', '.join(sorted(self.entities))}"  #119 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #119 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #119 (line in Coconut source)

class XMLException(Exception):  #122 (line in Coconut source)
    """
    data XMLException = InvalidXMLFile FilePath SomeException
    -- what's wrong with a file
    """  #126 (line in Coconut source)

    def __init__(self, path: str, error: Exception) -> None:  #128 (line in Coconut source)
        super().__init__(path, error)  #129 (line in Coconut source)
        self.path = path  # NOQA (an exception's fields)  #130 (line in Coconut source)
        self.error = error  # NOQA (an exception's fields)  #131 (line in Coconut source)


    def __str__(self) -> str:  #133 (line in Coconut source)
        return f"Error parsing XML file {self.path}: {self.error}"  #133 (line in Coconut source)


# To and from the types that keep entities:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #133 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #133 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def toXMLDocument(document: Document) -> _X.Document:  #139 (line in Coconut source)
    """
    toXMLDocument :: Document -> X.Document
    """  #142 (line in Coconut source)
    return _coconut_tail_call_of(_to_document)(RenderSettings(), document)  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toXMLDocument)  #139 (line in Coconut source)


@_coconut_tco  #146 (line in Coconut source)
def _to_document(settings: RenderSettings, document: Document) -> _X.Document:  #146 (line in Coconut source)
    return _coconut_tail_call_of(_X.Document)(document.documentPrologue, _to_element(settings, document.documentRoot), document.documentEpilogue)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_document)  #146 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def toXMLElement(element: Element) -> _X.Element:  #150 (line in Coconut source)
    """
    toXMLElement :: Element -> X.Element
    """  #153 (line in Coconut source)
    return _coconut_tail_call_of(_to_element)(RenderSettings(), element)  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toXMLElement)  #150 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def _to_element(settings: RenderSettings, element: Element) -> _X.Element:  #157 (line in Coconut source)
    @_coconut_tco  #158 (line in Coconut source)
    def _coconut_where_make_0(element: Element, nodes: T.List[_X.Node]) -> _X.Element:  #158 (line in Coconut source)
        return _coconut_tail_call_of(_X.Element)(  #159 (line in Coconut source)
            element.elementName, [  #160 (line in Coconut source)
                (name, [ContentText(value),])  #162 (line in Coconut source)
                for name, value in settings.rsAttrOrder(element.elementName, element.elementAttributes)],  #163 (line in Coconut source)
            nodes)  #165 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_make_0, None, lambda: {"Element": lambda: Element, "T": lambda: T, "_X": lambda: _X})  #159 (line in Coconut source)


    return _coconut_tail_call_of(_U._convert)(_coconut_where_make_0, _X.NodeElement, toXMLNode, element)  #158 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_element)  #157 (line in Coconut source)


if TYPE_CHECKING:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    def toXMLNode(node: Node) -> _X.Node:  #169 (line in Coconut source)
        """
    toXMLNode :: Node -> X.Node
    """  #169 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #169 (line in Coconut source)
            if _coconut.isinstance(node, NodeElement) or _coconut.isinstance(node, NodeInstruction) or _coconut.isinstance(node, NodeContent) or _coconut.isinstance(node, NodeComment):  #169 (line in Coconut source)
                pass  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                _coconut.match_must_be_total(node)  #169 (line in Coconut source)
        if _coconut.isinstance(node, NodeElement):  #174 (line in Coconut source)
            element = node.element  #174 (line in Coconut source)
            return _X.NodeElement(toXMLElement(element))  #174 (line in Coconut source)
        if _coconut.isinstance(node, NodeInstruction):  #175 (line in Coconut source)
            instruction = node.instruction  #175 (line in Coconut source)
            return _X.NodeInstruction(instruction)  #175 (line in Coconut source)
        if _coconut.isinstance(node, NodeContent):  #176 (line in Coconut source)
            _coconut_case_text_0 = node.content  #176 (line in Coconut source)
            return _X.NodeContent(ContentText(_coconut_case_text_0))  #176 (line in Coconut source)
        if _coconut.isinstance(node, NodeComment):  #177 (line in Coconut source)
            _coconut_case_text_1 = node.comment  #177 (line in Coconut source)
            return _X.NodeComment(_coconut_case_text_1)  #177 (line in Coconut source)


        raise _coconut.NotImplementedError  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    @_coconut_tco  #169 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": '_X.Node'})  #172 (line in Coconut source)
    def toXMLNode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #169 (line in Coconut source)
        """
    toXMLNode :: Node -> X.Node
    """  #169 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #169 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #169 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #169 (line in Coconut source)
        if not _coconut_match_check_1:  #174 (line in Coconut source)
            if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, NodeElement):  #174 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, NodeElement, 'NodeElement', 1)  #174 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_4[0]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_1 = True  #174 (line in Coconut source)
            if _coconut_match_check_1:  #174 (line in Coconut source)
                element = _coconut_match_set_name_element  #174 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeElement)(toXMLElement(element))  #174 (line in Coconut source)

        if not _coconut_match_check_1:  #175 (line in Coconut source)
            if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, NodeInstruction):  #175 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, NodeInstruction, 'NodeInstruction', 1)  #175 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_6[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_1 = True  #175 (line in Coconut source)
            if _coconut_match_check_1:  #175 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #175 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeInstruction)(instruction)  #175 (line in Coconut source)

        if not _coconut_match_check_1:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, NodeContent):  #176 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, NodeContent, 'NodeContent', 1)  #176 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_8[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                text = _coconut_match_set_name_text  #176 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeContent)(ContentText(text))  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, NodeComment):  #177 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, NodeComment, 'NodeComment', 1)  #177 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_10[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                text = _coconut_match_set_name_text  #177 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeComment)(text)  #177 (line in Coconut source)



        if _coconut_match_check_1 is False:  #169 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toXMLNode:', _coconut_match_args, _coconut_match_kwargs)  #169 (line in Coconut source)




def _unresolved(element: _X.Element) -> T.FrozenSet[str]:  #180 (line in Coconut source)
    """The entities that are in an element's text and attributes."""  #181 (line in Coconut source)
    return frozenset(  #182 (line in Coconut source)
        (content.name  #183 (line in Coconut source)
        for event in _U.elementToEvents(element)  #184 (line in Coconut source)
        for content in _contents_of(event)  #185 (line in Coconut source)
        if (isinstance)(content, ContentEntity)))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unresolved)  #180 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    def _contents_of(event: _X.Event) -> _coconut.typing.Iterable[Content]:  #190 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _X.EventContent, '_X.EventContent', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _X.EventBeginElement, '_X.EventBeginElement', 2)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        if _coconut.isinstance(event, _X.EventContent):  #192 (line in Coconut source)
            _coconut_case_content_0 = _coconut.fields_of(_X.EventContent)(event)[0]  #192 (line in Coconut source)
            return [_coconut_case_content_0,]  #192 (line in Coconut source)
        if _coconut.isinstance(event, _X.EventBeginElement):  #193 (line in Coconut source)
            attributes = _coconut.fields_of(_X.EventBeginElement)(event)[1]  #193 (line in Coconut source)
            return [content for _, contents in attributes for content in contents]  #193 (line in Coconut source)
        return []  #194 (line in Coconut source)


else:  #190 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": '_X.Event', "return": '_coconut.typing.Iterable[Content]'})  #190 (line in Coconut source)
    def _contents_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #190 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #190 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #190 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #190 (line in Coconut source)
        if not _coconut_match_check_2:  #192 (line in Coconut source)
            if _coconut_match_args_len == 1:  #192 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #192 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _X.EventContent):  #192 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, _X.EventContent, '_X.EventContent', 1)  # type: _coconut_matched_fields  #192 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #192 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_12[0]  #192 (line in Coconut source)
                        if not _coconut_match_kwargs:  #192 (line in Coconut source)
                            _coconut_match_check_2 = True  #192 (line in Coconut source)
            if _coconut_match_check_2:  #192 (line in Coconut source)
                content = _coconut_match_set_name_content  #192 (line in Coconut source)

                return [content,]  #192 (line in Coconut source)

        if not _coconut_match_check_2:  #193 (line in Coconut source)
            if _coconut_match_args_len == 1:  #193 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _X.EventBeginElement):  #193 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _X.EventBeginElement, '_X.EventBeginElement', 2)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #193 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_14[1]  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_2 = True  #193 (line in Coconut source)
            if _coconut_match_check_2:  #193 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #193 (line in Coconut source)

                return [content for _, contents in attributes for content in contents]  #193 (line in Coconut source)

        if not _coconut_match_check_2:  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_match_check_2:  #194 (line in Coconut source)

                return []  #194 (line in Coconut source)



        if _coconut_match_check_2 is False:  #190 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _contents_of:', _coconut_match_args, _coconut_match_kwargs)  #190 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def fromXMLDocument(document: _X.Document) -> Either[T.FrozenSet[str], Document]:  #197 (line in Coconut source)
    """
    fromXMLDocument :: X.Document -> Either (Set Text) Document
    -- or the names of entities that aren't known
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #202 (line in Coconut source)
        lambda root: Document(document.documentPrologue, root, document.documentEpilogue),  #203 (line in Coconut source)
        fromXMLElement(document.documentRoot))  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLDocument)  #197 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def fromXMLElement(element: _X.Element) -> Either[T.FrozenSet[str], Element]:  #208 (line in Coconut source)
    """
    fromXMLElement :: X.Element -> Either (Set Text) Element
    """  #211 (line in Coconut source)
    _coconut_where_unresolved_0 = _unresolved(element)  #213 (line in Coconut source)


    if _coconut_where_unresolved_0:  #212 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_unresolved_0)  #212 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_U._convert(_from_element, NodeElement, _from_node, element))  #212 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLElement)  #208 (line in Coconut source)


def _from_element(element: _X.Element, nodes: T.List[Node]) -> Element:  #216 (line in Coconut source)
# (makedata, since the names and nodes don't need to be made into what they are already)
    _coconut_where_attributes_0 = Attributes({name: _X._flat(contents) for name, contents in element.elementAttributes})  #219 (line in Coconut source)


    return makedata(Element, element.elementName, _coconut_where_attributes_0, nodes)  #218 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_element)  #216 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    def _from_node(node: _X.Node) -> Node:  #222 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #222 (line in Coconut source)
            if _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeElement, 1)[0] or _X.NodeElement) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeInstruction, 1)[0] or _X.NodeInstruction) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeContent, 1)[0] or _X.NodeContent) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeComment, 1)[0] or _X.NodeComment):  #222 (line in Coconut source)
                pass  #222 (line in Coconut source)
            else:  #222 (line in Coconut source)
                _coconut.match_must_be_total(node)  #222 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _X.NodeElement, '_X.NodeElement', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _X.NodeInstruction, '_X.NodeInstruction', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _X.NodeContent, '_X.NodeContent', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _X.NodeComment, '_X.NodeComment', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        if _coconut.isinstance(node, _X.NodeElement):  #224 (line in Coconut source)
            element = _coconut.fields_of(_X.NodeElement)(node)[0]  #224 (line in Coconut source)
            return NodeElement(_from_element(element, list(map(_from_node, element.elementNodes))))  #224 (line in Coconut source)
        if _coconut.isinstance(node, _X.NodeInstruction):  #225 (line in Coconut source)
            instruction = _coconut.fields_of(_X.NodeInstruction)(node)[0]  #225 (line in Coconut source)
            return NodeInstruction(instruction)  #225 (line in Coconut source)
        if _coconut.isinstance(node, _X.NodeContent):  #226 (line in Coconut source)
            content = _coconut.fields_of(_X.NodeContent)(node)[0]  #226 (line in Coconut source)
            return NodeContent(_X._flat([content,]))  #226 (line in Coconut source)
        if _coconut.isinstance(node, _X.NodeComment):  #227 (line in Coconut source)
            text = _coconut.fields_of(_X.NodeComment)(node)[0]  #227 (line in Coconut source)
            return NodeComment(text)  #227 (line in Coconut source)


        raise _coconut.NotImplementedError  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": '_X.Node', "return": 'Node'})  #222 (line in Coconut source)
    def _from_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_3:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _X.NodeElement):  #224 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _X.NodeElement, '_X.NodeElement', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_16[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_3 = True  #224 (line in Coconut source)
            if _coconut_match_check_3:  #224 (line in Coconut source)
                element = _coconut_match_set_name_element  #224 (line in Coconut source)

                return NodeElement(_from_element(element, list(map(_from_node, element.elementNodes))))  #224 (line in Coconut source)

        if not _coconut_match_check_3:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _X.NodeInstruction):  #225 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, _X.NodeInstruction, '_X.NodeInstruction', 1)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_18[0]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_3 = True  #225 (line in Coconut source)
            if _coconut_match_check_3:  #225 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #225 (line in Coconut source)

                return NodeInstruction(instruction)  #225 (line in Coconut source)

        if not _coconut_match_check_3:  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _X.NodeContent):  #226 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, _X.NodeContent, '_X.NodeContent', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_20[0]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_3 = True  #226 (line in Coconut source)
            if _coconut_match_check_3:  #226 (line in Coconut source)
                content = _coconut_match_set_name_content  #226 (line in Coconut source)

                return NodeContent(_X._flat([content,]))  #226 (line in Coconut source)

        if not _coconut_match_check_3:  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _X.NodeComment):  #227 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, _X.NodeComment, '_X.NodeComment', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_22[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_3 = True  #227 (line in Coconut source)
            if _coconut_match_check_3:  #227 (line in Coconut source)
                text = _coconut_match_set_name_text  #227 (line in Coconut source)

                return NodeComment(text)  #227 (line in Coconut source)



        if _coconut_match_check_3 is False:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_node:', _coconut_match_args, _coconut_match_kwargs)  #222 (line in Coconut source)




@_coconut_tco  #230 (line in Coconut source)
def fromXMLNode(node: _X.Node) -> Either[T.FrozenSet[str], Node]:  #230 (line in Coconut source)
    """
    fromXMLNode :: X.Node -> Either (Set Text) Node
    """  #233 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.elementNodes[0]) if TYPE_CHECKING else _coconut_attritemgetter('elementNodes', (False, (0)))), fromXMLElement(_X.Element(toName("_"), [], [node,])))  #234 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLNode)  #230 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _resolved(document: _X.Document) -> Document:  #240 (line in Coconut source)
    """Raises an UnresolvedEntityException."""  #241 (line in Coconut source)
    _coconut_case_match_to_0 = fromXMLDocument(document)  #242 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #243 (line in Coconut source)
    if TYPE_CHECKING:  #243 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #243 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #243 (line in Coconut source)
        found = _coconut_sentinel  #243 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #243 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #243 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #243 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_23[0]  #243 (line in Coconut source)
            _coconut_case_match_check_0 = True  #243 (line in Coconut source)
    if _coconut_case_match_check_0:  #243 (line in Coconut source)
        found = _coconut_match_set_name_found  #243 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #243 (line in Coconut source)
        return found  #243 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #244 (line in Coconut source)
            _coconut_match_set_name_entities = _coconut_sentinel  #244 (line in Coconut source)
            entities = _coconut_sentinel  #244 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #244 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #244 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_temp_24[0]  #244 (line in Coconut source)
                _coconut_case_match_check_0 = True  #244 (line in Coconut source)
        if _coconut_case_match_check_0:  #244 (line in Coconut source)
            entities = _coconut_match_set_name_entities  #244 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #244 (line in Coconut source)
            return _coconut_tail_call_of(_raise)(UnresolvedEntityException(entities))  #244 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #242 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #242 (line in Coconut source)
                _coconut.match_already_handled()  #242 (line in Coconut source)
            else:  #242 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #242 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #242 (line in Coconut source)

    raise _coconut_MatchError('match fromXMLDocument(document):', _coconut_case_match_to_0)  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #240 (line in Coconut source)


def _raise(err: Exception) -> T.Any:  #247 (line in Coconut source)
    raise err  #248 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #247 (line in Coconut source)


@_coconut_tco  #251 (line in Coconut source)
def parseText_(settings: ParseSettings, text: str) -> Document:  #251 (line in Coconut source)
    """
    parseText_ :: ParseSettings -> Text -> Document
    -- raises what parseText returns
    """  #255 (line in Coconut source)
    return _coconut_tail_call_of(_resolved)(_U.parseText_(settings, text))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText_)  #251 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def parseText(settings: ParseSettings, text: str) -> Either[Exception, Document]:  #259 (line in Coconut source)
    """
    parseText :: ParseSettings -> Text -> Either SomeException Document
    -- or a ParseError, an InvalidEventStream, or an UnresolvedEntityException
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseText_(settings, text))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText)  #259 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def parseLBS_(settings: ParseSettings, document: bytes) -> Document:  #267 (line in Coconut source)
    """
    parseLBS_ :: ParseSettings -> ByteString -> Document
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_resolved)(_U.parseLBS_(settings, document))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS_)  #267 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def parseLBS(settings: ParseSettings, document: bytes) -> Either[Exception, Document]:  #274 (line in Coconut source)
    """
    parseLBS :: ParseSettings -> ByteString -> Either SomeException Document
    -- in the encoding that the document says it's in, or else in UTF-8
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseLBS_(settings, document))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS)  #274 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def readFile(settings: ParseSettings, path: str) -> IO[Document]:  #282 (line in Coconut source)
    """
    readFile :: ParseSettings -> FilePath -> IO Document
    -- throws an XMLException if it isn't one
    """  #286 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_B.readFile(path),  #287 (line in Coconut source)
        (lambda bs: either(lambda err: throwIO(XMLException(path, err)), IO.__pure__, parseLBS(settings, bs))))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #282 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def fromEvents() -> ConduitT[_U.EventPos, T.Any, Document]:  #292 (line in Coconut source)
    """
    fromEvents :: MonadThrow m => ConduitT EventPos o m Document
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.fromEvents())  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEvents)  #292 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def sinkDoc(settings: ParseSettings) -> ConduitT[bytes, T.Any, Document]:  #299 (line in Coconut source)
    """
    sinkDoc :: MonadThrow m => ParseSettings -> ConduitT ByteString o m Document
    """  #302 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.sinkDoc(settings))  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkDoc)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def sinkTextDoc(settings: ParseSettings) -> ConduitT[str, T.Any, Document]:  #306 (line in Coconut source)
    """
    sinkTextDoc :: MonadThrow m => ParseSettings -> ConduitT Text o m Document
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.sinkTextDoc(settings))  #310 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkTextDoc)  #306 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def renderText(settings: RenderSettings, document: Document) -> str:  #316 (line in Coconut source)
    """
    renderText :: RenderSettings -> Document -> Text
    """  #319 (line in Coconut source)
    return _coconut_tail_call_of(_U._render_document)(settings, _to_document(settings, document))  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #316 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def renderLBS(settings: RenderSettings, document: Document) -> bytes:  #323 (line in Coconut source)
    """
    renderLBS :: RenderSettings -> Document -> ByteString
    """  #326 (line in Coconut source)
    return _coconut_tail_call_of(renderText(settings, document).encode)()  #327 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderLBS)  #323 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def renderBytes(settings: RenderSettings, document: Document) -> ConduitT[T.Any, bytes, T.Any]:  #330 (line in Coconut source)
    """
    renderBytes :: PrimMonad m => RenderSettings -> Document -> ConduitT i ByteString m ()
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(_U.renderBytes)(settings, _to_document(settings, document))  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBytes)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def writeFile(settings: RenderSettings, path: str, document: Document) -> IO[T.Any]:  #337 (line in Coconut source)
    """
    writeFile :: RenderSettings -> FilePath -> Document -> IO ()
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, renderLBS(settings, document))  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #337 (line in Coconut source)


__all__ = [  #344 (line in Coconut source)
    "Attributes",  #345 (line in Coconut source)
    "Content",  #346 (line in Coconut source)
    "ContentEntity",  #347 (line in Coconut source)
    "ContentText",  #348 (line in Coconut source)
    "Doctype",  #349 (line in Coconut source)
    "ExternalID",  #350 (line in Coconut source)
    "Instruction",  #351 (line in Coconut source)
    "MiscComment",  #352 (line in Coconut source)
    "MiscInstruction",  #353 (line in Coconut source)
    "Miscellaneous",  #354 (line in Coconut source)
    "Name",  #355 (line in Coconut source)
    "Prologue",  #356 (line in Coconut source)
    "PublicID",  #357 (line in Coconut source)
    "SystemID",  #358 (line in Coconut source)
    "toName",  #359 (line in Coconut source)
    "ParseSettings",  #360 (line in Coconut source)
    "RenderSettings",  #361 (line in Coconut source)
    "decodeHtmlEntities",  #362 (line in Coconut source)
    "decodeXmlEntities",  #363 (line in Coconut source)
    "orderAttrs",  #364 (line in Coconut source)
    "Element",  #365 (line in Coconut source)
    "Node",  #366 (line in Coconut source)
    "toNode",  #367 (line in Coconut source)
    "Document",  #368 (line in Coconut source)
    "UnresolvedEntityException",  #369 (line in Coconut source)
    "XMLException",  #370 (line in Coconut source)
    "toXMLDocument",  #371 (line in Coconut source)
    "toXMLElement",  #372 (line in Coconut source)
    "toXMLNode",  #373 (line in Coconut source)
    "fromXMLDocument",  #374 (line in Coconut source)
    "fromXMLElement",  #375 (line in Coconut source)
    "fromXMLNode",  #376 (line in Coconut source)
    "parseText_",  #377 (line in Coconut source)
    "parseText",  #378 (line in Coconut source)
    "parseLBS_",  #379 (line in Coconut source)
    "parseLBS",  #380 (line in Coconut source)
    "readFile",  #381 (line in Coconut source)
    "fromEvents",  #382 (line in Coconut source)
    "sinkDoc",  #383 (line in Coconut source)
    "sinkTextDoc",  #384 (line in Coconut source)
    "renderText",  #385 (line in Coconut source)
    "renderLBS",  #386 (line in Coconut source)
    "renderBytes",  #387 (line in Coconut source)
    "writeFile",  #388 (line in Coconut source)
    "NodeElement",  #389 (line in Coconut source)
    "NodeInstruction",  #390 (line in Coconut source)
    "NodeContent",  #391 (line in Coconut source)
    "NodeComment"]  #392 (line in Coconut source)
