#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc9aacfa9

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Network/Socket/Types.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Socket.Types (the network package): sockets, and what they're made
with: families, types, and addresses.

A family, or a type of socket, that this system doesn't have is there all the
same, but isn't supported: see isSupportedFamily.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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



import errno as _errno  #9 (line in Coconut source)
import os as _os  #10 (line in Coconut source)
import socket as _socket  #11 (line in Coconut source)
import sys as _sys  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
from ipaddress import IPv4Address  #14 (line in Coconut source)
from ipaddress import IPv6Address  #14 (line in Coconut source)
from struct import pack  #15 (line in Coconut source)
from struct import unpack  #15 (line in Coconut source)

from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)


# Families:


class Family(_coconut.typing.NamedTuple("Family", [("number", 'int')])):  #24 (line in Coconut source)
    """
    newtype Family = GeneralFamily CInt
    """  #27 (line in Coconut source)
    __slots__ = ()  #24 (line in Coconut source)
    _coconut_is_data = True  #24 (line in Coconut source)
    __match_args__ = ('number',)  #24 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #24 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #24 (line in Coconut source)
    def __eq__(self, other):  #24 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        number: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __show__(self) -> str:  #28 (line in Coconut source)
        return ((f"GeneralFamily {self.number}" if (__coconut_none_coalesce_0__ := _family_names.get(self.number)) is None else __coconut_none_coalesce_0__))  #29 (line in Coconut source)


    @_coconut_tco  #32 (line in Coconut source)
    def __repr__(self) -> str:  #32 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #32 (line in Coconut source)


#: GeneralFamily :: CInt -> Family

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #32 (line in Coconut source)

GeneralFamily = Family  #36 (line in Coconut source)


def _family(name: str) -> Family:  #39 (line in Coconut source)
    """The family that Python calls that."""  #40 (line in Coconut source)
    return Family(getattr(_socket, name, -1))  #41 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_family)  #39 (line in Coconut source)


AF_UNSPEC: Family = _family("AF_UNSPEC")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
AF_UNIX: Family = _family("AF_UNIX")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
AF_INET: Family = _family("AF_INET")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
AF_INET6: Family = _family("AF_INET6")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
AF_AX25: Family = _family("AF_AX25")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
AF_IPX: Family = _family("AF_IPX")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
AF_APPLETALK: Family = _family("AF_APPLETALK")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
AF_NETROM: Family = _family("AF_NETROM")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
AF_BRIDGE: Family = _family("AF_BRIDGE")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
AF_ATMPVC: Family = _family("AF_ATMPVC")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
AF_X25: Family = _family("AF_X25")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
AF_ROSE: Family = _family("AF_ROSE")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
AF_DECnet: Family = _family("AF_DECnet")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
AF_NETBEUI: Family = _family("AF_NETBEUI")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
AF_SECURITY: Family = _family("AF_SECURITY")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
AF_ROUTE: Family = _family("AF_ROUTE")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
AF_PACKET: Family = _family("AF_PACKET")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
AF_ASH: Family = _family("AF_ASH")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
AF_ECONET: Family = _family("AF_ECONET")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
AF_ATMSVC: Family = _family("AF_ATMSVC")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
AF_SNA: Family = _family("AF_SNA")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
AF_IRDA: Family = _family("AF_IRDA")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
AF_PPPOX: Family = _family("AF_PPPOX")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
AF_WANPIPE: Family = _family("AF_WANPIPE")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
AF_BLUETOOTH: Family = _family("AF_BLUETOOTH")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
AF_CAN: Family = _family("AF_CAN")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
AF_LINK: Family = _family("AF_LINK")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
#: UnsupportedFamily :: Family
UnsupportedFamily: Family = Family(-1)  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)

_family_names: T.Dict[int, str] = {-1: "UnsupportedFamily"} | {  #74 (line in Coconut source)
    getattr(_socket, name): name  #75 (line in Coconut source)
    for name in (  #76 (line in Coconut source)
        "AF_ROUTE",  #77 (line in Coconut source)
        "AF_UNSPEC",  #78 (line in Coconut source)
        "AF_UNIX",  #79 (line in Coconut source)
        "AF_INET",  #80 (line in Coconut source)
        "AF_INET6",  #81 (line in Coconut source)
        "AF_AX25",  #82 (line in Coconut source)
        "AF_IPX",  #83 (line in Coconut source)
        "AF_APPLETALK",  #84 (line in Coconut source)
        "AF_NETROM",  #85 (line in Coconut source)
        "AF_BRIDGE",  #86 (line in Coconut source)
        "AF_ATMPVC",  #87 (line in Coconut source)
        "AF_X25",  #88 (line in Coconut source)
        "AF_ROSE",  #89 (line in Coconut source)
        "AF_DECnet",  #90 (line in Coconut source)
        "AF_NETBEUI",  #91 (line in Coconut source)
        "AF_SECURITY",  #92 (line in Coconut source)
        "AF_PACKET",  #93 (line in Coconut source)
        "AF_ASH",  #94 (line in Coconut source)
        "AF_ECONET",  #95 (line in Coconut source)
        "AF_ATMSVC",  #96 (line in Coconut source)
        "AF_SNA",  #97 (line in Coconut source)
        "AF_IRDA",  #98 (line in Coconut source)
        "AF_PPPOX",  #99 (line in Coconut source)
        "AF_WANPIPE",  #100 (line in Coconut source)
        "AF_BLUETOOTH",  #101 (line in Coconut source)
        "AF_CAN",  #102 (line in Coconut source)
        "AF_LINK") if  #103 (line in Coconut source)
    (hasattr)(_socket, name)}  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)


def isSupportedFamily(f: Family) -> bool:  #109 (line in Coconut source)
    """
    isSupportedFamily :: Family -> Bool
    """  #112 (line in Coconut source)
    return f.number >= 0  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSupportedFamily)  #109 (line in Coconut source)


def packFamily(f: Family) -> int:  #116 (line in Coconut source)
    """
    packFamily :: Family -> CInt
    """  #119 (line in Coconut source)
    return f.number  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packFamily)  #116 (line in Coconut source)


def unpackFamily(number: int) -> Family:  #123 (line in Coconut source)
    """
    unpackFamily :: CInt -> Family
    """  #126 (line in Coconut source)
    return Family(number)  #127 (line in Coconut source)


# Types of sockets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpackFamily)  #123 (line in Coconut source)


class SocketType(_coconut.typing.NamedTuple("SocketType", [("number", 'int')])):  #133 (line in Coconut source)
    """
    newtype SocketType = GeneralSocketType CInt
    """  #136 (line in Coconut source)
    __slots__ = ()  #133 (line in Coconut source)
    _coconut_is_data = True  #133 (line in Coconut source)
    __match_args__ = ('number',)  #133 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #133 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #133 (line in Coconut source)
    def __eq__(self, other):  #133 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #133 (line in Coconut source)
    def __hash__(self):  #133 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #133 (line in Coconut source)
    if not TYPE_CHECKING:  #133 (line in Coconut source)
        number: int  #133 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #133 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #133 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #133 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #133 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #133 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #133 (line in Coconut source)

    def __show__(self) -> str:  #137 (line in Coconut source)
        return ((f"GeneralSocketType {self.number}" if (__coconut_none_coalesce_1__ := _type_names.get(self.number)) is None else __coconut_none_coalesce_1__))  #138 (line in Coconut source)


    @_coconut_tco  #141 (line in Coconut source)
    def __repr__(self) -> str:  #141 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #141 (line in Coconut source)


#: GeneralSocketType :: CInt -> SocketType

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #141 (line in Coconut source)

GeneralSocketType = SocketType  #145 (line in Coconut source)

#: NoSocketType :: SocketType
#: -- any type, for hints
NoSocketType: SocketType = SocketType(0)  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
#: Stream :: SocketType
#: -- a connection, such as TCP's
Stream: SocketType = SocketType(int(_socket.SOCK_STREAM))  #152 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #152 (line in Coconut source)
#: Datagram :: SocketType
#: -- separate messages, such as UDP's
Datagram: SocketType = SocketType(int(_socket.SOCK_DGRAM))  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
#: Raw :: SocketType
Raw: SocketType = SocketType(int(getattr(_socket, "SOCK_RAW", -1)))  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
#: RDM :: SocketType
RDM: SocketType = SocketType(int(getattr(_socket, "SOCK_RDM", -1)))  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
#: SeqPacket :: SocketType
SeqPacket: SocketType = SocketType(int(getattr(_socket, "SOCK_SEQPACKET", -1)))  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)
#: UnsupportedSocketType :: SocketType
UnsupportedSocketType: SocketType = SocketType(-1)  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)

_type_names: T.Dict[int, str] = {  #165 (line in Coconut source)
    -1: "UnsupportedSocketType",  #166 (line in Coconut source)
    0: "NoSocketType",  #167 (line in Coconut source)
    Stream.number: "Stream",  #168 (line in Coconut source)
    Datagram.number: "Datagram"  #169 (line in Coconut source)
    } | {  #170 (line in Coconut source)
    getattr(_socket, python): name  #171 (line in Coconut source)
    for python,  #172 (line in Coconut source)
    name in (("SOCK_RAW", "Raw"), ("SOCK_RDM", "RDM"), ("SOCK_SEQPACKET", "SeqPacket"))  #173 (line in Coconut source)
    if (hasattr)(_socket, python)}  #174 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)


def isSupportedSocketType(t: SocketType) -> bool:  #178 (line in Coconut source)
    """
    isSupportedSocketType :: SocketType -> Bool
    """  #181 (line in Coconut source)
    return t.number >= 0  #182 (line in Coconut source)


# Numbers and names:

#: type ProtocolNumber = CInt
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSupportedSocketType)  #178 (line in Coconut source)


if TYPE_CHECKING:  #188 (line in Coconut source)
    ProtocolNumber = _coconut.TypeAliasType("ProtocolNumber", 'int')  # type: _coconut.typing.TypeAlias  #188 (line in Coconut source)
else:  #188 (line in Coconut source)
    ProtocolNumber = _coconut_type_alias('ProtocolNumber', 'int', _coconut.globals())  #188 (line in Coconut source)


#: defaultProtocol :: ProtocolNumber
defaultProtocol: ProtocolNumber = 0  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)

#: type PortNumber = Word16
if TYPE_CHECKING:  #194 (line in Coconut source)
    PortNumber = _coconut.TypeAliasType("PortNumber", 'int')  # type: _coconut.typing.TypeAlias  #194 (line in Coconut source)
else:  #194 (line in Coconut source)
    PortNumber = _coconut_type_alias('PortNumber', 'int', _coconut.globals())  #194 (line in Coconut source)


#: defaultPort :: PortNumber
#: -- any that's free
defaultPort: PortNumber = 0  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)

#: type HostName = String
if TYPE_CHECKING:  #201 (line in Coconut source)
    HostName = _coconut.TypeAliasType("HostName", 'str')  # type: _coconut.typing.TypeAlias  #201 (line in Coconut source)
else:  #201 (line in Coconut source)
    HostName = _coconut_type_alias('HostName', 'str', _coconut.globals())  #201 (line in Coconut source)


#: type ServiceName = String
#: -- "http" or "80"
if TYPE_CHECKING:  #205 (line in Coconut source)
    ServiceName = _coconut.TypeAliasType("ServiceName", 'str')  # type: _coconut.typing.TypeAlias  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    ServiceName = _coconut_type_alias('ServiceName', 'str', _coconut.globals())  #205 (line in Coconut source)


#: type HostAddress = Word32
#: -- the four bytes as they're in memory: tupleToHostAddress makes one
if TYPE_CHECKING:  #209 (line in Coconut source)
    HostAddress = _coconut.TypeAliasType("HostAddress", 'int')  # type: _coconut.typing.TypeAlias  #209 (line in Coconut source)
else:  #209 (line in Coconut source)
    HostAddress = _coconut_type_alias('HostAddress', 'int', _coconut.globals())  #209 (line in Coconut source)


#: type HostAddress6 = (Word32, Word32, Word32, Word32)
if TYPE_CHECKING:  #212 (line in Coconut source)
    HostAddress6 = _coconut.TypeAliasType("HostAddress6", '(_coconut.typing.Tuple[int, int, int, int])')  # type: _coconut.typing.TypeAlias  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    HostAddress6 = _coconut_type_alias('HostAddress6', '(_coconut.typing.Tuple[int, int, int, int])', _coconut.globals())  #212 (line in Coconut source)


#: type FlowInfo = Word32
if TYPE_CHECKING:  #215 (line in Coconut source)
    FlowInfo = _coconut.TypeAliasType("FlowInfo", 'int')  # type: _coconut.typing.TypeAlias  #215 (line in Coconut source)
else:  #215 (line in Coconut source)
    FlowInfo = _coconut_type_alias('FlowInfo', 'int', _coconut.globals())  #215 (line in Coconut source)


#: type ScopeID = Word32
if TYPE_CHECKING:  #218 (line in Coconut source)
    ScopeID = _coconut.TypeAliasType("ScopeID", 'int')  # type: _coconut.typing.TypeAlias  #218 (line in Coconut source)
else:  #218 (line in Coconut source)
    ScopeID = _coconut_type_alias('ScopeID', 'int', _coconut.globals())  #218 (line in Coconut source)



@_coconut_tco  #221 (line in Coconut source)
def tupleToHostAddress(parts: (_coconut.typing.Tuple[int, int, int, int])) -> HostAddress:  #221 (line in Coconut source)
    """
    tupleToHostAddress :: (Word8, Word8, Word8, Word8) -> HostAddress
    -- tupleToHostAddress((127, 0, 0, 1)) is localhost
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(bytes(parts), _sys.byteorder)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupleToHostAddress)  #221 (line in Coconut source)


@_coconut_tco  #229 (line in Coconut source)
def hostAddressToTuple(host: HostAddress) -> (_coconut.typing.Tuple[int, int, int, int]):  #229 (line in Coconut source)
    """
    hostAddressToTuple :: HostAddress -> (Word8, Word8, Word8, Word8)
    """  #232 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int, int, int])  #233 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(_coconut.Annotated['(_coconut.tuple[int, int, int, int])', _coconut_type_expr_0], unpack("4B", host.to_bytes(4, _sys.byteorder)))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hostAddressToTuple)  #229 (line in Coconut source)


@_coconut_tco  #236 (line in Coconut source)
def tupleToHostAddress6(  #236 (line in Coconut source)
    parts: (_coconut.typing.Tuple[int, int, int, int, int, int, int, int])  #237 (line in Coconut source)
    ) -> HostAddress6:  #238 (line in Coconut source)
    """
    tupleToHostAddress6 :: (Word16, Word16, Word16, Word16, Word16, Word16, Word16, Word16) -> HostAddress6
    """  #241 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int, int, int])  #242 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(_coconut.Annotated['(_coconut.tuple[int, int, int, int])', _coconut_type_expr_1], unpack(">4I", pack(">8H", *parts)))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupleToHostAddress6)  #236 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def hostAddress6ToTuple(host: HostAddress6) -> (_coconut.typing.Tuple[int, int, int, int, int, int, int, int]):  #245 (line in Coconut source)
    """
    hostAddress6ToTuple :: HostAddress6 -> (Word16, Word16, Word16, Word16, Word16, Word16, Word16, Word16)
    """  #248 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and (  #249 (line in Coconut source)
        _coconut.typing.Tuple[int, int, int, int, int, int, int, int])  #250 (line in Coconut source)
    return _coconut_tail_call_of((T.cast))(_coconut.Annotated['(_coconut.tuple[int, int, int, int, int, int, int, int])', _coconut_type_expr_2], unpack(">8H", pack(">4I", *host)))  #249 (line in Coconut source)


# Addresses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hostAddress6ToTuple)  #245 (line in Coconut source)


class _coconut_union_SockAddr(_coconut.union_base):  #257 (line in Coconut source)
    """
    data SockAddr = SockAddrInet PortNumber HostAddress
                  | SockAddrInet6 PortNumber FlowInfo HostAddress6 ScopeID
                  | SockAddrUnix String
    -- one is shown as 127.0.0.1:80, [::1]:80, or its path
    """  #263 (line in Coconut source)
    __slots__ = ()  #257 (line in Coconut source)
    if TYPE_CHECKING:  #257 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SockAddrInet], _coconut.typing.Type[SockAddrInet6], _coconut.typing.Type[SockAddrUnix]], ...]]'  #257 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SockAddr]]'  #257 (line in Coconut source)
    else:  #257 (line in Coconut source)
        _coconut_union_variants = ('SockAddrInet', 'SockAddrInet6', 'SockAddrUnix')  #257 (line in Coconut source)

    def __show__(self: SockAddr) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #274 (line in Coconut source)
        _coconut_case_match_to_0 = self  #274 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #275 (line in Coconut source)
        if TYPE_CHECKING:  #275 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #275 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_sentinel  #275 (line in Coconut source)
            _coconut_match_set_name_host = _coconut_sentinel  #275 (line in Coconut source)
            port = _coconut_sentinel  #275 (line in Coconut source)
            host = _coconut_sentinel  #275 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SockAddrInet):  #275 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is SockAddrInet and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, SockAddrInet, 'SockAddrInet', 2)  #275 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #275 (line in Coconut source)
                _coconut_match_set_name_port = _coconut_match_temp_0[0]  #275 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_0[1]  #275 (line in Coconut source)
                _coconut_case_match_check_0 = True  #275 (line in Coconut source)
        if _coconut_case_match_check_0:  #275 (line in Coconut source)
            port = _coconut_match_set_name_port  #275 (line in Coconut source)
            host = _coconut_match_set_name_host  #275 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #275 (line in Coconut source)
            return f"{_dotted(host)}:{port}"  #275 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #276 (line in Coconut source)
            if TYPE_CHECKING:  #276 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #276 (line in Coconut source)
                _coconut_match_set_name_port = _coconut_sentinel  #276 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #276 (line in Coconut source)
                port = _coconut_sentinel  #276 (line in Coconut source)
                host = _coconut_sentinel  #276 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, SockAddrInet6):  #276 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is SockAddrInet6 and _coconut.len(_coconut_case_match_to_0) == 4 else _coconut_match_data_fields(_coconut_case_match_to_0, SockAddrInet6, 'SockAddrInet6', 4)  #276 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #276 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_1[0]  #276 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_1[2]  #276 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #276 (line in Coconut source)
            if _coconut_case_match_check_0:  #276 (line in Coconut source)
                port = _coconut_match_set_name_port  #276 (line in Coconut source)
                host = _coconut_match_set_name_host  #276 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #276 (line in Coconut source)
                return f"[{_with_colons(host)}]:{port}"  #276 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #277 (line in Coconut source)
            if TYPE_CHECKING:  #277 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #277 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #277 (line in Coconut source)
                path = _coconut_sentinel  #277 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, SockAddrUnix):  #277 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is SockAddrUnix and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, SockAddrUnix, 'SockAddrUnix', 1)  #277 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #277 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_2[0]  #277 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #277 (line in Coconut source)
            if _coconut_case_match_check_0:  #277 (line in Coconut source)
                path = _coconut_match_set_name_path  #277 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #277 (line in Coconut source)
                return path  #277 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #274 (line in Coconut source)
            if TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #274 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, SockAddrInet) or _coconut.isinstance(_coconut_case_match_to_0, SockAddrInet6) or _coconut.isinstance(_coconut_case_match_to_0, SockAddrUnix):  #274 (line in Coconut source)
                    _coconut.match_already_handled()  #274 (line in Coconut source)
                else:  #274 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #274 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #274 (line in Coconut source)

        raise _coconut_MatchError('def __show__(self) -> str = match self:', _coconut_case_match_to_0)  #274 (line in Coconut source)


    @_coconut_tco  #279 (line in Coconut source)
    def __repr__(self: SockAddr) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #279 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #279 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #257 (line in Coconut source)
_coconut.class_named(_coconut_py_str('SockAddr'))(_coconut_union_SockAddr)  #257 (line in Coconut source)
class SockAddrInet(_coconut_union_SockAddr, _coconut.typing.NamedTuple("SockAddrInet", [("port", 'PortNumber'), ("host", 'HostAddress')]), _coconut.union_variant):  #264 (line in Coconut source)
    __slots__ = ()  #264 (line in Coconut source)
    _coconut_is_data = True  #264 (line in Coconut source)
    __match_args__ = ('port', 'host')  #264 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #264 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #264 (line in Coconut source)
    def __eq__(self, other):  #264 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #264 (line in Coconut source)
    def __hash__(self):  #264 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #264 (line in Coconut source)
    if not TYPE_CHECKING:  #264 (line in Coconut source)
        port: PortNumber  #264 (line in Coconut source)
        host: HostAddress  #264 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #264 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #264 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #264 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #264 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (port, host,) = _coconut.data_field_getters(2)  #264 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #264 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('port', 'host'))  #264 (line in Coconut source)
class SockAddrInet6(_coconut_union_SockAddr, _coconut.typing.NamedTuple("SockAddrInet6", [("port", 'PortNumber'), ("flow", 'FlowInfo'), ("host", 'HostAddress6'), ("scope", 'ScopeID')]), _coconut.union_variant):  #265 (line in Coconut source)
    __slots__ = ()  #265 (line in Coconut source)
    _coconut_is_data = True  #265 (line in Coconut source)
    __match_args__ = ('port', 'flow', 'host', 'scope')  #265 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #265 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #265 (line in Coconut source)
    def __eq__(self, other):  #265 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #265 (line in Coconut source)
    def __hash__(self):  #265 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #265 (line in Coconut source)
    if not TYPE_CHECKING:  #265 (line in Coconut source)
        port: PortNumber  #265 (line in Coconut source)
        flow: FlowInfo  #265 (line in Coconut source)
        host: HostAddress6  #265 (line in Coconut source)
        scope: ScopeID  #265 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #265 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #265 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #265 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #265 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (port, flow, host, scope,) = _coconut.data_field_getters(4)  #265 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #265 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('port', 'flow', 'host', 'scope'))  #265 (line in Coconut source)
class SockAddrUnix(_coconut_union_SockAddr, _coconut.typing.NamedTuple("SockAddrUnix", [("path", 'str')]), _coconut.union_variant):  #271 (line in Coconut source)
    __slots__ = ()  #271 (line in Coconut source)
    _coconut_is_data = True  #271 (line in Coconut source)
    __match_args__ = ('path',)  #271 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #271 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #271 (line in Coconut source)
    def __eq__(self, other):  #271 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #271 (line in Coconut source)
    def __hash__(self):  #271 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #271 (line in Coconut source)
    if not TYPE_CHECKING:  #271 (line in Coconut source)
        path: str  #271 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #271 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #271 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #271 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #271 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #271 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #271 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #271 (line in Coconut source)

if TYPE_CHECKING:  #257 (line in Coconut source)
    SockAddr = SockAddrInet | SockAddrInet6 | SockAddrUnix  #257 (line in Coconut source)
else:  #257 (line in Coconut source)
    _coconut_union_SockAddr.__union_variants__ = (SockAddrInet, SockAddrInet6, SockAddrUnix)  #257 (line in Coconut source)
    _coconut_union_SockAddr.__union__ = _coconut_union_SockAddr  #257 (line in Coconut source)
    SockAddr = _coconut_union_SockAddr  #257 (line in Coconut source)

def _dotted(host: HostAddress) -> str:  #282 (line in Coconut source)
    return ".".join(map(str, hostAddressToTuple(host)))  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dotted)  #282 (line in Coconut source)


def _with_colons(host: HostAddress6) -> str:  #285 (line in Coconut source)
    return str(IPv6Address(pack(">4I", *host)))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_colons)  #285 (line in Coconut source)


if TYPE_CHECKING:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    def isSupportedSockAddr(address: SockAddr) -> bool:  #288 (line in Coconut source)
        """
    isSupportedSockAddr :: SockAddr -> Bool
    """  #288 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #288 (line in Coconut source)
            if _coconut.isinstance(address, SockAddrInet) or _coconut.isinstance(address, SockAddrInet6) or _coconut.isinstance(address, SockAddrUnix):  #288 (line in Coconut source)
                pass  #288 (line in Coconut source)
            else:  #288 (line in Coconut source)
                _coconut.match_must_be_total(address)  #288 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet):  #293 (line in Coconut source)
            return isSupportedFamily(AF_INET)  #293 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet6):  #294 (line in Coconut source)
            return isSupportedFamily(AF_INET6)  #294 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrUnix):  #295 (line in Coconut source)
            return isSupportedFamily(AF_UNIX)  #295 (line in Coconut source)


        raise _coconut.NotImplementedError  #288 (line in Coconut source)
else:  #288 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    @_coconut_match_params('1 address', {"address": 'SockAddr', "return": 'bool'})  #288 (line in Coconut source)
    def isSupportedSockAddr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)
        """
    isSupportedSockAddr :: SockAddr -> Bool
    """  #288 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #288 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
        if not _coconut_match_check_0:  #293 (line in Coconut source)
            if _coconut_match_args_len == 1:  #293 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, SockAddrInet):  #293 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is SockAddrInet and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, SockAddrInet, 'SockAddrInet', 2)  #293 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_0 = True  #293 (line in Coconut source)
            if _coconut_match_check_0:  #293 (line in Coconut source)

                return _coconut_tail_call_of(isSupportedFamily)(AF_INET)  #293 (line in Coconut source)

        if not _coconut_match_check_0:  #294 (line in Coconut source)
            if _coconut_match_args_len == 1:  #294 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #294 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, SockAddrInet6):  #294 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is SockAddrInet6 and _coconut.len(_coconut_match_temp_5) == 4 else _coconut_match_data_fields(_coconut_match_temp_5, SockAddrInet6, 'SockAddrInet6', 4)  #294 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #294 (line in Coconut source)
                        if not _coconut_match_kwargs:  #294 (line in Coconut source)
                            _coconut_match_check_0 = True  #294 (line in Coconut source)
            if _coconut_match_check_0:  #294 (line in Coconut source)

                return _coconut_tail_call_of(isSupportedFamily)(AF_INET6)  #294 (line in Coconut source)

        if not _coconut_match_check_0:  #295 (line in Coconut source)
            if _coconut_match_args_len == 1:  #295 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #295 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, SockAddrUnix):  #295 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is SockAddrUnix and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, SockAddrUnix, 'SockAddrUnix', 1)  #295 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #295 (line in Coconut source)
                        if not _coconut_match_kwargs:  #295 (line in Coconut source)
                            _coconut_match_check_0 = True  #295 (line in Coconut source)
            if _coconut_match_check_0:  #295 (line in Coconut source)

                return _coconut_tail_call_of(isSupportedFamily)(AF_UNIX)  #295 (line in Coconut source)



        if _coconut_match_check_0 is False:  #288 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isSupportedSockAddr', _coconut_match_args, _coconut_match_kwargs)  #288 (line in Coconut source)




if TYPE_CHECKING:  #298 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    def _to_python(address: SockAddr) -> T.Any:  #298 (line in Coconut source)
        """The address as Python's socket module has it."""  #298 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #298 (line in Coconut source)
            if _coconut.isinstance(address, SockAddrInet) or _coconut.isinstance(address, SockAddrInet6) or _coconut.isinstance(address, SockAddrUnix):  #298 (line in Coconut source)
                pass  #298 (line in Coconut source)
            else:  #298 (line in Coconut source)
                _coconut.match_must_be_total(address)  #298 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet):  #301 (line in Coconut source)
            _coconut_case_port_0 = address.port  #301 (line in Coconut source)
            _coconut_case_host_0 = address.host  #301 (line in Coconut source)
            return (_dotted(_coconut_case_host_0), _coconut_case_port_0)  #301 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet6):  #302 (line in Coconut source)
            _coconut_case_port_1 = address.port  #302 (line in Coconut source)
            flow = address.flow  #302 (line in Coconut source)
            _coconut_case_host_1 = address.host  #302 (line in Coconut source)
            scope = address.scope  #302 (line in Coconut source)
            return (_with_colons(_coconut_case_host_1), _coconut_case_port_1, flow, scope)  #303 (line in Coconut source)
# (names that start with a zero byte aren't files, and can have any bytes in them)
        if _coconut.isinstance(address, SockAddrUnix):  #306 (line in Coconut source)
            path = address.path  #306 (line in Coconut source)
            return path.encode("latin-1") if path.startswith("\0") else path  #306 (line in Coconut source)


        raise _coconut.NotImplementedError  #298 (line in Coconut source)
else:  #298 (line in Coconut source)
    @_coconut_tco  #298 (line in Coconut source)
    @_coconut_match_params('1 address', {"address": 'SockAddr', "return": 'T.Any'})  #298 (line in Coconut source)
    def _to_python(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #298 (line in Coconut source)
        """The address as Python's socket module has it."""  #298 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #298 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #298 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #298 (line in Coconut source)
        if not _coconut_match_check_1:  #301 (line in Coconut source)
            if _coconut_match_args_len == 1:  #301 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #301 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SockAddrInet):  #301 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is SockAddrInet and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, SockAddrInet, 'SockAddrInet', 2)  #301 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #301 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_10[0]  #301 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_10[1]  #301 (line in Coconut source)
                        if not _coconut_match_kwargs:  #301 (line in Coconut source)
                            _coconut_match_check_1 = True  #301 (line in Coconut source)
            if _coconut_match_check_1:  #301 (line in Coconut source)
                port = _coconut_match_set_name_port  #301 (line in Coconut source)
                host = _coconut_match_set_name_host  #301 (line in Coconut source)

                return (_dotted(host), port)  #301 (line in Coconut source)

        if not _coconut_match_check_1:  #302 (line in Coconut source)
            if _coconut_match_args_len == 1:  #302 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, SockAddrInet6):  #302 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is SockAddrInet6 and _coconut.len(_coconut_match_temp_11) == 4 else _coconut_match_data_fields(_coconut_match_temp_11, SockAddrInet6, 'SockAddrInet6', 4)  #302 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #302 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_12[0]  #302 (line in Coconut source)
                        _coconut_match_set_name_flow = _coconut_match_temp_12[1]  #302 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_12[2]  #302 (line in Coconut source)
                        _coconut_match_set_name_scope = _coconut_match_temp_12[3]  #302 (line in Coconut source)
                        if not _coconut_match_kwargs:  #302 (line in Coconut source)
                            _coconut_match_check_1 = True  #302 (line in Coconut source)
            if _coconut_match_check_1:  #302 (line in Coconut source)
                port = _coconut_match_set_name_port  #302 (line in Coconut source)
                flow = _coconut_match_set_name_flow  #302 (line in Coconut source)
                host = _coconut_match_set_name_host  #302 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #302 (line in Coconut source)

                return (_with_colons(host), port, flow, scope)  #303 (line in Coconut source)


        if not _coconut_match_check_1:  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, SockAddrUnix):  #306 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is SockAddrUnix and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, SockAddrUnix, 'SockAddrUnix', 1)  #306 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_14[0]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_1 = True  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                path = _coconut_match_set_name_path  #306 (line in Coconut source)

                if path.startswith("\0"):  #306 (line in Coconut source)
                    return _coconut_tail_call_of(path.encode)("latin-1")  #306 (line in Coconut source)
                return path  #306 (line in Coconut source)



        if _coconut_match_check_1 is False:  #298 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_python', _coconut_match_args, _coconut_match_kwargs)  #298 (line in Coconut source)




if TYPE_CHECKING:  #309 (line in Coconut source)
    def _from_python(address: T.Any) -> SockAddr:  #309 (line in Coconut source)
        """An address of Python's."""  #309 (line in Coconut source)

        if _coconut.isinstance(address, _coconut.abc.Sequence) and not _coconut.isinstance(address, (_coconut.str, _coconut.bytes)) and _coconut.len(address) == 2 and _coconut.bool():  #312 (line in Coconut source)
            _coconut_case_item_0 = address[0]  # pyright: ignore[reportGeneralTypeIssues]  #312 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, str)  #312 (line in Coconut source)
            _coconut_case_host_2 = _coconut_case_item_0  #312 (line in Coconut source)
            _coconut_case_port_2 = address[1]  # pyright: ignore[reportGeneralTypeIssues]  #312 (line in Coconut source)
            return SockAddrInet(  #312 (line in Coconut source)
                _coconut_case_port_2, tupleToHostAddress(unpack("4B", IPv4Address(_coconut_case_host_2).packed)))  #313 (line in Coconut source)
        if _coconut.isinstance(address, _coconut.abc.Sequence) and not _coconut.isinstance(address, (_coconut.str, _coconut.bytes)) and _coconut.len(address) == 4 and _coconut.bool():  #315 (line in Coconut source)
            _coconut_case_item_1 = address[0]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, str)  #315 (line in Coconut source)
            _coconut_case_host_3 = _coconut_case_item_1  #315 (line in Coconut source)
            _coconut_case_port_3 = address[1]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            flow = address[2]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            scope = address[3]  # pyright: ignore[reportGeneralTypeIssues]  #315 (line in Coconut source)
            return SockAddrInet6(  #317 (line in Coconut source)
                _coconut_case_port_3, flow, unpack(">4I", IPv6Address(_coconut_case_host_3.partition("%")[0]).packed), scope)  #318 (line in Coconut source)
        if _coconut.isinstance(address, str):  #320 (line in Coconut source)
            _coconut_case_path_0 = address  #320 (line in Coconut source)
            return SockAddrUnix(_coconut_case_path_0)  #320 (line in Coconut source)
        if _coconut.isinstance(address, bytes):  #321 (line in Coconut source)
            _coconut_case_path_1 = address  #321 (line in Coconut source)
            return SockAddrUnix(_coconut_case_path_1.decode("latin-1"))  #321 (line in Coconut source)
        other = _coconut_sentinel  #322 (line in Coconut source)
        raise ValueError(f"not an address that prelude.Network.Socket knows: {other!r}")  #323 (line in Coconut source)


# Sockets:


else:  #309 (line in Coconut source)
    @_coconut_match_params('1 address', {"address": 'T.Any', "return": 'SockAddr'})  #309 (line in Coconut source)
    def _from_python(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #309 (line in Coconut source)
        """An address of Python's."""  #309 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #309 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #309 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #309 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #309 (line in Coconut source)
        if not _coconut_match_check_2:  #312 (line in Coconut source)
            if _coconut_match_args_len == 1:  #312 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #312 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #312 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_15[0]  #312 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #312 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_15[1]  #312 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_16, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_16, str, 'str', 0) is not None)):  #312 (line in Coconut source)
                        if not _coconut_match_kwargs:  #312 (line in Coconut source)
                            _coconut_match_check_2 = True  #312 (line in Coconut source)
            if _coconut_match_check_2:  #312 (line in Coconut source)
                host = _coconut_match_set_name_host  #312 (line in Coconut source)
                port = _coconut_match_set_name_port  #312 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #312 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _from_python\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #312 (line in Coconut source)

                return SockAddrInet(  #312 (line in Coconut source)
                    port, tupleToHostAddress(unpack("4B", IPv4Address(host).packed)))  #313 (line in Coconut source)

        if not _coconut_match_check_2:  #315 (line in Coconut source)
            if _coconut_match_args_len == 1:  #315 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #315 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 4):  #315 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_17[0]  #315 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17[0]  #315 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_17[1]  #315 (line in Coconut source)
                    _coconut_match_set_name_flow = _coconut_match_temp_17[2]  #315 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_temp_17[3]  #315 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_18, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_18, str, 'str', 0) is not None)):  #315 (line in Coconut source)
                        if not _coconut_match_kwargs:  #315 (line in Coconut source)
                            _coconut_match_check_2 = True  #315 (line in Coconut source)
            if _coconut_match_check_2:  #315 (line in Coconut source)
                host = _coconut_match_set_name_host  #315 (line in Coconut source)
                port = _coconut_match_set_name_port  #315 (line in Coconut source)
                flow = _coconut_match_set_name_flow  #315 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #315 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #315 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def _from_python\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #315 (line in Coconut source)
# (a scope can be after the address too)
                return SockAddrInet6(  #317 (line in Coconut source)
                    port, flow, unpack(">4I", IPv6Address(host.partition("%")[0]).packed), scope)  #318 (line in Coconut source)

        if not _coconut_match_check_2:  #320 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #320 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #320 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #320 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_19, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_19, str, 'str', 0) is not None)):  #320 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_19  #320 (line in Coconut source)
                    if not _coconut_match_kwargs:  #320 (line in Coconut source)
                        _coconut_match_check_2 = True  #320 (line in Coconut source)
            if _coconut_match_check_2:  #320 (line in Coconut source)
                path = _coconut_match_set_name_path  #320 (line in Coconut source)

                return SockAddrUnix(path)  #320 (line in Coconut source)

        if not _coconut_match_check_2:  #321 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #321 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #321 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #321 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, bytes)) and ((bytes is _coconut.bytes or _coconut_match_fields(_coconut_match_temp_20, bytes, 'bytes', 0) is not None)):  #321 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_20  #321 (line in Coconut source)
                    if not _coconut_match_kwargs:  #321 (line in Coconut source)
                        _coconut_match_check_2 = True  #321 (line in Coconut source)
            if _coconut_match_check_2:  #321 (line in Coconut source)
                path = _coconut_match_set_name_path  #321 (line in Coconut source)

                return SockAddrUnix(path.decode("latin-1"))  #321 (line in Coconut source)

        if not _coconut_match_check_2:  #322 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #322 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("other" in _coconut_match_kwargs)):  #322 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("other")  #322 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_21  #322 (line in Coconut source)
                if not _coconut_match_kwargs:  #322 (line in Coconut source)
                    _coconut_match_check_2 = True  #322 (line in Coconut source)
            if _coconut_match_check_2:  #322 (line in Coconut source)
                other = _coconut_match_set_name_other  #322 (line in Coconut source)

                raise ValueError(f"not an address that prelude.Network.Socket knows: {other!r}")  #323 (line in Coconut source)






        if _coconut_match_check_2 is False:  #309 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_python', _coconut_match_args, _coconut_match_kwargs)  #309 (line in Coconut source)




class Socket():  #329 (line in Coconut source)
    """
    data Socket
    -- a socket, whose operations can always be interrupted
    """  #333 (line in Coconut source)
    __slots__ = ("sock",)  #334 (line in Coconut source)

    def __init__(self, sock: _socket.socket) -> None:  #336 (line in Coconut source)
        sock.setblocking(False)  #337 (line in Coconut source)
        self.sock = sock  # NOQA (what it wraps, once)  #338 (line in Coconut source)


    def __show__(self) -> str:  #340 (line in Coconut source)
        return f"<socket: {self.sock.fileno()}>"  #340 (line in Coconut source)


    @_coconut_tco  #342 (line in Coconut source)
    def __repr__(self) -> str:  #342 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #342 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #344 (line in Coconut source)
        return ((isinstance)(other, Socket) and self.sock is other.sock)  #345 (line in Coconut source)


    def __hash__(self) -> int:  #348 (line in Coconut source)
        return hash(self.sock)  #348 (line in Coconut source)


    @_coconut_tco  #350 (line in Coconut source)
    def fileno(self) -> int:  #350 (line in Coconut source)
        return _coconut_tail_call_of(self.sock.fileno)()  #350 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #350 (line in Coconut source)

@_coconut_tco  #353 (line in Coconut source)
def _closed() -> OSError:  #353 (line in Coconut source)
    """What using a socket that's been closed raises."""  #354 (line in Coconut source)
    return _coconut_tail_call_of(OSError)(_errno.EBADF, _os.strerror(_errno.EBADF))  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #353 (line in Coconut source)


@_coconut_tco  #358 (line in Coconut source)
def fdSocket(s: Socket) -> IO[int]:  #358 (line in Coconut source)
    """
    fdSocket :: Socket -> IO CInt
    -- its file descriptor, or -1 if it's been closed
    """  #362 (line in Coconut source)
    return _coconut_tail_call_of(IO)(s.fileno)  #363 (line in Coconut source)


#: unsafeFdSocket :: Socket -> IO CInt
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdSocket)  #358 (line in Coconut source)


unsafeFdSocket = fdSocket  #367 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #370 (line in Coconut source)

@_coconut_tco  #373 (line in Coconut source)
def withFdSocket(s: Socket, func: _coconut.typing.Callable[[int], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #370 (line in Coconut source)
    """
    withFdSocket :: Socket -> (CInt -> IO r) -> IO r
    """  #373 (line in Coconut source)
    return _coconut_tail_call_of(fdSocket(s).__bind__)(func)  #374 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFdSocket)  #370 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def touchSocket(s: Socket) -> IO[Unit]:  #377 (line in Coconut source)
    """
    touchSocket :: Socket -> IO ()
    -- keeps the socket from being closed before this, as it would be if
    --  nothing else had it
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)((s, ())[1])  #383 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touchSocket)  #377 (line in Coconut source)


@_coconut_tco  #386 (line in Coconut source)
def mkSocket(fd: int) -> IO[Socket]:  #386 (line in Coconut source)
    """
    mkSocket :: CInt -> IO Socket
    -- a socket that has that file descriptor
    """  #390 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Socket(_socket.socket(fileno=fd)))  #391 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSocket)  #386 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def socketToFd(s: Socket) -> IO[int]:  #394 (line in Coconut source)
    """
    socketToFd :: Socket -> IO CInt
    -- a file descriptor of its own for what the socket's connected to, which
    --  has to be closed; the socket is closed
    """  #399 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_detach, s.sock))  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketToFd)  #394 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def _detach(sock: _socket.socket) -> int:  #403 (line in Coconut source)
    if sock.fileno() < 0:  #404 (line in Coconut source)
        raise _closed()  #405 (line in Coconut source)
    return _coconut_tail_call_of(sock.detach)()  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detach)  #403 (line in Coconut source)


__all__ = [  #409 (line in Coconut source)
    "Family",  #410 (line in Coconut source)
    "GeneralFamily",  #411 (line in Coconut source)
    "AF_UNSPEC",  #412 (line in Coconut source)
    "AF_UNIX",  #413 (line in Coconut source)
    "AF_INET",  #414 (line in Coconut source)
    "AF_INET6",  #415 (line in Coconut source)
    "AF_AX25",  #416 (line in Coconut source)
    "AF_IPX",  #417 (line in Coconut source)
    "AF_APPLETALK",  #418 (line in Coconut source)
    "AF_NETROM",  #419 (line in Coconut source)
    "AF_BRIDGE",  #420 (line in Coconut source)
    "AF_ATMPVC",  #421 (line in Coconut source)
    "AF_X25",  #422 (line in Coconut source)
    "AF_ROSE",  #423 (line in Coconut source)
    "AF_DECnet",  #424 (line in Coconut source)
    "AF_NETBEUI",  #425 (line in Coconut source)
    "AF_SECURITY",  #426 (line in Coconut source)
    "AF_ROUTE",  #427 (line in Coconut source)
    "AF_PACKET",  #428 (line in Coconut source)
    "AF_ASH",  #429 (line in Coconut source)
    "AF_ECONET",  #430 (line in Coconut source)
    "AF_ATMSVC",  #431 (line in Coconut source)
    "AF_SNA",  #432 (line in Coconut source)
    "AF_IRDA",  #433 (line in Coconut source)
    "AF_PPPOX",  #434 (line in Coconut source)
    "AF_WANPIPE",  #435 (line in Coconut source)
    "AF_BLUETOOTH",  #436 (line in Coconut source)
    "AF_CAN",  #437 (line in Coconut source)
    "AF_LINK",  #438 (line in Coconut source)
    "UnsupportedFamily",  #439 (line in Coconut source)
    "isSupportedFamily",  #440 (line in Coconut source)
    "packFamily",  #441 (line in Coconut source)
    "unpackFamily",  #442 (line in Coconut source)
    "SocketType",  #443 (line in Coconut source)
    "GeneralSocketType",  #444 (line in Coconut source)
    "NoSocketType",  #445 (line in Coconut source)
    "Stream",  #446 (line in Coconut source)
    "Datagram",  #447 (line in Coconut source)
    "Raw",  #448 (line in Coconut source)
    "RDM",  #449 (line in Coconut source)
    "SeqPacket",  #450 (line in Coconut source)
    "UnsupportedSocketType",  #451 (line in Coconut source)
    "isSupportedSocketType",  #452 (line in Coconut source)
    "ProtocolNumber",  #453 (line in Coconut source)
    "defaultProtocol",  #454 (line in Coconut source)
    "PortNumber",  #455 (line in Coconut source)
    "defaultPort",  #456 (line in Coconut source)
    "HostName",  #457 (line in Coconut source)
    "ServiceName",  #458 (line in Coconut source)
    "HostAddress",  #459 (line in Coconut source)
    "HostAddress6",  #460 (line in Coconut source)
    "FlowInfo",  #461 (line in Coconut source)
    "ScopeID",  #462 (line in Coconut source)
    "tupleToHostAddress",  #463 (line in Coconut source)
    "hostAddressToTuple",  #464 (line in Coconut source)
    "tupleToHostAddress6",  #465 (line in Coconut source)
    "hostAddress6ToTuple",  #466 (line in Coconut source)
    "SockAddr",  #467 (line in Coconut source)
    "SockAddrInet",  #468 (line in Coconut source)
    "SockAddrInet6",  #469 (line in Coconut source)
    "SockAddrUnix",  #470 (line in Coconut source)
    "isSupportedSockAddr",  #471 (line in Coconut source)
    "Socket",  #472 (line in Coconut source)
    "fdSocket",  #473 (line in Coconut source)
    "unsafeFdSocket",  #474 (line in Coconut source)
    "withFdSocket",  #475 (line in Coconut source)
    "touchSocket",  #476 (line in Coconut source)
    "mkSocket",  #477 (line in Coconut source)
    "socketToFd"]  #478 (line in Coconut source)
