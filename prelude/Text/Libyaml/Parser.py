#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x727ed84a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Text/Libyaml/Parser.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Text.Libyaml.Parser: the events that a YAML document's tokens stand for.

This is libyaml's parser, a state machine that gives an event at a time. A
state here is a function from the parser to the next event and the parser
after it, and what to go on with after a node is a stack of them, so that
documents can be nested as deeply as you like.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import Alias  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import AnchorName  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import BlockEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import BlockEntry  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import BlockMappingStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import BlockSequenceStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import DocumentEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import DocumentStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import FlowEntry  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import FlowMappingEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import FlowMappingStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import FlowSequenceEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import FlowSequenceStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import Key  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import Kind  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import Scalar  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import Scanner  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import StreamEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import TagDirective  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import TagName  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import Value  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import VersionDirective  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import drop_token  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import next_token  #13 (line in Coconut source)
from prelude.Text.Libyaml.Scanner import scanner  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import BlockMapping  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import BlockSequence  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import Event  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventAlias  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentEnd  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentStart  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingEnd  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingStart  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventScalar  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceEnd  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceStart  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamEnd  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamStart  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import FlowMapping  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import FlowSequence  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import MarkedEvent  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import NoTag  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import Plain  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlParseException  #40 (line in Coconut source)
from prelude.Text.Libyaml.Types import _tag  #40 (line in Coconut source)


if TYPE_CHECKING:  #64 (line in Coconut source)
    _State = _coconut.TypeAliasType("_State", '_coconut.typing.Callable[[_Parser], _Step]')  # type: _coconut.typing.TypeAlias  #64 (line in Coconut source)
else:  #64 (line in Coconut source)
    _State = _coconut_type_alias('_State', '_coconut.typing.Callable[[_Parser], _Step]', _coconut.globals())  #64 (line in Coconut source)

if TYPE_CHECKING:  # an event, where it starts and ends, and the parser after it  #65 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", '(_coconut.typing.Tuple[Event, int, int, _Parser])')  # type: _coconut.typing.TypeAlias  # an event, where it starts and ends, and the parser after it  #65 (line in Coconut source)
else:  # an event, where it starts and ends, and the parser after it  #65 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '(_coconut.typing.Tuple[Event, int, int, _Parser])', _coconut.globals())  # an event, where it starts and ends, and the parser after it  #65 (line in Coconut source)



class _Parser(_coconut.typing.NamedTuple("_Parser", [("scanner", 'Scanner'), ("state", '_coconut.typing.Optional[_State]'), ("after", '_coconut.typing.Optional[(_coconut.typing.Tuple[_State, T.Any])]'), ("starts", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]'), ("tags", 'frozendict[str, str]')])):  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    __slots__ = ()  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    _coconut_is_data = True  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    __match_args__ = ('scanner', 'state', 'after', 'starts', 'tags')  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    def __eq__(self, other):  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    def __hash__(self):  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    if not TYPE_CHECKING:  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        scanner: Scanner  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        state: _coconut.typing.Optional[_State]  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        after: _coconut.typing.Optional[(_coconut.typing.Tuple[_State, T.Any])]  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        starts: _coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        tags: frozendict[str, str]  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scanner, state, after, starts, tags,) = _coconut.data_field_getters(5)  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scanner', 'state', 'after', 'starts', 'tags'))  # what the document's tag handles stand for  # where the collections around here start, for errors  # what comes after the nodes that this one is in  # None at the end  #68 (line in Coconut source)


@_coconut_tco  #77 (line in Coconut source)
def _peek(p: _Parser) -> _Parser:  #77 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(scanner=next_token(p.scanner))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_peek)  #77 (line in Coconut source)


def _kind(p: _Parser) -> Kind:  #80 (line in Coconut source)
    return p.scanner.queue[0].kind  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_kind)  #80 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def _skip(p: _Parser) -> _Parser:  #83 (line in Coconut source)
    return _coconut_tail_call_of(p._replace)(scanner=drop_token(p.scanner))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_skip)  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _pop(p: _Parser) -> _Parser:  #86 (line in Coconut source)
    """Goes on with what comes after the node that ends here."""  #87 (line in Coconut source)
    _coconut_case_match_to_0 = p.after  #88 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #89 (line in Coconut source)
    if TYPE_CHECKING:  #89 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #89 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #89 (line in Coconut source)
        _coconut_case_match_check_0 = True  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
        return _coconut_tail_call_of(p._replace)(state=None)  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
        if TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #91 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #91 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #91 (line in Coconut source)
            state = _coconut_sentinel  #91 (line in Coconut source)
            rest = _coconut_sentinel  #91 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #91 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_case_match_to_0[0]  #91 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #91 (line in Coconut source)
            _coconut_case_match_check_0 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_0:  #91 (line in Coconut source)
            state = _coconut_match_set_name_state  #91 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #91 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #91 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (state, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #91 (line in Coconut source)
            return _coconut_tail_call_of(p._replace)(state=state, after=rest)  #92 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #88 (line in Coconut source)
            if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #88 (line in Coconut source)
                _coconut.match_already_handled()  #88 (line in Coconut source)
            else:  #88 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #88 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #88 (line in Coconut source)
            try: assert p.after is not None  #88 (line in Coconut source)
            finally: pass  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop)  #86 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _close(p: _Parser) -> _Parser:  #95 (line in Coconut source)
    """Goes on after the collection that ends here."""  #96 (line in Coconut source)
    return _coconut_tail_call_of(_pop)(p._replace(starts=None if p.starts is None else p.starts[1]))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #95 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _failure(p: _Parser, problem: str, context: str="") -> YamlParseException:  #100 (line in Coconut source)
    return _coconut_tail_call_of(YamlParseException)(problem, context, p.scanner.source.place(p.scanner.queue[0].start))  #101 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #100 (line in Coconut source)


@_coconut_tco  #104 (line in Coconut source)
def _open(p: _Parser) -> _Parser:  #104 (line in Coconut source)
    """Goes into the collection that starts with this token."""  #105 (line in Coconut source)
    return _coconut_tail_call_of(_peek)(_skip(p)._replace(starts=(p.scanner.queue[0].start, p.starts)))  #106 (line in Coconut source)


# Streams and documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #104 (line in Coconut source)


def _stream_start(p: _Parser) -> _Step:  #112 (line in Coconut source)
    here = _peek(p)  #113 (line in Coconut source)
    return EventStreamStart(), 0, 0, _skip(here)._replace(state=_first_document)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_start)  #112 (line in Coconut source)


_DEFAULT_TAGS: frozendict[str, str] = frozendict({"!": "!", "!!": "tag:yaml.org,2002:"})  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _first_document(p: _Parser) -> _Step:  #120 (line in Coconut source)
    """The first document doesn't need its ---."""  #121 (line in Coconut source)
    here = _peek(p)  #122 (line in Coconut source)
    if (isinstance)(_kind(here), (VersionDirective, TagDirective, DocumentStart, DocumentEnd, StreamEnd)):  #123 (line in Coconut source)
        return _coconut_tail_call_of(_document_start)(here)  #124 (line in Coconut source)
    at = here.scanner.queue[0].start  #125 (line in Coconut source)
    return EventDocumentStart(), at, at, here._replace(  #126 (line in Coconut source)
        state=_block_node, after=(_document_end, None), tags=_DEFAULT_TAGS)  #127 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_document)  #120 (line in Coconut source)


@_coconut_tco  #131 (line in Coconut source)
def _document_start(p: _Parser) -> _Step:  #131 (line in Coconut source)
    while True:  #131 (line in Coconut source)
        here = _peek(p)  #132 (line in Coconut source)
        token = here.scanner.queue[0]  #133 (line in Coconut source)
        _coconut_case_match_to_1 = token.kind  #134 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #135 (line in Coconut source)
        if TYPE_CHECKING:  #135 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #135 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DocumentEnd):  #135 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, DocumentEnd, 'DocumentEnd', 0)  # type: _coconut_matched_fields  #135 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #135 (line in Coconut source)
                _coconut_case_match_check_1 = True  #135 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #135 (line in Coconut source)
            try:  #136 (line in Coconut source)
                _coconut_tre_check_0 = _document_start is _coconut_recursive_func_0  #136 (line in Coconut source)
            except _coconut.NameError:  #136 (line in Coconut source)
                _coconut_tre_check_0 = False  #136 (line in Coconut source)
            if _coconut_tre_check_0:  #136 (line in Coconut source)
                (p,) = (_skip(here),)  #136 (line in Coconut source)
                continue  #136 (line in Coconut source)
            else:  #136 (line in Coconut source)
                return _coconut_tail_call_of(_document_start)(_skip(here))  #136 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #137 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, StreamEnd):  #137 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, StreamEnd, 'StreamEnd', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #137 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #137 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #137 (line in Coconut source)
                return EventStreamEnd(), token.start, token.end, _skip(here)._replace(state=None)  #138 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #139 (line in Coconut source)
            document = _directives(here, None, frozendict())  #140 (line in Coconut source)
            if _kind(document) != DocumentStart():  #141 (line in Coconut source)
                raise _failure(document, "did not find expected <document start>")  #142 (line in Coconut source)
            end = document.scanner.queue[0].end  #143 (line in Coconut source)
            return EventDocumentStart(), token.start, end, _skip(document)._replace(state=_document_content)  #144 (line in Coconut source)
        return None  #131 (line in Coconut source)

_coconut_recursive_func_0 = _document_start  #131 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_start)  #131 (line in Coconut source)


@_coconut_tco  #147 (line in Coconut source)
def _directives(p: _Parser, version: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])], tags: frozendict[str, str]) -> _Parser:  #147 (line in Coconut source)
    """The parser after a document's directives, which say what its tags mean."""  #148 (line in Coconut source)
    while True:  #147 (line in Coconut source)
        _coconut_case_match_to_2 = _kind(p)  #148 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #150 (line in Coconut source)
        if TYPE_CHECKING:  #150 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #150 (line in Coconut source)
            _coconut_match_set_name_major = _coconut_sentinel  #150 (line in Coconut source)
            _coconut_match_set_name_minor = _coconut_sentinel  #150 (line in Coconut source)
            major = _coconut_sentinel  #150 (line in Coconut source)
            minor = _coconut_sentinel  #150 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, VersionDirective):  #150 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, VersionDirective, 'VersionDirective', 2)  # type: _coconut_matched_fields  #150 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #150 (line in Coconut source)
                _coconut_match_set_name_major = _coconut_match_temp_2[0]  #150 (line in Coconut source)
                _coconut_match_set_name_minor = _coconut_match_temp_2[1]  #150 (line in Coconut source)
                _coconut_case_match_check_2 = True  #150 (line in Coconut source)
        if _coconut_case_match_check_2:  #150 (line in Coconut source)
            major = _coconut_match_set_name_major  #150 (line in Coconut source)
            minor = _coconut_match_set_name_minor  #150 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #150 (line in Coconut source)
            if version is not None:  #151 (line in Coconut source)
                raise _failure(p, "found duplicate %YAML directive")  #152 (line in Coconut source)
            if (major, minor) not in ((1, 1), (1, 2)):  #153 (line in Coconut source)
                raise _failure(p, "found incompatible YAML document")  #154 (line in Coconut source)
            try:  #155 (line in Coconut source)
                _coconut_tre_check_0 = _directives is _coconut_recursive_func_1  #155 (line in Coconut source)
            except _coconut.NameError:  #155 (line in Coconut source)
                _coconut_tre_check_0 = False  #155 (line in Coconut source)
            if _coconut_tre_check_0:  #155 (line in Coconut source)
                (p, version, tags,) = (_peek(_skip(p)), (major, minor), tags,)  #155 (line in Coconut source)
                continue  #155 (line in Coconut source)
            else:  #155 (line in Coconut source)
                return _coconut_tail_call_of(_directives)(_peek(_skip(p)), (major, minor), tags)  #155 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #156 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut_sentinel  #156 (line in Coconut source)
                handle = _coconut_sentinel  #156 (line in Coconut source)
                prefix = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, TagDirective):  #156 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, TagDirective, 'TagDirective', 2)  # type: _coconut_matched_fields  #156 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #156 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_3[0]  #156 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_3[1]  #156 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_case_match_check_2:  #156 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #156 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #156 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #156 (line in Coconut source)
                if handle in tags:  #157 (line in Coconut source)
                    raise _failure(p, "found duplicate %TAG directive")  #158 (line in Coconut source)
                try:  #159 (line in Coconut source)
                    _coconut_tre_check_0 = _directives is _coconut_recursive_func_1  #159 (line in Coconut source)
                except _coconut.NameError:  #159 (line in Coconut source)
                    _coconut_tre_check_0 = False  #159 (line in Coconut source)
                if _coconut_tre_check_0:  #159 (line in Coconut source)
                    (p, version, tags,) = (_peek(_skip(p)), version, tags | {handle: prefix},)  #159 (line in Coconut source)
                    continue  #159 (line in Coconut source)
                else:  #159 (line in Coconut source)
                    return _coconut_tail_call_of(_directives)(_peek(_skip(p)), version, tags | {handle: prefix})  #159 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #160 (line in Coconut source)
            return _coconut_tail_call_of(p._replace)(tags=_DEFAULT_TAGS | tags)  #161 (line in Coconut source)
        return None  #147 (line in Coconut source)

_coconut_recursive_func_1 = _directives  #147 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directives)  #147 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _document_content(p: _Parser) -> _Step:  #164 (line in Coconut source)
    here = _peek(p)  #165 (line in Coconut source)
    if (isinstance)(_kind(here), (VersionDirective, TagDirective, DocumentStart, DocumentEnd, StreamEnd)):  #166 (line in Coconut source)
        return _coconut_tail_call_of(_empty)(here, _document_end, here.scanner.queue[0].start)  #167 (line in Coconut source)
    return _coconut_tail_call_of(_node)(here, _document_end)  #168 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_content)  #164 (line in Coconut source)


def _document_end(p: _Parser) -> _Step:  #171 (line in Coconut source)
    here = _peek(p)  #172 (line in Coconut source)
    token = here.scanner.queue[0]  #173 (line in Coconut source)
    if token.kind == DocumentEnd():  #174 (line in Coconut source)
        return EventDocumentEnd(), token.start, token.end, _skip(here)._replace(state=_document_start)  #175 (line in Coconut source)
    return EventDocumentEnd(), token.start, token.start, here._replace(state=_document_start)  #176 (line in Coconut source)


# Nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_end)  #171 (line in Coconut source)


def _empty(p: _Parser, after: _State, at: int) -> _Step:  #182 (line in Coconut source)
    """A node that isn't there."""  #183 (line in Coconut source)
    return (EventScalar("", NoTag(), Plain(), nothing), at, at, p._replace(state=after))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty)  #182 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _block_node(p: _Parser) -> _Step:  #187 (line in Coconut source)
    return _coconut_tail_call_of(_parse_node)(_peek(p), "block", False)  #187 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_node)  #187 (line in Coconut source)


@_coconut_tco  #190 (line in Coconut source)
def _node(p: _Parser, after: _State, context: str="block", indentless: bool=False) -> _Step:  #190 (line in Coconut source)
    """
    The node that starts here, before after. In a mapping, the sequence that
    is a value can be indentless, with its dashes right under the key.
    """  #194 (line in Coconut source)
    return _coconut_tail_call_of(_parse_node)(p._replace(after=(after, p.after)), context, indentless)  #195 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #190 (line in Coconut source)


@_coconut_tco  #198 (line in Coconut source)
def _parse_node(p: _Parser, context: str, indentless: bool) -> _Step:  #198 (line in Coconut source)
    first = p.scanner.queue[0]  #199 (line in Coconut source)
    _coconut_case_match_to_3 = first.kind  #200 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #201 (line in Coconut source)
    if TYPE_CHECKING:  #201 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #201 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #201 (line in Coconut source)
        name = _coconut_sentinel  #201 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Alias):  #201 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_3, Alias, 'Alias', 1)  # type: _coconut_matched_fields  #201 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #201 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_4[0]  #201 (line in Coconut source)
            _coconut_case_match_check_3 = True  #201 (line in Coconut source)
    if _coconut_case_match_check_3:  #201 (line in Coconut source)
        name = _coconut_match_set_name_name  #201 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #201 (line in Coconut source)
        return EventAlias(name), first.start, first.end, _pop(_skip(p))  #202 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #203 (line in Coconut source)
        if TYPE_CHECKING:  #203 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #203 (line in Coconut source)
        _coconut_case_match_check_3 = True  #203 (line in Coconut source)
        if _coconut_case_match_check_3:  #203 (line in Coconut source)
            _coconut_case_match_check_3 = False  #203 (line in Coconut source)
            if not _coconut_case_match_check_3:  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, AnchorName):  #203 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, AnchorName, 'AnchorName', 1)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #203 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #203 (line in Coconut source)

            if not _coconut_case_match_check_3:  #203 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, TagName):  #203 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, TagName, 'TagName', 2)  # type: _coconut_matched_fields  #203 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #203 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #203 (line in Coconut source)


        if _coconut_case_match_check_3 is True:  #203 (line in Coconut source)
            return _coconut_tail_call_of(_content)(*_properties(p, None, None, first.end), first.start, context, indentless)  #204 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #205 (line in Coconut source)
        return _coconut_tail_call_of(_content)(p, None, None, first.start, first.start, context, indentless)  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_node)  #198 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def _properties(p: _Parser, anchor: _coconut.typing.Optional[str], tag: _coconut.typing.Optional[str], end: int) -> (_coconut.typing.Tuple[_Parser, _coconut.typing.Optional[str], _coconut.typing.Optional[str], int]):  #209 (line in Coconut source)
    """The anchor and the tag of a node, in either order."""  #210 (line in Coconut source)
    while True:  #209 (line in Coconut source)
        token = p.scanner.queue[0]  #211 (line in Coconut source)
        _coconut_case_match_to_4 = token.kind  #212 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #213 (line in Coconut source)
        if TYPE_CHECKING:  #213 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #213 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_sentinel  #213 (line in Coconut source)
            name = _coconut_sentinel  #213 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, AnchorName):  #213 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, AnchorName, 'AnchorName', 1)  # type: _coconut_matched_fields  #213 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #213 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_7[0]  #213 (line in Coconut source)
                _coconut_case_match_check_4 = True  #213 (line in Coconut source)
        if _coconut_case_match_check_4:  #213 (line in Coconut source)
            name = _coconut_match_set_name_name  #213 (line in Coconut source)
        if _coconut_case_match_check_4 and not (anchor is None):  #213 (line in Coconut source)
            _coconut_case_match_check_4 = False  #213 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #213 (line in Coconut source)
            if TYPE_CHECKING:  #213 (line in Coconut source)
                assert anchor is None  #213 (line in Coconut source)
            try:  #214 (line in Coconut source)
                _coconut_tre_check_0 = _properties is _coconut_recursive_func_2  #214 (line in Coconut source)
            except _coconut.NameError:  #214 (line in Coconut source)
                _coconut_tre_check_0 = False  #214 (line in Coconut source)
            if _coconut_tre_check_0:  #214 (line in Coconut source)
                (p, anchor, tag, end,) = (_peek(_skip(p)), name, tag, token.end,)  #214 (line in Coconut source)
                continue  #214 (line in Coconut source)
            else:  #214 (line in Coconut source)
                return _coconut_tail_call_of(_properties)(_peek(_skip(p)), name, tag, token.end)  #214 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #215 (line in Coconut source)
            if TYPE_CHECKING:  #215 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #215 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut_sentinel  #215 (line in Coconut source)
                _coconut_match_set_name_suffix = _coconut_sentinel  #215 (line in Coconut source)
                handle = _coconut_sentinel  #215 (line in Coconut source)
                suffix = _coconut_sentinel  #215 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, TagName):  #215 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_4, TagName, 'TagName', 2)  # type: _coconut_matched_fields  #215 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #215 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_8[0]  #215 (line in Coconut source)
                    _coconut_match_set_name_suffix = _coconut_match_temp_8[1]  #215 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #215 (line in Coconut source)
            if _coconut_case_match_check_4:  #215 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #215 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #215 (line in Coconut source)
            if _coconut_case_match_check_4 and not (tag is None):  #215 (line in Coconut source)
                _coconut_case_match_check_4 = False  #215 (line in Coconut source)
            if _coconut_case_match_check_4 is True:  #215 (line in Coconut source)
                if TYPE_CHECKING:  #215 (line in Coconut source)
                    assert tag is None  #215 (line in Coconut source)
                if handle and handle not in p.tags:  #216 (line in Coconut source)
                    raise _failure(p, "found undefined tag handle", "while parsing a node")  #217 (line in Coconut source)
                try:  #218 (line in Coconut source)
                    _coconut_tre_check_0 = _properties is _coconut_recursive_func_2  #218 (line in Coconut source)
                except _coconut.NameError:  #218 (line in Coconut source)
                    _coconut_tre_check_0 = False  #218 (line in Coconut source)
                if _coconut_tre_check_0:  #218 (line in Coconut source)
                    (p, anchor, tag, end,) = (_peek(_skip(p)), anchor, p.tags.get(handle, "") + suffix, token.end,)  #218 (line in Coconut source)
                    continue  #218 (line in Coconut source)
                else:  #218 (line in Coconut source)
                    return _coconut_tail_call_of(_properties)(_peek(_skip(p)), anchor, p.tags.get(handle, "") + suffix, token.end)  #218 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #219 (line in Coconut source)
            return p, anchor, tag, end  #220 (line in Coconut source)
        return None  #209 (line in Coconut source)

_coconut_recursive_func_2 = _properties  #209 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_properties)  #209 (line in Coconut source)


def _content(  #223 (line in Coconut source)
    p: _Parser, name: _coconut.typing.Optional[str], tag: _coconut.typing.Optional[str], end: int, start: int, context: str, indentless: bool  #224 (line in Coconut source)
    ) -> _Step:  #225 (line in Coconut source)
    token = p.scanner.queue[0]  #226 (line in Coconut source)
    kind = token.kind  #227 (line in Coconut source)
    anchor = nothing if name is None else Just(name)  #228 (line in Coconut source)
    _coconut_case_match_to_5 = kind  #229 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #230 (line in Coconut source)
    if TYPE_CHECKING:  #230 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #230 (line in Coconut source)
        _coconut_match_set_name_text = _coconut_sentinel  #230 (line in Coconut source)
        _coconut_match_set_name_style = _coconut_sentinel  #230 (line in Coconut source)
        text = _coconut_sentinel  #230 (line in Coconut source)
        style = _coconut_sentinel  #230 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Scalar):  #230 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_5, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #230 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #230 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_9[0]  #230 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_match_temp_9[1]  #230 (line in Coconut source)
            _coconut_case_match_check_5 = True  #230 (line in Coconut source)
    if _coconut_case_match_check_5:  #230 (line in Coconut source)
        text = _coconut_match_set_name_text  #230 (line in Coconut source)
        style = _coconut_match_set_name_style  #230 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #230 (line in Coconut source)
        return EventScalar(text, _tag(tag or ""), style, anchor), start, token.end, _pop(_skip(p))  #231 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING:  #232 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #232 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, FlowSequenceStart):  #232 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_5, FlowSequenceStart, 'FlowSequenceStart', 0)  # type: _coconut_matched_fields  #232 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #232 (line in Coconut source)
                _coconut_case_match_check_5 = True  #232 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #232 (line in Coconut source)
            return EventSequenceStart(_tag(tag or ""), FlowSequence(), anchor), start, token.end, p._replace(  #233 (line in Coconut source)
                state=_flow_sequence_start)  #234 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #236 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, FlowMappingStart):  #236 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_5, FlowMappingStart, 'FlowMappingStart', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #236 (line in Coconut source)
                _coconut_case_match_check_5 = True  #236 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #236 (line in Coconut source)
            return EventMappingStart(_tag(tag or ""), FlowMapping(), anchor), start, token.end, p._replace(  #237 (line in Coconut source)
                state=_flow_mapping_start)  #238 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #240 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, BlockSequenceStart):  #240 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_5, BlockSequenceStart, 'BlockSequenceStart', 0)  # type: _coconut_matched_fields  #240 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #240 (line in Coconut source)
                _coconut_case_match_check_5 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_5 and not (context == "block"):  #240 (line in Coconut source)
            _coconut_case_match_check_5 = False  #240 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                assert context == "block"  #240 (line in Coconut source)
            return EventSequenceStart(_tag(tag or ""), BlockSequence(), anchor), start, token.end, p._replace(  #241 (line in Coconut source)
                state=_block_sequence_start)  #242 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #244 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, BlockMappingStart):  #244 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_5, BlockMappingStart, 'BlockMappingStart', 0)  # type: _coconut_matched_fields  #244 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #244 (line in Coconut source)
                _coconut_case_match_check_5 = True  #244 (line in Coconut source)
        if _coconut_case_match_check_5 and not (context == "block"):  #244 (line in Coconut source)
            _coconut_case_match_check_5 = False  #244 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #244 (line in Coconut source)
            if TYPE_CHECKING:  #244 (line in Coconut source)
                assert context == "block"  #244 (line in Coconut source)
            return EventMappingStart(_tag(tag or ""), BlockMapping(), anchor), start, token.end, p._replace(  #245 (line in Coconut source)
                state=_block_mapping_start)  #246 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING:  #248 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #248 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, BlockEntry):  #248 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_5, BlockEntry, 'BlockEntry', 0)  # type: _coconut_matched_fields  #248 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #248 (line in Coconut source)
                _coconut_case_match_check_5 = True  #248 (line in Coconut source)
        if _coconut_case_match_check_5 and not (indentless):  #248 (line in Coconut source)
            _coconut_case_match_check_5 = False  #248 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                assert indentless  #248 (line in Coconut source)
            return EventSequenceStart(_tag(tag or ""), BlockSequence(), anchor), start, token.end, p._replace(  #249 (line in Coconut source)
                state=_indentless_entry)  #250 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #252 (line in Coconut source)
        if TYPE_CHECKING:  #252 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #252 (line in Coconut source)
        _coconut_case_match_check_5 = True  #252 (line in Coconut source)
        if _coconut_case_match_check_5 and not (name is not None or tag is not None):  #252 (line in Coconut source)
            _coconut_case_match_check_5 = False  #252 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                assert name is not None or tag is not None  #252 (line in Coconut source)
            return EventScalar("", _tag(tag or ""), Plain(), anchor), start, end, _pop(p)  #253 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #254 (line in Coconut source)
        raise _failure(p, "did not find expected node content", f"while parsing a {context} node")  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #223 (line in Coconut source)


@_coconut_tco  #258 (line in Coconut source)
def _item(  #258 (line in Coconut source)
    p: _Parser, after: _State, ends: T.Any, context: str="block", indentless: bool=False  #259 (line in Coconut source)
    ) -> _Step:  #260 (line in Coconut source)
    """The node after this token, or an empty one if one of these is there instead."""  #261 (line in Coconut source)
    inside = _peek(_skip(p))  #262 (line in Coconut source)
    if (isinstance)(_kind(inside), ends):  #263 (line in Coconut source)
        return _coconut_tail_call_of(_empty)(inside, after, p.scanner.queue[0].end if context == "block" else inside.scanner.queue[0].start)  #264 (line in Coconut source)
    return _coconut_tail_call_of(_node)(inside, after, context, indentless)  #265 (line in Coconut source)


# Blocks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item)  #258 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _block_sequence_start(p: _Parser) -> _Step:  #271 (line in Coconut source)
    return _coconut_tail_call_of(_block_entry)(_open(p))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_sequence_start)  #271 (line in Coconut source)


@_coconut_tco  #274 (line in Coconut source)
def _block_entry(p: _Parser) -> _Step:  #274 (line in Coconut source)
    here = _peek(p)  #275 (line in Coconut source)
    token = here.scanner.queue[0]  #276 (line in Coconut source)
    _coconut_case_match_to_6 = token.kind  #277 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #278 (line in Coconut source)
    if TYPE_CHECKING:  #278 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #278 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, BlockEntry):  #278 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_6, BlockEntry, 'BlockEntry', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #278 (line in Coconut source)
            _coconut_case_match_check_6 = True  #278 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #278 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _block_entry, (BlockEntry, BlockEnd))  #279 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #280 (line in Coconut source)
        if TYPE_CHECKING:  #280 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #280 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, BlockEnd):  #280 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_6, BlockEnd, 'BlockEnd', 0)  # type: _coconut_matched_fields  #280 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #280 (line in Coconut source)
                _coconut_case_match_check_6 = True  #280 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #280 (line in Coconut source)
            return EventSequenceEnd(), token.start, token.end, _close(_skip(here))  #281 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #282 (line in Coconut source)
        raise _failure(here, "did not find expected '-' indicator", "while parsing a block collection")  #283 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_entry)  #274 (line in Coconut source)


@_coconut_tco  #286 (line in Coconut source)
def _indentless_entry(p: _Parser) -> _Step:  #286 (line in Coconut source)
    here = _peek(p)  #287 (line in Coconut source)
    token = here.scanner.queue[0]  #288 (line in Coconut source)
    if token.kind == BlockEntry():  #289 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _indentless_entry, (BlockEntry, Key, Value, BlockEnd))  #290 (line in Coconut source)
    return EventSequenceEnd(), token.start, token.start, _pop(here)  #291 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indentless_entry)  #286 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _block_mapping_start(p: _Parser) -> _Step:  #294 (line in Coconut source)
    return _coconut_tail_call_of(_block_key)(_open(p))  #294 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_mapping_start)  #294 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _block_key(p: _Parser) -> _Step:  #297 (line in Coconut source)
    here = _peek(p)  #298 (line in Coconut source)
    token = here.scanner.queue[0]  #299 (line in Coconut source)
    _coconut_case_match_to_7 = token.kind  #300 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #301 (line in Coconut source)
    if TYPE_CHECKING:  #301 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #301 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Key):  #301 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_7, Key, 'Key', 0)  # type: _coconut_matched_fields  #301 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #301 (line in Coconut source)
            _coconut_case_match_check_7 = True  #301 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #301 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _block_value, (Key, Value, BlockEnd), indentless=True)  #302 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #303 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, BlockEnd):  #303 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_7, BlockEnd, 'BlockEnd', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #303 (line in Coconut source)
                _coconut_case_match_check_7 = True  #303 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #303 (line in Coconut source)
            return EventMappingEnd(), token.start, token.end, _close(_skip(here))  #304 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #305 (line in Coconut source)
        raise _failure(here, "did not find expected key", "while parsing a block mapping")  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_key)  #297 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _block_value(p: _Parser) -> _Step:  #309 (line in Coconut source)
    here = _peek(p)  #310 (line in Coconut source)
    if _kind(here) == Value():  #311 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _block_key, (Key, Value, BlockEnd), indentless=True)  #312 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(here, _block_key, here.scanner.queue[0].start)  #313 (line in Coconut source)


# Flow collections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_value)  #309 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _flow_sequence_start(p: _Parser) -> _Step:  #319 (line in Coconut source)
    return _coconut_tail_call_of(_flow_item)(_open(p))  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_sequence_start)  #319 (line in Coconut source)


@_coconut_tco  #322 (line in Coconut source)
def _flow_entry(p: _Parser) -> _Step:  #322 (line in Coconut source)
    here = _peek(p)  #323 (line in Coconut source)
    _coconut_case_match_to_8 = _kind(here)  #324 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #325 (line in Coconut source)
    if TYPE_CHECKING:  #325 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #325 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, FlowEntry):  #325 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_8, FlowEntry, 'FlowEntry', 0)  # type: _coconut_matched_fields  #325 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #325 (line in Coconut source)
            _coconut_case_match_check_8 = True  #325 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #325 (line in Coconut source)
        return _coconut_tail_call_of(_flow_item)(_peek(_skip(here)))  #326 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #327 (line in Coconut source)
        if TYPE_CHECKING:  #327 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #327 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, FlowSequenceEnd):  #327 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_8, FlowSequenceEnd, 'FlowSequenceEnd', 0)  # type: _coconut_matched_fields  #327 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #327 (line in Coconut source)
                _coconut_case_match_check_8 = True  #327 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #327 (line in Coconut source)
            return _coconut_tail_call_of(_flow_item)(here)  #328 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #329 (line in Coconut source)
        raise _failure(here, "did not find expected ',' or ']'", "while parsing a flow sequence")  #330 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_entry)  #322 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def _flow_item(p: _Parser) -> _Step:  #333 (line in Coconut source)
    token = p.scanner.queue[0]  #334 (line in Coconut source)
    _coconut_case_match_to_9 = token.kind  #335 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #336 (line in Coconut source)
    if TYPE_CHECKING:  #336 (line in Coconut source)
        _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #336 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_9, FlowSequenceEnd):  #336 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_9, FlowSequenceEnd, 'FlowSequenceEnd', 0)  # type: _coconut_matched_fields  #336 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #336 (line in Coconut source)
            _coconut_case_match_check_9 = True  #336 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #336 (line in Coconut source)
        return EventSequenceEnd(), token.start, token.end, _close(_skip(p))  #337 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #338 (line in Coconut source)
        if TYPE_CHECKING:  #338 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #338 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Key):  #338 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_9, Key, 'Key', 0)  # type: _coconut_matched_fields  #338 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #338 (line in Coconut source)
                _coconut_case_match_check_9 = True  #338 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #338 (line in Coconut source)
            return EventMappingStart(NoTag(), FlowMapping(), nothing), token.start, token.end, _skip(p)._replace(  #340 (line in Coconut source)
                state=_pair_key)  #341 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #343 (line in Coconut source)
        return _coconut_tail_call_of(_node)(p, _flow_entry, "flow")  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_item)  #333 (line in Coconut source)


@_coconut_tco  #347 (line in Coconut source)
def _pair_key(p: _Parser) -> _Step:  #347 (line in Coconut source)
    here = _peek(p)  #348 (line in Coconut source)
    if (isinstance)(_kind(here), (Value, FlowEntry, FlowSequenceEnd)):  #349 (line in Coconut source)
        return _coconut_tail_call_of(_empty)(here, _pair_value, here.scanner.queue[0].start)  #350 (line in Coconut source)
    return _coconut_tail_call_of(_node)(here, _pair_value, "flow")  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair_key)  #347 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _pair_value(p: _Parser) -> _Step:  #354 (line in Coconut source)
    here = _peek(p)  #355 (line in Coconut source)
    if _kind(here) == Value():  #356 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _pair_end, (FlowEntry, FlowSequenceEnd), "flow")  #357 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(here, _pair_end, here.scanner.queue[0].start)  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair_value)  #354 (line in Coconut source)


def _pair_end(p: _Parser) -> _Step:  #361 (line in Coconut source)
    here = _peek(p)  #362 (line in Coconut source)
    at = here.scanner.queue[0].start  #363 (line in Coconut source)
    return EventMappingEnd(), at, at, here._replace(state=_flow_entry)  #364 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair_end)  #361 (line in Coconut source)


@_coconut_tco  #367 (line in Coconut source)
def _flow_mapping_start(p: _Parser) -> _Step:  #367 (line in Coconut source)
    return _coconut_tail_call_of(_flow_key)(_open(p))  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_mapping_start)  #367 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def _flow_next_key(p: _Parser) -> _Step:  #370 (line in Coconut source)
    here = _peek(p)  #371 (line in Coconut source)
    _coconut_case_match_to_10 = _kind(here)  #372 (line in Coconut source)
    _coconut_case_match_check_10 = False  # type: _coconut.bool  #373 (line in Coconut source)
    if TYPE_CHECKING:  #373 (line in Coconut source)
        _coconut_case_match_to_10_orig = _coconut_case_match_to_10  #373 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_10, FlowEntry):  #373 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_10, FlowEntry, 'FlowEntry', 0)  # type: _coconut_matched_fields  #373 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #373 (line in Coconut source)
            _coconut_case_match_check_10 = True  #373 (line in Coconut source)
    if _coconut_case_match_check_10 is True:  #373 (line in Coconut source)
        return _coconut_tail_call_of(_flow_key)(_peek(_skip(here)))  #374 (line in Coconut source)
    if _coconut_case_match_check_10 is False:  #375 (line in Coconut source)
        if TYPE_CHECKING:  #375 (line in Coconut source)
            _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #375 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_10, FlowMappingEnd):  #375 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_10, FlowMappingEnd, 'FlowMappingEnd', 0)  # type: _coconut_matched_fields  #375 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #375 (line in Coconut source)
                _coconut_case_match_check_10 = True  #375 (line in Coconut source)
        if _coconut_case_match_check_10 is True:  #375 (line in Coconut source)
            return _coconut_tail_call_of(_flow_key)(here)  #376 (line in Coconut source)
    if _coconut_case_match_check_10 is False:  #377 (line in Coconut source)
        raise _failure(here, "did not find expected ',' or '}'", "while parsing a flow mapping")  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_next_key)  #370 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def _flow_key(p: _Parser) -> _Step:  #381 (line in Coconut source)
    token = p.scanner.queue[0]  #382 (line in Coconut source)
    _coconut_case_match_to_11 = token.kind  #383 (line in Coconut source)
    _coconut_case_match_check_11 = False  # type: _coconut.bool  #384 (line in Coconut source)
    if TYPE_CHECKING:  #384 (line in Coconut source)
        _coconut_case_match_to_11_orig = _coconut_case_match_to_11  #384 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_11, FlowMappingEnd):  #384 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_11, FlowMappingEnd, 'FlowMappingEnd', 0)  # type: _coconut_matched_fields  #384 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #384 (line in Coconut source)
            _coconut_case_match_check_11 = True  #384 (line in Coconut source)
    if _coconut_case_match_check_11 is True:  #384 (line in Coconut source)
        return EventMappingEnd(), token.start, token.end, _close(_skip(p))  #385 (line in Coconut source)
    if _coconut_case_match_check_11 is False:  #386 (line in Coconut source)
        if TYPE_CHECKING:  #386 (line in Coconut source)
            _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #386 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_11, Key):  #386 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_11, Key, 'Key', 0)  # type: _coconut_matched_fields  #386 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #386 (line in Coconut source)
                _coconut_case_match_check_11 = True  #386 (line in Coconut source)
        if _coconut_case_match_check_11 is True:  #386 (line in Coconut source)
            return _coconut_tail_call_of(_item)(p, _flow_value, (Value, FlowEntry, FlowMappingEnd), "flow")  #387 (line in Coconut source)
    if _coconut_case_match_check_11 is False:  #388 (line in Coconut source)
        return _coconut_tail_call_of(_node)(p, _flow_no_value, "flow")  #389 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_key)  #381 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _flow_no_value(p: _Parser) -> _Step:  #392 (line in Coconut source)
    """{x} is {x: }."""  #393 (line in Coconut source)
    here = _peek(p)  #394 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(here, _flow_next_key, here.scanner.queue[0].start)  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_no_value)  #392 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def _flow_value(p: _Parser) -> _Step:  #398 (line in Coconut source)
    here = _peek(p)  #399 (line in Coconut source)
    if _kind(here) == Value():  #400 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _flow_next_key, (FlowEntry, FlowMappingEnd), "flow")  #401 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(here, _flow_next_key, here.scanner.queue[0].start)  #402 (line in Coconut source)


# Running it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_value)  #398 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def parse(text: str) -> _coconut.typing.Iterable[Event]:  #408 (line in Coconut source)
    """A document's events, from the start of the stream to its end, each parsed when it's asked for."""  #409 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_next_event, _start(text))  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #408 (line in Coconut source)


@_coconut_tco  #413 (line in Coconut source)
def parse_marked(text: str) -> _coconut.typing.Iterable[MarkedEvent]:  #413 (line in Coconut source)
    """The events with where they start and end."""  #414 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_next_marked, _start(text))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse_marked)  #413 (line in Coconut source)


def _start(text: str) -> _Parser:  #418 (line in Coconut source)
    return _Parser(scanner(text), _stream_start, None, None, _DEFAULT_TAGS)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #418 (line in Coconut source)


def _next_event(p: _Parser) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Event, _Parser])]:  #421 (line in Coconut source)
    if p.state is None:  #422 (line in Coconut source)
        return None  #423 (line in Coconut source)
    event, _, _, rest = p.state(p)  #424 (line in Coconut source)
    return event, rest  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_event)  #421 (line in Coconut source)


def _next_marked(p: _Parser) -> _coconut.typing.Optional[(_coconut.typing.Tuple[MarkedEvent, _Parser])]:  #428 (line in Coconut source)
    if p.state is None:  #429 (line in Coconut source)
        return None  #430 (line in Coconut source)
    event, start, end, rest = p.state(p)  #431 (line in Coconut source)
    mark = p.scanner.source.place if start == end else p.scanner.source.mark  #432 (line in Coconut source)
    return MarkedEvent(event, mark(start), mark(end)), rest  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_marked)  #428 (line in Coconut source)


__all__ = ["parse", "parse_marked"]  #436 (line in Coconut source)
