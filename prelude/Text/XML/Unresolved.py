#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1ab78944

# Compiled with Coconut version 3.4.0-post_dev144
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
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)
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
    return _coconut_tail_call_of(maybe)(  #73 (line in Coconut source)
        "", lambda position: f"{position.__show__()}: ", positioned[0])  #74 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_show_at)  #73 (line in Coconut source)


class ContentAfterRoot(InvalidEventStream):  #78 (line in Coconut source)
    """There's something (this exception's argument) that isn't in the root element."""  #79 (line in Coconut source)

    def __str__(self) -> str:  #81 (line in Coconut source)
        return (f"{_show_at(self.args[0])}Found content after root element: {self.args[0][1]!r}")  #82 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #81 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #81 (line in Coconut source)

class MissingRootElement(InvalidEventStream):  #86 (line in Coconut source)
    """There aren't any elements."""  #87 (line in Coconut source)

    def __str__(self) -> str:  #89 (line in Coconut source)
        return "Missing root element"  #89 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #89 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #89 (line in Coconut source)

class InvalidInlineDoctype(InvalidEventStream):  #92 (line in Coconut source)
    """There's something (this exception's argument) in the doctype."""  #93 (line in Coconut source)

    def __str__(self) -> str:  #95 (line in Coconut source)
        return (f"{_show_at(self.args[0])}Invalid content inside doctype: {self.args[0][1]!r}")  #96 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #95 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #95 (line in Coconut source)

class UnterminatedInlineDoctype(InvalidEventStream):  #100 (line in Coconut source)
    """The doctype doesn't end."""  #101 (line in Coconut source)

    def __str__(self) -> str:  #103 (line in Coconut source)
        return "Unterminated doctype declaration"  #103 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #103 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #103 (line in Coconut source)

class MissingEndElement(InvalidEventStream):  #106 (line in Coconut source)
    """The element with this name (the first argument) doesn't end before something else (the second) does."""  #107 (line in Coconut source)

    @_coconut_tco  #109 (line in Coconut source)
    def __str__(self) -> str:  #109 (line in Coconut source)
        return _coconut_tail_call_of(maybe)(  #109 (line in Coconut source)
            f"Document ended while expected end element for: {self.args[0].clark}",  #110 (line in Coconut source)
            lambda at: f"{_show_at(at)}Expected end element for: {self.args[0].clark}, but received: {at[1]!r}",  #111 (line in Coconut source)
            self.args[1])  #112 (line in Coconut source)


    # Documents from events:



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #109 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #109 (line in Coconut source)

class _Open(_coconut.NamedTuple("_Open", [("name", 'Name'), ("attributes", 'Attributes'), ("nodes", 'T.Any'), ("outer", '_coconut.typing.Optional[_Open]')])):  #119 (line in Coconut source)
    """An element that hasn't ended: its nodes so far, last first, and the one that it's in."""  #120 (line in Coconut source)


    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('name', 'attributes', 'nodes', 'outer')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        name: Name  #119 (line in Coconut source)
        attributes: Attributes  #119 (line in Coconut source)
        nodes: T.Any  #119 (line in Coconut source)
        outer: _coconut.typing.Optional[_Open]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, attributes, nodes, outer,) = _coconut.data_field_getters(4)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'attributes', 'nodes', 'outer'))  #119 (line in Coconut source)

if TYPE_CHECKING:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    def _node_of(event: Event) -> _coconut.typing.Optional[Node]:  #123 (line in Coconut source)
        """The node that an event is, unless it's something else."""  #123 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        if _coconut.isinstance(event, EventContent):  #126 (line in Coconut source)
            content = _coconut.data_fields_tuple(_coconut.fields_of(EventContent)(event))[0]  #126 (line in Coconut source)
            return NodeContent(content)  #126 (line in Coconut source)
        if _coconut.isinstance(event, EventCDATA):  #127 (line in Coconut source)
            _coconut_case_text_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventCDATA)(event))[0]  #127 (line in Coconut source)
            return NodeContent(ContentText(_coconut_case_text_0))  #127 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #128 (line in Coconut source)
            _coconut_case_text_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventComment)(event))[0]  #128 (line in Coconut source)
            return NodeComment(_coconut_case_text_1)  #128 (line in Coconut source)
        if _coconut.isinstance(event, EventInstruction):  #129 (line in Coconut source)
            instruction = _coconut.data_fields_tuple(_coconut.fields_of(EventInstruction)(event))[0]  #129 (line in Coconut source)
            return NodeInstruction(instruction)  #129 (line in Coconut source)
        return None  #130 (line in Coconut source)


else:  #123 (line in Coconut source)
    @_coconut_tco  #123 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": 'Event', "return": '_coconut.typing.Optional[Node]'})  #123 (line in Coconut source)
    def _node_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #123 (line in Coconut source)
        """The node that an event is, unless it's something else."""  #123 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #123 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #123 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #123 (line in Coconut source)
        if not _coconut_match_check_0:  #126 (line in Coconut source)
            if _coconut_match_args_len == 1:  #126 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #126 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, EventContent if TYPE_CHECKING or _coconut_type(EventContent) is _coconut_type else _coconut_checkable(EventContent)):  #126 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #126 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #126 (line in Coconut source)
                        _coconut_match_set_name_content = _coconut_match_temp_1[0]  #126 (line in Coconut source)
                        if not _coconut_match_kwargs:  #126 (line in Coconut source)
                            _coconut_match_check_0 = True  #126 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #126 (line in Coconut source)
                        _coconut_match_check_0 = None  #126 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, EventContent, 'EventContent', 1, ())  #126 (line in Coconut source)
            if _coconut_match_check_0:  #126 (line in Coconut source)
                content = _coconut_match_set_name_content  #126 (line in Coconut source)

                return _coconut_tail_call_of(NodeContent)(content)  #126 (line in Coconut source)

        if not _coconut_match_check_0:  #127 (line in Coconut source)
            if _coconut_match_args_len == 1:  #127 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #127 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, EventCDATA if TYPE_CHECKING or _coconut_type(EventCDATA) is _coconut_type else _coconut_checkable(EventCDATA)):  #127 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, EventCDATA, 'EventCDATA', 1)  # type: _coconut_matched_fields  #127 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #127 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_3[0]  #127 (line in Coconut source)
                        if not _coconut_match_kwargs:  #127 (line in Coconut source)
                            _coconut_match_check_0 = True  #127 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #127 (line in Coconut source)
                        _coconut_match_check_0 = None  #127 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, EventCDATA, 'EventCDATA', 1, ())  #127 (line in Coconut source)
            if _coconut_match_check_0:  #127 (line in Coconut source)
                text = _coconut_match_set_name_text  #127 (line in Coconut source)

                return _coconut_tail_call_of(NodeContent)(ContentText(text))  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #128 (line in Coconut source)
            if _coconut_match_args_len == 1:  #128 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #128 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, EventComment if TYPE_CHECKING or _coconut_type(EventComment) is _coconut_type else _coconut_checkable(EventComment)):  #128 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #128 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #128 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_5[0]  #128 (line in Coconut source)
                        if not _coconut_match_kwargs:  #128 (line in Coconut source)
                            _coconut_match_check_0 = True  #128 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #128 (line in Coconut source)
                        _coconut_match_check_0 = None  #128 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, EventComment, 'EventComment', 1, ())  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                text = _coconut_match_set_name_text  #128 (line in Coconut source)

                return _coconut_tail_call_of(NodeComment)(text)  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            if _coconut_match_args_len == 1:  #129 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #129 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, EventInstruction if TYPE_CHECKING or _coconut_type(EventInstruction) is _coconut_type else _coconut_checkable(EventInstruction)):  #129 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_7[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #129 (line in Coconut source)
                        _coconut_match_check_0 = None  #129 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, EventInstruction, 'EventInstruction', 1, ())  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #129 (line in Coconut source)

                return _coconut_tail_call_of(NodeInstruction)(instruction)  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            if _coconut_match_args_len == 1:  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)

                return None  #130 (line in Coconut source)



        if not _coconut_match_check_0:  #123 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _node_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #123 (line in Coconut source)




@_coconut_tco  #133 (line in Coconut source)
def _finished(open: _Open) -> Element:  #133 (line in Coconut source)
    return _coconut_tail_call_of(Element)(  #134 (line in Coconut source)
        open.name,  #135 (line in Coconut source)
        open.attributes,  #136 (line in Coconut source)
        _compressed(list(unfold(lambda cell: cell or None, open.nodes))[::-1]))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finished)  #133 (line in Coconut source)


if TYPE_CHECKING:  #141 (line in Coconut source)
    def _is_text(node: Node) -> bool:  #141 (line in Coconut source)

        _coconut_case_fields_4 = _coconut_match_fields(None, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
        if _coconut.isinstance(node, NodeContent) and _coconut.bool():  #143 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(NodeContent)(node))[0]  #143 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, ContentText)  #143 (line in Coconut source)
            return True  #143 (line in Coconut source)
        return False  #144 (line in Coconut source)


else:  #141 (line in Coconut source)
    @_coconut_match_params('1 node', {"node": 'Node', "return": 'bool'})  #141 (line in Coconut source)
    def _is_text(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #141 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
        if not _coconut_match_check_1:  #143 (line in Coconut source)
            if _coconut_match_args_len == 1:  #143 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #143 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, NodeContent if TYPE_CHECKING or _coconut_type(NodeContent) is _coconut_type else _coconut_checkable(NodeContent)):  #143 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #143 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #143 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_10, ContentText if TYPE_CHECKING or _coconut_type(ContentText) is _coconut_type else _coconut_checkable(ContentText)):  #143 (line in Coconut source)
                            _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_10, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #143 (line in Coconut source)
                            if _coconut_match_temp_11 is not None:  #143 (line in Coconut source)
                                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                                    _coconut_match_check_1 = True  #143 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #143 (line in Coconut source)
                                _coconut_match_check_1 = None  #143 (line in Coconut source)
                                _coconut_match_left_out_1 = (_coconut_match_temp_10, ContentText, 'ContentText', 1, ())  #143 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #143 (line in Coconut source)
                        _coconut_match_check_1 = None  #143 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_8, NodeContent, 'NodeContent', 1, ())  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)

                return True  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            if _coconut_match_args_len == 1:  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)

                return False  #144 (line in Coconut source)



        if not _coconut_match_check_1:  #141 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _is_text', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #141 (line in Coconut source)




def _compressed(nodes: T.List[Node]) -> T.List[Node]:  #147 (line in Coconut source)
    """Joins text that's next to other text."""  #148 (line in Coconut source)
    return nodes if len(nodes) < 2 or not any((_is_text(first) and _is_text(second) for first, second in zip(nodes, nodes[1:]))) else [  #149 (line in Coconut source)
        node  #150 (line in Coconut source)
        for is_text, run in _groupby(nodes, _is_text)  #151 (line in Coconut source)
        for node in ([  #152 (line in Coconut source)
                NodeContent(  #154 (line in Coconut source)
                    ContentText(  #155 (line in Coconut source)
                        "".join([_coconut_comp_node.content.text for _coconut_comp_node in T.cast(T.Any, run)]))),]  #156 (line in Coconut source)
            if is_text  #160 (line in Coconut source)
            else run)]  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_compressed)  #147 (line in Coconut source)


def _within(open: _Open, node: Node) -> _Open:  #166 (line in Coconut source)
    return _Open(open.name, open.attributes, (node, open.nodes), open.outer)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_within)  #166 (line in Coconut source)


@_coconut_tco  #170 (line in Coconut source)
def _advance(open: _Open, positioned: _coconut.typing.Optional[EventPos]) -> _coconut.typing.Union[_Open, Element]:  #170 (line in Coconut source)
    """What's open after another event, or the whole element if that was the end of it."""  #171 (line in Coconut source)
    _coconut_case_match_to_0 = positioned  #172 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #173 (line in Coconut source)
    if not TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #173 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #173 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #173 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #173 (line in Coconut source)
            name = _coconut.unmatched  #173 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #173 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_case_match_to_0[1]  #173 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_12, EventEndElement if TYPE_CHECKING or _coconut_type(EventEndElement) is _coconut_type else _coconut_checkable(EventEndElement)):  #173 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, EventEndElement, 'EventEndElement', 1)  # type: _coconut_matched_fields  #173 (line in Coconut source)
                if _coconut_match_temp_13 is not None:  #173 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_13[0]  #173 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #173 (line in Coconut source)
        if _coconut_case_match_check_0:  #173 (line in Coconut source)
            name = _coconut_match_set_name_name  #173 (line in Coconut source)
        if _coconut_case_match_check_0 and not (name == open.name):  #173 (line in Coconut source)
            _coconut_case_match_check_0 = False  #173 (line in Coconut source)
            if not TYPE_CHECKING:  #173 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #173 (line in Coconut source)

        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #173 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, EventEndElement(name))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            assert name == open.name  #173 (line in Coconut source)
        element = _finished(open)  #174 (line in Coconut source)
        if open.outer is None:  #177 (line in Coconut source)
            return element  #177 (line in Coconut source)
        return _coconut_tail_call_of(_within)(open.outer, NodeElement(element))  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #180 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #180 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #180 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #180 (line in Coconut source)
                _coconut_match_set_name_attributes = _coconut.unmatched  #180 (line in Coconut source)
                name = _coconut.unmatched  #180 (line in Coconut source)
                attributes = _coconut.unmatched  #180 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #180 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_case_match_to_0[1]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, EventBeginElement if TYPE_CHECKING or _coconut_type(EventBeginElement) is _coconut_type else _coconut_checkable(EventBeginElement)):  #180 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #180 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #180 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #180 (line in Coconut source)
                        _coconut_match_set_name_attributes = _coconut_match_temp_15[1]  #180 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_case_match_check_0:  #180 (line in Coconut source)
                name = _coconut_match_set_name_name  #180 (line in Coconut source)
                attributes = _coconut_match_set_name_attributes  #180 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #180 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, EventBeginElement(name, attributes))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #180 (line in Coconut source)
            return _Open(name, attributes, (), open)  #181 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                name = _coconut_sentinel  #182 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #182 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #182 (line in Coconut source)
                _coconut_match_set_name_event = _coconut.unmatched  #182 (line in Coconut source)
                event = _coconut.unmatched  #182 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #182 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_case_match_to_0[1]  #182 (line in Coconut source)
                _coconut_case_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_case_match_check_0:  #182 (line in Coconut source)
                event = _coconut_match_set_name_event  #182 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #182 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, event)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                assert positioned is not None  #182 (line in Coconut source)
            node = _node_of(event)  #183 (line in Coconut source)
            if node is not None:  #184 (line in Coconut source)
                return _coconut_tail_call_of(_within)(open, node)  #185 (line in Coconut source)
            raise MissingEndElement(open.name, Just(positioned))  #186 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #187 (line in Coconut source)
        raise MissingEndElement(open.name, nothing)  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_advance)  #170 (line in Coconut source)


@_coconut_tco  #191 (line in Coconut source)
def _read_element(events: T.Iterator[EventPos], open: _Open) -> Element:  #191 (line in Coconut source)
    """The element that has just begun, given the events after that."""  #192 (line in Coconut source)
    while True:  #191 (line in Coconut source)
        after = _advance(open, next(events, None))  #193 (line in Coconut source)
        if (isinstance)(after, Element):  #194 (line in Coconut source)
            return after  #194 (line in Coconut source)
        try:  #194 (line in Coconut source)
            _coconut_tre_check_0 = _read_element is _coconut_recursive_func_0  #194 (line in Coconut source)
        except _coconut.NameError:  #194 (line in Coconut source)
            _coconut_tre_check_0 = False  #194 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #194 (line in Coconut source)
            (events, open,) = (events, after,)  #194 (line in Coconut source)
            continue  #194 (line in Coconut source)
        else:  #194 (line in Coconut source)
            return _coconut_tail_call_of(_read_element)(events, after)  #194 (line in Coconut source)
        return None  #191 (line in Coconut source)


_coconut_recursive_func_0 = _read_element  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_element)  #191 (line in Coconut source)


if TYPE_CHECKING:  #197 (line in Coconut source)
    def _misc_of(event: Event) -> _coconut.typing.Optional[T.List[Miscellaneous]]:  #197 (line in Coconut source)
        """What an event is outside of the root element: a list of one, or none for whitespace, unless it's something else."""  #197 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        _coconut_case_fields_8 = _coconut_match_fields(None, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
        if _coconut.isinstance(event, EventInstruction):  #200 (line in Coconut source)
            instruction = _coconut.data_fields_tuple(_coconut.fields_of(EventInstruction)(event))[0]  #200 (line in Coconut source)
            return [MiscInstruction(instruction),]  #200 (line in Coconut source)
        if _coconut.isinstance(event, EventComment):  #201 (line in Coconut source)
            _coconut_case_text_2 = _coconut.data_fields_tuple(_coconut.fields_of(EventComment)(event))[0]  #201 (line in Coconut source)
            return [MiscComment(_coconut_case_text_2),]  #201 (line in Coconut source)
        if _coconut.isinstance(event, EventContent) and _coconut.bool():  #202 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventContent)(event))[0]  #202 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, ContentText)  #202 (line in Coconut source)
            _coconut_case_text_3 = _coconut.data_fields_tuple(_coconut.fields_of(ContentText)(_coconut_case_item_1))[0]  #202 (line in Coconut source)
            if not _coconut_case_text_3.strip():  #202 (line in Coconut source)
                return []  #202 (line in Coconut source)
        return None  #203 (line in Coconut source)


else:  #197 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": 'Event', "return": '_coconut.typing.Optional[T.List[Miscellaneous]]'})  #197 (line in Coconut source)
    def _misc_of(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #197 (line in Coconut source)
        """What an event is outside of the root element: a list of one, or none for whitespace, unless it's something else."""  #197 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #197 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #197 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #197 (line in Coconut source)
        if not _coconut_match_check_2:  #200 (line in Coconut source)
            if _coconut_match_args_len == 1:  #200 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #200 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, EventInstruction if TYPE_CHECKING or _coconut_type(EventInstruction) is _coconut_type else _coconut_checkable(EventInstruction)):  #200 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, EventInstruction, 'EventInstruction', 1)  # type: _coconut_matched_fields  #200 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #200 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_17[0]  #200 (line in Coconut source)
                        if not _coconut_match_kwargs:  #200 (line in Coconut source)
                            _coconut_match_check_2 = True  #200 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #200 (line in Coconut source)
                        _coconut_match_check_2 = None  #200 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, EventInstruction, 'EventInstruction', 1, ())  #200 (line in Coconut source)
            if _coconut_match_check_2:  #200 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #200 (line in Coconut source)

                return [MiscInstruction(instruction),]  #200 (line in Coconut source)

        if not _coconut_match_check_2:  #201 (line in Coconut source)
            if _coconut_match_args_len == 1:  #201 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #201 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, EventComment if TYPE_CHECKING or _coconut_type(EventComment) is _coconut_type else _coconut_checkable(EventComment)):  #201 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_18, EventComment, 'EventComment', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #201 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_19[0]  #201 (line in Coconut source)
                        if not _coconut_match_kwargs:  #201 (line in Coconut source)
                            _coconut_match_check_2 = True  #201 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #201 (line in Coconut source)
                        _coconut_match_check_2 = None  #201 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_18, EventComment, 'EventComment', 1, ())  #201 (line in Coconut source)
            if _coconut_match_check_2:  #201 (line in Coconut source)
                text = _coconut_match_set_name_text  #201 (line in Coconut source)

                return [MiscComment(text),]  #201 (line in Coconut source)

        if not _coconut_match_check_2:  #202 (line in Coconut source)
            if _coconut_match_args_len == 1:  #202 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #202 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, EventContent if TYPE_CHECKING or _coconut_type(EventContent) is _coconut_type else _coconut_checkable(EventContent)):  #202 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_fields(_coconut_match_temp_20, EventContent, 'EventContent', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #202 (line in Coconut source)
                        _coconut_match_temp_22 = _coconut_match_temp_21[0]  #202 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_22, ContentText if TYPE_CHECKING or _coconut_type(ContentText) is _coconut_type else _coconut_checkable(ContentText)):  #202 (line in Coconut source)
                            _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, ContentText, 'ContentText', 1)  # type: _coconut_matched_fields  #202 (line in Coconut source)
                            if _coconut_match_temp_23 is not None:  #202 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_23[0]  #202 (line in Coconut source)
                                if not _coconut_match_kwargs:  #202 (line in Coconut source)
                                    _coconut_match_check_2 = True  #202 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #202 (line in Coconut source)
                                _coconut_match_check_2 = None  #202 (line in Coconut source)
                                _coconut_match_left_out_2 = (_coconut_match_temp_22, ContentText, 'ContentText', 1, ())  #202 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_21 is None:  #202 (line in Coconut source)
                        _coconut_match_check_2 = None  #202 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_20, EventContent, 'EventContent', 1, ())  #202 (line in Coconut source)
            if _coconut_match_check_2:  #202 (line in Coconut source)
                text = _coconut_match_set_name_text  #202 (line in Coconut source)
                if not text.strip():  #202 (line in Coconut source)

                    return []  #202 (line in Coconut source)
                else:  #202 (line in Coconut source)
                    _coconut_match_check_2 = False  #202 (line in Coconut source)

        if not _coconut_match_check_2:  #203 (line in Coconut source)
            if _coconut_match_args_len == 1:  #203 (line in Coconut source)
                if not _coconut_match_kwargs:  #203 (line in Coconut source)
                    _coconut_match_check_2 = True  #203 (line in Coconut source)
            if _coconut_match_check_2:  #203 (line in Coconut source)

                return None  #203 (line in Coconut source)



        if not _coconut_match_check_2:  #197 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _misc_of', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #197 (line in Coconut source)




@_coconut_tco  #206 (line in Coconut source)
def _read_misc(  #206 (line in Coconut source)
    events: T.Iterator[EventPos],  #207 (line in Coconut source)
    found: T.Tuple[Miscellaneous, ...]) -> (  #208 (line in Coconut source)
    _coconut.typing.Tuple[T.Tuple[Miscellaneous, ...], _coconut.typing.Optional[EventPos]]):  #209 (line in Coconut source)
    """What's there before something else, and that."""  #210 (line in Coconut source)
    while True:  #206 (line in Coconut source)
        positioned = next(events, None)  #211 (line in Coconut source)
        misc = None if positioned is None else _misc_of(positioned[1])  #212 (line in Coconut source)
        if misc is None:  #213 (line in Coconut source)
            return (found, positioned)  #213 (line in Coconut source)
        try:  #213 (line in Coconut source)
            _coconut_tre_check_0 = _read_misc is _coconut_recursive_func_1  #213 (line in Coconut source)
        except _coconut.NameError:  #213 (line in Coconut source)
            _coconut_tre_check_0 = False  #213 (line in Coconut source)
        if not TYPE_CHECKING and _coconut_tre_check_0:  #213 (line in Coconut source)
            (events, found,) = (events, (*found, *misc),)  #213 (line in Coconut source)
            continue  #213 (line in Coconut source)
        else:  #213 (line in Coconut source)
            return _coconut_tail_call_of(_read_misc)(events, (*found, *misc))  #213 (line in Coconut source)
        return None  #206 (line in Coconut source)


_coconut_recursive_func_1 = _read_misc  #206 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_misc)  #206 (line in Coconut source)


if TYPE_CHECKING:  #216 (line in Coconut source)
    def _read_doctype(events: T.Iterator[EventPos], following: _coconut.typing.Optional[EventPos]) -> (_coconut.typing.Tuple[Maybe[Doctype], T.Tuple[Miscellaneous, ...], _coconut.typing.Optional[EventPos]]):  #216 (line in Coconut source)

        _coconut_case_fields_10 = _coconut_match_fields(None, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((following,)))  #221 (line in Coconut source)
        if _coconut.isinstance(following, _coconut.abc.Sequence) and not _coconut.isinstance(following, (_coconut.str, _coconut.bytes)) and _coconut.len(following) == 2 and _coconut.bool():  #221 (line in Coconut source)
            _coconut_case_item_2 = following[1]  # pyright: ignore[reportGeneralTypeIssues]  #221 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, EventBeginDoctype)  #221 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(EventBeginDoctype)(_coconut_case_item_2))[0]  #221 (line in Coconut source)
            external = _coconut.data_fields_tuple(_coconut.fields_of(EventBeginDoctype)(_coconut_case_item_2))[1]  #221 (line in Coconut source)
            end = next(events, None)  #222 (line in Coconut source)
            if end is None:  #223 (line in Coconut source)
                raise UnterminatedInlineDoctype()  #224 (line in Coconut source)
            if end[1] != EventEndDoctype():  #225 (line in Coconut source)
                raise InvalidInlineDoctype(end)  #226 (line in Coconut source)
            after, _coconut_case_following_0 = _read_misc(events, ())  #227 (line in Coconut source)
            return (Just(Doctype(name, external)), after, _coconut_case_following_0)  #228 (line in Coconut source)
        _coconut_case_following_1 = _coconut_sentinel  #229 (line in Coconut source)
        return (nothing, (), _coconut_case_following_1)  #229 (line in Coconut source)


else:  #216 (line in Coconut source)
    @_coconut_match_params('0 events, following', {"events": 'T.Iterator[EventPos]', "following": '_coconut.typing.Optional[EventPos]', "return": '(_coconut.typing.Tuple[Maybe[Doctype], T.Tuple[Miscellaneous, ...], _coconut.typing.Optional[EventPos]])'})  #216 (line in Coconut source)
    def _read_doctype(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #216 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #216 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #216 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #216 (line in Coconut source)
        if not _coconut_match_check_3:  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("events" not in _coconut_match_kwargs):  #221 (line in Coconut source)
                _coconut_match_set_name_events = _coconut_match_args[0]  #221 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1]  #221 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list) or _coconut.isinstance(_coconut_match_temp_24, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_24, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_24) == 2):  #221 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24[1]  #221 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_25, EventBeginDoctype if TYPE_CHECKING or _coconut_type(EventBeginDoctype) is _coconut_type else _coconut_checkable(EventBeginDoctype)):  #221 (line in Coconut source)
                        _coconut_match_temp_26 = _coconut_match_fields(_coconut_match_temp_25, EventBeginDoctype, 'EventBeginDoctype', 2)  # type: _coconut_matched_fields  #221 (line in Coconut source)
                        if _coconut_match_temp_26 is not None:  #221 (line in Coconut source)
                            _coconut_match_set_name_name = _coconut_match_temp_26[0]  #221 (line in Coconut source)
                            _coconut_match_set_name_external = _coconut_match_temp_26[1]  #221 (line in Coconut source)
                            if not _coconut_match_kwargs:  #221 (line in Coconut source)
                                _coconut_match_check_3 = True  #221 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_26 is None:  #221 (line in Coconut source)
                            _coconut_match_check_3 = None  #221 (line in Coconut source)
                            _coconut_match_left_out_3 = (_coconut_match_temp_25, EventBeginDoctype, 'EventBeginDoctype', 2, ())  #221 (line in Coconut source)
            if _coconut_match_check_3:  #221 (line in Coconut source)
                events = _coconut_match_set_name_events  #221 (line in Coconut source)
                name = _coconut_match_set_name_name  #221 (line in Coconut source)
                external = _coconut_match_set_name_external  #221 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_24, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_24, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_24, _coconut.str_like_types)):  #221 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(events, (_, EventBeginDoctype(name, external)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #221 (line in Coconut source)

                end = next(events, None)  #222 (line in Coconut source)
                if end is None:  #223 (line in Coconut source)
                    raise UnterminatedInlineDoctype()  #224 (line in Coconut source)
                if end[1] != EventEndDoctype():  #225 (line in Coconut source)
                    raise InvalidInlineDoctype(end)  #226 (line in Coconut source)
                after, following = _read_misc(events, ())  #227 (line in Coconut source)
                return (Just(Doctype(name, external)), after, following)  #228 (line in Coconut source)

        if not _coconut_match_check_3:  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("following" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("following")  #229 (line in Coconut source)
                _coconut_match_set_name_following = _coconut_match_temp_27  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_3 = True  #229 (line in Coconut source)
            if _coconut_match_check_3:  #229 (line in Coconut source)
                following = _coconut_match_set_name_following  #229 (line in Coconut source)

                return (nothing, (), following)  #229 (line in Coconut source)



        if not _coconut_match_check_3:  #216 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _read_doctype', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #216 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def _document_of(positioned: _coconut.typing.Iterable[EventPos]) -> Document:  #232 (line in Coconut source)
    events = iter(positioned)  #233 (line in Coconut source)
    first = next(events, None)  #234 (line in Coconut source)
    starting = iter(_coconut_chain(_coconut_lazy_list(_coconut_func() for _coconut_func in  #235 (line in Coconut source)
        (lambda: ([] if first is None or first[1] == EventBeginDocument() else [first,]), _coconut_eager_thunk(lambda: events)))))  #236 (line in Coconut source)
    before, following = _read_misc(starting, ())  #238 (line in Coconut source)
    doctype, after, beginning = _read_doctype(starting, following)  #239 (line in Coconut source)
    _coconut_case_match_to_1 = beginning  #240 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #241 (line in Coconut source)
    if not TYPE_CHECKING:  #241 (line in Coconut source)
        _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_1) if (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0)) else -1  #241 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #241 (line in Coconut source)
        if TYPE_CHECKING:  #241 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #241 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #241 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #241 (line in Coconut source)
            _coconut_match_set_name_attributes = _coconut.unmatched  #241 (line in Coconut source)
            name = _coconut.unmatched  #241 (line in Coconut source)
            attributes = _coconut.unmatched  #241 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #241 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_case_match_to_1[1]  #241 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_28, EventBeginElement if TYPE_CHECKING or _coconut_type(EventBeginElement) is _coconut_type else _coconut_checkable(EventBeginElement)):  #241 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_fields(_coconut_match_temp_28, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                if _coconut_match_temp_29 is not None:  #241 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_29[0]  #241 (line in Coconut source)
                    _coconut_match_set_name_attributes = _coconut_match_temp_29[1]  #241 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #241 (line in Coconut source)
        if _coconut_case_match_check_1:  #241 (line in Coconut source)
            name = _coconut_match_set_name_name  #241 (line in Coconut source)
            attributes = _coconut_match_set_name_attributes  #241 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #241 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, EventBeginElement(name, attributes))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #241 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #241 (line in Coconut source)
        root = _read_element(starting, _Open(name, attributes, (), None))  #242 (line in Coconut source)
        epilogue, last = _read_misc(starting, ())  #243 (line in Coconut source)
        extra = (  #244 (line in Coconut source)
            next(starting, None)  #245 (line in Coconut source)
            if last is not None and last[1] == EventEndDocument()  #246 (line in Coconut source)
            else last)  #247 (line in Coconut source)
        if extra is not None:  #249 (line in Coconut source)
            raise ContentAfterRoot(extra)  #250 (line in Coconut source)
        return _coconut_tail_call_of(Document)(Prologue(before, doctype, after), root, epilogue)  #251 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #252 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 2:  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #252 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #252 (line in Coconut source)
                _coconut_match_set_name_event = _coconut.unmatched  #252 (line in Coconut source)
                event = _coconut.unmatched  #252 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #252 (line in Coconut source)
                _coconut_match_set_name_event = _coconut_case_match_to_1[1]  #252 (line in Coconut source)
                _coconut_case_match_check_1 = True  #252 (line in Coconut source)
            if _coconut_case_match_check_1:  #252 (line in Coconut source)
                event = _coconut_match_set_name_event  #252 (line in Coconut source)
            if _coconut_case_match_check_1 and not (event != EventEndDocument()):  #252 (line in Coconut source)
                _coconut_case_match_check_1 = False  #252 (line in Coconut source)

            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #252 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (_, event)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #252 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                assert beginning is not None  #252 (line in Coconut source)
                assert event != EventEndDocument()  #252 (line in Coconut source)
            raise ContentAfterRoot(beginning)  #253 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #254 (line in Coconut source)
        raise MissingRootElement()  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_of)  #232 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def fromEvents() -> ConduitT[EventPos, T.Any, Document]:  #258 (line in Coconut source)
    """
    fromEvents :: MonadThrow m => ConduitT EventPos o m Document
    -- throws an InvalidEventStream if the events aren't a document's
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_document_of, sinkList)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(fromEvents)  #258 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def elementFromEvents() -> ConduitT[EventPos, T.Any, Maybe[Element]]:  #266 (line in Coconut source)
    """
    elementFromEvents :: MonadThrow m => ConduitT EventPos o m (Maybe Element)
    -- reads one element, unless something else is next
    """  #270 (line in Coconut source)
    return _coconut_tail_call_of((bind))(await_, _on_first)  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementFromEvents)  #266 (line in Coconut source)


if TYPE_CHECKING:  #274 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    def _on_first(positioned: Maybe[EventPos]) -> ConduitT[EventPos, T.Any, Maybe[Element]]:  #274 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #274 (line in Coconut source)
            if _coconut.isinstance(positioned, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(positioned, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #274 (line in Coconut source)
                pass  #274 (line in Coconut source)
            else:  #274 (line in Coconut source)
                _coconut.match_must_be_total(positioned)  #274 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        _coconut_case_fields_12 = _coconut_match_fields(None, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        _coconut_case_fields_13 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #279 (line in Coconut source)
        _coconut_case_fields_14 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
        if _coconut.isinstance(positioned, Just) and _coconut.bool():  #276 (line in Coconut source)
            _coconut_case_item_3 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(positioned))[0]  #276 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_3, (_coconut.str, _coconut.bytes))  #276 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 2  #276 (line in Coconut source)
            _coconut_case_item_4 = _coconut_case_item_3[1]  # pyright: ignore[reportGeneralTypeIssues]  #276 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, EventBeginElement)  #276 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(EventBeginElement)(_coconut_case_item_4))[0]  #276 (line in Coconut source)
            attributes = _coconut.data_fields_tuple(_coconut.fields_of(EventBeginElement)(_coconut_case_item_4))[1]  #276 (line in Coconut source)
            return _await_element(  #276 (line in Coconut source)
                _Open(name, attributes, (), None))  #277 (line in Coconut source)
        if _coconut.isinstance(positioned, Just):  #279 (line in Coconut source)
            _coconut_case_positioned_0 = _coconut_sentinel  #279 (line in Coconut source)
            return (seqM)(leftover(_coconut_case_positioned_0), pure(nothing))  #279 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #280 (line in Coconut source)
        if _coconut.is_instance(positioned, _coconut_case_instance_0):  #280 (line in Coconut source)
            return pure(nothing)  #280 (line in Coconut source)


        raise _coconut.NotImplementedError  #274 (line in Coconut source)
else:  #274 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    @_coconut_match_params('1 positioned', {"positioned": 'Maybe[EventPos]', "return": 'ConduitT[EventPos, T.Any, Maybe[Element]]'})  #274 (line in Coconut source)
    def _on_first(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #274 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
        if not TYPE_CHECKING:  #274 (line in Coconut source)
            _coconut_match_temp_30 = _coconut_sentinel  #274 (line in Coconut source)
        if not _coconut_match_check_4:  #276 (line in Coconut source)
            if not TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_case_fact_2 = (_coconut.isinstance(_coconut_match_args[0], Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) if _coconut_match_args_len == 1 else False  #276 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #276 (line in Coconut source)
                if _coconut_match_args_len == 1:  #276 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_args[0]  #276 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_31, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #276 (line in Coconut source)
                        _coconut_match_temp_30 = _coconut_match_fields(_coconut_match_temp_31, Just, 'Just', 1)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                        if _coconut_match_temp_30 is not None:  #276 (line in Coconut source)
                            _coconut_match_temp_32 = _coconut_match_temp_30[0]  #276 (line in Coconut source)
                            if ((_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list) or _coconut.isinstance(_coconut_match_temp_32, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_32, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_32) == 2):  #276 (line in Coconut source)
                                _coconut_match_temp_33 = _coconut_match_temp_32[1]  #276 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_33, EventBeginElement if TYPE_CHECKING or _coconut_type(EventBeginElement) is _coconut_type else _coconut_checkable(EventBeginElement)):  #276 (line in Coconut source)
                                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, EventBeginElement, 'EventBeginElement', 2)  # type: _coconut_matched_fields  #276 (line in Coconut source)
                                    if _coconut_match_temp_34 is not None:  #276 (line in Coconut source)
                                        _coconut_match_set_name_name = _coconut_match_temp_34[0]  #276 (line in Coconut source)
                                        _coconut_match_set_name_attributes = _coconut_match_temp_34[1]  #276 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #276 (line in Coconut source)
                                            _coconut_match_check_4 = True  #276 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_34 is None:  #276 (line in Coconut source)
                                        _coconut_match_check_4 = None  #276 (line in Coconut source)
                                        _coconut_match_left_out_4 = (_coconut_match_temp_33, EventBeginElement, 'EventBeginElement', 2, ())  #276 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_30 is None:  #276 (line in Coconut source)
                            _coconut_match_check_4 = None  #276 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_31, Just, 'Just', 1, ())  #276 (line in Coconut source)
                if _coconut_match_check_4:  #276 (line in Coconut source)
                    name = _coconut_match_set_name_name  #276 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #276 (line in Coconut source)
                    if _coconut_match_check_4 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_32, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_32, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_32, _coconut.str_like_types)):  #276 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(Just((_, EventBeginElement(name, attributes))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #276 (line in Coconut source)

                    return _coconut_tail_call_of(_await_element)(  #276 (line in Coconut source)
                        _Open(name, attributes, (), None))  #277 (line in Coconut source)

        if not _coconut_match_check_4:  #279 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_2:  #279 (line in Coconut source)
                if _coconut_match_args_len == 1:  #279 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_args[0]  #279 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_35, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #279 (line in Coconut source)
                        _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_30 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #279 (line in Coconut source)
                        if _coconut_match_temp_36 is not None:  #279 (line in Coconut source)
                            _coconut_match_set_name_positioned = _coconut_match_temp_36[0]  #279 (line in Coconut source)
                            if not _coconut_match_kwargs:  #279 (line in Coconut source)
                                _coconut_match_check_4 = True  #279 (line in Coconut source)
                        elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #279 (line in Coconut source)
                            _coconut_match_check_4 = None  #279 (line in Coconut source)
                            _coconut_match_left_out_4 = (_coconut_match_temp_35, Just, 'Just', 1, ())  #279 (line in Coconut source)
                if _coconut_match_check_4:  #279 (line in Coconut source)
                    positioned = _coconut_match_set_name_positioned  #279 (line in Coconut source)

                    return _coconut_tail_call_of((seqM))(leftover(positioned), pure(nothing))  #279 (line in Coconut source)

        if not _coconut_match_check_4:  #280 (line in Coconut source)
            if _coconut_match_args_len == 1:  #280 (line in Coconut source)
                _coconut_match_temp_37 = _coconut_match_args[0]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_37, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #280 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_fields(_coconut_match_temp_37, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
                    if _coconut_match_temp_38 is not None:  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_4 = True  #280 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_38 is None:  #280 (line in Coconut source)
                        _coconut_match_check_4 = None  #280 (line in Coconut source)
                        _coconut_match_left_out_4 = (_coconut_match_temp_37, Nothing, 'Nothing', 0, ())  #280 (line in Coconut source)
            if _coconut_match_check_4:  #280 (line in Coconut source)

                return _coconut_tail_call_of(pure)(nothing)  #280 (line in Coconut source)



        if not _coconut_match_check_4:  #274 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _on_first', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_4 is None and _coconut_match_left_out_4)  #274 (line in Coconut source)




@do  #283 (line in Coconut source)
@_coconut_lazy_annotated  #284 (line in Coconut source)
async def _await_element(open: _Open) -> ConduitT[EventPos, T.Any, Maybe[Element]]:  #284 (line in Coconut source)
    after = _advance(open, maybe(None, ident, await await_))  #285 (line in Coconut source)
    return pure(Just(after)) if (isinstance)(after, Element) else _await_element(after)  #286 (line in Coconut source)


# Changing every node of an element, without a stack frame for each element that's in another:



class _Changing(_coconut.NamedTuple("_Changing", [("element", 'T.Any'), ("waiting", 'T.Iterator[T.Any]'), ("done", 'T.Any'), ("outer", '_coconut.typing.Optional[_Changing]')])):  #292 (line in Coconut source)
    __slots__ = ()  #292 (line in Coconut source)
    _coconut_is_data = True  #292 (line in Coconut source)
    __match_args__ = ('element', 'waiting', 'done', 'outer')  #292 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #292 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #292 (line in Coconut source)
    def __eq__(self, other):  #292 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #292 (line in Coconut source)
    def __hash__(self):  #292 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #292 (line in Coconut source)
    if not TYPE_CHECKING:  #292 (line in Coconut source)
        element: T.Any  #292 (line in Coconut source)
        waiting: T.Iterator[T.Any]  #292 (line in Coconut source)
        done: T.Any  #292 (line in Coconut source)
        outer: _coconut.typing.Optional[_Changing]  #292 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #292 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #292 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #292 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #292 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #292 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (element, waiting, done, outer,) = _coconut.data_field_getters(4)  #292 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #292 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('element', 'waiting', 'done', 'outer'))  #292 (line in Coconut source)


def _with(at: _Changing, node: T.Any) -> _Changing:  #300 (line in Coconut source)
    return _Changing(  #300 (line in Coconut source)
        at.element, at.waiting, (node, at.done), at.outer)  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #300 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _convert(  #305 (line in Coconut source)
    make: _coconut.typing.Callable[[T.Any, T.List[T.Any]], T.Any],  #306 (line in Coconut source)
    wrap: _coconut.typing.Callable[[T.Any], T.Any],  #307 (line in Coconut source)
    on_node: _coconut.typing.Callable[[T.Any], T.Any],  #308 (line in Coconut source)
    element: T.Any  #309 (line in Coconut source)
    ) -> T.Any:  #310 (line in Coconut source)
    """
    An element, given how to make one from the old one and its new nodes, how to
    make a node of that, and what to do to nodes that aren't elements.
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(_convert_from)(  #315 (line in Coconut source)
        make, wrap, on_node, _Changing(element, iter(element.elementNodes), (), None))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert)  #305 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def _convert_from(make: T.Any, wrap: T.Any, on_node: T.Any, at: _Changing) -> T.Any:  #320 (line in Coconut source)
    node = next(at.waiting, None)  #321 (line in Coconut source)
    if node is None:  #322 (line in Coconut source)
        made = make(at.element, list(unfold(lambda cell: cell or None, at.done))[::-1])  #323 (line in Coconut source)
        if at.outer is None:  #324 (line in Coconut source)
            return made  #325 (line in Coconut source)
        return _coconut_tail_call_of(_convert_from)(make, wrap, on_node, _with(at.outer, wrap(made)))  #326 (line in Coconut source)
    inner = getattr(node, "element", None)  #327 (line in Coconut source)
    if inner is None:  #328 (line in Coconut source)
        return _coconut_tail_call_of(_convert_from)(make, wrap, on_node, _with(at, on_node(node)))  #329 (line in Coconut source)
    return _coconut_tail_call_of(_convert_from)(  #330 (line in Coconut source)
        make, wrap, on_node, _Changing(inner, iter(inner.elementNodes), (), at))  #331 (line in Coconut source)


# Events from documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_convert_from)  #320 (line in Coconut source)


if TYPE_CHECKING:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    def _misc_event(misc: Miscellaneous) -> Event:  #338 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #338 (line in Coconut source)
            if _coconut.isinstance(misc, _coconut.unhandled_data_type(MiscInstruction, 1)[0] or MiscInstruction) or _coconut.isinstance(misc, _coconut.unhandled_data_type(MiscComment, 1)[0] or MiscComment):  #338 (line in Coconut source)
                pass  #338 (line in Coconut source)
            else:  #338 (line in Coconut source)
                _coconut.match_must_be_total(misc)  #338 (line in Coconut source)
        _coconut_case_fields_15 = _coconut_match_fields(None, MiscInstruction, 'MiscInstruction', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
        _coconut_case_fields_16 = _coconut_match_fields(None, MiscComment, 'MiscComment', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
        if _coconut.isinstance(misc, MiscInstruction):  #340 (line in Coconut source)
            instruction = _coconut.data_fields_tuple(_coconut.fields_of(MiscInstruction)(misc))[0]  #340 (line in Coconut source)
            return EventInstruction(instruction)  #340 (line in Coconut source)
        if _coconut.isinstance(misc, MiscComment):  #341 (line in Coconut source)
            text = _coconut.data_fields_tuple(_coconut.fields_of(MiscComment)(misc))[0]  #341 (line in Coconut source)
            return EventComment(text)  #341 (line in Coconut source)


        raise _coconut.NotImplementedError  #338 (line in Coconut source)
else:  #338 (line in Coconut source)
    @_coconut_tco  #338 (line in Coconut source)
    @_coconut_match_params('1 misc', {"misc": 'Miscellaneous', "return": 'Event'})  #338 (line in Coconut source)
    def _misc_event(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #338 (line in Coconut source)

        _coconut_match_check_5 = False  # type: _coconut.bool  #338 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #338 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #338 (line in Coconut source)
        if not _coconut_match_check_5:  #340 (line in Coconut source)
            if _coconut_match_args_len == 1:  #340 (line in Coconut source)
                _coconut_match_temp_39 = _coconut_match_args[0]  #340 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_39, MiscInstruction if TYPE_CHECKING or _coconut_type(MiscInstruction) is _coconut_type else _coconut_checkable(MiscInstruction)):  #340 (line in Coconut source)
                    _coconut_match_temp_40 = _coconut_match_fields(_coconut_match_temp_39, MiscInstruction, 'MiscInstruction', 1)  # type: _coconut_matched_fields  #340 (line in Coconut source)
                    if _coconut_match_temp_40 is not None:  #340 (line in Coconut source)
                        _coconut_match_set_name_instruction = _coconut_match_temp_40[0]  #340 (line in Coconut source)
                        if not _coconut_match_kwargs:  #340 (line in Coconut source)
                            _coconut_match_check_5 = True  #340 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_40 is None:  #340 (line in Coconut source)
                        _coconut_match_check_5 = None  #340 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_39, MiscInstruction, 'MiscInstruction', 1, ())  #340 (line in Coconut source)
            if _coconut_match_check_5:  #340 (line in Coconut source)
                instruction = _coconut_match_set_name_instruction  #340 (line in Coconut source)

                return _coconut_tail_call_of(EventInstruction)(instruction)  #340 (line in Coconut source)

        if not _coconut_match_check_5:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[0]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_41, MiscComment if TYPE_CHECKING or _coconut_type(MiscComment) is _coconut_type else _coconut_checkable(MiscComment)):  #341 (line in Coconut source)
                    _coconut_match_temp_42 = _coconut_match_fields(_coconut_match_temp_41, MiscComment, 'MiscComment', 1)  # type: _coconut_matched_fields  #341 (line in Coconut source)
                    if _coconut_match_temp_42 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_42[0]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_5 = True  #341 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_42 is None:  #341 (line in Coconut source)
                        _coconut_match_check_5 = None  #341 (line in Coconut source)
                        _coconut_match_left_out_5 = (_coconut_match_temp_41, MiscComment, 'MiscComment', 1, ())  #341 (line in Coconut source)
            if _coconut_match_check_5:  #341 (line in Coconut source)
                text = _coconut_match_set_name_text  #341 (line in Coconut source)

                return _coconut_tail_call_of(EventComment)(text)  #341 (line in Coconut source)



        if not _coconut_match_check_5:  #338 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _misc_event', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_5 is None and _coconut_match_left_out_5)  #338 (line in Coconut source)




def toEvents(document: Document) -> T.List[Event]:  #344 (line in Coconut source)
    """
    toEvents :: Document -> [Event]
    """  #347 (line in Coconut source)
    _coconut_where_prologue_0 = document.documentPrologue  #364 (line in Coconut source)


    return [  #348 (line in Coconut source)
        EventBeginDocument(),  #349 (line in Coconut source)
        *map(_misc_event, _coconut_where_prologue_0.prologueBefore),  #350 (line in Coconut source)
        *maybe([],  #351 (line in Coconut source)
            lambda doctype: [  #353 (line in Coconut source)
                EventBeginDoctype(doctype.doctypeName, doctype.doctypeID),  #354 (line in Coconut source)
                EventEndDoctype()],  #355 (line in Coconut source)
            _coconut_where_prologue_0.prologueDoctype),  #357 (line in Coconut source)
        *map(_misc_event, _coconut_where_prologue_0.prologueAfter),  #359 (line in Coconut source)
        *elementToEvents(document.documentRoot),  #360 (line in Coconut source)
        *map(_misc_event, document.documentEpilogue),  #361 (line in Coconut source)
        EventEndDocument()]  #362 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(toEvents)  #344 (line in Coconut source)


def elementToEvents(element: Element) -> T.List[Event]:  #367 (line in Coconut source)
    """
    elementToEvents :: Element -> [Event]
    """  #370 (line in Coconut source)
    return list(unfold(_next_piece, (NodeElement(element), ())))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(elementToEvents)  #367 (line in Coconut source)


if TYPE_CHECKING:  #374 (line in Coconut source)
    def _next_piece(waiting: T.Any) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Event, T.Any])]:  #374 (line in Coconut source)
        """The next event of a linked list of nodes and events, and what's left of it."""  #374 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #374 (line in Coconut source)
            if _coconut.isinstance(waiting, _coconut.tuple) and _coconut.len(waiting) == 0 or _coconut.isinstance(waiting, _coconut.tuple) and _coconut.len(waiting) == 2:  #374 (line in Coconut source)
                pass  #374 (line in Coconut source)
            else:  #374 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(waiting, waiting if not _coconut.isinstance(waiting, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #374 (line in Coconut source)
        _coconut_case_fields_17 = _coconut_match_fields(None, NodeElement, 'NodeElement', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        _coconut_case_fields_18 = _coconut_match_fields(None, Element, 'Element', 3)  # type: _coconut_matched_fields  #378 (line in Coconut source)
        _coconut_case_fields_19 = _coconut_match_fields(None, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #386 (line in Coconut source)
        _coconut_case_fields_20 = _coconut_match_fields(None, NodeComment, 'NodeComment', 1)  # type: _coconut_matched_fields  #387 (line in Coconut source)
        _coconut_case_fields_21 = _coconut_match_fields(None, NodeInstruction, 'NodeInstruction', 1)  # type: _coconut_matched_fields  #388 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((waiting,)))  #377 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 0:  #377 (line in Coconut source)
            return None  #377 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((waiting,)))  #378 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2 and _coconut.bool():  #378 (line in Coconut source)
            _coconut_case_item_5 = waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, NodeElement)  #378 (line in Coconut source)
            _coconut_case_item_6 = _coconut.data_fields_tuple(_coconut.fields_of(NodeElement)(_coconut_case_item_5))[0]  #378 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, Element)  #378 (line in Coconut source)
            name = _coconut.data_fields_tuple(_coconut.fields_of(Element)(_coconut_case_item_6))[0]  #378 (line in Coconut source)
            attributes = _coconut.data_fields_tuple(_coconut.fields_of(Element)(_coconut_case_item_6))[1]  #378 (line in Coconut source)
            nodes = _coconut.data_fields_tuple(_coconut.fields_of(Element)(_coconut_case_item_6))[2]  #378 (line in Coconut source)
            _coconut_case_rest_0 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #378 (line in Coconut source)
            return (EventBeginElement(name, attributes),  #379 (line in Coconut source)
                reduce(  #380 (line in Coconut source)
                    lambda linked, node: (node, linked),  #381 (line in Coconut source)
                    reversed(nodes),  #382 (line in Coconut source)
                    (EventEndElement(name), _coconut_case_rest_0)))  #383 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((waiting,)))  #386 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2 and _coconut.bool():  #386 (line in Coconut source)
            content = _coconut_sentinel  #386 (line in Coconut source)
            _coconut_case_item_7 = waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #386 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, NodeContent)  #386 (line in Coconut source)
            _coconut_case_rest_1 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #386 (line in Coconut source)
            return (EventContent(content), _coconut_case_rest_1)  #386 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((waiting,)))  #387 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2 and _coconut.bool():  #387 (line in Coconut source)
            text = _coconut_sentinel  #387 (line in Coconut source)
            _coconut_case_item_8 = waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #387 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, NodeComment)  #387 (line in Coconut source)
            _coconut_case_rest_2 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #387 (line in Coconut source)
            return (EventComment(text), _coconut_case_rest_2)  #387 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((waiting,)))  #388 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2 and _coconut.bool():  #388 (line in Coconut source)
            instruction = _coconut_sentinel  #388 (line in Coconut source)
            _coconut_case_item_9 = waiting[0]  # pyright: ignore[reportGeneralTypeIssues]  #388 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, NodeInstruction)  #388 (line in Coconut source)
            _coconut_case_rest_3 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #388 (line in Coconut source)
            return (EventInstruction(instruction), _coconut_case_rest_3)  #388 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((waiting,)))  #389 (line in Coconut source)
        if _coconut.isinstance(waiting, _coconut.abc.Sequence) and not _coconut.isinstance(waiting, (_coconut.str, _coconut.bytes)) and _coconut.len(waiting) == 2:  #389 (line in Coconut source)
            event = _coconut_sentinel  #389 (line in Coconut source)
            _coconut_case_rest_4 = waiting[1]  # pyright: ignore[reportGeneralTypeIssues]  #389 (line in Coconut source)
            return (event, _coconut_case_rest_4)  #389 (line in Coconut source)


        # Reading:


        raise _coconut.NotImplementedError  #374 (line in Coconut source)
else:  #374 (line in Coconut source)
    @_coconut_match_params('1 waiting', {"waiting": 'T.Any', "return": '_coconut.typing.Optional[(_coconut.typing.Tuple[Event, T.Any])]'})  #374 (line in Coconut source)
    def _next_piece(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #374 (line in Coconut source)
        """The next event of a linked list of nodes and events, and what's left of it."""  #374 (line in Coconut source)

        _coconut_match_check_6 = False  # type: _coconut.bool  #374 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #374 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #374 (line in Coconut source)
        if not _coconut_match_check_6:  #377 (line in Coconut source)
            if not TYPE_CHECKING:  #377 (line in Coconut source)
                _coconut_case_fact_3 = (_coconut.len(_coconut_match_args[0]) if (_coconut.isinstance(_coconut_match_args[0], _coconut.tuple) or _coconut.isinstance(_coconut_match_args[0], _coconut.list) or _coconut.isinstance(_coconut_match_args[0], _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_args[0], "ndim", 1) != 0)) else -1) if _coconut_match_args_len == 1 else -1  #377 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 0:  #377 (line in Coconut source)
                if _coconut_match_args_len == 1:  #377 (line in Coconut source)
                    _coconut_match_temp_43 = _coconut_match_args[0]  #377 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list) or _coconut.isinstance(_coconut_match_temp_43, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_43, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_43) == 0):  #377 (line in Coconut source)
                        if not _coconut_match_kwargs:  #377 (line in Coconut source)
                            _coconut_match_check_6 = True  #377 (line in Coconut source)
                if _coconut_match_check_6:  #377 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_43, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_43, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_43, _coconut.str_like_types)):  #377 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(())\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #377 (line in Coconut source)

                    return None  #377 (line in Coconut source)

        if not _coconut_match_check_6:  #378 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #378 (line in Coconut source)
                if _coconut_match_args_len == 1:  #378 (line in Coconut source)
                    _coconut_match_temp_44 = _coconut_match_args[0]  #378 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list) or _coconut.isinstance(_coconut_match_temp_44, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_44, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_44) == 2):  #378 (line in Coconut source)
                        _coconut_match_temp_45 = _coconut_match_temp_44[0]  #378 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_44[1]  #378 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_45, NodeElement if TYPE_CHECKING or _coconut_type(NodeElement) is _coconut_type else _coconut_checkable(NodeElement)):  #378 (line in Coconut source)
                            _coconut_match_temp_46 = _coconut_match_fields(_coconut_match_temp_45, NodeElement, 'NodeElement', 1)  # type: _coconut_matched_fields  #378 (line in Coconut source)
                            if _coconut_match_temp_46 is not None:  #378 (line in Coconut source)
                                _coconut_match_temp_47 = _coconut_match_temp_46[0]  #378 (line in Coconut source)
                                if _coconut.isinstance(_coconut_match_temp_47, Element if TYPE_CHECKING or _coconut_type(Element) is _coconut_type else _coconut_checkable(Element)):  #378 (line in Coconut source)
                                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_47, Element, 'Element', 3)  # type: _coconut_matched_fields  #378 (line in Coconut source)
                                    if _coconut_match_temp_48 is not None:  #378 (line in Coconut source)
                                        _coconut_match_set_name_name = _coconut_match_temp_48[0]  #378 (line in Coconut source)
                                        _coconut_match_set_name_attributes = _coconut_match_temp_48[1]  #378 (line in Coconut source)
                                        _coconut_match_set_name_nodes = _coconut_match_temp_48[2]  #378 (line in Coconut source)
                                        if not _coconut_match_kwargs:  #378 (line in Coconut source)
                                            _coconut_match_check_6 = True  #378 (line in Coconut source)
                                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #378 (line in Coconut source)
                                        _coconut_match_check_6 = None  #378 (line in Coconut source)
                                        _coconut_match_left_out_6 = (_coconut_match_temp_47, Element, 'Element', 3, ())  #378 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_46 is None:  #378 (line in Coconut source)
                                _coconut_match_check_6 = None  #378 (line in Coconut source)
                                _coconut_match_left_out_6 = (_coconut_match_temp_45, NodeElement, 'NodeElement', 1, ())  #378 (line in Coconut source)
                if _coconut_match_check_6:  #378 (line in Coconut source)
                    name = _coconut_match_set_name_name  #378 (line in Coconut source)
                    attributes = _coconut_match_set_name_attributes  #378 (line in Coconut source)
                    nodes = _coconut_match_set_name_nodes  #378 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #378 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_44, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_44, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_44, _coconut.str_like_types)):  #378 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((NodeElement(Element(name, attributes, nodes)), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #378 (line in Coconut source)

                    return (EventBeginElement(name, attributes),  #379 (line in Coconut source)
                        reduce(  #380 (line in Coconut source)
                            lambda linked, node: (node, linked),  #381 (line in Coconut source)
                            reversed(nodes),  #382 (line in Coconut source)
                            (EventEndElement(name), rest)))  #383 (line in Coconut source)

        if not _coconut_match_check_6:  #386 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #386 (line in Coconut source)
                if _coconut_match_args_len == 1:  #386 (line in Coconut source)
                    _coconut_match_temp_49 = _coconut_match_args[0]  #386 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) == 2):  #386 (line in Coconut source)
                        _coconut_match_temp_50 = _coconut_match_temp_49[0]  #386 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_49[1]  #386 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_50, NodeContent if TYPE_CHECKING or _coconut_type(NodeContent) is _coconut_type else _coconut_checkable(NodeContent)):  #386 (line in Coconut source)
                            _coconut_match_temp_51 = _coconut_match_fields(_coconut_match_temp_50, NodeContent, 'NodeContent', 1)  # type: _coconut_matched_fields  #386 (line in Coconut source)
                            if _coconut_match_temp_51 is not None:  #386 (line in Coconut source)
                                _coconut_match_set_name_content = _coconut_match_temp_51[0]  #386 (line in Coconut source)
                                if not _coconut_match_kwargs:  #386 (line in Coconut source)
                                    _coconut_match_check_6 = True  #386 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_51 is None:  #386 (line in Coconut source)
                                _coconut_match_check_6 = None  #386 (line in Coconut source)
                                _coconut_match_left_out_6 = (_coconut_match_temp_50, NodeContent, 'NodeContent', 1, ())  #386 (line in Coconut source)
                if _coconut_match_check_6:  #386 (line in Coconut source)
                    content = _coconut_match_set_name_content  #386 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #386 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #386 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((NodeContent(content), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #386 (line in Coconut source)

                    return (EventContent(content), rest)  #386 (line in Coconut source)

        if not _coconut_match_check_6:  #387 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #387 (line in Coconut source)
                if _coconut_match_args_len == 1:  #387 (line in Coconut source)
                    _coconut_match_temp_52 = _coconut_match_args[0]  #387 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list) or _coconut.isinstance(_coconut_match_temp_52, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_52, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_52) == 2):  #387 (line in Coconut source)
                        _coconut_match_temp_53 = _coconut_match_temp_52[0]  #387 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_52[1]  #387 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_53, NodeComment if TYPE_CHECKING or _coconut_type(NodeComment) is _coconut_type else _coconut_checkable(NodeComment)):  #387 (line in Coconut source)
                            _coconut_match_temp_54 = _coconut_match_fields(_coconut_match_temp_53, NodeComment, 'NodeComment', 1)  # type: _coconut_matched_fields  #387 (line in Coconut source)
                            if _coconut_match_temp_54 is not None:  #387 (line in Coconut source)
                                _coconut_match_set_name_text = _coconut_match_temp_54[0]  #387 (line in Coconut source)
                                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                                    _coconut_match_check_6 = True  #387 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_54 is None:  #387 (line in Coconut source)
                                _coconut_match_check_6 = None  #387 (line in Coconut source)
                                _coconut_match_left_out_6 = (_coconut_match_temp_53, NodeComment, 'NodeComment', 1, ())  #387 (line in Coconut source)
                if _coconut_match_check_6:  #387 (line in Coconut source)
                    text = _coconut_match_set_name_text  #387 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #387 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_52, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_52, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_52, _coconut.str_like_types)):  #387 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((NodeComment(text), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #387 (line in Coconut source)

                    return (EventComment(text), rest)  #387 (line in Coconut source)

        if not _coconut_match_check_6:  #388 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #388 (line in Coconut source)
                if _coconut_match_args_len == 1:  #388 (line in Coconut source)
                    _coconut_match_temp_55 = _coconut_match_args[0]  #388 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list) or _coconut.isinstance(_coconut_match_temp_55, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_55, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_55) == 2):  #388 (line in Coconut source)
                        _coconut_match_temp_56 = _coconut_match_temp_55[0]  #388 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_55[1]  #388 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_56, NodeInstruction if TYPE_CHECKING or _coconut_type(NodeInstruction) is _coconut_type else _coconut_checkable(NodeInstruction)):  #388 (line in Coconut source)
                            _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_56, NodeInstruction, 'NodeInstruction', 1)  # type: _coconut_matched_fields  #388 (line in Coconut source)
                            if _coconut_match_temp_57 is not None:  #388 (line in Coconut source)
                                _coconut_match_set_name_instruction = _coconut_match_temp_57[0]  #388 (line in Coconut source)
                                if not _coconut_match_kwargs:  #388 (line in Coconut source)
                                    _coconut_match_check_6 = True  #388 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #388 (line in Coconut source)
                                _coconut_match_check_6 = None  #388 (line in Coconut source)
                                _coconut_match_left_out_6 = (_coconut_match_temp_56, NodeInstruction, 'NodeInstruction', 1, ())  #388 (line in Coconut source)
                if _coconut_match_check_6:  #388 (line in Coconut source)
                    instruction = _coconut_match_set_name_instruction  #388 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #388 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_55, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_55, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_55, _coconut.str_like_types)):  #388 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((NodeInstruction(instruction), rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #388 (line in Coconut source)

                    return (EventInstruction(instruction), rest)  #388 (line in Coconut source)

        if not _coconut_match_check_6:  #389 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_3 == 2:  #389 (line in Coconut source)
                if _coconut_match_args_len == 1:  #389 (line in Coconut source)
                    _coconut_match_temp_58 = _coconut_match_args[0]  #389 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list) or _coconut.isinstance(_coconut_match_temp_58, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_58, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_58) == 2):  #389 (line in Coconut source)
                        _coconut_match_set_name_event = _coconut_match_temp_58[0]  #389 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_58[1]  #389 (line in Coconut source)
                        if not _coconut_match_kwargs:  #389 (line in Coconut source)
                            _coconut_match_check_6 = True  #389 (line in Coconut source)
                if _coconut_match_check_6:  #389 (line in Coconut source)
                    event = _coconut_match_set_name_event  #389 (line in Coconut source)
                    rest = _coconut_match_set_name_rest  #389 (line in Coconut source)
                    if _coconut_match_check_6 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_58, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_58, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_58, _coconut.str_like_types)):  #389 (line in Coconut source)
                        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((event, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #389 (line in Coconut source)

                    return (event, rest)  #389 (line in Coconut source)






        if not _coconut_match_check_6:  #374 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _next_piece', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_6 is None and _coconut_match_left_out_6)  #374 (line in Coconut source)




_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #395 (line in Coconut source)

@_coconut_tco  #396 (line in Coconut source)
def _trying(func: _coconut.typing.Callable[[], _coconut_typevar_A_0]) -> Either[Exception, _coconut_typevar_A_0]:  #395 (line in Coconut source)
    try:  #396 (line in Coconut source)
        return Right(func())  #397 (line in Coconut source)
    except Exception as err:  #398 (line in Coconut source)
        return _coconut_tail_call_of(Left)(err)  #399 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trying)  #395 (line in Coconut source)


@_coconut_tco  #402 (line in Coconut source)
def parseText_(settings: ParseSettings, text: str) -> Document:  #402 (line in Coconut source)
    """
    parseText_ :: ParseSettings -> Text -> Document
    -- raises what parseText returns
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(_document_of)(_parse_events(settings, text))  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText_)  #402 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def parseText(settings: ParseSettings, text: str) -> Either[Exception, Document]:  #410 (line in Coconut source)
    """
    parseText :: ParseSettings -> Text -> Either SomeException Document
    """  #413 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseText_(settings, text))  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseText)  #410 (line in Coconut source)


@_coconut_tco  #417 (line in Coconut source)
def _decoded(document: bytes) -> str:  #417 (line in Coconut source)
    _coconut_where_name_0, _coconut_where_skipped_0 = _encoding_of(document)  #418 (line in Coconut source)


    return _coconut_tail_call_of(document[_coconut_where_skipped_0:].decode)(_coconut_where_name_0)  #417 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #417 (line in Coconut source)


@_coconut_tco  #421 (line in Coconut source)
def parseLBS_(settings: ParseSettings, document: bytes) -> Document:  #421 (line in Coconut source)
    """
    parseLBS_ :: ParseSettings -> ByteString -> Document
    """  #424 (line in Coconut source)
    return _coconut_tail_call_of(parseText_)(settings, _decoded(document))  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS_)  #421 (line in Coconut source)


@_coconut_tco  #428 (line in Coconut source)
def parseLBS(settings: ParseSettings, document: bytes) -> Either[Exception, Document]:  #428 (line in Coconut source)
    """
    parseLBS :: ParseSettings -> ByteString -> Either SomeException Document
    """  #431 (line in Coconut source)
    return _coconut_tail_call_of(_trying)(lambda: parseLBS_(settings, document))  #432 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseLBS)  #428 (line in Coconut source)


@_coconut_tco  #435 (line in Coconut source)
def readFile(settings: ParseSettings, path: str) -> IO[Document]:  #435 (line in Coconut source)
    """
    readFile :: ParseSettings -> FilePath -> IO Document
    """  #438 (line in Coconut source)
    return _coconut_tail_call_of((bind))(_B.readFile(path), (lambda document: IO(lambda: parseLBS_(settings, document))))  #439 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(readFile)  #435 (line in Coconut source)


@_coconut_tco  #442 (line in Coconut source)
def sinkDoc(settings: ParseSettings) -> ConduitT[bytes, T.Any, Document]:  #442 (line in Coconut source)
    """
    sinkDoc :: MonadThrow m => ParseSettings -> ConduitT ByteString o m Document
    """  #445 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_P.parseBytesPos(settings), fromEvents())  #446 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkDoc)  #442 (line in Coconut source)


@_coconut_tco  #449 (line in Coconut source)
def sinkTextDoc(settings: ParseSettings) -> ConduitT[str, T.Any, Document]:  #449 (line in Coconut source)
    """
    sinkTextDoc :: MonadThrow m => ParseSettings -> ConduitT Text o m Document
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(_P.parseTextPos(settings), fromEvents())  #453 (line in Coconut source)


# Writing:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sinkTextDoc)  #449 (line in Coconut source)


@_coconut_tco  #459 (line in Coconut source)
def _render_document(  #459 (line in Coconut source)
    settings: RenderSettings,  #460 (line in Coconut source)
    document: Document  #461 (line in Coconut source)
    ) -> str:  #462 (line in Coconut source)
    return _coconut_tail_call_of(_render_events)(  #462 (line in Coconut source)
        settings, toEvents(document))  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_render_document)  #459 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def renderLBS(settings: RenderSettings, document: Document) -> bytes:  #467 (line in Coconut source)
    """
    renderLBS :: RenderSettings -> Document -> ByteString
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(_render_document(settings, document).encode)()  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderLBS)  #467 (line in Coconut source)


@_coconut_tco  #474 (line in Coconut source)
def writeFile(settings: RenderSettings, path: str, document: Document) -> IO[T.Any]:  #474 (line in Coconut source)
    """
    writeFile :: RenderSettings -> FilePath -> Document -> IO ()
    """  #477 (line in Coconut source)
    return _coconut_tail_call_of(_B.writeFile)(path, renderLBS(settings, document))  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(writeFile)  #474 (line in Coconut source)


@_coconut_tco  #481 (line in Coconut source)
def renderText(  #481 (line in Coconut source)
    settings: RenderSettings,  #482 (line in Coconut source)
    document: Document  #483 (line in Coconut source)
    ) -> ConduitT[T.Any, str, T.Any]:  #484 (line in Coconut source)
    """
    renderText :: (MonadThrow m, PrimMonad m) => RenderSettings -> Document -> ConduitT i Text m ()
    """  #487 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(yieldMany(toEvents(document)), _R.renderText(settings))  #488 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderText)  #481 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def renderBytes(  #491 (line in Coconut source)
    settings: RenderSettings,  #492 (line in Coconut source)
    document: Document  #493 (line in Coconut source)
    ) -> ConduitT[T.Any, bytes, T.Any]:  #494 (line in Coconut source)
    """
    renderBytes :: PrimMonad m => RenderSettings -> Document -> ConduitT i ByteString m ()
    """  #497 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(yieldMany(toEvents(document)), _R.renderBytes(settings))  #498 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBytes)  #491 (line in Coconut source)


@_coconut_tco  #501 (line in Coconut source)
def renderBuilder(  #501 (line in Coconut source)
    settings: RenderSettings,  #502 (line in Coconut source)
    document: Document  #503 (line in Coconut source)
    ) -> ConduitT[T.Any, Builder, T.Any]:  #504 (line in Coconut source)
    """
    renderBuilder :: Monad m => RenderSettings -> Document -> ConduitT i Builder m ()
    """  #507 (line in Coconut source)
    return _coconut_tail_call_of(fuse)(yieldMany(toEvents(document)), _R.renderBuilder(settings))  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderBuilder)  #501 (line in Coconut source)


__all__ = [  #511 (line in Coconut source)
    "ParseSettings",  #512 (line in Coconut source)
    "RenderSettings",  #513 (line in Coconut source)
    "InvalidEventStream",  #514 (line in Coconut source)
    "ContentAfterRoot",  #515 (line in Coconut source)
    "MissingRootElement",  #516 (line in Coconut source)
    "InvalidInlineDoctype",  #517 (line in Coconut source)
    "UnterminatedInlineDoctype",  #518 (line in Coconut source)
    "MissingEndElement",  #519 (line in Coconut source)
    "fromEvents",  #520 (line in Coconut source)
    "elementFromEvents",  #521 (line in Coconut source)
    "toEvents",  #522 (line in Coconut source)
    "elementToEvents",  #523 (line in Coconut source)
    "parseText_",  #524 (line in Coconut source)
    "parseText",  #525 (line in Coconut source)
    "parseLBS_",  #526 (line in Coconut source)
    "parseLBS",  #527 (line in Coconut source)
    "readFile",  #528 (line in Coconut source)
    "sinkDoc",  #529 (line in Coconut source)
    "sinkTextDoc",  #530 (line in Coconut source)
    "renderLBS",  #531 (line in Coconut source)
    "writeFile",  #532 (line in Coconut source)
    "renderText",  #533 (line in Coconut source)
    "renderBytes",  #534 (line in Coconut source)
    "renderBuilder"]  #535 (line in Coconut source)
