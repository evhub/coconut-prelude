#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x14aa6c5a

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../../prelude-source/Text/Libyaml/Emitter.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

r"""
Text.Libyaml.Emitter: writing the events of a YAML document as text.

This is libyaml's emitter, so it lays documents out as Haskell's yaml does. As
in the parser, a state is a function, here from the emitter and an event to the
emitter after writing it.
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



import re as _re  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #10 (line in Coconut source)

from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.Text.Libyaml.Types import DoubleQuoted  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import Event  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventAlias  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventDocumentStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventMappingStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventScalar  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventSequenceStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamEnd  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import EventStreamStart  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import FlowMapping  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import FlowSequence  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import Folded  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import Literal  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import Plain  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import PlainNoTag  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import SingleQuoted  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import Style  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import Tag  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import UriTag  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import YamlException  #13 (line in Coconut source)
from prelude.Text.Libyaml.Types import _uri  #13 (line in Coconut source)


class _coconut_union_TagRender(_coconut.union_base):  #41 (line in Coconut source)
    """
    data TagRender = Explicit | Implicit
    """  #44 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Explicit], _coconut.typing.Type[Implicit]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_TagRender]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('Explicit', 'Implicit')  #41 (line in Coconut source)
_coconut.class_named(_coconut_py_str('TagRender'))(_coconut_union_TagRender)  #41 (line in Coconut source)
class Explicit(_coconut_union_TagRender, _coconut.collections.namedtuple("Explicit", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class Implicit(_coconut_union_TagRender, _coconut.collections.namedtuple("Implicit", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)



if TYPE_CHECKING:  #41 (line in Coconut source)
    TagRender = Explicit | Implicit  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_TagRender.__union_variants__ = (Explicit, Implicit)  #41 (line in Coconut source)
    _coconut_union_TagRender.__union__ = _coconut_union_TagRender  #41 (line in Coconut source)
    TagRender = _coconut_union_TagRender  #41 (line in Coconut source)

if TYPE_CHECKING:  #49 (line in Coconut source)
    def renderScalarTags(event: Event) -> TagRender:  #49 (line in Coconut source)
        """
    renderScalarTags :: Event -> TagRender
    -- writes the tags of scalars, but not the ones of sequences and mappings
    """  #49 (line in Coconut source)

        _coconut_case_instance_0 = _coconut.instance_of(EventScalar, _coconut.typing.cast(EventScalar, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #55 (line in Coconut source)
        if _coconut.is_instance(event, _coconut_case_instance_0):  #55 (line in Coconut source)
            _coconut_case_event_0 = event  #55 (line in Coconut source)
            return Explicit()  #55 (line in Coconut source)
        return Implicit()  #56 (line in Coconut source)


else:  #49 (line in Coconut source)
    @_coconut_match_params('0 event', {"event": 'Event', "return": 'TagRender'})  #49 (line in Coconut source)
    def renderScalarTags(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #49 (line in Coconut source)
        """
    renderScalarTags :: Event -> TagRender
    -- writes the tags of scalars, but not the ones of sequences and mappings
    """  #49 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #49 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #49 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #49 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #49 (line in Coconut source)
        if not _coconut_match_check_0:  #55 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #55 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("event" in _coconut_match_kwargs)):  #55 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("event")  #55 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, EventScalar):  #55 (line in Coconut source)
                    _coconut_match_set_name_event = _coconut_match_temp_0  #55 (line in Coconut source)
                    if not _coconut_match_kwargs:  #55 (line in Coconut source)
                        _coconut_match_check_0 = True  #55 (line in Coconut source)
            if _coconut_match_check_0:  #55 (line in Coconut source)
                event = _coconut_match_set_name_event  #55 (line in Coconut source)

                return Explicit()  #55 (line in Coconut source)

        if not _coconut_match_check_0:  #56 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #56 (line in Coconut source)
            if _coconut_match_args_len == 1:  #56 (line in Coconut source)
                if not _coconut_match_kwargs:  #56 (line in Coconut source)
                    _coconut_match_check_0 = True  #56 (line in Coconut source)
            if _coconut_match_check_0:  #56 (line in Coconut source)

                return Implicit()  #56 (line in Coconut source)



        if _coconut_match_check_0 is False:  #49 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderScalarTags:', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




def renderAllTags(event: Event) -> TagRender:  #59 (line in Coconut source)
    """
    renderAllTags :: Event -> TagRender
    """  #62 (line in Coconut source)
    return Explicit()  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderAllTags)  #59 (line in Coconut source)


def renderNoTags(event: Event) -> TagRender:  #66 (line in Coconut source)
    """
    renderNoTags :: Event -> TagRender
    """  #69 (line in Coconut source)
    return Implicit()  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderNoTags)  #66 (line in Coconut source)


if TYPE_CHECKING:  #73 (line in Coconut source)
    def renderUriTags(event: Event) -> TagRender:  #73 (line in Coconut source)
        """
    renderUriTags :: Event -> TagRender
    -- writes the tags that aren't YAML's own, like !point
    """  #73 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, UriTag, 'UriTag', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, UriTag, 'UriTag', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, UriTag, 'UriTag', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
        if _coconut.isinstance(event, EventScalar) and _coconut.bool():  #79 (line in Coconut source)
            _coconut_case_item_0 = _coconut.fields_of(EventScalar)(event)[1]  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, UriTag)  #79 (line in Coconut source)
            return Explicit()  #79 (line in Coconut source)
        if _coconut.isinstance(event, EventSequenceStart) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_item_1 = _coconut.fields_of(EventSequenceStart)(event)[0]  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, UriTag)  #80 (line in Coconut source)
            return Explicit()  #80 (line in Coconut source)
        if _coconut.isinstance(event, EventMappingStart) and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_item_2 = _coconut.fields_of(EventMappingStart)(event)[0]  #81 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_2, UriTag)  #81 (line in Coconut source)
            return Explicit()  #81 (line in Coconut source)
        return Implicit()  #82 (line in Coconut source)


else:  #73 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": 'Event', "return": 'TagRender'})  #73 (line in Coconut source)
    def renderUriTags(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #73 (line in Coconut source)
        """
    renderUriTags :: Event -> TagRender
    -- writes the tags that aren't YAML's own, like !point
    """  #73 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #73 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #73 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #73 (line in Coconut source)
        if not _coconut_match_check_1:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, EventScalar):  #79 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #79 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_temp_2[1]  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_3, UriTag):  #79 (line in Coconut source)
                            _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, UriTag, 'UriTag', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                            if _coconut_match_temp_4 is not None:  #79 (line in Coconut source)
                                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                    _coconut_match_check_1 = True  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)

                return Explicit()  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, EventSequenceStart):  #80 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #80 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_7, UriTag):  #80 (line in Coconut source)
                            _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, UriTag, 'UriTag', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                            if _coconut_match_temp_8 is not None:  #80 (line in Coconut source)
                                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                    _coconut_match_check_1 = True  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)

                return Explicit()  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, EventMappingStart):  #81 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #81 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #81 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_11, UriTag):  #81 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, UriTag, 'UriTag', 1)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_1 = True  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)

                return Explicit()  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)

                return Implicit()  #82 (line in Coconut source)



        if _coconut_match_check_1 is False:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderUriTags:', _coconut_match_args, _coconut_match_kwargs)  #73 (line in Coconut source)




class FormatOptions(_coconut.typing.NamedTuple("FormatOptions", [("width", 'Maybe[int]'), ("tags", '_coconut.typing.Callable[[Event], TagRender]')])):  #85 (line in Coconut source)
    """
    data FormatOptions
    -- how to lay out a document: make them from defaultFormatOptions with setWidth and setTagRendering
    """  #89 (line in Coconut source)


    __slots__ = ()  #85 (line in Coconut source)
    _coconut_is_data = True  #85 (line in Coconut source)
    __match_args__ = ('width', 'tags')  #85 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #85 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #85 (line in Coconut source)
    def __eq__(self, other):  #85 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #85 (line in Coconut source)
    if not TYPE_CHECKING:  #85 (line in Coconut source)
        width: Maybe[int]  #85 (line in Coconut source)
        tags: _coconut.typing.Callable[[Event], TagRender]  #85 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #85 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #85 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #85 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #85 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #85 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (width, tags,) = _coconut.data_field_getters(2)  #85 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #85 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('width', 'tags'))  #85 (line in Coconut source)

defaultFormatOptions: FormatOptions = FormatOptions(Just(80), renderScalarTags)  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)


@_coconut_tco  #95 (line in Coconut source)
def setWidth(width: Maybe[int], options: FormatOptions) -> FormatOptions:  #95 (line in Coconut source)
    """
    setWidth :: Maybe Int -> FormatOptions -> FormatOptions
    -- how wide a line can be before long scalars go on in the next one, or Nothing for no limit
    """  #99 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(width=width)  #100 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setWidth)  #95 (line in Coconut source)


@_coconut_tco  #103 (line in Coconut source)
def setTagRendering(tags: _coconut.typing.Callable[[Event], TagRender], options: FormatOptions) -> FormatOptions:  #103 (line in Coconut source)
    """
    setTagRendering :: (Event -> TagRender) -> FormatOptions -> FormatOptions
    -- which tags to write: renderScalarTags, renderAllTags, renderNoTags, renderUriTags, or your own
    """  #107 (line in Coconut source)
    return _coconut_tail_call_of(options._replace)(tags=tags)  #108 (line in Coconut source)


# An emitter's states get each event with the one after it, since a collection
#  is written differently if it's empty.

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setTagRendering)  #103 (line in Coconut source)


if TYPE_CHECKING:  #114 (line in Coconut source)
    _State = _coconut.TypeAliasType("_State", '_coconut.typing.Callable[[_Emitter, Event, _coconut.typing.Optional[Event]], _Emitter]')  # type: _coconut.typing.TypeAlias  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    _State = _coconut_type_alias('_State', '_coconut.typing.Callable[[_Emitter, Event, _coconut.typing.Optional[Event]], _Emitter]', _coconut.globals())  #114 (line in Coconut source)



class _Emitter(_coconut.typing.NamedTuple("_Emitter", [("options", 'FormatOptions'), ("width", 'float'), ("written", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, str])]'), ("column", 'int'), ("spaced", 'bool'), ("indented", 'bool'), ("open_ended", 'bool'), ("indent", 'int'), ("indents", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]'), ("state", '_State'), ("after", '_coconut.typing.Optional[(_coconut.typing.Tuple[_State, T.Any])]'), ("flow", 'int'), ("in_mapping", 'bool'), ("simple_key", 'bool')])):  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    """What's written so far, and what's expected next."""  #133 (line in Coconut source)


    __slots__ = ()  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    _coconut_is_data = True  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    __match_args__ = ('options', 'width', 'written', 'column', 'spaced', 'indented', 'open_ended', 'indent', 'indents', 'state', 'after', 'flow', 'in_mapping', 'simple_key')  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    def __eq__(self, other):  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    def __hash__(self):  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    if not TYPE_CHECKING:  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        options: FormatOptions  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        width: float  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        written: _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, str])]  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        column: int  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        spaced: bool  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        indented: bool  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        open_ended: bool  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        indent: int  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        indents: _coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        state: _State  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        after: _coconut.typing.Optional[(_coconut.typing.Tuple[_State, T.Any])]  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        flow: int  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        in_mapping: bool  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        simple_key: bool  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, width, written, column, spaced, indented, open_ended, indent, indents, state, after, flow, in_mapping, simple_key,) = _coconut.data_field_getters(14)  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'width', 'written', 'column', 'spaced', 'indented', 'open_ended', 'indent', 'indents', 'state', 'after', 'flow', 'in_mapping', 'simple_key'))  # how many flow collections this is in  # whether what's written last could go on after the document's end  # whether there's only indentation and dashes on this line so far  # whether the last thing written was a space, or needs none after it  # the pieces so far, the last on the outside  #117 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def _put(e: _Emitter, text: str) -> _Emitter:  #136 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(written=(e.written, text), column=e.column + len(text))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #136 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _break_line(e: _Emitter, char: str="\n") -> _Emitter:  #140 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(written=(e.written, char), column=0)  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break_line)  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def _write_indent(e: _Emitter) -> _Emitter:  #143 (line in Coconut source)
    """Goes to the start of a line, if this isn't one already."""  #144 (line in Coconut source)
    indent = max(e.indent, 0)  #145 (line in Coconut source)
    fresh = e.indented and (e.column < indent or e.column == indent and e.spaced)  #146 (line in Coconut source)
    line = e if fresh else _break_line(e)  #147 (line in Coconut source)
    return _coconut_tail_call_of(_put(line, " " * (indent - line.column))._replace)(spaced=True, indented=True)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_indent)  #143 (line in Coconut source)


@_coconut_tco  #151 (line in Coconut source)
def _indicate(  #151 (line in Coconut source)
    e: _Emitter, indicator: str, space: bool=True, spaced: bool=False, indented: bool=False  #152 (line in Coconut source)
    ) -> _Emitter:  #153 (line in Coconut source)
    """Writes an indicator, after a space if it needs one."""  #154 (line in Coconut source)
    text = " " + indicator if space and not e.spaced else indicator  #155 (line in Coconut source)
    return _coconut_tail_call_of(_put(e, text)._replace)(spaced=spaced, indented=e.indented and indented)  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indicate)  #151 (line in Coconut source)


@_coconut_tco  #159 (line in Coconut source)
def _increase_indent(e: _Emitter, flow: bool, indentless: bool=False) -> _Emitter:  #159 (line in Coconut source)
    indent = (2 if flow else 0) if e.indent < 0 else e.indent if indentless else e.indent + 2  #160 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(indent=indent, indents=(e.indent, e.indents))  #161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_increase_indent)  #159 (line in Coconut source)


@_coconut_tco  #164 (line in Coconut source)
def _decrease_indent(e: _Emitter) -> _Emitter:  #164 (line in Coconut source)
    _coconut_case_match_to_0 = e.indents  #165 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #166 (line in Coconut source)
    if TYPE_CHECKING:  #166 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #166 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #166 (line in Coconut source)
        _coconut_case_match_check_0 = True  #166 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
        return e  #167 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #168 (line in Coconut source)
            _coconut_match_set_name_indent = _coconut_sentinel  #168 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #168 (line in Coconut source)
            indent = _coconut_sentinel  #168 (line in Coconut source)
            rest = _coconut_sentinel  #168 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #168 (line in Coconut source)
            _coconut_match_set_name_indent = _coconut_case_match_to_0[0]  #168 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #168 (line in Coconut source)
            _coconut_case_match_check_0 = True  #168 (line in Coconut source)
        if _coconut_case_match_check_0:  #168 (line in Coconut source)
            indent = _coconut_match_set_name_indent  #168 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #168 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #168 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (indent, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #168 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #168 (line in Coconut source)
            return _coconut_tail_call_of(e._replace)(indent=indent, indents=rest)  #169 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #165 (line in Coconut source)
        if TYPE_CHECKING:  #165 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #165 (line in Coconut source)
            if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #165 (line in Coconut source)
                _coconut.match_already_handled()  #165 (line in Coconut source)
            else:  #165 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #165 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #165 (line in Coconut source)
            try: assert e.indents is not None  #165 (line in Coconut source)
            finally: pass  #165 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decrease_indent)  #164 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _go_on(e: _Emitter) -> _Emitter:  #172 (line in Coconut source)
    """What's expected after the node that ends here."""  #173 (line in Coconut source)
    _coconut_case_match_to_1 = e.after  #174 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #175 (line in Coconut source)
    if TYPE_CHECKING:  #175 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #175 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #175 (line in Coconut source)
        _coconut_case_match_check_1 = True  #175 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #175 (line in Coconut source)
        return e  #176 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #177 (line in Coconut source)
        if TYPE_CHECKING:  #177 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #177 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_sentinel  #177 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #177 (line in Coconut source)
            state = _coconut_sentinel  #177 (line in Coconut source)
            rest = _coconut_sentinel  #177 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #177 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_case_match_to_1[0]  #177 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #177 (line in Coconut source)
            _coconut_case_match_check_1 = True  #177 (line in Coconut source)
        if _coconut_case_match_check_1:  #177 (line in Coconut source)
            state = _coconut_match_set_name_state  #177 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #177 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #177 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (state, rest):\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #177 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #177 (line in Coconut source)
            return _coconut_tail_call_of(e._replace)(state=state, after=rest)  #178 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #174 (line in Coconut source)
        if TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #174 (line in Coconut source)
            if _coconut_case_match_to_1 is None or _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 2:  #174 (line in Coconut source)
                _coconut.match_already_handled()  #174 (line in Coconut source)
            else:  #174 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #174 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #174 (line in Coconut source)
            try: assert e.after is not None  #174 (line in Coconut source)
            finally: pass  #174 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #172 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def _unexpected(what: str) -> YamlException:  #181 (line in Coconut source)
    return _coconut_tail_call_of(YamlException)("expected " + what)  #181 (line in Coconut source)


# Streams and documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unexpected)  #181 (line in Coconut source)


@_coconut_tco  #187 (line in Coconut source)
def _stream_start(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #187 (line in Coconut source)
    if event != EventStreamStart():  #188 (line in Coconut source)
        raise _unexpected("STREAM-START")  #189 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(state=_first_document)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_start)  #187 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def _first_document(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #193 (line in Coconut source)
    """The first document doesn't get a ---."""  #194 (line in Coconut source)
    if event == EventDocumentStart():  #195 (line in Coconut source)
        return _coconut_tail_call_of(e._replace)(state=_document_content)  #196 (line in Coconut source)
    return _coconut_tail_call_of(_stream_end)(e, event)  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_document)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _document_start(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #200 (line in Coconut source)
    if event == EventDocumentStart():  #201 (line in Coconut source)
        return _coconut_tail_call_of(_indicate(_write_indent(e), "---")._replace)(state=_document_content, open_ended=False)  #202 (line in Coconut source)
    return _coconut_tail_call_of(_stream_end)(e, event)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_start)  #200 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _stream_end(e: _Emitter, event: Event) -> _Emitter:  #206 (line in Coconut source)
    if event != EventStreamEnd():  #207 (line in Coconut source)
        raise _unexpected("DOCUMENT-START or STREAM-END")  #208 (line in Coconut source)
    ended = _write_indent(_indicate(e, "...")) if e.open_ended else e  #209 (line in Coconut source)
    return _coconut_tail_call_of(ended._replace)(state=_nothing)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_end)  #206 (line in Coconut source)


def _nothing(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #213 (line in Coconut source)
    raise _unexpected("nothing after STREAM-END")  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing)  #213 (line in Coconut source)


@_coconut_tco  #217 (line in Coconut source)
def _document_content(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #217 (line in Coconut source)
    return _coconut_tail_call_of(_node)(e, event, following, _document_end)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_content)  #217 (line in Coconut source)


@_coconut_tco  #221 (line in Coconut source)
def _document_end(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #221 (line in Coconut source)
    if event != EventDocumentEnd():  #222 (line in Coconut source)
        raise _unexpected("DOCUMENT-END")  #223 (line in Coconut source)
    return _coconut_tail_call_of(_write_indent(e)._replace)(state=_document_start)  #224 (line in Coconut source)


# Nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_end)  #221 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _node(  #230 (line in Coconut source)
    e: _Emitter, event: Event, following: _coconut.typing.Optional[Event], after: _State, in_mapping: bool=False, simple_key: bool=False  #231 (line in Coconut source)
    ) -> _Emitter:  #232 (line in Coconut source)
    """Writes a node, or the start of it, before what comes after it."""  #233 (line in Coconut source)
    here = e._replace(after=(after, e.after), in_mapping=in_mapping, simple_key=simple_key)  #234 (line in Coconut source)
    _coconut_case_match_to_2 = event  #235 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #236 (line in Coconut source)
    if TYPE_CHECKING:  #236 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #236 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #236 (line in Coconut source)
        name = _coconut_sentinel  #236 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, EventAlias):  #236 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #236 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #236 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_13[0]  #236 (line in Coconut source)
            _coconut_case_match_check_2 = True  #236 (line in Coconut source)
    if _coconut_case_match_check_2:  #236 (line in Coconut source)
        name = _coconut_match_set_name_name  #236 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #236 (line in Coconut source)
        alias = _indicate(here, "*" + name)  #237 (line in Coconut source)
# a : right after the name would be a part of it
        return _coconut_tail_call_of(_go_on)(_put(alias, " ") if simple_key else alias)  #239 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #240 (line in Coconut source)
        if TYPE_CHECKING:  #240 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #240 (line in Coconut source)
            try: assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventAlias, 1)[0] or EventAlias)  #240 (line in Coconut source)
            finally: pass  #240 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, EventScalar):  #240 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #240 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #240 (line in Coconut source)
                _coconut_case_match_check_2 = True  #240 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #240 (line in Coconut source)
            if TYPE_CHECKING:  #240 (line in Coconut source)
                try: assert _coconut.isinstance(event, EventScalar)  #240 (line in Coconut source)
                finally: pass  #240 (line in Coconut source)
            return _coconut_tail_call_of(_scalar)(here, T.cast(EventScalar, event))  #241 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING:  #242 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #242 (line in Coconut source)
            try: assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventScalar, 4)[0] or EventScalar)  #242 (line in Coconut source)
            finally: pass  #242 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_sentinel  #242 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_sentinel  #242 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut_sentinel  #242 (line in Coconut source)
            tag = _coconut_sentinel  #242 (line in Coconut source)
            style = _coconut_sentinel  #242 (line in Coconut source)
            anchor = _coconut_sentinel  #242 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, EventSequenceStart):  #242 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #242 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #242 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_15[0]  #242 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_15[1]  #242 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_15[2]  #242 (line in Coconut source)
                _coconut_case_match_check_2 = True  #242 (line in Coconut source)
        if _coconut_case_match_check_2:  #242 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #242 (line in Coconut source)
            style = _coconut_match_set_name_style  #242 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #242 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                try: assert _coconut.isinstance(event, EventSequenceStart)  #242 (line in Coconut source)
                finally: pass  #242 (line in Coconut source)
            flows = here.flow > 0 or style == FlowSequence() or following == EventSequenceEnd()  #243 (line in Coconut source)
            return _coconut_tail_call_of(_properties(here, anchor, _shown_tag(e, event, tag))._replace)(  #244 (line in Coconut source)
                state=_flow_sequence_start if flows else _block_sequence_start)  #245 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #247 (line in Coconut source)
        if TYPE_CHECKING:  #247 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #247 (line in Coconut source)
            try: assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventSequenceStart, 3)[0] or EventSequenceStart)  #247 (line in Coconut source)
            finally: pass  #247 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_style = _coconut_sentinel  #247 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut_sentinel  #247 (line in Coconut source)
            tag = _coconut_sentinel  #247 (line in Coconut source)
            style = _coconut_sentinel  #247 (line in Coconut source)
            anchor = _coconut_sentinel  #247 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, EventMappingStart):  #247 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #247 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #247 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_16[0]  #247 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_16[1]  #247 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_16[2]  #247 (line in Coconut source)
                _coconut_case_match_check_2 = True  #247 (line in Coconut source)
        if _coconut_case_match_check_2:  #247 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #247 (line in Coconut source)
            style = _coconut_match_set_name_style  #247 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #247 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #247 (line in Coconut source)
            if TYPE_CHECKING:  #247 (line in Coconut source)
                try: assert _coconut.isinstance(event, EventMappingStart)  #247 (line in Coconut source)
                finally: pass  #247 (line in Coconut source)
            in_flow = here.flow > 0 or style == FlowMapping() or following == EventMappingEnd()  #248 (line in Coconut source)
            return _coconut_tail_call_of(_properties(here, anchor, _shown_tag(e, event, tag))._replace)(  #249 (line in Coconut source)
                state=_flow_mapping_start if in_flow else _block_mapping_start)  #250 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #252 (line in Coconut source)
        raise _unexpected("SCALAR, SEQUENCE-START, MAPPING-START, or ALIAS")  #253 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #230 (line in Coconut source)


@_coconut_tco  #256 (line in Coconut source)
def _properties(e: _Emitter, anchor: Maybe[str], tag: str) -> _Emitter:  #256 (line in Coconut source)
    anchored = _indicate(e, "&" + anchor.x) if (isinstance)(anchor, Just) else e  #257 (line in Coconut source)
    if tag:  #258 (line in Coconut source)
        return _coconut_tail_call_of(_indicate)(anchored, tag)  #258 (line in Coconut source)
    return anchored  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_properties)  #256 (line in Coconut source)


_not_in_tag = _re.compile(r"[^-0-9A-Za-z_;/?:@&=+$,.~*'()\[\]]")  #261 (line in Coconut source)


def _shown_tag(e: _Emitter, event: Event, tag: Tag) -> str:  #264 (line in Coconut source)
    """A tag as it's written, or an empty string for one that isn't."""  #265 (line in Coconut source)
    uri = _uri(tag)  #266 (line in Coconut source)
    if not uri or e.options.tags(event) == Implicit():  #267 (line in Coconut source)
        return ""  #268 (line in Coconut source)
    if uri.startswith("!") and len(uri) > 1:  #269 (line in Coconut source)
        return "!" + _escaped_uri(uri[1:])  #270 (line in Coconut source)
    if uri.startswith("tag:yaml.org,2002:") and len(uri) > 18:  #271 (line in Coconut source)
        return "!!" + _escaped_uri(uri[18:])  #272 (line in Coconut source)
    return f"!<{_escaped_uri(uri)}>"  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_tag)  #264 (line in Coconut source)


@_coconut_tco  #276 (line in Coconut source)
def _escaped_uri(uri: str) -> str:  #276 (line in Coconut source)
    return _coconut_tail_call_of(_not_in_tag.sub)((lambda m: "".join((f"%{byte:02X}" for byte in m.group().encode()))), uri)  #277 (line in Coconut source)


# Collections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped_uri)  #276 (line in Coconut source)


@_coconut_tco  #283 (line in Coconut source)
def _open(e: _Emitter, bracket: str) -> _Emitter:  #283 (line in Coconut source)
    return _coconut_tail_call_of(_increase_indent(_indicate(e, bracket, spaced=True), True)._replace)(flow=e.flow + 1)  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #283 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def _close(e: _Emitter, bracket: str) -> _Emitter:  #287 (line in Coconut source)
    return _coconut_tail_call_of(_go_on)(_indicate(_decrease_indent(e)._replace(flow=e.flow - 1), bracket, space=False))  #288 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #287 (line in Coconut source)


@_coconut_tco  #291 (line in Coconut source)
def _next_in_flow(e: _Emitter, comma: bool) -> _Emitter:  #291 (line in Coconut source)
    after = _indicate(e, ",", space=False) if comma else e  #292 (line in Coconut source)
    if after.column > e.width:  #293 (line in Coconut source)
        return _coconut_tail_call_of(_write_indent)(after)  #293 (line in Coconut source)
    return after  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_in_flow)  #291 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _flow_sequence_start(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #296 (line in Coconut source)
    return _coconut_tail_call_of(_flow_item)(_open(e, "["), event, following, False)  #297 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_sequence_start)  #296 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def _flow_item(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event], comma: bool=True) -> _Emitter:  #300 (line in Coconut source)
    if event == EventSequenceEnd():  #301 (line in Coconut source)
        return _coconut_tail_call_of(_close)(e, "]")  #302 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_next_in_flow(e, comma), event, following, _flow_item)  #303 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_item)  #300 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _flow_mapping_start(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #306 (line in Coconut source)
    return _coconut_tail_call_of(_flow_key)(_open(e, "{"), event, following, False)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_mapping_start)  #306 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _flow_key(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event], comma: bool=True) -> _Emitter:  #310 (line in Coconut source)
    if event == EventMappingEnd():  #311 (line in Coconut source)
        return _coconut_tail_call_of(_close)(e, "}")  #312 (line in Coconut source)
    here = _next_in_flow(e, comma)  #313 (line in Coconut source)
    if _is_simple_key(here, event, following):  #314 (line in Coconut source)
        return _coconut_tail_call_of(_node)(here, event, following, _flow_simple_value, True, True)  #315 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(here, "?"), event, following, _flow_value, True)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_key)  #310 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _flow_simple_value(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #319 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(e, ":", space=False), event, following, _flow_key, True)  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_simple_value)  #319 (line in Coconut source)


@_coconut_tco  #323 (line in Coconut source)
def _flow_value(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #323 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(_next_in_flow(e, False), ":"), event, following, _flow_key, True)  #324 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_value)  #323 (line in Coconut source)


@_coconut_tco  #327 (line in Coconut source)
def _block_sequence_start(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #327 (line in Coconut source)
    """The dashes of a mapping's value go right under its key."""  #328 (line in Coconut source)
    return _coconut_tail_call_of(_block_item)(_increase_indent(e, False, e.in_mapping and not e.indented), event, following)  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_sequence_start)  #327 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _block_item(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #332 (line in Coconut source)
    if event == EventSequenceEnd():  #333 (line in Coconut source)
        return _coconut_tail_call_of(_go_on)(_decrease_indent(e))  #334 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(_write_indent(e), "-", indented=True), event, following, _block_item)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_item)  #332 (line in Coconut source)


@_coconut_tco  #338 (line in Coconut source)
def _block_mapping_start(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #338 (line in Coconut source)
    return _coconut_tail_call_of(_block_key)(_increase_indent(e, False), event, following)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_mapping_start)  #338 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def _block_key(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #342 (line in Coconut source)
    if event == EventMappingEnd():  #343 (line in Coconut source)
        return _coconut_tail_call_of(_go_on)(_decrease_indent(e))  #344 (line in Coconut source)
    here = _write_indent(e)  #345 (line in Coconut source)
    if _is_simple_key(here, event, following):  #346 (line in Coconut source)
        return _coconut_tail_call_of(_node)(here, event, following, _block_simple_value, True, True)  #347 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(here, "?", indented=True), event, following, _block_value, True)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_key)  #342 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def _block_simple_value(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #351 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(e, ":", space=False), event, following, _block_key, True)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_simple_value)  #351 (line in Coconut source)


@_coconut_tco  #355 (line in Coconut source)
def _block_value(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #355 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(_write_indent(e), ":", indented=True), event, following, _block_key, True)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_value)  #355 (line in Coconut source)


def _is_simple_key(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> bool:  #359 (line in Coconut source)
    """Whether a key is short and on one line, so that it needs no ? before it."""  #360 (line in Coconut source)
    _coconut_case_match_to_3 = event  #361 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #362 (line in Coconut source)
    if TYPE_CHECKING:  #362 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #362 (line in Coconut source)
        _coconut_match_set_name_name = _coconut_sentinel  #362 (line in Coconut source)
        name = _coconut_sentinel  #362 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, EventAlias):  #362 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_3, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #362 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_17[0]  #362 (line in Coconut source)
            _coconut_case_match_check_3 = True  #362 (line in Coconut source)
    if _coconut_case_match_check_3:  #362 (line in Coconut source)
        name = _coconut_match_set_name_name  #362 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #362 (line in Coconut source)
        return len(name) <= 128  #363 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #364 (line in Coconut source)
        if TYPE_CHECKING:  #364 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #364 (line in Coconut source)
            try: assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventAlias, 1)[0] or EventAlias)  #364 (line in Coconut source)
            finally: pass  #364 (line in Coconut source)
            _coconut_match_set_name_text = _coconut_sentinel  #364 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_sentinel  #364 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut_sentinel  #364 (line in Coconut source)
            text = _coconut_sentinel  #364 (line in Coconut source)
            tag = _coconut_sentinel  #364 (line in Coconut source)
            anchor = _coconut_sentinel  #364 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, EventScalar):  #364 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #364 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #364 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_18[0]  #364 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_18[1]  #364 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_18[3]  #364 (line in Coconut source)
                _coconut_case_match_check_3 = True  #364 (line in Coconut source)
        if _coconut_case_match_check_3:  #364 (line in Coconut source)
            text = _coconut_match_set_name_text  #364 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #364 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #364 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #364 (line in Coconut source)
            if TYPE_CHECKING:  #364 (line in Coconut source)
                try: assert _coconut.isinstance(event, EventScalar)  #364 (line in Coconut source)
                finally: pass  #364 (line in Coconut source)
            return _break.search(text) is None and _length(e, event, tag, anchor) + len(text.encode()) <= 128  #365 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #366 (line in Coconut source)
            try: assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventScalar, 4)[0] or EventScalar)  #366 (line in Coconut source)
            finally: pass  #366 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_sentinel  #366 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut_sentinel  #366 (line in Coconut source)
            tag = _coconut_sentinel  #366 (line in Coconut source)
            anchor = _coconut_sentinel  #366 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, EventSequenceStart):  #366 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #366 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #366 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_19[0]  #366 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_19[2]  #366 (line in Coconut source)
                _coconut_case_match_check_3 = True  #366 (line in Coconut source)
        if _coconut_case_match_check_3:  #366 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #366 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #366 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #366 (line in Coconut source)
            if TYPE_CHECKING:  #366 (line in Coconut source)
                try: assert _coconut.isinstance(event, EventSequenceStart)  #366 (line in Coconut source)
                finally: pass  #366 (line in Coconut source)
            return following == EventSequenceEnd() and _length(e, event, tag, anchor) <= 128  #367 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #368 (line in Coconut source)
        if TYPE_CHECKING:  #368 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #368 (line in Coconut source)
            try: assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventSequenceStart, 3)[0] or EventSequenceStart)  #368 (line in Coconut source)
            finally: pass  #368 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut_sentinel  #368 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut_sentinel  #368 (line in Coconut source)
            tag = _coconut_sentinel  #368 (line in Coconut source)
            anchor = _coconut_sentinel  #368 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, EventMappingStart):  #368 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_3, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #368 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #368 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_20[0]  #368 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_20[2]  #368 (line in Coconut source)
                _coconut_case_match_check_3 = True  #368 (line in Coconut source)
        if _coconut_case_match_check_3:  #368 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #368 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #368 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #368 (line in Coconut source)
            if TYPE_CHECKING:  #368 (line in Coconut source)
                try: assert _coconut.isinstance(event, EventMappingStart)  #368 (line in Coconut source)
                finally: pass  #368 (line in Coconut source)
            return following == EventMappingEnd() and _length(e, event, tag, anchor) <= 128  #369 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #370 (line in Coconut source)
        return False  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_simple_key)  #359 (line in Coconut source)


def _length(e: _Emitter, event: Event, tag: Tag, anchor: Maybe[str]) -> int:  #374 (line in Coconut source)
    return len(_shown_tag(e, event, tag)) + (len(anchor.x) if (isinstance)(anchor, Just) else 0)  #375 (line in Coconut source)


# Scalars:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #374 (line in Coconut source)


_BLANK = r"[ \t\n\u2028\u2029\0]"  #380 (line in Coconut source)
_break = _re.compile(r"[\n\u2028\u2029]")  #381 (line in Coconut source)
_breaks = _re.compile(r"([\n\u2028\u2029]+)")  #382 (line in Coconut source)
_unprintable = _re.compile(r"[^\n\x20-\x7e\xa0-\ud7ff\ue000-\ufefe\uff00-\ufffd\U00010000-\U0010ffff]")  #383 (line in Coconut source)
_outer_space = _re.compile(r"\A[ \n\u2028\u2029]|[ \n\u2028\u2029]\Z")  #384 (line in Coconut source)
_looks_like_yaml = _re.compile(  #385 (line in Coconut source)
    r"\A(?:---|\.\.\.|[#,\[\]{}&*!|>'%@`" + '"' + fr"]|[-?](?={_BLANK}|\Z))|:(?={_BLANK}|\Z)|(?<={_BLANK})#")  #386 (line in Coconut source)
_looks_like_flow = _re.compile(r"[,?\[\]{}:]")  #388 (line in Coconut source)
_space_then_break = _re.compile(r" [\n\u2028\u2029]")  #389 (line in Coconut source)
_break_then_space = _re.compile(r"[\n\u2028\u2029] ")  #390 (line in Coconut source)


@_coconut_tco  #393 (line in Coconut source)
def _style(e: _Emitter, text: str, wanted: Style) -> Style:  #393 (line in Coconut source)
    """How to write a scalar, as wanted if its text can be written like that."""  #394 (line in Coconut source)
    never = _unprintable.search(text) or _space_then_break.search(text)  #395 (line in Coconut source)
    quoted = DoubleQuoted() if never or _break_then_space.search(text) else SingleQuoted()  #396 (line in Coconut source)
    _coconut_case_match_to_4 = wanted  #397 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #398 (line in Coconut source)
    if TYPE_CHECKING:  #398 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #398 (line in Coconut source)
    _coconut_case_match_check_4 = True  #398 (line in Coconut source)
    if _coconut_case_match_check_4:  #398 (line in Coconut source)
        _coconut_case_match_check_4 = False  #398 (line in Coconut source)
        if not _coconut_case_match_check_4:  #398 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Literal):  #398 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_4, Literal, 'Literal', 0)  # type: _coconut_matched_fields  #398 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #398 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #398 (line in Coconut source)

        if not _coconut_case_match_check_4:  #398 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Folded):  #398 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_4, Folded, 'Folded', 0)  # type: _coconut_matched_fields  #398 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #398 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #398 (line in Coconut source)


    if _coconut_case_match_check_4 is True:  #398 (line in Coconut source)
        if TYPE_CHECKING:  #398 (line in Coconut source)
            try: assert _coconut.isinstance(wanted, (Literal, Folded))  #398 (line in Coconut source)
            finally: pass  #398 (line in Coconut source)
        if never or not text or text.endswith(" ") or e.flow > 0 or e.simple_key:  #399 (line in Coconut source)
            return _coconut_tail_call_of(DoubleQuoted)()  #399 (line in Coconut source)
        return wanted  #399 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #400 (line in Coconut source)
        if TYPE_CHECKING:  #400 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #400 (line in Coconut source)
            try: assert not _coconut.isinstance(wanted, (_coconut.unhandled_data_type(Literal, 0)[0] or Literal, _coconut.unhandled_data_type(Folded, 0)[0] or Folded))  #400 (line in Coconut source)
            finally: pass  #400 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, DoubleQuoted):  #400 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_4, DoubleQuoted, 'DoubleQuoted', 0)  # type: _coconut_matched_fields  #400 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #400 (line in Coconut source)
                _coconut_case_match_check_4 = True  #400 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #400 (line in Coconut source)
            if TYPE_CHECKING:  #400 (line in Coconut source)
                try: assert _coconut.isinstance(wanted, DoubleQuoted)  #400 (line in Coconut source)
                finally: pass  #400 (line in Coconut source)
            return wanted  #401 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #402 (line in Coconut source)
        if TYPE_CHECKING:  #402 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #402 (line in Coconut source)
        _coconut_case_match_check_4 = True  #402 (line in Coconut source)
        if _coconut_case_match_check_4 and not (e.simple_key and _break.search(text)):  #402 (line in Coconut source)
            _coconut_case_match_check_4 = False  #402 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #402 (line in Coconut source)
            if TYPE_CHECKING:  #402 (line in Coconut source)
                assert e.simple_key and _break.search(text)  #402 (line in Coconut source)
            return _coconut_tail_call_of(DoubleQuoted)()  #403 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #404 (line in Coconut source)
        if TYPE_CHECKING:  #404 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #404 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, SingleQuoted):  #404 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_4, SingleQuoted, 'SingleQuoted', 0)  # type: _coconut_matched_fields  #404 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #404 (line in Coconut source)
                _coconut_case_match_check_4 = True  #404 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #404 (line in Coconut source)
            return quoted  #405 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #406 (line in Coconut source)
        if TYPE_CHECKING:  #406 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #406 (line in Coconut source)
        _coconut_case_match_check_4 = True  #406 (line in Coconut source)
        if _coconut_case_match_check_4 and not (not text):  #406 (line in Coconut source)
            _coconut_case_match_check_4 = False  #406 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #406 (line in Coconut source)
            if TYPE_CHECKING:  #406 (line in Coconut source)
                assert not text  #406 (line in Coconut source)
            if e.flow > 0 or e.simple_key:  #407 (line in Coconut source)
                return _coconut_tail_call_of(SingleQuoted)()  #407 (line in Coconut source)
            return _coconut_tail_call_of(Plain)()  #407 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #408 (line in Coconut source)
        unsafe = (  #409 (line in Coconut source)
            never  #410 (line in Coconut source)
            or _break.search(text)  #411 (line in Coconut source)
            or _outer_space.search(text)  #412 (line in Coconut source)
            or _looks_like_yaml.search(text)  #413 (line in Coconut source)
            or e.flow > 0 and _looks_like_flow.search(text))  #414 (line in Coconut source)
        if unsafe:  #416 (line in Coconut source)
            return quoted  #416 (line in Coconut source)
        return _coconut_tail_call_of(Plain)()  #416 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #393 (line in Coconut source)


@_coconut_tco  #419 (line in Coconut source)
def _scalar(e: _Emitter, event: EventScalar) -> _Emitter:  #419 (line in Coconut source)
    shown = "" if event.style == PlainNoTag() else _shown_tag(e, event, event.tag)  #420 (line in Coconut source)
    here = _increase_indent(_properties(e, event.anchor, shown), True)  #421 (line in Coconut source)
    return _coconut_tail_call_of(_go_on)(_decrease_indent(_write(here, event.text, _style(e, event.text, event.style))))  #422 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scalar)  #419 (line in Coconut source)


@_coconut_tco  #425 (line in Coconut source)
def _write(e: _Emitter, text: str, style: Style) -> _Emitter:  #425 (line in Coconut source)
    _coconut_case_match_to_5 = style  #426 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #427 (line in Coconut source)
    if TYPE_CHECKING:  #427 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #427 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, SingleQuoted):  #427 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_5, SingleQuoted, 'SingleQuoted', 0)  # type: _coconut_matched_fields  #427 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #427 (line in Coconut source)
            _coconut_case_match_check_5 = True  #427 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #427 (line in Coconut source)
        return _coconut_tail_call_of(_indicate)(_in_lines(_indicate(e, "'"), text.replace("'", "''"), True), "'", space=False)  #428 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #429 (line in Coconut source)
        if TYPE_CHECKING:  #429 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #429 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, DoubleQuoted):  #429 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_5, DoubleQuoted, 'DoubleQuoted', 0)  # type: _coconut_matched_fields  #429 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #429 (line in Coconut source)
                _coconut_case_match_check_5 = True  #429 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #429 (line in Coconut source)
            escaped = _special.sub((lambda m: _escape(m.group())), text)  #430 (line in Coconut source)
            return _coconut_tail_call_of(_indicate)(_fold(_indicate(e, '"'), escaped, _runs_of_spaces, "\\"), '"', space=False)  #431 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #432 (line in Coconut source)
        if TYPE_CHECKING:  #432 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #432 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Literal):  #432 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_5, Literal, 'Literal', 0)  # type: _coconut_matched_fields  #432 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #432 (line in Coconut source)
                _coconut_case_match_check_5 = True  #432 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #432 (line in Coconut source)
            return _coconut_tail_call_of((_in_lines))(_in_block(e, "|", text), text, False)  #433 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #434 (line in Coconut source)
        if TYPE_CHECKING:  #434 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #434 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Folded):  #434 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, Folded, 'Folded', 0)  # type: _coconut_matched_fields  #434 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #434 (line in Coconut source)
                _coconut_case_match_check_5 = True  #434 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #434 (line in Coconut source)
            return _coconut_tail_call_of((_folded_lines))(_in_block(e, ">", text), text)  #435 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #436 (line in Coconut source)
        spaced = e if e.spaced or not text else _put(e, " ")  #437 (line in Coconut source)
        return _coconut_tail_call_of(_fold(spaced, text, _single_spaces)._replace)(spaced=False, indented=False)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #425 (line in Coconut source)


_single_spaces = _re.compile(r"(?<=[^ ]) (?=[^ ])")  #441 (line in Coconut source)
_runs_of_spaces = _re.compile(r"(?<=[^ ]) (?=.)")  #442 (line in Coconut source)


@_coconut_tco  #445 (line in Coconut source)
def _fold(e: _Emitter, text: str, spaces: _re.Pattern[str], escape: str="") -> _Emitter:  #445 (line in Coconut source)
    """
    Writes text without line breaks, going on in the next line at one of these
    spaces if it gets too long, unless it's a key.
    """  #449 (line in Coconut source)
    if e.simple_key or e.column + len(text) <= e.width:  #450 (line in Coconut source)
        return _coconut_tail_call_of(_put)(e, text)  #451 (line in Coconut source)
    return reduce(_coconut_partial(_word, escape), spaces.split(text), e._replace(spaced=True))  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold)  #445 (line in Coconut source)


@_coconut_tco  #455 (line in Coconut source)
def _word(escape: str, e: _Emitter, word: str) -> _Emitter:  #455 (line in Coconut source)
# spaced until the first word is written, which goes right here
    if e.spaced:  #457 (line in Coconut source)
        return _coconut_tail_call_of(_put(e, word)._replace)(spaced=False, indented=False)  #458 (line in Coconut source)
    if e.column <= e.width:  #459 (line in Coconut source)
        return _coconut_tail_call_of(_put)(e, " " + word)  #460 (line in Coconut source)
    line = _write_indent(e)  #461 (line in Coconut source)
    return _coconut_tail_call_of(_put(line, escape + word if word.startswith(" ") else word)._replace)(spaced=False, indented=False)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #455 (line in Coconut source)


@_coconut_tco  #465 (line in Coconut source)
def _in_lines(e: _Emitter, text: str, quoted: bool) -> _Emitter:  #465 (line in Coconut source)
    """
    Writes each line of the text in a line, indented. In quotes, a line break
    needs another one before it, since one on its own is a space.
    """  #469 (line in Coconut source)
    first, *rest = _breaks.split(text)  #470 (line in Coconut source)
    start = _in_line(e if quoted else _write_indent(e), first, quoted) if first else e  #471 (line in Coconut source)
    ended = reduce(_coconut_partial(_next_line, quoted), zip(rest[::2], rest[1::2]), start)  #472 (line in Coconut source)
    if quoted and rest and not rest[-1]:  #473 (line in Coconut source)
        return _coconut_tail_call_of(_write_indent)(ended)  #473 (line in Coconut source)
    return ended  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_lines)  #465 (line in Coconut source)


@_coconut_tco  #476 (line in Coconut source)
def _in_line(e: _Emitter, line: str, folds: bool) -> _Emitter:  #476 (line in Coconut source)
    return _coconut_tail_call_of((_fold(e, line, _single_spaces) if folds else _put(e, line))._replace)(spaced=False, indented=False)  #477 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_line)  #476 (line in Coconut source)


@_coconut_tco  #480 (line in Coconut source)
def _next_line(quoted: bool, e: _Emitter, line: (_coconut.typing.Tuple[str, str])) -> _Emitter:  #480 (line in Coconut source)
    breaks, text = line  #481 (line in Coconut source)
    doubled = _break_line(e) if quoted and breaks[0] == "\n" else e  #482 (line in Coconut source)
    start = reduce(_break_line, breaks, doubled)._replace(indented=True, spaced=True)  #483 (line in Coconut source)
    if text:  #484 (line in Coconut source)
        return _coconut_tail_call_of(_in_line)(_write_indent(start), text, quoted)  #484 (line in Coconut source)
    return start  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_line)  #480 (line in Coconut source)


@_coconut_tco  #487 (line in Coconut source)
def _in_block(e: _Emitter, indicator: str, text: str) -> _Emitter:  #487 (line in Coconut source)
    """Writes what comes before the lines of a block scalar."""  #488 (line in Coconut source)
    indentation = "2" if text[0] in " \n\u2028\u2029" else ""  #489 (line in Coconut source)
    stripped = _breaks.sub("", text[-2:])  #490 (line in Coconut source)
    chomping = "-" if text[-1] not in "\n\u2028\u2029" else "+" if not stripped else ""  #491 (line in Coconut source)
    start = _break_line(_indicate(e, indicator + indentation + chomping))  #492 (line in Coconut source)
    return _coconut_tail_call_of(start._replace)(indented=True, spaced=True, open_ended=chomping == "+")  #493 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_block)  #487 (line in Coconut source)


def _folded_lines(e: _Emitter, text: str) -> _Emitter:  #496 (line in Coconut source)
    """
    Writes the lines of a folded scalar. A line break needs another one before
    it, except next to a line that starts with a space, which isn't folded.
    """  #500 (line in Coconut source)
    first, *rest = _breaks.split(text)  #501 (line in Coconut source)
    start = _folded_line(_write_indent(e), first) if first else e  #502 (line in Coconut source)
    lines = [first, *rest[1::2]]  #503 (line in Coconut source)
    return reduce(_next_folded, zip(lines, rest[::2], lines[1:]), start)  #504 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded_lines)  #496 (line in Coconut source)


@_coconut_tco  #507 (line in Coconut source)
def _folded_line(e: _Emitter, line: str) -> _Emitter:  #507 (line in Coconut source)
    return _coconut_tail_call_of(_in_line)(e, line, not line.startswith((" ", "\t")))  #507 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded_line)  #507 (line in Coconut source)


@_coconut_tco  #510 (line in Coconut source)
def _next_folded(e: _Emitter, line: (_coconut.typing.Tuple[str, str, str])) -> _Emitter:  #510 (line in Coconut source)
    before, breaks, text = line  #511 (line in Coconut source)
    folds = before and text and breaks[0] == "\n" and before[0] not in " \t" and text[0] not in " \t"  #512 (line in Coconut source)
    start = reduce(_break_line, breaks, _break_line(e) if folds else e)._replace(indented=True, spaced=True)  #513 (line in Coconut source)
    if text:  #514 (line in Coconut source)
        return _coconut_tail_call_of(_folded_line)(_write_indent(start), text)  #514 (line in Coconut source)
    return start  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_folded)  #510 (line in Coconut source)


_special = _re.compile(_unprintable.pattern + r'|[\n"\\\u2028\u2029]')  #517 (line in Coconut source)

_ESCAPES = frozendict({  #519 (line in Coconut source)
    "\0": "0",  #520 (line in Coconut source)
    "\a": "a",  #521 (line in Coconut source)
    "\b": "b",  #522 (line in Coconut source)
    "\t": "t",  #523 (line in Coconut source)
    "\n": "n",  #524 (line in Coconut source)
    "\v": "v",  #525 (line in Coconut source)
    "\f": "f",  #526 (line in Coconut source)
    "\r": "r",  #527 (line in Coconut source)
    "\x1b": "e",  #528 (line in Coconut source)
    '"': '"',  #529 (line in Coconut source)
    "\\": "\\",  #530 (line in Coconut source)
    "\x85": "N",  #531 (line in Coconut source)
    "\u2028": "L",  #532 (line in Coconut source)
    "\u2029": "P"})  #533 (line in Coconut source)


if TYPE_CHECKING:  #537 (line in Coconut source)
    def _escape(char: str) -> str:  #537 (line in Coconut source)

        if char in _ESCAPES:  #539 (line in Coconut source)
            return "\\" + _ESCAPES[char]  #539 (line in Coconut source)
        if ord(char) <= 0xFF:  #540 (line in Coconut source)
            return f"\\x{ord(char):02X}"  #540 (line in Coconut source)
        if ord(char) <= 0xFFFF:  #541 (line in Coconut source)
            return f"\\u{ord(char):04X}"  #541 (line in Coconut source)
        return f"\\U{ord(char):08X}"  #542 (line in Coconut source)


# Running it:


else:  #537 (line in Coconut source)
    @_coconut_match_params('0 char', {"char": 'str', "return": 'str'})  #537 (line in Coconut source)
    def _escape(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #537 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #537 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #537 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #537 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #537 (line in Coconut source)
        if not _coconut_match_check_2:  #539 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #539 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("char" in _coconut_match_kwargs)):  #539 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("char")  #539 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_29  #539 (line in Coconut source)
                if not _coconut_match_kwargs:  #539 (line in Coconut source)
                    _coconut_match_check_2 = True  #539 (line in Coconut source)
            if _coconut_match_check_2:  #539 (line in Coconut source)
                char = _coconut_match_set_name_char  #539 (line in Coconut source)
                if char in _ESCAPES:  #539 (line in Coconut source)

                    return "\\" + _ESCAPES[char]  #539 (line in Coconut source)
                else:  #539 (line in Coconut source)
                    _coconut_match_check_2 = False  #539 (line in Coconut source)

        if not _coconut_match_check_2:  #540 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #540 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("char" in _coconut_match_kwargs)):  #540 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("char")  #540 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_30  #540 (line in Coconut source)
                if not _coconut_match_kwargs:  #540 (line in Coconut source)
                    _coconut_match_check_2 = True  #540 (line in Coconut source)
            if _coconut_match_check_2:  #540 (line in Coconut source)
                char = _coconut_match_set_name_char  #540 (line in Coconut source)
                if ord(char) <= 0xFF:  #540 (line in Coconut source)

                    return f"\\x{ord(char):02X}"  #540 (line in Coconut source)
                else:  #540 (line in Coconut source)
                    _coconut_match_check_2 = False  #540 (line in Coconut source)

        if not _coconut_match_check_2:  #541 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #541 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("char" in _coconut_match_kwargs)):  #541 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("char")  #541 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_31  #541 (line in Coconut source)
                if not _coconut_match_kwargs:  #541 (line in Coconut source)
                    _coconut_match_check_2 = True  #541 (line in Coconut source)
            if _coconut_match_check_2:  #541 (line in Coconut source)
                char = _coconut_match_set_name_char  #541 (line in Coconut source)
                if ord(char) <= 0xFFFF:  #541 (line in Coconut source)

                    return f"\\u{ord(char):04X}"  #541 (line in Coconut source)
                else:  #541 (line in Coconut source)
                    _coconut_match_check_2 = False  #541 (line in Coconut source)

        if not _coconut_match_check_2:  #542 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #542 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("char" in _coconut_match_kwargs)):  #542 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("char")  #542 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_32  #542 (line in Coconut source)
                if not _coconut_match_kwargs:  #542 (line in Coconut source)
                    _coconut_match_check_2 = True  #542 (line in Coconut source)
            if _coconut_match_check_2:  #542 (line in Coconut source)
                char = _coconut_match_set_name_char  #542 (line in Coconut source)

                return f"\\U{ord(char):08X}"  #542 (line in Coconut source)






        if _coconut_match_check_2 is False:  #537 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _escape:', _coconut_match_args, _coconut_match_kwargs)  #537 (line in Coconut source)




def emit(options: FormatOptions, events: _coconut.typing.Iterable[Event]) -> str:  #548 (line in Coconut source)
    """The text of a document with these events."""  #549 (line in Coconut source)
    given = list(events)  #550 (line in Coconut source)
    end = reduce(_step, zip(given, [*given[1:], None]), _start(options))  #551 (line in Coconut source)
    pieces = list(unfold((lambda written: None if written is None else (written[1], written[0])), end.written))  #552 (line in Coconut source)
    return "".join(reversed(pieces))  #553 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emit)  #548 (line in Coconut source)


@_coconut_tco  #556 (line in Coconut source)
def _step(e: _Emitter, events: (_coconut.typing.Tuple[Event, _coconut.typing.Optional[Event]])) -> _Emitter:  #556 (line in Coconut source)
    return _coconut_tail_call_of(e.state)(e, *events)  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #556 (line in Coconut source)


if TYPE_CHECKING:  #559 (line in Coconut source)
    def _limit(width: Maybe[int]) -> float:  #559 (line in Coconut source)
        """The width that lines are broken at."""  #559 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #562 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #563 (line in Coconut source)
        if _coconut.isinstance(width, Just):  #562 (line in Coconut source)
            _coconut_case_n_0 = _coconut.fields_of(Just)(width)[0]  #562 (line in Coconut source)
            if 0 <= _coconut_case_n_0 <= 4:  #562 (line in Coconut source)
                return 80  #562 (line in Coconut source)
        if _coconut.isinstance(width, Just):  #563 (line in Coconut source)
            _coconut_case_n_1 = _coconut.fields_of(Just)(width)[0]  #563 (line in Coconut source)
            if _coconut_case_n_1 > 4:  #563 (line in Coconut source)
                return _coconut_case_n_1  #563 (line in Coconut source)
        return float("inf")  #564 (line in Coconut source)


else:  #559 (line in Coconut source)
    @_coconut_match_params('1 width', {"width": 'Maybe[int]', "return": 'float'})  #559 (line in Coconut source)
    def _limit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #559 (line in Coconut source)
        """The width that lines are broken at."""  #559 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #559 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #559 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #559 (line in Coconut source)
        if not _coconut_match_check_3:  #562 (line in Coconut source)
            if _coconut_match_args_len == 1:  #562 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[0]  #562 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_33, Just):  #562 (line in Coconut source)
                    _coconut_match_temp_34 = _coconut_match_fields(_coconut_match_temp_33, Just, 'Just', 1)  # type: _coconut_matched_fields  #562 (line in Coconut source)
                    if _coconut_match_temp_34 is not None:  #562 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_34[0]  #562 (line in Coconut source)
                        if not _coconut_match_kwargs:  #562 (line in Coconut source)
                            _coconut_match_check_3 = True  #562 (line in Coconut source)
            if _coconut_match_check_3:  #562 (line in Coconut source)
                n = _coconut_match_set_name_n  #562 (line in Coconut source)
                if 0 <= n <= 4:  #562 (line in Coconut source)

                    return 80  #562 (line in Coconut source)
                else:  #562 (line in Coconut source)
                    _coconut_match_check_3 = False  #562 (line in Coconut source)

        if not _coconut_match_check_3:  #563 (line in Coconut source)
            if _coconut_match_args_len == 1:  #563 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #563 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_35, Just):  #563 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1)  # type: _coconut_matched_fields  #563 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #563 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_36[0]  #563 (line in Coconut source)
                        if not _coconut_match_kwargs:  #563 (line in Coconut source)
                            _coconut_match_check_3 = True  #563 (line in Coconut source)
            if _coconut_match_check_3:  #563 (line in Coconut source)
                n = _coconut_match_set_name_n  #563 (line in Coconut source)
                if n > 4:  #563 (line in Coconut source)

                    return n  #563 (line in Coconut source)
                else:  #563 (line in Coconut source)
                    _coconut_match_check_3 = False  #563 (line in Coconut source)

        if not _coconut_match_check_3:  #564 (line in Coconut source)
            if _coconut_match_args_len == 1:  #564 (line in Coconut source)
                if not _coconut_match_kwargs:  #564 (line in Coconut source)
                    _coconut_match_check_3 = True  #564 (line in Coconut source)
            if _coconut_match_check_3:  #564 (line in Coconut source)

                return float("inf")  #564 (line in Coconut source)



        if _coconut_match_check_3 is False:  #559 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limit:', _coconut_match_args, _coconut_match_kwargs)  #559 (line in Coconut source)




def _start(options: FormatOptions) -> _Emitter:  #567 (line in Coconut source)
    return _Emitter(  #568 (line in Coconut source)
        options, _limit(options.width), None, 0, True, True, False, -1, None, _stream_start, None, 0, False, False)  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #567 (line in Coconut source)


__all__ = [  #573 (line in Coconut source)
    "TagRender",  #574 (line in Coconut source)
    "Explicit",  #575 (line in Coconut source)
    "Implicit",  #576 (line in Coconut source)
    "FormatOptions",  #577 (line in Coconut source)
    "defaultFormatOptions",  #578 (line in Coconut source)
    "setWidth",  #579 (line in Coconut source)
    "setTagRendering",  #580 (line in Coconut source)
    "renderScalarTags",  #581 (line in Coconut source)
    "renderAllTags",  #582 (line in Coconut source)
    "renderNoTags",  #583 (line in Coconut source)
    "renderUriTags",  #584 (line in Coconut source)
    "emit"]  #585 (line in Coconut source)
