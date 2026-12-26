#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x24166eff

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
from ipaddress import IPv4Address  #14 (line in Coconut source)
from ipaddress import IPv6Address  #14 (line in Coconut source)
from struct import pack  #15 (line in Coconut source)
from struct import unpack  #15 (line in Coconut source)

from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)


# Families:


class Family(_coconut.NamedTuple("Family", [("number", 'int')])):  #24 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #24 (line in Coconut source)
    def __hash__(self):  #24 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #24 (line in Coconut source)
    if not TYPE_CHECKING:  #24 (line in Coconut source)
        number: int  #24 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #24 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #24 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #24 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #24 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #24 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #24 (line in Coconut source)

    def __show__(self) -> str:  #29 (line in Coconut source)
        return ((f"GeneralFamily {self.number}" if (__coconut_none_coalesce_0__ := _family_names.get(self.number)) is None else __coconut_none_coalesce_0__))  #30 (line in Coconut source)


    @_coconut_tco  #33 (line in Coconut source)
    def __repr__(self) -> str:  #33 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #33 (line in Coconut source)


    #: GeneralFamily :: CInt -> Family

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #33 (line in Coconut source)

GeneralFamily = Family  #37 (line in Coconut source)


def _family(name: str) -> Family:  #40 (line in Coconut source)
    """The family that Python calls that."""  #41 (line in Coconut source)
    return Family(getattr(_socket, name, -1))  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_family)  #40 (line in Coconut source)


AF_UNSPEC: Family = _family("AF_UNSPEC")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
AF_UNIX: Family = _family("AF_UNIX")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
AF_INET: Family = _family("AF_INET")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
AF_INET6: Family = _family("AF_INET6")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
AF_AX25: Family = _family("AF_AX25")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
AF_IPX: Family = _family("AF_IPX")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
AF_APPLETALK: Family = _family("AF_APPLETALK")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
AF_NETROM: Family = _family("AF_NETROM")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
AF_BRIDGE: Family = _family("AF_BRIDGE")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
AF_ATMPVC: Family = _family("AF_ATMPVC")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
AF_X25: Family = _family("AF_X25")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
AF_ROSE: Family = _family("AF_ROSE")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
AF_DECnet: Family = _family("AF_DECnet")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
AF_NETBEUI: Family = _family("AF_NETBEUI")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
AF_SECURITY: Family = _family("AF_SECURITY")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
AF_ROUTE: Family = _family("AF_ROUTE")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
AF_PACKET: Family = _family("AF_PACKET")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
AF_ASH: Family = _family("AF_ASH")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
AF_ECONET: Family = _family("AF_ECONET")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
AF_ATMSVC: Family = _family("AF_ATMSVC")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
AF_SNA: Family = _family("AF_SNA")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
AF_IRDA: Family = _family("AF_IRDA")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
AF_PPPOX: Family = _family("AF_PPPOX")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
AF_WANPIPE: Family = _family("AF_WANPIPE")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
AF_BLUETOOTH: Family = _family("AF_BLUETOOTH")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
AF_CAN: Family = _family("AF_CAN")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
AF_LINK: Family = _family("AF_LINK")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
#: UnsupportedFamily :: Family
UnsupportedFamily: Family = Family(-1)  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)

_family_names: T.Dict[int, str] = {-1: "UnsupportedFamily"} | {  #75 (line in Coconut source)
    getattr(_socket, name): name  #76 (line in Coconut source)
    for name in (  #77 (line in Coconut source)
        "AF_ROUTE",  #78 (line in Coconut source)
        "AF_UNSPEC",  #79 (line in Coconut source)
        "AF_UNIX",  #80 (line in Coconut source)
        "AF_INET",  #81 (line in Coconut source)
        "AF_INET6",  #82 (line in Coconut source)
        "AF_AX25",  #83 (line in Coconut source)
        "AF_IPX",  #84 (line in Coconut source)
        "AF_APPLETALK",  #85 (line in Coconut source)
        "AF_NETROM",  #86 (line in Coconut source)
        "AF_BRIDGE",  #87 (line in Coconut source)
        "AF_ATMPVC",  #88 (line in Coconut source)
        "AF_X25",  #89 (line in Coconut source)
        "AF_ROSE",  #90 (line in Coconut source)
        "AF_DECnet",  #91 (line in Coconut source)
        "AF_NETBEUI",  #92 (line in Coconut source)
        "AF_SECURITY",  #93 (line in Coconut source)
        "AF_PACKET",  #94 (line in Coconut source)
        "AF_ASH",  #95 (line in Coconut source)
        "AF_ECONET",  #96 (line in Coconut source)
        "AF_ATMSVC",  #97 (line in Coconut source)
        "AF_SNA",  #98 (line in Coconut source)
        "AF_IRDA",  #99 (line in Coconut source)
        "AF_PPPOX",  #100 (line in Coconut source)
        "AF_WANPIPE",  #101 (line in Coconut source)
        "AF_BLUETOOTH",  #102 (line in Coconut source)
        "AF_CAN",  #103 (line in Coconut source)
        "AF_LINK") if  #104 (line in Coconut source)
    (hasattr)(_socket, name)}  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)


def isSupportedFamily(f: Family) -> bool:  #110 (line in Coconut source)
    """
    isSupportedFamily :: Family -> Bool
    """  #113 (line in Coconut source)
    return f.number >= 0  #114 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSupportedFamily)  #110 (line in Coconut source)


def packFamily(f: Family) -> int:  #117 (line in Coconut source)
    """
    packFamily :: Family -> CInt
    """  #120 (line in Coconut source)
    return f.number  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(packFamily)  #117 (line in Coconut source)


def unpackFamily(number: int) -> Family:  #124 (line in Coconut source)
    """
    unpackFamily :: CInt -> Family
    """  #127 (line in Coconut source)
    return Family(number)  #128 (line in Coconut source)


# Types of sockets:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(unpackFamily)  #124 (line in Coconut source)


class SocketType(_coconut.NamedTuple("SocketType", [("number", 'int')])):  #134 (line in Coconut source)
    """
    newtype SocketType = GeneralSocketType CInt
    """  #137 (line in Coconut source)

    __slots__ = ()  #134 (line in Coconut source)
    _coconut_is_data = True  #134 (line in Coconut source)
    __match_args__ = ('number',)  #134 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #134 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #134 (line in Coconut source)
    def __eq__(self, other):  #134 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #134 (line in Coconut source)
    def __hash__(self):  #134 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #134 (line in Coconut source)
    if not TYPE_CHECKING:  #134 (line in Coconut source)
        number: int  #134 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #134 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #134 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #134 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #134 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (number,) = _coconut.data_field_getters(1)  #134 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #134 (line in Coconut source)

    def __show__(self) -> str:  #139 (line in Coconut source)
        return ((f"GeneralSocketType {self.number}" if (__coconut_none_coalesce_1__ := _type_names.get(self.number)) is None else __coconut_none_coalesce_1__))  #140 (line in Coconut source)


    @_coconut_tco  #143 (line in Coconut source)
    def __repr__(self) -> str:  #143 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #143 (line in Coconut source)


    #: GeneralSocketType :: CInt -> SocketType

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('number',))  #143 (line in Coconut source)

GeneralSocketType = SocketType  #147 (line in Coconut source)

#: NoSocketType :: SocketType
#: -- any type, for hints
NoSocketType: SocketType = SocketType(0)  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
#: Stream :: SocketType
#: -- a connection, such as TCP's
Stream: SocketType = SocketType(int(_socket.SOCK_STREAM))  #154 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #154 (line in Coconut source)
#: Datagram :: SocketType
#: -- separate messages, such as UDP's
Datagram: SocketType = SocketType(int(_socket.SOCK_DGRAM))  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)
#: Raw :: SocketType
Raw: SocketType = SocketType(int(getattr(_socket, "SOCK_RAW", -1)))  #159 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #159 (line in Coconut source)
#: RDM :: SocketType
RDM: SocketType = SocketType(int(getattr(_socket, "SOCK_RDM", -1)))  #161 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #161 (line in Coconut source)
#: SeqPacket :: SocketType
SeqPacket: SocketType = SocketType(int(getattr(_socket, "SOCK_SEQPACKET", -1)))  #163 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #163 (line in Coconut source)
#: UnsupportedSocketType :: SocketType
UnsupportedSocketType: SocketType = SocketType(-1)  #165 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #165 (line in Coconut source)

_type_names: T.Dict[int, str] = {  #167 (line in Coconut source)
    -1: "UnsupportedSocketType",  #168 (line in Coconut source)
    0: "NoSocketType",  #169 (line in Coconut source)
    Stream.number: "Stream",  #170 (line in Coconut source)
    Datagram.number: "Datagram"  #171 (line in Coconut source)
    } | {  #172 (line in Coconut source)
    getattr(_socket, python): name  #173 (line in Coconut source)
    for python,  #174 (line in Coconut source)
    name in (("SOCK_RAW", "Raw"), ("SOCK_RDM", "RDM"), ("SOCK_SEQPACKET", "SeqPacket"))  #175 (line in Coconut source)
    if (hasattr)(_socket, python)}  #176 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #167 (line in Coconut source)


def isSupportedSocketType(t: SocketType) -> bool:  #180 (line in Coconut source)
    """
    isSupportedSocketType :: SocketType -> Bool
    """  #183 (line in Coconut source)
    return t.number >= 0  #184 (line in Coconut source)


# Numbers and names:

#: type ProtocolNumber = CInt
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSupportedSocketType)  #180 (line in Coconut source)


if TYPE_CHECKING:  #190 (line in Coconut source)
    ProtocolNumber = _coconut.TypeAliasType("ProtocolNumber", 'int')  # type: _coconut.typing.TypeAlias  #190 (line in Coconut source)
else:  #190 (line in Coconut source)
    ProtocolNumber = _coconut_type_alias('ProtocolNumber', 'int', _coconut.globals())  #190 (line in Coconut source)


#: defaultProtocol :: ProtocolNumber
defaultProtocol: ProtocolNumber = 0  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)

#: type PortNumber = Word16
if TYPE_CHECKING:  #196 (line in Coconut source)
    PortNumber = _coconut.TypeAliasType("PortNumber", 'int')  # type: _coconut.typing.TypeAlias  #196 (line in Coconut source)
else:  #196 (line in Coconut source)
    PortNumber = _coconut_type_alias('PortNumber', 'int', _coconut.globals())  #196 (line in Coconut source)


#: defaultPort :: PortNumber
#: -- any that's free
defaultPort: PortNumber = 0  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)

#: type HostName = String
if TYPE_CHECKING:  #203 (line in Coconut source)
    HostName = _coconut.TypeAliasType("HostName", 'str')  # type: _coconut.typing.TypeAlias  #203 (line in Coconut source)
else:  #203 (line in Coconut source)
    HostName = _coconut_type_alias('HostName', 'str', _coconut.globals())  #203 (line in Coconut source)


#: type ServiceName = String
#: -- "http" or "80"
if TYPE_CHECKING:  #207 (line in Coconut source)
    ServiceName = _coconut.TypeAliasType("ServiceName", 'str')  # type: _coconut.typing.TypeAlias  #207 (line in Coconut source)
else:  #207 (line in Coconut source)
    ServiceName = _coconut_type_alias('ServiceName', 'str', _coconut.globals())  #207 (line in Coconut source)


#: type HostAddress = Word32
#: -- the four bytes as they're in memory: tupleToHostAddress makes one
if TYPE_CHECKING:  #211 (line in Coconut source)
    HostAddress = _coconut.TypeAliasType("HostAddress", 'int')  # type: _coconut.typing.TypeAlias  #211 (line in Coconut source)
else:  #211 (line in Coconut source)
    HostAddress = _coconut_type_alias('HostAddress', 'int', _coconut.globals())  #211 (line in Coconut source)


#: type HostAddress6 = (Word32, Word32, Word32, Word32)
if TYPE_CHECKING:  #214 (line in Coconut source)
    HostAddress6 = _coconut.TypeAliasType("HostAddress6", '(_coconut.typing.Tuple[int, int, int, int])')  # type: _coconut.typing.TypeAlias  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    HostAddress6 = _coconut_type_alias('HostAddress6', '(_coconut.typing.Tuple[int, int, int, int])', _coconut.globals())  #214 (line in Coconut source)


#: type FlowInfo = Word32
if TYPE_CHECKING:  #217 (line in Coconut source)
    FlowInfo = _coconut.TypeAliasType("FlowInfo", 'int')  # type: _coconut.typing.TypeAlias  #217 (line in Coconut source)
else:  #217 (line in Coconut source)
    FlowInfo = _coconut_type_alias('FlowInfo', 'int', _coconut.globals())  #217 (line in Coconut source)


#: type ScopeID = Word32
if TYPE_CHECKING:  #220 (line in Coconut source)
    ScopeID = _coconut.TypeAliasType("ScopeID", 'int')  # type: _coconut.typing.TypeAlias  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    ScopeID = _coconut_type_alias('ScopeID', 'int', _coconut.globals())  #220 (line in Coconut source)



@_coconut_tco  #223 (line in Coconut source)
def tupleToHostAddress(parts: (_coconut.typing.Tuple[int, int, int, int])) -> HostAddress:  #223 (line in Coconut source)
    """
    tupleToHostAddress :: (Word8, Word8, Word8, Word8) -> HostAddress
    -- tupleToHostAddress((127, 0, 0, 1)) is localhost
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(int.from_bytes)(bytes(parts), _sys.byteorder)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupleToHostAddress)  #223 (line in Coconut source)


def hostAddressToTuple(host: HostAddress) -> (_coconut.typing.Tuple[int, int, int, int]):  #231 (line in Coconut source)
    """
    hostAddressToTuple :: HostAddress -> (Word8, Word8, Word8, Word8)
    """  #234 (line in Coconut source)
    _coconut_type_expr_0 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int, int, int])  #235 (line in Coconut source)
    return (T.cast)(_coconut.Annotated['(_coconut.tuple[int, int, int, int])', _coconut_type_expr_0], unpack("4B", host.to_bytes(4, _sys.byteorder)))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hostAddressToTuple)  #231 (line in Coconut source)


def tupleToHostAddress6(  #238 (line in Coconut source)
    parts: (_coconut.typing.Tuple[int, int, int, int, int, int, int, int])  #239 (line in Coconut source)
    ) -> HostAddress6:  #240 (line in Coconut source)
    """
    tupleToHostAddress6 :: (Word16, Word16, Word16, Word16, Word16, Word16, Word16, Word16) -> HostAddress6
    """  #243 (line in Coconut source)
    _coconut_type_expr_1 = lambda: not TYPE_CHECKING and (_coconut.typing.Tuple[int, int, int, int])  #244 (line in Coconut source)
    return (T.cast)(_coconut.Annotated['(_coconut.tuple[int, int, int, int])', _coconut_type_expr_1], unpack(">4I", pack(">8H", *parts)))  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tupleToHostAddress6)  #238 (line in Coconut source)


def hostAddress6ToTuple(host: HostAddress6) -> (_coconut.typing.Tuple[int, int, int, int, int, int, int, int]):  #247 (line in Coconut source)
    """
    hostAddress6ToTuple :: HostAddress6 -> (Word16, Word16, Word16, Word16, Word16, Word16, Word16, Word16)
    """  #250 (line in Coconut source)
    _coconut_type_expr_2 = lambda: not TYPE_CHECKING and (  #251 (line in Coconut source)
        _coconut.typing.Tuple[int, int, int, int, int, int, int, int])  #252 (line in Coconut source)
    return (T.cast)(_coconut.Annotated['(_coconut.tuple[int, int, int, int, int, int, int, int])', _coconut_type_expr_2], unpack(">8H", pack(">4I", *host)))  #251 (line in Coconut source)


# Addresses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hostAddress6ToTuple)  #247 (line in Coconut source)


class _coconut_union_SockAddr(_coconut.union_base):  #259 (line in Coconut source)
    """
    data SockAddr = SockAddrInet PortNumber HostAddress
                  | SockAddrInet6 PortNumber FlowInfo HostAddress6 ScopeID
                  | SockAddrUnix String
    -- one is shown as 127.0.0.1:80, [::1]:80, or its path
    """  #265 (line in Coconut source)
    __slots__ = ()  #259 (line in Coconut source)
    if TYPE_CHECKING:  #259 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[SockAddrInet], _coconut.typing.Type[SockAddrInet6], _coconut.typing.Type[SockAddrUnix]], ...]]'  #259 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_SockAddr]]'  #259 (line in Coconut source)
    else:  #259 (line in Coconut source)
        _coconut_union_variants = ('SockAddrInet', 'SockAddrInet6', 'SockAddrUnix')  #259 (line in Coconut source)

    def __show__(self: SockAddr) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #278 (line in Coconut source)
        _coconut_case_match_to_0 = self  #278 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #279 (line in Coconut source)
            _coconut_match_set_name_port = _coconut_sentinel  #279 (line in Coconut source)
            _coconut_match_set_name_host = _coconut_sentinel  #279 (line in Coconut source)
            port = _coconut_sentinel  #279 (line in Coconut source)
            host = _coconut_sentinel  #279 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, SockAddrInet):  #279 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is SockAddrInet and _coconut.len(_coconut_case_match_to_0) == 2 else _coconut_match_data_fields(_coconut_case_match_to_0, SockAddrInet, 'SockAddrInet', 2)  #279 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #279 (line in Coconut source)
                _coconut_match_set_name_port = _coconut_match_temp_0[0]  #279 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_0[1]  #279 (line in Coconut source)
                _coconut_case_match_check_0 = True  #279 (line in Coconut source)
        if _coconut_case_match_check_0:  #279 (line in Coconut source)
            port = _coconut_match_set_name_port  #279 (line in Coconut source)
            host = _coconut_match_set_name_host  #279 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #279 (line in Coconut source)
            return f"{_dotted(host)}:{port}"  #279 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #280 (line in Coconut source)
            if TYPE_CHECKING:  #280 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #280 (line in Coconut source)
                _coconut_match_set_name_port = _coconut_sentinel  #280 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #280 (line in Coconut source)
                port = _coconut_sentinel  #280 (line in Coconut source)
                host = _coconut_sentinel  #280 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, SockAddrInet6):  #280 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is SockAddrInet6 and _coconut.len(_coconut_case_match_to_0) == 4 else _coconut_match_data_fields(_coconut_case_match_to_0, SockAddrInet6, 'SockAddrInet6', 4)  #280 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #280 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_1[0]  #280 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_1[2]  #280 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #280 (line in Coconut source)
            if _coconut_case_match_check_0:  #280 (line in Coconut source)
                port = _coconut_match_set_name_port  #280 (line in Coconut source)
                host = _coconut_match_set_name_host  #280 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #280 (line in Coconut source)
                return f"[{_with_colons(host)}]:{port}"  #280 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #281 (line in Coconut source)
            if TYPE_CHECKING:  #281 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #281 (line in Coconut source)
                _coconut_match_set_name_path = _coconut_sentinel  #281 (line in Coconut source)
                path = _coconut_sentinel  #281 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, SockAddrUnix):  #281 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_case_match_to_0 if _coconut_type(_coconut_case_match_to_0) is SockAddrUnix and _coconut.len(_coconut_case_match_to_0) == 1 else _coconut_match_data_fields(_coconut_case_match_to_0, SockAddrUnix, 'SockAddrUnix', 1)  #281 (line in Coconut source)
                if _coconut_match_temp_2 is not None:  #281 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_2[0]  #281 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #281 (line in Coconut source)
            if _coconut_case_match_check_0:  #281 (line in Coconut source)
                path = _coconut_match_set_name_path  #281 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #281 (line in Coconut source)
                return path  #281 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, SockAddrInet) or _coconut.isinstance(_coconut_case_match_to_0, SockAddrInet6) or _coconut.isinstance(_coconut_case_match_to_0, SockAddrUnix):  #278 (line in Coconut source)
                    _coconut.match_already_handled()  #278 (line in Coconut source)
                else:  #278 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #278 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #278 (line in Coconut source)

        raise _coconut_MatchError('def __show__(self) -> str = match self:', _coconut_case_match_to_0)  #278 (line in Coconut source)


    @_coconut_tco  #283 (line in Coconut source)
    def __repr__(self: SockAddr) -> str:  # pyright: ignore[reportGeneralTypeIssues]  #283 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #283 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #259 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_SockAddr = _coconut.class_named(_coconut_py_str('SockAddr'))(_coconut_union_SockAddr)  #259 (line in Coconut source)
class SockAddrInet(_coconut_union_SockAddr, _coconut.NamedTuple("SockAddrInet", [("port", 'PortNumber'), ("host", 'HostAddress')]), _coconut.union_variant):  #266 (line in Coconut source)
    __slots__ = ()  #266 (line in Coconut source)
    _coconut_is_data = True  #266 (line in Coconut source)
    __match_args__ = ('port', 'host')  #266 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #266 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #266 (line in Coconut source)
    def __eq__(self, other):  #266 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #266 (line in Coconut source)
    def __hash__(self):  #266 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #266 (line in Coconut source)
    if not TYPE_CHECKING:  #266 (line in Coconut source)
        port: PortNumber  #266 (line in Coconut source)
        host: HostAddress  #266 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #266 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #266 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #266 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #266 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (port, host,) = _coconut.data_field_getters(2)  #266 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #266 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('port', 'host'))  #266 (line in Coconut source)

class SockAddrInet6(_coconut_union_SockAddr, _coconut.NamedTuple("SockAddrInet6", [("port", 'PortNumber'), ("flow", 'FlowInfo'), ("host", 'HostAddress6'), ("scope", 'ScopeID')]), _coconut.union_variant):  #268 (line in Coconut source)
    __slots__ = ()  #268 (line in Coconut source)
    _coconut_is_data = True  #268 (line in Coconut source)
    __match_args__ = ('port', 'flow', 'host', 'scope')  #268 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #268 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #268 (line in Coconut source)
    def __eq__(self, other):  #268 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #268 (line in Coconut source)
    def __hash__(self):  #268 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #268 (line in Coconut source)
    if not TYPE_CHECKING:  #268 (line in Coconut source)
        port: PortNumber  #268 (line in Coconut source)
        flow: FlowInfo  #268 (line in Coconut source)
        host: HostAddress6  #268 (line in Coconut source)
        scope: ScopeID  #268 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #268 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #268 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #268 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #268 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (port, flow, host, scope,) = _coconut.data_field_getters(4)  #268 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #268 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('port', 'flow', 'host', 'scope'))  #268 (line in Coconut source)

class SockAddrUnix(_coconut_union_SockAddr, _coconut.NamedTuple("SockAddrUnix", [("path", 'str')]), _coconut.union_variant):  #275 (line in Coconut source)
    __slots__ = ()  #275 (line in Coconut source)
    _coconut_is_data = True  #275 (line in Coconut source)
    __match_args__ = ('path',)  #275 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #275 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #275 (line in Coconut source)
    def __eq__(self, other):  #275 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #275 (line in Coconut source)
    def __hash__(self):  #275 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #275 (line in Coconut source)
    if not TYPE_CHECKING:  #275 (line in Coconut source)
        path: str  #275 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #275 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #275 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #275 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #275 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #275 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #275 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #275 (line in Coconut source)

if TYPE_CHECKING:  #259 (line in Coconut source)
    SockAddr = SockAddrInet | SockAddrInet6 | SockAddrUnix  #259 (line in Coconut source)
else:  #259 (line in Coconut source)
    _coconut_union_SockAddr.__union_variants__ = (SockAddrInet, SockAddrInet6, SockAddrUnix)  #259 (line in Coconut source)
    _coconut_union_SockAddr.__union__ = _coconut_union_SockAddr  #259 (line in Coconut source)
    SockAddr = _coconut_union_SockAddr  #259 (line in Coconut source)

def _dotted(host: HostAddress) -> str:  #286 (line in Coconut source)
    return ".".join(map(str, hostAddressToTuple(host)))  #286 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_dotted)  #286 (line in Coconut source)


def _with_colons(host: HostAddress6) -> str:  #289 (line in Coconut source)
    return str(IPv6Address(pack(">4I", *host)))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_colons)  #289 (line in Coconut source)


if TYPE_CHECKING:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    def isSupportedSockAddr(address: SockAddr) -> bool:  #292 (line in Coconut source)
        """
    isSupportedSockAddr :: SockAddr -> Bool
    """  #292 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #292 (line in Coconut source)
            if _coconut.isinstance(address, SockAddrInet) or _coconut.isinstance(address, SockAddrInet6) or _coconut.isinstance(address, SockAddrUnix):  #292 (line in Coconut source)
                pass  #292 (line in Coconut source)
            else:  #292 (line in Coconut source)
                _coconut.match_must_be_total(address)  #292 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet):  #297 (line in Coconut source)
            return isSupportedFamily(AF_INET)  #297 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet6):  #298 (line in Coconut source)
            return isSupportedFamily(AF_INET6)  #298 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrUnix):  #299 (line in Coconut source)
            return isSupportedFamily(AF_UNIX)  #299 (line in Coconut source)


        raise _coconut.NotImplementedError  #292 (line in Coconut source)
else:  #292 (line in Coconut source)
    @_coconut_tco  #292 (line in Coconut source)
    @_coconut_match_params('1 address', {"address": 'SockAddr', "return": 'bool'})  #292 (line in Coconut source)
    def isSupportedSockAddr(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #292 (line in Coconut source)
        """
    isSupportedSockAddr :: SockAddr -> Bool
    """  #292 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #292 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #292 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #292 (line in Coconut source)
        if not _coconut_match_check_0:  #297 (line in Coconut source)
            if _coconut_match_args_len == 1:  #297 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, SockAddrInet):  #297 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is SockAddrInet and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, SockAddrInet, 'SockAddrInet', 2)  #297 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_0 = True  #297 (line in Coconut source)
            if _coconut_match_check_0:  #297 (line in Coconut source)

                return _coconut_tail_call_of(isSupportedFamily)(AF_INET)  #297 (line in Coconut source)

        if not _coconut_match_check_0:  #298 (line in Coconut source)
            if _coconut_match_args_len == 1:  #298 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0]  #298 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, SockAddrInet6):  #298 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_temp_5 if _coconut_type(_coconut_match_temp_5) is SockAddrInet6 and _coconut.len(_coconut_match_temp_5) == 4 else _coconut_match_data_fields(_coconut_match_temp_5, SockAddrInet6, 'SockAddrInet6', 4)  #298 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_0 = True  #298 (line in Coconut source)
            if _coconut_match_check_0:  #298 (line in Coconut source)

                return _coconut_tail_call_of(isSupportedFamily)(AF_INET6)  #298 (line in Coconut source)

        if not _coconut_match_check_0:  #299 (line in Coconut source)
            if _coconut_match_args_len == 1:  #299 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0]  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, SockAddrUnix):  #299 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_temp_7 if _coconut_type(_coconut_match_temp_7) is SockAddrUnix and _coconut.len(_coconut_match_temp_7) == 1 else _coconut_match_data_fields(_coconut_match_temp_7, SockAddrUnix, 'SockAddrUnix', 1)  #299 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_0 = True  #299 (line in Coconut source)
            if _coconut_match_check_0:  #299 (line in Coconut source)

                return _coconut_tail_call_of(isSupportedFamily)(AF_UNIX)  #299 (line in Coconut source)



        if _coconut_match_check_0 is False:  #292 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isSupportedSockAddr', _coconut_match_args, _coconut_match_kwargs)  #292 (line in Coconut source)




if TYPE_CHECKING:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    def _to_python(address: SockAddr) -> T.Any:  #302 (line in Coconut source)
        """The address as Python's socket module has it."""  #302 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #302 (line in Coconut source)
            if _coconut.isinstance(address, SockAddrInet) or _coconut.isinstance(address, SockAddrInet6) or _coconut.isinstance(address, SockAddrUnix):  #302 (line in Coconut source)
                pass  #302 (line in Coconut source)
            else:  #302 (line in Coconut source)
                _coconut.match_must_be_total(address)  #302 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet):  #305 (line in Coconut source)
            _coconut_case_port_0 = address.port  #305 (line in Coconut source)
            _coconut_case_host_0 = address.host  #305 (line in Coconut source)
            return (_dotted(_coconut_case_host_0), _coconut_case_port_0)  #305 (line in Coconut source)
        if _coconut.isinstance(address, SockAddrInet6):  #306 (line in Coconut source)
            _coconut_case_port_1 = address.port  #306 (line in Coconut source)
            flow = address.flow  #306 (line in Coconut source)
            _coconut_case_host_1 = address.host  #306 (line in Coconut source)
            scope = address.scope  #306 (line in Coconut source)
            return (_with_colons(_coconut_case_host_1), _coconut_case_port_1, flow, scope)  #307 (line in Coconut source)
        # (names that start with a zero byte aren't files, and can have any bytes in them)
        if _coconut.isinstance(address, SockAddrUnix):  #310 (line in Coconut source)
            path = address.path  #310 (line in Coconut source)
            return path.encode("latin-1") if path.startswith("\0") else path  #310 (line in Coconut source)


        raise _coconut.NotImplementedError  #302 (line in Coconut source)
else:  #302 (line in Coconut source)
    @_coconut_tco  #302 (line in Coconut source)
    @_coconut_match_params('1 address', {"address": 'SockAddr', "return": 'T.Any'})  #302 (line in Coconut source)
    def _to_python(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #302 (line in Coconut source)
        """The address as Python's socket module has it."""  #302 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #302 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #302 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #302 (line in Coconut source)
        if not _coconut_match_check_1:  #305 (line in Coconut source)
            if _coconut_match_args_len == 1:  #305 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #305 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, SockAddrInet):  #305 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_temp_9 if _coconut_type(_coconut_match_temp_9) is SockAddrInet and _coconut.len(_coconut_match_temp_9) == 2 else _coconut_match_data_fields(_coconut_match_temp_9, SockAddrInet, 'SockAddrInet', 2)  #305 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #305 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_10[0]  #305 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_10[1]  #305 (line in Coconut source)
                        if not _coconut_match_kwargs:  #305 (line in Coconut source)
                            _coconut_match_check_1 = True  #305 (line in Coconut source)
            if _coconut_match_check_1:  #305 (line in Coconut source)
                port = _coconut_match_set_name_port  #305 (line in Coconut source)
                host = _coconut_match_set_name_host  #305 (line in Coconut source)

                return (_dotted(host), port)  #305 (line in Coconut source)

        if not _coconut_match_check_1:  #306 (line in Coconut source)
            if _coconut_match_args_len == 1:  #306 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #306 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, SockAddrInet6):  #306 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_temp_11 if _coconut_type(_coconut_match_temp_11) is SockAddrInet6 and _coconut.len(_coconut_match_temp_11) == 4 else _coconut_match_data_fields(_coconut_match_temp_11, SockAddrInet6, 'SockAddrInet6', 4)  #306 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #306 (line in Coconut source)
                        _coconut_match_set_name_port = _coconut_match_temp_12[0]  #306 (line in Coconut source)
                        _coconut_match_set_name_flow = _coconut_match_temp_12[1]  #306 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_temp_12[2]  #306 (line in Coconut source)
                        _coconut_match_set_name_scope = _coconut_match_temp_12[3]  #306 (line in Coconut source)
                        if not _coconut_match_kwargs:  #306 (line in Coconut source)
                            _coconut_match_check_1 = True  #306 (line in Coconut source)
            if _coconut_match_check_1:  #306 (line in Coconut source)
                port = _coconut_match_set_name_port  #306 (line in Coconut source)
                flow = _coconut_match_set_name_flow  #306 (line in Coconut source)
                host = _coconut_match_set_name_host  #306 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #306 (line in Coconut source)

                return (_with_colons(host), port, flow, scope)  #307 (line in Coconut source)


        if not _coconut_match_check_1:  #310 (line in Coconut source)
            if _coconut_match_args_len == 1:  #310 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0]  #310 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_13, SockAddrUnix):  #310 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_temp_13 if _coconut_type(_coconut_match_temp_13) is SockAddrUnix and _coconut.len(_coconut_match_temp_13) == 1 else _coconut_match_data_fields(_coconut_match_temp_13, SockAddrUnix, 'SockAddrUnix', 1)  #310 (line in Coconut source)
                    if _coconut_match_temp_14 is not None:  #310 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_14[0]  #310 (line in Coconut source)
                        if not _coconut_match_kwargs:  #310 (line in Coconut source)
                            _coconut_match_check_1 = True  #310 (line in Coconut source)
            if _coconut_match_check_1:  #310 (line in Coconut source)
                path = _coconut_match_set_name_path  #310 (line in Coconut source)

                if path.startswith("\0"):  #310 (line in Coconut source)
                    return _coconut_tail_call_of(path.encode)("latin-1")  #310 (line in Coconut source)
                return path  #310 (line in Coconut source)



        if _coconut_match_check_1 is False:  #302 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _to_python', _coconut_match_args, _coconut_match_kwargs)  #302 (line in Coconut source)




if TYPE_CHECKING:  #313 (line in Coconut source)
    def _from_python(address: T.Any) -> SockAddr:  #313 (line in Coconut source)
        """An address of Python's."""  #313 (line in Coconut source)

        if _coconut.isinstance(address, _coconut.abc.Sequence) and not _coconut.isinstance(address, (_coconut.str, _coconut.bytes)) and _coconut.len(address) == 2 and _coconut.bool():  #316 (line in Coconut source)
            _coconut_case_item_0 = address[0]  # pyright: ignore[reportGeneralTypeIssues]  #316 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, str)  #316 (line in Coconut source)
            _coconut_case_host_2 = _coconut_case_item_0  #316 (line in Coconut source)
            _coconut_case_port_2 = address[1]  # pyright: ignore[reportGeneralTypeIssues]  #316 (line in Coconut source)
            return SockAddrInet(  #316 (line in Coconut source)
                _coconut_case_port_2, tupleToHostAddress(unpack("4B", IPv4Address(_coconut_case_host_2).packed)))  #317 (line in Coconut source)
        if _coconut.isinstance(address, _coconut.abc.Sequence) and not _coconut.isinstance(address, (_coconut.str, _coconut.bytes)) and _coconut.len(address) == 4 and _coconut.bool():  #319 (line in Coconut source)
            _coconut_case_item_1 = address[0]  # pyright: ignore[reportGeneralTypeIssues]  #319 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, str)  #319 (line in Coconut source)
            _coconut_case_host_3 = _coconut_case_item_1  #319 (line in Coconut source)
            _coconut_case_port_3 = address[1]  # pyright: ignore[reportGeneralTypeIssues]  #319 (line in Coconut source)
            flow = address[2]  # pyright: ignore[reportGeneralTypeIssues]  #319 (line in Coconut source)
            scope = address[3]  # pyright: ignore[reportGeneralTypeIssues]  #319 (line in Coconut source)
            return SockAddrInet6(  #321 (line in Coconut source)
                _coconut_case_port_3, flow, unpack(">4I", IPv6Address(_coconut_case_host_3.partition("%")[0]).packed), scope)  #322 (line in Coconut source)
        if _coconut.isinstance(address, str):  #324 (line in Coconut source)
            _coconut_case_path_0 = address  #324 (line in Coconut source)
            return SockAddrUnix(_coconut_case_path_0)  #324 (line in Coconut source)
        if _coconut.isinstance(address, bytes):  #325 (line in Coconut source)
            _coconut_case_path_1 = address  #325 (line in Coconut source)
            return SockAddrUnix(_coconut_case_path_1.decode("latin-1"))  #325 (line in Coconut source)
        other = _coconut_sentinel  #326 (line in Coconut source)
        raise ValueError(f"not an address that prelude.Network.Socket knows: {other!r}")  #327 (line in Coconut source)


# Sockets:


else:  #313 (line in Coconut source)
    @_coconut_match_params('1 address', {"address": 'T.Any', "return": 'SockAddr'})  #313 (line in Coconut source)
    def _from_python(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #313 (line in Coconut source)
        """An address of Python's."""  #313 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #313 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #313 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #313 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #313 (line in Coconut source)
        if not _coconut_match_check_2:  #316 (line in Coconut source)
            if _coconut_match_args_len == 1:  #316 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0]  #316 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_15) == 2):  #316 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_15[0]  #316 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #316 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_15[1]  #316 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_16, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_16, str, 'str', 0) is not None)):  #316 (line in Coconut source)
                        if not _coconut_match_kwargs:  #316 (line in Coconut source)
                            _coconut_match_check_2 = True  #316 (line in Coconut source)
            if _coconut_match_check_2:  #316 (line in Coconut source)
                host = _coconut_match_set_name_host  #316 (line in Coconut source)
                port = _coconut_match_set_name_port  #316 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #316 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((str() as host, port))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #316 (line in Coconut source)

                return SockAddrInet(  #316 (line in Coconut source)
                    port, tupleToHostAddress(unpack("4B", IPv4Address(host).packed)))  #317 (line in Coconut source)

        if not _coconut_match_check_2:  #319 (line in Coconut source)
            if _coconut_match_args_len == 1:  #319 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #319 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 4):  #319 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_17[0]  #319 (line in Coconut source)
                    _coconut_match_temp_18 = _coconut_match_temp_17[0]  #319 (line in Coconut source)
                    _coconut_match_set_name_port = _coconut_match_temp_17[1]  #319 (line in Coconut source)
                    _coconut_match_set_name_flow = _coconut_match_temp_17[2]  #319 (line in Coconut source)
                    _coconut_match_set_name_scope = _coconut_match_temp_17[3]  #319 (line in Coconut source)
                    if (_coconut.isinstance(_coconut_match_temp_18, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_18, str, 'str', 0) is not None)):  #319 (line in Coconut source)
                        if not _coconut_match_kwargs:  #319 (line in Coconut source)
                            _coconut_match_check_2 = True  #319 (line in Coconut source)
            if _coconut_match_check_2:  #319 (line in Coconut source)
                host = _coconut_match_set_name_host  #319 (line in Coconut source)
                port = _coconut_match_set_name_port  #319 (line in Coconut source)
                flow = _coconut_match_set_name_flow  #319 (line in Coconut source)
                scope = _coconut_match_set_name_scope  #319 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #319 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case((str() as host, port, flow, scope))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #319 (line in Coconut source)
                # (a scope can be after the address too)
                return SockAddrInet6(  #321 (line in Coconut source)
                    port, flow, unpack(">4I", IPv6Address(host.partition("%")[0]).packed), scope)  #322 (line in Coconut source)

        if not _coconut_match_check_2:  #324 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #324 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #324 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #324 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_19, str)) and ((str is _coconut.str or _coconut_match_fields(_coconut_match_temp_19, str, 'str', 0) is not None)):  #324 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_19  #324 (line in Coconut source)
                    if not _coconut_match_kwargs:  #324 (line in Coconut source)
                        _coconut_match_check_2 = True  #324 (line in Coconut source)
            if _coconut_match_check_2:  #324 (line in Coconut source)
                path = _coconut_match_set_name_path  #324 (line in Coconut source)

                return SockAddrUnix(path)  #324 (line in Coconut source)

        if not _coconut_match_check_2:  #325 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #325 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("path" in _coconut_match_kwargs)):  #325 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("path")  #325 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, bytes)) and ((bytes is _coconut.bytes or _coconut_match_fields(_coconut_match_temp_20, bytes, 'bytes', 0) is not None)):  #325 (line in Coconut source)
                    _coconut_match_set_name_path = _coconut_match_temp_20  #325 (line in Coconut source)
                    if not _coconut_match_kwargs:  #325 (line in Coconut source)
                        _coconut_match_check_2 = True  #325 (line in Coconut source)
            if _coconut_match_check_2:  #325 (line in Coconut source)
                path = _coconut_match_set_name_path  #325 (line in Coconut source)

                return SockAddrUnix(path.decode("latin-1"))  #325 (line in Coconut source)

        if not _coconut_match_check_2:  #326 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #326 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("other" in _coconut_match_kwargs)):  #326 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("other")  #326 (line in Coconut source)
                _coconut_match_set_name_other = _coconut_match_temp_21  #326 (line in Coconut source)
                if not _coconut_match_kwargs:  #326 (line in Coconut source)
                    _coconut_match_check_2 = True  #326 (line in Coconut source)
            if _coconut_match_check_2:  #326 (line in Coconut source)
                other = _coconut_match_set_name_other  #326 (line in Coconut source)

                raise ValueError(f"not an address that prelude.Network.Socket knows: {other!r}")  #327 (line in Coconut source)






        if _coconut_match_check_2 is False:  #313 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _from_python', _coconut_match_args, _coconut_match_kwargs)  #313 (line in Coconut source)




class Socket():  #333 (line in Coconut source)
    """
    data Socket
    -- a socket, whose operations can always be interrupted
    """  #337 (line in Coconut source)
    __slots__ = ("sock",)  #338 (line in Coconut source)

    def __init__(self, sock: _socket.socket) -> None:  #340 (line in Coconut source)
        sock.setblocking(False)  #341 (line in Coconut source)
        self.sock = sock  # NOQA (what it wraps, once)  #342 (line in Coconut source)


    def __show__(self) -> str:  #344 (line in Coconut source)
        return f"<socket: {self.sock.fileno()}>"  #344 (line in Coconut source)


    @_coconut_tco  #346 (line in Coconut source)
    def __repr__(self) -> str:  #346 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #346 (line in Coconut source)


    def __eq__(self, other: object) -> bool:  #348 (line in Coconut source)
        return ((isinstance)(other, Socket) and self.sock is other.sock)  #349 (line in Coconut source)


    def __hash__(self) -> int:  #352 (line in Coconut source)
        return hash(self.sock)  #352 (line in Coconut source)


    @_coconut_tco  #354 (line in Coconut source)
    def fileno(self) -> int:  #354 (line in Coconut source)
        return _coconut_tail_call_of(self.sock.fileno)()  #354 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #354 (line in Coconut source)

@_coconut_tco  #357 (line in Coconut source)
def _closed() -> OSError:  #357 (line in Coconut source)
    """What using a socket that's been closed raises."""  #358 (line in Coconut source)
    return _coconut_tail_call_of(OSError)(_errno.EBADF, _os.strerror(_errno.EBADF))  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_closed)  #357 (line in Coconut source)


@_coconut_tco  #362 (line in Coconut source)
def fdSocket(s: Socket) -> IO[int]:  #362 (line in Coconut source)
    """
    fdSocket :: Socket -> IO CInt
    -- its file descriptor, or -1 if it's been closed
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(IO)(s.fileno)  #367 (line in Coconut source)


#: unsafeFdSocket :: Socket -> IO CInt
if not TYPE_CHECKING: _coconut_lazy_annotate_def(fdSocket)  #362 (line in Coconut source)


unsafeFdSocket = fdSocket  #371 (line in Coconut source)


_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #374 (line in Coconut source)

@_coconut_tco  #377 (line in Coconut source)
def withFdSocket(s: Socket, func: _coconut.typing.Callable[[int], IO[_coconut_typevar_R_0]]) -> IO[_coconut_typevar_R_0]:  #374 (line in Coconut source)
    """
    withFdSocket :: Socket -> (CInt -> IO r) -> IO r
    """  #377 (line in Coconut source)
    return _coconut_tail_call_of(fdSocket(s).__bind__)(func)  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withFdSocket)  #374 (line in Coconut source)


@_coconut_tco  #381 (line in Coconut source)
def touchSocket(s: Socket) -> IO[Unit]:  #381 (line in Coconut source)
    """
    touchSocket :: Socket -> IO ()
    -- keeps the socket from being closed before this, as it would be if
    --  nothing else had it
    """  #386 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)((s, ())[1])  #387 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(touchSocket)  #381 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def mkSocket(fd: int) -> IO[Socket]:  #390 (line in Coconut source)
    """
    mkSocket :: CInt -> IO Socket
    -- a socket that has that file descriptor
    """  #394 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: Socket(_socket.socket(fileno=fd)))  #395 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkSocket)  #390 (line in Coconut source)


@_coconut_tco  #398 (line in Coconut source)
def socketToFd(s: Socket) -> IO[int]:  #398 (line in Coconut source)
    """
    socketToFd :: Socket -> IO CInt
    -- a file descriptor of its own for what the socket's connected to, which
    --  has to be closed; the socket is closed
    """  #403 (line in Coconut source)
    return _coconut_tail_call_of(IO)(_coconut_partial(_detach, s.sock))  #404 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(socketToFd)  #398 (line in Coconut source)


@_coconut_tco  #407 (line in Coconut source)
def _detach(sock: _socket.socket) -> int:  #407 (line in Coconut source)
    if sock.fileno() < 0:  #408 (line in Coconut source)
        raise _closed()  #409 (line in Coconut source)
    return _coconut_tail_call_of(sock.detach)()  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_detach)  #407 (line in Coconut source)


__all__ = [  #413 (line in Coconut source)
    "Family",  #414 (line in Coconut source)
    "GeneralFamily",  #415 (line in Coconut source)
    "AF_UNSPEC",  #416 (line in Coconut source)
    "AF_UNIX",  #417 (line in Coconut source)
    "AF_INET",  #418 (line in Coconut source)
    "AF_INET6",  #419 (line in Coconut source)
    "AF_AX25",  #420 (line in Coconut source)
    "AF_IPX",  #421 (line in Coconut source)
    "AF_APPLETALK",  #422 (line in Coconut source)
    "AF_NETROM",  #423 (line in Coconut source)
    "AF_BRIDGE",  #424 (line in Coconut source)
    "AF_ATMPVC",  #425 (line in Coconut source)
    "AF_X25",  #426 (line in Coconut source)
    "AF_ROSE",  #427 (line in Coconut source)
    "AF_DECnet",  #428 (line in Coconut source)
    "AF_NETBEUI",  #429 (line in Coconut source)
    "AF_SECURITY",  #430 (line in Coconut source)
    "AF_ROUTE",  #431 (line in Coconut source)
    "AF_PACKET",  #432 (line in Coconut source)
    "AF_ASH",  #433 (line in Coconut source)
    "AF_ECONET",  #434 (line in Coconut source)
    "AF_ATMSVC",  #435 (line in Coconut source)
    "AF_SNA",  #436 (line in Coconut source)
    "AF_IRDA",  #437 (line in Coconut source)
    "AF_PPPOX",  #438 (line in Coconut source)
    "AF_WANPIPE",  #439 (line in Coconut source)
    "AF_BLUETOOTH",  #440 (line in Coconut source)
    "AF_CAN",  #441 (line in Coconut source)
    "AF_LINK",  #442 (line in Coconut source)
    "UnsupportedFamily",  #443 (line in Coconut source)
    "isSupportedFamily",  #444 (line in Coconut source)
    "packFamily",  #445 (line in Coconut source)
    "unpackFamily",  #446 (line in Coconut source)
    "SocketType",  #447 (line in Coconut source)
    "GeneralSocketType",  #448 (line in Coconut source)
    "NoSocketType",  #449 (line in Coconut source)
    "Stream",  #450 (line in Coconut source)
    "Datagram",  #451 (line in Coconut source)
    "Raw",  #452 (line in Coconut source)
    "RDM",  #453 (line in Coconut source)
    "SeqPacket",  #454 (line in Coconut source)
    "UnsupportedSocketType",  #455 (line in Coconut source)
    "isSupportedSocketType",  #456 (line in Coconut source)
    "ProtocolNumber",  #457 (line in Coconut source)
    "defaultProtocol",  #458 (line in Coconut source)
    "PortNumber",  #459 (line in Coconut source)
    "defaultPort",  #460 (line in Coconut source)
    "HostName",  #461 (line in Coconut source)
    "ServiceName",  #462 (line in Coconut source)
    "HostAddress",  #463 (line in Coconut source)
    "HostAddress6",  #464 (line in Coconut source)
    "FlowInfo",  #465 (line in Coconut source)
    "ScopeID",  #466 (line in Coconut source)
    "tupleToHostAddress",  #467 (line in Coconut source)
    "hostAddressToTuple",  #468 (line in Coconut source)
    "tupleToHostAddress6",  #469 (line in Coconut source)
    "hostAddress6ToTuple",  #470 (line in Coconut source)
    "SockAddr",  #471 (line in Coconut source)
    "SockAddrInet",  #472 (line in Coconut source)
    "SockAddrInet6",  #473 (line in Coconut source)
    "SockAddrUnix",  #474 (line in Coconut source)
    "isSupportedSockAddr",  #475 (line in Coconut source)
    "Socket",  #476 (line in Coconut source)
    "fdSocket",  #477 (line in Coconut source)
    "unsafeFdSocket",  #478 (line in Coconut source)
    "withFdSocket",  #479 (line in Coconut source)
    "touchSocket",  #480 (line in Coconut source)
    "mkSocket",  #481 (line in Coconut source)
    "socketToFd"]  #482 (line in Coconut source)
