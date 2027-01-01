#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20f335b1

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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



class _Parser(_coconut.NamedTuple("_Parser", [("scanner", 'Scanner'), ("state", '_coconut.typing.Optional[_State]'), ("after", '_coconut.typing.Optional[(_coconut.typing.Tuple[_State, T.Any])]'), ("starts", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]'), ("tags", 'frozendict[str, str]')])):  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    __slots__ = ()  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    _coconut_is_data = True  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    __match_args__ = ('scanner', 'state', 'after', 'starts', 'tags')  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    def __eq__(self, other):  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    def __hash__(self):  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    if not TYPE_CHECKING:  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        scanner: Scanner  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        state: _coconut.typing.Optional[_State]  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        after: _coconut.typing.Optional[(_coconut.typing.Tuple[_State, T.Any])]  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        starts: _coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        tags: frozendict[str, str]  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (scanner, state, after, starts, tags,) = _coconut.data_field_getters(5)  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('scanner', 'state', 'after', 'starts', 'tags'))  # None at the end  # what comes after the nodes that this one is in  # where the collections around here start, for errors  # what the document's tag handles stand for  #68 (line in Coconut source)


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
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #91 (line in Coconut source)
            _coconut_match_set_name_state = _coconut.unmatched  #91 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #91 (line in Coconut source)
            state = _coconut.unmatched  #91 (line in Coconut source)
            rest = _coconut.unmatched  #91 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #91 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_case_match_to_0[0]  #91 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #91 (line in Coconut source)
            _coconut_case_match_check_0 = True  #91 (line in Coconut source)
        if _coconut_case_match_check_0:  #91 (line in Coconut source)
            state = _coconut_match_set_name_state  #91 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #91 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #91 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (state, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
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
            assert p.after is not None  #88 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pop)  #86 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def _close(p: _Parser) -> _Parser:  #95 (line in Coconut source)
    """Goes on after the collection that ends here."""  #96 (line in Coconut source)
    return _coconut_tail_call_of(_pop)(p._replace(starts=None if p.starts is None else p.starts[1]))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #95 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _failure(p: _Parser, problem: str, context: str="") -> YamlParseException:  #100 (line in Coconut source)
    return _coconut_tail_call_of(YamlParseException)(  #101 (line in Coconut source)
        problem, context, p.scanner.source.place(p.scanner.queue[0].start))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure)  #100 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def _open(p: _Parser) -> _Parser:  #106 (line in Coconut source)
    """Goes into the collection that starts with this token."""  #107 (line in Coconut source)
    return _coconut_tail_call_of(_peek)(_skip(p)._replace(starts=(p.scanner.queue[0].start, p.starts)))  #108 (line in Coconut source)


# Streams and documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #106 (line in Coconut source)


def _stream_start(p: _Parser) -> _Step:  #114 (line in Coconut source)
    here = _peek(p)  #115 (line in Coconut source)
    return EventStreamStart(), 0, 0, _skip(here)._replace(state=_first_document)  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_start)  #114 (line in Coconut source)


_DEFAULT_TAGS: frozendict[str, str] = frozendict({"!": "!", "!!": "tag:yaml.org,2002:"})  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def _first_document(p: _Parser) -> _Step:  #122 (line in Coconut source)
    """The first document doesn't need its ---."""  #123 (line in Coconut source)
    here = _peek(p)  #124 (line in Coconut source)
    if (isinstance)(_kind(here), (  #125 (line in Coconut source)
        VersionDirective, TagDirective, DocumentStart, DocumentEnd, StreamEnd)):  #126 (line in Coconut source)
        return _coconut_tail_call_of(_document_start)(here)  #128 (line in Coconut source)
    at = here.scanner.queue[0].start  #129 (line in Coconut source)
    return EventDocumentStart(), at, at, here._replace(  #130 (line in Coconut source)
        state=_block_node, after=(_document_end, None), tags=_DEFAULT_TAGS)  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_document)  #122 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def _document_start(p: _Parser) -> _Step:  #135 (line in Coconut source)
    while True:  #135 (line in Coconut source)
        here = _peek(p)  #136 (line in Coconut source)
        token = here.scanner.queue[0]  #137 (line in Coconut source)
        _coconut_case_match_to_1 = token.kind  #138 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #139 (line in Coconut source)
        if TYPE_CHECKING:  #139 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #139 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, DocumentEnd if TYPE_CHECKING or _coconut_type(DocumentEnd) is _coconut_type else _coconut_checkable(DocumentEnd)):  #139 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, DocumentEnd, 'DocumentEnd', 0)  # type: _coconut_matched_fields  #139 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #139 (line in Coconut source)
                _coconut_case_match_check_1 = True  #139 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #139 (line in Coconut source)
            try:  #140 (line in Coconut source)
                _coconut_tre_check_0 = _document_start is _coconut_recursive_func_0  #140 (line in Coconut source)
            except _coconut.NameError:  #140 (line in Coconut source)
                _coconut_tre_check_0 = False  #140 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #140 (line in Coconut source)
                (p,) = (_skip(here),)  #140 (line in Coconut source)
                continue  #140 (line in Coconut source)
            else:  #140 (line in Coconut source)
                return _coconut_tail_call_of(_document_start)(_skip(here))  #140 (line in Coconut source)

        if _coconut_case_match_check_1 is False:  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #141 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, StreamEnd if TYPE_CHECKING or _coconut_type(StreamEnd) is _coconut_type else _coconut_checkable(StreamEnd)):  #141 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, StreamEnd, 'StreamEnd', 0)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #141 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #141 (line in Coconut source)
                return (  #142 (line in Coconut source)
                    EventStreamEnd(),  #143 (line in Coconut source)
                    token.start,  #144 (line in Coconut source)
                    token.end,  #145 (line in Coconut source)
                    _skip(here)._replace(state=None))  #146 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #148 (line in Coconut source)
            document = _directives(here, None, frozendict())  #149 (line in Coconut source)
            if _kind(document) != DocumentStart():  #150 (line in Coconut source)
                raise _failure(document, "did not find expected <document start>")  #151 (line in Coconut source)
            end = document.scanner.queue[0].end  #152 (line in Coconut source)
            return (  #153 (line in Coconut source)
                EventDocumentStart(),  #154 (line in Coconut source)
                token.start,  #155 (line in Coconut source)
                end,  #156 (line in Coconut source)
                _skip(document)._replace(state=_document_content))  #157 (line in Coconut source)
        return None  #135 (line in Coconut source)

_coconut_recursive_func_0 = _document_start  #135 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_start)  #135 (line in Coconut source)


@_coconut_tco  #161 (line in Coconut source)
def _directives(p: _Parser, version: _coconut.typing.Optional[(_coconut.typing.Tuple[int, int])], tags: frozendict[str, str]) -> _Parser:  #161 (line in Coconut source)
    """The parser after a document's directives, which say what its tags mean."""  #162 (line in Coconut source)
    while True:  #161 (line in Coconut source)
        _coconut_case_match_to_2 = _kind(p)  #162 (line in Coconut source)
        _coconut_case_match_check_2 = False  # type: _coconut.bool  #164 (line in Coconut source)
        if TYPE_CHECKING:  #164 (line in Coconut source)
            _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #164 (line in Coconut source)
            _coconut_match_set_name_major = _coconut.unmatched  #164 (line in Coconut source)
            _coconut_match_set_name_minor = _coconut.unmatched  #164 (line in Coconut source)
            major = _coconut.unmatched  #164 (line in Coconut source)
            minor = _coconut.unmatched  #164 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, VersionDirective if TYPE_CHECKING or _coconut_type(VersionDirective) is _coconut_type else _coconut_checkable(VersionDirective)):  #164 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_2, VersionDirective, 'VersionDirective', 2)  # type: _coconut_matched_fields  #164 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #164 (line in Coconut source)
                _coconut_match_set_name_major = _coconut_match_temp_2[0]  #164 (line in Coconut source)
                _coconut_match_set_name_minor = _coconut_match_temp_2[1]  #164 (line in Coconut source)
                _coconut_case_match_check_2 = True  #164 (line in Coconut source)
        if _coconut_case_match_check_2:  #164 (line in Coconut source)
            major = _coconut_match_set_name_major  #164 (line in Coconut source)
            minor = _coconut_match_set_name_minor  #164 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #164 (line in Coconut source)
            if version is not None:  #165 (line in Coconut source)
                raise _failure(p, "found duplicate %YAML directive")  #166 (line in Coconut source)
            if (major, minor) not in ((1, 1), (1, 2)):  #167 (line in Coconut source)
                raise _failure(p, "found incompatible YAML document")  #168 (line in Coconut source)
            try:  #169 (line in Coconut source)
                _coconut_tre_check_0 = _directives is _coconut_recursive_func_1  #169 (line in Coconut source)
            except _coconut.NameError:  #169 (line in Coconut source)
                _coconut_tre_check_0 = False  #169 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #169 (line in Coconut source)
                (p, version, tags,) = (_peek(_skip(p)), (major, minor), tags,)  #169 (line in Coconut source)
                continue  #169 (line in Coconut source)
            else:  #169 (line in Coconut source)
                return _coconut_tail_call_of(_directives)(_peek(_skip(p)), (major, minor), tags)  #169 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #170 (line in Coconut source)
            if TYPE_CHECKING:  #170 (line in Coconut source)
                _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #170 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut.unmatched  #170 (line in Coconut source)
                _coconut_match_set_name_prefix = _coconut.unmatched  #170 (line in Coconut source)
                handle = _coconut.unmatched  #170 (line in Coconut source)
                prefix = _coconut.unmatched  #170 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, TagDirective if TYPE_CHECKING or _coconut_type(TagDirective) is _coconut_type else _coconut_checkable(TagDirective)):  #170 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_2, TagDirective, 'TagDirective', 2)  # type: _coconut_matched_fields  #170 (line in Coconut source)
                if _coconut_match_temp_3 is not None:  #170 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_3[0]  #170 (line in Coconut source)
                    _coconut_match_set_name_prefix = _coconut_match_temp_3[1]  #170 (line in Coconut source)
                    _coconut_case_match_check_2 = True  #170 (line in Coconut source)
            if _coconut_case_match_check_2:  #170 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #170 (line in Coconut source)
                prefix = _coconut_match_set_name_prefix  #170 (line in Coconut source)
            if _coconut_case_match_check_2 is True:  #170 (line in Coconut source)
                if handle in tags:  #171 (line in Coconut source)
                    raise _failure(p, "found duplicate %TAG directive")  #172 (line in Coconut source)
                try:  #173 (line in Coconut source)
                    _coconut_tre_check_0 = _directives is _coconut_recursive_func_1  #173 (line in Coconut source)
                except _coconut.NameError:  #173 (line in Coconut source)
                    _coconut_tre_check_0 = False  #173 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #173 (line in Coconut source)
                    (p, version, tags,) = (_peek(_skip(p)), version, tags | {handle: prefix},)  #173 (line in Coconut source)
                    continue  #173 (line in Coconut source)
                else:  #173 (line in Coconut source)
                    return _coconut_tail_call_of(_directives)(_peek(_skip(p)), version, tags | {handle: prefix})  #173 (line in Coconut source)

        if _coconut_case_match_check_2 is False:  #174 (line in Coconut source)
            return _coconut_tail_call_of(p._replace)(tags=_DEFAULT_TAGS | tags)  #175 (line in Coconut source)
        return None  #161 (line in Coconut source)

_coconut_recursive_func_1 = _directives  #161 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_directives)  #161 (line in Coconut source)


@_coconut_tco  #178 (line in Coconut source)
def _document_content(p: _Parser) -> _Step:  #178 (line in Coconut source)
    here = _peek(p)  #179 (line in Coconut source)
    if (isinstance)(_kind(here), (  #180 (line in Coconut source)
        VersionDirective, TagDirective, DocumentStart, DocumentEnd, StreamEnd)):  #181 (line in Coconut source)
        return _coconut_tail_call_of(_empty)(here, _document_end, here.scanner.queue[0].start)  #183 (line in Coconut source)
    return _coconut_tail_call_of(_node)(here, _document_end)  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_content)  #178 (line in Coconut source)


def _document_end(p: _Parser) -> _Step:  #187 (line in Coconut source)
    here = _peek(p)  #188 (line in Coconut source)
    token = here.scanner.queue[0]  #189 (line in Coconut source)
    if token.kind == DocumentEnd():  #190 (line in Coconut source)
        return (  #191 (line in Coconut source)
            EventDocumentEnd(),  #192 (line in Coconut source)
            token.start,  #193 (line in Coconut source)
            token.end,  #194 (line in Coconut source)
            _skip(here)._replace(state=_document_start))  #195 (line in Coconut source)
    return (  #197 (line in Coconut source)
        EventDocumentEnd(),  #198 (line in Coconut source)
        token.start,  #199 (line in Coconut source)
        token.start,  #200 (line in Coconut source)
        here._replace(state=_document_start))  #201 (line in Coconut source)


# Nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_end)  #187 (line in Coconut source)


def _empty(p: _Parser, after: _State, at: int) -> _Step:  #208 (line in Coconut source)
    """A node that isn't there."""  #209 (line in Coconut source)
    return (EventScalar("", NoTag(), Plain(), nothing), at, at, p._replace(state=after))  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_empty)  #208 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def _block_node(p: _Parser) -> _Step:  #213 (line in Coconut source)
    return _coconut_tail_call_of(_parse_node)(_peek(p), "block", False)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_node)  #213 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _node(  #216 (line in Coconut source)
    p: _Parser,  #217 (line in Coconut source)
    after: _State,  #218 (line in Coconut source)
    context: str="block",  #219 (line in Coconut source)
    indentless: bool=False  #220 (line in Coconut source)
    ) -> _Step:  #221 (line in Coconut source)
    """
    The node that starts here, before after. In a mapping, the sequence that
    is a value can be indentless, with its dashes right under the key.
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(_parse_node)(p._replace(after=(after, p.after)), context, indentless)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #216 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def _parse_node(p: _Parser, context: str, indentless: bool) -> _Step:  #229 (line in Coconut source)
    first = p.scanner.queue[0]  #230 (line in Coconut source)
    _coconut_case_match_to_3 = first.kind  #231 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #232 (line in Coconut source)
    if TYPE_CHECKING:  #232 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #232 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #232 (line in Coconut source)
        name = _coconut.unmatched  #232 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, Alias if TYPE_CHECKING or _coconut_type(Alias) is _coconut_type else _coconut_checkable(Alias)):  #232 (line in Coconut source)
        _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_3, Alias, 'Alias', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
        if _coconut_match_temp_4 is not None:  #232 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_4[0]  #232 (line in Coconut source)
            _coconut_case_match_check_3 = True  #232 (line in Coconut source)
    if _coconut_case_match_check_3:  #232 (line in Coconut source)
        name = _coconut_match_set_name_name  #232 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #232 (line in Coconut source)
        return EventAlias(name), first.start, first.end, _pop(_skip(p))  #233 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #234 (line in Coconut source)
        if TYPE_CHECKING:  #234 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #234 (line in Coconut source)
        _coconut_case_match_check_3 = True  #234 (line in Coconut source)
        if _coconut_case_match_check_3:  #234 (line in Coconut source)
            _coconut_case_match_check_3 = False  #234 (line in Coconut source)
            if not _coconut_case_match_check_3:  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, AnchorName if TYPE_CHECKING or _coconut_type(AnchorName) is _coconut_type else _coconut_checkable(AnchorName)):  #234 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_3, AnchorName, 'AnchorName', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #234 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #234 (line in Coconut source)

            if not _coconut_case_match_check_3:  #234 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_3, TagName if TYPE_CHECKING or _coconut_type(TagName) is _coconut_type else _coconut_checkable(TagName)):  #234 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_3, TagName, 'TagName', 2)  # type: _coconut_matched_fields  #234 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #234 (line in Coconut source)
                        _coconut_case_match_check_3 = True  #234 (line in Coconut source)

        if _coconut_case_match_check_3 is True:  #234 (line in Coconut source)
            return _coconut_tail_call_of(_content)(  #235 (line in Coconut source)
                *_properties(p, None, None, first.end), first.start, context, indentless)  #236 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #238 (line in Coconut source)
        return _coconut_tail_call_of(_content)(p, None, None, first.start, first.start, context, indentless)  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_node)  #229 (line in Coconut source)


@_coconut_tco  #242 (line in Coconut source)
def _properties(  #242 (line in Coconut source)
    p: _Parser,  #243 (line in Coconut source)
    anchor: _coconut.typing.Optional[str],  #244 (line in Coconut source)
    tag: _coconut.typing.Optional[str],  #245 (line in Coconut source)
    end: int) -> (  #246 (line in Coconut source)
    _coconut.typing.Tuple[_Parser, _coconut.typing.Optional[str], _coconut.typing.Optional[str], int]):  #247 (line in Coconut source)
    """The anchor and the tag of a node, in either order."""  #248 (line in Coconut source)
    while True:  #242 (line in Coconut source)
        token = p.scanner.queue[0]  #249 (line in Coconut source)
        _coconut_case_match_to_4 = token.kind  #250 (line in Coconut source)
        _coconut_case_match_check_4 = False  # type: _coconut.bool  #251 (line in Coconut source)
        if TYPE_CHECKING:  #251 (line in Coconut source)
            _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #251 (line in Coconut source)
            _coconut_match_set_name_name = _coconut.unmatched  #251 (line in Coconut source)
            name = _coconut.unmatched  #251 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, AnchorName if TYPE_CHECKING or _coconut_type(AnchorName) is _coconut_type else _coconut_checkable(AnchorName)):  #251 (line in Coconut source)
            _coconut_match_temp_7 = _coconut_match_fields(_coconut_case_match_to_4, AnchorName, 'AnchorName', 1)  # type: _coconut_matched_fields  #251 (line in Coconut source)
            if _coconut_match_temp_7 is not None:  #251 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_match_temp_7[0]  #251 (line in Coconut source)
                _coconut_case_match_check_4 = True  #251 (line in Coconut source)
        if _coconut_case_match_check_4:  #251 (line in Coconut source)
            name = _coconut_match_set_name_name  #251 (line in Coconut source)
        if _coconut_case_match_check_4 and not (anchor is None):  #251 (line in Coconut source)
            _coconut_case_match_check_4 = False  #251 (line in Coconut source)

        if _coconut_case_match_check_4 is True:  #251 (line in Coconut source)
            if TYPE_CHECKING:  #251 (line in Coconut source)
                assert anchor is None  #251 (line in Coconut source)
            try:  #252 (line in Coconut source)
                _coconut_tre_check_0 = _properties is _coconut_recursive_func_2  #252 (line in Coconut source)
            except _coconut.NameError:  #252 (line in Coconut source)
                _coconut_tre_check_0 = False  #252 (line in Coconut source)
            if not TYPE_CHECKING and _coconut_tre_check_0:  #252 (line in Coconut source)
                (p, anchor, tag, end,) = (_peek(_skip(p)), name, tag, token.end,)  #252 (line in Coconut source)
                continue  #252 (line in Coconut source)
            else:  #252 (line in Coconut source)
                return _coconut_tail_call_of(_properties)(_peek(_skip(p)), name, tag, token.end)  #252 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #253 (line in Coconut source)
            if TYPE_CHECKING:  #253 (line in Coconut source)
                _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #253 (line in Coconut source)
                _coconut_match_set_name_handle = _coconut.unmatched  #253 (line in Coconut source)
                _coconut_match_set_name_suffix = _coconut.unmatched  #253 (line in Coconut source)
                handle = _coconut.unmatched  #253 (line in Coconut source)
                suffix = _coconut.unmatched  #253 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, TagName if TYPE_CHECKING or _coconut_type(TagName) is _coconut_type else _coconut_checkable(TagName)):  #253 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_fields(_coconut_case_match_to_4, TagName, 'TagName', 2)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                if _coconut_match_temp_8 is not None:  #253 (line in Coconut source)
                    _coconut_match_set_name_handle = _coconut_match_temp_8[0]  #253 (line in Coconut source)
                    _coconut_match_set_name_suffix = _coconut_match_temp_8[1]  #253 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #253 (line in Coconut source)
            if _coconut_case_match_check_4:  #253 (line in Coconut source)
                handle = _coconut_match_set_name_handle  #253 (line in Coconut source)
                suffix = _coconut_match_set_name_suffix  #253 (line in Coconut source)
            if _coconut_case_match_check_4 and not (tag is None):  #253 (line in Coconut source)
                _coconut_case_match_check_4 = False  #253 (line in Coconut source)

            if _coconut_case_match_check_4 is True:  #253 (line in Coconut source)
                if TYPE_CHECKING:  #253 (line in Coconut source)
                    assert tag is None  #253 (line in Coconut source)
                if handle and handle not in p.tags:  #254 (line in Coconut source)
                    raise _failure(p, "found undefined tag handle", "while parsing a node")  #255 (line in Coconut source)
                try:  #256 (line in Coconut source)
                    _coconut_tre_check_0 = _properties is _coconut_recursive_func_2  #256 (line in Coconut source)
                except _coconut.NameError:  #256 (line in Coconut source)
                    _coconut_tre_check_0 = False  #256 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #256 (line in Coconut source)
                    (p, anchor, tag, end,) = (  #256 (line in Coconut source)
                        _peek(_skip(p)), anchor, p.tags.get(handle, "") + suffix, token.end,)  #257 (line in Coconut source)
                    continue  #256 (line in Coconut source)
                else:  #256 (line in Coconut source)
                    return _coconut_tail_call_of(_properties)(  #256 (line in Coconut source)
                        _peek(_skip(p)), anchor, p.tags.get(handle, "") + suffix, token.end)  #257 (line in Coconut source)

        if _coconut_case_match_check_4 is False:  #259 (line in Coconut source)
            return p, anchor, tag, end  #260 (line in Coconut source)
        return None  #242 (line in Coconut source)

_coconut_recursive_func_2 = _properties  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_properties)  #242 (line in Coconut source)


def _content(  #263 (line in Coconut source)
    p: _Parser,  #264 (line in Coconut source)
    name: _coconut.typing.Optional[str],  #265 (line in Coconut source)
    tag: _coconut.typing.Optional[str],  #266 (line in Coconut source)
    end: int,  #267 (line in Coconut source)
    start: int,  #268 (line in Coconut source)
    context: str,  #269 (line in Coconut source)
    indentless: bool  #270 (line in Coconut source)
    ) -> _Step:  #271 (line in Coconut source)
    token = p.scanner.queue[0]  #272 (line in Coconut source)
    kind = token.kind  #273 (line in Coconut source)
    anchor = nothing if name is None else Just(name)  #274 (line in Coconut source)
    _coconut_case_match_to_5 = kind  #275 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #276 (line in Coconut source)
    if TYPE_CHECKING:  #276 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #276 (line in Coconut source)
        _coconut_match_set_name_text = _coconut.unmatched  #276 (line in Coconut source)
        _coconut_match_set_name_style = _coconut.unmatched  #276 (line in Coconut source)
        text = _coconut.unmatched  #276 (line in Coconut source)
        style = _coconut.unmatched  #276 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, Scalar if TYPE_CHECKING or _coconut_type(Scalar) is _coconut_type else _coconut_checkable(Scalar)):  #276 (line in Coconut source)
        _coconut_match_temp_9 = _coconut_match_fields(_coconut_case_match_to_5, Scalar, 'Scalar', 2)  # type: _coconut_matched_fields  #276 (line in Coconut source)
        if _coconut_match_temp_9 is not None:  #276 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_match_temp_9[0]  #276 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_match_temp_9[1]  #276 (line in Coconut source)
            _coconut_case_match_check_5 = True  #276 (line in Coconut source)
    if _coconut_case_match_check_5:  #276 (line in Coconut source)
        text = _coconut_match_set_name_text  #276 (line in Coconut source)
        style = _coconut_match_set_name_style  #276 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #276 (line in Coconut source)
        return (  #277 (line in Coconut source)
            EventScalar(text, _tag(tag or ""), style, anchor),  #278 (line in Coconut source)
            start,  #279 (line in Coconut source)
            token.end,  #280 (line in Coconut source)
            _pop(_skip(p)))  #281 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #283 (line in Coconut source)
        if TYPE_CHECKING:  #283 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #283 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, FlowSequenceStart if TYPE_CHECKING or _coconut_type(FlowSequenceStart) is _coconut_type else _coconut_checkable(FlowSequenceStart)):  #283 (line in Coconut source)
            _coconut_match_temp_10 = _coconut_match_fields(_coconut_case_match_to_5, FlowSequenceStart, 'FlowSequenceStart', 0)  # type: _coconut_matched_fields  #283 (line in Coconut source)
            if _coconut_match_temp_10 is not None:  #283 (line in Coconut source)
                _coconut_case_match_check_5 = True  #283 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #283 (line in Coconut source)
            return EventSequenceStart(_tag(tag or ""), FlowSequence(), anchor), start, token.end, p._replace(  #284 (line in Coconut source)
                state=_flow_sequence_start)  #285 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #287 (line in Coconut source)
        if TYPE_CHECKING:  #287 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #287 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, FlowMappingStart if TYPE_CHECKING or _coconut_type(FlowMappingStart) is _coconut_type else _coconut_checkable(FlowMappingStart)):  #287 (line in Coconut source)
            _coconut_match_temp_11 = _coconut_match_fields(_coconut_case_match_to_5, FlowMappingStart, 'FlowMappingStart', 0)  # type: _coconut_matched_fields  #287 (line in Coconut source)
            if _coconut_match_temp_11 is not None:  #287 (line in Coconut source)
                _coconut_case_match_check_5 = True  #287 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #287 (line in Coconut source)
            return EventMappingStart(_tag(tag or ""), FlowMapping(), anchor), start, token.end, p._replace(  #288 (line in Coconut source)
                state=_flow_mapping_start)  #289 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #291 (line in Coconut source)
        if TYPE_CHECKING:  #291 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #291 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, BlockSequenceStart if TYPE_CHECKING or _coconut_type(BlockSequenceStart) is _coconut_type else _coconut_checkable(BlockSequenceStart)):  #291 (line in Coconut source)
            _coconut_match_temp_12 = _coconut_match_fields(_coconut_case_match_to_5, BlockSequenceStart, 'BlockSequenceStart', 0)  # type: _coconut_matched_fields  #291 (line in Coconut source)
            if _coconut_match_temp_12 is not None:  #291 (line in Coconut source)
                _coconut_case_match_check_5 = True  #291 (line in Coconut source)
        if _coconut_case_match_check_5 and not (context == "block"):  #291 (line in Coconut source)
            _coconut_case_match_check_5 = False  #291 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #291 (line in Coconut source)
            if TYPE_CHECKING:  #291 (line in Coconut source)
                assert context == "block"  #291 (line in Coconut source)
            return EventSequenceStart(_tag(tag or ""), BlockSequence(), anchor), start, token.end, p._replace(  #292 (line in Coconut source)
                state=_block_sequence_start)  #293 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #295 (line in Coconut source)
        if TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #295 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, BlockMappingStart if TYPE_CHECKING or _coconut_type(BlockMappingStart) is _coconut_type else _coconut_checkable(BlockMappingStart)):  #295 (line in Coconut source)
            _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_5, BlockMappingStart, 'BlockMappingStart', 0)  # type: _coconut_matched_fields  #295 (line in Coconut source)
            if _coconut_match_temp_13 is not None:  #295 (line in Coconut source)
                _coconut_case_match_check_5 = True  #295 (line in Coconut source)
        if _coconut_case_match_check_5 and not (context == "block"):  #295 (line in Coconut source)
            _coconut_case_match_check_5 = False  #295 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #295 (line in Coconut source)
            if TYPE_CHECKING:  #295 (line in Coconut source)
                assert context == "block"  #295 (line in Coconut source)
            return EventMappingStart(_tag(tag or ""), BlockMapping(), anchor), start, token.end, p._replace(  #296 (line in Coconut source)
                state=_block_mapping_start)  #297 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #299 (line in Coconut source)
        if TYPE_CHECKING:  #299 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #299 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, BlockEntry if TYPE_CHECKING or _coconut_type(BlockEntry) is _coconut_type else _coconut_checkable(BlockEntry)):  #299 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_5, BlockEntry, 'BlockEntry', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #299 (line in Coconut source)
                _coconut_case_match_check_5 = True  #299 (line in Coconut source)
        if _coconut_case_match_check_5 and not (indentless):  #299 (line in Coconut source)
            _coconut_case_match_check_5 = False  #299 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #299 (line in Coconut source)
            if TYPE_CHECKING:  #299 (line in Coconut source)
                assert indentless  #299 (line in Coconut source)
            return EventSequenceStart(_tag(tag or ""), BlockSequence(), anchor), start, token.end, p._replace(  #300 (line in Coconut source)
                state=_indentless_entry)  #301 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #303 (line in Coconut source)
        _coconut_case_match_check_5 = True  #303 (line in Coconut source)
        if _coconut_case_match_check_5 and not (name is not None or tag is not None):  #303 (line in Coconut source)
            _coconut_case_match_check_5 = False  #303 (line in Coconut source)

        if _coconut_case_match_check_5 is True:  #303 (line in Coconut source)
            if TYPE_CHECKING:  #303 (line in Coconut source)
                assert name is not None or tag is not None  #303 (line in Coconut source)
            return EventScalar("", _tag(tag or ""), Plain(), anchor), start, end, _pop(p)  #304 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #305 (line in Coconut source)
        raise _failure(  #306 (line in Coconut source)
            p,  #307 (line in Coconut source)
            "did not find expected node content",  #308 (line in Coconut source)
            f"while parsing a {context} node")  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #263 (line in Coconut source)


@_coconut_tco  #313 (line in Coconut source)
def _item(  #313 (line in Coconut source)
    p: _Parser,  #314 (line in Coconut source)
    after: _State,  #315 (line in Coconut source)
    ends: T.Any,  #316 (line in Coconut source)
    context: str="block",  #317 (line in Coconut source)
    indentless: bool=False  #318 (line in Coconut source)
    ) -> _Step:  #319 (line in Coconut source)
    """The node after this token, or an empty one if one of these is there instead."""  #320 (line in Coconut source)
    inside = _peek(_skip(p))  #321 (line in Coconut source)
    if (isinstance)(_kind(inside), ends):  #322 (line in Coconut source)
        return _coconut_tail_call_of(_empty)(  #323 (line in Coconut source)
            inside,  #324 (line in Coconut source)
            after,  #325 (line in Coconut source)
            p.scanner.queue[0].end if context == "block" else inside.scanner.queue[  #326 (line in Coconut source)
                0  #327 (line in Coconut source)
            ].start)  #328 (line in Coconut source)
    return _coconut_tail_call_of(_node)(inside, after, context, indentless)  #330 (line in Coconut source)


# Blocks:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_item)  #313 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _block_sequence_start(p: _Parser) -> _Step:  #336 (line in Coconut source)
    return _coconut_tail_call_of(_block_entry)(_open(p))  #336 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_sequence_start)  #336 (line in Coconut source)


@_coconut_tco  #339 (line in Coconut source)
def _block_entry(p: _Parser) -> _Step:  #339 (line in Coconut source)
    here = _peek(p)  #340 (line in Coconut source)
    token = here.scanner.queue[0]  #341 (line in Coconut source)
    _coconut_case_match_to_6 = token.kind  #342 (line in Coconut source)
    _coconut_case_match_check_6 = False  # type: _coconut.bool  #343 (line in Coconut source)
    if TYPE_CHECKING:  #343 (line in Coconut source)
        _coconut_case_match_to_6_orig = _coconut_case_match_to_6  #343 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_6, BlockEntry if TYPE_CHECKING or _coconut_type(BlockEntry) is _coconut_type else _coconut_checkable(BlockEntry)):  #343 (line in Coconut source)
        _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_6, BlockEntry, 'BlockEntry', 0)  # type: _coconut_matched_fields  #343 (line in Coconut source)
        if _coconut_match_temp_15 is not None:  #343 (line in Coconut source)
            _coconut_case_match_check_6 = True  #343 (line in Coconut source)
    if _coconut_case_match_check_6 is True:  #343 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _block_entry, (BlockEntry, BlockEnd))  #344 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #345 (line in Coconut source)
        if TYPE_CHECKING:  #345 (line in Coconut source)
            _coconut_case_match_to_6 = _coconut_case_match_to_6_orig  #345 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_6, BlockEnd if TYPE_CHECKING or _coconut_type(BlockEnd) is _coconut_type else _coconut_checkable(BlockEnd)):  #345 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_6, BlockEnd, 'BlockEnd', 0)  # type: _coconut_matched_fields  #345 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #345 (line in Coconut source)
                _coconut_case_match_check_6 = True  #345 (line in Coconut source)
        if _coconut_case_match_check_6 is True:  #345 (line in Coconut source)
            return EventSequenceEnd(), token.start, token.end, _close(_skip(here))  #346 (line in Coconut source)
    if _coconut_case_match_check_6 is False:  #347 (line in Coconut source)
        raise _failure(  #348 (line in Coconut source)
            here,  #349 (line in Coconut source)
            "did not find expected '-' indicator",  #350 (line in Coconut source)
            "while parsing a block collection")  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_entry)  #339 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def _indentless_entry(p: _Parser) -> _Step:  #355 (line in Coconut source)
    here = _peek(p)  #356 (line in Coconut source)
    token = here.scanner.queue[0]  #357 (line in Coconut source)
    if token.kind == BlockEntry():  #358 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _indentless_entry, (BlockEntry, Key, Value, BlockEnd))  #359 (line in Coconut source)
    return EventSequenceEnd(), token.start, token.start, _pop(here)  #360 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indentless_entry)  #355 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def _block_mapping_start(p: _Parser) -> _Step:  #363 (line in Coconut source)
    return _coconut_tail_call_of(_block_key)(_open(p))  #363 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_mapping_start)  #363 (line in Coconut source)


@_coconut_tco  #366 (line in Coconut source)
def _block_key(p: _Parser) -> _Step:  #366 (line in Coconut source)
    here = _peek(p)  #367 (line in Coconut source)
    token = here.scanner.queue[0]  #368 (line in Coconut source)
    _coconut_case_match_to_7 = token.kind  #369 (line in Coconut source)
    _coconut_case_match_check_7 = False  # type: _coconut.bool  #370 (line in Coconut source)
    if TYPE_CHECKING:  #370 (line in Coconut source)
        _coconut_case_match_to_7_orig = _coconut_case_match_to_7  #370 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_7, Key if TYPE_CHECKING or _coconut_type(Key) is _coconut_type else _coconut_checkable(Key)):  #370 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_7, Key, 'Key', 0)  # type: _coconut_matched_fields  #370 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #370 (line in Coconut source)
            _coconut_case_match_check_7 = True  #370 (line in Coconut source)
    if _coconut_case_match_check_7 is True:  #370 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _block_value, (Key, Value, BlockEnd), indentless=True)  #371 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #372 (line in Coconut source)
        if TYPE_CHECKING:  #372 (line in Coconut source)
            _coconut_case_match_to_7 = _coconut_case_match_to_7_orig  #372 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_7, BlockEnd if TYPE_CHECKING or _coconut_type(BlockEnd) is _coconut_type else _coconut_checkable(BlockEnd)):  #372 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_7, BlockEnd, 'BlockEnd', 0)  # type: _coconut_matched_fields  #372 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #372 (line in Coconut source)
                _coconut_case_match_check_7 = True  #372 (line in Coconut source)
        if _coconut_case_match_check_7 is True:  #372 (line in Coconut source)
            return EventMappingEnd(), token.start, token.end, _close(_skip(here))  #373 (line in Coconut source)
    if _coconut_case_match_check_7 is False:  #374 (line in Coconut source)
        raise _failure(  #375 (line in Coconut source)
            here, "did not find expected key", "while parsing a block mapping")  #376 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_key)  #366 (line in Coconut source)


@_coconut_tco  #380 (line in Coconut source)
def _block_value(p: _Parser) -> _Step:  #380 (line in Coconut source)
    here = _peek(p)  #381 (line in Coconut source)
    if _kind(here) == Value():  #382 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _block_key, (Key, Value, BlockEnd), indentless=True)  #383 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(here, _block_key, here.scanner.queue[0].start)  #384 (line in Coconut source)


# Flow collections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_value)  #380 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _flow_sequence_start(p: _Parser) -> _Step:  #390 (line in Coconut source)
    return _coconut_tail_call_of(_flow_item)(_open(p))  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_sequence_start)  #390 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _flow_entry(p: _Parser) -> _Step:  #393 (line in Coconut source)
    here = _peek(p)  #394 (line in Coconut source)
    _coconut_case_match_to_8 = _kind(here)  #395 (line in Coconut source)
    _coconut_case_match_check_8 = False  # type: _coconut.bool  #396 (line in Coconut source)
    if TYPE_CHECKING:  #396 (line in Coconut source)
        _coconut_case_match_to_8_orig = _coconut_case_match_to_8  #396 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_8, FlowEntry if TYPE_CHECKING or _coconut_type(FlowEntry) is _coconut_type else _coconut_checkable(FlowEntry)):  #396 (line in Coconut source)
        _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_8, FlowEntry, 'FlowEntry', 0)  # type: _coconut_matched_fields  #396 (line in Coconut source)
        if _coconut_match_temp_19 is not None:  #396 (line in Coconut source)
            _coconut_case_match_check_8 = True  #396 (line in Coconut source)
    if _coconut_case_match_check_8 is True:  #396 (line in Coconut source)
        return _coconut_tail_call_of(_flow_item)(_peek(_skip(here)))  #397 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            _coconut_case_match_to_8 = _coconut_case_match_to_8_orig  #398 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_8, FlowSequenceEnd if TYPE_CHECKING or _coconut_type(FlowSequenceEnd) is _coconut_type else _coconut_checkable(FlowSequenceEnd)):  #398 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_8, FlowSequenceEnd, 'FlowSequenceEnd', 0)  # type: _coconut_matched_fields  #398 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #398 (line in Coconut source)
                _coconut_case_match_check_8 = True  #398 (line in Coconut source)
        if _coconut_case_match_check_8 is True:  #398 (line in Coconut source)
            return _coconut_tail_call_of(_flow_item)(here)  #399 (line in Coconut source)
    if _coconut_case_match_check_8 is False:  #400 (line in Coconut source)
        raise _failure(  #401 (line in Coconut source)
            here, "did not find expected ',' or ']'", "while parsing a flow sequence")  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_entry)  #393 (line in Coconut source)


@_coconut_tco  #406 (line in Coconut source)
def _flow_item(p: _Parser) -> _Step:  #406 (line in Coconut source)
    token = p.scanner.queue[0]  #407 (line in Coconut source)
    _coconut_case_match_to_9 = token.kind  #408 (line in Coconut source)
    _coconut_case_match_check_9 = False  # type: _coconut.bool  #409 (line in Coconut source)
    if TYPE_CHECKING:  #409 (line in Coconut source)
        _coconut_case_match_to_9_orig = _coconut_case_match_to_9  #409 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_9, FlowSequenceEnd if TYPE_CHECKING or _coconut_type(FlowSequenceEnd) is _coconut_type else _coconut_checkable(FlowSequenceEnd)):  #409 (line in Coconut source)
        _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_9, FlowSequenceEnd, 'FlowSequenceEnd', 0)  # type: _coconut_matched_fields  #409 (line in Coconut source)
        if _coconut_match_temp_21 is not None:  #409 (line in Coconut source)
            _coconut_case_match_check_9 = True  #409 (line in Coconut source)
    if _coconut_case_match_check_9 is True:  #409 (line in Coconut source)
        return EventSequenceEnd(), token.start, token.end, _close(_skip(p))  #410 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #411 (line in Coconut source)
        if TYPE_CHECKING:  #411 (line in Coconut source)
            _coconut_case_match_to_9 = _coconut_case_match_to_9_orig  #411 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_9, Key if TYPE_CHECKING or _coconut_type(Key) is _coconut_type else _coconut_checkable(Key)):  #411 (line in Coconut source)
            _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_9, Key, 'Key', 0)  # type: _coconut_matched_fields  #411 (line in Coconut source)
            if _coconut_match_temp_22 is not None:  #411 (line in Coconut source)
                _coconut_case_match_check_9 = True  #411 (line in Coconut source)
        if _coconut_case_match_check_9 is True:  #411 (line in Coconut source)
            # [x: 1] is [{x: 1}]
            return EventMappingStart(NoTag(), FlowMapping(), nothing), token.start, token.end, _skip(p)._replace(  #413 (line in Coconut source)
                state=_pair_key)  #414 (line in Coconut source)
    if _coconut_case_match_check_9 is False:  #416 (line in Coconut source)
        return _coconut_tail_call_of(_node)(p, _flow_entry, "flow")  #417 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_item)  #406 (line in Coconut source)


@_coconut_tco  #420 (line in Coconut source)
def _pair_key(p: _Parser) -> _Step:  #420 (line in Coconut source)
    here = _peek(p)  #421 (line in Coconut source)
    if (isinstance)(_kind(here), (Value, FlowEntry, FlowSequenceEnd)):  #422 (line in Coconut source)
        return _coconut_tail_call_of(_empty)(here, _pair_value, here.scanner.queue[0].start)  #423 (line in Coconut source)
    return _coconut_tail_call_of(_node)(here, _pair_value, "flow")  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair_key)  #420 (line in Coconut source)


@_coconut_tco  #427 (line in Coconut source)
def _pair_value(p: _Parser) -> _Step:  #427 (line in Coconut source)
    here = _peek(p)  #428 (line in Coconut source)
    if _kind(here) == Value():  #429 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _pair_end, (FlowEntry, FlowSequenceEnd), "flow")  #430 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(here, _pair_end, here.scanner.queue[0].start)  #431 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair_value)  #427 (line in Coconut source)


def _pair_end(p: _Parser) -> _Step:  #434 (line in Coconut source)
    here = _peek(p)  #435 (line in Coconut source)
    at = here.scanner.queue[0].start  #436 (line in Coconut source)
    return EventMappingEnd(), at, at, here._replace(state=_flow_entry)  #437 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pair_end)  #434 (line in Coconut source)


@_coconut_tco  #440 (line in Coconut source)
def _flow_mapping_start(p: _Parser) -> _Step:  #440 (line in Coconut source)
    return _coconut_tail_call_of(_flow_key)(_open(p))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_mapping_start)  #440 (line in Coconut source)


@_coconut_tco  #443 (line in Coconut source)
def _flow_next_key(p: _Parser) -> _Step:  #443 (line in Coconut source)
    here = _peek(p)  #444 (line in Coconut source)
    _coconut_case_match_to_10 = _kind(here)  #445 (line in Coconut source)
    _coconut_case_match_check_10 = False  # type: _coconut.bool  #446 (line in Coconut source)
    if TYPE_CHECKING:  #446 (line in Coconut source)
        _coconut_case_match_to_10_orig = _coconut_case_match_to_10  #446 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_10, FlowEntry if TYPE_CHECKING or _coconut_type(FlowEntry) is _coconut_type else _coconut_checkable(FlowEntry)):  #446 (line in Coconut source)
        _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_10, FlowEntry, 'FlowEntry', 0)  # type: _coconut_matched_fields  #446 (line in Coconut source)
        if _coconut_match_temp_23 is not None:  #446 (line in Coconut source)
            _coconut_case_match_check_10 = True  #446 (line in Coconut source)
    if _coconut_case_match_check_10 is True:  #446 (line in Coconut source)
        return _coconut_tail_call_of(_flow_key)(_peek(_skip(here)))  #447 (line in Coconut source)
    if _coconut_case_match_check_10 is False:  #448 (line in Coconut source)
        if TYPE_CHECKING:  #448 (line in Coconut source)
            _coconut_case_match_to_10 = _coconut_case_match_to_10_orig  #448 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_10, FlowMappingEnd if TYPE_CHECKING or _coconut_type(FlowMappingEnd) is _coconut_type else _coconut_checkable(FlowMappingEnd)):  #448 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_10, FlowMappingEnd, 'FlowMappingEnd', 0)  # type: _coconut_matched_fields  #448 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #448 (line in Coconut source)
                _coconut_case_match_check_10 = True  #448 (line in Coconut source)
        if _coconut_case_match_check_10 is True:  #448 (line in Coconut source)
            return _coconut_tail_call_of(_flow_key)(here)  #449 (line in Coconut source)
    if _coconut_case_match_check_10 is False:  #450 (line in Coconut source)
        raise _failure(  #451 (line in Coconut source)
            here, "did not find expected ',' or '}'", "while parsing a flow mapping")  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_next_key)  #443 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def _flow_key(p: _Parser) -> _Step:  #456 (line in Coconut source)
    token = p.scanner.queue[0]  #457 (line in Coconut source)
    _coconut_case_match_to_11 = token.kind  #458 (line in Coconut source)
    _coconut_case_match_check_11 = False  # type: _coconut.bool  #459 (line in Coconut source)
    if TYPE_CHECKING:  #459 (line in Coconut source)
        _coconut_case_match_to_11_orig = _coconut_case_match_to_11  #459 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_11, FlowMappingEnd if TYPE_CHECKING or _coconut_type(FlowMappingEnd) is _coconut_type else _coconut_checkable(FlowMappingEnd)):  #459 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_11, FlowMappingEnd, 'FlowMappingEnd', 0)  # type: _coconut_matched_fields  #459 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #459 (line in Coconut source)
            _coconut_case_match_check_11 = True  #459 (line in Coconut source)
    if _coconut_case_match_check_11 is True:  #459 (line in Coconut source)
        return EventMappingEnd(), token.start, token.end, _close(_skip(p))  #460 (line in Coconut source)
    if _coconut_case_match_check_11 is False:  #461 (line in Coconut source)
        if TYPE_CHECKING:  #461 (line in Coconut source)
            _coconut_case_match_to_11 = _coconut_case_match_to_11_orig  #461 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_11, Key if TYPE_CHECKING or _coconut_type(Key) is _coconut_type else _coconut_checkable(Key)):  #461 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_11, Key, 'Key', 0)  # type: _coconut_matched_fields  #461 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #461 (line in Coconut source)
                _coconut_case_match_check_11 = True  #461 (line in Coconut source)
        if _coconut_case_match_check_11 is True:  #461 (line in Coconut source)
            return _coconut_tail_call_of(_item)(p, _flow_value, (Value, FlowEntry, FlowMappingEnd), "flow")  #462 (line in Coconut source)
    if _coconut_case_match_check_11 is False:  #463 (line in Coconut source)
        return _coconut_tail_call_of(_node)(p, _flow_no_value, "flow")  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_key)  #456 (line in Coconut source)


@_coconut_tco  #467 (line in Coconut source)
def _flow_no_value(p: _Parser) -> _Step:  #467 (line in Coconut source)
    """{x} is {x: }."""  #468 (line in Coconut source)
    here = _peek(p)  #469 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(here, _flow_next_key, here.scanner.queue[0].start)  #470 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_no_value)  #467 (line in Coconut source)


@_coconut_tco  #473 (line in Coconut source)
def _flow_value(p: _Parser) -> _Step:  #473 (line in Coconut source)
    here = _peek(p)  #474 (line in Coconut source)
    if _kind(here) == Value():  #475 (line in Coconut source)
        return _coconut_tail_call_of(_item)(here, _flow_next_key, (FlowEntry, FlowMappingEnd), "flow")  #476 (line in Coconut source)
    return _coconut_tail_call_of(_empty)(here, _flow_next_key, here.scanner.queue[0].start)  #477 (line in Coconut source)


# Running it:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_value)  #473 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def parse(text: str) -> _coconut.typing.Iterable[Event]:  #483 (line in Coconut source)
    """A document's events, from the start of the stream to its end, each parsed when it's asked for."""  #484 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_next_event, _start(text))  #485 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse)  #483 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def parse_marked(text: str) -> _coconut.typing.Iterable[MarkedEvent]:  #488 (line in Coconut source)
    """The events with where they start and end."""  #489 (line in Coconut source)
    return _coconut_tail_call_of(unfold)(_next_marked, _start(text))  #490 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parse_marked)  #488 (line in Coconut source)


def _start(text: str) -> _Parser:  #493 (line in Coconut source)
    return _Parser(  #493 (line in Coconut source)
        scanner(text), _stream_start, None, None, _DEFAULT_TAGS)  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #493 (line in Coconut source)


def _next_event(p: _Parser) -> _coconut.typing.Optional[(_coconut.typing.Tuple[Event, _Parser])]:  #498 (line in Coconut source)
    if p.state is None:  #499 (line in Coconut source)
        return None  #500 (line in Coconut source)
    event, _, _, rest = p.state(p)  #501 (line in Coconut source)
    return event, rest  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_event)  #498 (line in Coconut source)


def _next_marked(p: _Parser) -> _coconut.typing.Optional[(_coconut.typing.Tuple[MarkedEvent, _Parser])]:  #505 (line in Coconut source)
    if p.state is None:  #506 (line in Coconut source)
        return None  #507 (line in Coconut source)
    event, start, end, rest = p.state(p)  #508 (line in Coconut source)
    mark = p.scanner.source.place if start == end else p.scanner.source.mark  #509 (line in Coconut source)
    return MarkedEvent(event, mark(start), mark(end)), rest  #510 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_marked)  #505 (line in Coconut source)


__all__ = ["parse", "parse_marked"]  #513 (line in Coconut source)
