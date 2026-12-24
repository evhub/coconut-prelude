#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe4274727

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../../prelude-source/Network/WebSockets/Hybi13/Demultiplex.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Hybi13.Demultiplex: putting messages back together from the frames
that they were sent in. Pings and the like can come in between a message's frames.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.types import nothing  #8 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import SizeLimit  #9 (line in Coconut source)
from prelude.Network.WebSockets.Connection.Options import atMostSizeLimit  #9 (line in Coconut source)
from prelude.Network.WebSockets.Types import Binary  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import Close  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import CloseRequest  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionException  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import Control  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import Data  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import DataMessage  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import Message  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import ParseException  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import Ping  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import Pong  #10 (line in Coconut source)
from prelude.Network.WebSockets.Types import Text  #10 (line in Coconut source)


class _coconut_union_FrameType(_coconut.union_base):  #26 (line in Coconut source)
    """
    data FrameType = ContinuationFrame | TextFrame | BinaryFrame | CloseFrame | PingFrame | PongFrame
    """  #29 (line in Coconut source)
    __slots__ = ()  #26 (line in Coconut source)
    if TYPE_CHECKING:  #26 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ContinuationFrame], _coconut.typing.Type[TextFrame], _coconut.typing.Type[BinaryFrame], _coconut.typing.Type[CloseFrame], _coconut.typing.Type[PingFrame], _coconut.typing.Type[PongFrame]], ...]]'  #26 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_FrameType]]'  #26 (line in Coconut source)
    else:  #26 (line in Coconut source)
        _coconut_union_variants = ('ContinuationFrame', 'TextFrame', 'BinaryFrame', 'CloseFrame', 'PingFrame', 'PongFrame')  #26 (line in Coconut source)
_coconut.class_named(_coconut_py_str('FrameType'))(_coconut_union_FrameType)  #26 (line in Coconut source)
class ContinuationFrame(_coconut_union_FrameType, _coconut.collections.namedtuple("ContinuationFrame", ()), _coconut.union_variant):  #30 (line in Coconut source)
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

class TextFrame(_coconut_union_FrameType, _coconut.collections.namedtuple("TextFrame", ()), _coconut.union_variant):  #31 (line in Coconut source)
    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ()  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)

class BinaryFrame(_coconut_union_FrameType, _coconut.collections.namedtuple("BinaryFrame", ()), _coconut.union_variant):  #32 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    _coconut_is_data = True  #32 (line in Coconut source)
    __match_args__ = ()  #32 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #32 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #32 (line in Coconut source)
    def __eq__(self, other):  #32 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #32 (line in Coconut source)
    if not TYPE_CHECKING:  #32 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #32 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #32 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #32 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #32 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #32 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #32 (line in Coconut source)

class CloseFrame(_coconut_union_FrameType, _coconut.collections.namedtuple("CloseFrame", ()), _coconut.union_variant):  #33 (line in Coconut source)
    __slots__ = ()  #33 (line in Coconut source)
    _coconut_is_data = True  #33 (line in Coconut source)
    __match_args__ = ()  #33 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #33 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #33 (line in Coconut source)
    def __eq__(self, other):  #33 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #33 (line in Coconut source)
    if not TYPE_CHECKING:  #33 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #33 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #33 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #33 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #33 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #33 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #33 (line in Coconut source)

class PingFrame(_coconut_union_FrameType, _coconut.collections.namedtuple("PingFrame", ()), _coconut.union_variant):  #34 (line in Coconut source)
    __slots__ = ()  #34 (line in Coconut source)
    _coconut_is_data = True  #34 (line in Coconut source)
    __match_args__ = ()  #34 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #34 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #34 (line in Coconut source)
    def __eq__(self, other):  #34 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #34 (line in Coconut source)
    if not TYPE_CHECKING:  #34 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #34 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #34 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #34 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #34 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #34 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #34 (line in Coconut source)

class PongFrame(_coconut_union_FrameType, _coconut.collections.namedtuple("PongFrame", ()), _coconut.union_variant):  #35 (line in Coconut source)
    __slots__ = ()  #35 (line in Coconut source)
    _coconut_is_data = True  #35 (line in Coconut source)
    __match_args__ = ()  #35 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #35 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #35 (line in Coconut source)
    def __eq__(self, other):  #35 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)



if TYPE_CHECKING:  #26 (line in Coconut source)
    FrameType = ContinuationFrame | TextFrame | BinaryFrame | CloseFrame | PingFrame | PongFrame  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_FrameType.__union_variants__ = (ContinuationFrame, TextFrame, BinaryFrame, CloseFrame, PingFrame, PongFrame)  #26 (line in Coconut source)
    _coconut_union_FrameType.__union__ = _coconut_union_FrameType  #26 (line in Coconut source)
    FrameType = _coconut_union_FrameType  #26 (line in Coconut source)

class Frame(_coconut.typing.NamedTuple("Frame", [("frameFin", 'bool'), ("frameRsv1", 'bool'), ("frameRsv2", 'bool'), ("frameRsv3", 'bool'), ("frameType", 'FrameType'), ("framePayload", 'bytes')])):  #38 (line in Coconut source)
    """
    data Frame = Frame {frameFin :: Bool, frameRsv1 :: Bool, frameRsv2 :: Bool, frameRsv3 :: Bool, frameType :: FrameType, framePayload :: ByteString}
    -- a part of a message, and whether it's the last one
    """  #44 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('frameFin', 'frameRsv1', 'frameRsv2', 'frameRsv3', 'frameType', 'framePayload')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #38 (line in Coconut source)
    if not TYPE_CHECKING:  #38 (line in Coconut source)
        frameFin: bool  #38 (line in Coconut source)
        frameRsv1: bool  #38 (line in Coconut source)
        frameRsv2: bool  #38 (line in Coconut source)
        frameRsv3: bool  #38 (line in Coconut source)
        frameType: FrameType  #38 (line in Coconut source)
        framePayload: bytes  #38 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #38 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #38 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #38 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #38 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #38 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (frameFin, frameRsv1, frameRsv2, frameRsv3, frameType, framePayload,) = _coconut.data_field_getters(6)  #38 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #38 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('frameFin', 'frameRsv1', 'frameRsv2', 'frameRsv3', 'frameType', 'framePayload'))  #38 (line in Coconut source)

class _coconut_union_DemultiplexState(_coconut.union_base):  #47 (line in Coconut source)
    """
    data DemultiplexState
    -- the frames so far of a message that isn't finished, if there is one
    """  #51 (line in Coconut source)
    __slots__ = ()  #47 (line in Coconut source)
    if TYPE_CHECKING:  #47 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoMessage], _coconut.typing.Type[Partial]], ...]]'  #47 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DemultiplexState]]'  #47 (line in Coconut source)
    else:  #47 (line in Coconut source)
        _coconut_union_variants = ('NoMessage', 'Partial')  #47 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DemultiplexState'))(_coconut_union_DemultiplexState)  #47 (line in Coconut source)
class NoMessage(_coconut_union_DemultiplexState, _coconut.collections.namedtuple("NoMessage", ()), _coconut.union_variant):  #52 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    _coconut_is_data = True  #52 (line in Coconut source)
    __match_args__ = ()  #52 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #52 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #52 (line in Coconut source)
    def __eq__(self, other):  #52 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #52 (line in Coconut source)
    def __hash__(self):  #52 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #52 (line in Coconut source)
    if not TYPE_CHECKING:  #52 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #52 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #52 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #52 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #52 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #52 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #52 (line in Coconut source)

class Partial(_coconut_union_DemultiplexState, _coconut.typing.NamedTuple("Partial", [("size", 'int'), ("pieces", 'T.Tuple[bytes, ...]'), ("first", 'Frame')]), _coconut.union_variant):  #53 (line in Coconut source)
    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('size', 'pieces', 'first')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        size: int  #53 (line in Coconut source)
        pieces: T.Tuple[bytes, ...]  #53 (line in Coconut source)
        first: Frame  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, pieces, first,) = _coconut.data_field_getters(3)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'pieces', 'first'))  #53 (line in Coconut source)


#: emptyDemultiplexState :: DemultiplexState
if TYPE_CHECKING:  #47 (line in Coconut source)
    DemultiplexState = NoMessage | Partial  #47 (line in Coconut source)
else:  #47 (line in Coconut source)
    _coconut_union_DemultiplexState.__union_variants__ = (NoMessage, Partial)  #47 (line in Coconut source)
    _coconut_union_DemultiplexState.__union__ = _coconut_union_DemultiplexState  #47 (line in Coconut source)
    DemultiplexState = _coconut_union_DemultiplexState  #47 (line in Coconut source)

emptyDemultiplexState: DemultiplexState = NoMessage()  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


class _coconut_union_DemultiplexResult(_coconut.union_base):  #60 (line in Coconut source)
    """
    data DemultiplexResult = DemultiplexSuccess Message | DemultiplexError ConnectionException | DemultiplexContinue
    """  #63 (line in Coconut source)
    __slots__ = ()  #60 (line in Coconut source)
    if TYPE_CHECKING:  #60 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DemultiplexSuccess], _coconut.typing.Type[DemultiplexError], _coconut.typing.Type[DemultiplexContinue]], ...]]'  #60 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DemultiplexResult]]'  #60 (line in Coconut source)
    else:  #60 (line in Coconut source)
        _coconut_union_variants = ('DemultiplexSuccess', 'DemultiplexError', 'DemultiplexContinue')  #60 (line in Coconut source)
_coconut.class_named(_coconut_py_str('DemultiplexResult'))(_coconut_union_DemultiplexResult)  #60 (line in Coconut source)
class DemultiplexSuccess(_coconut_union_DemultiplexResult, _coconut.typing.NamedTuple("DemultiplexSuccess", [("message", 'Message')]), _coconut.union_variant):  #64 (line in Coconut source)
    __slots__ = ()  #64 (line in Coconut source)
    _coconut_is_data = True  #64 (line in Coconut source)
    __match_args__ = ('message',)  #64 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #64 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #64 (line in Coconut source)
    def __eq__(self, other):  #64 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #64 (line in Coconut source)
    def __hash__(self):  #64 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #64 (line in Coconut source)
    if not TYPE_CHECKING:  #64 (line in Coconut source)
        message: Message  #64 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #64 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #64 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #64 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #64 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #64 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #64 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #64 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #64 (line in Coconut source)
class DemultiplexError(_coconut_union_DemultiplexResult, _coconut.typing.NamedTuple("DemultiplexError", [("error", 'ConnectionException')]), _coconut.union_variant):  #65 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('error',)  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        error: ConnectionException  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #65 (line in Coconut source)
class DemultiplexContinue(_coconut_union_DemultiplexResult, _coconut.collections.namedtuple("DemultiplexContinue", ()), _coconut.union_variant):  #66 (line in Coconut source)
    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ()  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)



if TYPE_CHECKING:  #60 (line in Coconut source)
    DemultiplexResult = DemultiplexSuccess | DemultiplexError | DemultiplexContinue  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    _coconut_union_DemultiplexResult.__union_variants__ = (DemultiplexSuccess, DemultiplexError, DemultiplexContinue)  #60 (line in Coconut source)
    _coconut_union_DemultiplexResult.__union__ = _coconut_union_DemultiplexResult  #60 (line in Coconut source)
    DemultiplexResult = _coconut_union_DemultiplexResult  #60 (line in Coconut source)

if TYPE_CHECKING:  #69 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", '(_coconut.typing.Tuple[DemultiplexResult, DemultiplexState])')  # type: _coconut.typing.TypeAlias  #69 (line in Coconut source)
else:  #69 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '(_coconut.typing.Tuple[DemultiplexResult, DemultiplexState])', _coconut.globals())  #69 (line in Coconut source)



_protocol_error: _Step = (DemultiplexError(CloseRequest(1002, b"Protocol Error")), emptyDemultiplexState)  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)


# Codes that the other side can't close a connection with:
_BAD_CODES = {1004, 1005, 1006, 1014, 1015, 1016, 1100, 2000, 2999, 5000, 65535}  #76 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def _parse_close(payload: bytes) -> Close:  #79 (line in Coconut source)
    code = int.from_bytes(payload[:2], "big")  #80 (line in Coconut source)
    if not payload:  #81 (line in Coconut source)
        return _coconut_tail_call_of(Close)(1000, b"")  #82 (line in Coconut source)
    if len(payload) == 1 or code < 1000 or code in _BAD_CODES:  #83 (line in Coconut source)
        return _coconut_tail_call_of(Close)(1002, b"")  #84 (line in Coconut source)
    return _coconut_tail_call_of(Close)(code, payload[2:])  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_close)  #79 (line in Coconut source)


if TYPE_CHECKING:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def demultiplex(limit: SizeLimit, state: DemultiplexState, frame: Frame) -> _Step:  #88 (line in Coconut source)
        """
    demultiplex :: SizeLimit -> DemultiplexState -> Frame -> (DemultiplexResult, DemultiplexState)
    -- what there is after another frame
    """  #88 (line in Coconut source)

        if _coconut.isinstance(frame, Frame) and _coconut.isinstance(frame.frameFin, _coconut.bool) and frame.frameFin is True and _coconut.isinstance(frame.frameRsv1, _coconut.bool) and frame.frameRsv1 is False and _coconut.isinstance(frame.frameRsv2, _coconut.bool) and frame.frameRsv2 is False and _coconut.isinstance(frame.frameRsv3, _coconut.bool) and frame.frameRsv3 is False and _coconut.isinstance(frame.frameType, PingFrame) and _coconut.bool():  #94 (line in Coconut source)
            _coconut_case_payload_0 = frame.framePayload  #94 (line in Coconut source)
            return (DemultiplexSuccess(Control(Ping(_coconut_case_payload_0))), state)  #95 (line in Coconut source)
        if _coconut.isinstance(frame, Frame) and _coconut.isinstance(frame.frameFin, _coconut.bool) and frame.frameFin is True and _coconut.isinstance(frame.frameRsv1, _coconut.bool) and frame.frameRsv1 is False and _coconut.isinstance(frame.frameRsv2, _coconut.bool) and frame.frameRsv2 is False and _coconut.isinstance(frame.frameRsv3, _coconut.bool) and frame.frameRsv3 is False and _coconut.isinstance(frame.frameType, PongFrame) and _coconut.bool():  #96 (line in Coconut source)
            _coconut_case_payload_1 = frame.framePayload  #96 (line in Coconut source)
            return (DemultiplexSuccess(Control(Pong(_coconut_case_payload_1))), state)  #97 (line in Coconut source)
        if _coconut.isinstance(frame, Frame) and _coconut.isinstance(frame.frameFin, _coconut.bool) and frame.frameFin is True and _coconut.isinstance(frame.frameRsv1, _coconut.bool) and frame.frameRsv1 is False and _coconut.isinstance(frame.frameRsv2, _coconut.bool) and frame.frameRsv2 is False and _coconut.isinstance(frame.frameRsv3, _coconut.bool) and frame.frameRsv3 is False and _coconut.isinstance(frame.frameType, CloseFrame) and _coconut.bool():  #98 (line in Coconut source)
            _coconut_case_payload_2 = frame.framePayload  #98 (line in Coconut source)
            return (DemultiplexSuccess(Control(_parse_close(_coconut_case_payload_2))), emptyDemultiplexState)  #99 (line in Coconut source)
        if _coconut.isinstance(state, NoMessage) and _coconut.isinstance(frame, Frame) and (_coconut.isinstance(frame.frameType, TextFrame) or _coconut.isinstance(frame.frameType, BinaryFrame)) and _coconut.bool():  #100 (line in Coconut source)
            first = frame  #100 (line in Coconut source)
            return _joined(limit, Partial(0, (), first), first)  #101 (line in Coconut source)
        if _coconut.isinstance(state, Partial) and _coconut.isinstance(frame, Frame) and _coconut.isinstance(frame.frameRsv1, _coconut.bool) and frame.frameRsv1 is False and _coconut.isinstance(frame.frameRsv2, _coconut.bool) and frame.frameRsv2 is False and _coconut.isinstance(frame.frameRsv3, _coconut.bool) and frame.frameRsv3 is False and _coconut.isinstance(frame.frameType, ContinuationFrame) and _coconut.bool():  #102 (line in Coconut source)
            _coconut_case_state_0 = state  #102 (line in Coconut source)
            _coconut_case_frame_0 = frame  #102 (line in Coconut source)
            return _joined(limit, _coconut_case_state_0, _coconut_case_frame_0)  #103 (line in Coconut source)
        return _protocol_error  #104 (line in Coconut source)


else:  #88 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    @_coconut_match_params('0 limit, state, frame', {"limit": 'SizeLimit', "state": 'DemultiplexState', "frame": 'Frame', "return": '_Step'})  #92 (line in Coconut source)
    def demultiplex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #88 (line in Coconut source)
        """
    demultiplex :: SizeLimit -> DemultiplexState -> Frame -> (DemultiplexResult, DemultiplexState)
    -- what there is after another frame
    """  #88 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #88 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #88 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #88 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #88 (line in Coconut source)
        if not _coconut_match_check_0:  #94 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #94 (line in Coconut source)
                _coconut_match_set_name_state = _coconut_match_args[1]  #94 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[2]  #94 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Frame):  #94 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Frame and _coconut.len(_coconut_match_temp_0) == 6 else _coconut_match_data_fields(_coconut_match_temp_0, Frame, 'Frame', 6)  #94 (line in Coconut source)
                    if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] is True) and (_coconut_match_temp_1[1] is False) and (_coconut_match_temp_1[2] is False) and (_coconut_match_temp_1[3] is False):  #94 (line in Coconut source)
                        _coconut_match_temp_2 = _coconut_match_temp_1[4]  #94 (line in Coconut source)
                        _coconut_match_set_name_payload = _coconut_match_temp_1[5]  #94 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_2, PingFrame):  #94 (line in Coconut source)
                            _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PingFrame and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, PingFrame, 'PingFrame', 0)  #94 (line in Coconut source)
                            if _coconut_match_temp_3 is not None:  #94 (line in Coconut source)
                                if not _coconut_match_kwargs:  #94 (line in Coconut source)
                                    _coconut_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_match_check_0:  #94 (line in Coconut source)
                state = _coconut_match_set_name_state  #94 (line in Coconut source)
                payload = _coconut_match_set_name_payload  #94 (line in Coconut source)

                return (DemultiplexSuccess(Control(Ping(payload))), state)  #95 (line in Coconut source)

        if not _coconut_match_check_0:  #96 (line in Coconut source)
            if not TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], Frame)) if _coconut_match_args_len == 3 else False  #96 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #96 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #96 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #96 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #96 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_4, Frame):  #96 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Frame and _coconut.len(_coconut_match_temp_4) == 6 else _coconut_match_data_fields(_coconut_match_temp_4, Frame, 'Frame', 6)  #96 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] is True) and (_coconut_match_temp_5[1] is False) and (_coconut_match_temp_5[2] is False) and (_coconut_match_temp_5[3] is False):  #96 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[4]  #96 (line in Coconut source)
                            _coconut_match_set_name_payload = _coconut_match_temp_5[5]  #96 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, PongFrame):  #96 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PongFrame and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, PongFrame, 'PongFrame', 0)  #96 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #96 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #96 (line in Coconut source)
                                        _coconut_match_check_0 = True  #96 (line in Coconut source)
                if _coconut_match_check_0:  #96 (line in Coconut source)
                    state = _coconut_match_set_name_state  #96 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #96 (line in Coconut source)

                    return (DemultiplexSuccess(Control(Pong(payload))), state)  #97 (line in Coconut source)

        if not _coconut_match_check_0:  #98 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #98 (line in Coconut source)
                if _coconut_match_args_len == 3:  #98 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #98 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_8, Frame):  #98 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Frame and _coconut.len(_coconut_match_temp_8) == 6 else _coconut_match_data_fields(_coconut_match_temp_8, Frame, 'Frame', 6)  #98 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[0] is True) and (_coconut_match_temp_9[1] is False) and (_coconut_match_temp_9[2] is False) and (_coconut_match_temp_9[3] is False):  #98 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[4]  #98 (line in Coconut source)
                            _coconut_match_set_name_payload = _coconut_match_temp_9[5]  #98 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, CloseFrame):  #98 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is CloseFrame and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, CloseFrame, 'CloseFrame', 0)  #98 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #98 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #98 (line in Coconut source)
                                        _coconut_match_check_0 = True  #98 (line in Coconut source)
                if _coconut_match_check_0:  #98 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #98 (line in Coconut source)

                    return (DemultiplexSuccess(Control(_parse_close(payload))), emptyDemultiplexState)  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("limit" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("first" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #100 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #100 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("first")  #100 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, NoMessage)) and (_coconut.isinstance(_coconut_match_temp_13, Frame)):  #100 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is NoMessage and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, NoMessage, 'NoMessage', 0)  #100 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_13  #100 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Frame and _coconut.len(_coconut_match_temp_13) == 6 else _coconut_match_data_fields(_coconut_match_temp_13, Frame, 'Frame', 6)  #100 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #100 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[4]  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                _coconut_match_check_0 = False  #100 (line in Coconut source)
                if not _coconut_match_check_0:  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, TextFrame):  #100 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is TextFrame and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, TextFrame, 'TextFrame', 0)  #100 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)

                if not _coconut_match_check_0:  #100 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16  #100 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, BinaryFrame):  #100 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is BinaryFrame and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, BinaryFrame, 'BinaryFrame', 0)  #100 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)


            if _coconut_match_check_0:  #100 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #100 (line in Coconut source)
                first = _coconut_match_set_name_first  #100 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(limit, Partial(0, (), first), first)  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("frame" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #102 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #102 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("frame")  #102 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, Partial)) and (_coconut.isinstance(_coconut_match_temp_22, Frame)):  #102 (line in Coconut source)
                    _coconut_match_set_name_limit = _coconut_match_temp_20  #102 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_21  #102 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Partial and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, Partial, 'Partial', 3)  #102 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_22  #102 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Frame and _coconut.len(_coconut_match_temp_22) == 6 else _coconut_match_data_fields(_coconut_match_temp_22, Frame, 'Frame', 6)  #102 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None) and (_coconut_match_temp_24[1] is False) and (_coconut_match_temp_24[2] is False) and (_coconut_match_temp_24[3] is False):  #102 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24[4]  #102 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_25, ContinuationFrame):  #102 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is ContinuationFrame and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, ContinuationFrame, 'ContinuationFrame', 0)  #102 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #102 (line in Coconut source)
                                if not _coconut_match_kwargs:  #102 (line in Coconut source)
                                    _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #102 (line in Coconut source)
                state = _coconut_match_set_name_state  #102 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #102 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(limit, state, frame)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 3:  #104 (line in Coconut source)
                if not _coconut_match_kwargs:  #104 (line in Coconut source)
                    _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)

                return _protocol_error  #104 (line in Coconut source)



        if _coconut_match_check_0 is False:  #88 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def demultiplex:', _coconut_match_args, _coconut_match_kwargs)  #88 (line in Coconut source)




def _joined(limit: SizeLimit, state: Partial, frame: Frame) -> _Step:  #107 (line in Coconut source)
    size = state.size + len(frame.framePayload)  #108 (line in Coconut source)
    pieces = (*state.pieces, frame.framePayload)  #109 (line in Coconut source)
    if not atMostSizeLimit(size, limit):  #110 (line in Coconut source)
        return (DemultiplexError(ParseException(f"Message of size {size} exceeded limit")), emptyDemultiplexState)  #111 (line in Coconut source)
    if not frame.frameFin:  #112 (line in Coconut source)
        return (DemultiplexContinue(), Partial(size, pieces, state.first))  #113 (line in Coconut source)
    return (DemultiplexSuccess(_message(state.first, b"".join(pieces))), emptyDemultiplexState)  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #107 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _message(first: Frame, payload: bytes) -> Message:  #117 (line in Coconut source)
    _coconut_where_data_0: DataMessage = Text(payload, nothing) if first.frameType == TextFrame() else Binary(payload)  #119 (line in Coconut source)


    return _coconut_tail_call_of(Data)(_coconut_where_data_0, first.frameRsv1, first.frameRsv2, first.frameRsv3)  #118 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #117 (line in Coconut source)


__all__ = [  #122 (line in Coconut source)
    "FrameType",  #123 (line in Coconut source)
    "Frame",  #124 (line in Coconut source)
    "DemultiplexState",  #125 (line in Coconut source)
    "emptyDemultiplexState",  #126 (line in Coconut source)
    "DemultiplexResult",  #127 (line in Coconut source)
    "demultiplex",  #128 (line in Coconut source)
    "ContinuationFrame",  #129 (line in Coconut source)
    "TextFrame",  #130 (line in Coconut source)
    "BinaryFrame",  #131 (line in Coconut source)
    "CloseFrame",  #132 (line in Coconut source)
    "PingFrame",  #133 (line in Coconut source)
    "PongFrame",  #134 (line in Coconut source)
    "NoMessage",  #135 (line in Coconut source)
    "Partial",  #136 (line in Coconut source)
    "DemultiplexSuccess",  #137 (line in Coconut source)
    "DemultiplexError",  #138 (line in Coconut source)
    "DemultiplexContinue"]  #139 (line in Coconut source)
