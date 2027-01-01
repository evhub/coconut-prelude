#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x86bbdc1e

# Compiled with Coconut version 3.4.0-post_dev142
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #18 (line in Coconut source)
    import typing as T  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    try:  #18 (line in Coconut source)
        T = _coconut.typing  #18 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #18 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #18 (line in Coconut source)

from prelude.base.classes import fmap  #20 (line in Coconut source)
from prelude.base.classes import bind  #20 (line in Coconut source)
from prelude.base.io import IO  #21 (line in Coconut source)
from prelude.base.types import Either  #22 (line in Coconut source)
from prelude.base.types import Left  #22 (line in Coconut source)
from prelude.base.types import Right  #22 (line in Coconut source)
from prelude.base.types import either  #22 (line in Coconut source)
from prelude.Control.Exception import throwIO  #23 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #24 (line in Coconut source)
from prelude.Data.XML.Types import Content  #25 (line in Coconut source)
from prelude.Data.XML.Types import ContentEntity  #25 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  #25 (line in Coconut source)
from prelude.Data.XML.Types import Doctype  #25 (line in Coconut source)
from prelude.Data.XML.Types import ExternalID  #25 (line in Coconut source)
from prelude.Data.XML.Types import Instruction  #25 (line in Coconut source)
from prelude.Data.XML.Types import MiscComment  #25 (line in Coconut source)
from prelude.Data.XML.Types import MiscInstruction  #25 (line in Coconut source)
from prelude.Data.XML.Types import Miscellaneous  #25 (line in Coconut source)
from prelude.Data.XML.Types import Name  #25 (line in Coconut source)
from prelude.Data.XML.Types import Prologue  #25 (line in Coconut source)
from prelude.Data.XML.Types import PublicID  #25 (line in Coconut source)
from prelude.Data.XML.Types import SystemID  #25 (line in Coconut source)
from prelude.Data.XML.Types import toName  #25 (line in Coconut source)
import prelude.Data.ByteString as _B  #41 (line in Coconut source)
import prelude.Data.XML.Types as _X  #42 (line in Coconut source)
import prelude.Text.XML.Unresolved as _U  #43 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import ParseSettings  #44 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  #44 (line in Coconut source)
from prelude.Text.XML.Stream.Parse import decodeHtmlEntities  #45 (line in Coconut source)
from prelude.Text.XML.Stream.Parse import decodeXmlEntities  #45 (line in Coconut source)
from prelude.Text.XML.Stream.Render import orderAttrs  #46 (line in Coconut source)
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
        return _coconut_tail_call_of(dict.__getitem__)(  #57 (line in Coconut source)
            self, T.cast(Name, name))  #58 (line in Coconut source)


    @_coconut_tco  #61 (line in Coconut source)
    def get(  #61 (line in Coconut source)
        self,  #62 (line in Coconut source)
        name: _coconut.typing.Union[Name, str],  #63 (line in Coconut source)
        default: T.Any=None  #64 (line in Coconut source)
        ) -> T.Any:  #65 (line in Coconut source)
        return _coconut_tail_call_of(dict.get)(self, T.cast(Name, name), default)  #65 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #61 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #61 (line in Coconut source)

class Element(_coconut.NamedTuple("Element", [("elementName", 'Name'), ("elementAttributes", 'Attributes'), ("elementNodes", '_coconut.typing.Sequence[Node]')])):  #68 (line in Coconut source)
    """
    data Element = Element {elementName :: Name, elementAttributes :: Map Name Text, elementNodes :: [Node]}
    """  #71 (line in Coconut source)

    __slots__ = ()  #68 (line in Coconut source)
    _coconut_is_data = True  #68 (line in Coconut source)
    __match_args__ = ('elementName', 'elementAttributes', 'elementNodes')  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #68 (line in Coconut source)
    def __eq__(self, other):  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #68 (line in Coconut source)
    def __hash__(self):  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #68 (line in Coconut source)
    if not TYPE_CHECKING:  #68 (line in Coconut source)
        elementName: Name  #68 (line in Coconut source)
        elementAttributes: Attributes  #68 (line in Coconut source)
        elementNodes: _coconut.typing.Sequence[Node]  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (elementName, elementAttributes, elementNodes,) = _coconut.data_field_getters(3)  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #68 (line in Coconut source)

    def __new__(  #73 (line in Coconut source)
        cls,  #74 (line in Coconut source)
        elementName: _coconut.typing.Union[Name, str],  #75 (line in Coconut source)
        elementAttributes: T.Mapping[T.Any, str]=frozendict(),  #76 (line in Coconut source)
        elementNodes: _coconut.typing.Iterable[(_coconut.typing.Union[Node, Element, str])]=()  #77 (line in Coconut source)
        ) -> Element:  #78 (line in Coconut source)
        return makedata(cls, toName(elementName), Attributes({toName(name): value for name, value in elementAttributes.items()}), list(map(toNode, elementNodes)))  # type: ignore  #79 (line in Coconut source)


    @_coconut_tco  #86 (line in Coconut source)
    def __toMarkup__(self) -> T.Any:  #86 (line in Coconut source)
        """The element as HTML, where some can't have an end tag."""  #87 (line in Coconut source)
        from prelude.Text.XML.Markup import elementMarkup  #88 (line in Coconut source)
        return _coconut_tail_call_of(elementMarkup)(self)  #89 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('elementName', 'elementAttributes', 'elementNodes'))  #89 (line in Coconut source)

@deriving(Ord, Read)  #92 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('Node'))  #93 (line in Coconut source)
class _coconut_union_Node(_coconut.union_base):  #93 (line in Coconut source)
    """
    data Node = NodeElement Element | NodeInstruction Instruction | NodeContent Text | NodeComment Text
    """  #96 (line in Coconut source)
    __slots__ = ()  #93 (line in Coconut source)
    if TYPE_CHECKING:  #93 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NodeElement], _coconut.typing.Type[NodeInstruction], _coconut.typing.Type[NodeContent], _coconut.typing.Type[NodeComment]], ...]]'  #93 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Node]]'  #93 (line in Coconut source)
    else:  #93 (line in Coconut source)
        _coconut_union_variants = ('NodeElement', 'NodeInstruction', 'NodeContent', 'NodeComment')  #93 (line in Coconut source)

    @_coconut_tco  #103 (line in Coconut source)
    def __toMarkup__(self: Node) -> T.Any:  # pyright: ignore[reportGeneralTypeIssues]  #103 (line in Coconut source)
        from prelude.Text.XML.Markup import nodeMarkup  #104 (line in Coconut source)
        return _coconut_tail_call_of(nodeMarkup)(T.cast(T.Any, self))  #105 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #93 (line in Coconut source)
class NodeElement(_coconut_union_Node, _coconut.NamedTuple("NodeElement", [("element", 'Element')]), _coconut.union_variant):  #97 (line in Coconut source)
    __slots__ = ()  #97 (line in Coconut source)
    _coconut_is_data = True  #97 (line in Coconut source)
    __match_args__ = ('element',)  #97 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #97 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #97 (line in Coconut source)
    def __eq__(self, other):  #97 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #97 (line in Coconut source)
    def __hash__(self):  #97 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #97 (line in Coconut source)
    if not TYPE_CHECKING:  #97 (line in Coconut source)
        element: Element  #97 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #97 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #97 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #97 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #97 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #97 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element,) = _coconut.data_field_getters(1)  #97 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #97 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element',))  #97 (line in Coconut source)
class NodeInstruction(_coconut_union_Node, _coconut.NamedTuple("NodeInstruction", [("instruction", 'Instruction')]), _coconut.union_variant):  #98 (line in Coconut source)
    __slots__ = ()  #98 (line in Coconut source)
    _coconut_is_data = True  #98 (line in Coconut source)
    __match_args__ = ('instruction',)  #98 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #98 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #98 (line in Coconut source)
    def __eq__(self, other):  #98 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #98 (line in Coconut source)
    def __hash__(self):  #98 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #98 (line in Coconut source)
    if not TYPE_CHECKING:  #98 (line in Coconut source)
        instruction: Instruction  #98 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #98 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #98 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #98 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #98 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #98 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (instruction,) = _coconut.data_field_getters(1)  #98 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #98 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('instruction',))  #98 (line in Coconut source)
class NodeContent(_coconut_union_Node, _coconut.NamedTuple("NodeContent", [("content", 'str')]), _coconut.union_variant):  #99 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    _coconut_is_data = True  #99 (line in Coconut source)
    __match_args__ = ('content',)  #99 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #99 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #99 (line in Coconut source)
    def __eq__(self, other):  #99 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #99 (line in Coconut source)
    def __hash__(self):  #99 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #99 (line in Coconut source)
    if not TYPE_CHECKING:  #99 (line in Coconut source)
        content: str  #99 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #99 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #99 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #99 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #99 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #99 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (content,) = _coconut.data_field_getters(1)  #99 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #99 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('content',))  #99 (line in Coconut source)
class NodeComment(_coconut_union_Node, _coconut.NamedTuple("NodeComment", [("comment", 'str')]), _coconut.union_variant):  #100 (line in Coconut source)
    __slots__ = ()  #100 (line in Coconut source)
    _coconut_is_data = True  #100 (line in Coconut source)
    __match_args__ = ('comment',)  #100 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #100 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #100 (line in Coconut source)
    def __eq__(self, other):  #100 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #100 (line in Coconut source)
    def __hash__(self):  #100 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #100 (line in Coconut source)
    if not TYPE_CHECKING:  #100 (line in Coconut source)
        comment: str  #100 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #100 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #100 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #100 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #100 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #100 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (comment,) = _coconut.data_field_getters(1)  #100 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #100 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('comment',))  #100 (line in Coconut source)

if TYPE_CHECKING:  #93 (line in Coconut source)
    Node: _coconut.typing.TypeAlias = NodeElement | NodeInstruction | NodeContent | NodeComment  #93 (line in Coconut source)
else:  #93 (line in Coconut source)
    _coconut_union_Node.__union_variants__ = (NodeElement, NodeInstruction, NodeContent, NodeComment)  #93 (line in Coconut source)
    _coconut_union_Node.__union__ = _coconut_union_Node  #93 (line in Coconut source)
    Node = _coconut_union_Node  #93 (line in Coconut source)

if TYPE_CHECKING:  #108 (line in Coconut source)
    def toNode(x: _coconut.typing.Union[Node, Element, str]) -> Node:  #108 (line in Coconut source)
        """
    toNode :: IsString Node => String -> Node
    -- a node from text, or from an element; nodes stay as they are
    """  #108 (line in Coconut source)

        if _coconut.isinstance(x, str):  #114 (line in Coconut source)
            _coconut_case_x_0 = x  #114 (line in Coconut source)
            return NodeContent(_coconut_case_x_0)  #114 (line in Coconut source)
        if _coconut.isinstance(x, Element):  #115 (line in Coconut source)
            _coconut_case_x_1 = x  #115 (line in Coconut source)
            return NodeElement(_coconut_case_x_1)  #115 (line in Coconut source)
        node = x  #116 (line in Coconut source)
        return node  #116 (line in Coconut source)


else:  #108 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": '_coconut.typing.Union[Node, Element, str]', "return": 'Node'})  #108 (line in Coconut source)
    def toNode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #108 (line in Coconut source)
        """
    toNode :: IsString Node => String -> Node
    -- a node from text, or from an element; nodes stay as they are
    """  #108 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #108 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #108 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #108 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #108 (line in Coconut source)
        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #114 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #114 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #114 (line in Coconut source)
                    if not _coconut_match_kwargs:  #114 (line in Coconut source)
                        _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                x = _coconut_match_set_name_x  #114 (line in Coconut source)

                return NodeContent(x)  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #115 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, Element):  #115 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                x = _coconut_match_set_name_x  #115 (line in Coconut source)

                return NodeElement(x)  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("node" in _coconut_match_kwargs)):  #116 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("node")  #116 (line in Coconut source)
                _coconut_match_set_name_node = _coconut_match_temp_2  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                node = _coconut_match_set_name_node  #116 (line in Coconut source)

                return node  #116 (line in Coconut source)



        if _coconut_match_check_0 is False:  #108 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toNode', _coconut_match_args, _coconut_match_kwargs)  #108 (line in Coconut source)




class Document(_coconut.NamedTuple("Document", [("documentPrologue", 'Prologue'), ("documentRoot", 'Element'), ("documentEpilogue", '_coconut.typing.Sequence[Miscellaneous]')])):  #119 (line in Coconut source)
    """
    data Document = Document {documentPrologue :: Prologue, documentRoot :: Element, documentEpilogue :: [Miscellaneous]}
    """  #126 (line in Coconut source)

    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('documentPrologue', 'documentRoot', 'documentEpilogue')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        documentPrologue: Prologue  #119 (line in Coconut source)
        documentRoot: Element  #119 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (documentPrologue, documentRoot, documentEpilogue,) = _coconut.data_field_getters(3)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    def __new__(cls,  #119 (line in Coconut source)
        documentPrologue: Prologue,  #120 (line in Coconut source)
        documentRoot: Element,  #121 (line in Coconut source)
        documentEpilogue: _coconut.typing.Sequence[Miscellaneous]=()):  #122 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (documentPrologue, documentRoot, documentEpilogue))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #119 (line in Coconut source)
        _field_defaults = {"documentEpilogue": __new__.__defaults__[0]}  #119 (line in Coconut source)

    @_coconut_tco  #128 (line in Coconut source)
    def __toMarkup__(self) -> T.Any:  #128 (line in Coconut source)
        """As HTML, with a doctype."""  #129 (line in Coconut source)
        from prelude.Text.XML.Markup import documentMarkup  #130 (line in Coconut source)
        return _coconut_tail_call_of(documentMarkup)(self)  #131 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('documentPrologue', 'documentRoot', 'documentEpilogue'))  #131 (line in Coconut source)

class UnresolvedEntityException(Exception):  #134 (line in Coconut source)
    """
    data UnresolvedEntityException = UnresolvedEntityException (Set Text)
    -- the names of entities that it's not known what they stand for
    """  #138 (line in Coconut source)

    def __init__(self, entities: T.FrozenSet[str]) -> None:  #140 (line in Coconut source)
        super().__init__(entities)  #141 (line in Coconut source)
        self.entities = entities  # NOQA (an exception's fields)  #142 (line in Coconut source)


    def __str__(self) -> str:  #144 (line in Coconut source)
        return f"Unresolved entities: {', '.join(sorted(self.entities))}"  #144 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #144 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #144 (line in Coconut source)

class XMLException(Exception):  #147 (line in Coconut source)
    """
    data XMLException = InvalidXMLFile FilePath SomeException
    -- what's wrong with a file
    """  #151 (line in Coconut source)

    def __init__(self, path: str, error: Exception) -> None:  #153 (line in Coconut source)
        super().__init__(path, error)  #154 (line in Coconut source)
        self.path = path  # NOQA (an exception's fields)  #155 (line in Coconut source)
        self.error = error  # NOQA (an exception's fields)  #156 (line in Coconut source)


    def __str__(self) -> str:  #158 (line in Coconut source)
        return f"Error parsing XML file {self.path}: {self.error}"  #158 (line in Coconut source)


    # To and from the types that keep entities:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #158 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #158 (line in Coconut source)

@_coconut_tco  #164 (line in Coconut source)
def toXMLDocument(document: Document) -> _X.Document:  #164 (line in Coconut source)
    """
    toXMLDocument :: Document -> X.Document
    """  #167 (line in Coconut source)
    return _coconut_tail_call_of(_to_document)(RenderSettings(), document)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toXMLDocument)  #164 (line in Coconut source)


@_coconut_tco  #171 (line in Coconut source)
def _to_document(settings: RenderSettings, document: Document) -> _X.Document:  #171 (line in Coconut source)
    return _coconut_tail_call_of(_X.Document)(  #172 (line in Coconut source)
        document.documentPrologue,  #173 (line in Coconut source)
        _to_element(settings, document.documentRoot),  #174 (line in Coconut source)
        document.documentEpilogue)  #175 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_document)  #171 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def toXMLElement(element: Element) -> _X.Element:  #179 (line in Coconut source)
    """
    toXMLElement :: Element -> X.Element
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(_to_element)(RenderSettings(), element)  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toXMLElement)  #179 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def _to_element(settings: RenderSettings, element: Element) -> _X.Element:  #186 (line in Coconut source)
    @_coconut_tco  #187 (line in Coconut source)
    def _coconut_where_make_0(element: Element, nodes: T.List[_X.Node]) -> _X.Element:  #187 (line in Coconut source)
        return _coconut_tail_call_of(_X.Element)(  #188 (line in Coconut source)
            element.elementName, [  #189 (line in Coconut source)
                (name, [ContentText(value),])  #191 (line in Coconut source)
                for name,  #192 (line in Coconut source)
                value in settings.rsAttrOrder(  #193 (line in Coconut source)
                    element.elementName, element.elementAttributes)],  #194 (line in Coconut source)
            nodes)  #197 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_make_0, None, lambda: {"Element": lambda: Element, "T": lambda: T, "_X": lambda: _X})  #188 (line in Coconut source)


    return _coconut_tail_call_of(_U._convert)(_coconut_where_make_0, _X.NodeElement, toXMLNode, element)  #187 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_element)  #186 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def toXMLNode(node: Node) -> _X.Node:  #201 (line in Coconut source)
        """
    toXMLNode :: Node -> X.Node
    """  #201 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #201 (line in Coconut source)
            if _coconut.isinstance(node, NodeElement) or _coconut.isinstance(node, NodeInstruction) or _coconut.isinstance(node, NodeContent) or _coconut.isinstance(node, NodeComment):  #201 (line in Coconut source)
                pass  #201 (line in Coconut source)
            else:  #201 (line in Coconut source)
                _coconut.match_must_be_total(node)  #201 (line in Coconut source)
        if _coconut.isinstance(node, NodeElement):  #206 (line in Coconut source)
            element = node.element  #206 (line in Coconut source)
            return _X.NodeElement(toXMLElement(element))  #206 (line in Coconut source)
        if _coconut.isinstance(node, NodeInstruction):  #207 (line in Coconut source)
            instruction = node.instruction  #207 (line in Coconut source)
            return _X.NodeInstruction(instruction)  #207 (line in Coconut source)
        if _coconut.isinstance(node, NodeContent):  #208 (line in Coconut source)
            _coconut_case_text_0 = node.content  #208 (line in Coconut source)
            return _X.NodeContent(ContentText(_coconut_case_text_0))  #208 (line in Coconut source)
        if _coconut.isinstance(node, NodeComment):  #209 (line in Coconut source)
            _coconut_case_text_1 = node.comment  #209 (line in Coconut source)
            return _X.NodeComment(_coconut_case_text_1)  #209 (line in Coconut source)


        raise _coconut.NotImplementedError  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": '_X.Node'})  #201 (line in Coconut source)
    def toXMLNode(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)
        """
    toXMLNode :: Node -> X.Node
    """  #201 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        if not _coconut_match_check_1:  #206 (line in Coconut source)
            if _coconut_match_args_len == 1:  #206 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #206 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, NodeElement):  #206 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_data_fields(_coconut_match_temp_3, NodeElement, 'NodeElement', 1)  #206 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #206 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_4[0]  #206 (line in Coconut source)
                        if not _coconut_match_kwargs:  #206 (line in Coconut source)
                            _coconut_match_check_1 = True  #206 (line in Coconut source)
            if _coconut_match_check_1:  #206 (line in Coconut source)
                element = _coconut_match_set_name_element  #206 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeElement)(toXMLElement(element))  #206 (line in Coconut source)

        if not _coconut_match_check_1:  #207 (line in Coconut source)
            if _coconut_match_args_len == 1:  #207 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #207 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, NodeInstruction):  #207 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_data_fields(_coconut_match_temp_5, NodeInstruction, 'NodeInstruction', 1)  #207 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #207 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_6[0]  #207 (line in Coconut source)
                        if not _coconut_match_kwargs:  #207 (line in Coconut source)
                            _coconut_match_check_1 = True  #207 (line in Coconut source)
            if _coconut_match_check_1:  #207 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #207 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeInstruction)(instruction)  #207 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            if _coconut_match_args_len == 1:  #208 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, NodeContent):  #208 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_data_fields(_coconut_match_temp_7, NodeContent, 'NodeContent', 1)  #208 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #208 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_8[0]  #208 (line in Coconut source)
                        if not _coconut_match_kwargs:  #208 (line in Coconut source)
                            _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                text = _coconut_match_set_name_text  #208 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeContent)(ContentText(text))  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #209 (line in Coconut source)
            if _coconut_match_args_len == 1:  #209 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #209 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, NodeComment):  #209 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_data_fields(_coconut_match_temp_9, NodeComment, 'NodeComment', 1)  #209 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #209 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_10[0]  #209 (line in Coconut source)
                        if not _coconut_match_kwargs:  #209 (line in Coconut source)
                            _coconut_match_check_1 = True  #209 (line in Coconut source)
            if _coconut_match_check_1:  #209 (line in Coconut source)
                text = _coconut_match_set_name_text  #209 (line in Coconut source)

                return _coconut_tail_call_of(_X.NodeComment)(text)  #209 (line in Coconut source)



        if _coconut_match_check_1 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toXMLNode', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




def _unresolved(element: _X.Element) -> T.FrozenSet[str]:  #212 (line in Coconut source)
    """The entities that are in an element's text and attributes."""  #213 (line in Coconut source)
    return frozenset(  #214 (line in Coconut source)
        (content.name  #215 (line in Coconut source)
        for event in _U.elementToEvents(element)  #216 (line in Coconut source)
        for content in _contents_of(event)  #217 (line in Coconut source)
        if (isinstance)(content, ContentEntity)))  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unresolved)  #212 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    def _contents_of(event: _X.Event) -> _coconut.typing.Iterable[Content]:  #222 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _X.EventContent, '_X.EventContent', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _X.EventBeginElement, '_X.EventBeginElement', 2)  # type: _coconut_matched_fields  #225 (line in Coconut source)
        if _coconut.isinstance(event, _X.EventContent):  #224 (line in Coconut source)
            _coconut_case_content_0 = _coconut.data_fields_tuple(_coconut.fields_of(_X.EventContent)(event))[0]  #224 (line in Coconut source)
            return [_coconut_case_content_0,]  #224 (line in Coconut source)
        if _coconut.isinstance(event, _X.EventBeginElement):  #225 (line in Coconut source)
            attributes = _coconut.data_fields_tuple(_coconut.fields_of(_X.EventBeginElement)(event))[1]  #225 (line in Coconut source)
            return [content for _, contents in attributes for content in contents]  #226 (line in Coconut source)
        return []  #228 (line in Coconut source)


else:  #222 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": '_X.Event', "return": '_coconut.typing.Iterable[Content]'})  #222 (line in Coconut source)
    def _contents_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #222 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #222 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #222 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #222 (line in Coconut source)
        if not _coconut_match_check_2:  #224 (line in Coconut source)
            if _coconut_match_args_len == 1:  #224 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #224 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_11, _X.EventContent):  #224 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, _X.EventContent, '_X.EventContent', 1)  # type: _coconut_matched_fields  #224 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #224 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_12[0]  #224 (line in Coconut source)
                        if not _coconut_match_kwargs:  #224 (line in Coconut source)
                            _coconut_match_check_2 = True  #224 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #224 (line in Coconut source)
                        _coconut_match_check_2 = None  #224 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_11, _X.EventContent, '_X.EventContent', 1, ())  #224 (line in Coconut source)
            if _coconut_match_check_2:  #224 (line in Coconut source)
                content = _coconut_match_set_name_content  #224 (line in Coconut source)

                return [content,]  #224 (line in Coconut source)

        if not _coconut_match_check_2:  #225 (line in Coconut source)
            if _coconut_match_args_len == 1:  #225 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #225 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_13, _X.EventBeginElement):  #225 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_13, _X.EventBeginElement, '_X.EventBeginElement', 2)  # type: _coconut_matched_fields  #225 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #225 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_14[1]  #225 (line in Coconut source)
                        if not _coconut_match_kwargs:  #225 (line in Coconut source)
                            _coconut_match_check_2 = True  #225 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_14 is None:  #225 (line in Coconut source)
                        _coconut_match_check_2 = None  #225 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_13, _X.EventBeginElement, '_X.EventBeginElement', 2, ())  #225 (line in Coconut source)
            if _coconut_match_check_2:  #225 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #225 (line in Coconut source)

                return [content for _, contents in attributes for content in contents]  #226 (line in Coconut source)

        if not _coconut_match_check_2:  #228 (line in Coconut source)
            if _coconut_match_args_len == 1:  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_2 = True  #228 (line in Coconut source)
            if _coconut_match_check_2:  #228 (line in Coconut source)

                return []  #228 (line in Coconut source)



        if not _coconut_match_check_2:  #222 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _contents_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #222 (line in Coconut source)




@_coconut_tco  #231 (line in Coconut source)
def fromXMLDocument(document: _X.Document) -> Either[T.FrozenSet[str], Document]:  #231 (line in Coconut source)
    """
    fromXMLDocument :: X.Document -> Either (Set Text) Document
    -- or the names of entities that aren't known
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #236 (line in Coconut source)
        lambda root: Document(document.documentPrologue, root, document.documentEpilogue),  #237 (line in Coconut source)
        fromXMLElement(document.documentRoot))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLDocument)  #231 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def fromXMLElement(element: _X.Element) -> Either[T.FrozenSet[str], Element]:  #242 (line in Coconut source)
    """
    fromXMLElement :: X.Element -> Either (Set Text) Element
    """  #245 (line in Coconut source)
    _coconut_where_unresolved_0 = _unresolved(element)  #251 (line in Coconut source)


    if _coconut_where_unresolved_0:  #247 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_coconut_where_unresolved_0)  #247 (line in Coconut source)
    return _coconut_tail_call_of(Right)(_U._convert(_from_element, NodeElement, _from_node, element))  #249 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLElement)  #242 (line in Coconut source)


def _from_element(element: _X.Element, nodes: T.List[Node]) -> Element:  #254 (line in Coconut source)
    # (makedata, since the names and nodes don't need to be made into what they are already)
    _coconut_where_attributes_0 = Attributes(  #257 (line in Coconut source)
        {name: _X._flat(contents) for name, contents in element.elementAttributes})  #258 (line in Coconut source)


    return makedata(Element, element.elementName, _coconut_where_attributes_0, nodes)  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_element)  #254 (line in Coconut source)


if TYPE_CHECKING:  #262 (line in Coconut source)
    def _from_node(node: _X.Node) -> Node:  #262 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #262 (line in Coconut source)
            if _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeElement, 1)[0] or _X.NodeElement) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeInstruction, 1)[0] or _X.NodeInstruction) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeContent, 1)[0] or _X.NodeContent) or _coconut.isinstance(node, _coconut.unhandled_data_type(_X.NodeComment, 1)[0] or _X.NodeComment):  #262 (line in Coconut source)
                pass  #262 (line in Coconut source)
            else:  #262 (line in Coconut source)
                _coconut.match_must_be_total(node)  #262 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _X.NodeElement, '_X.NodeElement', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _X.NodeInstruction, '_X.NodeInstruction', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _X.NodeContent, '_X.NodeContent', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _X.NodeComment, '_X.NodeComment', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
        if _coconut.isinstance(node, _X.NodeElement):  #264 (line in Coconut source)
            element = _coconut.data_fields_tuple(_coconut.fields_of(_X.NodeElement)(node))[0]  #264 (line in Coconut source)
            return NodeElement(  #264 (line in Coconut source)
                _from_element(element, list(map(_from_node, element.elementNodes))))  #265 (line in Coconut source)
        if _coconut.isinstance(node, _X.NodeInstruction):  #267 (line in Coconut source)
            instruction = _coconut.data_fields_tuple(_coconut.fields_of(_X.NodeInstruction)(node))[0]  #267 (line in Coconut source)
            return NodeInstruction(instruction)  #267 (line in Coconut source)
        if _coconut.isinstance(node, _X.NodeContent):  #268 (line in Coconut source)
            content = _coconut.data_fields_tuple(_coconut.fields_of(_X.NodeContent)(node))[0]  #268 (line in Coconut source)
            return NodeContent(_X._flat([content,]))  #268 (line in Coconut source)
        if _coconut.isinstance(node, _X.NodeComment):  #269 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(_X.NodeComment)(node))[0]  #269 (line in Coconut source)
            return NodeComment(text)  #269 (line in Coconut source)


        raise _coconut.NotImplementedError  #262 (line in Coconut source)
else:  #262 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": '_X.Node', "return": 'Node'})  #262 (line in Coconut source)
    def _from_node(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #262 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #262 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #262 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #262 (line in Coconut source)
        if not _coconut_match_check_3:  #264 (line in Coconut source)
            if _coconut_match_args_len == 1:  #264 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #264 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_15, _X.NodeElement):  #264 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_15, _X.NodeElement, '_X.NodeElement', 1)  # type: _coconut_matched_fields  #264 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #264 (line in Coconut source)
                        _coconut_match_set_name_element = _coconut_match_temp_16[0]  #264 (line in Coconut source)
                        if not _coconut_match_kwargs:  #264 (line in Coconut source)
                            _coconut_match_check_3 = True  #264 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_16 is None:  #264 (line in Coconut source)
                        _coconut_match_check_3 = None  #264 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_15, _X.NodeElement, '_X.NodeElement', 1, ())  #264 (line in Coconut source)
            if _coconut_match_check_3:  #264 (line in Coconut source)
                element = _coconut_match_set_name_element  #264 (line in Coconut source)

                return NodeElement(  #264 (line in Coconut source)
                    _from_element(element, list(map(_from_node, element.elementNodes))))  #265 (line in Coconut source)

        if not _coconut_match_check_3:  #267 (line in Coconut source)
            if _coconut_match_args_len == 1:  #267 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #267 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_17, _X.NodeInstruction):  #267 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_fields(_coconut_match_temp_17, _X.NodeInstruction, '_X.NodeInstruction', 1)  # type: _coconut_matched_fields  #267 (line in Coconut source)
                    if _coconut_match_temp_18 is not None:  #267 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_18[0]  #267 (line in Coconut source)
                        if not _coconut_match_kwargs:  #267 (line in Coconut source)
                            _coconut_match_check_3 = True  #267 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_18 is None:  #267 (line in Coconut source)
                        _coconut_match_check_3 = None  #267 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_17, _X.NodeInstruction, '_X.NodeInstruction', 1, ())  #267 (line in Coconut source)
            if _coconut_match_check_3:  #267 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #267 (line in Coconut source)

                return NodeInstruction(instruction)  #267 (line in Coconut source)

        if not _coconut_match_check_3:  #268 (line in Coconut source)
            if _coconut_match_args_len == 1:  #268 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0]  #268 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_19, _X.NodeContent):  #268 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, _X.NodeContent, '_X.NodeContent', 1)  # type: _coconut_matched_fields  #268 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #268 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_20[0]  #268 (line in Coconut source)
                        if not _coconut_match_kwargs:  #268 (line in Coconut source)
                            _coconut_match_check_3 = True  #268 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #268 (line in Coconut source)
                        _coconut_match_check_3 = None  #268 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_19, _X.NodeContent, '_X.NodeContent', 1, ())  #268 (line in Coconut source)
            if _coconut_match_check_3:  #268 (line in Coconut source)
                content = _coconut_match_set_name_content  #268 (line in Coconut source)

                return NodeContent(_X._flat([content,]))  #268 (line in Coconut source)

        if not _coconut_match_check_3:  #269 (line in Coconut source)
            if _coconut_match_args_len == 1:  #269 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #269 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_21, _X.NodeComment):  #269 (line in Coconut source)
                    _coconut_match_temp_22 = _coconut_match_fields(_coconut_match_temp_21, _X.NodeComment, '_X.NodeComment', 1)  # type: _coconut_matched_fields  #269 (line in Coconut source)
                    if _coconut_match_temp_22 is not None:  #269 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_22[0]  #269 (line in Coconut source)
                        if not _coconut_match_kwargs:  #269 (line in Coconut source)
                            _coconut_match_check_3 = True  #269 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_22 is None:  #269 (line in Coconut source)
                        _coconut_match_check_3 = None  #269 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_21, _X.NodeComment, '_X.NodeComment', 1, ())  #269 (line in Coconut source)
            if _coconut_match_check_3:  #269 (line in Coconut source)
                text = _coconut_match_set_name_text  #269 (line in Coconut source)

                return NodeComment(text)  #269 (line in Coconut source)



        if not _coconut_match_check_3:  #262 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_node', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #262 (line in Coconut source)




@_coconut_tco  #272 (line in Coconut source)
def fromXMLNode(node: _X.Node) -> Either[T.FrozenSet[str], Node]:  #272 (line in Coconut source)
    """
    fromXMLNode :: X.Node -> Either (Set Text) Node
    """  #275 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(((lambda _coconut_obj: _coconut_obj.elementNodes[0]) if TYPE_CHECKING else _coconut_attritemgetter('elementNodes', (False, (0)))), fromXMLElement(_X.Element(toName("_"), [], [node,])))  #276 (line in Coconut source)


# Reading:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromXMLNode)  #272 (line in Coconut source)


@_coconut_tco  #282 (line in Coconut source)
def _resolved(document: _X.Document) -> Document:  #282 (line in Coconut source)
    """Raises an UnresolvedEntityException."""  #283 (line in Coconut source)
    _coconut_case_match_to_0 = fromXMLDocument(document)  #284 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #285 (line in Coconut source)
    if TYPE_CHECKING:  #285 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #285 (line in Coconut source)
        _coconut_match_set_name_found = _coconut.unmatched  #285 (line in Coconut source)
        found = _coconut.unmatched  #285 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #285 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #285 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #285 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_match_temp_23[0]  #285 (line in Coconut source)
            _coconut_case_match_check_0 = True  #285 (line in Coconut source)
    if _coconut_case_match_check_0:  #285 (line in Coconut source)
        found = _coconut_match_set_name_found  #285 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #285 (line in Coconut source)
        return found  #285 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #286 (line in Coconut source)
        if TYPE_CHECKING:  #286 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #286 (line in Coconut source)
            _coconut_match_set_name_entities = _coconut.unmatched  #286 (line in Coconut source)
            entities = _coconut.unmatched  #286 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #286 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #286 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #286 (line in Coconut source)
                _coconut_match_set_name_entities = _coconut_match_temp_24[0]  #286 (line in Coconut source)
                _coconut_case_match_check_0 = True  #286 (line in Coconut source)
        if _coconut_case_match_check_0:  #286 (line in Coconut source)
            entities = _coconut_match_set_name_entities  #286 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #286 (line in Coconut source)
            return _coconut_tail_call_of(_raise)(UnresolvedEntityException(entities))  #286 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #284 (line in Coconut source)
        if TYPE_CHECKING:  #284 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #284 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #284 (line in Coconut source)
                _coconut.match_already_handled()  #284 (line in Coconut source)
            else:  #284 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #284 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #284 (line in Coconut source)

    raise _coconut_MatchError('match fromXMLDocument(document):', _coconut_case_match_to_0)  #284 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_resolved)  #282 (line in Coconut source)


def _raise(err: Exception) -> T.Any:  #289 (line in Coconut source)
    raise err  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #289 (line in Coconut source)


@_coconut_tco  #293 (line in Coconut source)
def parseText_(settings: ParseSettings, text: str) -> Document:  #293 (line in Coconut source)
    """
    parseText_ :: ParseSettings -> Text -> Document
    -- raises what parseText returns
    """  #297 (line in Coconut source)
    return _coconut_tail_call_of(_resolved)(_U.parseText_(settings, text))  #298 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText_)  #293 (line in Coconut source)


@_coconut_tco  #301 (line in Coconut source)
def parseText(settings: ParseSettings, text: str) -> Either[Exception, Document]:  #301 (line in Coconut source)
    """
    parseText :: ParseSettings -> Text -> Either SomeException Document
    -- or a ParseError, an InvalidEventStream, or an UnresolvedEntityException
    """  #305 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseText_(settings, text))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText)  #301 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def parseLBS_(settings: ParseSettings, document: bytes) -> Document:  #309 (line in Coconut source)
    """
    parseLBS_ :: ParseSettings -> ByteString -> Document
    """  #312 (line in Coconut source)
    return _coconut_tail_call_of(_resolved)(_U.parseLBS_(settings, document))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS_)  #309 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def parseLBS(settings: ParseSettings, document: bytes) -> Either[Exception, Document]:  #316 (line in Coconut source)
    """
    parseLBS :: ParseSettings -> ByteString -> Either SomeException Document
    -- in the encoding that the document says it's in, or else in UTF-8
    """  #320 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseLBS_(settings, document))  #321 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS)  #316 (line in Coconut source)


@_coconut_tco  #324 (line in Coconut source)
def readFile(settings: ParseSettings, path: str) -> IO[Document]:  #324 (line in Coconut source)
    """
    readFile :: ParseSettings -> FilePath -> IO Document
    -- throws an XMLException if it isn't one
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_B.readFile(path),  #329 (line in Coconut source)
        (lambda bs: either(  #330 (line in Coconut source)
            lambda err: throwIO(XMLException(path, err)), IO.__pure__, parseLBS(settings, bs))))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #324 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def fromEvents() -> ConduitT[_U.EventPos, T.Any, Document]:  #336 (line in Coconut source)
    """
    fromEvents :: MonadThrow m => ConduitT EventPos o m Document
    """  #339 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.fromEvents())  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEvents)  #336 (line in Coconut source)


@_coconut_tco  #343 (line in Coconut source)
def sinkDoc(settings: ParseSettings) -> ConduitT[bytes, T.Any, Document]:  #343 (line in Coconut source)
    """
    sinkDoc :: MonadThrow m => ParseSettings -> ConduitT ByteString o m Document
    """  #346 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.sinkDoc(settings))  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkDoc)  #343 (line in Coconut source)


@_coconut_tco  #350 (line in Coconut source)
def sinkTextDoc(settings: ParseSettings) -> ConduitT[str, T.Any, Document]:  #350 (line in Coconut source)
    """
    sinkTextDoc :: MonadThrow m => ParseSettings -> ConduitT Text o m Document
    """  #353 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_resolved, _U.sinkTextDoc(settings))  #354 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkTextDoc)  #350 (line in Coconut source)


@_coconut_tco  #360 (line in Coconut source)
def renderText(settings: RenderSettings, document: Document) -> str:  #360 (line in Coconut source)
    """
    renderText :: RenderSettings -> Document -> Text
    """  #363 (line in Coconut source)
    return _coconut_tail_call_of(_U._render_document)(settings, _to_document(settings, document))  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #360 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def renderLBS(settings: RenderSettings, document: Document) -> bytes:  #367 (line in Coconut source)
    """
    renderLBS :: RenderSettings -> Document -> ByteString
    """  #370 (line in Coconut source)
    return _coconut_tail_call_of(renderText(settings, document).encode)()  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderLBS)  #367 (line in Coconut source)


@_coconut_tco  #374 (line in Coconut source)
def renderBytes(  #374 (line in Coconut source)
    settings: RenderSettings,  #375 (line in Coconut source)
    document: Document  #376 (line in Coconut source)
    ) -> ConduitT[T.Any, bytes, T.Any]:  #377 (line in Coconut source)
    """
    renderBytes :: PrimMonad m => RenderSettings -> Document -> ConduitT i ByteString m ()
    """  #380 (line in Coconut source)
    return _coconut_tail_call_of(_U.renderBytes)(settings, _to_document(settings, document))  #381 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBytes)  #374 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def writeFile(settings: RenderSettings, path: str, document: Document) -> IO[T.Any]:  #384 (line in Coconut source)
    """
    writeFile :: RenderSettings -> FilePath -> Document -> IO ()
    """  #387 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, renderLBS(settings, document))  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #384 (line in Coconut source)


__all__ = [  #391 (line in Coconut source)
    "Attributes",  #392 (line in Coconut source)
    "Content",  #393 (line in Coconut source)
    "ContentEntity",  #394 (line in Coconut source)
    "ContentText",  #395 (line in Coconut source)
    "Doctype",  #396 (line in Coconut source)
    "ExternalID",  #397 (line in Coconut source)
    "Instruction",  #398 (line in Coconut source)
    "MiscComment",  #399 (line in Coconut source)
    "MiscInstruction",  #400 (line in Coconut source)
    "Miscellaneous",  #401 (line in Coconut source)
    "Name",  #402 (line in Coconut source)
    "Prologue",  #403 (line in Coconut source)
    "PublicID",  #404 (line in Coconut source)
    "SystemID",  #405 (line in Coconut source)
    "toName",  #406 (line in Coconut source)
    "ParseSettings",  #407 (line in Coconut source)
    "RenderSettings",  #408 (line in Coconut source)
    "decodeHtmlEntities",  #409 (line in Coconut source)
    "decodeXmlEntities",  #410 (line in Coconut source)
    "orderAttrs",  #411 (line in Coconut source)
    "Element",  #412 (line in Coconut source)
    "Node",  #413 (line in Coconut source)
    "toNode",  #414 (line in Coconut source)
    "Document",  #415 (line in Coconut source)
    "UnresolvedEntityException",  #416 (line in Coconut source)
    "XMLException",  #417 (line in Coconut source)
    "toXMLDocument",  #418 (line in Coconut source)
    "toXMLElement",  #419 (line in Coconut source)
    "toXMLNode",  #420 (line in Coconut source)
    "fromXMLDocument",  #421 (line in Coconut source)
    "fromXMLElement",  #422 (line in Coconut source)
    "fromXMLNode",  #423 (line in Coconut source)
    "parseText_",  #424 (line in Coconut source)
    "parseText",  #425 (line in Coconut source)
    "parseLBS_",  #426 (line in Coconut source)
    "parseLBS",  #427 (line in Coconut source)
    "readFile",  #428 (line in Coconut source)
    "fromEvents",  #429 (line in Coconut source)
    "sinkDoc",  #430 (line in Coconut source)
    "sinkTextDoc",  #431 (line in Coconut source)
    "renderText",  #432 (line in Coconut source)
    "renderLBS",  #433 (line in Coconut source)
    "renderBytes",  #434 (line in Coconut source)
    "writeFile",  #435 (line in Coconut source)
    "NodeElement",  #436 (line in Coconut source)
    "NodeInstruction",  #437 (line in Coconut source)
    "NodeContent",  #438 (line in Coconut source)
    "NodeComment"]  #439 (line in Coconut source)
