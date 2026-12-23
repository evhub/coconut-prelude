#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x20cb64a

# Compiled with Coconut version 3.4.0-post_dev35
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
from prelude.typevars import TypeForm  #19 (line in Coconut source)


class SocketOption(_coconut.typing.NamedTuple("SocketOption", [("level", 'int'), ("name", 'int')])):  #22 (line in Coconut source)
    """
    data SocketOption = SockOpt CInt CInt
    -- the level that has the option, and its number there
    """  #26 (line in Coconut source)
    __slots__ = ()  #22 (line in Coconut source)
    _coconut_is_data = True  #22 (line in Coconut source)
    __match_args__ = ('level', 'name')  #22 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #22 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #22 (line in Coconut source)
    def __eq__(self, other):  #22 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #22 (line in Coconut source)
    def __hash__(self):  #22 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #22 (line in Coconut source)
    if not TYPE_CHECKING:  #22 (line in Coconut source)
        level: int  #22 (line in Coconut source)
        name: int  #22 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #22 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #22 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #22 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #22 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, name,) = _coconut.data_field_getters(2)  #22 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #22 (line in Coconut source)

    def __show__(self) -> str:  #27 (line in Coconut source)
        return (f"SockOpt {self.level} {self.name}" if (__coconut_none_coalesce_0__ := _names.get((self.level, self.name))) is None else __coconut_none_coalesce_0__)  #27 (line in Coconut source)


    @_coconut_tco  #29 (line in Coconut source)
    def __repr__(self) -> str:  #29 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #29 (line in Coconut source)


#: SockOpt :: CInt -> CInt -> SocketOption

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'name'))  #29 (line in Coconut source)

SockOpt = SocketOption  #33 (line in Coconut source)

# (some that Python's module doesn't have, or only has in later versions)
_LINUX: T.Dict[str, int] = {  #36 (line in Coconut source)
    "SO_ACCEPTCONN": 30,  #37 (line in Coconut source)
    "SO_DOMAIN": 39,  #38 (line in Coconut source)
    "SO_PROTOCOL": 38,  #39 (line in Coconut source)
    "SO_REUSEPORT": 15,  #40 (line in Coconut source)
    "TCP_USER_TIMEOUT": 18,  #41 (line in Coconut source)
    "IP_PKTINFO": 8,  #42 (line in Coconut source)
    "IP_RECVTTL": 12, "IP_RECVTOS": 13, "IP_MTU_DISCOVER": 10  #43 (line in Coconut source)
    } if _sys.platform == "linux" else {}  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)


@_coconut_tco  #47 (line in Coconut source)
def _number(name: str) -> int:  #47 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(_socket, name, _LINUX.get(name, -1))  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #47 (line in Coconut source)


def _option(level: str, *names: str) -> SocketOption:  #50 (line in Coconut source)
    """The first of the options that there is."""  #51 (line in Coconut source)
    number = next(filter(lambda n: n >= 0, map(_number, names)), -1)  #52 (line in Coconut source)
    return SocketOption(_number(level) if number >= 0 else -1, number)  #53 (line in Coconut source)


#: AcceptConn :: SocketOption
#: -- 1 if it's listening; it can only be read
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #50 (line in Coconut source)


AcceptConn: SocketOption = _option("SOL_SOCKET", "SO_ACCEPTCONN")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
Debug: SocketOption = _option("SOL_SOCKET", "SO_DEBUG")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
#: ReuseAddr :: SocketOption
#: -- whether a server can use an address that was in use until just now
ReuseAddr: SocketOption = _option("SOL_SOCKET", "SO_REUSEADDR")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
SoDomain: SocketOption = _option("SOL_SOCKET", "SO_DOMAIN")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
Type: SocketOption = _option("SOL_SOCKET", "SO_TYPE")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
SoProtocol: SocketOption = _option("SOL_SOCKET", "SO_PROTOCOL")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
SoError: SocketOption = _option("SOL_SOCKET", "SO_ERROR")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
DontRoute: SocketOption = _option("SOL_SOCKET", "SO_DONTROUTE")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
Broadcast: SocketOption = _option("SOL_SOCKET", "SO_BROADCAST")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
SendBuffer: SocketOption = _option("SOL_SOCKET", "SO_SNDBUF")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
RecvBuffer: SocketOption = _option("SOL_SOCKET", "SO_RCVBUF")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
KeepAlive: SocketOption = _option("SOL_SOCKET", "SO_KEEPALIVE")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
KeepInit: SocketOption = _option("IPPROTO_TCP", "TCP_KEEPINIT", "TCP_CONNECTIONTIMEOUT")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
OOBInline: SocketOption = _option("SOL_SOCKET", "SO_OOBINLINE")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
#: Linger :: SocketOption
#: -- how many seconds closing it waits for what hasn't been sent; 0 is not at all
Linger: SocketOption = _option("SOL_SOCKET", "SO_LINGER")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
ReusePort: SocketOption = _option("SOL_SOCKET", "SO_REUSEPORT")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
RecvLowWater: SocketOption = _option("SOL_SOCKET", "SO_RCVLOWAT")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
SendLowWater: SocketOption = _option("SOL_SOCKET", "SO_SNDLOWAT")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
#: RecvTimeOut :: SocketOption
#: -- in microseconds; it does nothing to these sockets, which never block
RecvTimeOut: SocketOption = _option("SOL_SOCKET", "SO_RCVTIMEO")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
SendTimeOut: SocketOption = _option("SOL_SOCKET", "SO_SNDTIMEO")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
UseLoopBack: SocketOption = _option("SOL_SOCKET", "SO_USELOOPBACK")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
MaxSegment: SocketOption = _option("IPPROTO_TCP", "TCP_MAXSEG")  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
#: NoDelay :: SocketOption
#: -- whether small pieces are sent at once, rather than waiting for more
NoDelay: SocketOption = _option("IPPROTO_TCP", "TCP_NODELAY")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
UserTimeout: SocketOption = _option("IPPROTO_TCP", "TCP_USER_TIMEOUT")  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
Cork: SocketOption = _option("IPPROTO_TCP", "TCP_CORK")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
TimeToLive: SocketOption = _option("IPPROTO_IP", "IP_TTL")  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
RecvIPv4TTL: SocketOption = _option("IPPROTO_IP", "IP_RECVTTL")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
RecvIPv4TOS: SocketOption = _option("IPPROTO_IP", "IP_RECVTOS")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
RecvIPv4PktInfo: SocketOption = _option("IPPROTO_IP", "IP_RECVPKTINFO", "IP_PKTINFO")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
DontFragment: SocketOption = _option("IPPROTO_IP", "IP_DONTFRAG", "IP_MTU_DISCOVER")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
IPv6Only: SocketOption = _option("IPPROTO_IPV6", "IPV6_V6ONLY")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
RecvIPv6HopLimit: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVHOPLIMIT")  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
RecvIPv6TClass: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVTCLASS")  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
RecvIPv6PktInfo: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVPKTINFO", "IPV6_PKTINFO")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
MulticastIF: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_IF")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
MulticastTTL: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_TTL")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
MulticastLoop: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_LOOP")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
#: AddMembership :: SocketOption
#: -- joins a MulticastGroup
AddMembership: SocketOption = _option("IPPROTO_IP", "IP_ADD_MEMBERSHIP")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
DropMembership: SocketOption = _option("IPPROTO_IP", "IP_DROP_MEMBERSHIP")  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
UnsupportedSocketOption: SocketOption = SocketOption(-1, -1)  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)

_names: T.Dict[(_coconut.typing.Tuple[int, int]), str] = {  #109 (line in Coconut source)
    (option.level, option.name): name for name, option in globals().items() if (isinstance)(option, SocketOption) and option.name >= 0  #110 (line in Coconut source)
    } | {(-1, -1): "UnsupportedSocketOption"}  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)


def isSupportedSocketOption(option: SocketOption) -> bool:  #114 (line in Coconut source)
    """
    isSupportedSocketOption :: SocketOption -> Bool
    """  #117 (line in Coconut source)
    return option != UnsupportedSocketOption  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSupportedSocketOption)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def whenSupported(option: SocketOption, action: IO[T.Any]) -> IO[Unit]:  #121 (line in Coconut source)
    """
    whenSupported :: SocketOption -> IO a -> IO ()
    """  #124 (line in Coconut source)
    if isSupportedSocketOption(option):  #125 (line in Coconut source)
        return _coconut_tail_call_of(action.__fmap__)(lambda _: ())  #125 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #125 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSupported)  #121 (line in Coconut source)


class StructLinger(_coconut.typing.NamedTuple("StructLinger", [("sl_onoff", 'int'), ("sl_linger", 'int')])):  #131 (line in Coconut source)
    """
    data StructLinger = StructLinger {sl_onoff :: CInt, sl_linger :: CInt}
    -- whether closing a socket waits, and for how many seconds
    """  #135 (line in Coconut source)


    __slots__ = ()  #131 (line in Coconut source)
    _coconut_is_data = True  #131 (line in Coconut source)
    __match_args__ = ('sl_onoff', 'sl_linger')  #131 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #131 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #131 (line in Coconut source)
    def __eq__(self, other):  #131 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #131 (line in Coconut source)
    def __hash__(self):  #131 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #131 (line in Coconut source)
    if not TYPE_CHECKING:  #131 (line in Coconut source)
        sl_onoff: int  #131 (line in Coconut source)
        sl_linger: int  #131 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #131 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #131 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #131 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #131 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #131 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sl_onoff, sl_linger,) = _coconut.data_field_getters(2)  #131 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #131 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sl_onoff', 'sl_linger'))  #131 (line in Coconut source)

class SocketTimeout(_coconut.typing.NamedTuple("SocketTimeout", [("microseconds", 'int')])):  #138 (line in Coconut source)
    """
    newtype SocketTimeout = SocketTimeout Word32
    """  #141 (line in Coconut source)


    __slots__ = ()  #138 (line in Coconut source)
    _coconut_is_data = True  #138 (line in Coconut source)
    __match_args__ = ('microseconds',)  #138 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #138 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #138 (line in Coconut source)
    def __eq__(self, other):  #138 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #138 (line in Coconut source)
    def __hash__(self):  #138 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #138 (line in Coconut source)
    if not TYPE_CHECKING:  #138 (line in Coconut source)
        microseconds: int  #138 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #138 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #138 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #138 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #138 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #138 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (microseconds,) = _coconut.data_field_getters(1)  #138 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #138 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('microseconds',))  #138 (line in Coconut source)

class MulticastGroup(_coconut.typing.NamedTuple("MulticastGroup", [("group", 'HostAddress'), ("interface", 'HostAddress')])):  #144 (line in Coconut source)
    """
    data MulticastGroup = MulticastGroup HostAddress HostAddress
    -- a group's address, and the address of the interface to join it on (or
    --  0 for the system's choice)
    """  #149 (line in Coconut source)


#: data SockOptValue
#: -- (which needs no constructor here)
    __slots__ = ()  #144 (line in Coconut source)
    _coconut_is_data = True  #144 (line in Coconut source)
    __match_args__ = ('group', 'interface')  #144 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #144 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #144 (line in Coconut source)
    def __eq__(self, other):  #144 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #144 (line in Coconut source)
    def __hash__(self):  #144 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        group: HostAddress  #144 (line in Coconut source)
        interface: HostAddress  #144 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #144 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #144 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #144 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #144 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #144 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (group, interface,) = _coconut.data_field_getters(2)  #144 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #144 (line in Coconut source)
    def __new__(cls, group: HostAddress, interface: HostAddress=0):  #144 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (group, interface))  #144 (line in Coconut source)
    if not TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #144 (line in Coconut source)
        _field_defaults = {"interface": __new__.__defaults__[0]}  #144 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('group', 'interface'))  #144 (line in Coconut source)

if TYPE_CHECKING:  #154 (line in Coconut source)
    SockOptValue = _coconut.TypeAliasType("SockOptValue", '_coconut.typing.Union[int, StructLinger, SocketTimeout, MulticastGroup, bytes]')  # type: _coconut.typing.TypeAlias  #154 (line in Coconut source)
else:  #154 (line in Coconut source)
    SockOptValue = _coconut_type_alias('SockOptValue', '_coconut.typing.Union[int, StructLinger, SocketTimeout, MulticastGroup, bytes]', _coconut.globals())  #154 (line in Coconut source)



if TYPE_CHECKING:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    def _packed(value: SockOptValue) -> _coconut.typing.Union[int, bytes]:  #157 (line in Coconut source)
        """What the system takes for a value."""  #157 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    @_coconut_tco  #157 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'SockOptValue', "return": '_coconut.typing.Union[int, bytes]'})  #158 (line in Coconut source)
    def _packed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #157 (line in Coconut source)
        """What the system takes for a value."""  #157 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #157 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #157 (line in Coconut source)

        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #157 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #157 (line in Coconut source)
        if not _coconut_match_check_0:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_match_set_name_on = _coconut_sentinel  #160 (line in Coconut source)
                _coconut_match_set_name_seconds = _coconut_sentinel  #160 (line in Coconut source)
                on = _coconut_sentinel  #160 (line in Coconut source)
                seconds = _coconut_sentinel  #160 (line in Coconut source)
            if _coconut_match_args_len == 1:  #160 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StructLinger):  #160 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is StructLinger and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, StructLinger, 'StructLinger', 2)  #160 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #160 (line in Coconut source)
                        _coconut_match_set_name_on = _coconut_match_temp_1[0]  #160 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_1[1]  #160 (line in Coconut source)
                        if not _coconut_match_kwargs:  #160 (line in Coconut source)
                            _coconut_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_match_check_0:  #160 (line in Coconut source)
                on = _coconut_match_set_name_on  #160 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #160 (line in Coconut source)

                return _coconut_tail_call_of(pack)("ii", on, seconds)  #160 (line in Coconut source)

        if not _coconut_match_check_0:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #161 (line in Coconut source)
                _coconut_match_set_name_us = _coconut_sentinel  #161 (line in Coconut source)
                us = _coconut_sentinel  #161 (line in Coconut source)
            if _coconut_match_args_len == 1:  #161 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #161 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SocketTimeout):  #161 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is SocketTimeout and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, SocketTimeout, 'SocketTimeout', 1)  #161 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #161 (line in Coconut source)
                        _coconut_match_set_name_us = _coconut_match_temp_3[0]  #161 (line in Coconut source)
                        if not _coconut_match_kwargs:  #161 (line in Coconut source)
                            _coconut_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_match_check_0:  #161 (line in Coconut source)
                us = _coconut_match_set_name_us  #161 (line in Coconut source)

                return _coconut_tail_call_of(pack)("@ll", us // 1000000, us % 1000000)  #161 (line in Coconut source)

        if not _coconut_match_check_0:  #162 (line in Coconut source)
            if TYPE_CHECKING:  #162 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #162 (line in Coconut source)
                _coconut_match_set_name_group = _coconut_sentinel  #162 (line in Coconut source)
                _coconut_match_set_name_interface = _coconut_sentinel  #162 (line in Coconut source)
                group = _coconut_sentinel  #162 (line in Coconut source)
                interface = _coconut_sentinel  #162 (line in Coconut source)
            if _coconut_match_args_len == 1:  #162 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #162 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MulticastGroup):  #162 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MulticastGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, MulticastGroup, 'MulticastGroup', 2)  #162 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #162 (line in Coconut source)
                        _coconut_match_set_name_group = _coconut_match_temp_5[0]  #162 (line in Coconut source)
                        _coconut_match_set_name_interface = _coconut_match_temp_5[1]  #162 (line in Coconut source)
                        if not _coconut_match_kwargs:  #162 (line in Coconut source)
                            _coconut_match_check_0 = True  #162 (line in Coconut source)
            if _coconut_match_check_0:  #162 (line in Coconut source)
                group = _coconut_match_set_name_group  #162 (line in Coconut source)
                interface = _coconut_match_set_name_interface  #162 (line in Coconut source)

                return bytes((*hostAddressToTuple(group), *hostAddressToTuple(interface)))  #162 (line in Coconut source)

        if not _coconut_match_check_0:  #163 (line in Coconut source)
            if TYPE_CHECKING:  #163 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #163 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #163 (line in Coconut source)
                value = _coconut_sentinel  #163 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #163 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #163 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_6  #163 (line in Coconut source)
                if not _coconut_match_kwargs:  #163 (line in Coconut source)
                    _coconut_match_check_0 = True  #163 (line in Coconut source)
            if _coconut_match_check_0:  #163 (line in Coconut source)
                value = _coconut_match_set_name_value  #163 (line in Coconut source)

                return value  #163 (line in Coconut source)



        if _coconut_match_check_0 is False:  #157 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _packed:', _coconut_match_args, _coconut_match_kwargs)  #157 (line in Coconut source)




@_coconut_tco  #166 (line in Coconut source)
def setSockOpt(s: Socket, option: SocketOption, value: SockOptValue) -> IO[Unit]:  #166 (line in Coconut source)
    """
    setSockOpt :: Storable a => Socket -> SocketOption -> a -> IO ()
    -- sets an option to an int, or one of the types of values above
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.setsockopt(option.level, option.name, _packed(value)) or ())  #171 (line in Coconut source)


#: setSockOptValue :: Socket -> SocketOption -> SockOptValue -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSockOpt)  #166 (line in Coconut source)


setSockOptValue = setSockOpt  #175 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #178 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def getSockOpt(tp: TypeForm[_coconut_typevar_A_0], s: Socket, option: SocketOption) -> IO[_coconut_typevar_A_0]:  #178 (line in Coconut source)
    """
    getSockOpt :: Storable a => Socket -> SocketOption -> IO a
    -- an option's value, as that type: getSockOpt(StructLinger, s, Linger)
    """  #182 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _unpacked(tp, s, option))  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSockOpt)  #178 (line in Coconut source)


if TYPE_CHECKING:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    def _unpacked(tp: T.Any, s: Socket, option: SocketOption) -> T.Any:  #186 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #186 (line in Coconut source)
else:  #186 (line in Coconut source)
    @_coconut_tco  #186 (line in Coconut source)
    @_coconut_match_params('0 tp, s, option', {"tp": 'T.Any', "s": 'Socket', "option": 'SocketOption', "return": 'T.Any'})  #187 (line in Coconut source)
    def _unpacked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #186 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #186 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #186 (line in Coconut source)

        if TYPE_CHECKING:  #186 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #186 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #186 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #186 (line in Coconut source)
        if not _coconut_match_check_1:  #188 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #188 (line in Coconut source)
            if TYPE_CHECKING:  #188 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #188 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #188 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #188 (line in Coconut source)
                tp = _coconut_sentinel  #188 (line in Coconut source)
                s = _coconut_sentinel  #188 (line in Coconut source)
                option = _coconut_sentinel  #188 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #188 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #188 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #188 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #188 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #188 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #188 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_9  #188 (line in Coconut source)
                if not _coconut_match_kwargs:  #188 (line in Coconut source)
                    _coconut_match_check_1 = True  #188 (line in Coconut source)
            if _coconut_match_check_1:  #188 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #188 (line in Coconut source)
                s = _coconut_match_set_name_s  #188 (line in Coconut source)
                option = _coconut_match_set_name_option  #188 (line in Coconut source)
                if tp is StructLinger:  #188 (line in Coconut source)

                    return StructLinger(*unpack("ii", s.sock.getsockopt(option.level, option.name, calcsize("ii"))))  #189 (line in Coconut source)
                else:  #188 (line in Coconut source)
                    _coconut_match_check_1 = False  #188 (line in Coconut source)

        if not _coconut_match_check_1:  #190 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #190 (line in Coconut source)
            if TYPE_CHECKING:  #190 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #190 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #190 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #190 (line in Coconut source)
                tp = _coconut_sentinel  #190 (line in Coconut source)
                s = _coconut_sentinel  #190 (line in Coconut source)
                option = _coconut_sentinel  #190 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #190 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #190 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #190 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #190 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #190 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_11  #190 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_12  #190 (line in Coconut source)
                if not _coconut_match_kwargs:  #190 (line in Coconut source)
                    _coconut_match_check_1 = True  #190 (line in Coconut source)
            if _coconut_match_check_1:  #190 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #190 (line in Coconut source)
                s = _coconut_match_set_name_s  #190 (line in Coconut source)
                option = _coconut_match_set_name_option  #190 (line in Coconut source)
                if tp is SocketTimeout:  #190 (line in Coconut source)

                    seconds, us = unpack("@ll", s.sock.getsockopt(option.level, option.name, calcsize("@ll")))  #191 (line in Coconut source)
                    return SocketTimeout(seconds * 1000000 + us)  #192 (line in Coconut source)
                else:  #190 (line in Coconut source)
                    _coconut_match_check_1 = False  #190 (line in Coconut source)

        if not _coconut_match_check_1:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if TYPE_CHECKING:  #193 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #193 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #193 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #193 (line in Coconut source)
                tp = _coconut_sentinel  #193 (line in Coconut source)
                s = _coconut_sentinel  #193 (line in Coconut source)
                option = _coconut_sentinel  #193 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #193 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #193 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #193 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #193 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_14  #193 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_15  #193 (line in Coconut source)
                if not _coconut_match_kwargs:  #193 (line in Coconut source)
                    _coconut_match_check_1 = True  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #193 (line in Coconut source)
                s = _coconut_match_set_name_s  #193 (line in Coconut source)
                option = _coconut_match_set_name_option  #193 (line in Coconut source)
                if tp is bytes:  #193 (line in Coconut source)

                    return _coconut_tail_call_of(s.sock.getsockopt)(option.level, option.name, 1024)  #193 (line in Coconut source)
                else:  #193 (line in Coconut source)
                    _coconut_match_check_1 = False  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            if TYPE_CHECKING:  #194 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #194 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #194 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #194 (line in Coconut source)
                s = _coconut_sentinel  #194 (line in Coconut source)
                option = _coconut_sentinel  #194 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #194 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #194 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_16  #194 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_17  #194 (line in Coconut source)
                if not _coconut_match_kwargs:  #194 (line in Coconut source)
                    _coconut_match_check_1 = True  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                s = _coconut_match_set_name_s  #194 (line in Coconut source)
                option = _coconut_match_set_name_option  #194 (line in Coconut source)

                return _coconut_tail_call_of(s.sock.getsockopt)(option.level, option.name)  #194 (line in Coconut source)



        if _coconut_match_check_1 is False:  #186 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unpacked:', _coconut_match_args, _coconut_match_kwargs)  #186 (line in Coconut source)




@_coconut_tco  #197 (line in Coconut source)
def setSocketOption(s: Socket, option: SocketOption, value: int) -> IO[Unit]:  #197 (line in Coconut source)
    """
    setSocketOption :: Socket -> SocketOption -> Int -> IO ()
    -- (Linger's value is in seconds, and the timeouts' in microseconds)
    """  #201 (line in Coconut source)
    return _coconut_tail_call_of(setSockOpt)(s, option, _as_value(option, value))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSocketOption)  #197 (line in Coconut source)


if TYPE_CHECKING:  #205 (line in Coconut source)
    def _as_value(option: SocketOption, value: int) -> SockOptValue:  #205 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #205 (line in Coconut source)
else:  #205 (line in Coconut source)
    @_coconut_match_params('0 option, value', {"option": 'SocketOption', "value": 'int', "return": 'SockOptValue'})  #205 (line in Coconut source)
    def _as_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #205 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #205 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #205 (line in Coconut source)

        if TYPE_CHECKING:  #205 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #205 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #205 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #205 (line in Coconut source)
        if not _coconut_match_check_2:  #207 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #207 (line in Coconut source)
            if TYPE_CHECKING:  #207 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #207 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #207 (line in Coconut source)
                option = _coconut_sentinel  #207 (line in Coconut source)
                value = _coconut_sentinel  #207 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #207 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #207 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #207 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_18  #207 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_19  #207 (line in Coconut source)
                if not _coconut_match_kwargs:  #207 (line in Coconut source)
                    _coconut_match_check_2 = True  #207 (line in Coconut source)
            if _coconut_match_check_2:  #207 (line in Coconut source)
                option = _coconut_match_set_name_option  #207 (line in Coconut source)
                value = _coconut_match_set_name_value  #207 (line in Coconut source)
                if option == Linger:  #207 (line in Coconut source)

                    return StructLinger(int(value != 0), value)  #207 (line in Coconut source)
                else:  #207 (line in Coconut source)
                    _coconut_match_check_2 = False  #207 (line in Coconut source)

        if not _coconut_match_check_2:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if TYPE_CHECKING:  #208 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #208 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #208 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #208 (line in Coconut source)
                option = _coconut_sentinel  #208 (line in Coconut source)
                value = _coconut_sentinel  #208 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #208 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #208 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_20  #208 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_21  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_2 = True  #208 (line in Coconut source)
            if _coconut_match_check_2:  #208 (line in Coconut source)
                option = _coconut_match_set_name_option  #208 (line in Coconut source)
                value = _coconut_match_set_name_value  #208 (line in Coconut source)
                if option in (RecvTimeOut, SendTimeOut):  #208 (line in Coconut source)

                    return SocketTimeout(value)  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_2 = False  #208 (line in Coconut source)

        if not _coconut_match_check_2:  #209 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #209 (line in Coconut source)
            if TYPE_CHECKING:  #209 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #209 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #209 (line in Coconut source)
                value = _coconut_sentinel  #209 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #209 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #209 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_22  #209 (line in Coconut source)
                if not _coconut_match_kwargs:  #209 (line in Coconut source)
                    _coconut_match_check_2 = True  #209 (line in Coconut source)
            if _coconut_match_check_2:  #209 (line in Coconut source)
                value = _coconut_match_set_name_value  #209 (line in Coconut source)

                return value  #209 (line in Coconut source)



        if _coconut_match_check_2 is False:  #205 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_value:', _coconut_match_args, _coconut_match_kwargs)  #205 (line in Coconut source)




if TYPE_CHECKING:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    def getSocketOption(s: Socket, option: SocketOption) -> IO[int]:  #212 (line in Coconut source)
        """
    getSocketOption :: Socket -> SocketOption -> IO Int
    """  #212 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #212 (line in Coconut source)
else:  #212 (line in Coconut source)
    @_coconut_tco  #212 (line in Coconut source)
    @_coconut_match_params('0 s, option', {"s": 'Socket', "option": 'SocketOption', "return": 'IO[int]'})  #215 (line in Coconut source)
    def getSocketOption(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #212 (line in Coconut source)
        """
    getSocketOption :: Socket -> SocketOption -> IO Int
    """  #212 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #212 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #212 (line in Coconut source)

        if TYPE_CHECKING:  #212 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #212 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #212 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #212 (line in Coconut source)
        if not _coconut_match_check_3:  #217 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #217 (line in Coconut source)
            if TYPE_CHECKING:  #217 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #217 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #217 (line in Coconut source)
                s = _coconut_sentinel  #217 (line in Coconut source)
                option = _coconut_sentinel  #217 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #217 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #217 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #217 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_23  #217 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_24  #217 (line in Coconut source)
                if not _coconut_match_kwargs:  #217 (line in Coconut source)
                    _coconut_match_check_3 = True  #217 (line in Coconut source)
            if _coconut_match_check_3:  #217 (line in Coconut source)
                s = _coconut_match_set_name_s  #217 (line in Coconut source)
                option = _coconut_match_set_name_option  #217 (line in Coconut source)
                if option == Linger:  #217 (line in Coconut source)

                    return _coconut_tail_call_of(getSockOpt(StructLinger, s, option).__fmap__)(lambda linger: linger.sl_linger if linger.sl_onoff else 0)  #218 (line in Coconut source)
                else:  #217 (line in Coconut source)
                    _coconut_match_check_3 = False  #217 (line in Coconut source)

        if not _coconut_match_check_3:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if TYPE_CHECKING:  #219 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #219 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #219 (line in Coconut source)
                s = _coconut_sentinel  #219 (line in Coconut source)
                option = _coconut_sentinel  #219 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #219 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #219 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_25  #219 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_26  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_3 = True  #219 (line in Coconut source)
            if _coconut_match_check_3:  #219 (line in Coconut source)
                s = _coconut_match_set_name_s  #219 (line in Coconut source)
                option = _coconut_match_set_name_option  #219 (line in Coconut source)
                if option in (RecvTimeOut, SendTimeOut):  #219 (line in Coconut source)

                    return _coconut_tail_call_of(getSockOpt(SocketTimeout, s, option).__fmap__)(lambda timeout: timeout.microseconds)  #220 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_3 = False  #219 (line in Coconut source)

        if not _coconut_match_check_3:  #221 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
            if TYPE_CHECKING:  #221 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_sentinel  #221 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_sentinel  #221 (line in Coconut source)
                s = _coconut_sentinel  #221 (line in Coconut source)
                option = _coconut_sentinel  #221 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #221 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #221 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_27  #221 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_28  #221 (line in Coconut source)
                if not _coconut_match_kwargs:  #221 (line in Coconut source)
                    _coconut_match_check_3 = True  #221 (line in Coconut source)
            if _coconut_match_check_3:  #221 (line in Coconut source)
                s = _coconut_match_set_name_s  #221 (line in Coconut source)
                option = _coconut_match_set_name_option  #221 (line in Coconut source)

                return _coconut_tail_call_of(getSockOpt)(int, s, option)  #221 (line in Coconut source)



        if _coconut_match_check_3 is False:  #212 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getSocketOption:', _coconut_match_args, _coconut_match_kwargs)  #212 (line in Coconut source)




@_coconut_tco  #224 (line in Coconut source)
def getSocketType(s: Socket) -> IO[SocketType]:  #224 (line in Coconut source)
    """
    getSocketType :: Socket -> IO SocketType
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(getSockOpt(int, s, Type).__fmap__)(SocketType)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSocketType)  #224 (line in Coconut source)


__all__ = [  #231 (line in Coconut source)
    "SocketOption",  #232 (line in Coconut source)
    "SockOpt",  #233 (line in Coconut source)
    "AcceptConn",  #234 (line in Coconut source)
    "Debug",  #235 (line in Coconut source)
    "ReuseAddr",  #236 (line in Coconut source)
    "SoDomain",  #237 (line in Coconut source)
    "Type",  #238 (line in Coconut source)
    "SoProtocol",  #239 (line in Coconut source)
    "SoError",  #240 (line in Coconut source)
    "DontRoute",  #241 (line in Coconut source)
    "Broadcast",  #242 (line in Coconut source)
    "SendBuffer",  #243 (line in Coconut source)
    "RecvBuffer",  #244 (line in Coconut source)
    "KeepAlive",  #245 (line in Coconut source)
    "KeepInit",  #246 (line in Coconut source)
    "OOBInline",  #247 (line in Coconut source)
    "Linger",  #248 (line in Coconut source)
    "ReusePort",  #249 (line in Coconut source)
    "RecvLowWater",  #250 (line in Coconut source)
    "SendLowWater",  #251 (line in Coconut source)
    "RecvTimeOut",  #252 (line in Coconut source)
    "SendTimeOut",  #253 (line in Coconut source)
    "UseLoopBack",  #254 (line in Coconut source)
    "MaxSegment",  #255 (line in Coconut source)
    "NoDelay",  #256 (line in Coconut source)
    "UserTimeout",  #257 (line in Coconut source)
    "Cork",  #258 (line in Coconut source)
    "TimeToLive",  #259 (line in Coconut source)
    "RecvIPv4TTL",  #260 (line in Coconut source)
    "RecvIPv4TOS",  #261 (line in Coconut source)
    "RecvIPv4PktInfo",  #262 (line in Coconut source)
    "DontFragment",  #263 (line in Coconut source)
    "IPv6Only",  #264 (line in Coconut source)
    "RecvIPv6HopLimit",  #265 (line in Coconut source)
    "RecvIPv6TClass",  #266 (line in Coconut source)
    "RecvIPv6PktInfo",  #267 (line in Coconut source)
    "MulticastIF",  #268 (line in Coconut source)
    "MulticastTTL",  #269 (line in Coconut source)
    "MulticastLoop",  #270 (line in Coconut source)
    "AddMembership",  #271 (line in Coconut source)
    "DropMembership",  #272 (line in Coconut source)
    "UnsupportedSocketOption",  #273 (line in Coconut source)
    "isSupportedSocketOption",  #274 (line in Coconut source)
    "whenSupported",  #275 (line in Coconut source)
    "StructLinger",  #276 (line in Coconut source)
    "SocketTimeout",  #277 (line in Coconut source)
    "MulticastGroup",  #278 (line in Coconut source)
    "SockOptValue",  #279 (line in Coconut source)
    "setSockOpt",  #280 (line in Coconut source)
    "setSockOptValue",  #281 (line in Coconut source)
    "getSockOpt",  #282 (line in Coconut source)
    "setSocketOption",  #283 (line in Coconut source)
    "getSocketOption",  #284 (line in Coconut source)
    "getSocketType"]  #285 (line in Coconut source)
