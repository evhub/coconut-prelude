#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x37c4b1c7

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../prelude-source/Network/WebSockets/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Types: what's sent over a WebSocket, and what can go wrong.

In Haskell, a Message's constructors have the same names as the types that are in them.
Here, they're Control and Data.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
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

from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.util import deriving  #12 (line in Coconut source)


class _coconut_union_ControlMessage(_coconut.union_base):  #15 (line in Coconut source)
    """
    data ControlMessage = Close Word16 ByteString | Ping ByteString | Pong ByteString
    """  #18 (line in Coconut source)
    __slots__ = ()  #15 (line in Coconut source)
    if TYPE_CHECKING:  #15 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Close], _coconut.typing.Type[Ping], _coconut.typing.Type[Pong]], ...]]'  #15 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ControlMessage]]'  #15 (line in Coconut source)
    else:  #15 (line in Coconut source)
        _coconut_union_variants = ('Close', 'Ping', 'Pong')  #15 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ControlMessage'))(_coconut_union_ControlMessage)  #15 (line in Coconut source)
class Close(_coconut_union_ControlMessage, _coconut.typing.NamedTuple("Close", [("code", 'int'), ("reason", 'bytes')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('code', 'reason')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        code: int  #19 (line in Coconut source)
        reason: bytes  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (code, reason,) = _coconut.data_field_getters(2)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('code', 'reason'))  #19 (line in Coconut source)
class Ping(_coconut_union_ControlMessage, _coconut.typing.NamedTuple("Ping", [("payload", 'bytes')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('payload',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        payload: bytes  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (payload,) = _coconut.data_field_getters(1)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('payload',))  #20 (line in Coconut source)
class Pong(_coconut_union_ControlMessage, _coconut.typing.NamedTuple("Pong", [("payload", 'bytes')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('payload',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        payload: bytes  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (payload,) = _coconut.data_field_getters(1)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('payload',))  #21 (line in Coconut source)


if TYPE_CHECKING:  #15 (line in Coconut source)
    ControlMessage = Close | Ping | Pong  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    _coconut_union_ControlMessage.__union_variants__ = (Close, Ping, Pong)  #15 (line in Coconut source)
    _coconut_union_ControlMessage.__union__ = _coconut_union_ControlMessage  #15 (line in Coconut source)
    ControlMessage = _coconut_union_ControlMessage  #15 (line in Coconut source)

class _coconut_union_DataMessage(_coconut.union_base):  #24 (line in Coconut source)
    """
    data DataMessage = Text ByteString (Maybe Text) | Binary ByteString
    -- a Text has its str as well if it's been decoded already
    """  #28 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    if TYPE_CHECKING:  #24 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Text], _coconut.typing.Type[Binary]], ...]]'  #24 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DataMessage]]'  #24 (line in Coconut source)
    else:  #24 (line in Coconut source)
        _coconut_union_variants = ('Text', 'Binary')  #24 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DataMessage'))(_coconut_union_DataMessage)  #24 (line in Coconut source)
class Text(_coconut_union_DataMessage, _coconut.typing.NamedTuple("Text", [("payload", 'bytes'), ("decoded", 'Maybe[str]')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('payload', 'decoded')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        payload: bytes  #29 (line in Coconut source)
        decoded: Maybe[str]  #29 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #29 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #29 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #29 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #29 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #29 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (payload, decoded,) = _coconut.data_field_getters(2)  #29 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #29 (line in Coconut source)
    def __new__(cls, payload: bytes, decoded: Maybe[str]=nothing):  #29 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (payload, decoded))  #29 (line in Coconut source)
    if not TYPE_CHECKING:  #29 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #29 (line in Coconut source)
        _field_defaults = {"decoded": __new__.__defaults__[0]}  #29 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('payload', 'decoded'))  #29 (line in Coconut source)
class Binary(_coconut_union_DataMessage, _coconut.typing.NamedTuple("Binary", [("payload", 'bytes')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('payload',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #30 (line in Coconut source)
    if not TYPE_CHECKING:  #30 (line in Coconut source)
        payload: bytes  #30 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #30 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #30 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #30 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #30 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #30 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (payload,) = _coconut.data_field_getters(1)  #30 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #30 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('payload',))  #30 (line in Coconut source)


if TYPE_CHECKING:  #24 (line in Coconut source)
    DataMessage = Text | Binary  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    _coconut_union_DataMessage.__union_variants__ = (Text, Binary)  #24 (line in Coconut source)
    _coconut_union_DataMessage.__union__ = _coconut_union_DataMessage  #24 (line in Coconut source)
    DataMessage = _coconut_union_DataMessage  #24 (line in Coconut source)

class _coconut_union_Message(_coconut.union_base):  #33 (line in Coconut source)
    """
    data Message = ControlMessage ControlMessage | DataMessage Bool Bool Bool DataMessage
    -- the bools are bits that are reserved for extensions of the protocol
    """  #37 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    if TYPE_CHECKING:  #33 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Control], _coconut.typing.Type[Data]], ...]]'  #33 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Message]]'  #33 (line in Coconut source)
    else:  #33 (line in Coconut source)
        _coconut_union_variants = ('Control', 'Data')  #33 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #33 (line in Coconut source)
class Control(_coconut_union_Message, _coconut.typing.NamedTuple("Control", [("message", 'ControlMessage')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('message',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        message: ControlMessage  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #38 (line in Coconut source)
class Data(_coconut_union_Message, _coconut.typing.NamedTuple("Data", [("message", 'DataMessage'), ("rsv1", 'bool'), ("rsv2", 'bool'), ("rsv3", 'bool')]), _coconut.union_variant):  #39 (line in Coconut source)
    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('message', 'rsv1', 'rsv2', 'rsv3')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        message: DataMessage  #39 (line in Coconut source)
        rsv1: bool  #39 (line in Coconut source)
        rsv2: bool  #39 (line in Coconut source)
        rsv3: bool  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, rsv1, rsv2, rsv3,) = _coconut.data_field_getters(4)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    def __new__(cls, message: DataMessage, rsv1: bool=False, rsv2: bool=False, rsv3: bool=False):  #39 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (message, rsv1, rsv2, rsv3))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #39 (line in Coconut source)
        _field_defaults = {"rsv1": __new__.__defaults__[0], "rsv2": __new__.__defaults__[1], "rsv3": __new__.__defaults__[2]}  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'rsv1', 'rsv2', 'rsv3'))  #39 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    Message = Control | Data  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (Control, Data)  #33 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #33 (line in Coconut source)
    Message = _coconut_union_Message  #33 (line in Coconut source)

class _coconut_union_ConnectionType(_coconut.union_base):  #42 (line in Coconut source)
    """
    data ConnectionType = ServerConnection | ClientConnection
    -- which side of the connection this program is
    """  #46 (line in Coconut source)
    __slots__ = ()  #42 (line in Coconut source)
    if TYPE_CHECKING:  #42 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ServerConnection], _coconut.typing.Type[ClientConnection]], ...]]'  #42 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ConnectionType]]'  #42 (line in Coconut source)
    else:  #42 (line in Coconut source)
        _coconut_union_variants = ('ServerConnection', 'ClientConnection')  #42 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ConnectionType'))(_coconut_union_ConnectionType)  #42 (line in Coconut source)
class ServerConnection(_coconut_union_ConnectionType, _coconut.collections.namedtuple("ServerConnection", ()), _coconut.union_variant):  #47 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    _coconut_is_data = True  #47 (line in Coconut source)
    __match_args__ = ()  #47 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #47 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #47 (line in Coconut source)
    def __eq__(self, other):  #47 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #47 (line in Coconut source)
    def __hash__(self):  #47 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #47 (line in Coconut source)
    if not TYPE_CHECKING:  #47 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #47 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #47 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #47 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #47 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #47 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #47 (line in Coconut source)

class ClientConnection(_coconut_union_ConnectionType, _coconut.collections.namedtuple("ClientConnection", ()), _coconut.union_variant):  #48 (line in Coconut source)
    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ()  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)



if TYPE_CHECKING:  #42 (line in Coconut source)
    ConnectionType = ServerConnection | ClientConnection  #42 (line in Coconut source)
else:  #42 (line in Coconut source)
    _coconut_union_ConnectionType.__union_variants__ = (ServerConnection, ClientConnection)  #42 (line in Coconut source)
    _coconut_union_ConnectionType.__union__ = _coconut_union_ConnectionType  #42 (line in Coconut source)
    ConnectionType = _coconut_union_ConnectionType  #42 (line in Coconut source)

deriving("Ord", "Enum", "Bounded", "Read")(ServerConnection, ClientConnection)  #51 (line in Coconut source)


class ConnectionException(Exception):  #54 (line in Coconut source)
    """
    data ConnectionException = CloseRequest Word16 ByteString | ConnectionClosed | ParseException String | UnicodeException String
    -- catch this for any of them
    """  #58 (line in Coconut source)


class CloseRequest(ConnectionException):  #61 (line in Coconut source)
    """
    CloseRequest :: Word16 -> ByteString -> ConnectionException
    -- the other side has asked to close the connection, for the reason with
    --  this code (1000 when nothing's wrong)
    """  #66 (line in Coconut source)

    def __init__(self, code: int, reason: bytes) -> None:  #68 (line in Coconut source)
        super().__init__(code, reason)  #69 (line in Coconut source)
        self.code = code  # NOQA (an exception's fields)  #70 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #71 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #73 (line in Coconut source)
        return (isinstance)(other, CloseRequest) and self.args == other.args  #73 (line in Coconut source)


    def __hash__(self) -> int:  #75 (line in Coconut source)
        return hash((CloseRequest, self.args))  #75 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #75 (line in Coconut source)

class ConnectionClosed(ConnectionException):  #78 (line in Coconut source)
    """
    ConnectionClosed :: ConnectionException
    -- the connection ended without asking to
    """  #82 (line in Coconut source)


class ParseException(ConnectionException):  #85 (line in Coconut source)
    """
    ParseException :: String -> ConnectionException
    -- what the other side sent isn't what the protocol says, or is too large
    """  #89 (line in Coconut source)


class UnicodeException(ConnectionException):  #92 (line in Coconut source)
    """
    UnicodeException :: String -> ConnectionException
    -- text that isn't UTF-8
    """  #96 (line in Coconut source)


def decodeUtf8Strict(bs: bytes) -> str:  #99 (line in Coconut source)
    """
    decodeUtf8Strict :: ByteString -> Either ConnectionException Text
    -- raises a UnicodeException, instead of returning one
    """  #103 (line in Coconut source)
    try:  #104 (line in Coconut source)
        return bs.decode()  #105 (line in Coconut source)
    except UnicodeDecodeError as err:  #106 (line in Coconut source)
        raise UnicodeException(str(err)) from None  #107 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8Strict)  #99 (line in Coconut source)


@_coconut_tco  #110 (line in Coconut source)
def decodeUtf8Lenient(bs: bytes) -> str:  #110 (line in Coconut source)
    """
    decodeUtf8Lenient :: ByteString -> Text
    -- with a U+FFFD for whatever isn't UTF-8
    """  #114 (line in Coconut source)
    return _coconut_tail_call_of(bs.decode)(errors="replace")  #115 (line in Coconut source)


# WebSocketsData:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8Lenient)  #110 (line in Coconut source)


if TYPE_CHECKING:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    def toLazyByteString(x: T.Any) -> bytes:  #121 (line in Coconut source)
        """
    toLazyByteString :: WebSocketsData a => a -> ByteString
    -- how a str, bytes, or a type of your own with a method named
    --  __toLazyByteString__ is sent
    """  #121 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #121 (line in Coconut source)
else:  #121 (line in Coconut source)
    @_coconut_tco  #121 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bytes'})  #126 (line in Coconut source)
    def toLazyByteString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #121 (line in Coconut source)
        """
    toLazyByteString :: WebSocketsData a => a -> ByteString
    -- how a str, bytes, or a type of your own with a method named
    --  __toLazyByteString__ is sent
    """  #121 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #121 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #121 (line in Coconut source)

        if TYPE_CHECKING:  #121 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #121 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #121 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #121 (line in Coconut source)
        if not _coconut_match_check_0:  #128 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #128 (line in Coconut source)
            if TYPE_CHECKING:  #128 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #128 (line in Coconut source)
                x = _coconut_sentinel  #128 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #128 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #128 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_0, str):  #128 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #128 (line in Coconut source)
                    if not _coconut_match_kwargs:  #128 (line in Coconut source)
                        _coconut_match_check_0 = True  #128 (line in Coconut source)
            if _coconut_match_check_0:  #128 (line in Coconut source)
                x = _coconut_match_set_name_x  #128 (line in Coconut source)

                return _coconut_tail_call_of(x.encode)()  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if TYPE_CHECKING:  #129 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #129 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #129 (line in Coconut source)
                x = _coconut_sentinel  #129 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #129 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_1, (bytes, bytearray, memoryview)):  #129 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #129 (line in Coconut source)
                    if not _coconut_match_kwargs:  #129 (line in Coconut source)
                        _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                x = _coconut_match_set_name_x  #129 (line in Coconut source)

                return bytes(x)  #129 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if TYPE_CHECKING:  #130 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #130 (line in Coconut source)
                x = _coconut_sentinel  #130 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #130 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #130 (line in Coconut source)
                if not _coconut_match_kwargs:  #130 (line in Coconut source)
                    _coconut_match_check_0 = True  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                x = _coconut_match_set_name_x  #130 (line in Coconut source)
                if (defines)(x, "__toLazyByteString__"):  #130 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toLazyByteString__"))()  #130 (line in Coconut source)
                else:  #130 (line in Coconut source)
                    _coconut_match_check_0 = False  #130 (line in Coconut source)

        if not _coconut_match_check_0:  #131 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #131 (line in Coconut source)
            if TYPE_CHECKING:  #131 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_sentinel  #131 (line in Coconut source)
                x = _coconut_sentinel  #131 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #131 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #131 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #131 (line in Coconut source)
                if not _coconut_match_kwargs:  #131 (line in Coconut source)
                    _coconut_match_check_0 = True  #131 (line in Coconut source)
            if _coconut_match_check_0:  #131 (line in Coconut source)
                x = _coconut_match_set_name_x  #131 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("WebSocketsData", x)  #131 (line in Coconut source)



        if _coconut_match_check_0 is False:  #121 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toLazyByteString:', _coconut_match_args, _coconut_match_kwargs)  #121 (line in Coconut source)




if TYPE_CHECKING:  #134 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def fromLazyByteString(tp: type[_coconut_typevar_A_0], bs: bytes) -> _coconut_typevar_A_0:  #134 (line in Coconut source)
        """
    fromLazyByteString :: WebSocketsData a => ByteString -> a
    -- given the type to make: str, bytes, or one with a static or a class
    --  method named __fromLazyByteString__
    """  #134 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #134 (line in Coconut source)
else:  #134 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    @_coconut_match_params('0 tp, bs', {"bs": 'bytes'})  #139 (line in Coconut source)
    def fromLazyByteString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #134 (line in Coconut source)
        """
    fromLazyByteString :: WebSocketsData a => ByteString -> a
    -- given the type to make: str, bytes, or one with a static or a class
    --  method named __fromLazyByteString__
    """  #134 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #134 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #134 (line in Coconut source)

        if TYPE_CHECKING:  #134 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #134 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #134 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #134 (line in Coconut source)
        if not _coconut_match_check_1:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #141 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_sentinel  #141 (line in Coconut source)
                tp = _coconut_sentinel  #141 (line in Coconut source)
                bs = _coconut_sentinel  #141 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #141 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #141 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  #141 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_match_temp_5  #141 (line in Coconut source)
                if not _coconut_match_kwargs:  #141 (line in Coconut source)
                    _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #141 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #141 (line in Coconut source)
                if tp is str:  #141 (line in Coconut source)

                    return _coconut_tail_call_of(decodeUtf8Strict)(bs)  #141 (line in Coconut source)
                else:  #141 (line in Coconut source)
                    _coconut_match_check_1 = False  #141 (line in Coconut source)

        if not _coconut_match_check_1:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if TYPE_CHECKING:  #142 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #142 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #142 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_sentinel  #142 (line in Coconut source)
                tp = _coconut_sentinel  #142 (line in Coconut source)
                bs = _coconut_sentinel  #142 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #142 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #142 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  #142 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_match_temp_7  #142 (line in Coconut source)
                if not _coconut_match_kwargs:  #142 (line in Coconut source)
                    _coconut_match_check_1 = True  #142 (line in Coconut source)
            if _coconut_match_check_1:  #142 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #142 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #142 (line in Coconut source)
                if tp is bytes:  #142 (line in Coconut source)

                    return bs  #142 (line in Coconut source)
                else:  #142 (line in Coconut source)
                    _coconut_match_check_1 = False  #142 (line in Coconut source)

        if not _coconut_match_check_1:  #143 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #143 (line in Coconut source)
            if TYPE_CHECKING:  #143 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #143 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #143 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_sentinel  #143 (line in Coconut source)
                tp = _coconut_sentinel  #143 (line in Coconut source)
                bs = _coconut_sentinel  #143 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  #143 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #143 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  #143 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  #143 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_match_temp_9  #143 (line in Coconut source)
                if not _coconut_match_kwargs:  #143 (line in Coconut source)
                    _coconut_match_check_1 = True  #143 (line in Coconut source)
            if _coconut_match_check_1:  #143 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #143 (line in Coconut source)
                bs = _coconut_match_set_name_bs  #143 (line in Coconut source)
                if (hasattr)(tp, "__fromLazyByteString__"):  #143 (line in Coconut source)

                    return _coconut_tail_call_of(tp.__fromLazyByteString__)(bs)  #143 (line in Coconut source)
                else:  #143 (line in Coconut source)
                    _coconut_match_check_1 = False  #143 (line in Coconut source)

        if not _coconut_match_check_1:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #144 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #144 (line in Coconut source)
                tp = _coconut_sentinel  #144 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #144 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #144 (line in Coconut source)
                if not _coconut_match_kwargs:  #144 (line in Coconut source)
                    _coconut_match_check_1 = True  #144 (line in Coconut source)
            if _coconut_match_check_1:  #144 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #144 (line in Coconut source)

                raise TypeError(f"no WebSocketsData instance for {tp!r}")  #145 (line in Coconut source)



        if _coconut_match_check_1 is False:  #134 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromLazyByteString[A]:', _coconut_match_args, _coconut_match_kwargs)  #134 (line in Coconut source)




if TYPE_CHECKING:  #148 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    def fromDataMessage(tp: type[_coconut_typevar_A_1], message: DataMessage) -> _coconut_typevar_A_1:  #148 (line in Coconut source)
        """
    fromDataMessage :: WebSocketsData a => DataMessage -> a
    -- given the type to make. What was sent as text can be received as
    --  bytes, and the other way around.
    """  #148 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #148 (line in Coconut source)
else:  #148 (line in Coconut source)
    @_coconut_tco  #148 (line in Coconut source)
    @_coconut_match_params('0 tp, message', {"message": 'DataMessage'})  #153 (line in Coconut source)
    def fromDataMessage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #148 (line in Coconut source)
        """
    fromDataMessage :: WebSocketsData a => DataMessage -> a
    -- given the type to make. What was sent as text can be received as
    --  bytes, and the other way around.
    """  #148 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #148 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

        if TYPE_CHECKING:  #148 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #148 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #148 (line in Coconut source)
        if not _coconut_match_check_2:  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #155 (line in Coconut source)
                _coconut_match_set_name_decoded = _coconut_sentinel  #155 (line in Coconut source)
                tp = _coconut_sentinel  #155 (line in Coconut source)
                decoded = _coconut_sentinel  #155 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #155 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #155 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Text):  #155 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Text and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Text, 'Text', 2)  #155 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #155 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[1]  #155 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, Just):  #155 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  #155 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  #155 (line in Coconut source)
                                _coconut_match_set_name_decoded = _coconut_match_temp_13[0]  #155 (line in Coconut source)
                                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                                    _coconut_match_check_2 = True  #155 (line in Coconut source)
            if _coconut_match_check_2:  #155 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #155 (line in Coconut source)
                decoded = _coconut_match_set_name_decoded  #155 (line in Coconut source)
                if tp is str:  #155 (line in Coconut source)

                    return decoded  #155 (line in Coconut source)
                else:  #155 (line in Coconut source)
                    _coconut_match_check_2 = False  #155 (line in Coconut source)

        if not _coconut_match_check_2:  #156 (line in Coconut source)
            if TYPE_CHECKING:  #156 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #156 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #156 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_sentinel  #156 (line in Coconut source)
                tp = _coconut_sentinel  #156 (line in Coconut source)
                message = _coconut_sentinel  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #156 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #156 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_14  #156 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_15  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_2 = True  #156 (line in Coconut source)
            if _coconut_match_check_2:  #156 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #156 (line in Coconut source)
                message = _coconut_match_set_name_message  #156 (line in Coconut source)

                return _coconut_tail_call_of(fromLazyByteString)(tp, message.payload)  #156 (line in Coconut source)



        if _coconut_match_check_2 is False:  #148 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromDataMessage[A]:', _coconut_match_args, _coconut_match_kwargs)  #148 (line in Coconut source)




__all__ = [  #159 (line in Coconut source)
    "ControlMessage",  #160 (line in Coconut source)
    "DataMessage",  #161 (line in Coconut source)
    "Message",  #162 (line in Coconut source)
    "ConnectionType",  #163 (line in Coconut source)
    "ConnectionException",  #164 (line in Coconut source)
    "CloseRequest",  #165 (line in Coconut source)
    "ConnectionClosed",  #166 (line in Coconut source)
    "ParseException",  #167 (line in Coconut source)
    "UnicodeException",  #168 (line in Coconut source)
    "decodeUtf8Strict",  #169 (line in Coconut source)
    "decodeUtf8Lenient",  #170 (line in Coconut source)
    "toLazyByteString",  #171 (line in Coconut source)
    "fromLazyByteString",  #172 (line in Coconut source)
    "fromDataMessage",  #173 (line in Coconut source)
    "Close",  #174 (line in Coconut source)
    "Ping",  #175 (line in Coconut source)
    "Pong",  #176 (line in Coconut source)
    "Text",  #177 (line in Coconut source)
    "Binary",  #178 (line in Coconut source)
    "Control",  #179 (line in Coconut source)
    "Data",  #180 (line in Coconut source)
    "ServerConnection",  #181 (line in Coconut source)
    "ClientConnection"]  #182 (line in Coconut source)
