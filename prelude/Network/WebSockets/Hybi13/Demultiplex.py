#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ad2fb58

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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
if not TYPE_CHECKING: _coconut_union_FrameType = _coconut.class_named(_coconut_py_str('FrameType'))(_coconut_union_FrameType)  #26 (line in Coconut source)
class ContinuationFrame(_coconut_union_FrameType, _coconut.collections.namedtuple("ContinuationFrame", ()), _coconut.union_variant):  #30 (line in Coconut source)
    __slots__ = ()  #30 (line in Coconut source)
    _coconut_is_data = True  #30 (line in Coconut source)
    __match_args__ = ()  #30 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #30 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #30 (line in Coconut source)
    def __eq__(self, other):  #30 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #30 (line in Coconut source)
    def __hash__(self):  #30 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #30 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #32 (line in Coconut source)
    def __hash__(self):  #32 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #32 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #33 (line in Coconut source)
    def __hash__(self):  #33 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #33 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #34 (line in Coconut source)
    def __hash__(self):  #34 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #34 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #35 (line in Coconut source)
    def __hash__(self):  #35 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #35 (line in Coconut source)
    if not TYPE_CHECKING:  #35 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #35 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #35 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #35 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #35 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #35 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #35 (line in Coconut source)



if TYPE_CHECKING:  #26 (line in Coconut source)
    FrameType: _coconut.typing.TypeAlias = ContinuationFrame | TextFrame | BinaryFrame | CloseFrame | PingFrame | PongFrame  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    _coconut_union_FrameType.__union_variants__ = (ContinuationFrame, TextFrame, BinaryFrame, CloseFrame, PingFrame, PongFrame)  #26 (line in Coconut source)
    _coconut_union_FrameType.__union__ = _coconut_union_FrameType  #26 (line in Coconut source)
    FrameType = _coconut_union_FrameType  #26 (line in Coconut source)

class Frame(_coconut.NamedTuple("Frame", [("frameFin", 'bool'), ("frameRsv1", 'bool'), ("frameRsv2", 'bool'), ("frameRsv3", 'bool'), ("frameType", 'FrameType'), ("framePayload", 'bytes')])):  #38 (line in Coconut source)
    """
    data Frame = Frame {frameFin :: Bool, frameRsv1 :: Bool, frameRsv2 :: Bool, frameRsv3 :: Bool, frameType :: FrameType, framePayload :: ByteString}
    -- a part of a message, and whether it's the last one
    """  #49 (line in Coconut source)


    __slots__ = ()  #38 (line in Coconut source)
    _coconut_is_data = True  #38 (line in Coconut source)
    __match_args__ = ('frameFin', 'frameRsv1', 'frameRsv2', 'frameRsv3', 'frameType', 'framePayload')  #38 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #38 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #38 (line in Coconut source)
    def __eq__(self, other):  #38 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #38 (line in Coconut source)
    def __hash__(self):  #38 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #38 (line in Coconut source)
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

class _coconut_union_DemultiplexState(_coconut.union_base):  #52 (line in Coconut source)
    """
    data DemultiplexState
    -- the frames so far of a message that isn't finished, if there is one
    """  #56 (line in Coconut source)
    __slots__ = ()  #52 (line in Coconut source)
    if TYPE_CHECKING:  #52 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[NoMessage], _coconut.typing.Type[Partial]], ...]]'  #52 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DemultiplexState]]'  #52 (line in Coconut source)
    else:  #52 (line in Coconut source)
        _coconut_union_variants = ('NoMessage', 'Partial')  #52 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DemultiplexState = _coconut.class_named(_coconut_py_str('DemultiplexState'))(_coconut_union_DemultiplexState)  #52 (line in Coconut source)
class NoMessage(_coconut_union_DemultiplexState, _coconut.collections.namedtuple("NoMessage", ()), _coconut.union_variant):  #57 (line in Coconut source)
    __slots__ = ()  #57 (line in Coconut source)
    _coconut_is_data = True  #57 (line in Coconut source)
    __match_args__ = ()  #57 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #57 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #57 (line in Coconut source)
    def __eq__(self, other):  #57 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #57 (line in Coconut source)
    def __hash__(self):  #57 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #57 (line in Coconut source)
    if not TYPE_CHECKING:  #57 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #57 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #57 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #57 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #57 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #57 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #57 (line in Coconut source)

class Partial(_coconut_union_DemultiplexState, _coconut.NamedTuple("Partial", [("size", 'int'), ("pieces", 'T.Tuple[bytes, ...]'), ("first", 'Frame')]), _coconut.union_variant):  #58 (line in Coconut source)
    __slots__ = ()  #58 (line in Coconut source)
    _coconut_is_data = True  #58 (line in Coconut source)
    __match_args__ = ('size', 'pieces', 'first')  #58 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #58 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #58 (line in Coconut source)
    def __eq__(self, other):  #58 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #58 (line in Coconut source)
    def __hash__(self):  #58 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #58 (line in Coconut source)
    if not TYPE_CHECKING:  #58 (line in Coconut source)
        size: int  #58 (line in Coconut source)
        pieces: T.Tuple[bytes, ...]  #58 (line in Coconut source)
        first: Frame  #58 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #58 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #58 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #58 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #58 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #58 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size, pieces, first,) = _coconut.data_field_getters(3)  #58 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #58 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size', 'pieces', 'first'))  #58 (line in Coconut source)


#: emptyDemultiplexState :: DemultiplexState
if TYPE_CHECKING:  #52 (line in Coconut source)
    DemultiplexState: _coconut.typing.TypeAlias = NoMessage | Partial  #52 (line in Coconut source)
else:  #52 (line in Coconut source)
    _coconut_union_DemultiplexState.__union_variants__ = (NoMessage, Partial)  #52 (line in Coconut source)
    _coconut_union_DemultiplexState.__union__ = _coconut_union_DemultiplexState  #52 (line in Coconut source)
    DemultiplexState = _coconut_union_DemultiplexState  #52 (line in Coconut source)

emptyDemultiplexState: DemultiplexState = NoMessage()  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)


class _coconut_union_DemultiplexResult(_coconut.union_base):  #65 (line in Coconut source)
    """
    data DemultiplexResult = DemultiplexSuccess Message | DemultiplexError ConnectionException | DemultiplexContinue
    """  #68 (line in Coconut source)
    __slots__ = ()  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[DemultiplexSuccess], _coconut.typing.Type[DemultiplexError], _coconut.typing.Type[DemultiplexContinue]], ...]]'  #65 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_DemultiplexResult]]'  #65 (line in Coconut source)
    else:  #65 (line in Coconut source)
        _coconut_union_variants = ('DemultiplexSuccess', 'DemultiplexError', 'DemultiplexContinue')  #65 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_DemultiplexResult = _coconut.class_named(_coconut_py_str('DemultiplexResult'))(_coconut_union_DemultiplexResult)  #65 (line in Coconut source)
class DemultiplexSuccess(_coconut_union_DemultiplexResult, _coconut.NamedTuple("DemultiplexSuccess", [("message", 'Message')]), _coconut.union_variant):  #69 (line in Coconut source)
    __slots__ = ()  #69 (line in Coconut source)
    _coconut_is_data = True  #69 (line in Coconut source)
    __match_args__ = ('message',)  #69 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #69 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #69 (line in Coconut source)
    def __eq__(self, other):  #69 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #69 (line in Coconut source)
    def __hash__(self):  #69 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #69 (line in Coconut source)
    if not TYPE_CHECKING:  #69 (line in Coconut source)
        message: Message  #69 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #69 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #69 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #69 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #69 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #69 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #69 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #69 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #69 (line in Coconut source)
class DemultiplexError(_coconut_union_DemultiplexResult, _coconut.NamedTuple("DemultiplexError", [("error", 'ConnectionException')]), _coconut.union_variant):  #70 (line in Coconut source)
    __slots__ = ()  #70 (line in Coconut source)
    _coconut_is_data = True  #70 (line in Coconut source)
    __match_args__ = ('error',)  #70 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #70 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #70 (line in Coconut source)
    def __eq__(self, other):  #70 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #70 (line in Coconut source)
    def __hash__(self):  #70 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #70 (line in Coconut source)
    if not TYPE_CHECKING:  #70 (line in Coconut source)
        error: ConnectionException  #70 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #70 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #70 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #70 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #70 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #70 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (error,) = _coconut.data_field_getters(1)  #70 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #70 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('error',))  #70 (line in Coconut source)
class DemultiplexContinue(_coconut_union_DemultiplexResult, _coconut.collections.namedtuple("DemultiplexContinue", ()), _coconut.union_variant):  #71 (line in Coconut source)
    __slots__ = ()  #71 (line in Coconut source)
    _coconut_is_data = True  #71 (line in Coconut source)
    __match_args__ = ()  #71 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #71 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #71 (line in Coconut source)
    def __eq__(self, other):  #71 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #71 (line in Coconut source)
    def __hash__(self):  #71 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #71 (line in Coconut source)
    if not TYPE_CHECKING:  #71 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #71 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #71 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #71 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #71 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #71 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #71 (line in Coconut source)



if TYPE_CHECKING:  #65 (line in Coconut source)
    DemultiplexResult: _coconut.typing.TypeAlias = DemultiplexSuccess | DemultiplexError | DemultiplexContinue  #65 (line in Coconut source)
else:  #65 (line in Coconut source)
    _coconut_union_DemultiplexResult.__union_variants__ = (DemultiplexSuccess, DemultiplexError, DemultiplexContinue)  #65 (line in Coconut source)
    _coconut_union_DemultiplexResult.__union__ = _coconut_union_DemultiplexResult  #65 (line in Coconut source)
    DemultiplexResult = _coconut_union_DemultiplexResult  #65 (line in Coconut source)

if TYPE_CHECKING:  #74 (line in Coconut source)
    _Step = _coconut.TypeAliasType("_Step", '(_coconut.typing.Tuple[DemultiplexResult, DemultiplexState])')  # type: _coconut.typing.TypeAlias  #74 (line in Coconut source)
else:  #74 (line in Coconut source)
    _Step = _coconut_type_alias('_Step', '(_coconut.typing.Tuple[DemultiplexResult, DemultiplexState])', _coconut.globals())  #74 (line in Coconut source)



_protocol_error: _Step = (  #77 (line in Coconut source)
    DemultiplexError(CloseRequest(1002, b"Protocol Error")), emptyDemultiplexState)  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)


# Codes that the other side can't close a connection with:
_BAD_CODES = {1004, 1005, 1006, 1014, 1015, 1016, 1100, 2000, 2999, 5000, 65535}  #83 (line in Coconut source)


@_coconut_tco  #86 (line in Coconut source)
def _parse_close(payload: bytes) -> Close:  #86 (line in Coconut source)
    code = int.from_bytes(payload[:2], "big")  #87 (line in Coconut source)
    if not payload:  #88 (line in Coconut source)
        return _coconut_tail_call_of(Close)(1000, b"")  #89 (line in Coconut source)
    if len(payload) == 1 or code < 1000 or code in _BAD_CODES:  #90 (line in Coconut source)
        return _coconut_tail_call_of(Close)(1002, b"")  #91 (line in Coconut source)
    return _coconut_tail_call_of(Close)(code, payload[2:])  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_close)  #86 (line in Coconut source)


if TYPE_CHECKING:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    def demultiplex(limit: SizeLimit, state: DemultiplexState, frame: Frame) -> _Step:  #95 (line in Coconut source)
        """
    demultiplex :: SizeLimit -> DemultiplexState -> Frame -> (DemultiplexResult, DemultiplexState)
    -- what there is after another frame
    """  #95 (line in Coconut source)

        if _coconut.isinstance(frame, Frame) and _coconut.isinstance(frame.frameFin, _coconut.bool) and frame.frameFin is True and _coconut.isinstance(frame.frameRsv1, _coconut.bool) and frame.frameRsv1 is False and _coconut.isinstance(frame.frameRsv2, _coconut.bool) and frame.frameRsv2 is False and _coconut.isinstance(frame.frameRsv3, _coconut.bool) and frame.frameRsv3 is False and _coconut.isinstance(frame.frameType, PingFrame) and _coconut.bool():  #101 (line in Coconut source)
            _coconut_case_payload_0 = frame.framePayload  #101 (line in Coconut source)
            return (DemultiplexSuccess(Control(Ping(_coconut_case_payload_0))), state)  #102 (line in Coconut source)
        if _coconut.isinstance(frame, Frame) and _coconut.isinstance(frame.frameFin, _coconut.bool) and frame.frameFin is True and _coconut.isinstance(frame.frameRsv1, _coconut.bool) and frame.frameRsv1 is False and _coconut.isinstance(frame.frameRsv2, _coconut.bool) and frame.frameRsv2 is False and _coconut.isinstance(frame.frameRsv3, _coconut.bool) and frame.frameRsv3 is False and _coconut.isinstance(frame.frameType, PongFrame) and _coconut.bool():  #103 (line in Coconut source)
            _coconut_case_payload_1 = frame.framePayload  #103 (line in Coconut source)
            return (DemultiplexSuccess(Control(Pong(_coconut_case_payload_1))), state)  #104 (line in Coconut source)
        if _coconut.isinstance(frame, Frame) and _coconut.isinstance(frame.frameFin, _coconut.bool) and frame.frameFin is True and _coconut.isinstance(frame.frameRsv1, _coconut.bool) and frame.frameRsv1 is False and _coconut.isinstance(frame.frameRsv2, _coconut.bool) and frame.frameRsv2 is False and _coconut.isinstance(frame.frameRsv3, _coconut.bool) and frame.frameRsv3 is False and _coconut.isinstance(frame.frameType, CloseFrame) and _coconut.bool():  #105 (line in Coconut source)
            _coconut_case_payload_2 = frame.framePayload  #105 (line in Coconut source)
            return (DemultiplexSuccess(Control(_parse_close(_coconut_case_payload_2))), emptyDemultiplexState)  #106 (line in Coconut source)
        if _coconut.isinstance(state, NoMessage) and _coconut.isinstance(frame,  #109 (line in Coconut source)
            Frame) and (_coconut.isinstance(frame.frameType, TextFrame) or _coconut.isinstance(frame.frameType, BinaryFrame)) and _coconut.bool():  #110 (line in Coconut source)
            first = frame  #110 (line in Coconut source)
            return _joined(limit, Partial(0, (), first), first)  #112 (line in Coconut source)
        if _coconut.isinstance(state, Partial) and _coconut.isinstance(frame, Frame) and _coconut.isinstance(frame.frameRsv1, _coconut.bool) and frame.frameRsv1 is False and _coconut.isinstance(frame.frameRsv2, _coconut.bool) and frame.frameRsv2 is False and _coconut.isinstance(frame.frameRsv3, _coconut.bool) and frame.frameRsv3 is False and _coconut.isinstance(frame.frameType, ContinuationFrame) and _coconut.bool():  #115 (line in Coconut source)
            _coconut_case_state_0 = state  #115 (line in Coconut source)
            _coconut_case_frame_0 = frame  #116 (line in Coconut source)
            return _joined(limit, _coconut_case_state_0, _coconut_case_frame_0)  #118 (line in Coconut source)
        return _protocol_error  #119 (line in Coconut source)


else:  #95 (line in Coconut source)
    @_coconut_tco  #95 (line in Coconut source)
    @_coconut_match_params('0 limit, state, frame', {"limit": 'SizeLimit', "state": 'DemultiplexState', "frame": 'Frame', "return": '_Step'})  #95 (line in Coconut source)
    def demultiplex(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #95 (line in Coconut source)
        """
    demultiplex :: SizeLimit -> DemultiplexState -> Frame -> (DemultiplexResult, DemultiplexState)
    -- what there is after another frame
    """  #95 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #95 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #95 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #95 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #95 (line in Coconut source)
        if not _coconut_match_check_0:  #101 (line in Coconut source)
            if not TYPE_CHECKING:  #101 (line in Coconut source)
                _coconut_case_fact_0 = (_coconut.isinstance(_coconut_match_args[2], Frame)) if _coconut_match_args_len == 3 else False  #101 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #101 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #101 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #101 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[2]  #101 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_0, Frame)):  #101 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is Frame and _coconut.len(_coconut_match_temp_0) == 6 else _coconut_match_data_fields(_coconut_match_temp_0, Frame, 'Frame', 6)  #101 (line in Coconut source)
                        if (_coconut_match_temp_1 is not None) and (_coconut_match_temp_1[0] is True) and (_coconut_match_temp_1[1] is False) and (_coconut_match_temp_1[2] is False) and (_coconut_match_temp_1[3] is False):  #101 (line in Coconut source)
                            _coconut_match_temp_2 = _coconut_match_temp_1[4]  #101 (line in Coconut source)
                            _coconut_match_set_name_payload = _coconut_match_temp_1[5]  #101 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_2, PingFrame):  #101 (line in Coconut source)
                                _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is PingFrame and _coconut.len(_coconut_match_temp_2) == 0 else _coconut_match_data_fields(_coconut_match_temp_2, PingFrame, 'PingFrame', 0)  #101 (line in Coconut source)
                                if _coconut_match_temp_3 is not None:  #101 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #101 (line in Coconut source)
                                        _coconut_match_check_0 = True  #101 (line in Coconut source)
                if _coconut_match_check_0:  #101 (line in Coconut source)
                    state = _coconut_match_set_name_state  #101 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #101 (line in Coconut source)

                    return (DemultiplexSuccess(Control(Ping(payload))), state)  #102 (line in Coconut source)

        if not _coconut_match_check_0:  #103 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #103 (line in Coconut source)
                if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("state" not in _coconut_match_kwargs):  #103 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_args[1]  #103 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[2]  #103 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_4, Frame)):  #103 (line in Coconut source)
                        _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is Frame and _coconut.len(_coconut_match_temp_4) == 6 else _coconut_match_data_fields(_coconut_match_temp_4, Frame, 'Frame', 6)  #103 (line in Coconut source)
                        if (_coconut_match_temp_5 is not None) and (_coconut_match_temp_5[0] is True) and (_coconut_match_temp_5[1] is False) and (_coconut_match_temp_5[2] is False) and (_coconut_match_temp_5[3] is False):  #103 (line in Coconut source)
                            _coconut_match_temp_6 = _coconut_match_temp_5[4]  #103 (line in Coconut source)
                            _coconut_match_set_name_payload = _coconut_match_temp_5[5]  #103 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_6, PongFrame):  #103 (line in Coconut source)
                                _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is PongFrame and _coconut.len(_coconut_match_temp_6) == 0 else _coconut_match_data_fields(_coconut_match_temp_6, PongFrame, 'PongFrame', 0)  #103 (line in Coconut source)
                                if _coconut_match_temp_7 is not None:  #103 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #103 (line in Coconut source)
                                        _coconut_match_check_0 = True  #103 (line in Coconut source)
                if _coconut_match_check_0:  #103 (line in Coconut source)
                    state = _coconut_match_set_name_state  #103 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #103 (line in Coconut source)

                    return (DemultiplexSuccess(Control(Pong(payload))), state)  #104 (line in Coconut source)

        if not _coconut_match_check_0:  #105 (line in Coconut source)
            if TYPE_CHECKING or _coconut_case_fact_0:  #105 (line in Coconut source)
                if _coconut_match_args_len == 3:  #105 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[2]  #105 (line in Coconut source)
                    if (not TYPE_CHECKING or _coconut.isinstance(_coconut_match_temp_8, Frame)):  #105 (line in Coconut source)
                        _coconut_match_temp_9 = _coconut_match_temp_8 if _coconut_type(_coconut_match_temp_8) is Frame and _coconut.len(_coconut_match_temp_8) == 6 else _coconut_match_data_fields(_coconut_match_temp_8, Frame, 'Frame', 6)  #105 (line in Coconut source)
                        if (_coconut_match_temp_9 is not None) and (_coconut_match_temp_9[0] is True) and (_coconut_match_temp_9[1] is False) and (_coconut_match_temp_9[2] is False) and (_coconut_match_temp_9[3] is False):  #105 (line in Coconut source)
                            _coconut_match_temp_10 = _coconut_match_temp_9[4]  #105 (line in Coconut source)
                            _coconut_match_set_name_payload = _coconut_match_temp_9[5]  #105 (line in Coconut source)
                            if _coconut.isinstance(_coconut_match_temp_10, CloseFrame):  #105 (line in Coconut source)
                                _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is CloseFrame and _coconut.len(_coconut_match_temp_10) == 0 else _coconut_match_data_fields(_coconut_match_temp_10, CloseFrame, 'CloseFrame', 0)  #105 (line in Coconut source)
                                if _coconut_match_temp_11 is not None:  #105 (line in Coconut source)
                                    if not _coconut_match_kwargs:  #105 (line in Coconut source)
                                        _coconut_match_check_0 = True  #105 (line in Coconut source)
                if _coconut_match_check_0:  #105 (line in Coconut source)
                    payload = _coconut_match_set_name_payload  #105 (line in Coconut source)

                    return (DemultiplexSuccess(Control(_parse_close(payload))), emptyDemultiplexState)  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("limit" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("first" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_set_name_limit = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[1]  #107 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("first")  #107 (line in Coconut source)
                if (  #107 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_12,  #108 (line in Coconut source)
                    NoMessage)) and (_coconut.isinstance(_coconut_match_temp_13, Frame)):  #109 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_12 if _coconut_type(_coconut_match_temp_12) is NoMessage and _coconut.len(_coconut_match_temp_12) == 0 else _coconut_match_data_fields(_coconut_match_temp_12, NoMessage, 'NoMessage', 0)  #107 (line in Coconut source)
                    _coconut_match_set_name_first = _coconut_match_temp_13  #107 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is Frame and _coconut.len(_coconut_match_temp_13) == 6 else _coconut_match_data_fields(_coconut_match_temp_13, Frame, 'Frame', 6)  #107 (line in Coconut source)
                    if (_coconut_match_temp_14 is not None) and (_coconut_match_temp_15 is not None):  #107 (line in Coconut source)
                        _coconut_match_temp_16 = _coconut_match_temp_15[4]  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                _coconut_match_check_0 = False  #107 (line in Coconut source)
                if not _coconut_match_check_0:  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, TextFrame):  #107 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is TextFrame and _coconut.len(_coconut_match_temp_16) == 0 else _coconut_match_data_fields(_coconut_match_temp_16, TextFrame, 'TextFrame', 0)  #107 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)

                if not _coconut_match_check_0:  #107 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_16  #107 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_18, BinaryFrame):  #107 (line in Coconut source)
                        _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is BinaryFrame and _coconut.len(_coconut_match_temp_18) == 0 else _coconut_match_data_fields(_coconut_match_temp_18, BinaryFrame, 'BinaryFrame', 0)  #107 (line in Coconut source)
                        if _coconut_match_temp_19 is not None:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)

            if _coconut_match_check_0:  #107 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #107 (line in Coconut source)
                first = _coconut_match_set_name_first  #107 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(limit, Partial(0, (), first), first)  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("limit" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("state" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("frame" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("limit")  #113 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("state")  #113 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("frame")  #113 (line in Coconut source)
                if (  #113 (line in Coconut source)
                    _coconut.isinstance(_coconut_match_temp_21,  #114 (line in Coconut source)
                    Partial)) and (_coconut.isinstance(_coconut_match_temp_22, Frame)):  #115 (line in Coconut source)
                    _coconut_match_set_name_limit = _coconut_match_temp_20  #113 (line in Coconut source)
                    _coconut_match_set_name_state = _coconut_match_temp_21  #113 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_21 if _coconut_type(_coconut_match_temp_21) is Partial and _coconut.len(_coconut_match_temp_21) == 3 else _coconut_match_data_fields(_coconut_match_temp_21, Partial, 'Partial', 3)  #113 (line in Coconut source)
                    _coconut_match_set_name_frame = _coconut_match_temp_22  #113 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is Frame and _coconut.len(_coconut_match_temp_22) == 6 else _coconut_match_data_fields(_coconut_match_temp_22, Frame, 'Frame', 6)  #113 (line in Coconut source)
                    if (_coconut_match_temp_23 is not None) and (_coconut_match_temp_24 is not None) and (_coconut_match_temp_24[1] is False) and (_coconut_match_temp_24[2] is False) and (_coconut_match_temp_24[3] is False):  #113 (line in Coconut source)
                        _coconut_match_temp_25 = _coconut_match_temp_24[4]  #113 (line in Coconut source)
                        if _coconut.isinstance(_coconut_match_temp_25, ContinuationFrame):  #113 (line in Coconut source)
                            _coconut_match_temp_26 = _coconut_match_temp_25 if _coconut_type(_coconut_match_temp_25) is ContinuationFrame and _coconut.len(_coconut_match_temp_25) == 0 else _coconut_match_data_fields(_coconut_match_temp_25, ContinuationFrame, 'ContinuationFrame', 0)  #113 (line in Coconut source)
                            if _coconut_match_temp_26 is not None:  #113 (line in Coconut source)
                                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #113 (line in Coconut source)
                state = _coconut_match_set_name_state  #113 (line in Coconut source)
                frame = _coconut_match_set_name_frame  #113 (line in Coconut source)

                return _coconut_tail_call_of(_joined)(limit, state, frame)  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3:  #119 (line in Coconut source)
                if not _coconut_match_kwargs:  #119 (line in Coconut source)
                    _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)

                return _protocol_error  #119 (line in Coconut source)



        if _coconut_match_check_0 is False:  #95 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def demultiplex', _coconut_match_args, _coconut_match_kwargs)  #95 (line in Coconut source)




def _joined(limit: SizeLimit, state: Partial, frame: Frame) -> _Step:  #122 (line in Coconut source)
    size = state.size + len(frame.framePayload)  #123 (line in Coconut source)
    pieces = (*state.pieces, frame.framePayload)  #124 (line in Coconut source)
    if not atMostSizeLimit(size, limit):  #125 (line in Coconut source)
        return (  #126 (line in Coconut source)
            DemultiplexError(ParseException(f"Message of size {size} exceeded limit")),  #127 (line in Coconut source)
            emptyDemultiplexState)  #128 (line in Coconut source)
    if not frame.frameFin:  #130 (line in Coconut source)
        return (DemultiplexContinue(), Partial(size, pieces, state.first))  #131 (line in Coconut source)
    return (  #132 (line in Coconut source)
        DemultiplexSuccess(_message(state.first, b"".join(pieces))),  #133 (line in Coconut source)
        emptyDemultiplexState)  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_joined)  #122 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _message(first: Frame, payload: bytes) -> Message:  #138 (line in Coconut source)
    _coconut_where_data_0: DataMessage = (  #140 (line in Coconut source)
        Text(payload, nothing) if first.frameType == TextFrame() else Binary(payload))  #141 (line in Coconut source)


    return _coconut_tail_call_of(Data)(_coconut_where_data_0, first.frameRsv1, first.frameRsv2, first.frameRsv3)  #139 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_message)  #138 (line in Coconut source)


__all__ = [  #145 (line in Coconut source)
    "FrameType",  #146 (line in Coconut source)
    "Frame",  #147 (line in Coconut source)
    "DemultiplexState",  #148 (line in Coconut source)
    "emptyDemultiplexState",  #149 (line in Coconut source)
    "DemultiplexResult",  #150 (line in Coconut source)
    "demultiplex",  #151 (line in Coconut source)
    "ContinuationFrame",  #152 (line in Coconut source)
    "TextFrame",  #153 (line in Coconut source)
    "BinaryFrame",  #154 (line in Coconut source)
    "CloseFrame",  #155 (line in Coconut source)
    "PingFrame",  #156 (line in Coconut source)
    "PongFrame",  #157 (line in Coconut source)
    "NoMessage",  #158 (line in Coconut source)
    "Partial",  #159 (line in Coconut source)
    "DemultiplexSuccess",  #160 (line in Coconut source)
    "DemultiplexError",  #161 (line in Coconut source)
    "DemultiplexContinue"]  #162 (line in Coconut source)
