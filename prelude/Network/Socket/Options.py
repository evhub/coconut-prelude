#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6a88c6eb

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../../prelude-source/Network/Socket/Options.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Socket.Options (the network package): the settings of a socket.

    setSocketOption(s, NoDelay, 1)
    setSockOpt(s, Linger, StructLinger(1, 5))

One that this system doesn't have is UnsupportedSocketOption, which
isSupportedSocketOption and whenSupported look for.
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



import socket as _socket  #11 (line in Coconut source)
import sys as _sys  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #13 (line in Coconut source)
from struct import calcsize  #14 (line in Coconut source)
from struct import pack  #14 (line in Coconut source)
from struct import unpack  #14 (line in Coconut source)

from prelude.base.io import IO  #16 (line in Coconut source)
from prelude.base.types import Unit  #17 (line in Coconut source)
from prelude.Network.Socket.Types import HostAddress  #18 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #18 (line in Coconut source)
from prelude.Network.Socket.Types import SocketType  #18 (line in Coconut source)
from prelude.Network.Socket.Types import hostAddressToTuple  #18 (line in Coconut source)
from prelude.typevars import TypeForm  #24 (line in Coconut source)


class SocketOption(_coconut.typing.NamedTuple("SocketOption", [("level", 'int'), ("name", 'int')])):  #27 (line in Coconut source)
    """
    data SocketOption = SockOpt CInt CInt
    -- the level that has the option, and its number there
    """  #31 (line in Coconut source)
    __slots__ = ()  #27 (line in Coconut source)
    _coconut_is_data = True  #27 (line in Coconut source)
    __match_args__ = ('level', 'name')  #27 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #27 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #27 (line in Coconut source)
    def __eq__(self, other):  #27 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        level: int  #27 (line in Coconut source)
        name: int  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, name,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __show__(self) -> str:  #32 (line in Coconut source)
        return ((f"SockOpt {self.level} {self.name}" if (__coconut_none_coalesce_0__ := _names.get((self.level, self.name))) is None else __coconut_none_coalesce_0__))  #33 (line in Coconut source)


    @_coconut_tco  #36 (line in Coconut source)
    def __repr__(self) -> str:  #36 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #36 (line in Coconut source)


#: SockOpt :: CInt -> CInt -> SocketOption

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'name'))  #36 (line in Coconut source)

SockOpt = SocketOption  #40 (line in Coconut source)

# (some that Python's module doesn't have, or only has in later versions)
_LINUX: T.Dict[str, int] = {  #43 (line in Coconut source)
    "SO_ACCEPTCONN": 30,  #44 (line in Coconut source)
    "SO_DOMAIN": 39,  #45 (line in Coconut source)
    "SO_PROTOCOL": 38,  #46 (line in Coconut source)
    "SO_REUSEPORT": 15,  #47 (line in Coconut source)
    "TCP_USER_TIMEOUT": 18,  #48 (line in Coconut source)
    "IP_PKTINFO": 8,  #49 (line in Coconut source)
    "IP_RECVTTL": 12, "IP_RECVTOS": 13, "IP_MTU_DISCOVER": 10  #50 (line in Coconut source)
    } if _sys.platform == "linux" else {}  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def _number(name: str) -> int:  #54 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(_socket, name, _LINUX.get(name, -1))  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #54 (line in Coconut source)


def _option(level: str, *names: str) -> SocketOption:  #57 (line in Coconut source)
    """The first of the options that there is."""  #58 (line in Coconut source)
    number = next(filter(lambda n: n >= 0, map(_number, names)), -1)  #59 (line in Coconut source)
    return SocketOption(_number(level) if number >= 0 else -1, number)  #60 (line in Coconut source)


#: AcceptConn :: SocketOption
#: -- 1 if it's listening; it can only be read
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #57 (line in Coconut source)


AcceptConn: SocketOption = _option("SOL_SOCKET", "SO_ACCEPTCONN")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
Debug: SocketOption = _option("SOL_SOCKET", "SO_DEBUG")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
#: ReuseAddr :: SocketOption
#: -- whether a server can use an address that was in use until just now
ReuseAddr: SocketOption = _option("SOL_SOCKET", "SO_REUSEADDR")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
SoDomain: SocketOption = _option("SOL_SOCKET", "SO_DOMAIN")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
Type: SocketOption = _option("SOL_SOCKET", "SO_TYPE")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
SoProtocol: SocketOption = _option("SOL_SOCKET", "SO_PROTOCOL")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
SoError: SocketOption = _option("SOL_SOCKET", "SO_ERROR")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
DontRoute: SocketOption = _option("SOL_SOCKET", "SO_DONTROUTE")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
Broadcast: SocketOption = _option("SOL_SOCKET", "SO_BROADCAST")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
SendBuffer: SocketOption = _option("SOL_SOCKET", "SO_SNDBUF")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
RecvBuffer: SocketOption = _option("SOL_SOCKET", "SO_RCVBUF")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
KeepAlive: SocketOption = _option("SOL_SOCKET", "SO_KEEPALIVE")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
KeepInit: SocketOption = _option("IPPROTO_TCP", "TCP_KEEPINIT", "TCP_CONNECTIONTIMEOUT")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
OOBInline: SocketOption = _option("SOL_SOCKET", "SO_OOBINLINE")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
#: Linger :: SocketOption
#: -- how many seconds closing it waits for what hasn't been sent; 0 is not at all
Linger: SocketOption = _option("SOL_SOCKET", "SO_LINGER")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
ReusePort: SocketOption = _option("SOL_SOCKET", "SO_REUSEPORT")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
RecvLowWater: SocketOption = _option("SOL_SOCKET", "SO_RCVLOWAT")  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
SendLowWater: SocketOption = _option("SOL_SOCKET", "SO_SNDLOWAT")  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
#: RecvTimeOut :: SocketOption
#: -- in microseconds; it does nothing to these sockets, which never block
RecvTimeOut: SocketOption = _option("SOL_SOCKET", "SO_RCVTIMEO")  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
SendTimeOut: SocketOption = _option("SOL_SOCKET", "SO_SNDTIMEO")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
UseLoopBack: SocketOption = _option("SOL_SOCKET", "SO_USELOOPBACK")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
MaxSegment: SocketOption = _option("IPPROTO_TCP", "TCP_MAXSEG")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
#: NoDelay :: SocketOption
#: -- whether small pieces are sent at once, rather than waiting for more
NoDelay: SocketOption = _option("IPPROTO_TCP", "TCP_NODELAY")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
UserTimeout: SocketOption = _option("IPPROTO_TCP", "TCP_USER_TIMEOUT")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
Cork: SocketOption = _option("IPPROTO_TCP", "TCP_CORK")  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
TimeToLive: SocketOption = _option("IPPROTO_IP", "IP_TTL")  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
RecvIPv4TTL: SocketOption = _option("IPPROTO_IP", "IP_RECVTTL")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
RecvIPv4TOS: SocketOption = _option("IPPROTO_IP", "IP_RECVTOS")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
RecvIPv4PktInfo: SocketOption = _option("IPPROTO_IP", "IP_RECVPKTINFO", "IP_PKTINFO")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
DontFragment: SocketOption = _option("IPPROTO_IP", "IP_DONTFRAG", "IP_MTU_DISCOVER")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
IPv6Only: SocketOption = _option("IPPROTO_IPV6", "IPV6_V6ONLY")  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
RecvIPv6HopLimit: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVHOPLIMIT")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)
RecvIPv6TClass: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVTCLASS")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
RecvIPv6PktInfo: SocketOption = _option(  #106 (line in Coconut source)
    "IPPROTO_IPV6", "IPV6_RECVPKTINFO", "IPV6_PKTINFO")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
MulticastIF: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_IF")  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
MulticastTTL: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_TTL")  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)
MulticastLoop: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_LOOP")  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #111 (line in Coconut source)
#: AddMembership :: SocketOption
#: -- joins a MulticastGroup
AddMembership: SocketOption = _option("IPPROTO_IP", "IP_ADD_MEMBERSHIP")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)
DropMembership: SocketOption = _option("IPPROTO_IP", "IP_DROP_MEMBERSHIP")  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
UnsupportedSocketOption: SocketOption = SocketOption(-1, -1)  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #116 (line in Coconut source)

_names: T.Dict[(_coconut.typing.Tuple[int, int]), str] = {  #118 (line in Coconut source)
    (option.level, option.name): name  #119 (line in Coconut source)
    for name, option in globals().items()  #120 (line in Coconut source)
    if (isinstance)(option, SocketOption) and option.name >= 0  #121 (line in Coconut source)
    } | {(-1, -1): "UnsupportedSocketOption"}  #122 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)


def isSupportedSocketOption(option: SocketOption) -> bool:  #125 (line in Coconut source)
    """
    isSupportedSocketOption :: SocketOption -> Bool
    """  #128 (line in Coconut source)
    return option != UnsupportedSocketOption  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSupportedSocketOption)  #125 (line in Coconut source)


@_coconut_tco  #132 (line in Coconut source)
def whenSupported(option: SocketOption, action: IO[T.Any]) -> IO[Unit]:  #132 (line in Coconut source)
    """
    whenSupported :: SocketOption -> IO a -> IO ()
    """  #135 (line in Coconut source)
    if isSupportedSocketOption(option):  #136 (line in Coconut source)
        return _coconut_tail_call_of(action.__fmap__)(lambda _: ())  #136 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #136 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSupported)  #132 (line in Coconut source)


class StructLinger(_coconut.typing.NamedTuple("StructLinger", [("sl_onoff", 'int'), ("sl_linger", 'int')])):  #142 (line in Coconut source)
    """
    data StructLinger = StructLinger {sl_onoff :: CInt, sl_linger :: CInt}
    -- whether closing a socket waits, and for how many seconds
    """  #146 (line in Coconut source)


    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('sl_onoff', 'sl_linger')  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        sl_onoff: int  #142 (line in Coconut source)
        sl_linger: int  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sl_onoff, sl_linger,) = _coconut.data_field_getters(2)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sl_onoff', 'sl_linger'))  #142 (line in Coconut source)

class SocketTimeout(_coconut.typing.NamedTuple("SocketTimeout", [("microseconds", 'int')])):  #149 (line in Coconut source)
    """
    newtype SocketTimeout = SocketTimeout Word32
    """  #152 (line in Coconut source)


    __slots__ = ()  #149 (line in Coconut source)
    _coconut_is_data = True  #149 (line in Coconut source)
    __match_args__ = ('microseconds',)  #149 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #149 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #149 (line in Coconut source)
    def __eq__(self, other):  #149 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #149 (line in Coconut source)
    def __hash__(self):  #149 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #149 (line in Coconut source)
    if not TYPE_CHECKING:  #149 (line in Coconut source)
        microseconds: int  #149 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #149 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #149 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #149 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #149 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #149 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (microseconds,) = _coconut.data_field_getters(1)  #149 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #149 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('microseconds',))  #149 (line in Coconut source)

class MulticastGroup(_coconut.typing.NamedTuple("MulticastGroup", [("group", 'HostAddress'), ("interface", 'HostAddress')])):  #155 (line in Coconut source)
    """
    data MulticastGroup = MulticastGroup HostAddress HostAddress
    -- a group's address, and the address of the interface to join it on (or
    --  0 for the system's choice)
    """  #160 (line in Coconut source)


#: data SockOptValue
#: -- (which needs no constructor here)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('group', 'interface')  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        group: HostAddress  #155 (line in Coconut source)
        interface: HostAddress  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (group, interface,) = _coconut.data_field_getters(2)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)
    def __new__(cls, group: HostAddress, interface: HostAddress=0):  #155 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (group, interface))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #155 (line in Coconut source)
        _field_defaults = {"interface": __new__.__defaults__[0]}  #155 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('group', 'interface'))  #155 (line in Coconut source)

if TYPE_CHECKING:  #165 (line in Coconut source)
    SockOptValue = _coconut.TypeAliasType("SockOptValue", '_coconut.typing.Union[int, StructLinger, SocketTimeout, MulticastGroup, bytes]')  # type: _coconut.typing.TypeAlias  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    SockOptValue = _coconut_type_alias('SockOptValue', '_coconut.typing.Union[int, StructLinger, SocketTimeout, MulticastGroup, bytes]', _coconut.globals())  #165 (line in Coconut source)



if TYPE_CHECKING:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    def _packed(value: SockOptValue) -> _coconut.typing.Union[int, bytes]:  #168 (line in Coconut source)
        """What the system takes for a value."""  #168 (line in Coconut source)

        if _coconut.isinstance(value, StructLinger):  #171 (line in Coconut source)
            on = value.sl_onoff  #171 (line in Coconut source)
            seconds = value.sl_linger  #171 (line in Coconut source)
            return pack("ii", on, seconds)  #171 (line in Coconut source)
        if _coconut.isinstance(value, SocketTimeout):  #172 (line in Coconut source)
            us = value.microseconds  #172 (line in Coconut source)
            return pack("@ll", us // 1000000, us % 1000000)  #172 (line in Coconut source)
        if _coconut.isinstance(value, MulticastGroup):  #173 (line in Coconut source)
            group = value.group  #173 (line in Coconut source)
            interface = value.interface  #173 (line in Coconut source)
            return bytes(  #173 (line in Coconut source)
                (*hostAddressToTuple(group), *hostAddressToTuple(interface)))  #174 (line in Coconut source)
        return value  #176 (line in Coconut source)


else:  #168 (line in Coconut source)
    @_coconut_tco  #168 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'SockOptValue', "return": '_coconut.typing.Union[int, bytes]'})  #168 (line in Coconut source)
    def _packed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #168 (line in Coconut source)
        """What the system takes for a value."""  #168 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #168 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #168 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #168 (line in Coconut source)
        if not _coconut_match_check_0:  #171 (line in Coconut source)
            if _coconut_match_args_len == 1:  #171 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #171 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StructLinger):  #171 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is StructLinger and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, StructLinger, 'StructLinger', 2)  #171 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #171 (line in Coconut source)
                        _coconut_match_set_name_on = _coconut_match_temp_1[0]  #171 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_1[1]  #171 (line in Coconut source)
                        if not _coconut_match_kwargs:  #171 (line in Coconut source)
                            _coconut_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_match_check_0:  #171 (line in Coconut source)
                on = _coconut_match_set_name_on  #171 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #171 (line in Coconut source)

                return _coconut_tail_call_of(pack)("ii", on, seconds)  #171 (line in Coconut source)

        if not _coconut_match_check_0:  #172 (line in Coconut source)
            if _coconut_match_args_len == 1:  #172 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #172 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SocketTimeout):  #172 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is SocketTimeout and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, SocketTimeout, 'SocketTimeout', 1)  #172 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #172 (line in Coconut source)
                        _coconut_match_set_name_us = _coconut_match_temp_3[0]  #172 (line in Coconut source)
                        if not _coconut_match_kwargs:  #172 (line in Coconut source)
                            _coconut_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_match_check_0:  #172 (line in Coconut source)
                us = _coconut_match_set_name_us  #172 (line in Coconut source)

                return _coconut_tail_call_of(pack)("@ll", us // 1000000, us % 1000000)  #172 (line in Coconut source)

        if not _coconut_match_check_0:  #173 (line in Coconut source)
            if _coconut_match_args_len == 1:  #173 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #173 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MulticastGroup):  #173 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MulticastGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, MulticastGroup, 'MulticastGroup', 2)  #173 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #173 (line in Coconut source)
                        _coconut_match_set_name_group = _coconut_match_temp_5[0]  #173 (line in Coconut source)
                        _coconut_match_set_name_interface = _coconut_match_temp_5[1]  #173 (line in Coconut source)
                        if not _coconut_match_kwargs:  #173 (line in Coconut source)
                            _coconut_match_check_0 = True  #173 (line in Coconut source)
            if _coconut_match_check_0:  #173 (line in Coconut source)
                group = _coconut_match_set_name_group  #173 (line in Coconut source)
                interface = _coconut_match_set_name_interface  #173 (line in Coconut source)

                return bytes(  #173 (line in Coconut source)
                    (*hostAddressToTuple(group), *hostAddressToTuple(interface)))  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #176 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #176 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_6  #176 (line in Coconut source)
                if not _coconut_match_kwargs:  #176 (line in Coconut source)
                    _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                value = _coconut_match_set_name_value  #176 (line in Coconut source)

                return value  #176 (line in Coconut source)



        if _coconut_match_check_0 is False:  #168 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _packed', _coconut_match_args, _coconut_match_kwargs)  #168 (line in Coconut source)




@_coconut_tco  #179 (line in Coconut source)
def setSockOpt(s: Socket, option: SocketOption, value: SockOptValue) -> IO[Unit]:  #179 (line in Coconut source)
    """
    setSockOpt :: Storable a => Socket -> SocketOption -> a -> IO ()
    -- sets an option to an int, or one of the types of values above
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.setsockopt(option.level, option.name, _packed(value)) or ())  #184 (line in Coconut source)


#: setSockOptValue :: Socket -> SocketOption -> SockOptValue -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSockOpt)  #179 (line in Coconut source)


setSockOptValue = setSockOpt  #188 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #191 (line in Coconut source)

@_coconut_tco  #195 (line in Coconut source)
def getSockOpt(tp: TypeForm[_coconut_typevar_A_0], s: Socket, option: SocketOption) -> IO[_coconut_typevar_A_0]:  #191 (line in Coconut source)
    """
    getSockOpt :: Storable a => Socket -> SocketOption -> IO a
    -- an option's value, as that type: getSockOpt(StructLinger, s, Linger)
    """  #195 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _unpacked(tp, s, option))  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSockOpt)  #191 (line in Coconut source)


if TYPE_CHECKING:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    def _unpacked(tp: T.Any, s: Socket, option: SocketOption) -> T.Any:  #199 (line in Coconut source)

        _coconut_case_tp_0 = tp  #201 (line in Coconut source)
        if _coconut_case_tp_0 is StructLinger:  #201 (line in Coconut source)
            return StructLinger(  #202 (line in Coconut source)
                *unpack("ii", s.sock.getsockopt(option.level, option.name, calcsize("ii"))))  #203 (line in Coconut source)
        _coconut_case_tp_1 = tp  #205 (line in Coconut source)
        if _coconut_case_tp_1 is SocketTimeout:  #205 (line in Coconut source)
            seconds, us = unpack(  #206 (line in Coconut source)
                "@ll", s.sock.getsockopt(option.level, option.name, calcsize("@ll")))  #207 (line in Coconut source)
            return SocketTimeout(seconds * 1000000 + us)  #209 (line in Coconut source)
        _coconut_case_tp_2 = tp  #210 (line in Coconut source)
        if _coconut_case_tp_2 is bytes:  #210 (line in Coconut source)
            return s.sock.getsockopt(  #210 (line in Coconut source)
                option.level, option.name, 1024)  #211 (line in Coconut source)
        return s.sock.getsockopt(option.level, option.name)  #213 (line in Coconut source)


else:  #199 (line in Coconut source)
    @_coconut_tco  #199 (line in Coconut source)
    @_coconut_match_params('0 tp, s, option', {"tp": 'T.Any', "s": 'Socket', "option": 'SocketOption', "return": 'T.Any'})  #199 (line in Coconut source)
    def _unpacked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #199 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #199 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #199 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #199 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #199 (line in Coconut source)
        if not _coconut_match_check_1:  #201 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #201 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #201 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #201 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #201 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #201 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #201 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #201 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_9  #201 (line in Coconut source)
                if not _coconut_match_kwargs:  #201 (line in Coconut source)
                    _coconut_match_check_1 = True  #201 (line in Coconut source)
            if _coconut_match_check_1:  #201 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #201 (line in Coconut source)
                s = _coconut_match_set_name_s  #201 (line in Coconut source)
                option = _coconut_match_set_name_option  #201 (line in Coconut source)
                if tp is StructLinger:  #201 (line in Coconut source)

                    return StructLinger(  #202 (line in Coconut source)
                        *unpack("ii", s.sock.getsockopt(option.level, option.name, calcsize("ii"))))  #203 (line in Coconut source)
                else:  #201 (line in Coconut source)
                    _coconut_match_check_1 = False  #201 (line in Coconut source)

        if not _coconut_match_check_1:  #205 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #205 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #205 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #205 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #205 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #205 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #205 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_11  #205 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_12  #205 (line in Coconut source)
                if not _coconut_match_kwargs:  #205 (line in Coconut source)
                    _coconut_match_check_1 = True  #205 (line in Coconut source)
            if _coconut_match_check_1:  #205 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #205 (line in Coconut source)
                s = _coconut_match_set_name_s  #205 (line in Coconut source)
                option = _coconut_match_set_name_option  #205 (line in Coconut source)
                if tp is SocketTimeout:  #205 (line in Coconut source)

                    seconds, us = unpack(  #206 (line in Coconut source)
                        "@ll", s.sock.getsockopt(option.level, option.name, calcsize("@ll")))  #207 (line in Coconut source)
                    return SocketTimeout(seconds * 1000000 + us)  #209 (line in Coconut source)
                else:  #205 (line in Coconut source)
                    _coconut_match_check_1 = False  #205 (line in Coconut source)

        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #210 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #210 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #210 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #210 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_14  #210 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_15  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #210 (line in Coconut source)
                s = _coconut_match_set_name_s  #210 (line in Coconut source)
                option = _coconut_match_set_name_option  #210 (line in Coconut source)
                if tp is bytes:  #210 (line in Coconut source)

                    return _coconut_tail_call_of(s.sock.getsockopt)(  #210 (line in Coconut source)
                        option.level, option.name, 1024)  #211 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    _coconut_match_check_1 = False  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #213 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #213 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_16  #213 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_17  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)
                s = _coconut_match_set_name_s  #213 (line in Coconut source)
                option = _coconut_match_set_name_option  #213 (line in Coconut source)

                return _coconut_tail_call_of(s.sock.getsockopt)(option.level, option.name)  #213 (line in Coconut source)



        if _coconut_match_check_1 is False:  #199 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unpacked', _coconut_match_args, _coconut_match_kwargs)  #199 (line in Coconut source)




@_coconut_tco  #216 (line in Coconut source)
def setSocketOption(s: Socket, option: SocketOption, value: int) -> IO[Unit]:  #216 (line in Coconut source)
    """
    setSocketOption :: Socket -> SocketOption -> Int -> IO ()
    -- (Linger's value is in seconds, and the timeouts' in microseconds)
    """  #220 (line in Coconut source)
    return _coconut_tail_call_of(setSockOpt)(s, option, _as_value(option, value))  #221 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSocketOption)  #216 (line in Coconut source)


if TYPE_CHECKING:  #224 (line in Coconut source)
    def _as_value(option: SocketOption, value: int) -> SockOptValue:  #224 (line in Coconut source)

        if option == Linger:  #226 (line in Coconut source)
            return StructLinger(int(value != 0), value)  #226 (line in Coconut source)
        if option in (RecvTimeOut, SendTimeOut):  #227 (line in Coconut source)
            return SocketTimeout(value)  #227 (line in Coconut source)
        return value  #228 (line in Coconut source)


else:  #224 (line in Coconut source)
    @_coconut_match_params('0 option, value', {"option": 'SocketOption', "value": 'int', "return": 'SockOptValue'})  #224 (line in Coconut source)
    def _as_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #224 (line in Coconut source)
        if not _coconut_match_check_2:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #226 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #226 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_18  #226 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_19  #226 (line in Coconut source)
                if not _coconut_match_kwargs:  #226 (line in Coconut source)
                    _coconut_match_check_2 = True  #226 (line in Coconut source)
            if _coconut_match_check_2:  #226 (line in Coconut source)
                option = _coconut_match_set_name_option  #226 (line in Coconut source)
                value = _coconut_match_set_name_value  #226 (line in Coconut source)
                if option == Linger:  #226 (line in Coconut source)

                    return StructLinger(int(value != 0), value)  #226 (line in Coconut source)
                else:  #226 (line in Coconut source)
                    _coconut_match_check_2 = False  #226 (line in Coconut source)

        if not _coconut_match_check_2:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #227 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #227 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_20  #227 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_21  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_2 = True  #227 (line in Coconut source)
            if _coconut_match_check_2:  #227 (line in Coconut source)
                option = _coconut_match_set_name_option  #227 (line in Coconut source)
                value = _coconut_match_set_name_value  #227 (line in Coconut source)
                if option in (RecvTimeOut, SendTimeOut):  #227 (line in Coconut source)

                    return SocketTimeout(value)  #227 (line in Coconut source)
                else:  #227 (line in Coconut source)
                    _coconut_match_check_2 = False  #227 (line in Coconut source)

        if not _coconut_match_check_2:  #228 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #228 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #228 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #228 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_22  #228 (line in Coconut source)
                if not _coconut_match_kwargs:  #228 (line in Coconut source)
                    _coconut_match_check_2 = True  #228 (line in Coconut source)
            if _coconut_match_check_2:  #228 (line in Coconut source)
                value = _coconut_match_set_name_value  #228 (line in Coconut source)

                return value  #228 (line in Coconut source)



        if _coconut_match_check_2 is False:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_value', _coconut_match_args, _coconut_match_kwargs)  #224 (line in Coconut source)




if TYPE_CHECKING:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    def getSocketOption(s: Socket, option: SocketOption) -> IO[int]:  #231 (line in Coconut source)
        """
    getSocketOption :: Socket -> SocketOption -> IO Int
    """  #231 (line in Coconut source)

        if option == Linger:  #236 (line in Coconut source)
            return getSockOpt(StructLinger, s, option).__fmap__(  #237 (line in Coconut source)
                lambda linger: linger.sl_linger if linger.sl_onoff else 0)  #238 (line in Coconut source)
        if option in (RecvTimeOut, SendTimeOut):  #240 (line in Coconut source)
            return getSockOpt(SocketTimeout, s, option).__fmap__(lambda timeout: timeout.microseconds)  #241 (line in Coconut source)
        return getSockOpt(int, s, option)  #242 (line in Coconut source)


else:  #231 (line in Coconut source)
    @_coconut_tco  #231 (line in Coconut source)
    @_coconut_match_params('0 s, option', {"s": 'Socket', "option": 'SocketOption', "return": 'IO[int]'})  #231 (line in Coconut source)
    def getSocketOption(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #231 (line in Coconut source)
        """
    getSocketOption :: Socket -> SocketOption -> IO Int
    """  #231 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #231 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #231 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #231 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #231 (line in Coconut source)
        if not _coconut_match_check_3:  #236 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #236 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #236 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #236 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #236 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_23  #236 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_24  #236 (line in Coconut source)
                if not _coconut_match_kwargs:  #236 (line in Coconut source)
                    _coconut_match_check_3 = True  #236 (line in Coconut source)
            if _coconut_match_check_3:  #236 (line in Coconut source)
                s = _coconut_match_set_name_s  #236 (line in Coconut source)
                option = _coconut_match_set_name_option  #236 (line in Coconut source)
                if option == Linger:  #236 (line in Coconut source)

                    return _coconut_tail_call_of(getSockOpt(StructLinger, s, option).__fmap__)(  #237 (line in Coconut source)
                        lambda linger: linger.sl_linger if linger.sl_onoff else 0)  #238 (line in Coconut source)
                else:  #236 (line in Coconut source)
                    _coconut_match_check_3 = False  #236 (line in Coconut source)

        if not _coconut_match_check_3:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #240 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #240 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_25  #240 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_26  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_3 = True  #240 (line in Coconut source)
            if _coconut_match_check_3:  #240 (line in Coconut source)
                s = _coconut_match_set_name_s  #240 (line in Coconut source)
                option = _coconut_match_set_name_option  #240 (line in Coconut source)
                if option in (RecvTimeOut, SendTimeOut):  #240 (line in Coconut source)

                    return _coconut_tail_call_of(getSockOpt(SocketTimeout, s, option).__fmap__)(lambda timeout: timeout.microseconds)  #241 (line in Coconut source)
                else:  #240 (line in Coconut source)
                    _coconut_match_check_3 = False  #240 (line in Coconut source)

        if not _coconut_match_check_3:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #242 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #242 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_27  #242 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_28  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_3 = True  #242 (line in Coconut source)
            if _coconut_match_check_3:  #242 (line in Coconut source)
                s = _coconut_match_set_name_s  #242 (line in Coconut source)
                option = _coconut_match_set_name_option  #242 (line in Coconut source)

                return _coconut_tail_call_of(getSockOpt)(int, s, option)  #242 (line in Coconut source)



        if _coconut_match_check_3 is False:  #231 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getSocketOption', _coconut_match_args, _coconut_match_kwargs)  #231 (line in Coconut source)




@_coconut_tco  #245 (line in Coconut source)
def getSocketType(s: Socket) -> IO[SocketType]:  #245 (line in Coconut source)
    """
    getSocketType :: Socket -> IO SocketType
    """  #248 (line in Coconut source)
    return _coconut_tail_call_of(getSockOpt(int, s, Type).__fmap__)(SocketType)  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSocketType)  #245 (line in Coconut source)


__all__ = [  #252 (line in Coconut source)
    "SocketOption",  #253 (line in Coconut source)
    "SockOpt",  #254 (line in Coconut source)
    "AcceptConn",  #255 (line in Coconut source)
    "Debug",  #256 (line in Coconut source)
    "ReuseAddr",  #257 (line in Coconut source)
    "SoDomain",  #258 (line in Coconut source)
    "Type",  #259 (line in Coconut source)
    "SoProtocol",  #260 (line in Coconut source)
    "SoError",  #261 (line in Coconut source)
    "DontRoute",  #262 (line in Coconut source)
    "Broadcast",  #263 (line in Coconut source)
    "SendBuffer",  #264 (line in Coconut source)
    "RecvBuffer",  #265 (line in Coconut source)
    "KeepAlive",  #266 (line in Coconut source)
    "KeepInit",  #267 (line in Coconut source)
    "OOBInline",  #268 (line in Coconut source)
    "Linger",  #269 (line in Coconut source)
    "ReusePort",  #270 (line in Coconut source)
    "RecvLowWater",  #271 (line in Coconut source)
    "SendLowWater",  #272 (line in Coconut source)
    "RecvTimeOut",  #273 (line in Coconut source)
    "SendTimeOut",  #274 (line in Coconut source)
    "UseLoopBack",  #275 (line in Coconut source)
    "MaxSegment",  #276 (line in Coconut source)
    "NoDelay",  #277 (line in Coconut source)
    "UserTimeout",  #278 (line in Coconut source)
    "Cork",  #279 (line in Coconut source)
    "TimeToLive",  #280 (line in Coconut source)
    "RecvIPv4TTL",  #281 (line in Coconut source)
    "RecvIPv4TOS",  #282 (line in Coconut source)
    "RecvIPv4PktInfo",  #283 (line in Coconut source)
    "DontFragment",  #284 (line in Coconut source)
    "IPv6Only",  #285 (line in Coconut source)
    "RecvIPv6HopLimit",  #286 (line in Coconut source)
    "RecvIPv6TClass",  #287 (line in Coconut source)
    "RecvIPv6PktInfo",  #288 (line in Coconut source)
    "MulticastIF",  #289 (line in Coconut source)
    "MulticastTTL",  #290 (line in Coconut source)
    "MulticastLoop",  #291 (line in Coconut source)
    "AddMembership",  #292 (line in Coconut source)
    "DropMembership",  #293 (line in Coconut source)
    "UnsupportedSocketOption",  #294 (line in Coconut source)
    "isSupportedSocketOption",  #295 (line in Coconut source)
    "whenSupported",  #296 (line in Coconut source)
    "StructLinger",  #297 (line in Coconut source)
    "SocketTimeout",  #298 (line in Coconut source)
    "MulticastGroup",  #299 (line in Coconut source)
    "SockOptValue",  #300 (line in Coconut source)
    "setSockOpt",  #301 (line in Coconut source)
    "setSockOptValue",  #302 (line in Coconut source)
    "getSockOpt",  #303 (line in Coconut source)
    "setSocketOption",  #304 (line in Coconut source)
    "getSocketOption",  #305 (line in Coconut source)
    "getSocketType"]  #306 (line in Coconut source)
