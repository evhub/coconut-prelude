#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x3fa34ee2

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Text/XML/Unresolved.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.XML.Unresolved (from the xml-conduit package): whole documents, in the types of
Data.XML.Types, where references to entities that aren't known are left as they are. It's
like Text.XML, whose types are simpler, otherwise.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)
from itertools import groupby as _groupby  #8 (line in Coconut source)

from prelude.base.classes import fmap  #10 (line in Coconut source)
from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.classes import pure  #10 (line in Coconut source)
from prelude.base.classes import seqM  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.types import Either  #13 (line in Coconut source)
from prelude.base.types import Just  #13 (line in Coconut source)
from prelude.base.types import Left  #13 (line in Coconut source)
from prelude.base.types import Maybe  #13 (line in Coconut source)
from prelude.base.types import Nothing  #13 (line in Coconut source)
from prelude.base.types import Right  #13 (line in Coconut source)
from prelude.base.types import maybe  #13 (line in Coconut source)
from prelude.base.types import nothing  #13 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #14 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #15 (line in Coconut source)
from prelude.Data.Conduit import await_  #15 (line in Coconut source)
from prelude.Data.Conduit import fuse  #15 (line in Coconut source)
from prelude.Data.Conduit import leftover  #15 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #16 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #16 (line in Coconut source)
import prelude.Data.ByteString as _B  #17 (line in Coconut source)
from prelude.Data.XML.Types import Attributes  #18 (line in Coconut source)
from prelude.Data.XML.Types import ContentText  #18 (line in Coconut source)
from prelude.Data.XML.Types import Doctype  #18 (line in Coconut source)
from prelude.Data.XML.Types import Document  #18 (line in Coconut source)
from prelude.Data.XML.Types import Element  #18 (line in Coconut source)
from prelude.Data.XML.Types import Event  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginDoctype  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginDocument  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventBeginElement  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventCDATA  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventComment  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventContent  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventEndDoctype  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventEndDocument  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventEndElement  #18 (line in Coconut source)
from prelude.Data.XML.Types import EventInstruction  #18 (line in Coconut source)
from prelude.Data.XML.Types import MiscComment  #18 (line in Coconut source)
from prelude.Data.XML.Types import MiscInstruction  #18 (line in Coconut source)
from prelude.Data.XML.Types import Miscellaneous  #18 (line in Coconut source)
from prelude.Data.XML.Types import Name  #18 (line in Coconut source)
from prelude.Data.XML.Types import Node  #18 (line in Coconut source)
from prelude.Data.XML.Types import NodeComment  #18 (line in Coconut source)
from prelude.Data.XML.Types import NodeContent  #18 (line in Coconut source)
from prelude.Data.XML.Types import NodeElement  #18 (line in Coconut source)
from prelude.Data.XML.Types import NodeInstruction  #18 (line in Coconut source)
from prelude.Data.XML.Types import Prologue  #18 (line in Coconut source)
import prelude.Text.XML.Stream.Parse as _P  #46 (line in Coconut source)
import prelude.Text.XML.Stream.Render as _R  #47 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import ParseSettings  #48 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import RenderSettings  #48 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _encoding_of  #48 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _parse_events  #48 (line in Coconut source)
from prelude.Text.XML.Stream.Internal import _render_events  #48 (line in Coconut source)
from prelude.Text.XML.Stream.Parse import EventPos  #55 (line in Coconut source)


# What can go wrong:


class InvalidEventStream(Exception):  #61 (line in Coconut source)
    """
    data InvalidEventStream
        = ContentAfterRoot EventPos
        | MissingRootElement
        | InvalidInlineDoctype EventPos
        | MissingEndElement Name (Maybe EventPos)
        | UnterminatedInlineDoctype
    -- the events aren't a document's; catch this for any of them
    """  #70 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _show_at(positioned: EventPos) -> str:  #73 (line in Coconut source)
    return _coconut_tail_call_of(maybe)("", lambda position: f"{position.__show__()}: ", positioned[0])  #73 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_at)  #73 (line in Coconut source)


class ContentAfterRoot(InvalidEventStream):  #76 (line in Coconut source)
    """There's something (this exception's argument) that isn't in the root element."""  #77 (line in Coconut source)

    def __str__(self) -> str:  #79 (line in Coconut source)
        return f"{_show_at(self.args[0])}Found content after root element: {self.args[0][1]!r}"  #79 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #79 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #79 (line in Coconut source)

class MissingRootElement(InvalidEventStream):  #82 (line in Coconut source)
    """There aren't any elements."""  #83 (line in Coconut source)

    def __str__(self) -> str:  #85 (line in Coconut source)
        return "Missing root element"  #85 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #85 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #85 (line in Coconut source)

class InvalidInlineDoctype(InvalidEventStream):  #88 (line in Coconut source)
    """There's something (this exception's argument) in the doctype."""  #89 (line in Coconut source)

    def __str__(self) -> str:  #91 (line in Coconut source)
        return f"{_show_at(self.args[0])}Invalid content inside doctype: {self.args[0][1]!r}"  #91 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #91 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #91 (line in Coconut source)

class UnterminatedInlineDoctype(InvalidEventStream):  #94 (line in Coconut source)
    """The doctype doesn't end."""  #95 (line in Coconut source)

    def __str__(self) -> str:  #97 (line in Coconut source)
        return "Unterminated doctype declaration"  #97 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #97 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #97 (line in Coconut source)

class MissingEndElement(InvalidEventStream):  #100 (line in Coconut source)
    """The element with this name (the first argument) doesn't end before something else (the second) does."""  #101 (line in Coconut source)

    @_coconut_tco  #103 (line in Coconut source)
    def __str__(self) -> str:  #103 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #103 (line in Coconut source)
            f"Document ended while expected end element for: {self.args[0].clark}",  #104 (line in Coconut source)
            lambda at: f"{_show_at(at)}Expected end element for: {self.args[0].clark}, but received: {at[1]!r}",  #105 (line in Coconut source)
            self.args[1])  #106 (line in Coconut source)


# Documents from events:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class _Open(_coconut.typing.NamedTuple("_Open", [("name", 'Name'), ("attributes", 'Attributes'), ("nodes", 'T.Any'), ("outer", '_coconut.typing.Optional[_Open]')])):  #113 (line in Coconut source)
    """An element that hasn't ended: its nodes so far, last first, and the one that it's in."""  #114 (line in Coconut source)


    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'nodes', 'outer')  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        name: Name  #113 (line in Coconut source)
        attributes: Attributes  #113 (line in Coconut source)
        nodes: T.Any  #113 (line in Coconut source)
        outer: _coconut.typing.Optional[_Open]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, nodes, outer,) = _coconut.data_field_getters(4)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'nodes', 'outer'))  #113 (line in Coconut source)

if TYPE_CHECKING:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    def _node_of(event: Event) -> _coconut.typing.Optional[Node]:  #117 (line in Coconut source)
        """The node that an event is, unless it's something else."""  #117 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #120 (line in Coconut source)
            content = _coconut.fields_of(EventContent)(event)[0]  #120 (line in Coconut source)
            return NodeContent(content)  #120 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #121 (line in Coconut source)
            _coconut_case_text_0 = _coconut.fields_of(EventCDATA)(event)[0]  #121 (line in Coconut source)
            return NodeContent(ContentText(_coconut_case_text_0))  #121 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #122 (line in Coconut source)
            _coconut_case_text_1 = _coconut.fields_of(EventComment)(event)[0]  #122 (line in Coconut source)
            return NodeComment(_coconut_case_text_1)  #122 (line in Coconut source)
        if _coconut.isinstance(event, EventInstruction):  #123 (line in Coconut source)
            instruction = _coconut.fields_of(EventInstruction)(event)[0]  #123 (line in Coconut source)
            return NodeInstruction(instruction)  #123 (line in Coconut source)
        return None  #124 (line in Coconut source)


else:  #117 (line in Coconut source)
    @_coconut_tco  #117 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": 'Event', "return": '_coconut.typing.Optional[Node]'})  #118 (line in Coconut source)
    def _node_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #117 (line in Coconut source)
        """The node that an event is, unless it's something else."""  #117 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #117 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #117 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #117 (line in Coconut source)
        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, EventContent):  #120 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #120 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_1[0]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                content = _coconut_match_set_name_content  #120 (line in Coconut source)

                return _coconut_tail_call_of(NodeContent)(content)  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, EventCDATA):  #121 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #121 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                text = _coconut_match_set_name_text  #121 (line in Coconut source)

                return _coconut_tail_call_of(NodeContent)(ContentText(text))  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #122 (line in Coconut source)
            if _coconut_match_args_len == 1:  #122 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #122 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, EventComment):  #122 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #122 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #122 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #122 (line in Coconut source)
                        if not _coconut_match_kwargs:  #122 (line in Coconut source)
                            _coconut_match_check_0 = True  #122 (line in Coconut source)
            if _coconut_match_check_0:  #122 (line in Coconut source)
                text = _coconut_match_set_name_text  #122 (line in Coconut source)

                return _coconut_tail_call_of(NodeComment)(text)  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            if _coconut_match_args_len == 1:  #123 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #123 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, EventInstruction):  #123 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_7[0]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #123 (line in Coconut source)

                return _coconut_tail_call_of(NodeInstruction)(instruction)  #123 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            if _coconut_match_args_len == 1:  #124 (line in Coconut source)
                if not _coconut_match_kwargs:  #124 (line in Coconut source)
                    _coconut_match_check_0 = True  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)

                return None  #124 (line in Coconut source)



        if _coconut_match_check_0 is False:  #117 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _node_of:', _coconut_match_args, _coconut_match_kwargs)  #117 (line in Coconut source)




@_coconut_tco  #127 (line in Coconut source)
def _finished(open: _Open) -> Element:  #127 (line in Coconut source)
    return _coconut_tail_call_of(Element)(open.name, open.attributes, _compressed(list(unfold(lambda cell: cell or None, open.nodes))[::-1]))  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #127 (line in Coconut source)


if TYPE_CHECKING:  #131 (line in Coconut source)
    def _is_text(node: Node) -> bool:  #131 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        if _coconut.isinstance(node, NodeContent) and _coconut.bool():  #133 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(NodeContent)(node)[0]  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ContentText)  #133 (line in Coconut source)
            return True  #133 (line in Coconut source)
        return False  #134 (line in Coconut source)


else:  #131 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'bool'})  #131 (line in Coconut source)
    def _is_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #131 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #131 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #131 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #131 (line in Coconut source)
        if not _coconut_match_check_1:  #133 (line in Coconut source)
            if _coconut_match_args_len == 1:  #133 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #133 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, NodeContent):  #133 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #133 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #133 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, ContentText):  #133 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #133 (line in Coconut source)
                                if not _coconut_match_kwargs:  #133 (line in Coconut source)
                                    _coconut_match_check_1 = True  #133 (line in Coconut source)
            if _coconut_match_check_1:  #133 (line in Coconut source)

                return True  #133 (line in Coconut source)

        if not _coconut_match_check_1:  #134 (line in Coconut source)
            if _coconut_match_args_len == 1:  #134 (line in Coconut source)
                if not _coconut_match_kwargs:  #134 (line in Coconut source)
                    _coconut_match_check_1 = True  #134 (line in Coconut source)
            if _coconut_match_check_1:  #134 (line in Coconut source)

                return False  #134 (line in Coconut source)



        if _coconut_match_check_1 is False:  #131 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_text:', _coconut_match_args, _coconut_match_kwargs)  #131 (line in Coconut source)




def _compressed(nodes: T.List[Node]) -> T.List[Node]:  #137 (line in Coconut source)
    """Joins text that's next to other text."""  #138 (line in Coconut source)
    return nodes if len(nodes) < 2 or not any((_is_text(first) and _is_text(second) for first, second in zip(nodes, nodes[1:]))) else [  #139 (line in Coconut source)
        node  #140 (line in Coconut source)
        for is_text, run in _groupby(nodes, _is_text)  #141 (line in Coconut source)
        for node in (  #142 (line in Coconut source)
            [NodeContent(ContentText("".join((node.content.text for node in T.cast(T.Any, run))))),] if is_text else run)]  #143 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compressed)  #137 (line in Coconut source)


def _within(open: _Open, node: Node) -> _Open:  #148 (line in Coconut source)
    return _Open(open.name, open.attributes, (node, open.nodes), open.outer)  #149 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #148 (line in Coconut source)


@_coconut_tco  #152 (line in Coconut source)
def _advance(open: _Open, positioned: _coconut.typing.Optional[EventPos]) -> _coconut.typing.Union[_Open, Element]:  #152 (line in Coconut source)
    """What's open after another event, or the whole element if that was the end of it."""  #153 (line in Coconut source)
    _coconut_case_match_to_0 = positioned  #154 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #155 (line in Coconut source)
    if TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #155 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #155 (line in Coconut source)
        name = _coconut_sentinel  #155 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #155 (line in Coconut source)
        _coconut_match_temp_12 = _coconut_case_match_to_0[1]  #155 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_12, EventEndElement):  #155 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #155 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_13[0]  #155 (line in Coconut source)
                _coconut_case_match_check_0 = True  #155 (line in Coconut source)
    if _coconut_case_match_check_0:  #155 (line in Coconut source)
        name = _coconut_match_set_name_name  #155 (line in Coconut source)
    if _coconut_case_match_check_0 and not (name == open.name):  #155 (line in Coconut source)
        _coconut_case_match_check_0 = False  #155 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #155 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, EventEndElement(name)) if name == \\open.name:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            assert name == open.name  #155 (line in Coconut source)
        element = _finished(open)  #156 (line in Coconut source)
        if open.outer is None:  #157 (line in Coconut source)
            return element  #157 (line in Coconut source)
        return _coconut_tail_call_of(_within)(open.outer, NodeElement(element))  #157 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
        if TYPE_CHECKING:  #158 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #158 (line in Coconut source)
            _coconut_match_set_name_attributes = _coconut_sentinel  #158 (line in Coconut source)
            name = _coconut_sentinel  #158 (line in Coconut source)
            attributes = _coconut_sentinel  #158 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #158 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_case_match_to_0[1]  #158 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_14, EventBeginElement):  #158 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #158 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #158 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_15[0]  #158 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_15[1]  #158 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #158 (line in Coconut source)
        if _coconut_case_match_check_0:  #158 (line in Coconut source)
            name = _coconut_match_set_name_name  #158 (line in Coconut source)
            attributes = _coconut_match_set_name_attributes  #158 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #158 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, EventBeginElement(name, attributes)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            return _Open(name, attributes, (), open)  #159 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #160 (line in Coconut source)
            event = _coconut_sentinel  #160 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #160 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_case_match_to_0[1]  #160 (line in Coconut source)
            _coconut_case_match_check_0 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_0:  #160 (line in Coconut source)
            event = _coconut_match_set_name_event  #160 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #160 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, event):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                try: assert positioned is not None  #160 (line in Coconut source)
                finally: pass  #160 (line in Coconut source)
            node = _node_of(event)  #161 (line in Coconut source)
            if node is not None:  #162 (line in Coconut source)
                return _coconut_tail_call_of(_within)(open, node)  #163 (line in Coconut source)
            raise MissingEndElement(open.name, Just(positioned))  #164 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #165 (line in Coconut source)
        raise MissingEndElement(open.name, nothing)  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #152 (line in Coconut source)


@_coconut_tco  #169 (line in Coconut source)
def _read_element(events: T.Iterator[EventPos], open: _Open) -> Element:  #169 (line in Coconut source)
    """The element that has just begun, given the events after that."""  #170 (line in Coconut source)
    while True:  #169 (line in Coconut source)
        after = _advance(open, next(events, None))  #171 (line in Coconut source)
        if (isinstance)(after, Element):  #172 (line in Coconut source)
            return after  #172 (line in Coconut source)
        try:  #172 (line in Coconut source)
            _coconut_tre_check_0 = _read_element is _coconut_recursive_func_0  #172 (line in Coconut source)
        except _coconut.NameError:  #172 (line in Coconut source)
            _coconut_tre_check_0 = False  #172 (line in Coconut source)
        if _coconut_tre_check_0:  #172 (line in Coconut source)
            (events, open,) = (events, after,)  #172 (line in Coconut source)
            continue  #172 (line in Coconut source)
        else:  #172 (line in Coconut source)
            return _coconut_tail_call_of(_read_element)(events, after)  #172 (line in Coconut source)
        return None  #169 (line in Coconut source)


_coconut_recursive_func_0 = _read_element  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_element)  #169 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    def _misc_of(event: Event) -> _coconut.typing.Optional[T.List[Miscellaneous]]:  #175 (line in Coconut source)
        """What an event is outside of the root element: a list of one, or none for whitespace, unless it's something else."""  #175 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
        if _coconut.isinstance(event, EventInstruction):  #178 (line in Coconut source)
            instruction = _coconut.fields_of(EventInstruction)(event)[0]  #178 (line in Coconut source)
            return [MiscInstruction(instruction),]  #178 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #179 (line in Coconut source)
            _coconut_case_text_2 = _coconut.fields_of(EventComment)(event)[0]  #179 (line in Coconut source)
            return [MiscComment(_coconut_case_text_2),]  #179 (line in Coconut source)
        if _coconut.isinstance(event, EventContent) and _coconut.bool():  #180 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(EventContent)(event)[0]  #180 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ContentText)  #180 (line in Coconut source)
            _coconut_case_text_3 = _coconut.fields_of(ContentText)(_coconut_case_item_1)[0]  #180 (line in Coconut source)
            if not _coconut_case_text_3.strip():  #180 (line in Coconut source)
                return []  #180 (line in Coconut source)
        return None  #181 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": 'Event', "return": '_coconut.typing.Optional[T.List[Miscellaneous]]'})  #175 (line in Coconut source)
    def _misc_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """What an event is outside of the root element: a list of one, or none for whitespace, unless it's something else."""  #175 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_2:  #178 (line in Coconut source)
            if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, EventInstruction):  #178 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #178 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_17[0]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_2 = True  #178 (line in Coconut source)
            if _coconut_match_check_2:  #178 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #178 (line in Coconut source)

                return [MiscInstruction(instruction),]  #178 (line in Coconut source)

        if not _coconut_match_check_2:  #179 (line in Coconut source)
            if _coconut_match_args_len == 1:  #179 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #179 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, EventComment):  #179 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #179 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #179 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_19[0]  #179 (line in Coconut source)
                        if not _coconut_match_kwargs:  #179 (line in Coconut source)
                            _coconut_match_check_2 = True  #179 (line in Coconut source)
            if _coconut_match_check_2:  #179 (line in Coconut source)
                text = _coconut_match_set_name_text  #179 (line in Coconut source)

                return [MiscComment(text),]  #179 (line in Coconut source)

        if not _coconut_match_check_2:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, EventContent):  #180 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #180 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21[0]  #180 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, ContentText):  #180 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #180 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_23[0]  #180 (line in Coconut source)
                                if not _coconut_match_kwargs:  #180 (line in Coconut source)
                                    _coconut_match_check_2 = True  #180 (line in Coconut source)
            if _coconut_match_check_2:  #180 (line in Coconut source)
                text = _coconut_match_set_name_text  #180 (line in Coconut source)
                if not text.strip():  #180 (line in Coconut source)

                    return []  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_2 = False  #180 (line in Coconut source)

        if not _coconut_match_check_2:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                if not _coconut_match_kwargs:  #181 (line in Coconut source)
                    _coconut_match_check_2 = True  #181 (line in Coconut source)
            if _coconut_match_check_2:  #181 (line in Coconut source)

                return None  #181 (line in Coconut source)



        if _coconut_match_check_2 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _misc_of:', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




@_coconut_tco  #184 (line in Coconut source)
def _read_misc(  #184 (line in Coconut source)
    events: T.Iterator[EventPos], found: T.Tuple[Miscellaneous, ...]  #185 (line in Coconut source)
    ) -> (_coconut.typing.Tuple[T.Tuple[Miscellaneous, ...], _coconut.typing.Optional[EventPos]]):  #186 (line in Coconut source)
    """What's there before something else, and that."""  #187 (line in Coconut source)
    while True:  #184 (line in Coconut source)
        positioned = next(events, None)  #188 (line in Coconut source)
        misc = None if positioned is None else _misc_of(positioned[1])  #189 (line in Coconut source)
        if misc is None:  #190 (line in Coconut source)
            return (found, positioned)  #190 (line in Coconut source)
        try:  #190 (line in Coconut source)
            _coconut_tre_check_0 = _read_misc is _coconut_recursive_func_1  #190 (line in Coconut source)
        except _coconut.NameError:  #190 (line in Coconut source)
            _coconut_tre_check_0 = False  #190 (line in Coconut source)
        if _coconut_tre_check_0:  #190 (line in Coconut source)
            (events, found,) = (events, (*found, *misc),)  #190 (line in Coconut source)
            continue  #190 (line in Coconut source)
        else:  #190 (line in Coconut source)
            return _coconut_tail_call_of(_read_misc)(events, (*found, *misc))  #190 (line in Coconut source)
        return None  #184 (line in Coconut source)


_coconut_recursive_func_1 = _read_misc  #184 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_misc)  #184 (line in Coconut source)


if TYPE_CHECKING:  #193 (line in Coconut source)
    def _read_doctype(events: T.Iterator[EventPos], following: _coconut.typing.Optional[EventPos]) -> (_coconut.typing.Tuple[Maybe[Doctype], T.Tuple[Miscellaneous, ...], _coconut.typing.Optional[EventPos]]):  #193 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #195 (line in Coconut source)
        if _coconut.isinstance(following, _coconut.abc.Sequence) and not _coconut.isinstance(following, (_coconut.str, _coconut.bytes)) and _coconut.len(following) == 2 and _coconut.bool():  #195 (line in Coconut source)
            _coconut_case_item_2 = following[1]  # pyright: ignore[reportGeneralTypeIssues]  #195 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, EventBeginDoctype)  #195 (line in Coconut source)
            name = _coconut.fields_of(EventBeginDoctype)(_coconut_case_item_2)[0]  #195 (line in Coconut source)
            external = _coconut.fields_of(EventBeginDoctype)(_coconut_case_item_2)[1]  #195 (line in Coconut source)
            end = next(events, None)  #196 (line in Coconut source)
            if end is None:  #197 (line in Coconut source)
                raise UnterminatedInlineDoctype()  #198 (line in Coconut source)
            if end[1] != EventEndDoctype():  #199 (line in Coconut source)
                raise InvalidInlineDoctype(end)  #200 (line in Coconut source)
            after, _coconut_case_following_0 = _read_misc(events, ())  #201 (line in Coconut source)
            return (Just(Doctype(name, external)), after, _coconut_case_following_0)  #202 (line in Coconut source)
        _coconut_case_following_1 = _coconut_sentinel  #203 (line in Coconut source)
        return (nothing, (), _coconut_case_following_1)  #203 (line in Coconut source)


else:  #193 (line in Coconut source)
    @_coconut_match_params('0 events, following', {"events": 'T.Iterator[EventPos]', "following": '_coconut.typing.Optional[EventPos]', "return": '(_coconut.typing.Tuple[Maybe[Doctype], T.Tuple[Miscellaneous, ...], _coconut.typing.Optional[EventPos]])'})  #193 (line in Coconut source)
    def _read_doctype(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #193 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #193 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #193 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #193 (line in Coconut source)
        if not _coconut_match_check_3:  #195 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("events" not in _coconut_match_kwargs):  #195 (line in Coconut source)
                _coconut_match_set_name_events = _coconut_match_args[0]  #195 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #195 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_24) == 2):  #195 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24[1]  #195 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, EventBeginDoctype):  #195 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #195 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #195 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_26[0]  #195 (line in Coconut source)
                            _coconut_match_set_name_external = _coconut_match_temp_26[1]  #195 (line in Coconut source)
                            if not _coconut_match_kwargs:  #195 (line in Coconut source)
                                _coconut_match_check_3 = True  #195 (line in Coconut source)
            if _coconut_match_check_3:  #195 (line in Coconut source)
                events = _coconut_match_set_name_events  #195 (line in Coconut source)
                name = _coconut_match_set_name_name  #195 (line in Coconut source)
                external = _coconut_match_set_name_external  #195 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #195 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _read_doctype:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #195 (line in Coconut source)

                end = next(events, None)  #196 (line in Coconut source)
                if end is None:  #197 (line in Coconut source)
                    raise UnterminatedInlineDoctype()  #198 (line in Coconut source)
                if end[1] != EventEndDoctype():  #199 (line in Coconut source)
                    raise InvalidInlineDoctype(end)  #200 (line in Coconut source)
                after, following = _read_misc(events, ())  #201 (line in Coconut source)
                return (Just(Doctype(name, external)), after, following)  #202 (line in Coconut source)

        if not _coconut_match_check_3:  #203 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("following" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("following")  #203 (line in Coconut source)
                _coconut_match_set_name_following = _coconut_match_temp_27  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_3 = True  #203 (line in Coconut source)
            if _coconut_match_check_3:  #203 (line in Coconut source)
                following = _coconut_match_set_name_following  #203 (line in Coconut source)

                return (nothing, (), following)  #203 (line in Coconut source)



        if _coconut_match_check_3 is False:  #193 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_doctype:', _coconut_match_args, _coconut_match_kwargs)  #193 (line in Coconut source)




@_coconut_tco  #206 (line in Coconut source)
def _document_of(positioned: _coconut.typing.Iterable[EventPos]) -> Document:  #206 (line in Coconut source)
    events = iter(positioned)  #207 (line in Coconut source)
    first = next(events, None)  #208 (line in Coconut source)
    starting = iter(_coconut_flatten(_coconut_reiterable(_coconut_func() for _coconut_func in (lambda: ([] if first is None or first[1] == EventBeginDocument() else [first,]), _coconut_eager_thunk(lambda: events)))))  #209 (line in Coconut source)
    before, following = _read_misc(starting, ())  #210 (line in Coconut source)
    doctype, after, beginning = _read_doctype(starting, following)  #211 (line in Coconut source)
    _coconut_case_match_to_1 = beginning  #212 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #213 (line in Coconut source)
    if TYPE_CHECKING:  #213 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #213 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #213 (line in Coconut source)
        _coconut_match_set_name_attributes = _coconut_sentinel  #213 (line in Coconut source)
        name = _coconut_sentinel  #213 (line in Coconut source)
        attributes = _coconut_sentinel  #213 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #213 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_case_match_to_1[1]  #213 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_28, EventBeginElement):  #213 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #213 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_29[0]  #213 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut_match_temp_29[1]  #213 (line in Coconut source)
                _coconut_case_match_check_1 = True  #213 (line in Coconut source)
    if _coconut_case_match_check_1:  #213 (line in Coconut source)
        name = _coconut_match_set_name_name  #213 (line in Coconut source)
        attributes = _coconut_match_set_name_attributes  #213 (line in Coconut source)
    if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #213 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, EventBeginElement(name, attributes)):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #213 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #213 (line in Coconut source)
        root = _read_element(starting, _Open(name, attributes, (), None))  #214 (line in Coconut source)
        epilogue, last = _read_misc(starting, ())  #215 (line in Coconut source)
        extra = next(starting, None) if last is not None and last[1] == EventEndDocument() else last  #216 (line in Coconut source)
        if extra is not None:  #217 (line in Coconut source)
            raise ContentAfterRoot(extra)  #218 (line in Coconut source)
        return _coconut_tail_call_of(Document)(Prologue(before, doctype, after), root, epilogue)  #219 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #220 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_sentinel  #220 (line in Coconut source)
            event = _coconut_sentinel  #220 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #220 (line in Coconut source)
            _coconut_match_set_name_event = _coconut_case_match_to_1[1]  #220 (line in Coconut source)
            _coconut_case_match_check_1 = True  #220 (line in Coconut source)
        if _coconut_case_match_check_1:  #220 (line in Coconut source)
            event = _coconut_match_set_name_event  #220 (line in Coconut source)
        if _coconut_case_match_check_1 and not (event != EventEndDocument()):  #220 (line in Coconut source)
            _coconut_case_match_check_1 = False  #220 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #220 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, event) if event != EventEndDocument():\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #220 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #220 (line in Coconut source)
            if TYPE_CHECKING:  #220 (line in Coconut source)
                try: assert beginning is not None  #220 (line in Coconut source)
                finally: pass  #220 (line in Coconut source)
                assert event != EventEndDocument()  #220 (line in Coconut source)
            raise ContentAfterRoot(beginning)  #221 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #222 (line in Coconut source)
        raise MissingRootElement()  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_of)  #206 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def fromEvents() -> ConduitT[EventPos, T.Any, Document]:  #226 (line in Coconut source)
    """
    fromEvents :: MonadThrow m => ConduitT EventPos o m Document
    -- throws an InvalidEventStream if the events aren't a document's
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_document_of, sinkList)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEvents)  #226 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def elementFromEvents() -> ConduitT[EventPos, T.Any, Maybe[Element]]:  #234 (line in Coconut source)
    """
    elementFromEvents :: MonadThrow m => ConduitT EventPos o m (Maybe Element)
    -- reads one element, unless something else is next
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, _on_first)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementFromEvents)  #234 (line in Coconut source)


if TYPE_CHECKING:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    def _on_first(positioned: Maybe[EventPos]) -> ConduitT[EventPos, T.Any, Maybe[Element]]:  #242 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #242 (line in Coconut source)
            if _coconut.isinstance(positioned, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(positioned, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #242 (line in Coconut source)
                pass  #242 (line in Coconut source)
            else:  #242 (line in Coconut source)
                _coconut.match_must_be_total(positioned)  #242 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #244 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
        if _coconut.isinstance(positioned, Just) and _coconut.bool():  #244 (line in Coconut source)
            _coconut_case_item_3 = _coconut.fields_of(Just)(positioned)[0]  #244 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #244 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #244 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #244 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, EventBeginElement)  #244 (line in Coconut source)
            name = _coconut.fields_of(EventBeginElement)(_coconut_case_item_4)[0]  #244 (line in Coconut source)
            attributes = _coconut.fields_of(EventBeginElement)(_coconut_case_item_4)[1]  #244 (line in Coconut source)
            return _await_element(_Open(name, attributes, (), None))  #244 (line in Coconut source)
        if _coconut.isinstance(positioned, Just):  #245 (line in Coconut source)
            _coconut_case_positioned_0 = _coconut_sentinel  #245 (line in Coconut source)
            return (seqM)(leftover(_coconut_case_positioned_0), pure(nothing))  #245 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #246 (line in Coconut source)
        if _coconut.is_instance(positioned, _coconut_case_instance_0):  #246 (line in Coconut source)
            return pure(nothing)  #246 (line in Coconut source)


        raise _coconut.NotImplementedError  #242 (line in Coconut source)
else:  #242 (line in Coconut source)
    @_coconut_tco  #242 (line in Coconut source)
    @_coconut_match_params('1 positioned', {"positioned": 'Maybe[EventPos]', "return": 'ConduitT[EventPos, T.Any, Maybe[Element]]'})  #243 (line in Coconut source)
    def _on_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #242 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #242 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #242 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #242 (line in Coconut source)
        if not _coconut_match_check_4:  #244 (line in Coconut source)
            if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_30, Just):  #244 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_30, Just, 'Just', 1)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #244 (line in Coconut source)
                        _coconut_match_temp_32 = _coconut_match_temp_31[0]  #244 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_32) == 2):  #244 (line in Coconut source)
                            _coconut_match_temp_33 = _coconut_match_temp_32[1]  #244 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_33, EventBeginElement):  #244 (line in Coconut source)
                                _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #244 (line in Coconut source)
                                if _coconut_match_temp_34 is not None:  #244 (line in Coconut source)
                                    _coconut_match_set_name_name = _coconut_match_temp_34[0]  #244 (line in Coconut source)
                                    _coconut_match_set_name_attributes = _coconut_match_temp_34[1]  #244 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #244 (line in Coconut source)
                                        _coconut_match_check_4 = True  #244 (line in Coconut source)
            if _coconut_match_check_4:  #244 (line in Coconut source)
                name = _coconut_match_set_name_name  #244 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #244 (line in Coconut source)
                if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #244 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _on_first:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)

                return _coconut_tail_call_of(_await_element)(_Open(name, attributes, (), None))  #244 (line in Coconut source)

        if not _coconut_match_check_4:  #245 (line in Coconut source)
            if _coconut_match_args_len == 1:  #245 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #245 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Just):  #245 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1)  # type: _coconut_matched_fields  #245 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #245 (line in Coconut source)
                        _coconut_match_set_name_positioned = _coconut_match_temp_36[0]  #245 (line in Coconut source)
                        if not _coconut_match_kwargs:  #245 (line in Coconut source)
                            _coconut_match_check_4 = True  #245 (line in Coconut source)
            if _coconut_match_check_4:  #245 (line in Coconut source)
                positioned = _coconut_match_set_name_positioned  #245 (line in Coconut source)

                return _coconut_tail_call_of((seqM))(leftover(positioned), pure(nothing))  #245 (line in Coconut source)

        if not _coconut_match_check_4:  #246 (line in Coconut source)
            if _coconut_match_args_len == 1:  #246 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #246 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Nothing):  #246 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #246 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #246 (line in Coconut source)
                        if not _coconut_match_kwargs:  #246 (line in Coconut source)
                            _coconut_match_check_4 = True  #246 (line in Coconut source)
            if _coconut_match_check_4:  #246 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #246 (line in Coconut source)



        if _coconut_match_check_4 is False:  #242 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_first:', _coconut_match_args, _coconut_match_kwargs)  #242 (line in Coconut source)




@do  #249 (line in Coconut source)
async def _await_element(open: _Open) -> ConduitT[EventPos, T.Any, Maybe[Element]]:  #250 (line in Coconut source)
    after = _advance(open, maybe(None, ident, await await_))  #251 (line in Coconut source)
    return pure(Just(after)) if (isinstance)(after, Element) else _await_element(after)  #252 (line in Coconut source)


# Changing every node of an element, without a stack frame for each element that's in another:



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_await_element)  #249 (line in Coconut source)


class _Changing(_coconut.typing.NamedTuple("_Changing", [("element", 'T.Any'), ("waiting", 'T.Iterator[T.Any]'), ("done", 'T.Any'), ("outer", '_coconut.typing.Optional[_Changing]')])):  #258 (line in Coconut source)
    __slots__ = ()  #258 (line in Coconut source)
    _coconut_is_data = True  #258 (line in Coconut source)
    __match_args__ = ('element', 'waiting', 'done', 'outer')  #258 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #258 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #258 (line in Coconut source)
    def __eq__(self, other):  #258 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #258 (line in Coconut source)
    def __hash__(self):  #258 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #258 (line in Coconut source)
    if not TYPE_CHECKING:  #258 (line in Coconut source)
        element: T.Any  #258 (line in Coconut source)
        waiting: T.Iterator[T.Any]  #258 (line in Coconut source)
        done: T.Any  #258 (line in Coconut source)
        outer: _coconut.typing.Optional[_Changing]  #258 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #258 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #258 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #258 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #258 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #258 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element, waiting, done, outer,) = _coconut.data_field_getters(4)  #258 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #258 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element', 'waiting', 'done', 'outer'))  #258 (line in Coconut source)


def _with(at: _Changing, node: T.Any) -> _Changing:  #261 (line in Coconut source)
    return _Changing(at.element, at.waiting, (node, at.done), at.outer)  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #261 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def _convert(  #264 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any, T.List[T.Any]], T.Any], wrap: _coconut.typing.Callable[[T.Any], T.Any], on_node: _coconut.typing.Callable[[T.Any], T.Any], element: T.Any  #265 (line in Coconut source)
    ) -> T.Any:  #266 (line in Coconut source)
    """
    An element, given how to make one from the old one and its new nodes, how to
    make a node of that, and what to do to nodes that aren't elements.
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of(_convert_from)(make, wrap, on_node, _Changing(element, iter(element.elementNodes), (), None))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #264 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _convert_from(make: T.Any, wrap: T.Any, on_node: T.Any, at: _Changing) -> T.Any:  #274 (line in Coconut source)
    node = next(at.waiting, None)  #275 (line in Coconut source)
    if node is None:  #276 (line in Coconut source)
        made = make(at.element, list(unfold(lambda cell: cell or None, at.done))[::-1])  #277 (line in Coconut source)
        if at.outer is None:  #278 (line in Coconut source)
            return made  #279 (line in Coconut source)
        return _coconut_tail_call_of(_convert_from)(make, wrap, on_node, _with(at.outer, wrap(made)))  #280 (line in Coconut source)
    inner = getattr(node, "element", None)  #281 (line in Coconut source)
    if inner is None:  #282 (line in Coconut source)
        return _coconut_tail_call_of(_convert_from)(make, wrap, on_node, _with(at, on_node(node)))  #283 (line in Coconut source)
    return _coconut_tail_call_of(_convert_from)(make, wrap, on_node, _Changing(inner, iter(inner.elementNodes), (), at))  #284 (line in Coconut source)


# Events from documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_from)  #274 (line in Coconut source)


if TYPE_CHECKING:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    def _misc_event(misc: Miscellaneous) -> Event:  #290 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #290 (line in Coconut source)
            if _coconut.isinstance(misc, _coconut.unhandled_data_type(MiscInstruction, 1)[0] or MiscInstruction) or _coconut.isinstance(misc, _coconut.unhandled_data_type(MiscComment, 1)[0] or MiscComment):  #290 (line in Coconut source)
                pass  #290 (line in Coconut source)
            else:  #290 (line in Coconut source)
                _coconut.match_must_be_total(misc)  #290 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, MiscInstruction, 'MiscInstruction', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, MiscComment, 'MiscComment', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
        if _coconut.isinstance(misc, MiscInstruction):  #292 (line in Coconut source)
            instruction = _coconut.fields_of(MiscInstruction)(misc)[0]  #292 (line in Coconut source)
            return EventInstruction(instruction)  #292 (line in Coconut source)
        if _coconut.isinstance(misc, MiscComment):  #293 (line in Coconut source)
            text = _coconut.fields_of(MiscComment)(misc)[0]  #293 (line in Coconut source)
            return EventComment(text)  #293 (line in Coconut source)


        raise _coconut.NotImplementedError  #290 (line in Coconut source)
else:  #290 (line in Coconut source)
    @_coconut_tco  #290 (line in Coconut source)
    @_coconut_match_params('1 misc', {"misc": 'Miscellaneous', "return": 'Event'})  #291 (line in Coconut source)
    def _misc_event(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #290 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
        if not _coconut_match_check_5:  #292 (line in Coconut source)
            if _coconut_match_args_len == 1:  #292 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, MiscInstruction):  #292 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, MiscInstruction, 'MiscInstruction', 1)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_40[0]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_5 = True  #292 (line in Coconut source)
            if _coconut_match_check_5:  #292 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #292 (line in Coconut source)

                return _coconut_tail_call_of(EventInstruction)(instruction)  #292 (line in Coconut source)

        if not _coconut_match_check_5:  #293 (line in Coconut source)
            if _coconut_match_args_len == 1:  #293 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, MiscComment):  #293 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, MiscComment, 'MiscComment', 1)  # type: _coconut_matched_fields  #293 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_42[0]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_5 = True  #293 (line in Coconut source)
            if _coconut_match_check_5:  #293 (line in Coconut source)
                text = _coconut_match_set_name_text  #293 (line in Coconut source)

                return _coconut_tail_call_of(EventComment)(text)  #293 (line in Coconut source)



        if _coconut_match_check_5 is False:  #290 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _misc_event:', _coconut_match_args, _coconut_match_kwargs)  #290 (line in Coconut source)




def toEvents(document: Document) -> T.List[Event]:  #296 (line in Coconut source)
    """
    toEvents :: Document -> [Event]
    """  #299 (line in Coconut source)
    _coconut_where_prologue_0 = document.documentPrologue  #311 (line in Coconut source)


    return [  #300 (line in Coconut source)
        EventBeginDocument(),  #301 (line in Coconut source)
        *map(_misc_event, _coconut_where_prologue_0.prologueBefore),  #302 (line in Coconut source)
        *maybe(  #303 (line in Coconut source)
            [], lambda doctype: [EventBeginDoctype(doctype.doctypeName, doctype.doctypeID), EventEndDoctype()], _coconut_where_prologue_0.prologueDoctype),  #304 (line in Coconut source)
        *map(_misc_event, _coconut_where_prologue_0.prologueAfter),  #306 (line in Coconut source)
        *elementToEvents(document.documentRoot),  #307 (line in Coconut source)
        *map(_misc_event, document.documentEpilogue),  #308 (line in Coconut source)
        EventEndDocument()]  #309 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEvents)  #296 (line in Coconut source)


def elementToEvents(element: Element) -> T.List[Event]:  #314 (line in Coconut source)
    """
    elementToEvents :: Element -> [Event]
    """  #317 (line in Coconut source)
    return list(unfold(_next_piece, (NodeElement(element), ())))  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToEvents)  #314 (line in Coconut source)


if TYPE_CHECKING:  #321 (line in Coconut source)
    def _next_piece(waiting: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Event, T.Any])]:  #321 (line in Coconut source)
        """The next event of a linked list of nodes and events, and what's left of it."""  #321 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #321 (line in Coconut source)
            if _coconut.isinstance(waiting, _coconut.tuple) and _coconut.len(waiting) == 0 or _coconut.isinstance(waiting, _coconut.tuple) and _coconut.len(waiting) == 2:  #321 (line in Coconut source)
                pass  #321 (line in Coconut source)
            else:  #321 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(waiting, waiting if not _coconut.isinstance(waiting, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #321 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, NodeElement, 'NodeElement', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Element, 'Element', 3)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, NodeComment, 'NodeComment', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, NodeInstruction, 'NodeInstruction', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 0:  #324 (line in Coconut source)
            return None  #324 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2 and _coconut.bool():  #325 (line in Coconut source)
            _coconut_case_item_5 = waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #325 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, NodeElement)  #325 (line in Coconut source)
            _coconut_case_item_6 = _coconut.fields_of(NodeElement)(_coconut_case_item_5)[0]  #325 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Element)  #325 (line in Coconut source)
            name = _coconut.fields_of(Element)(_coconut_case_item_6)[0]  #325 (line in Coconut source)
            attributes = _coconut.fields_of(Element)(_coconut_case_item_6)[1]  #325 (line in Coconut source)
            nodes = _coconut.fields_of(Element)(_coconut_case_item_6)[2]  #325 (line in Coconut source)
            _coconut_case_rest_0 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #325 (line in Coconut source)
            return (  #326 (line in Coconut source)
                EventBeginElement(name, attributes),  #327 (line in Coconut source)
                reduce(lambda linked, node: (node, linked), reversed(nodes), (EventEndElement(name), _coconut_case_rest_0)))  #328 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2 and _coconut.bool():  #330 (line in Coconut source)
            content = _coconut_sentinel  #330 (line in Coconut source)
            _coconut_case_item_7 = waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #330 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, NodeContent)  #330 (line in Coconut source)
            _coconut_case_rest_1 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #330 (line in Coconut source)
            return (EventContent(content), _coconut_case_rest_1)  #330 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2 and _coconut.bool():  #331 (line in Coconut source)
            text = _coconut_sentinel  #331 (line in Coconut source)
            _coconut_case_item_8 = waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #331 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, NodeComment)  #331 (line in Coconut source)
            _coconut_case_rest_2 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #331 (line in Coconut source)
            return (EventComment(text), _coconut_case_rest_2)  #331 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2 and _coconut.bool():  #332 (line in Coconut source)
            instruction = _coconut_sentinel  #332 (line in Coconut source)
            _coconut_case_item_9 = waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #332 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, NodeInstruction)  #332 (line in Coconut source)
            _coconut_case_rest_3 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #332 (line in Coconut source)
            return (EventInstruction(instruction), _coconut_case_rest_3)  #332 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2:  #333 (line in Coconut source)
            event = _coconut_sentinel  #333 (line in Coconut source)
            _coconut_case_rest_4 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #333 (line in Coconut source)
            return (event, _coconut_case_rest_4)  #333 (line in Coconut source)


# Reading:


        raise _coconut.NotImplementedError  #321 (line in Coconut source)
else:  #321 (line in Coconut source)
    @_coconut_match_params('1 waiting', {"waiting": 'T.Any', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[Event, T.Any])]'})  #321 (line in Coconut source)
    def _next_piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #321 (line in Coconut source)
        """The next event of a linked list of nodes and events, and what's left of it."""  #321 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #321 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #321 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #321 (line in Coconut source)
        if not _coconut_match_check_6:  #324 (line in Coconut source)
            if _coconut_match_args_len == 1:  #324 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0]  #324 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_43) == 0):  #324 (line in Coconut source)
                    if not _coconut_match_kwargs:  #324 (line in Coconut source)
                        _coconut_match_check_6 = True  #324 (line in Coconut source)
            if _coconut_match_check_6:  #324 (line in Coconut source)
                if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #324 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_piece:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #324 (line in Coconut source)

                return None  #324 (line in Coconut source)

        if not _coconut_match_check_6:  #325 (line in Coconut source)
            if not TYPE_CHECKING:  #325 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence)) else -1) if _coconut_match_args_len == 1 else -1  #325 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #325 (line in Coconut source)
                if _coconut_match_args_len == 1:  #325 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #325 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_44) == 2):  #325 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44[0]  #325 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_44[1]  #325 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_45, NodeElement):  #325 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, NodeElement, 'NodeElement', 1)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                            if _coconut_match_temp_46 is not None:  #325 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_temp_46[0]  #325 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_47, Element):  #325 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Element, 'Element', 3)  # type: _coconut_matched_fields  #325 (line in Coconut source)
                                    if _coconut_match_temp_48 is not None:  #325 (line in Coconut source)
                                        _coconut_match_set_name_name = _coconut_match_temp_48[0]  #325 (line in Coconut source)
                                        _coconut_match_set_name_attributes = _coconut_match_temp_48[1]  #325 (line in Coconut source)
                                        _coconut_match_set_name_nodes = _coconut_match_temp_48[2]  #325 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #325 (line in Coconut source)
                                            _coconut_match_check_6 = True  #325 (line in Coconut source)
                if _coconut_match_check_6:  #325 (line in Coconut source)
                    name = _coconut_match_set_name_name  #325 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #325 (line in Coconut source)
                    nodes = _coconut_match_set_name_nodes  #325 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #325 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #325 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_piece:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #325 (line in Coconut source)

                    return (EventBeginElement(name, attributes),  #327 (line in Coconut source)
                        reduce(lambda linked, node: (node, linked), reversed(nodes), (EventEndElement(name), rest)))  #328 (line in Coconut source)

        if not _coconut_match_check_6:  #330 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #330 (line in Coconut source)
                if _coconut_match_args_len == 1:  #330 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0]  #330 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) == 2):  #330 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49[0]  #330 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_49[1]  #330 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_50, NodeContent):  #330 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #330 (line in Coconut source)
                            if _coconut_match_temp_51 is not None:  #330 (line in Coconut source)
                                _coconut_match_set_name_content = _coconut_match_temp_51[0]  #330 (line in Coconut source)
                                if not _coconut_match_kwargs:  #330 (line in Coconut source)
                                    _coconut_match_check_6 = True  #330 (line in Coconut source)
                if _coconut_match_check_6:  #330 (line in Coconut source)
                    content = _coconut_match_set_name_content  #330 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #330 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #330 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_piece:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #330 (line in Coconut source)

                    return (EventContent(content), rest)  #330 (line in Coconut source)

        if not _coconut_match_check_6:  #331 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #331 (line in Coconut source)
                if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #331 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_52) == 2):  #331 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52[0]  #331 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_52[1]  #331 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_53, NodeComment):  #331 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, NodeComment, 'NodeComment', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
                            if _coconut_match_temp_54 is not None:  #331 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_54[0]  #331 (line in Coconut source)
                                if not _coconut_match_kwargs:  #331 (line in Coconut source)
                                    _coconut_match_check_6 = True  #331 (line in Coconut source)
                if _coconut_match_check_6:  #331 (line in Coconut source)
                    text = _coconut_match_set_name_text  #331 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #331 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #331 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_piece:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #331 (line in Coconut source)

                    return (EventComment(text), rest)  #331 (line in Coconut source)

        if not _coconut_match_check_6:  #332 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #332 (line in Coconut source)
                if _coconut_match_args_len == 1:  #332 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #332 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_55) == 2):  #332 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #332 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_55[1]  #332 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_56, NodeInstruction):  #332 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, NodeInstruction, 'NodeInstruction', 1)  # type: _coconut_matched_fields  #332 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #332 (line in Coconut source)
                                _coconut_match_set_name_instruction = _coconut_match_temp_57[0]  #332 (line in Coconut source)
                                if not _coconut_match_kwargs:  #332 (line in Coconut source)
                                    _coconut_match_check_6 = True  #332 (line in Coconut source)
                if _coconut_match_check_6:  #332 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #332 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #332 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #332 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_piece:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #332 (line in Coconut source)

                    return (EventInstruction(instruction), rest)  #332 (line in Coconut source)

        if not _coconut_match_check_6:  #333 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #333 (line in Coconut source)
                if _coconut_match_args_len == 1:  #333 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #333 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_58) == 2):  #333 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_58[0]  #333 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_58[1]  #333 (line in Coconut source)
                        if not _coconut_match_kwargs:  #333 (line in Coconut source)
                            _coconut_match_check_6 = True  #333 (line in Coconut source)
                if _coconut_match_check_6:  #333 (line in Coconut source)
                    event = _coconut_match_set_name_event  #333 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #333 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #333 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _next_piece:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #333 (line in Coconut source)

                    return (event, rest)  #333 (line in Coconut source)






        if _coconut_match_check_6 is False:  #321 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_piece:', _coconut_match_args, _coconut_match_kwargs)  #321 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #339 (line in Coconut source)

@_coconut_tco  #339 (line in Coconut source)
def _trying(func: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> Either[Exception, _coconut_typevar_A_0]:  #339 (line in Coconut source)
    try:  #340 (line in Coconut source)
        return Right(func())  #341 (line in Coconut source)
    except Exception as err:  #342 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trying)  #339 (line in Coconut source)


@_coconut_tco  #346 (line in Coconut source)
def parseText_(settings: ParseSettings, text: str) -> Document:  #346 (line in Coconut source)
    """
    parseText_ :: ParseSettings -> Text -> Document
    -- raises what parseText returns
    """  #350 (line in Coconut source)
    return _coconut_tail_call_of(_document_of)(_parse_events(settings, text))  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText_)  #346 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def parseText(settings: ParseSettings, text: str) -> Either[Exception, Document]:  #354 (line in Coconut source)
    """
    parseText :: ParseSettings -> Text -> Either SomeException Document
    """  #357 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseText_(settings, text))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText)  #354 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def _decoded(document: bytes) -> str:  #361 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_skipped_0 = _encoding_of(document)  #362 (line in Coconut source)


    return _coconut_tail_call_of(document[_coconut_where_skipped_0:].decode)(_coconut_where_name_0)  #361 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #361 (line in Coconut source)


@_coconut_tco  #365 (line in Coconut source)
def parseLBS_(settings: ParseSettings, document: bytes) -> Document:  #365 (line in Coconut source)
    """
    parseLBS_ :: ParseSettings -> ByteString -> Document
    """  #368 (line in Coconut source)
    return _coconut_tail_call_of(parseText_)(settings, _decoded(document))  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS_)  #365 (line in Coconut source)


@_coconut_tco  #372 (line in Coconut source)
def parseLBS(settings: ParseSettings, document: bytes) -> Either[Exception, Document]:  #372 (line in Coconut source)
    """
    parseLBS :: ParseSettings -> ByteString -> Either SomeException Document
    """  #375 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseLBS_(settings, document))  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS)  #372 (line in Coconut source)


@_coconut_tco  #379 (line in Coconut source)
def readFile(settings: ParseSettings, path: str) -> IO[Document]:  #379 (line in Coconut source)
    """
    readFile :: ParseSettings -> FilePath -> IO Document
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_B.readFile(path), (lambda document: IO(lambda: parseLBS_(settings, document))))  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #379 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def sinkDoc(settings: ParseSettings) -> ConduitT[bytes, T.Any, Document]:  #386 (line in Coconut source)
    """
    sinkDoc :: MonadThrow m => ParseSettings -> ConduitT ByteString o m Document
    """  #389 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_P.parseBytesPos(settings), fromEvents())  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkDoc)  #386 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def sinkTextDoc(settings: ParseSettings) -> ConduitT[str, T.Any, Document]:  #393 (line in Coconut source)
    """
    sinkTextDoc :: MonadThrow m => ParseSettings -> ConduitT Text o m Document
    """  #396 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_P.parseTextPos(settings), fromEvents())  #397 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkTextDoc)  #393 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def _render_document(settings: RenderSettings, document: Document) -> str:  #403 (line in Coconut source)
    return _coconut_tail_call_of(_render_events)(  #403 (line in Coconut source)
        settings, toEvents(document))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_document)  #403 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def renderLBS(settings: RenderSettings, document: Document) -> bytes:  #408 (line in Coconut source)
    """
    renderLBS :: RenderSettings -> Document -> ByteString
    """  #411 (line in Coconut source)
    return _coconut_tail_call_of(_render_document(settings, document).encode)()  #412 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderLBS)  #408 (line in Coconut source)


@_coconut_tco  #415 (line in Coconut source)
def writeFile(settings: RenderSettings, path: str, document: Document) -> IO[T.Any]:  #415 (line in Coconut source)
    """
    writeFile :: RenderSettings -> FilePath -> Document -> IO ()
    """  #418 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, renderLBS(settings, document))  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #415 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def renderText(settings: RenderSettings, document: Document) -> ConduitT[T.Any, str, T.Any]:  #422 (line in Coconut source)
    """
    renderText :: (MonadThrow m, PrimMonad m) => RenderSettings -> Document -> ConduitT i Text m ()
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(yieldMany(toEvents(document)), _R.renderText(settings))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #422 (line in Coconut source)


@_coconut_tco  #429 (line in Coconut source)
def renderBytes(settings: RenderSettings, document: Document) -> ConduitT[T.Any, bytes, T.Any]:  #429 (line in Coconut source)
    """
    renderBytes :: PrimMonad m => RenderSettings -> Document -> ConduitT i ByteString m ()
    """  #432 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(yieldMany(toEvents(document)), _R.renderBytes(settings))  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBytes)  #429 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def renderBuilder(settings: RenderSettings, document: Document) -> ConduitT[T.Any, Builder, T.Any]:  #436 (line in Coconut source)
    """
    renderBuilder :: Monad m => RenderSettings -> Document -> ConduitT i Builder m ()
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(yieldMany(toEvents(document)), _R.renderBuilder(settings))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBuilder)  #436 (line in Coconut source)


__all__ = [  #443 (line in Coconut source)
    "ParseSettings",  #444 (line in Coconut source)
    "RenderSettings",  #445 (line in Coconut source)
    "InvalidEventStream",  #446 (line in Coconut source)
    "ContentAfterRoot",  #447 (line in Coconut source)
    "MissingRootElement",  #448 (line in Coconut source)
    "InvalidInlineDoctype",  #449 (line in Coconut source)
    "UnterminatedInlineDoctype",  #450 (line in Coconut source)
    "MissingEndElement",  #451 (line in Coconut source)
    "fromEvents",  #452 (line in Coconut source)
    "elementFromEvents",  #453 (line in Coconut source)
    "toEvents",  #454 (line in Coconut source)
    "elementToEvents",  #455 (line in Coconut source)
    "parseText_",  #456 (line in Coconut source)
    "parseText",  #457 (line in Coconut source)
    "parseLBS_",  #458 (line in Coconut source)
    "parseLBS",  #459 (line in Coconut source)
    "readFile",  #460 (line in Coconut source)
    "sinkDoc",  #461 (line in Coconut source)
    "sinkTextDoc",  #462 (line in Coconut source)
    "renderLBS",  #463 (line in Coconut source)
    "writeFile",  #464 (line in Coconut source)
    "renderText",  #465 (line in Coconut source)
    "renderBytes",  #466 (line in Coconut source)
    "renderBuilder"]  #467 (line in Coconut source)
