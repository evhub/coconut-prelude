#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x98b7d479

# Compiled with Coconut version 3.4.0-post_dev34
# This file was compiled from ../../../prelude-source/Network/Wai/EventSource.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.EventSource (from the wai-extra package): sending events to a web
page as they happen, which it gets with JavaScript's EventSource.

    eventSourceAppChan(chan)        # an application that sends what's written to a Chan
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #8 (line in Coconut source)

from prelude.base.classes import bind  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent.Chan import Chan  #13 (line in Coconut source)
from prelude.Control.Concurrent.Chan import dupChan  #13 (line in Coconut source)
from prelude.Control.Concurrent.Chan import readChan  #13 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import status200  #14 (line in Coconut source)
from prelude.Network.Wai import Application  #15 (line in Coconut source)
from prelude.Network.Wai import responseStream  #15 (line in Coconut source)


class _coconut_union_ServerEvent(_coconut.union_base):  #18 (line in Coconut source)
    """
    data ServerEvent
        = ServerEvent {eventName :: Maybe Builder, eventId :: Maybe Builder, eventData :: [Builder]}
        | CommentEvent {eventComment :: Builder}
        | RetryEvent {eventRetry :: Int}
        | CloseEvent
    -- here, with bytes in place of the Builders
    """  #26 (line in Coconut source)
    __slots__ = ()  #18 (line in Coconut source)
    if TYPE_CHECKING:  #18 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ServerEvent_], _coconut.typing.Type[CommentEvent], _coconut.typing.Type[RetryEvent], _coconut.typing.Type[CloseEvent]], ...]]'  #18 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ServerEvent]]'  #18 (line in Coconut source)
    else:  #18 (line in Coconut source)
        _coconut_union_variants = ('ServerEvent_', 'CommentEvent', 'RetryEvent', 'CloseEvent')  #18 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ServerEvent'))(_coconut_union_ServerEvent)  #18 (line in Coconut source)
class ServerEvent_(_coconut_union_ServerEvent, _coconut.typing.NamedTuple("ServerEvent_", [("eventName", 'Maybe[bytes]'), ("eventId", 'Maybe[bytes]'), ("eventData", '_coconut.typing.Sequence[bytes]')]), _coconut.union_variant):  #27 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('eventName', 'eventId', 'eventData')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        eventName: Maybe[bytes]  #27 (line in Coconut source)
        eventId: Maybe[bytes]  #27 (line in Coconut source)
        eventData: _coconut.typing.Sequence[bytes]  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventName, eventId, eventData,) = _coconut.data_field_getters(3)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)
    def __new__(cls, eventName: Maybe[bytes]=nothing, eventId: Maybe[bytes]=nothing, eventData: _coconut.typing.Sequence[bytes]=[]):  #27 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (eventName, eventId, eventData))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2]}  #27 (line in Coconut source)
        _field_defaults = {"eventName": __new__.__defaults__[0], "eventId": __new__.__defaults__[1], "eventData": __new__.__defaults__[2]}  #27 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventName', 'eventId', 'eventData'))  #27 (line in Coconut source)
class CommentEvent(_coconut_union_ServerEvent, _coconut.typing.NamedTuple("CommentEvent", [("eventComment", 'bytes')]), _coconut.union_variant):  #28 (line in Coconut source)
    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('eventComment',)  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        eventComment: bytes  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventComment,) = _coconut.data_field_getters(1)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventComment',))  #28 (line in Coconut source)
class RetryEvent(_coconut_union_ServerEvent, _coconut.typing.NamedTuple("RetryEvent", [("eventRetry", 'int')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('eventRetry',)  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        eventRetry: int  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (eventRetry,) = _coconut.data_field_getters(1)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('eventRetry',))  #29 (line in Coconut source)
class CloseEvent(_coconut_union_ServerEvent, _coconut.collections.namedtuple("CloseEvent", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)



if TYPE_CHECKING:  #18 (line in Coconut source)
    ServerEvent = ServerEvent_ | CommentEvent | RetryEvent | CloseEvent  #18 (line in Coconut source)
else:  #18 (line in Coconut source)
    _coconut_union_ServerEvent.__union_variants__ = (ServerEvent_, CommentEvent, RetryEvent, CloseEvent)  #18 (line in Coconut source)
    _coconut_union_ServerEvent.__union__ = _coconut_union_ServerEvent  #18 (line in Coconut source)
    ServerEvent = _coconut_union_ServerEvent  #18 (line in Coconut source)

def _field(name: bytes, value: bytes) -> bytes:  #33 (line in Coconut source)
    return b"".join(  #33 (line in Coconut source)
        (name + b":" + line + b"\n" for line in value.splitlines() or [b"",]))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #33 (line in Coconut source)


if TYPE_CHECKING:  #38 (line in Coconut source)
    def eventToBuilder(event: ServerEvent) -> _coconut.typing.Optional[bytes]:  #38 (line in Coconut source)
        """
    eventToBuilder :: ServerEvent -> Maybe Builder
    -- (from Network.Wai.EventSource.EventStream)
    """  #38 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #38 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(event: ServerEvent) -> None:  #38 (line in Coconut source)
        if _coconut.isinstance(event, CommentEvent) or _coconut.isinstance(event, RetryEvent) or _coconut.isinstance(event, CloseEvent) or _coconut.isinstance(event, ServerEvent_):  #38 (line in Coconut source)
            pass  #38 (line in Coconut source)
        else:  #38 (line in Coconut source)
            _coconut.match_must_be_total(event)  #38 (line in Coconut source)

else:  #38 (line in Coconut source)
    @_coconut_match_params('1 event', {"event": 'ServerEvent', "return": '_coconut.typing.Optional[bytes]'})  #38 (line in Coconut source)
    def eventToBuilder(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #38 (line in Coconut source)
        """
    eventToBuilder :: ServerEvent -> Maybe Builder
    -- (from Network.Wai.EventSource.EventStream)
    """  #38 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #38 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #38 (line in Coconut source)

        if TYPE_CHECKING:  #38 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #38 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #38 (line in Coconut source)
        if not _coconut_match_check_0:  #44 (line in Coconut source)
            if TYPE_CHECKING:  #44 (line in Coconut source)
                _coconut_match_set_name_text = _coconut_sentinel  #44 (line in Coconut source)
                text = _coconut_sentinel  #44 (line in Coconut source)
            if _coconut_match_args_len == 1:  #44 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #44 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, CommentEvent):  #44 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is CommentEvent and _coconut.len(_coconut_match_temp_0) == 1 else _coconut_match_data_fields(_coconut_match_temp_0, CommentEvent, 'CommentEvent', 1)  #44 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #44 (line in Coconut source)
                        _coconut_match_set_name_text = _coconut_match_temp_1[0]  #44 (line in Coconut source)
                        if not _coconut_match_kwargs:  #44 (line in Coconut source)
                            _coconut_match_check_0 = True  #44 (line in Coconut source)
            if _coconut_match_check_0:  #44 (line in Coconut source)
                text = _coconut_match_set_name_text  #44 (line in Coconut source)

                return _field(b"", text) + b"\n"  #44 (line in Coconut source)

        if not _coconut_match_check_0:  #45 (line in Coconut source)
            if TYPE_CHECKING:  #45 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #45 (line in Coconut source)
                _coconut_match_set_name_ms = _coconut_sentinel  #45 (line in Coconut source)
                ms = _coconut_sentinel  #45 (line in Coconut source)
            if _coconut_match_args_len == 1:  #45 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #45 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, RetryEvent):  #45 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is RetryEvent and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, RetryEvent, 'RetryEvent', 1)  #45 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #45 (line in Coconut source)
                        _coconut_match_set_name_ms = _coconut_match_temp_3[0]  #45 (line in Coconut source)
                        if not _coconut_match_kwargs:  #45 (line in Coconut source)
                            _coconut_match_check_0 = True  #45 (line in Coconut source)
            if _coconut_match_check_0:  #45 (line in Coconut source)
                ms = _coconut_match_set_name_ms  #45 (line in Coconut source)

                return _field(b"retry", b"%d" % ms) + b"\n"  #45 (line in Coconut source)

        if not _coconut_match_check_0:  #46 (line in Coconut source)
            if TYPE_CHECKING:  #46 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #46 (line in Coconut source)
            if _coconut_match_args_len == 1:  #46 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #46 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, CloseEvent):  #46 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is CloseEvent and _coconut.len(_coconut_match_temp_4) == 0 else _coconut_match_data_fields(_coconut_match_temp_4, CloseEvent, 'CloseEvent', 0)  #46 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #46 (line in Coconut source)
                        if not _coconut_match_kwargs:  #46 (line in Coconut source)
                            _coconut_match_check_0 = True  #46 (line in Coconut source)
            if _coconut_match_check_0:  #46 (line in Coconut source)

                return None  #46 (line in Coconut source)

        if not _coconut_match_check_0:  #47 (line in Coconut source)
            if TYPE_CHECKING:  #47 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #47 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #47 (line in Coconut source)
                _coconut_match_set_name_event_id = _coconut_sentinel  #47 (line in Coconut source)
                _coconut_match_set_name_lines = _coconut_sentinel  #47 (line in Coconut source)
                name = _coconut_sentinel  #47 (line in Coconut source)
                event_id = _coconut_sentinel  #47 (line in Coconut source)
                lines = _coconut_sentinel  #47 (line in Coconut source)
            if _coconut_match_args_len == 1:  #47 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #47 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ServerEvent_):  #47 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ServerEvent_ and _coconut.len(_coconut_match_temp_6) == 3 else _coconut_match_data_fields(_coconut_match_temp_6, ServerEvent_, 'ServerEvent_', 3)  #47 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #47 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_7[0]  #47 (line in Coconut source)
                        _coconut_match_set_name_event_id = _coconut_match_temp_7[1]  #47 (line in Coconut source)
                        _coconut_match_set_name_lines = _coconut_match_temp_7[2]  #47 (line in Coconut source)
                        if not _coconut_match_kwargs:  #47 (line in Coconut source)
                            _coconut_match_check_0 = True  #47 (line in Coconut source)
            if _coconut_match_check_0:  #47 (line in Coconut source)
                name = _coconut_match_set_name_name  #47 (line in Coconut source)
                event_id = _coconut_match_set_name_event_id  #47 (line in Coconut source)
                lines = _coconut_match_set_name_lines  #47 (line in Coconut source)

                return maybe(b"", _coconut_partial(_field, b"event"), name) + maybe(b"", _coconut_partial(_field, b"id"), event_id) + b"".join(  #48 (line in Coconut source)
                    map(_coconut_partial(_field, b"data"), lines)  #49 (line in Coconut source)
                    ) + b"\n"  #50 (line in Coconut source)



        if _coconut_match_check_0 is False:  #38 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def eventToBuilder:', _coconut_match_args, _coconut_match_kwargs)  #38 (line in Coconut source)




def eventSourceAppIO(source: IO[ServerEvent]) -> Application:  #53 (line in Coconut source)
    """
    eventSourceAppIO :: IO ServerEvent -> Application
    -- sends whatever the action gives, until it's CloseEvent
    """  #57 (line in Coconut source)
    return lambda _req, respond: respond(responseStream(status200, _HEADERS, lambda write, flush:  #58 (line in Coconut source)
        ((bind)(flush, (lambda _: _send_events(source, write, flush))))))  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eventSourceAppIO)  #53 (line in Coconut source)


_HEADERS = [("Content-Type", "text/event-stream"), ("Cache-Control", "no-cache"), ("X-Accel-Buffering", "no")]  #63 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def _send_events(source: IO[ServerEvent], write: _coconut.typing.Callable[[T.Any], IO[Unit]], flush: IO[Unit]) -> IO[Unit]:  #66 (line in Coconut source)
    return _coconut_tail_call_of((bind))(source, (lambda event: _send_event(eventToBuilder(event), source, write, flush)))  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_events)  #66 (line in Coconut source)


if TYPE_CHECKING:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    def _send_event(data: _coconut.typing.Optional[bytes], source: IO[ServerEvent], write: _coconut.typing.Callable[[T.Any], IO[Unit]], flush: IO[Unit]) -> IO[Unit]:  #70 (line in Coconut source)
        """Send an event, and those after it unless it's the end."""  #70 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #70 (line in Coconut source)
else:  #70 (line in Coconut source)
    @_coconut_tco  #70 (line in Coconut source)
    @_coconut_match_params('0 data, source, write, flush', {"data": '_coconut.typing.Optional[bytes]', "source": 'IO[ServerEvent]', "write": '_coconut.typing.Callable[[T.Any], IO[Unit]]', "flush": 'IO[Unit]', "return": 'IO[Unit]'})  #71 (line in Coconut source)
    def _send_event(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #70 (line in Coconut source)
        """Send an event, and those after it unless it's the end."""  #70 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #70 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #70 (line in Coconut source)

        if TYPE_CHECKING:  #70 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #70 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #70 (line in Coconut source)
        if not _coconut_match_check_1:  #73 (line in Coconut source)
            if _coconut_match_args_len == 4:  #73 (line in Coconut source)
                if _coconut_match_args[0] is None:  #73 (line in Coconut source)
                    if not _coconut_match_kwargs:  #73 (line in Coconut source)
                        _coconut_match_check_1 = True  #73 (line in Coconut source)
            if _coconut_match_check_1:  #73 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(())  #73 (line in Coconut source)

        if not _coconut_match_check_1:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #74 (line in Coconut source)
                _coconut_match_set_name_data = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_sentinel  #74 (line in Coconut source)
                _coconut_match_set_name_flush = _coconut_sentinel  #74 (line in Coconut source)
                data = _coconut_sentinel  #74 (line in Coconut source)
                source = _coconut_sentinel  #74 (line in Coconut source)
                write = _coconut_sentinel  #74 (line in Coconut source)
                flush = _coconut_sentinel  #74 (line in Coconut source)
            if _coconut_match_args_len == 4 and not _coconut_match_kwargs or (_coconut_match_args_len <= 4) and ((_coconut_match_args_len > 0) != ("data" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("source" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("write" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 3) != ("flush" in _coconut_match_kwargs)):  #74 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("data")  #74 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("source")  #74 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("write")  #74 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[3] if _coconut_match_args_len > 3 else _coconut_match_kwargs.pop("flush")  #74 (line in Coconut source)
                _coconut_match_set_name_data = _coconut_match_temp_8  #74 (line in Coconut source)
                _coconut_match_set_name_source = _coconut_match_temp_9  #74 (line in Coconut source)
                _coconut_match_set_name_write = _coconut_match_temp_10  #74 (line in Coconut source)
                _coconut_match_set_name_flush = _coconut_match_temp_11  #74 (line in Coconut source)
                if not _coconut_match_kwargs:  #74 (line in Coconut source)
                    _coconut_match_check_1 = True  #74 (line in Coconut source)
            if _coconut_match_check_1:  #74 (line in Coconut source)
                data = _coconut_match_set_name_data  #74 (line in Coconut source)
                source = _coconut_match_set_name_source  #74 (line in Coconut source)
                write = _coconut_match_set_name_write  #74 (line in Coconut source)
                flush = _coconut_match_set_name_flush  #74 (line in Coconut source)

                return _coconut_tail_call_of((bind))((bind)(write(data), (lambda _: flush)), (lambda _: _send_events(source, write, flush)))  #75 (line in Coconut source)



        if _coconut_match_check_1 is False:  #70 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _send_event:', _coconut_match_args, _coconut_match_kwargs)  #70 (line in Coconut source)




def eventSourceAppChan(chan: Chan[ServerEvent]) -> Application:  #78 (line in Coconut source)
    """
    eventSourceAppChan :: Chan ServerEvent -> Application
    -- sends everyone what's written to the Chan from now on
    """  #82 (line in Coconut source)
    return lambda req, respond: (bind)(dupChan(chan), (lambda own: eventSourceAppIO(readChan(own))(req, respond)))  #83 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(eventSourceAppChan)  #78 (line in Coconut source)


__all__ = [  #86 (line in Coconut source)
    "ServerEvent",  #87 (line in Coconut source)
    "eventToBuilder",  #88 (line in Coconut source)
    "eventSourceAppIO",  #89 (line in Coconut source)
    "eventSourceAppChan",  #90 (line in Coconut source)
    "ServerEvent_",  #91 (line in Coconut source)
    "CommentEvent",  #92 (line in Coconut source)
    "RetryEvent",  #93 (line in Coconut source)
    "CloseEvent"]  #94 (line in Coconut source)
