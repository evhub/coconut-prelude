#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x779a6cef

# Compiled with Coconut version 3.4.0-post_dev34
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
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev34', '39', True)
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
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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
from prelude.util import deriving  #48 (line in Coconut source)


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



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #59 (line in Coconut source)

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

class _coconut_union_Node(_coconut.union_base):  #81 (line in Coconut source)
    """
    data Node = NodeElement Element | NodeInstruction Instruction | NodeContent Text | NodeComment Text
    """  #84 (line in Coconut source)
    __slots__ = ()  #81 (line in Coconut source)
    if TYPE_CHECKING:  #81 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NodeElement], _coconut.typing.Type[NodeInstruction], _coconut.typing.Type[NodeContent], _coconut.typing.Type[NodeComment]], ...]]'  #81 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #81 (line in Coconut source)
    else:  #81 (line in Coconut source)
        _coconut_union_variants = ('NodeElement', 'NodeInstruction', 'NodeContent', 'NodeComment')  #81 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Node'))(_coconut_union_Node)  #81 (line in Coconut source)
class NodeElement(_coconut_union_Node, _coconut.typing.NamedTuple("NodeElement", [("element", 'Element')]), _coconut.union_variant):  #85 (line in Coconut source)
    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('element',)  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        element: Element  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #85 (line in Coconut source)
class NodeInstruction(_coconut_union_Node, _coconut.typing.NamedTuple("NodeInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #86 (line in Coconut source)
    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('instruction',)  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        instruction: Instruction  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #86 (line in Coconut source)
class NodeContent(_coconut_union_Node, _coconut.typing.NamedTuple("NodeContent", [("content", 'str')]), _coconut.union_variant):  #87 (line in Coconut source)
    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('content',)  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        content: str  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #87 (line in Coconut source)
class NodeComment(_coconut_union_Node, _coconut.typing.NamedTuple("NodeComment", [("comment", 'str')]), _coconut.union_variant):  #88 (line in Coconut source)
    __slots__ = ()  #88 (line in Coconut source)
    _coconut_is_data = True  #88 (line in Coconut source)
    __match_args__ = ('comment',)  #88 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #88 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #88 (line in Coconut source)
    def __eq__(self, other):  #88 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #88 (line in Coconut source)
    def __hash__(self):  #88 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #88 (line in Coconut source)
    if not TYPE_CHECKING:  #88 (line in Coconut source)
        comment: str  #88 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #88 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #88 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #88 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #88 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #88 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #88 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #88 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #88 (line in Coconut source)


if TYPE_CHECKING:  #81 (line in Coconut source)
    Node = NodeElement | NodeInstruction | NodeContent | NodeComment  #81 (line in Coconut source)
else:  #81 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (NodeElement, NodeInstruction, NodeContent, NodeComment)  #81 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #81 (line in Coconut source)
    Node = _coconut_union_Node  #81 (line in Coconut source)

if TYPE_CHECKING:  #91 (line in Coconut source)
    def toNode(x: _coconut.typing.Union[Node, Element, str]) -> Node:  #91 (line in Coconut source)
        """
    toNode :: IsString Node => String -> Node
    -- a node from text, or from an element; nodes stay as they are
    """  #91 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #91 (line in Coconut source)
else:  #91 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Node, Element, str]', "return": 'Node'})  #91 (line in Coconut source)
    def toNode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #91 (line in Coconut source)
        """
    toNode :: IsString Node => String -> Node
    -- a node from text, or from an element; nodes stay as they are
    """  #91 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #91 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #91 (line in Coconut source)

        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #91 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #91 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #91 (line in Coconut source)
        if not _coconut_match_check_0:  #97 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #97 (line in Coconut source)
                x = _coconut_sentinel  #97 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #97 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #97 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #97 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #97 (line in Coconut source)
                    if not _coconut_match_kwargs:  #97 (line in Coconut source)
                        _coconut_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_match_check_0:  #97 (line in Coconut source)
                x = _coconut_match_set_name_x  #97 (line in Coconut source)

                return NodeContent(x)  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if TYPE_CHECKING:  #98 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #98 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #98 (line in Coconut source)
                x = _coconut_sentinel  #98 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #98 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, Element):  #98 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #98 (line in Coconut source)
                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                        _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                x = _coconut_match_set_name_x  #98 (line in Coconut source)

                return NodeElement(x)  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #99 (line in Coconut source)
            if TYPE_CHECKING:  #99 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #99 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_sentinel  #99 (line in Coconut source)
                node = _coconut_sentinel  #99 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("node" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("node")  #99 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_2  #99 (line in Coconut source)
                if not _coconut_match_kwargs:  #99 (line in Coconut source)
                    _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                node = _coconut_match_set_name_node  #99 (line in Coconut source)

                return node  #99 (line in Coconut source)



        if _coconut_match_check_0 is False:  #91 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toNode:', _coconut_match_args, _coconut_match_kwargs)  #91 (line in Coconut source)




class Document(_coconut.typing.NamedTuple("Document", [("documentPrologue", 'Prologue'), ("documentRoot", 'Element'), ("documentEpilogue", '_coconut.typing.Sequence[Miscellaneous]')])):  #102 (line in Coconut source)
    """
    data Document = Document {documentPrologue :: Prologue, documentRoot :: Element, documentEpilogue :: [Miscellaneous]}
    """  #105 (line in Coconut source)


    __slots__ = ()  #102 (line in Coconut source)
    _coconut_is_data = True  #102 (line in Coconut source)
    __match_args__ = ('documentPrologue', 'documentRoot', 'documentEpilogue')  #102 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #102 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #102 (line in Coconut source)
    def __eq__(self, other):  #102 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #102 (line in Coconut source)
    def __hash__(self):  #102 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        documentPrologue: Prologue  #102 (line in Coconut source)
        documentRoot: Element  #102 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]  #102 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #102 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #102 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #102 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #102 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #102 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (documentPrologue, documentRoot, documentEpilogue,) = _coconut.data_field_getters(3)  #102 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #102 (line in Coconut source)
    def __new__(cls, documentPrologue: Prologue, documentRoot: Element, documentEpilogue: _coconut.typing.Sequence[Miscellaneous]=()):  #102 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (documentPrologue, documentRoot, documentEpilogue))  #102 (line in Coconut source)
    if not TYPE_CHECKING:  #102 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #102 (line in Coconut source)
        _field_defaults = {"documentEpilogue": __new__.__defaults__[0]}  #102 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('documentPrologue', 'documentRoot', 'documentEpilogue'))  #102 (line in Coconut source)

deriving("Ord", "Read")(NodeElement, NodeInstruction, NodeContent, NodeComment)  #108 (line in Coconut source)


class UnresolvedEntityException(Exception):  #111 (line in Coconut source)
    """
    data UnresolvedEntityException = UnresolvedEntityException (Set Text)
    -- the names of entities that it's not known what they stand for
    """  #115 (line in Coconut source)

    def __init__(self, entities: T.FrozenSet[str]) -> None:  #117 (line in Coconut source)
        super().__init__(entities)  #118 (line in Coconut source)
        self.entities = entities  # NOQA (an exception's fields)  #119 (line in Coconut source)


    def __str__(self) -> str:  #121 (line in Coconut source)
        return f"Unresolved entities: {', '.join(sorted(self.entities))}"  #121 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #121 (line in Coconut source)

class XMLException(Exception):  #124 (line in Coconut source)
    """
    data XMLException = InvalidXMLFile FilePath SomeException
    -- what's wrong with a file
    """  #128 (line in Coconut source)

    def __init__(self, path: str, error: Exception) -> None:  #130 (line in Coconut source)
        super().__init__(path, error)  #131 (line in Coconut source)
        self.path = path  # NOQA (an exception's fields)  #132 (line in Coconut source)
        self.error = error  # NOQA (an exception's fields)  #133 (line in Coconut source)


    def __str__(self) -> str:  #135 (line in Coconut source)
        return f"Error parsing XML file {self.path}: {self.error}"  #135 (line in Coconut source)


# To and from the types that keep entities:



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #135 (line in Coconut source)

@_coconut_tco  #141 (line in Coconut source)
def toXMLDocument(document: Document) -> _X.Document:  #141 (line in Coconut source)
    """
    toXMLDocument :: Document -> X.Document
    """  #144 (line in Coconut source)
    return _coconut_tail_call_of(_to_document)(RenderSettings(), document)  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toXMLDocument)  #141 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def _to_document(settings: RenderSettings, document: Document) -> _X.Document:  #148 (line in Coconut source)
    return _coconut_tail_call_of(_X.Document)(document.documentPrologue, _to_element(settings, document.documentRoot), document.documentEpilogue)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_document)  #148 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def toXMLElement(element: Element) -> _X.Element:  #152 (line in Coconut source)
    """
    toXMLElement :: Element -> X.Element
    """  #155 (line in Coconut source)
    return _coconut_tail_call_of(_to_element)(RenderSettings(), element)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toXMLElement)  #152 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _to_element(settings: RenderSettings, element: Element) -> _X.Element:  #159 (line in Coconut source)
    @_coconut_tco  #160 (line in Coconut source)
    def _coconut_where_make_0(element: Element, nodes: T.List[_X.Node]) -> _X.Element:  #160 (line in Coconut source)
        return _coconut_tail_call_of(_X.Element)(  #161 (line in Coconut source)
            element.elementName, [  #162 (line in Coconut source)
                (name, [ContentText(value),])  #164 (line in Coconut source)
                for name, value in settings.rsAttrOrder(element.elementName, element.elementAttributes)],  #165 (line in Coconut source)
            nodes)  #167 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_make_0, None, lambda: {"Element": lambda: Element, "T": lambda: T, "_X": lambda: _X})  #161 (line in Coconut source)


    return _coconut_tail_call_of(_U._convert)(_coconut_where_make_0, _X.NodeElement, toXMLNode, element)  #160 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_element)  #159 (line in Coconut source)


if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def toXMLNode(node: Node) -> _X.Node:  #171 (line in Coconut source)
        """
    toXMLNode :: Node -> X.Node
    """  #171 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #171 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(node: Node) -> None:  #171 (line in Coconut source)
        if _coconut.isinstance(node, NodeElement) or _coconut.isinstance(node, NodeInstruction) or _coconut.isinstance(node, NodeContent) or _coconut.isinstance(node, NodeComment):  #171 (line in Coconut source)
            pass  #171 (line in Coconut source)
        else:  #171 (line in Coconut source)
            _coconut.match_must_be_total(node)  #171 (line in Coconut source)

else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": '_X.Node'})  #174 (line in Coconut source)
    def toXMLNode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """
    toXMLNode :: Node -> X.Node
    """  #171 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        if TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #171 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not _coconut_match_check_1:  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_match_set_name_element = _coconut_sentinel  #176 (line in Coconut source)
                element = _coconut_sentinel  #176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, NodeElement):  #176 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is NodeElement and _coconut.len(_coconut_match_temp_3) == 1 else _coconut_match_data_fields(_coconut_match_temp_3, NodeElement, 'NodeElement', 1)  #176 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_4[0]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_1 = True  #176 (line in Coconut source)
            if _coconut_match_check_1:  #176 (line in Coconut source)
                element = _coconut_match_set_name_element  #176 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeElement)(toXMLElement(element))  #176 (line in Coconut source)

        if not _coconut_match_check_1:  #177 (line in Coconut source)
            if TYPE_CHECKING:  #177 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #177 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_sentinel  #177 (line in Coconut source)
                instruction = _coconut_sentinel  #177 (line in Coconut source)
            if _coconut_match_args_len == 1:  #177 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #177 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, NodeInstruction):  #177 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is NodeInstruction and _coconut.len(_coconut_match_temp_5) == 1 else _coconut_match_data_fields(_coconut_match_temp_5, NodeInstruction, 'NodeInstruction', 1)  #177 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #177 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_6[0]  #177 (line in Coconut source)
                        if not _coconut_match_kwargs:  #177 (line in Coconut source)
                            _coconut_match_check_1 = True  #177 (line in Coconut source)
            if _coconut_match_check_1:  #177 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #177 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeInstruction)(instruction)  #177 (line in Coconut source)

        if not _coconut_match_check_1:  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #178 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #178 (line in Coconut source)
                text = _coconut_sentinel  #178 (line in Coconut source)
            if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, NodeContent):  #178 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is NodeContent and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, NodeContent, 'NodeContent', 1)  #178 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_8[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_1 = True  #178 (line in Coconut source)
            if _coconut_match_check_1:  #178 (line in Coconut source)
                text = _coconut_match_set_name_text  #178 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeContent)(ContentText(text))  #178 (line in Coconut source)

        if not _coconut_match_check_1:  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #179 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #179 (line in Coconut source)
                text = _coconut_sentinel  #179 (line in Coconut source)
            if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, NodeComment):  #179 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is NodeComment and _coconut.len(_coconut_match_temp_9) == 1 else _coconut_match_data_fields(_coconut_match_temp_9, NodeComment, 'NodeComment', 1)  #179 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_10[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_1 = True  #179 (line in Coconut source)
            if _coconut_match_check_1:  #179 (line in Coconut source)
                text = _coconut_match_set_name_text  #179 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeComment)(text)  #179 (line in Coconut source)



        if _coconut_match_check_1 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toXMLNode:', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




def _unresolved(element: _X.Element) -> T.FrozenSet[str]:  #182 (line in Coconut source)
    """The entities that are in an element's text and attributes."""  #183 (line in Coconut source)
    return frozenset(  #184 (line in Coconut source)
        (content.name  #185 (line in Coconut source)
        for event in _U.elementToEvents(element)  #186 (line in Coconut source)
        for content in _contents_of(event)  #187 (line in Coconut source)
        if (isinstance)(content, ContentEntity)))  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unresolved)  #182 (line in Coconut source)


if TYPE_CHECKING:  #192 (line in Coconut source)
    def _contents_of(event: _X.Event) -> _coconut.typing.Iterable[Content]:  #192 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #192 (line in Coconut source)
else:  #192 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": '_X.Event', "return": '_coconut.typing.Iterable[Content]'})  #192 (line in Coconut source)
    def _contents_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #192 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #192 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #192 (line in Coconut source)

        if TYPE_CHECKING:  #192 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #192 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #192 (line in Coconut source)
        if not _coconut_match_check_2:  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #194 (line in Coconut source)
                content = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut_match_args_len == 1:  #194 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, _X.EventContent):  #194 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, _X.EventContent, '_X.EventContent', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_12[0]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_2 = True  #194 (line in Coconut source)
            if _coconut_match_check_2:  #194 (line in Coconut source)
                content = _coconut_match_set_name_content  #194 (line in Coconut source)

                return [content,]  #194 (line in Coconut source)

        if not _coconut_match_check_2:  #195 (line in Coconut source)
            if TYPE_CHECKING:  #195 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #195 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_sentinel  #195 (line in Coconut source)
                attributes = _coconut_sentinel  #195 (line in Coconut source)
            if _coconut_match_args_len == 1:  #195 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #195 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, _X.EventBeginElement):  #195 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _X.EventBeginElement, '_X.EventBeginElement', 2)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #195 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_14[1]  #195 (line in Coconut source)
                        if not _coconut_match_kwargs:  #195 (line in Coconut source)
                            _coconut_match_check_2 = True  #195 (line in Coconut source)
            if _coconut_match_check_2:  #195 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #195 (line in Coconut source)

                return [content for _, contents in attributes for content in contents]  #195 (line in Coconut source)

        if not _coconut_match_check_2:  #196 (line in Coconut source)
            if TYPE_CHECKING:  #196 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #196 (line in Coconut source)
            if _coconut_match_args_len == 1:  #196 (line in Coconut source)
                if not _coconut_match_kwargs:  #196 (line in Coconut source)
                    _coconut_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)

                return []  #196 (line in Coconut source)



        if _coconut_match_check_2 is False:  #192 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _contents_of:', _coconut_match_args, _coconut_match_kwargs)  #192 (line in Coconut source)




@_coconut_tco  #199 (line in Coconut source)
def fromXMLDocument(document: _X.Document) -> Either[T.FrozenSet[str], Document]:  #199 (line in Coconut source)
    """
    fromXMLDocument :: X.Document -> Either (Set Text) Document
    -- or the names of entities that aren't known
    """  #203 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #204 (line in Coconut source)
        lambda root: Document(document.documentPrologue, root, document.documentEpilogue),  #205 (line in Coconut source)
        fromXMLElement(document.documentRoot))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLDocument)  #199 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def fromXMLElement(element: _X.Element) -> Either[T.FrozenSet[str], Element]:  #210 (line in Coconut source)
    """
    fromXMLElement :: X.Element -> Either (Set Text) Element
    """  #213 (line in Coconut source)
    _coconut_where_unresolved_0 = _unresolved(element)  #215 (line in Coconut source)


    if _coconut_where_unresolved_0:  #214 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_unresolved_0)  #214 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_U._convert(_from_element, NodeElement, _from_node, element))  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLElement)  #210 (line in Coconut source)


def _from_element(element: _X.Element, nodes: T.List[Node]) -> Element:  #218 (line in Coconut source)
# (makedata, since the names and nodes don't need to be made into what they are already)
    _coconut_where_attributes_0 = Attributes({name: _X._flat(contents) for name, contents in element.elementAttributes})  #221 (line in Coconut source)


    return makedata(Element, element.elementName, _coconut_where_attributes_0, nodes)  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_element)  #218 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    def _from_node(node: _X.Node) -> Node:  #224 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #224 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_1(node: _X.Node) -> None:  #224 (line in Coconut source)
        if _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeElement, 1)[0] or _X.NodeElement) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeInstruction, 1)[0] or _X.NodeInstruction) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeContent, 1)[0] or _X.NodeContent) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeComment, 1)[0] or _X.NodeComment):  #224 (line in Coconut source)
            pass  #224 (line in Coconut source)
        else:  #224 (line in Coconut source)
            _coconut.match_must_be_total(node)  #224 (line in Coconut source)

else:  #224 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": '_X.Node', "return": 'Node'})  #224 (line in Coconut source)
    def _from_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #224 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        if not _coconut_match_check_3:  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_match_set_name_element = _coconut_sentinel  #226 (line in Coconut source)
                element = _coconut_sentinel  #226 (line in Coconut source)
            if _coconut_match_args_len == 1:  #226 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, _X.NodeElement):  #226 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _X.NodeElement, '_X.NodeElement', 1)  # type: _coconut_matched_fields  #226 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_16[0]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_3 = True  #226 (line in Coconut source)
            if _coconut_match_check_3:  #226 (line in Coconut source)
                element = _coconut_match_set_name_element  #226 (line in Coconut source)

                return NodeElement(_from_element(element, list(map(_from_node, element.elementNodes))))  #226 (line in Coconut source)

        if not _coconut_match_check_3:  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #227 (line in Coconut source)
                _coconut_match_set_name_instruction = _coconut_sentinel  #227 (line in Coconut source)
                instruction = _coconut_sentinel  #227 (line in Coconut source)
            if _coconut_match_args_len == 1:  #227 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #227 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_17, _X.NodeInstruction):  #227 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, _X.NodeInstruction, '_X.NodeInstruction', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #227 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_18[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_3 = True  #227 (line in Coconut source)
            if _coconut_match_check_3:  #227 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #227 (line in Coconut source)

                return NodeInstruction(instruction)  #227 (line in Coconut source)

        if not _coconut_match_check_3:  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #228 (line in Coconut source)
                _coconut_match_set_name_content = _coconut_sentinel  #228 (line in Coconut source)
                content = _coconut_sentinel  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #228 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, _X.NodeContent):  #228 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, _X.NodeContent, '_X.NodeContent', 1)  # type: _coconut_matched_fields  #228 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #228 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_20[0]  #228 (line in Coconut source)
                        if not _coconut_match_kwargs:  #228 (line in Coconut source)
                            _coconut_match_check_3 = True  #228 (line in Coconut source)
            if _coconut_match_check_3:  #228 (line in Coconut source)
                content = _coconut_match_set_name_content  #228 (line in Coconut source)

                return NodeContent(_X._flat([content,]))  #228 (line in Coconut source)

        if not _coconut_match_check_3:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #229 (line in Coconut source)
                text = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 1:  #229 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #229 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_21, _X.NodeComment):  #229 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, _X.NodeComment, '_X.NodeComment', 1)  # type: _coconut_matched_fields  #229 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #229 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_22[0]  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_3 = True  #229 (line in Coconut source)
            if _coconut_match_check_3:  #229 (line in Coconut source)
                text = _coconut_match_set_name_text  #229 (line in Coconut source)

                return NodeComment(text)  #229 (line in Coconut source)



        if _coconut_match_check_3 is False:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_node:', _coconut_match_args, _coconut_match_kwargs)  #224 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def fromXMLNode(node: _X.Node) -> Either[T.FrozenSet[str], Node]:  #232 (line in Coconut source)
    """
    fromXMLNode :: X.Node -> Either (Set Text) Node
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.elementNodes[0]) if TYPE_CHECKING else _coconut_attritemgetter('elementNodes', (False, (0)))), fromXMLElement(_X.Element(toName("_"), [], [node,])))  #236 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLNode)  #232 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _resolved(document: _X.Document) -> Document:  #242 (line in Coconut source)
    """Raises an UnresolvedEntityException."""  #243 (line in Coconut source)
    _coconut_case_match_to_0 = fromXMLDocument(document)  #244 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #245 (line in Coconut source)
    if TYPE_CHECKING:  #245 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #245 (line in Coconut source)
        _coconut_match_set_name_found = _coconut_sentinel  #245 (line in Coconut source)
        found = _coconut_sentinel  #245 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right):  #245 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #245 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_23[0]  #245 (line in Coconut source)
            _coconut_case_match_check_0 = True  #245 (line in Coconut source)
    if _coconut_case_match_check_0:  #245 (line in Coconut source)
        found = _coconut_match_set_name_found  #245 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #245 (line in Coconut source)
        return found  #245 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #246 (line in Coconut source)
        if TYPE_CHECKING:  #246 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #246 (line in Coconut source)
            _coconut_match_set_name_entities = _coconut_sentinel  #246 (line in Coconut source)
            entities = _coconut_sentinel  #246 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left):  #246 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #246 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #246 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_temp_24[0]  #246 (line in Coconut source)
                _coconut_case_match_check_0 = True  #246 (line in Coconut source)
        if _coconut_case_match_check_0:  #246 (line in Coconut source)
            entities = _coconut_match_set_name_entities  #246 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #246 (line in Coconut source)
            return _coconut_tail_call_of(_raise)(UnresolvedEntityException(entities))  #246 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #244 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #244 (line in Coconut source)
                _coconut.match_already_handled()  #244 (line in Coconut source)
            else:  #244 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #244 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #244 (line in Coconut source)

    raise _coconut_MatchError('match fromXMLDocument(document):', _coconut_case_match_to_0)  #244 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #242 (line in Coconut source)


def _raise(err: Exception) -> T.Any:  #249 (line in Coconut source)
    raise err  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #249 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def parseText_(settings: ParseSettings, text: str) -> Document:  #253 (line in Coconut source)
    """
    parseText_ :: ParseSettings -> Text -> Document
    -- raises what parseText returns
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(_resolved)(_U.parseText_(settings, text))  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText_)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def parseText(settings: ParseSettings, text: str) -> Either[Exception, Document]:  #261 (line in Coconut source)
    """
    parseText :: ParseSettings -> Text -> Either SomeException Document
    -- or a ParseError, an InvalidEventStream, or an UnresolvedEntityException
    """  #265 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseText_(settings, text))  #266 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText)  #261 (line in Coconut source)


@_coconut_tco  #269 (line in Coconut source)
def parseLBS_(settings: ParseSettings, document: bytes) -> Document:  #269 (line in Coconut source)
    """
    parseLBS_ :: ParseSettings -> ByteString -> Document
    """  #272 (line in Coconut source)
    return _coconut_tail_call_of(_resolved)(_U.parseLBS_(settings, document))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS_)  #269 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def parseLBS(settings: ParseSettings, document: bytes) -> Either[Exception, Document]:  #276 (line in Coconut source)
    """
    parseLBS :: ParseSettings -> ByteString -> Either SomeException Document
    -- in the encoding that the document says it's in, or else in UTF-8
    """  #280 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseLBS_(settings, document))  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS)  #276 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def readFile(settings: ParseSettings, path: str) -> IO[Document]:  #284 (line in Coconut source)
    """
    readFile :: ParseSettings -> FilePath -> IO Document
    -- throws an XMLException if it isn't one
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_B.readFile(path),  #289 (line in Coconut source)
        (lambda bs: either(lambda err: throwIO(XMLException(path, err)), IO.__pure__, parseLBS(settings, bs))))  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #284 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def fromEvents() -> ConduitT[_U.EventPos, T.Any, Document]:  #294 (line in Coconut source)
    """
    fromEvents :: MonadThrow m => ConduitT EventPos o m Document
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.fromEvents())  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEvents)  #294 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def sinkDoc(settings: ParseSettings) -> ConduitT[bytes, T.Any, Document]:  #301 (line in Coconut source)
    """
    sinkDoc :: MonadThrow m => ParseSettings -> ConduitT ByteString o m Document
    """  #304 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.sinkDoc(settings))  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkDoc)  #301 (line in Coconut source)


@_coconut_tco  #308 (line in Coconut source)
def sinkTextDoc(settings: ParseSettings) -> ConduitT[str, T.Any, Document]:  #308 (line in Coconut source)
    """
    sinkTextDoc :: MonadThrow m => ParseSettings -> ConduitT Text o m Document
    """  #311 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.sinkTextDoc(settings))  #312 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkTextDoc)  #308 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def renderText(settings: RenderSettings, document: Document) -> str:  #318 (line in Coconut source)
    """
    renderText :: RenderSettings -> Document -> Text
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(_U._render_document)(settings, _to_document(settings, document))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #318 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def renderLBS(settings: RenderSettings, document: Document) -> bytes:  #325 (line in Coconut source)
    """
    renderLBS :: RenderSettings -> Document -> ByteString
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(renderText(settings, document).encode)()  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderLBS)  #325 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def renderBytes(settings: RenderSettings, document: Document) -> ConduitT[T.Any, bytes, T.Any]:  #332 (line in Coconut source)
    """
    renderBytes :: PrimMonad m => RenderSettings -> Document -> ConduitT i ByteString m ()
    """  #335 (line in Coconut source)
    return _coconut_tail_call_of(_U.renderBytes)(settings, _to_document(settings, document))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBytes)  #332 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def writeFile(settings: RenderSettings, path: str, document: Document) -> IO[T.Any]:  #339 (line in Coconut source)
    """
    writeFile :: RenderSettings -> FilePath -> Document -> IO ()
    """  #342 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, renderLBS(settings, document))  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #339 (line in Coconut source)


__all__ = [  #346 (line in Coconut source)
    "Attributes",  #347 (line in Coconut source)
    "Content",  #348 (line in Coconut source)
    "ContentEntity",  #349 (line in Coconut source)
    "ContentText",  #350 (line in Coconut source)
    "Doctype",  #351 (line in Coconut source)
    "ExternalID",  #352 (line in Coconut source)
    "Instruction",  #353 (line in Coconut source)
    "MiscComment",  #354 (line in Coconut source)
    "MiscInstruction",  #355 (line in Coconut source)
    "Miscellaneous",  #356 (line in Coconut source)
    "Name",  #357 (line in Coconut source)
    "Prologue",  #358 (line in Coconut source)
    "PublicID",  #359 (line in Coconut source)
    "SystemID",  #360 (line in Coconut source)
    "toName",  #361 (line in Coconut source)
    "ParseSettings",  #362 (line in Coconut source)
    "RenderSettings",  #363 (line in Coconut source)
    "decodeHtmlEntities",  #364 (line in Coconut source)
    "decodeXmlEntities",  #365 (line in Coconut source)
    "orderAttrs",  #366 (line in Coconut source)
    "Element",  #367 (line in Coconut source)
    "Node",  #368 (line in Coconut source)
    "toNode",  #369 (line in Coconut source)
    "Document",  #370 (line in Coconut source)
    "UnresolvedEntityException",  #371 (line in Coconut source)
    "XMLException",  #372 (line in Coconut source)
    "toXMLDocument",  #373 (line in Coconut source)
    "toXMLElement",  #374 (line in Coconut source)
    "toXMLNode",  #375 (line in Coconut source)
    "fromXMLDocument",  #376 (line in Coconut source)
    "fromXMLElement",  #377 (line in Coconut source)
    "fromXMLNode",  #378 (line in Coconut source)
    "parseText_",  #379 (line in Coconut source)
    "parseText",  #380 (line in Coconut source)
    "parseLBS_",  #381 (line in Coconut source)
    "parseLBS",  #382 (line in Coconut source)
    "readFile",  #383 (line in Coconut source)
    "fromEvents",  #384 (line in Coconut source)
    "sinkDoc",  #385 (line in Coconut source)
    "sinkTextDoc",  #386 (line in Coconut source)
    "renderText",  #387 (line in Coconut source)
    "renderLBS",  #388 (line in Coconut source)
    "renderBytes",  #389 (line in Coconut source)
    "writeFile",  #390 (line in Coconut source)
    "NodeElement",  #391 (line in Coconut source)
    "NodeInstruction",  #392 (line in Coconut source)
    "NodeContent",  #393 (line in Coconut source)
    "NodeComment"]  #394 (line in Coconut source)
