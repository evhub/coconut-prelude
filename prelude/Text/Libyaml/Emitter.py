#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf6e1688f

# Compiled with Coconut version 3.4.0-post_dev141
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



import re as _re  #9 (line in Coconut source)
if TYPE_CHECKING:  #10 (line in Coconut source)
    import typing as T  #10 (line in Coconut source)
else:  #10 (line in Coconut source)
    try:  #10 (line in Coconut source)
        T = _coconut.typing  #10 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #10 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #10 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_TagRender = _coconut.class_named(_coconut_py_str('TagRender'))(_coconut_union_TagRender)  #41 (line in Coconut source)
class Explicit(_coconut_union_TagRender, _coconut.collections.namedtuple("Explicit", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)



if TYPE_CHECKING:  #41 (line in Coconut source)
    TagRender: _coconut.typing.TypeAlias = Explicit | Implicit  #41 (line in Coconut source)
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
            raise _coconut_FunctionMatchError('case def renderScalarTags', _coconut_match_args, _coconut_match_kwargs)  #49 (line in Coconut source)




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
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(EventScalar)(event))[1]  #79 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, UriTag)  #79 (line in Coconut source)
            return Explicit()  #79 (line in Coconut source)
        if _coconut.isinstance(event, EventSequenceStart) and _coconut.bool():  #80 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(EventSequenceStart)(event))[0]  #80 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, UriTag)  #80 (line in Coconut source)
            return Explicit()  #80 (line in Coconut source)
        if _coconut.isinstance(event, EventMappingStart) and _coconut.bool():  #81 (line in Coconut source)
            _coconut_case_item_2 = _coconut.data_fields_tuple(_coconut.fields_of(EventMappingStart)(event))[0]  #81 (line in Coconut source)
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
        if not TYPE_CHECKING:  #73 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_sentinel  #73 (line in Coconut source)
        if not _coconut_match_check_1:  #79 (line in Coconut source)
            if _coconut_match_args_len == 1:  #79 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #79 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, EventScalar if TYPE_CHECKING or _coconut_type(EventScalar) is _coconut_type else _coconut_checkable(EventScalar)):  #79 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #79 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3[1]  #79 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_4, UriTag if TYPE_CHECKING or _coconut_type(UriTag) is _coconut_type else _coconut_checkable(UriTag)):  #79 (line in Coconut source)
                            _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, UriTag, 'UriTag', 1)  # type: _coconut_matched_fields  #79 (line in Coconut source)
                            if _coconut_match_temp_5 is not None:  #79 (line in Coconut source)
                                if not _coconut_match_kwargs:  #79 (line in Coconut source)
                                    _coconut_match_check_1 = True  #79 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #79 (line in Coconut source)
                                _coconut_match_check_1 = None  #79 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_4, UriTag, 'UriTag', 1, ())  #79 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #79 (line in Coconut source)
                        _coconut_match_check_1 = None  #79 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, EventScalar, 'EventScalar', 4, ())  #79 (line in Coconut source)
            if _coconut_match_check_1:  #79 (line in Coconut source)

                return Explicit()  #79 (line in Coconut source)

        if not _coconut_match_check_1:  #80 (line in Coconut source)
            if _coconut_match_args_len == 1:  #80 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #80 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, EventSequenceStart if TYPE_CHECKING or _coconut_type(EventSequenceStart) is _coconut_type else _coconut_checkable(EventSequenceStart)):  #80 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #80 (line in Coconut source)
                        _coconut_match_temp_8 = _coconut_match_temp_7[0]  #80 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_8, UriTag if TYPE_CHECKING or _coconut_type(UriTag) is _coconut_type else _coconut_checkable(UriTag)):  #80 (line in Coconut source)
                            _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_8, UriTag, 'UriTag', 1)  # type: _coconut_matched_fields  #80 (line in Coconut source)
                            if _coconut_match_temp_1 is not None:  #80 (line in Coconut source)
                                if not _coconut_match_kwargs:  #80 (line in Coconut source)
                                    _coconut_match_check_1 = True  #80 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #80 (line in Coconut source)
                                _coconut_match_check_1 = None  #80 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_8, UriTag, 'UriTag', 1, ())  #80 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #80 (line in Coconut source)
                        _coconut_match_check_1 = None  #80 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, EventSequenceStart, 'EventSequenceStart', 3, ())  #80 (line in Coconut source)
            if _coconut_match_check_1:  #80 (line in Coconut source)

                return Explicit()  #80 (line in Coconut source)

        if not _coconut_match_check_1:  #81 (line in Coconut source)
            if _coconut_match_args_len == 1:  #81 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #81 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, EventMappingStart if TYPE_CHECKING or _coconut_type(EventMappingStart) is _coconut_type else _coconut_checkable(EventMappingStart)):  #81 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #81 (line in Coconut source)
                        _coconut_match_temp_11 = _coconut_match_temp_10[0]  #81 (line in Coconut source)
                        if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_11 or _coconut.isinstance(_coconut_match_temp_11, UriTag if TYPE_CHECKING or _coconut_type(UriTag) is _coconut_type else _coconut_checkable(UriTag))):  #81 (line in Coconut source)
                            _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, UriTag, 'UriTag', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_11 else _coconut_match_temp_11  # type: _coconut_matched_fields  #81 (line in Coconut source)
                            if _coconut_match_temp_12 is not None:  #81 (line in Coconut source)
                                if not _coconut_match_kwargs:  #81 (line in Coconut source)
                                    _coconut_match_check_1 = True  #81 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #81 (line in Coconut source)
                                _coconut_match_check_1 = None  #81 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_11, UriTag, 'UriTag', 1, ())  #81 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #81 (line in Coconut source)
                        _coconut_match_check_1 = None  #81 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, EventMappingStart, 'EventMappingStart', 3, ())  #81 (line in Coconut source)
            if _coconut_match_check_1:  #81 (line in Coconut source)

                return Explicit()  #81 (line in Coconut source)

        if not _coconut_match_check_1:  #82 (line in Coconut source)
            if _coconut_match_args_len == 1:  #82 (line in Coconut source)
                if not _coconut_match_kwargs:  #82 (line in Coconut source)
                    _coconut_match_check_1 = True  #82 (line in Coconut source)
            if _coconut_match_check_1:  #82 (line in Coconut source)

                return Implicit()  #82 (line in Coconut source)



        if not _coconut_match_check_1:  #73 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderUriTags', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_0)  #73 (line in Coconut source)




class FormatOptions(_coconut.NamedTuple("FormatOptions", [("width", 'Maybe[int]'), ("tags", '_coconut.typing.Callable[[Event], TagRender]')])):  #85 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #85 (line in Coconut source)
    def __hash__(self):  #85 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #85 (line in Coconut source)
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



class _Emitter(_coconut.NamedTuple("_Emitter", [("options", 'FormatOptions'), ("width", 'float'), ("written", '_coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, str])]'), ("column", 'int'), ("spaced", 'bool'), ("indented", 'bool'), ("open_ended", 'bool'), ("indent", 'int'), ("indents", '_coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]'), ("state", '_State'), ("after", '_coconut.typing.Optional[(_coconut.typing.Tuple[_State, T.Any])]'), ("flow", 'int'), ("in_mapping", 'bool'), ("simple_key", 'bool')])):  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    """What's written so far, and what's expected next."""  #133 (line in Coconut source)


    __slots__ = ()  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    _coconut_is_data = True  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    __match_args__ = ('options', 'width', 'written', 'column', 'spaced', 'indented', 'open_ended', 'indent', 'indents', 'state', 'after', 'flow', 'in_mapping', 'simple_key')  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    def __eq__(self, other):  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    def __hash__(self):  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    if not TYPE_CHECKING:  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        options: FormatOptions  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        width: float  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        written: _coconut.typing.Optional[(_coconut.typing.Tuple[T.Any, str])]  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        column: int  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        spaced: bool  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        indented: bool  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        open_ended: bool  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        indent: int  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        indents: _coconut.typing.Optional[(_coconut.typing.Tuple[int, T.Any])]  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        state: _State  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        after: _coconut.typing.Optional[(_coconut.typing.Tuple[_State, T.Any])]  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        flow: int  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        in_mapping: bool  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        simple_key: bool  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (options, width, written, column, spaced, indented, open_ended, indent, indents, state, after, flow, in_mapping, simple_key,) = _coconut.data_field_getters(14)  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('options', 'width', 'written', 'column', 'spaced', 'indented', 'open_ended', 'indent', 'indents', 'state', 'after', 'flow', 'in_mapping', 'simple_key'))  # the pieces so far, the last on the outside  # whether the last thing written was a space, or needs none after it  # whether there's only indentation and dashes on this line so far  # whether what's written last could go on after the document's end  # how many flow collections this is in  #117 (line in Coconut source)

@_coconut_tco  #136 (line in Coconut source)
def _put(e: _Emitter, text: str) -> _Emitter:  #136 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(written=(e.written, text), column=e.column + len(text))  #137 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_put)  #136 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _break_line(e: _Emitter, char: str="\n") -> _Emitter:  #140 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(  #140 (line in Coconut source)
        written=(e.written, char), column=0)  #141 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_break_line)  #140 (line in Coconut source)


@_coconut_tco  #145 (line in Coconut source)
def _write_indent(e: _Emitter) -> _Emitter:  #145 (line in Coconut source)
    """Goes to the start of a line, if this isn't one already."""  #146 (line in Coconut source)
    indent = max(e.indent, 0)  #147 (line in Coconut source)
    fresh = e.indented and (e.column < indent or e.column == indent and e.spaced)  #148 (line in Coconut source)
    line = e if fresh else _break_line(e)  #149 (line in Coconut source)
    return _coconut_tail_call_of(_put(line, " " * (indent - line.column))._replace)(spaced=True, indented=True)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write_indent)  #145 (line in Coconut source)


@_coconut_tco  #153 (line in Coconut source)
def _indicate(  #153 (line in Coconut source)
    e: _Emitter,  #154 (line in Coconut source)
    indicator: str,  #155 (line in Coconut source)
    space: bool=True,  #156 (line in Coconut source)
    spaced: bool=False,  #157 (line in Coconut source)
    indented: bool=False  #158 (line in Coconut source)
    ) -> _Emitter:  #159 (line in Coconut source)
    """Writes an indicator, after a space if it needs one."""  #160 (line in Coconut source)
    text = " " + indicator if space and not e.spaced else indicator  #161 (line in Coconut source)
    return _coconut_tail_call_of(_put(e, text)._replace)(spaced=spaced, indented=e.indented and indented)  #162 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_indicate)  #153 (line in Coconut source)


@_coconut_tco  #165 (line in Coconut source)
def _increase_indent(e: _Emitter, flow: bool, indentless: bool=False) -> _Emitter:  #165 (line in Coconut source)
    indent = (  #166 (line in Coconut source)
        (2 if flow else 0) if e.indent < 0 else e.indent if indentless else e.indent + 2)  #167 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(indent=indent, indents=(e.indent, e.indents))  #169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_increase_indent)  #165 (line in Coconut source)


@_coconut_tco  #172 (line in Coconut source)
def _decrease_indent(e: _Emitter) -> _Emitter:  #172 (line in Coconut source)
    _coconut_case_match_to_0 = e.indents  #173 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #174 (line in Coconut source)
    if TYPE_CHECKING:  #174 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #174 (line in Coconut source)
    if _coconut_case_match_to_0 is None:  #174 (line in Coconut source)
        _coconut_case_match_check_0 = True  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #174 (line in Coconut source)
        return e  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING:  #176 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #176 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #176 (line in Coconut source)
            _coconut_match_set_name_indent = _coconut.unmatched  #176 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #176 (line in Coconut source)
            indent = _coconut.unmatched  #176 (line in Coconut source)
            rest = _coconut.unmatched  #176 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #176 (line in Coconut source)
            _coconut_match_set_name_indent = _coconut_case_match_to_0[0]  #176 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #176 (line in Coconut source)
            _coconut_case_match_check_0 = True  #176 (line in Coconut source)
        if _coconut_case_match_check_0:  #176 (line in Coconut source)
            indent = _coconut_match_set_name_indent  #176 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #176 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #176 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (indent, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #176 (line in Coconut source)
            return _coconut_tail_call_of(e._replace)(indent=indent, indents=rest)  #177 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #173 (line in Coconut source)
        if TYPE_CHECKING:  #173 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #173 (line in Coconut source)
            if _coconut_case_match_to_0 is None or _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #173 (line in Coconut source)
                _coconut.match_already_handled()  #173 (line in Coconut source)
            else:  #173 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #173 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #173 (line in Coconut source)
            assert e.indents is not None  #173 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decrease_indent)  #172 (line in Coconut source)


@_coconut_tco  #180 (line in Coconut source)
def _go_on(e: _Emitter) -> _Emitter:  #180 (line in Coconut source)
    """What's expected after the node that ends here."""  #181 (line in Coconut source)
    _coconut_case_match_to_1 = e.after  #182 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #183 (line in Coconut source)
    if TYPE_CHECKING:  #183 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #183 (line in Coconut source)
    if _coconut_case_match_to_1 is None:  #183 (line in Coconut source)
        _coconut_case_match_check_1 = True  #183 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #183 (line in Coconut source)
        return e  #184 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #185 (line in Coconut source)
        if TYPE_CHECKING:  #185 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #185 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_1,)))  #185 (line in Coconut source)
            _coconut_match_set_name_state = _coconut.unmatched  #185 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut.unmatched  #185 (line in Coconut source)
            state = _coconut.unmatched  #185 (line in Coconut source)
            rest = _coconut.unmatched  #185 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_1) == 2):  #185 (line in Coconut source)
            _coconut_match_set_name_state = _coconut_case_match_to_1[0]  #185 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_1[1]  #185 (line in Coconut source)
            _coconut_case_match_check_1 = True  #185 (line in Coconut source)
        if _coconut_case_match_check_1:  #185 (line in Coconut source)
            state = _coconut_match_set_name_state  #185 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #185 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_1, _coconut.str_like_types)):  #185 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (state, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #185 (line in Coconut source)
            return _coconut_tail_call_of(e._replace)(state=state, after=rest)  #186 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING:  #182 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #182 (line in Coconut source)
            if _coconut_case_match_to_1 is None or _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) and _coconut.len(_coconut_case_match_to_1) == 2:  #182 (line in Coconut source)
                _coconut.match_already_handled()  #182 (line in Coconut source)
            else:  #182 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_1, _coconut_case_match_to_1 if not _coconut.isinstance(_coconut_case_match_to_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #182 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #182 (line in Coconut source)
            assert e.after is not None  #182 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_go_on)  #180 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def _unexpected(what: str) -> YamlException:  #189 (line in Coconut source)
    return _coconut_tail_call_of(YamlException)("expected " + what)  #189 (line in Coconut source)


# Streams and documents:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unexpected)  #189 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def _stream_start(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #195 (line in Coconut source)
    if event != EventStreamStart():  #196 (line in Coconut source)
        raise _unexpected("STREAM-START")  #197 (line in Coconut source)
    return _coconut_tail_call_of(e._replace)(state=_first_document)  #198 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_start)  #195 (line in Coconut source)


@_coconut_tco  #201 (line in Coconut source)
def _first_document(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #201 (line in Coconut source)
    """The first document doesn't get a ---."""  #202 (line in Coconut source)
    if event == EventDocumentStart():  #203 (line in Coconut source)
        return _coconut_tail_call_of(e._replace)(state=_document_content)  #204 (line in Coconut source)
    return _coconut_tail_call_of(_stream_end)(e, event)  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_first_document)  #201 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def _document_start(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #208 (line in Coconut source)
    if event == EventDocumentStart():  #209 (line in Coconut source)
        return _coconut_tail_call_of(_indicate(_write_indent(e), "---")._replace)(  #210 (line in Coconut source)
            state=_document_content, open_ended=False)  #211 (line in Coconut source)
    return _coconut_tail_call_of(_stream_end)(e, event)  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_start)  #208 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _stream_end(e: _Emitter, event: Event) -> _Emitter:  #216 (line in Coconut source)
    if event != EventStreamEnd():  #217 (line in Coconut source)
        raise _unexpected("DOCUMENT-START or STREAM-END")  #218 (line in Coconut source)
    ended = _write_indent(_indicate(e, "...")) if e.open_ended else e  #219 (line in Coconut source)
    return _coconut_tail_call_of(ended._replace)(state=_nothing)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_end)  #216 (line in Coconut source)


def _nothing(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #223 (line in Coconut source)
    raise _unexpected("nothing after STREAM-END")  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_nothing)  #223 (line in Coconut source)


@_coconut_tco  #227 (line in Coconut source)
def _document_content(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #227 (line in Coconut source)
    return _coconut_tail_call_of(_node)(e, event, following, _document_end)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_content)  #227 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def _document_end(e: _Emitter, event: Event, _: _coconut.typing.Optional[Event]) -> _Emitter:  #231 (line in Coconut source)
    if event != EventDocumentEnd():  #232 (line in Coconut source)
        raise _unexpected("DOCUMENT-END")  #233 (line in Coconut source)
    return _coconut_tail_call_of(_write_indent(e)._replace)(state=_document_start)  #234 (line in Coconut source)


# Nodes:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_document_end)  #231 (line in Coconut source)


@_coconut_tco  #240 (line in Coconut source)
def _node(  #240 (line in Coconut source)
    e: _Emitter,  #241 (line in Coconut source)
    event: Event,  #242 (line in Coconut source)
    following: _coconut.typing.Optional[Event],  #243 (line in Coconut source)
    after: _State,  #244 (line in Coconut source)
    in_mapping: bool=False,  #245 (line in Coconut source)
    simple_key: bool=False  #246 (line in Coconut source)
    ) -> _Emitter:  #247 (line in Coconut source)
    """Writes a node, or the start of it, before what comes after it."""  #248 (line in Coconut source)
    here = e._replace(  #249 (line in Coconut source)
        after=(after, e.after), in_mapping=in_mapping, simple_key=simple_key)  #250 (line in Coconut source)
    _coconut_case_match_to_2 = event  #252 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #253 (line in Coconut source)
    if TYPE_CHECKING:  #253 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #253 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #253 (line in Coconut source)
        name = _coconut.unmatched  #253 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, EventAlias if TYPE_CHECKING or _coconut_type(EventAlias) is _coconut_type else _coconut_checkable(EventAlias)):  #253 (line in Coconut source)
        _coconut_match_temp_13 = _coconut_match_fields(_coconut_case_match_to_2, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        if _coconut_match_temp_13 is not None:  #253 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_13[0]  #253 (line in Coconut source)
            _coconut_case_match_check_2 = True  #253 (line in Coconut source)
    if _coconut_case_match_check_2:  #253 (line in Coconut source)
        name = _coconut_match_set_name_name  #253 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #253 (line in Coconut source)
        alias = _indicate(here, "*" + name)  #254 (line in Coconut source)
        # a : right after the name would be a part of it
        return _coconut_tail_call_of(_go_on)(_put(alias, " ") if simple_key else alias)  #256 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #257 (line in Coconut source)
        if TYPE_CHECKING:  #257 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #257 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventAlias, 1)[0] or EventAlias)  #257 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, EventScalar if TYPE_CHECKING or _coconut_type(EventScalar) is _coconut_type else _coconut_checkable(EventScalar)):  #257 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #257 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #257 (line in Coconut source)
                _coconut_case_match_check_2 = True  #257 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #257 (line in Coconut source)
            if TYPE_CHECKING:  #257 (line in Coconut source)
                assert _coconut.isinstance(event, EventScalar)  #257 (line in Coconut source)
            return _coconut_tail_call_of(_scalar)(here, T.cast(EventScalar, event))  #258 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #259 (line in Coconut source)
        if TYPE_CHECKING:  #259 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #259 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventScalar, 4)[0] or EventScalar)  #259 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut.unmatched  #259 (line in Coconut source)
            _coconut_match_set_name_style = _coconut.unmatched  #259 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut.unmatched  #259 (line in Coconut source)
            tag = _coconut.unmatched  #259 (line in Coconut source)
            style = _coconut.unmatched  #259 (line in Coconut source)
            anchor = _coconut.unmatched  #259 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, EventSequenceStart if TYPE_CHECKING or _coconut_type(EventSequenceStart) is _coconut_type else _coconut_checkable(EventSequenceStart)):  #259 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #259 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #259 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_15[0]  #259 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_15[1]  #259 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_15[2]  #259 (line in Coconut source)
                _coconut_case_match_check_2 = True  #259 (line in Coconut source)
        if _coconut_case_match_check_2:  #259 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #259 (line in Coconut source)
            style = _coconut_match_set_name_style  #259 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #259 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #259 (line in Coconut source)
            if TYPE_CHECKING:  #259 (line in Coconut source)
                assert _coconut.isinstance(event, EventSequenceStart)  #259 (line in Coconut source)
            flows = (  #260 (line in Coconut source)
                here.flow > 0  #261 (line in Coconut source)
                or style == FlowSequence()  #262 (line in Coconut source)
                or following == EventSequenceEnd())  #263 (line in Coconut source)
            return _coconut_tail_call_of(_properties(here, anchor, _shown_tag(e, event, tag))._replace)(  #265 (line in Coconut source)
                state=_flow_sequence_start if flows else _block_sequence_start)  #266 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #268 (line in Coconut source)
        if TYPE_CHECKING:  #268 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #268 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventSequenceStart, 3)[0] or EventSequenceStart)  #268 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut.unmatched  #268 (line in Coconut source)
            _coconut_match_set_name_style = _coconut.unmatched  #268 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut.unmatched  #268 (line in Coconut source)
            tag = _coconut.unmatched  #268 (line in Coconut source)
            style = _coconut.unmatched  #268 (line in Coconut source)
            anchor = _coconut.unmatched  #268 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, EventMappingStart if TYPE_CHECKING or _coconut_type(EventMappingStart) is _coconut_type else _coconut_checkable(EventMappingStart)):  #268 (line in Coconut source)
            _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_2, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #268 (line in Coconut source)
            if _coconut_match_temp_16 is not None:  #268 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_16[0]  #268 (line in Coconut source)
                _coconut_match_set_name_style = _coconut_match_temp_16[1]  #268 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_16[2]  #268 (line in Coconut source)
                _coconut_case_match_check_2 = True  #268 (line in Coconut source)
        if _coconut_case_match_check_2:  #268 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #268 (line in Coconut source)
            style = _coconut_match_set_name_style  #268 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #268 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #268 (line in Coconut source)
            if TYPE_CHECKING:  #268 (line in Coconut source)
                assert _coconut.isinstance(event, EventMappingStart)  #268 (line in Coconut source)
            in_flow = (  #269 (line in Coconut source)
                here.flow > 0 or style == FlowMapping() or following == EventMappingEnd())  #270 (line in Coconut source)
            return _coconut_tail_call_of(_properties(here, anchor, _shown_tag(e, event, tag))._replace)(  #272 (line in Coconut source)
                state=_flow_mapping_start if in_flow else _block_mapping_start)  #273 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #275 (line in Coconut source)
        raise _unexpected("SCALAR, SEQUENCE-START, MAPPING-START, or ALIAS")  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_node)  #240 (line in Coconut source)


@_coconut_tco  #279 (line in Coconut source)
def _properties(e: _Emitter, anchor: Maybe[str], tag: str) -> _Emitter:  #279 (line in Coconut source)
    anchored = _indicate(e, "&" + anchor.x) if (isinstance)(anchor, Just) else e  #280 (line in Coconut source)
    if tag:  #281 (line in Coconut source)
        return _coconut_tail_call_of(_indicate)(anchored, tag)  #281 (line in Coconut source)
    return anchored  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_properties)  #279 (line in Coconut source)


_not_in_tag = _re.compile(r"[^-0-9A-Za-z_;/?:@&=+$,.~*'()\[\]]")  #284 (line in Coconut source)


def _shown_tag(e: _Emitter, event: Event, tag: Tag) -> str:  #287 (line in Coconut source)
    """A tag as it's written, or an empty string for one that isn't."""  #288 (line in Coconut source)
    uri = _uri(tag)  #289 (line in Coconut source)
    if not uri or e.options.tags(event) == Implicit():  #290 (line in Coconut source)
        return ""  #291 (line in Coconut source)
    if uri.startswith("!") and len(uri) > 1:  #292 (line in Coconut source)
        return "!" + _escaped_uri(uri[1:])  #293 (line in Coconut source)
    if uri.startswith("tag:yaml.org,2002:") and len(uri) > 18:  #294 (line in Coconut source)
        return "!!" + _escaped_uri(uri[18:])  #295 (line in Coconut source)
    return f"!<{_escaped_uri(uri)}>"  #296 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_shown_tag)  #287 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _escaped_uri(uri: str) -> str:  #299 (line in Coconut source)
    return _coconut_tail_call_of(_not_in_tag.sub)((lambda m: "".join([f"%{byte:02X}" for byte in m.group().encode()])), uri)  #300 (line in Coconut source)


# Collections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_escaped_uri)  #299 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _open(e: _Emitter, bracket: str) -> _Emitter:  #306 (line in Coconut source)
    return _coconut_tail_call_of(_increase_indent(_indicate(e, bracket, spaced=True), True)._replace)(flow=e.flow + 1)  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_open)  #306 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _close(e: _Emitter, bracket: str) -> _Emitter:  #310 (line in Coconut source)
    return _coconut_tail_call_of(_go_on)(  #311 (line in Coconut source)
        _indicate(_decrease_indent(e)._replace(flow=e.flow - 1), bracket, space=False))  #312 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_close)  #310 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _next_in_flow(e: _Emitter, comma: bool) -> _Emitter:  #316 (line in Coconut source)
    after = _indicate(e, ",", space=False) if comma else e  #317 (line in Coconut source)
    if after.column > e.width:  #318 (line in Coconut source)
        return _coconut_tail_call_of(_write_indent)(after)  #318 (line in Coconut source)
    return after  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_in_flow)  #316 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def _flow_sequence_start(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #321 (line in Coconut source)
    return _coconut_tail_call_of(_flow_item)(_open(e, "["), event, following, False)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_sequence_start)  #321 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def _flow_item(  #325 (line in Coconut source)
    e: _Emitter,  #326 (line in Coconut source)
    event: Event,  #327 (line in Coconut source)
    following: _coconut.typing.Optional[Event],  #328 (line in Coconut source)
    comma: bool=True  #329 (line in Coconut source)
    ) -> _Emitter:  #330 (line in Coconut source)
    if event == EventSequenceEnd():  #331 (line in Coconut source)
        return _coconut_tail_call_of(_close)(e, "]")  #332 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_next_in_flow(e, comma), event, following, _flow_item)  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_item)  #325 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def _flow_mapping_start(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #336 (line in Coconut source)
    return _coconut_tail_call_of(_flow_key)(_open(e, "{"), event, following, False)  #337 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_mapping_start)  #336 (line in Coconut source)


@_coconut_tco  #340 (line in Coconut source)
def _flow_key(  #340 (line in Coconut source)
    e: _Emitter,  #341 (line in Coconut source)
    event: Event,  #342 (line in Coconut source)
    following: _coconut.typing.Optional[Event],  #343 (line in Coconut source)
    comma: bool=True  #344 (line in Coconut source)
    ) -> _Emitter:  #345 (line in Coconut source)
    if event == EventMappingEnd():  #346 (line in Coconut source)
        return _coconut_tail_call_of(_close)(e, "}")  #347 (line in Coconut source)
    here = _next_in_flow(e, comma)  #348 (line in Coconut source)
    if _is_simple_key(here, event, following):  #349 (line in Coconut source)
        return _coconut_tail_call_of(_node)(here, event, following, _flow_simple_value, True, True)  #350 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(here, "?"), event, following, _flow_value, True)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_key)  #340 (line in Coconut source)


@_coconut_tco  #354 (line in Coconut source)
def _flow_simple_value(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #354 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(e, ":", space=False), event, following, _flow_key, True)  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_simple_value)  #354 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def _flow_value(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #358 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(_next_in_flow(e, False), ":"), event, following, _flow_key, True)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flow_value)  #358 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def _block_sequence_start(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #362 (line in Coconut source)
    """The dashes of a mapping's value go right under its key."""  #363 (line in Coconut source)
    return _coconut_tail_call_of(_block_item)(  #364 (line in Coconut source)
        _increase_indent(e, False, e.in_mapping and not e.indented), event, following)  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_sequence_start)  #362 (line in Coconut source)


@_coconut_tco  #369 (line in Coconut source)
def _block_item(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #369 (line in Coconut source)
    if event == EventSequenceEnd():  #370 (line in Coconut source)
        return _coconut_tail_call_of(_go_on)(_decrease_indent(e))  #371 (line in Coconut source)
    return _coconut_tail_call_of(_node)(  #372 (line in Coconut source)
        _indicate(_write_indent(e), "-", indented=True), event, following, _block_item)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_item)  #369 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def _block_mapping_start(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #377 (line in Coconut source)
    return _coconut_tail_call_of(_block_key)(_increase_indent(e, False), event, following)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_mapping_start)  #377 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def _block_key(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #381 (line in Coconut source)
    if event == EventMappingEnd():  #382 (line in Coconut source)
        return _coconut_tail_call_of(_go_on)(_decrease_indent(e))  #383 (line in Coconut source)
    here = _write_indent(e)  #384 (line in Coconut source)
    if _is_simple_key(here, event, following):  #385 (line in Coconut source)
        return _coconut_tail_call_of(_node)(here, event, following, _block_simple_value, True, True)  #386 (line in Coconut source)
    return _coconut_tail_call_of(_node)(  #387 (line in Coconut source)
        _indicate(here, "?", indented=True), event, following, _block_value, True)  #388 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_key)  #381 (line in Coconut source)


@_coconut_tco  #392 (line in Coconut source)
def _block_simple_value(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #392 (line in Coconut source)
    return _coconut_tail_call_of(_node)(_indicate(e, ":", space=False), event, following, _block_key, True)  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_simple_value)  #392 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def _block_value(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> _Emitter:  #396 (line in Coconut source)
    return _coconut_tail_call_of(_node)(  #397 (line in Coconut source)
        _indicate(_write_indent(e), ":", indented=True),  #398 (line in Coconut source)
        event,  #399 (line in Coconut source)
        following,  #400 (line in Coconut source)
        _block_key,  #401 (line in Coconut source)
        True)  #402 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_block_value)  #396 (line in Coconut source)


def _is_simple_key(e: _Emitter, event: Event, following: _coconut.typing.Optional[Event]) -> bool:  #406 (line in Coconut source)
    """Whether a key is short and on one line, so that it needs no ? before it."""  #407 (line in Coconut source)
    _coconut_case_match_to_3 = event  #408 (line in Coconut source)
    _coconut_case_match_check_3 = False  # type: _coconut.bool  #409 (line in Coconut source)
    if TYPE_CHECKING:  #409 (line in Coconut source)
        _coconut_case_match_to_3_orig = _coconut_case_match_to_3  #409 (line in Coconut source)
        _coconut_match_set_name_name = _coconut.unmatched  #409 (line in Coconut source)
        name = _coconut.unmatched  #409 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_3, EventAlias if TYPE_CHECKING or _coconut_type(EventAlias) is _coconut_type else _coconut_checkable(EventAlias)):  #409 (line in Coconut source)
        _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_3, EventAlias, 'EventAlias', 1)  # type: _coconut_matched_fields  #409 (line in Coconut source)
        if _coconut_match_temp_17 is not None:  #409 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_17[0]  #409 (line in Coconut source)
            _coconut_case_match_check_3 = True  #409 (line in Coconut source)
    if _coconut_case_match_check_3:  #409 (line in Coconut source)
        name = _coconut_match_set_name_name  #409 (line in Coconut source)
    if _coconut_case_match_check_3 is True:  #409 (line in Coconut source)
        return len(name) <= 128  #410 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #411 (line in Coconut source)
        if TYPE_CHECKING:  #411 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #411 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventAlias, 1)[0] or EventAlias)  #411 (line in Coconut source)
            _coconut_match_set_name_text = _coconut.unmatched  #411 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut.unmatched  #411 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut.unmatched  #411 (line in Coconut source)
            text = _coconut.unmatched  #411 (line in Coconut source)
            tag = _coconut.unmatched  #411 (line in Coconut source)
            anchor = _coconut.unmatched  #411 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, EventScalar if TYPE_CHECKING or _coconut_type(EventScalar) is _coconut_type else _coconut_checkable(EventScalar)):  #411 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_3, EventScalar, 'EventScalar', 4)  # type: _coconut_matched_fields  #411 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #411 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_match_temp_18[0]  #411 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_18[1]  #411 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_18[3]  #411 (line in Coconut source)
                _coconut_case_match_check_3 = True  #411 (line in Coconut source)
        if _coconut_case_match_check_3:  #411 (line in Coconut source)
            text = _coconut_match_set_name_text  #411 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #411 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #411 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #411 (line in Coconut source)
            if TYPE_CHECKING:  #411 (line in Coconut source)
                assert _coconut.isinstance(event, EventScalar)  #411 (line in Coconut source)
            return (  #412 (line in Coconut source)
                _break.search(text) is None  #413 (line in Coconut source)
                and _length(e, event, tag, anchor) + len(text.encode()) <= 128)  #414 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #416 (line in Coconut source)
        if TYPE_CHECKING:  #416 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #416 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventScalar, 4)[0] or EventScalar)  #416 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut.unmatched  #416 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut.unmatched  #416 (line in Coconut source)
            tag = _coconut.unmatched  #416 (line in Coconut source)
            anchor = _coconut.unmatched  #416 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, EventSequenceStart if TYPE_CHECKING or _coconut_type(EventSequenceStart) is _coconut_type else _coconut_checkable(EventSequenceStart)):  #416 (line in Coconut source)
            _coconut_match_temp_19 = _coconut_match_fields(_coconut_case_match_to_3, EventSequenceStart, 'EventSequenceStart', 3)  # type: _coconut_matched_fields  #416 (line in Coconut source)
            if _coconut_match_temp_19 is not None:  #416 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_19[0]  #416 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_19[2]  #416 (line in Coconut source)
                _coconut_case_match_check_3 = True  #416 (line in Coconut source)
        if _coconut_case_match_check_3:  #416 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #416 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #416 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #416 (line in Coconut source)
            if TYPE_CHECKING:  #416 (line in Coconut source)
                assert _coconut.isinstance(event, EventSequenceStart)  #416 (line in Coconut source)
            return (  #417 (line in Coconut source)
                following == EventSequenceEnd() and _length(e, event, tag, anchor) <= 128)  #418 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #420 (line in Coconut source)
        if TYPE_CHECKING:  #420 (line in Coconut source)
            _coconut_case_match_to_3 = _coconut_case_match_to_3_orig  #420 (line in Coconut source)
            assert not _coconut.isinstance(event, _coconut.unhandled_data_type(EventSequenceStart, 3)[0] or EventSequenceStart)  #420 (line in Coconut source)
            _coconut_match_set_name_tag = _coconut.unmatched  #420 (line in Coconut source)
            _coconut_match_set_name_anchor = _coconut.unmatched  #420 (line in Coconut source)
            tag = _coconut.unmatched  #420 (line in Coconut source)
            anchor = _coconut.unmatched  #420 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_3, EventMappingStart if TYPE_CHECKING or _coconut_type(EventMappingStart) is _coconut_type else _coconut_checkable(EventMappingStart)):  #420 (line in Coconut source)
            _coconut_match_temp_20 = _coconut_match_fields(_coconut_case_match_to_3, EventMappingStart, 'EventMappingStart', 3)  # type: _coconut_matched_fields  #420 (line in Coconut source)
            if _coconut_match_temp_20 is not None:  #420 (line in Coconut source)
                _coconut_match_set_name_tag = _coconut_match_temp_20[0]  #420 (line in Coconut source)
                _coconut_match_set_name_anchor = _coconut_match_temp_20[2]  #420 (line in Coconut source)
                _coconut_case_match_check_3 = True  #420 (line in Coconut source)
        if _coconut_case_match_check_3:  #420 (line in Coconut source)
            tag = _coconut_match_set_name_tag  #420 (line in Coconut source)
            anchor = _coconut_match_set_name_anchor  #420 (line in Coconut source)
        if _coconut_case_match_check_3 is True:  #420 (line in Coconut source)
            if TYPE_CHECKING:  #420 (line in Coconut source)
                assert _coconut.isinstance(event, EventMappingStart)  #420 (line in Coconut source)
            return (  #421 (line in Coconut source)
                following == EventMappingEnd() and _length(e, event, tag, anchor) <= 128)  #422 (line in Coconut source)
    if _coconut_case_match_check_3 is False:  #424 (line in Coconut source)
        return False  #425 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_simple_key)  #406 (line in Coconut source)


def _length(e: _Emitter, event: Event, tag: Tag, anchor: Maybe[str]) -> int:  #428 (line in Coconut source)
    return len(_shown_tag(e, event, tag)) + (len(anchor.x) if (isinstance)(anchor, Just) else 0)  #429 (line in Coconut source)


# Scalars:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_length)  #428 (line in Coconut source)


_BLANK = r"[ \t\n\u2028\u2029\0]"  #434 (line in Coconut source)
_break = _re.compile(r"[\n\u2028\u2029]")  #435 (line in Coconut source)
_breaks = _re.compile(r"([\n\u2028\u2029]+)")  #436 (line in Coconut source)
_unprintable = _re.compile(  #437 (line in Coconut source)
    r"[^\n\x20-\x7e\xa0-\ud7ff\ue000-\ufefe\uff00-\ufffd\U00010000-\U0010ffff]")  #438 (line in Coconut source)
_outer_space = _re.compile(r"\A[ \n\u2028\u2029]|[ \n\u2028\u2029]\Z")  #440 (line in Coconut source)
_looks_like_yaml = _re.compile(  #441 (line in Coconut source)
    r"\A(?:---|\.\.\.|[#,\[\]{}&*!|>'%@`"  #442 (line in Coconut source)
    + '"'  #443 (line in Coconut source)
    + fr"]|[-?](?={_BLANK}|\Z))|:(?={_BLANK}|\Z)|(?<={_BLANK})#")  #444 (line in Coconut source)
_looks_like_flow = _re.compile(r"[,?\[\]{}:]")  #446 (line in Coconut source)
_space_then_break = _re.compile(r" [\n\u2028\u2029]")  #447 (line in Coconut source)
_break_then_space = _re.compile(r"[\n\u2028\u2029] ")  #448 (line in Coconut source)


@_coconut_tco  #451 (line in Coconut source)
def _style(e: _Emitter, text: str, wanted: Style) -> Style:  #451 (line in Coconut source)
    """How to write a scalar, as wanted if its text can be written like that."""  #452 (line in Coconut source)
    never = _unprintable.search(text) or _space_then_break.search(text)  #453 (line in Coconut source)
    quoted = (  #454 (line in Coconut source)
        DoubleQuoted() if never or _break_then_space.search(text) else SingleQuoted())  #455 (line in Coconut source)
    _coconut_case_match_to_4 = wanted  #457 (line in Coconut source)
    _coconut_case_match_check_4 = False  # type: _coconut.bool  #458 (line in Coconut source)
    if TYPE_CHECKING:  #458 (line in Coconut source)
        _coconut_case_match_to_4_orig = _coconut_case_match_to_4  #458 (line in Coconut source)
    _coconut_case_match_check_4 = True  #458 (line in Coconut source)
    if _coconut_case_match_check_4:  #458 (line in Coconut source)
        _coconut_case_match_check_4 = False  #458 (line in Coconut source)
        if not _coconut_case_match_check_4:  #458 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Literal if TYPE_CHECKING or _coconut_type(Literal) is _coconut_type else _coconut_checkable(Literal)):  #458 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_fields(_coconut_case_match_to_4, Literal, 'Literal', 0)  # type: _coconut_matched_fields  #458 (line in Coconut source)
                if _coconut_match_temp_21 is not None:  #458 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #458 (line in Coconut source)

        if not _coconut_case_match_check_4:  #458 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_4, Folded if TYPE_CHECKING or _coconut_type(Folded) is _coconut_type else _coconut_checkable(Folded)):  #458 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_fields(_coconut_case_match_to_4, Folded, 'Folded', 0)  # type: _coconut_matched_fields  #458 (line in Coconut source)
                if _coconut_match_temp_22 is not None:  #458 (line in Coconut source)
                    _coconut_case_match_check_4 = True  #458 (line in Coconut source)

    if _coconut_case_match_check_4 is True:  #458 (line in Coconut source)
        if TYPE_CHECKING:  #458 (line in Coconut source)
            assert _coconut.isinstance(wanted, (Literal, Folded))  #458 (line in Coconut source)
        if never or not text or text.endswith(" ") or e.flow > 0 or e.simple_key:  #461 (line in Coconut source)
            return _coconut_tail_call_of(DoubleQuoted)()  #460 (line in Coconut source)
        return wanted  #462 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #464 (line in Coconut source)
        if TYPE_CHECKING:  #464 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #464 (line in Coconut source)
            assert not _coconut.isinstance(wanted, (_coconut.unhandled_data_type(Literal, 0)[0] or Literal, _coconut.unhandled_data_type(Folded, 0)[0] or Folded))  #464 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, DoubleQuoted if TYPE_CHECKING or _coconut_type(DoubleQuoted) is _coconut_type else _coconut_checkable(DoubleQuoted)):  #464 (line in Coconut source)
            _coconut_match_temp_23 = _coconut_match_fields(_coconut_case_match_to_4, DoubleQuoted, 'DoubleQuoted', 0)  # type: _coconut_matched_fields  #464 (line in Coconut source)
            if _coconut_match_temp_23 is not None:  #464 (line in Coconut source)
                _coconut_case_match_check_4 = True  #464 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #464 (line in Coconut source)
            if TYPE_CHECKING:  #464 (line in Coconut source)
                assert _coconut.isinstance(wanted, DoubleQuoted)  #464 (line in Coconut source)
            return wanted  #465 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #466 (line in Coconut source)
        if TYPE_CHECKING:  #466 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #466 (line in Coconut source)
        _coconut_case_match_check_4 = True  #466 (line in Coconut source)
        if _coconut_case_match_check_4 and not (e.simple_key and _break.search(text)):  #466 (line in Coconut source)
            _coconut_case_match_check_4 = False  #466 (line in Coconut source)

        if _coconut_case_match_check_4 is True:  #466 (line in Coconut source)
            if TYPE_CHECKING:  #466 (line in Coconut source)
                assert e.simple_key and _break.search(text)  #466 (line in Coconut source)
            return _coconut_tail_call_of(DoubleQuoted)()  #467 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #468 (line in Coconut source)
        if TYPE_CHECKING:  #468 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #468 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_4, SingleQuoted if TYPE_CHECKING or _coconut_type(SingleQuoted) is _coconut_type else _coconut_checkable(SingleQuoted)):  #468 (line in Coconut source)
            _coconut_match_temp_24 = _coconut_match_fields(_coconut_case_match_to_4, SingleQuoted, 'SingleQuoted', 0)  # type: _coconut_matched_fields  #468 (line in Coconut source)
            if _coconut_match_temp_24 is not None:  #468 (line in Coconut source)
                _coconut_case_match_check_4 = True  #468 (line in Coconut source)
        if _coconut_case_match_check_4 is True:  #468 (line in Coconut source)
            return quoted  #469 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #470 (line in Coconut source)
        if TYPE_CHECKING:  #470 (line in Coconut source)
            _coconut_case_match_to_4 = _coconut_case_match_to_4_orig  #470 (line in Coconut source)
        _coconut_case_match_check_4 = True  #470 (line in Coconut source)
        if _coconut_case_match_check_4 and not (not text):  #470 (line in Coconut source)
            _coconut_case_match_check_4 = False  #470 (line in Coconut source)

        if _coconut_case_match_check_4 is True:  #470 (line in Coconut source)
            if TYPE_CHECKING:  #470 (line in Coconut source)
                assert not text  #470 (line in Coconut source)
            if e.flow > 0 or e.simple_key:  #471 (line in Coconut source)
                return _coconut_tail_call_of(SingleQuoted)()  #471 (line in Coconut source)
            return _coconut_tail_call_of(Plain)()  #471 (line in Coconut source)
    if _coconut_case_match_check_4 is False:  #472 (line in Coconut source)
        unsafe = (  #473 (line in Coconut source)
            never  #474 (line in Coconut source)
            or _break.search(text)  #475 (line in Coconut source)
            or _outer_space.search(text)  #476 (line in Coconut source)
            or _looks_like_yaml.search(text)  #477 (line in Coconut source)
            or e.flow > 0 and _looks_like_flow.search(text))  #478 (line in Coconut source)
        if unsafe:  #480 (line in Coconut source)
            return quoted  #480 (line in Coconut source)
        return _coconut_tail_call_of(Plain)()  #480 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_style)  #451 (line in Coconut source)


@_coconut_tco  #483 (line in Coconut source)
def _scalar(e: _Emitter, event: EventScalar) -> _Emitter:  #483 (line in Coconut source)
    shown = "" if event.style == PlainNoTag() else _shown_tag(e, event, event.tag)  #484 (line in Coconut source)
    here = _increase_indent(_properties(e, event.anchor, shown), True)  #485 (line in Coconut source)
    return _coconut_tail_call_of(_go_on)(  #486 (line in Coconut source)
        _decrease_indent(_write(here, event.text, _style(e, event.text, event.style))))  #487 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_scalar)  #483 (line in Coconut source)


@_coconut_tco  #491 (line in Coconut source)
def _write(e: _Emitter, text: str, style: Style) -> _Emitter:  #491 (line in Coconut source)
    _coconut_case_match_to_5 = style  #492 (line in Coconut source)
    _coconut_case_match_check_5 = False  # type: _coconut.bool  #493 (line in Coconut source)
    if TYPE_CHECKING:  #493 (line in Coconut source)
        _coconut_case_match_to_5_orig = _coconut_case_match_to_5  #493 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_5, SingleQuoted if TYPE_CHECKING or _coconut_type(SingleQuoted) is _coconut_type else _coconut_checkable(SingleQuoted)):  #493 (line in Coconut source)
        _coconut_match_temp_25 = _coconut_match_fields(_coconut_case_match_to_5, SingleQuoted, 'SingleQuoted', 0)  # type: _coconut_matched_fields  #493 (line in Coconut source)
        if _coconut_match_temp_25 is not None:  #493 (line in Coconut source)
            _coconut_case_match_check_5 = True  #493 (line in Coconut source)
    if _coconut_case_match_check_5 is True:  #493 (line in Coconut source)
        return _coconut_tail_call_of(_indicate)(  #494 (line in Coconut source)
            _in_lines(_indicate(e, "'"), text.replace("'", "''"), True),  #495 (line in Coconut source)
            "'",  #496 (line in Coconut source)
            space=False)  #497 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #499 (line in Coconut source)
        if TYPE_CHECKING:  #499 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #499 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, DoubleQuoted if TYPE_CHECKING or _coconut_type(DoubleQuoted) is _coconut_type else _coconut_checkable(DoubleQuoted)):  #499 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_fields(_coconut_case_match_to_5, DoubleQuoted, 'DoubleQuoted', 0)  # type: _coconut_matched_fields  #499 (line in Coconut source)
            if _coconut_match_temp_26 is not None:  #499 (line in Coconut source)
                _coconut_case_match_check_5 = True  #499 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #499 (line in Coconut source)
            escaped = _special.sub((lambda m: _escape(m.group())), text)  #500 (line in Coconut source)
            return _coconut_tail_call_of(_indicate)(  #501 (line in Coconut source)
                _fold(_indicate(e, '"'), escaped, _runs_of_spaces, "\\"),  #502 (line in Coconut source)
                '"',  #503 (line in Coconut source)
                space=False)  #504 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #506 (line in Coconut source)
        if TYPE_CHECKING:  #506 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #506 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Literal if TYPE_CHECKING or _coconut_type(Literal) is _coconut_type else _coconut_checkable(Literal)):  #506 (line in Coconut source)
            _coconut_match_temp_27 = _coconut_match_fields(_coconut_case_match_to_5, Literal, 'Literal', 0)  # type: _coconut_matched_fields  #506 (line in Coconut source)
            if _coconut_match_temp_27 is not None:  #506 (line in Coconut source)
                _coconut_case_match_check_5 = True  #506 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #506 (line in Coconut source)
            return _coconut_tail_call_of((_in_lines))(_in_block(e, "|", text), text, False)  #507 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #508 (line in Coconut source)
        if TYPE_CHECKING:  #508 (line in Coconut source)
            _coconut_case_match_to_5 = _coconut_case_match_to_5_orig  #508 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_5, Folded if TYPE_CHECKING or _coconut_type(Folded) is _coconut_type else _coconut_checkable(Folded)):  #508 (line in Coconut source)
            _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_5, Folded, 'Folded', 0)  # type: _coconut_matched_fields  #508 (line in Coconut source)
            if _coconut_match_temp_28 is not None:  #508 (line in Coconut source)
                _coconut_case_match_check_5 = True  #508 (line in Coconut source)
        if _coconut_case_match_check_5 is True:  #508 (line in Coconut source)
            return _coconut_tail_call_of((_folded_lines))(_in_block(e, ">", text), text)  #509 (line in Coconut source)
    if _coconut_case_match_check_5 is False:  #510 (line in Coconut source)
        spaced = e if e.spaced or not text else _put(e, " ")  #511 (line in Coconut source)
        return _coconut_tail_call_of(_fold(spaced, text, _single_spaces)._replace)(  #512 (line in Coconut source)
            spaced=False, indented=False)  #513 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_write)  #491 (line in Coconut source)


_single_spaces = _re.compile(r"(?<=[^ ]) (?=[^ ])")  #517 (line in Coconut source)
_runs_of_spaces = _re.compile(r"(?<=[^ ]) (?=.)")  #518 (line in Coconut source)


@_coconut_tco  #521 (line in Coconut source)
def _fold(  #521 (line in Coconut source)
    e: _Emitter,  #522 (line in Coconut source)
    text: str,  #523 (line in Coconut source)
    spaces: _re.Pattern[str],  #524 (line in Coconut source)
    escape: str=""  #525 (line in Coconut source)
    ) -> _Emitter:  #526 (line in Coconut source)
    """
    Writes text without line breaks, going on in the next line at one of these
    spaces if it gets too long, unless it's a key.
    """  #530 (line in Coconut source)
    if e.simple_key or e.column + len(text) <= e.width:  #531 (line in Coconut source)
        return _coconut_tail_call_of(_put)(e, text)  #532 (line in Coconut source)
    return reduce(_coconut_partial(_word, escape), spaces.split(text), e._replace(spaced=True))  #533 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fold)  #521 (line in Coconut source)


@_coconut_tco  #536 (line in Coconut source)
def _word(escape: str, e: _Emitter, word: str) -> _Emitter:  #536 (line in Coconut source)
    # spaced until the first word is written, which goes right here
    if e.spaced:  #538 (line in Coconut source)
        return _coconut_tail_call_of(_put(e, word)._replace)(spaced=False, indented=False)  #539 (line in Coconut source)
    if e.column <= e.width:  #540 (line in Coconut source)
        return _coconut_tail_call_of(_put)(e, " " + word)  #541 (line in Coconut source)
    line = _write_indent(e)  #542 (line in Coconut source)
    return _coconut_tail_call_of(_put(line, escape + word if word.startswith(" ") else word)._replace)(  #543 (line in Coconut source)
        spaced=False, indented=False)  #544 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_word)  #536 (line in Coconut source)


@_coconut_tco  #548 (line in Coconut source)
def _in_lines(e: _Emitter, text: str, quoted: bool) -> _Emitter:  #548 (line in Coconut source)
    """
    Writes each line of the text in a line, indented. In quotes, a line break
    needs another one before it, since one on its own is a space.
    """  #552 (line in Coconut source)
    first, *rest = _breaks.split(text)  #553 (line in Coconut source)
    start = _in_line(e if quoted else _write_indent(e), first, quoted) if first else e  #554 (line in Coconut source)
    ended = reduce(_coconut_partial(_next_line, quoted), zip(rest[::2], rest[1::2]), start)  #555 (line in Coconut source)
    if quoted and rest and not rest[-1]:  #556 (line in Coconut source)
        return _coconut_tail_call_of(_write_indent)(ended)  #556 (line in Coconut source)
    return ended  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_lines)  #548 (line in Coconut source)


@_coconut_tco  #559 (line in Coconut source)
def _in_line(e: _Emitter, line: str, folds: bool) -> _Emitter:  #559 (line in Coconut source)
    return _coconut_tail_call_of((_fold(e, line, _single_spaces) if folds else _put(e, line))._replace)(  #560 (line in Coconut source)
        spaced=False, indented=False)  #561 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_line)  #559 (line in Coconut source)


@_coconut_tco  #565 (line in Coconut source)
def _next_line(quoted: bool, e: _Emitter, line: (_coconut.typing.Tuple[str, str])) -> _Emitter:  #565 (line in Coconut source)
    breaks, text = line  #566 (line in Coconut source)
    doubled = _break_line(e) if quoted and breaks[0] == "\n" else e  #567 (line in Coconut source)
    start = reduce(_break_line, breaks, doubled)._replace(indented=True, spaced=True)  #568 (line in Coconut source)
    if text:  #569 (line in Coconut source)
        return _coconut_tail_call_of(_in_line)(_write_indent(start), text, quoted)  #569 (line in Coconut source)
    return start  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_line)  #565 (line in Coconut source)


@_coconut_tco  #572 (line in Coconut source)
def _in_block(e: _Emitter, indicator: str, text: str) -> _Emitter:  #572 (line in Coconut source)
    """Writes what comes before the lines of a block scalar."""  #573 (line in Coconut source)
    indentation = "2" if text[0] in " \n\u2028\u2029" else ""  #574 (line in Coconut source)
    stripped = _breaks.sub("", text[-2:])  #575 (line in Coconut source)
    chomping = "-" if text[-1] not in "\n\u2028\u2029" else "+" if not stripped else ""  #576 (line in Coconut source)
    start = _break_line(_indicate(e, indicator + indentation + chomping))  #577 (line in Coconut source)
    return _coconut_tail_call_of(start._replace)(indented=True, spaced=True, open_ended=chomping == "+")  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_block)  #572 (line in Coconut source)


def _folded_lines(e: _Emitter, text: str) -> _Emitter:  #581 (line in Coconut source)
    """
    Writes the lines of a folded scalar. A line break needs another one before
    it, except next to a line that starts with a space, which isn't folded.
    """  #585 (line in Coconut source)
    first, *rest = _breaks.split(text)  #586 (line in Coconut source)
    start = _folded_line(_write_indent(e), first) if first else e  #587 (line in Coconut source)
    lines = [first, *rest[1::2]]  #588 (line in Coconut source)
    return reduce(_next_folded, zip(lines, rest[::2], lines[1:]), start)  #589 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded_lines)  #581 (line in Coconut source)


@_coconut_tco  #592 (line in Coconut source)
def _folded_line(e: _Emitter, line: str) -> _Emitter:  #592 (line in Coconut source)
    return _coconut_tail_call_of(_in_line)(  #592 (line in Coconut source)
        e, line, not line.startswith((" ", "\t")))  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_folded_line)  #592 (line in Coconut source)


@_coconut_tco  #597 (line in Coconut source)
def _next_folded(e: _Emitter, line: (_coconut.typing.Tuple[str, str, str])) -> _Emitter:  #597 (line in Coconut source)
    before, breaks, text = line  #598 (line in Coconut source)
    folds = (  #599 (line in Coconut source)
        before  #600 (line in Coconut source)
        and text  #601 (line in Coconut source)
        and breaks[0] == "\n"  #602 (line in Coconut source)
        and before[0] not in " \t"  #603 (line in Coconut source)
        and text[0] not in " \t")  #604 (line in Coconut source)
    start = reduce(_break_line, breaks, _break_line(e) if folds else e)._replace(  #606 (line in Coconut source)
        indented=True, spaced=True)  #607 (line in Coconut source)
    if text:  #609 (line in Coconut source)
        return _coconut_tail_call_of(_folded_line)(_write_indent(start), text)  #609 (line in Coconut source)
    return start  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next_folded)  #597 (line in Coconut source)


_special = _re.compile(_unprintable.pattern + r'|[\n"\\\u2028\u2029]')  #612 (line in Coconut source)

_ESCAPES = frozendict({  #614 (line in Coconut source)
    "\0": "0",  #615 (line in Coconut source)
    "\a": "a",  #616 (line in Coconut source)
    "\b": "b",  #617 (line in Coconut source)
    "\t": "t",  #618 (line in Coconut source)
    "\n": "n",  #619 (line in Coconut source)
    "\v": "v",  #620 (line in Coconut source)
    "\f": "f",  #621 (line in Coconut source)
    "\r": "r",  #622 (line in Coconut source)
    "\x1b": "e",  #623 (line in Coconut source)
    '"': '"',  #624 (line in Coconut source)
    "\\": "\\",  #625 (line in Coconut source)
    "\x85": "N",  #626 (line in Coconut source)
    "\u2028": "L",  #627 (line in Coconut source)
    "\u2029": "P"})  #628 (line in Coconut source)


if TYPE_CHECKING:  #632 (line in Coconut source)
    def _escape(char: str) -> str:  #632 (line in Coconut source)

        if char in _ESCAPES:  #634 (line in Coconut source)
            return "\\" + _ESCAPES[char]  #634 (line in Coconut source)
        if ord(char) <= 0xFF:  #635 (line in Coconut source)
            return f"\\x{ord(char):02X}"  #635 (line in Coconut source)
        if ord(char) <= 0xFFFF:  #636 (line in Coconut source)
            return f"\\u{ord(char):04X}"  #636 (line in Coconut source)
        return f"\\U{ord(char):08X}"  #637 (line in Coconut source)


# Running it:


else:  #632 (line in Coconut source)
    @_coconut_match_params('0 char', {"char": 'str', "return": 'str'})  #632 (line in Coconut source)
    def _escape(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #632 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #632 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #632 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #632 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #632 (line in Coconut source)
        if not _coconut_match_check_2:  #634 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #634 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("char" in _coconut_match_kwargs)):  #634 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("char")  #634 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_29  #634 (line in Coconut source)
                if not _coconut_match_kwargs:  #634 (line in Coconut source)
                    _coconut_match_check_2 = True  #634 (line in Coconut source)
            if _coconut_match_check_2:  #634 (line in Coconut source)
                char = _coconut_match_set_name_char  #634 (line in Coconut source)
                if char in _ESCAPES:  #634 (line in Coconut source)

                    return "\\" + _ESCAPES[char]  #634 (line in Coconut source)
                else:  #634 (line in Coconut source)
                    _coconut_match_check_2 = False  #634 (line in Coconut source)

        if not _coconut_match_check_2:  #635 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #635 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("char" in _coconut_match_kwargs)):  #635 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("char")  #635 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_30  #635 (line in Coconut source)
                if not _coconut_match_kwargs:  #635 (line in Coconut source)
                    _coconut_match_check_2 = True  #635 (line in Coconut source)
            if _coconut_match_check_2:  #635 (line in Coconut source)
                char = _coconut_match_set_name_char  #635 (line in Coconut source)
                if ord(char) <= 0xFF:  #635 (line in Coconut source)

                    return f"\\x{ord(char):02X}"  #635 (line in Coconut source)
                else:  #635 (line in Coconut source)
                    _coconut_match_check_2 = False  #635 (line in Coconut source)

        if not _coconut_match_check_2:  #636 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #636 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("char" in _coconut_match_kwargs)):  #636 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("char")  #636 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_31  #636 (line in Coconut source)
                if not _coconut_match_kwargs:  #636 (line in Coconut source)
                    _coconut_match_check_2 = True  #636 (line in Coconut source)
            if _coconut_match_check_2:  #636 (line in Coconut source)
                char = _coconut_match_set_name_char  #636 (line in Coconut source)
                if ord(char) <= 0xFFFF:  #636 (line in Coconut source)

                    return f"\\u{ord(char):04X}"  #636 (line in Coconut source)
                else:  #636 (line in Coconut source)
                    _coconut_match_check_2 = False  #636 (line in Coconut source)

        if not _coconut_match_check_2:  #637 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #637 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("char" in _coconut_match_kwargs)):  #637 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("char")  #637 (line in Coconut source)
                _coconut_match_set_name_char = _coconut_match_temp_32  #637 (line in Coconut source)
                if not _coconut_match_kwargs:  #637 (line in Coconut source)
                    _coconut_match_check_2 = True  #637 (line in Coconut source)
            if _coconut_match_check_2:  #637 (line in Coconut source)
                char = _coconut_match_set_name_char  #637 (line in Coconut source)

                return f"\\U{ord(char):08X}"  #637 (line in Coconut source)






        if _coconut_match_check_2 is False:  #632 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _escape', _coconut_match_args, _coconut_match_kwargs)  #632 (line in Coconut source)




def emit(options: FormatOptions, events: _coconut.typing.Iterable[Event]) -> str:  #643 (line in Coconut source)
    """The text of a document with these events."""  #644 (line in Coconut source)
    given = list(events)  #645 (line in Coconut source)
    end = reduce(_step, zip(given, [*given[1:], None]), _start(options))  #646 (line in Coconut source)
    pieces = list(  #647 (line in Coconut source)
        unfold(  #648 (line in Coconut source)
            (lambda written: None if written is None else (written[1], written[0])),  #649 (line in Coconut source)
            end.written))  #650 (line in Coconut source)
    return "".join(reversed(pieces))  #653 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(emit)  #643 (line in Coconut source)


@_coconut_tco  #656 (line in Coconut source)
def _step(e: _Emitter, events: (_coconut.typing.Tuple[Event, _coconut.typing.Optional[Event]])) -> _Emitter:  #656 (line in Coconut source)
    return _coconut_tail_call_of(e.state)(e, *events)  #656 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_step)  #656 (line in Coconut source)


if TYPE_CHECKING:  #659 (line in Coconut source)
    def _limit(width: Maybe[int]) -> float:  #659 (line in Coconut source)
        """The width that lines are broken at."""  #659 (line in Coconut source)

        _coconut_case_fields_6 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #662 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #663 (line in Coconut source)
        if _coconut.isinstance(width, Just):  #662 (line in Coconut source)
            _coconut_case_n_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(width))[0]  #662 (line in Coconut source)
            if 0 <= _coconut_case_n_0 <= 4:  #662 (line in Coconut source)
                return 80  #662 (line in Coconut source)
        if _coconut.isinstance(width, Just):  #663 (line in Coconut source)
            _coconut_case_n_1 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(width))[0]  #663 (line in Coconut source)
            if _coconut_case_n_1 > 4:  #663 (line in Coconut source)
                return _coconut_case_n_1  #663 (line in Coconut source)
        return float("inf")  #664 (line in Coconut source)


else:  #659 (line in Coconut source)
    @_coconut_match_params('1 width', {"width": 'Maybe[int]', "return": 'float'})  #659 (line in Coconut source)
    def _limit(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #659 (line in Coconut source)
        """The width that lines are broken at."""  #659 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #659 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #659 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #659 (line in Coconut source)
        if not TYPE_CHECKING:  #659 (line in Coconut source)
            _coconut_match_temp_33 = _coconut_sentinel  #659 (line in Coconut source)
        if not _coconut_match_check_3:  #662 (line in Coconut source)
            if _coconut_match_args_len == 1:  #662 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[0]  #662 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_34, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #662 (line in Coconut source)
                    _coconut_match_temp_33 = _coconut_match_fields(_coconut_match_temp_34, Just, 'Just', 1)  # type: _coconut_matched_fields  #662 (line in Coconut source)
                    if _coconut_match_temp_33 is not None:  #662 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_33[0]  #662 (line in Coconut source)
                        if not _coconut_match_kwargs:  #662 (line in Coconut source)
                            _coconut_match_check_3 = True  #662 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_33 is None:  #662 (line in Coconut source)
                        _coconut_match_check_3 = None  #662 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_34, Just, 'Just', 1, ())  #662 (line in Coconut source)
            if _coconut_match_check_3:  #662 (line in Coconut source)
                n = _coconut_match_set_name_n  #662 (line in Coconut source)
                if 0 <= n <= 4:  #662 (line in Coconut source)

                    return 80  #662 (line in Coconut source)
                else:  #662 (line in Coconut source)
                    _coconut_match_check_3 = False  #662 (line in Coconut source)

        if not _coconut_match_check_3:  #663 (line in Coconut source)
            if _coconut_match_args_len == 1:  #663 (line in Coconut source)
                _coconut_match_temp_35 = _coconut_match_args[0]  #663 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_33 is _coconut_match_temp_35 or _coconut.isinstance(_coconut_match_temp_35, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #663 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_fields(_coconut_match_temp_35, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_33 is not _coconut_match_temp_35 else _coconut_match_temp_35  # type: _coconut_matched_fields  #663 (line in Coconut source)
                    if _coconut_match_temp_36 is not None:  #663 (line in Coconut source)
                        _coconut_match_set_name_n = _coconut_match_temp_36[0]  #663 (line in Coconut source)
                        if not _coconut_match_kwargs:  #663 (line in Coconut source)
                            _coconut_match_check_3 = True  #663 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_36 is None:  #663 (line in Coconut source)
                        _coconut_match_check_3 = None  #663 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_35, Just, 'Just', 1, ())  #663 (line in Coconut source)
            if _coconut_match_check_3:  #663 (line in Coconut source)
                n = _coconut_match_set_name_n  #663 (line in Coconut source)
                if n > 4:  #663 (line in Coconut source)

                    return n  #663 (line in Coconut source)
                else:  #663 (line in Coconut source)
                    _coconut_match_check_3 = False  #663 (line in Coconut source)

        if not _coconut_match_check_3:  #664 (line in Coconut source)
            if _coconut_match_args_len == 1:  #664 (line in Coconut source)
                if not _coconut_match_kwargs:  #664 (line in Coconut source)
                    _coconut_match_check_3 = True  #664 (line in Coconut source)
            if _coconut_match_check_3:  #664 (line in Coconut source)

                return float("inf")  #664 (line in Coconut source)



        if not _coconut_match_check_3:  #659 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _limit', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_1)  #659 (line in Coconut source)




def _start(options: FormatOptions) -> _Emitter:  #667 (line in Coconut source)
    return _Emitter(  #668 (line in Coconut source)
        options,  #669 (line in Coconut source)
        _limit(options.width),  #670 (line in Coconut source)
        None,  #671 (line in Coconut source)
        0,  #672 (line in Coconut source)
        True,  #673 (line in Coconut source)
        True,  #674 (line in Coconut source)
        False,  #675 (line in Coconut source)
        -1,  #676 (line in Coconut source)
        None,  #677 (line in Coconut source)
        _stream_start,  #678 (line in Coconut source)
        None,  #679 (line in Coconut source)
        0,  #680 (line in Coconut source)
        False,  #681 (line in Coconut source)
        False)  #682 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_start)  #667 (line in Coconut source)


__all__ = [  #686 (line in Coconut source)
    "TagRender",  #687 (line in Coconut source)
    "Explicit",  #688 (line in Coconut source)
    "Implicit",  #689 (line in Coconut source)
    "FormatOptions",  #690 (line in Coconut source)
    "defaultFormatOptions",  #691 (line in Coconut source)
    "setWidth",  #692 (line in Coconut source)
    "setTagRendering",  #693 (line in Coconut source)
    "renderScalarTags",  #694 (line in Coconut source)
    "renderAllTags",  #695 (line in Coconut source)
    "renderNoTags",  #696 (line in Coconut source)
    "renderUriTags",  #697 (line in Coconut source)
    "emit"]  #698 (line in Coconut source)
