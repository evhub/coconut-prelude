#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xadc89eea

# Compiled with Coconut version 3.4.0-post_dev141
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.base.deriving import Bounded  #12 (line in Coconut source)
from prelude.base.deriving import deriving  #12 (line in Coconut source)
from prelude.base.deriving import Enum  #12 (line in Coconut source)
from prelude.base.deriving import Ord  #12 (line in Coconut source)
from prelude.base.deriving import Read  #12 (line in Coconut source)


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
if not TYPE_CHECKING: _coconut_union_ControlMessage = _coconut.class_named(_coconut_py_str('ControlMessage'))(_coconut_union_ControlMessage)  #15 (line in Coconut source)
class Close(_coconut_union_ControlMessage, _coconut.NamedTuple("Close", [("code", 'int'), ("reason", 'bytes')]), _coconut.union_variant):  #19 (line in Coconut source)
    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('code', 'reason')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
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
class Ping(_coconut_union_ControlMessage, _coconut.NamedTuple("Ping", [("payload", 'bytes')]), _coconut.union_variant):  #20 (line in Coconut source)
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('payload',)  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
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
class Pong(_coconut_union_ControlMessage, _coconut.NamedTuple("Pong", [("payload", 'bytes')]), _coconut.union_variant):  #21 (line in Coconut source)
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('payload',)  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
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
    ControlMessage: _coconut.typing.TypeAlias = Close | Ping | Pong  #15 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_DataMessage = _coconut.class_named(_coconut_py_str('DataMessage'))(_coconut_union_DataMessage)  #24 (line in Coconut source)
class Text(_coconut_union_DataMessage, _coconut.NamedTuple("Text", [("payload", 'bytes'), ("decoded", 'Maybe[str]')]), _coconut.union_variant):  #29 (line in Coconut source)
    __slots__ = ()  #29 (line in Coconut source)
    _coconut_is_data = True  #29 (line in Coconut source)
    __match_args__ = ('payload', 'decoded')  #29 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #29 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #29 (line in Coconut source)
    def __eq__(self, other):  #29 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #29 (line in Coconut source)
    def __hash__(self):  #29 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #29 (line in Coconut source)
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
class Binary(_coconut_union_DataMessage, _coconut.NamedTuple("Binary", [("payload", 'bytes')]), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ('payload',)  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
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
    DataMessage: _coconut.typing.TypeAlias = Text | Binary  #24 (line in Coconut source)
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
if not TYPE_CHECKING: _coconut_union_Message = _coconut.class_named(_coconut_py_str('Message'))(_coconut_union_Message)  #33 (line in Coconut source)
class Control(_coconut_union_Message, _coconut.NamedTuple("Control", [("message", 'ControlMessage')]), _coconut.union_variant):  #38 (line in Coconut source)
    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('message',)  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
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

class Data(_coconut_union_Message, _coconut.NamedTuple("Data", [("message", 'DataMessage'), ("rsv1", 'bool'), ("rsv2", 'bool'), ("rsv3", 'bool')]), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('message', 'rsv1', 'rsv2', 'rsv3')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        message: DataMessage  #40 (line in Coconut source)
        rsv1: bool  #40 (line in Coconut source)
        rsv2: bool  #40 (line in Coconut source)
        rsv3: bool  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, rsv1, rsv2, rsv3,) = _coconut.data_field_getters(4)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)
    def __new__(cls,  #40 (line in Coconut source)
        message: DataMessage,  #41 (line in Coconut source)
        rsv1: bool=False,  #42 (line in Coconut source)
        rsv2: bool=False,  #43 (line in Coconut source)
        rsv3: bool=False):  #44 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (message, rsv1, rsv2, rsv3))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #40 (line in Coconut source)
        _field_defaults = {"rsv1": __new__.__defaults__[0], "rsv2": __new__.__defaults__[1], "rsv3": __new__.__defaults__[2]}  #40 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'rsv1', 'rsv2', 'rsv3'))  #40 (line in Coconut source)


if TYPE_CHECKING:  #33 (line in Coconut source)
    Message: _coconut.typing.TypeAlias = Control | Data  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    _coconut_union_Message.__union_variants__ = (Control, Data)  #33 (line in Coconut source)
    _coconut_union_Message.__union__ = _coconut_union_Message  #33 (line in Coconut source)
    Message = _coconut_union_Message  #33 (line in Coconut source)

@deriving(Ord, Enum, Bounded, Read)  #48 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ConnectionType'))  #49 (line in Coconut source)
class _coconut_union_ConnectionType(_coconut.union_base):  #49 (line in Coconut source)
    """
    data ConnectionType = ServerConnection | ClientConnection
    -- which side of the connection this program is
    """  #53 (line in Coconut source)
    __slots__ = ()  #49 (line in Coconut source)
    if TYPE_CHECKING:  #49 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ServerConnection], _coconut.typing.Type[ClientConnection]], ...]]'  #49 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ConnectionType]]'  #49 (line in Coconut source)
    else:  #49 (line in Coconut source)
        _coconut_union_variants = ('ServerConnection', 'ClientConnection')  #49 (line in Coconut source)
class ServerConnection(_coconut_union_ConnectionType, _coconut.collections.namedtuple("ServerConnection", ()), _coconut.union_variant):  #54 (line in Coconut source)
    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ()  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)

class ClientConnection(_coconut_union_ConnectionType, _coconut.collections.namedtuple("ClientConnection", ()), _coconut.union_variant):  #55 (line in Coconut source)
    __slots__ = ()  #55 (line in Coconut source)
    _coconut_is_data = True  #55 (line in Coconut source)
    __match_args__ = ()  #55 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #55 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #55 (line in Coconut source)
    def __eq__(self, other):  #55 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #55 (line in Coconut source)
    def __hash__(self):  #55 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #55 (line in Coconut source)
    if not TYPE_CHECKING:  #55 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #55 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #55 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #55 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #55 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #55 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #55 (line in Coconut source)



if TYPE_CHECKING:  #49 (line in Coconut source)
    ConnectionType: _coconut.typing.TypeAlias = ServerConnection | ClientConnection  #49 (line in Coconut source)
else:  #49 (line in Coconut source)
    _coconut_union_ConnectionType.__union_variants__ = (ServerConnection, ClientConnection)  #49 (line in Coconut source)
    _coconut_union_ConnectionType.__union__ = _coconut_union_ConnectionType  #49 (line in Coconut source)
    ConnectionType = _coconut_union_ConnectionType  #49 (line in Coconut source)

class ConnectionException(Exception):  #58 (line in Coconut source)
    """
    data ConnectionException = CloseRequest Word16 ByteString | ConnectionClosed | ParseException String | UnicodeException String
    -- catch this for any of them
    """  #62 (line in Coconut source)


class CloseRequest(ConnectionException):  #65 (line in Coconut source)
    """
    CloseRequest :: Word16 -> ByteString -> ConnectionException
    -- the other side has asked to close the connection, for the reason with
    --  this code (1000 when nothing's wrong)
    """  #70 (line in Coconut source)

    def __init__(self, code: int, reason: bytes) -> None:  #72 (line in Coconut source)
        super().__init__(code, reason)  #73 (line in Coconut source)
        self.code = code  # NOQA (an exception's fields)  #74 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #75 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #77 (line in Coconut source)
        return ((_coconut.isinstance)(other, CloseRequest) and self.args == other.args)  #78 (line in Coconut source)


    def __hash__(self) -> int:  #81 (line in Coconut source)
        return hash((CloseRequest, self.args))  #81 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #81 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #81 (line in Coconut source)

class ConnectionClosed(ConnectionException):  #84 (line in Coconut source)
    """
    ConnectionClosed :: ConnectionException
    -- the connection ended without asking to
    """  #88 (line in Coconut source)


class ParseException(ConnectionException):  #91 (line in Coconut source)
    """
    ParseException :: String -> ConnectionException
    -- what the other side sent isn't what the protocol says, or is too large
    """  #95 (line in Coconut source)


class UnicodeException(ConnectionException):  #98 (line in Coconut source)
    """
    UnicodeException :: String -> ConnectionException
    -- text that isn't UTF-8
    """  #102 (line in Coconut source)


def decodeUtf8Strict(bs: bytes) -> str:  #105 (line in Coconut source)
    """
    decodeUtf8Strict :: ByteString -> Either ConnectionException Text
    -- raises a UnicodeException, instead of returning one
    """  #109 (line in Coconut source)
    try:  #110 (line in Coconut source)
        return bs.decode()  #111 (line in Coconut source)
    except UnicodeDecodeError as err:  #112 (line in Coconut source)
        raise UnicodeException(str(err)) from None  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8Strict)  #105 (line in Coconut source)


@_coconut_tco  #116 (line in Coconut source)
def decodeUtf8Lenient(bs: bytes) -> str:  #116 (line in Coconut source)
    """
    decodeUtf8Lenient :: ByteString -> Text
    -- with a U+FFFD for whatever isn't UTF-8
    """  #120 (line in Coconut source)
    return _coconut_tail_call_of(bs.decode)(errors="replace")  #121 (line in Coconut source)


# WebSocketsData:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeUtf8Lenient)  #116 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    def toLazyByteString(x: T.Any) -> bytes:  #127 (line in Coconut source)
        """
    toLazyByteString :: WebSocketsData a => a -> ByteString
    -- how a str, bytes, or a type of your own with a method named
    --  __toLazyByteString__ is sent
    """  #127 (line in Coconut source)

        if _coconut.isinstance(x, str):  #134 (line in Coconut source)
            _coconut_case_x_0 = x  #134 (line in Coconut source)
            return _coconut_case_x_0.encode()  #134 (line in Coconut source)
        _coconut_case_item_0 = x  #135 (line in Coconut source)
        if _coconut.bool():  #135 (line in Coconut source)
            _coconut_case_x_1 = _coconut_sentinel  #135 (line in Coconut source)
            return bytes(_coconut_case_x_1)  #135 (line in Coconut source)
        _coconut_case_x_2 = _coconut_sentinel  #136 (line in Coconut source)
        if (defines)(_coconut_case_x_2, "__toLazyByteString__"):  #136 (line in Coconut source)
            return method(_coconut_case_x_2, "__toLazyByteString__")()  #136 (line in Coconut source)
        _coconut_case_x_3 = _coconut_sentinel  #137 (line in Coconut source)
        return noInstance("WebSocketsData", _coconut_case_x_3)  #137 (line in Coconut source)


else:  #127 (line in Coconut source)
    @_coconut_tco  #127 (line in Coconut source)
    @_coconut_match_params('0 x', {"x": 'T.Any', "return": 'bytes'})  #127 (line in Coconut source)
    def toLazyByteString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """
    toLazyByteString :: WebSocketsData a => a -> ByteString
    -- how a str, bytes, or a type of your own with a method named
    --  __toLazyByteString__ is sent
    """  #127 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #127 (line in Coconut source)
        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #134 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_0, str):  #134 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_0  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)

                return _coconut_tail_call_of(x.encode)()  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #135 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #135 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_1, (bytes, bytearray, memoryview)):  #135 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_1  #135 (line in Coconut source)
                    if not _coconut_match_kwargs:  #135 (line in Coconut source)
                        _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                x = _coconut_match_set_name_x  #135 (line in Coconut source)

                return bytes(x)  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #136 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_2  #136 (line in Coconut source)
                if not _coconut_match_kwargs:  #136 (line in Coconut source)
                    _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                x = _coconut_match_set_name_x  #136 (line in Coconut source)
                if (defines)(x, "__toLazyByteString__"):  #136 (line in Coconut source)

                    return _coconut_tail_call_of(method(x, "__toLazyByteString__"))()  #136 (line in Coconut source)
                else:  #136 (line in Coconut source)
                    _coconut_match_check_0 = False  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("x" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("x")  #137 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_3  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                x = _coconut_match_set_name_x  #137 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("WebSocketsData", x)  #137 (line in Coconut source)



        if _coconut_match_check_0 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def toLazyByteString', _coconut_match_args, _coconut_match_kwargs)  #127 (line in Coconut source)




if TYPE_CHECKING:  #140 (line in Coconut source)
    _coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    def fromLazyByteString(tp: type[_coconut_typevar_A_0], bs: bytes) -> _coconut_typevar_A_0:  #140 (line in Coconut source)
        """
    fromLazyByteString :: WebSocketsData a => ByteString -> a
    -- given the type to make: str, bytes, or one with a static or a class
    --  method named __fromLazyByteString__
    """  #140 (line in Coconut source)

        if tp is str:  # type: ignore  #147 (line in Coconut source)
            return decodeUtf8Strict(bs)  # type: ignore  #147 (line in Coconut source)
        if tp is bytes:  # type: ignore  #148 (line in Coconut source)
            return bs  # type: ignore  #148 (line in Coconut source)
        if (hasattr)(tp, "__fromLazyByteString__"):  # type: ignore  #149 (line in Coconut source)
            return tp.__fromLazyByteString__(bs)  # type: ignore  #149 (line in Coconut source)
        _coconut_case_tp_0 = _coconut_sentinel  #150 (line in Coconut source)
        raise TypeError(f"no WebSocketsData instance for {_coconut_case_tp_0!r}")  #151 (line in Coconut source)


else:  #140 (line in Coconut source)
    @_coconut_tco  #140 (line in Coconut source)
    @_coconut_match_params('0 tp, bs', {"bs": 'bytes'})  #140 (line in Coconut source)
    def fromLazyByteString(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #140 (line in Coconut source)
        """
    fromLazyByteString :: WebSocketsData a => ByteString -> a
    -- given the type to make: str, bytes, or one with a static or a class
    --  method named __fromLazyByteString__
    """  #140 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #140 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #140 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #140 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #140 (line in Coconut source)
        if not _coconut_match_check_1:  # type: ignore  #147 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #147 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  # type: ignore  #147 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  # type: ignore  #147 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  # type: ignore  #147 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_4  # type: ignore  #147 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_match_temp_5  # type: ignore  #147 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #147 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #147 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #147 (line in Coconut source)
                tp = _coconut_match_set_name_tp  # type: ignore  #147 (line in Coconut source)
                bs = _coconut_match_set_name_bs  # type: ignore  #147 (line in Coconut source)
                if tp is str:  # type: ignore  #147 (line in Coconut source)

                    return _coconut_tail_call_of(decodeUtf8Strict)(bs)  # type: ignore  #147 (line in Coconut source)
                else:  # type: ignore  #147 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #147 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #148 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #148 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  # type: ignore  #148 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  # type: ignore  #148 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  # type: ignore  #148 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_6  # type: ignore  #148 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_match_temp_7  # type: ignore  #148 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #148 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #148 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #148 (line in Coconut source)
                tp = _coconut_match_set_name_tp  # type: ignore  #148 (line in Coconut source)
                bs = _coconut_match_set_name_bs  # type: ignore  #148 (line in Coconut source)
                if tp is bytes:  # type: ignore  #148 (line in Coconut source)

                    return bs  # type: ignore  #148 (line in Coconut source)
                else:  # type: ignore  #148 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #148 (line in Coconut source)

        if not _coconut_match_check_1:  # type: ignore  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  # type: ignore  #149 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("bs" in _coconut_match_kwargs)):  # type: ignore  #149 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  # type: ignore  #149 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("bs")  # type: ignore  #149 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_8  # type: ignore  #149 (line in Coconut source)
                _coconut_match_set_name_bs = _coconut_match_temp_9  # type: ignore  #149 (line in Coconut source)
                if not _coconut_match_kwargs:  # type: ignore  #149 (line in Coconut source)
                    _coconut_match_check_1 = True  # type: ignore  #149 (line in Coconut source)
            if _coconut_match_check_1:  # type: ignore  #149 (line in Coconut source)
                tp = _coconut_match_set_name_tp  # type: ignore  #149 (line in Coconut source)
                bs = _coconut_match_set_name_bs  # type: ignore  #149 (line in Coconut source)
                if (hasattr)(tp, "__fromLazyByteString__"):  # type: ignore  #149 (line in Coconut source)

                    return _coconut_tail_call_of(tp.__fromLazyByteString__)(bs)  # type: ignore  #149 (line in Coconut source)
                else:  # type: ignore  #149 (line in Coconut source)
                    _coconut_match_check_1 = False  # type: ignore  #149 (line in Coconut source)

        if not _coconut_match_check_1:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  #150 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_1 = True  #150 (line in Coconut source)
            if _coconut_match_check_1:  #150 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #150 (line in Coconut source)

                raise TypeError(f"no WebSocketsData instance for {tp!r}")  #151 (line in Coconut source)



        if _coconut_match_check_1 is False:  #140 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromLazyByteString[A]', _coconut_match_args, _coconut_match_kwargs)  #140 (line in Coconut source)




if TYPE_CHECKING:  #154 (line in Coconut source)
    _coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    def fromDataMessage(tp: type[_coconut_typevar_A_1], message: DataMessage) -> _coconut_typevar_A_1:  #154 (line in Coconut source)
        """
    fromDataMessage :: WebSocketsData a => DataMessage -> a
    -- given the type to make. What was sent as text can be received as
    --  bytes, and the other way around.
    """  #154 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  # type: ignore  #161 (line in Coconut source)
        if _coconut.isinstance(message, Text) and _coconut.isinstance(message.decoded, Just) and _coconut.bool():  # type: ignore  #161 (line in Coconut source)
            decoded = _coconut.data_fields_tuple(_coconut.fields_of(Just)(message.decoded))[0]  # type: ignore  #161 (line in Coconut source)
            if tp is str:  # type: ignore  #161 (line in Coconut source)
                return decoded  # type: ignore  #161 (line in Coconut source)
        return fromLazyByteString(tp, message.payload)  #162 (line in Coconut source)


else:  #154 (line in Coconut source)
    @_coconut_tco  #154 (line in Coconut source)
    @_coconut_match_params('0 tp, message', {"message": 'DataMessage'})  #154 (line in Coconut source)
    def fromDataMessage(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #154 (line in Coconut source)
        """
    fromDataMessage :: WebSocketsData a => DataMessage -> a
    -- given the type to make. What was sent as text can be received as
    --  bytes, and the other way around.
    """  #154 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #154 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #154 (line in Coconut source)
        if not _coconut_match_check_2:  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("tp" not in _coconut_match_kwargs):  # type: ignore  #161 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  # type: ignore  #161 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  # type: ignore  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, Text):  # type: ignore  #161 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is Text and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, Text, 'Text', 2)  # type: ignore  #161 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  # type: ignore  #161 (line in Coconut source)
                        _coconut_match_temp_12 = _coconut_match_temp_11[1]  # type: ignore  #161 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_12, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  # type: ignore  #161 (line in Coconut source)
                            _coconut_match_temp_13 = _coconut_match_fields(_coconut_match_temp_12, Just, 'Just', 1)  # type: _coconut_matched_fields  # type: ignore  #161 (line in Coconut source)
                            if _coconut_match_temp_13 is not None:  # type: ignore  #161 (line in Coconut source)
                                _coconut_match_set_name_decoded = _coconut_match_temp_13[0]  # type: ignore  #161 (line in Coconut source)
                                if not _coconut_match_kwargs:  # type: ignore  #161 (line in Coconut source)
                                    _coconut_match_check_2 = True  # type: ignore  #161 (line in Coconut source)
                            elif not TYPE_CHECKING and _coconut_match_temp_13 is None:  # type: ignore  #161 (line in Coconut source)
                                _coconut_match_check_2 = None  # type: ignore  #161 (line in Coconut source)
                                _coconut_match_left_out_0 = (_coconut_match_temp_12, Just, 'Just', 1, ())  # type: ignore  #161 (line in Coconut source)
            if _coconut_match_check_2:  # type: ignore  #161 (line in Coconut source)
                tp = _coconut_match_set_name_tp  # type: ignore  #161 (line in Coconut source)
                decoded = _coconut_match_set_name_decoded  # type: ignore  #161 (line in Coconut source)
                if tp is str:  # type: ignore  #161 (line in Coconut source)

                    return decoded  # type: ignore  #161 (line in Coconut source)
                else:  # type: ignore  #161 (line in Coconut source)
                    _coconut_match_check_2 = False  # type: ignore  #161 (line in Coconut source)

        if not _coconut_match_check_2:  #162 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("message" in _coconut_match_kwargs)):  #162 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #162 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("message")  #162 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_14  #162 (line in Coconut source)
                _coconut_match_set_name_message = _coconut_match_temp_15  #162 (line in Coconut source)
                if not _coconut_match_kwargs:  #162 (line in Coconut source)
                    _coconut_match_check_2 = True  #162 (line in Coconut source)
            if _coconut_match_check_2:  #162 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #162 (line in Coconut source)
                message = _coconut_match_set_name_message  #162 (line in Coconut source)

                return _coconut_tail_call_of(fromLazyByteString)(tp, message.payload)  #162 (line in Coconut source)



        if not _coconut_match_check_2:  #154 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def fromDataMessage[A]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #154 (line in Coconut source)




__all__ = [  #165 (line in Coconut source)
    "ControlMessage",  #166 (line in Coconut source)
    "DataMessage",  #167 (line in Coconut source)
    "Message",  #168 (line in Coconut source)
    "ConnectionType",  #169 (line in Coconut source)
    "ConnectionException",  #170 (line in Coconut source)
    "CloseRequest",  #171 (line in Coconut source)
    "ConnectionClosed",  #172 (line in Coconut source)
    "ParseException",  #173 (line in Coconut source)
    "UnicodeException",  #174 (line in Coconut source)
    "decodeUtf8Strict",  #175 (line in Coconut source)
    "decodeUtf8Lenient",  #176 (line in Coconut source)
    "toLazyByteString",  #177 (line in Coconut source)
    "fromLazyByteString",  #178 (line in Coconut source)
    "fromDataMessage",  #179 (line in Coconut source)
    "Close",  #180 (line in Coconut source)
    "Ping",  #181 (line in Coconut source)
    "Pong",  #182 (line in Coconut source)
    "Text",  #183 (line in Coconut source)
    "Binary",  #184 (line in Coconut source)
    "Control",  #185 (line in Coconut source)
    "Data",  #186 (line in Coconut source)
    "ServerConnection",  #187 (line in Coconut source)
    "ClientConnection"]  #188 (line in Coconut source)
