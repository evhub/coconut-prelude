#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd8dd4bc9

# Compiled with Coconut version 3.4.0-post_dev120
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
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import socket as _socket  #11 (line in Coconut source)
import sys as _sys  #12 (line in Coconut source)
if TYPE_CHECKING:  #13 (line in Coconut source)
    import typing as T  #13 (line in Coconut source)
else:  #13 (line in Coconut source)
    try:  #13 (line in Coconut source)
        T = _coconut.typing  #13 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #13 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #13 (line in Coconut source)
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


class SocketOption(_coconut.NamedTuple("SocketOption", [("level", 'int'), ("name", 'int')])):  #27 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #27 (line in Coconut source)
    def __hash__(self):  #27 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #27 (line in Coconut source)
    if not TYPE_CHECKING:  #27 (line in Coconut source)
        level: int  #27 (line in Coconut source)
        name: int  #27 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #27 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #27 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #27 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #27 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, name,) = _coconut.data_field_getters(2)  #27 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #27 (line in Coconut source)

    def __show__(self) -> str:  #33 (line in Coconut source)
        return ((f"SockOpt {self.level} {self.name}" if (__coconut_none_coalesce_0__ := _names.get((self.level, self.name))) is None else __coconut_none_coalesce_0__))  #34 (line in Coconut source)


    @_coconut_tco  #37 (line in Coconut source)
    def __repr__(self) -> str:  #37 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #37 (line in Coconut source)


    #: SockOpt :: CInt -> CInt -> SocketOption

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'name'))  #37 (line in Coconut source)

SockOpt = SocketOption  #41 (line in Coconut source)

# (some that Python's module doesn't have, or only has in later versions)
_OTHERS: T.Dict[str, int] = {  #44 (line in Coconut source)
    "SO_ACCEPTCONN": 30,  #45 (line in Coconut source)
    "SO_DOMAIN": 39,  #46 (line in Coconut source)
    "SO_PROTOCOL": 38,  #47 (line in Coconut source)
    "SO_REUSEPORT": 15,  #48 (line in Coconut source)
    "TCP_USER_TIMEOUT": 18,  #49 (line in Coconut source)
    "IP_PKTINFO": 8,  #50 (line in Coconut source)
    "IP_RECVTTL": 12, "IP_RECVTOS": 13, "IP_MTU_DISCOVER": 10  #51 (line in Coconut source)
    } if _sys.platform == "linux" else {  #52 (line in Coconut source)
    "IP_PKTINFO": 26, "IP_RECVTTL": 24, "IP_RECVTOS": 27, "IP_DONTFRAG": 28  #53 (line in Coconut source)
    } if _sys.platform == "darwin" else {}  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)


@_coconut_tco  #57 (line in Coconut source)
def _number(name: str) -> int:  #57 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(_socket, name, _OTHERS.get(name, -1))  #57 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #57 (line in Coconut source)


def _option(level: str, *names: str) -> SocketOption:  #60 (line in Coconut source)
    """The first of the options that there is."""  #61 (line in Coconut source)
    number = next(filter((_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ())), map(_number, names)), -1)  #62 (line in Coconut source)
    return SocketOption(_number(level) if number >= 0 else -1, number)  #63 (line in Coconut source)


#: AcceptConn :: SocketOption
#: -- 1 if it's listening; it can only be read
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #60 (line in Coconut source)


AcceptConn: SocketOption = _option("SOL_SOCKET", "SO_ACCEPTCONN")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
Debug: SocketOption = _option("SOL_SOCKET", "SO_DEBUG")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
#: ReuseAddr :: SocketOption
#: -- whether a server can use an address that was in use until just now
ReuseAddr: SocketOption = _option("SOL_SOCKET", "SO_REUSEADDR")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
SoDomain: SocketOption = _option("SOL_SOCKET", "SO_DOMAIN")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
Type: SocketOption = _option("SOL_SOCKET", "SO_TYPE")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
SoProtocol: SocketOption = _option("SOL_SOCKET", "SO_PROTOCOL")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
SoError: SocketOption = _option("SOL_SOCKET", "SO_ERROR")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
DontRoute: SocketOption = _option("SOL_SOCKET", "SO_DONTROUTE")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
Broadcast: SocketOption = _option("SOL_SOCKET", "SO_BROADCAST")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
SendBuffer: SocketOption = _option("SOL_SOCKET", "SO_SNDBUF")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
RecvBuffer: SocketOption = _option("SOL_SOCKET", "SO_RCVBUF")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
KeepAlive: SocketOption = _option("SOL_SOCKET", "SO_KEEPALIVE")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
KeepInit: SocketOption = _option("IPPROTO_TCP", "TCP_KEEPINIT", "TCP_CONNECTIONTIMEOUT")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
OOBInline: SocketOption = _option("SOL_SOCKET", "SO_OOBINLINE")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
#: Linger :: SocketOption
#: -- how many seconds closing it waits for what hasn't been sent; 0 is not at all
Linger: SocketOption = _option("SOL_SOCKET", "SO_LINGER")  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
ReusePort: SocketOption = _option("SOL_SOCKET", "SO_REUSEPORT")  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
RecvLowWater: SocketOption = _option("SOL_SOCKET", "SO_RCVLOWAT")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
SendLowWater: SocketOption = _option("SOL_SOCKET", "SO_SNDLOWAT")  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
#: RecvTimeOut :: SocketOption
#: -- in microseconds; it does nothing to these sockets, which never block
RecvTimeOut: SocketOption = _option("SOL_SOCKET", "SO_RCVTIMEO")  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
SendTimeOut: SocketOption = _option("SOL_SOCKET", "SO_SNDTIMEO")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
UseLoopBack: SocketOption = _option("SOL_SOCKET", "SO_USELOOPBACK")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
MaxSegment: SocketOption = _option("IPPROTO_TCP", "TCP_MAXSEG")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
#: NoDelay :: SocketOption
#: -- whether small pieces are sent at once, rather than waiting for more
NoDelay: SocketOption = _option("IPPROTO_TCP", "TCP_NODELAY")  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
UserTimeout: SocketOption = _option("IPPROTO_TCP", "TCP_USER_TIMEOUT")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
Cork: SocketOption = _option("IPPROTO_TCP", "TCP_CORK")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
TimeToLive: SocketOption = _option("IPPROTO_IP", "IP_TTL")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
RecvIPv4TTL: SocketOption = _option("IPPROTO_IP", "IP_RECVTTL")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
RecvIPv4TOS: SocketOption = _option("IPPROTO_IP", "IP_RECVTOS")  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
RecvIPv4PktInfo: SocketOption = _option("IPPROTO_IP", "IP_RECVPKTINFO", "IP_PKTINFO")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)
DontFragment: SocketOption = _option("IPPROTO_IP", "IP_DONTFRAG", "IP_MTU_DISCOVER")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
IPv6Only: SocketOption = _option("IPPROTO_IPV6", "IPV6_V6ONLY")  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
RecvIPv6HopLimit: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVHOPLIMIT")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
RecvIPv6TClass: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVTCLASS")  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)
RecvIPv6PktInfo: SocketOption = _option(  #109 (line in Coconut source)
    "IPPROTO_IPV6", "IPV6_RECVPKTINFO", "IPV6_PKTINFO")  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
MulticastIF: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_IF")  #112 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)
MulticastTTL: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_TTL")  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)
MulticastLoop: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_LOOP")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)
#: AddMembership :: SocketOption
#: -- joins a MulticastGroup
AddMembership: SocketOption = _option("IPPROTO_IP", "IP_ADD_MEMBERSHIP")  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)
DropMembership: SocketOption = _option("IPPROTO_IP", "IP_DROP_MEMBERSHIP")  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
UnsupportedSocketOption: SocketOption = SocketOption(-1, -1)  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)

_names: T.Dict[(_coconut.typing.Tuple[int, int]), str] = {  #121 (line in Coconut source)
    (option.level, option.name): name  #122 (line in Coconut source)
    for name, option in globals().items()  #123 (line in Coconut source)
    if (isinstance)(option, SocketOption) and option.name >= 0  #124 (line in Coconut source)
    } | {(-1, -1): "UnsupportedSocketOption"}  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


def isSupportedSocketOption(option: SocketOption) -> bool:  #128 (line in Coconut source)
    """
    isSupportedSocketOption :: SocketOption -> Bool
    """  #131 (line in Coconut source)
    return option != UnsupportedSocketOption  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSupportedSocketOption)  #128 (line in Coconut source)


@_coconut_tco  #135 (line in Coconut source)
def whenSupported(option: SocketOption, action: IO[T.Any]) -> IO[Unit]:  #135 (line in Coconut source)
    """
    whenSupported :: SocketOption -> IO a -> IO ()
    """  #138 (line in Coconut source)
    if isSupportedSocketOption(option):  #139 (line in Coconut source)
        return _coconut_tail_call_of(action.__fmap__)(lambda _: ())  #139 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #139 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSupported)  #135 (line in Coconut source)


class StructLinger(_coconut.NamedTuple("StructLinger", [("sl_onoff", 'int'), ("sl_linger", 'int')])):  #145 (line in Coconut source)
    """
    data StructLinger = StructLinger {sl_onoff :: CInt, sl_linger :: CInt}
    -- whether closing a socket waits, and for how many seconds
    """  #149 (line in Coconut source)


    __slots__ = ()  #145 (line in Coconut source)
    _coconut_is_data = True  #145 (line in Coconut source)
    __match_args__ = ('sl_onoff', 'sl_linger')  #145 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #145 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #145 (line in Coconut source)
    def __eq__(self, other):  #145 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #145 (line in Coconut source)
    def __hash__(self):  #145 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #145 (line in Coconut source)
    if not TYPE_CHECKING:  #145 (line in Coconut source)
        sl_onoff: int  #145 (line in Coconut source)
        sl_linger: int  #145 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #145 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #145 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #145 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #145 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #145 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sl_onoff, sl_linger,) = _coconut.data_field_getters(2)  #145 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #145 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sl_onoff', 'sl_linger'))  #145 (line in Coconut source)

class SocketTimeout(_coconut.NamedTuple("SocketTimeout", [("microseconds", 'int')])):  #152 (line in Coconut source)
    """
    newtype SocketTimeout = SocketTimeout Word32
    """  #155 (line in Coconut source)


    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('microseconds',)  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        microseconds: int  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (microseconds,) = _coconut.data_field_getters(1)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('microseconds',))  #152 (line in Coconut source)

class MulticastGroup(_coconut.NamedTuple("MulticastGroup", [("group", 'HostAddress'), ("interface", 'HostAddress')])):  #158 (line in Coconut source)
    """
    data MulticastGroup = MulticastGroup HostAddress HostAddress
    -- a group's address, and the address of the interface to join it on (or
    --  0 for the system's choice)
    """  #163 (line in Coconut source)


    #: data SockOptValue
    #: -- (which needs no constructor here)
    __slots__ = ()  #158 (line in Coconut source)
    _coconut_is_data = True  #158 (line in Coconut source)
    __match_args__ = ('group', 'interface')  #158 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #158 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #158 (line in Coconut source)
    def __eq__(self, other):  #158 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #158 (line in Coconut source)
    def __hash__(self):  #158 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        group: HostAddress  #158 (line in Coconut source)
        interface: HostAddress  #158 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #158 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #158 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #158 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #158 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #158 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (group, interface,) = _coconut.data_field_getters(2)  #158 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #158 (line in Coconut source)
    def __new__(cls, group: HostAddress, interface: HostAddress=0):  #158 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (group, interface))  #158 (line in Coconut source)
    if not TYPE_CHECKING:  #158 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #158 (line in Coconut source)
        _field_defaults = {"interface": __new__.__defaults__[0]}  #158 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('group', 'interface'))  #158 (line in Coconut source)

if TYPE_CHECKING:  #168 (line in Coconut source)
    SockOptValue = _coconut.TypeAliasType("SockOptValue", '_coconut.typing.Union[int, StructLinger, SocketTimeout, MulticastGroup, bytes]')  # type: _coconut.typing.TypeAlias  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    SockOptValue = _coconut_type_alias('SockOptValue', '_coconut.typing.Union[int, StructLinger, SocketTimeout, MulticastGroup, bytes]', _coconut.globals())  #168 (line in Coconut source)



if TYPE_CHECKING:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    def _packed(value: SockOptValue) -> _coconut.typing.Union[int, bytes]:  #171 (line in Coconut source)
        """What the system takes for a value."""  #171 (line in Coconut source)

        if _coconut.isinstance(value, StructLinger):  #174 (line in Coconut source)
            on = value.sl_onoff  #174 (line in Coconut source)
            seconds = value.sl_linger  #174 (line in Coconut source)
            return pack("ii", on, seconds)  #174 (line in Coconut source)
        if _coconut.isinstance(value, SocketTimeout):  #175 (line in Coconut source)
            us = value.microseconds  #175 (line in Coconut source)
            return pack("@ll", us // 1000000, us % 1000000)  #175 (line in Coconut source)
        if _coconut.isinstance(value, MulticastGroup):  #176 (line in Coconut source)
            group = value.group  #176 (line in Coconut source)
            interface = value.interface  #176 (line in Coconut source)
            return bytes(  #176 (line in Coconut source)
                (*hostAddressToTuple(group), *hostAddressToTuple(interface)))  #177 (line in Coconut source)
        return value  #179 (line in Coconut source)


else:  #171 (line in Coconut source)
    @_coconut_tco  #171 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'SockOptValue', "return": '_coconut.typing.Union[int, bytes]'})  #171 (line in Coconut source)
    def _packed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #171 (line in Coconut source)
        """What the system takes for a value."""  #171 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #171 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #171 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #171 (line in Coconut source)
        if not _coconut_match_check_0:  #174 (line in Coconut source)
            if _coconut_match_args_len == 1:  #174 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #174 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StructLinger):  #174 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is StructLinger and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, StructLinger, 'StructLinger', 2)  #174 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #174 (line in Coconut source)
                        _coconut_match_set_name_on = _coconut_match_temp_1[0]  #174 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_1[1]  #174 (line in Coconut source)
                        if not _coconut_match_kwargs:  #174 (line in Coconut source)
                            _coconut_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_match_check_0:  #174 (line in Coconut source)
                on = _coconut_match_set_name_on  #174 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #174 (line in Coconut source)

                return _coconut_tail_call_of(pack)("ii", on, seconds)  #174 (line in Coconut source)

        if not _coconut_match_check_0:  #175 (line in Coconut source)
            if _coconut_match_args_len == 1:  #175 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #175 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SocketTimeout):  #175 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is SocketTimeout and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, SocketTimeout, 'SocketTimeout', 1)  #175 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #175 (line in Coconut source)
                        _coconut_match_set_name_us = _coconut_match_temp_3[0]  #175 (line in Coconut source)
                        if not _coconut_match_kwargs:  #175 (line in Coconut source)
                            _coconut_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_match_check_0:  #175 (line in Coconut source)
                us = _coconut_match_set_name_us  #175 (line in Coconut source)

                return _coconut_tail_call_of(pack)("@ll", us // 1000000, us % 1000000)  #175 (line in Coconut source)

        if not _coconut_match_check_0:  #176 (line in Coconut source)
            if _coconut_match_args_len == 1:  #176 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #176 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, MulticastGroup):  #176 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is MulticastGroup and _coconut.len(_coconut_match_temp_4) == 2 else _coconut_match_data_fields(_coconut_match_temp_4, MulticastGroup, 'MulticastGroup', 2)  #176 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #176 (line in Coconut source)
                        _coconut_match_set_name_group = _coconut_match_temp_5[0]  #176 (line in Coconut source)
                        _coconut_match_set_name_interface = _coconut_match_temp_5[1]  #176 (line in Coconut source)
                        if not _coconut_match_kwargs:  #176 (line in Coconut source)
                            _coconut_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_match_check_0:  #176 (line in Coconut source)
                group = _coconut_match_set_name_group  #176 (line in Coconut source)
                interface = _coconut_match_set_name_interface  #176 (line in Coconut source)

                return bytes(  #176 (line in Coconut source)
                    (*hostAddressToTuple(group), *hostAddressToTuple(interface)))  #177 (line in Coconut source)

        if not _coconut_match_check_0:  #179 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #179 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #179 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_6  #179 (line in Coconut source)
                if not _coconut_match_kwargs:  #179 (line in Coconut source)
                    _coconut_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_match_check_0:  #179 (line in Coconut source)
                value = _coconut_match_set_name_value  #179 (line in Coconut source)

                return value  #179 (line in Coconut source)



        if _coconut_match_check_0 is False:  #171 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _packed', _coconut_match_args, _coconut_match_kwargs)  #171 (line in Coconut source)




@_coconut_tco  #182 (line in Coconut source)
def setSockOpt(s: Socket, option: SocketOption, value: SockOptValue) -> IO[Unit]:  #182 (line in Coconut source)
    """
    setSockOpt :: Storable a => Socket -> SocketOption -> a -> IO ()
    -- sets an option to an int, or one of the types of values above
    """  #186 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.setsockopt(option.level, option.name, _packed(value)) or ())  #187 (line in Coconut source)


#: setSockOptValue :: Socket -> SocketOption -> SockOptValue -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSockOpt)  #182 (line in Coconut source)


setSockOptValue = setSockOpt  #191 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #194 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def getSockOpt(tp: TypeForm[_coconut_typevar_A_0], s: Socket, option: SocketOption) -> IO[_coconut_typevar_A_0]:  #194 (line in Coconut source)
    """
    getSockOpt :: Storable a => Socket -> SocketOption -> IO a
    -- an option's value, as that type: getSockOpt(StructLinger, s, Linger)
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _unpacked(tp, s, option))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSockOpt)  #194 (line in Coconut source)


if TYPE_CHECKING:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    def _unpacked(tp: T.Any, s: Socket, option: SocketOption) -> T.Any:  #202 (line in Coconut source)

        _coconut_case_tp_0 = tp  #204 (line in Coconut source)
        if _coconut_case_tp_0 is StructLinger:  #204 (line in Coconut source)
            return StructLinger(  #205 (line in Coconut source)
                *unpack("ii", s.sock.getsockopt(option.level, option.name, calcsize("ii"))))  #206 (line in Coconut source)
        _coconut_case_tp_1 = tp  #208 (line in Coconut source)
        if _coconut_case_tp_1 is SocketTimeout:  #208 (line in Coconut source)
            seconds, us = unpack(  #209 (line in Coconut source)
                "@ll", s.sock.getsockopt(option.level, option.name, calcsize("@ll")))  #210 (line in Coconut source)
            return SocketTimeout(seconds * 1000000 + us)  #212 (line in Coconut source)
        _coconut_case_tp_2 = tp  #213 (line in Coconut source)
        if _coconut_case_tp_2 is bytes:  #213 (line in Coconut source)
            return s.sock.getsockopt(  #213 (line in Coconut source)
                option.level, option.name, 1024)  #214 (line in Coconut source)
        return s.sock.getsockopt(option.level, option.name)  #216 (line in Coconut source)


else:  #202 (line in Coconut source)
    @_coconut_tco  #202 (line in Coconut source)
    @_coconut_match_params('0 tp, s, option', {"tp": 'T.Any', "s": 'Socket', "option": 'SocketOption', "return": 'T.Any'})  #202 (line in Coconut source)
    def _unpacked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #202 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #202 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #202 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #202 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #202 (line in Coconut source)
        if not _coconut_match_check_1:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #204 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #204 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #204 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_7  #204 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_8  #204 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_9  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #204 (line in Coconut source)
                s = _coconut_match_set_name_s  #204 (line in Coconut source)
                option = _coconut_match_set_name_option  #204 (line in Coconut source)
                if tp is StructLinger:  #204 (line in Coconut source)

                    return StructLinger(  #205 (line in Coconut source)
                        *unpack("ii", s.sock.getsockopt(option.level, option.name, calcsize("ii"))))  #206 (line in Coconut source)
                else:  #204 (line in Coconut source)
                    _coconut_match_check_1 = False  #204 (line in Coconut source)

        if not _coconut_match_check_1:  #208 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #208 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #208 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #208 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #208 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #208 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_10  #208 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_11  #208 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_12  #208 (line in Coconut source)
                if not _coconut_match_kwargs:  #208 (line in Coconut source)
                    _coconut_match_check_1 = True  #208 (line in Coconut source)
            if _coconut_match_check_1:  #208 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #208 (line in Coconut source)
                s = _coconut_match_set_name_s  #208 (line in Coconut source)
                option = _coconut_match_set_name_option  #208 (line in Coconut source)
                if tp is SocketTimeout:  #208 (line in Coconut source)

                    seconds, us = unpack(  #209 (line in Coconut source)
                        "@ll", s.sock.getsockopt(option.level, option.name, calcsize("@ll")))  #210 (line in Coconut source)
                    return SocketTimeout(seconds * 1000000 + us)  #212 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut_match_check_1 = False  #208 (line in Coconut source)

        if not _coconut_match_check_1:  #213 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #213 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #213 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #213 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #213 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #213 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_13  #213 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_14  #213 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_15  #213 (line in Coconut source)
                if not _coconut_match_kwargs:  #213 (line in Coconut source)
                    _coconut_match_check_1 = True  #213 (line in Coconut source)
            if _coconut_match_check_1:  #213 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #213 (line in Coconut source)
                s = _coconut_match_set_name_s  #213 (line in Coconut source)
                option = _coconut_match_set_name_option  #213 (line in Coconut source)
                if tp is bytes:  #213 (line in Coconut source)

                    return _coconut_tail_call_of(s.sock.getsockopt)(  #213 (line in Coconut source)
                        option.level, option.name, 1024)  #214 (line in Coconut source)
                else:  #213 (line in Coconut source)
                    _coconut_match_check_1 = False  #213 (line in Coconut source)

        if not _coconut_match_check_1:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #216 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #216 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_16  #216 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_17  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                s = _coconut_match_set_name_s  #216 (line in Coconut source)
                option = _coconut_match_set_name_option  #216 (line in Coconut source)

                return _coconut_tail_call_of(s.sock.getsockopt)(option.level, option.name)  #216 (line in Coconut source)



        if _coconut_match_check_1 is False:  #202 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unpacked', _coconut_match_args, _coconut_match_kwargs)  #202 (line in Coconut source)




@_coconut_tco  #219 (line in Coconut source)
def setSocketOption(s: Socket, option: SocketOption, value: int) -> IO[Unit]:  #219 (line in Coconut source)
    """
    setSocketOption :: Socket -> SocketOption -> Int -> IO ()
    -- (Linger's value is in seconds, and the timeouts' in microseconds)
    """  #223 (line in Coconut source)
    return _coconut_tail_call_of(setSockOpt)(s, option, _as_value(option, value))  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSocketOption)  #219 (line in Coconut source)


if TYPE_CHECKING:  #227 (line in Coconut source)
    def _as_value(option: SocketOption, value: int) -> SockOptValue:  #227 (line in Coconut source)

        if option == Linger:  #229 (line in Coconut source)
            return StructLinger(int(value != 0), value)  #229 (line in Coconut source)
        if option in (RecvTimeOut, SendTimeOut):  #230 (line in Coconut source)
            return SocketTimeout(value)  #230 (line in Coconut source)
        return value  #231 (line in Coconut source)


else:  #227 (line in Coconut source)
    @_coconut_match_params('0 option, value', {"option": 'SocketOption', "value": 'int', "return": 'SockOptValue'})  #227 (line in Coconut source)
    def _as_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #227 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #227 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #227 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #227 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #227 (line in Coconut source)
        if not _coconut_match_check_2:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #229 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #229 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #229 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_18  #229 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_19  #229 (line in Coconut source)
                if not _coconut_match_kwargs:  #229 (line in Coconut source)
                    _coconut_match_check_2 = True  #229 (line in Coconut source)
            if _coconut_match_check_2:  #229 (line in Coconut source)
                option = _coconut_match_set_name_option  #229 (line in Coconut source)
                value = _coconut_match_set_name_value  #229 (line in Coconut source)
                if option == Linger:  #229 (line in Coconut source)

                    return StructLinger(int(value != 0), value)  #229 (line in Coconut source)
                else:  #229 (line in Coconut source)
                    _coconut_match_check_2 = False  #229 (line in Coconut source)

        if not _coconut_match_check_2:  #230 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #230 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #230 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #230 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #230 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_20  #230 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_21  #230 (line in Coconut source)
                if not _coconut_match_kwargs:  #230 (line in Coconut source)
                    _coconut_match_check_2 = True  #230 (line in Coconut source)
            if _coconut_match_check_2:  #230 (line in Coconut source)
                option = _coconut_match_set_name_option  #230 (line in Coconut source)
                value = _coconut_match_set_name_value  #230 (line in Coconut source)
                if option in (RecvTimeOut, SendTimeOut):  #230 (line in Coconut source)

                    return SocketTimeout(value)  #230 (line in Coconut source)
                else:  #230 (line in Coconut source)
                    _coconut_match_check_2 = False  #230 (line in Coconut source)

        if not _coconut_match_check_2:  #231 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #231 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #231 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #231 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_22  #231 (line in Coconut source)
                if not _coconut_match_kwargs:  #231 (line in Coconut source)
                    _coconut_match_check_2 = True  #231 (line in Coconut source)
            if _coconut_match_check_2:  #231 (line in Coconut source)
                value = _coconut_match_set_name_value  #231 (line in Coconut source)

                return value  #231 (line in Coconut source)



        if _coconut_match_check_2 is False:  #227 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_value', _coconut_match_args, _coconut_match_kwargs)  #227 (line in Coconut source)




if TYPE_CHECKING:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    def getSocketOption(s: Socket, option: SocketOption) -> IO[int]:  #234 (line in Coconut source)
        """
    getSocketOption :: Socket -> SocketOption -> IO Int
    """  #234 (line in Coconut source)

        if option == Linger:  #239 (line in Coconut source)
            return getSockOpt(StructLinger, s, option).__fmap__(  #240 (line in Coconut source)
                lambda linger: linger.sl_linger if linger.sl_onoff else 0)  #241 (line in Coconut source)
        if option in (RecvTimeOut, SendTimeOut):  #243 (line in Coconut source)
            return getSockOpt(SocketTimeout, s, option).__fmap__(((lambda _coconut_obj: _coconut_obj.microseconds) if TYPE_CHECKING else _coconut.operator.attrgetter("microseconds")))  #244 (line in Coconut source)
        return getSockOpt(int, s, option)  #245 (line in Coconut source)


else:  #234 (line in Coconut source)
    @_coconut_tco  #234 (line in Coconut source)
    @_coconut_match_params('0 s, option', {"s": 'Socket', "option": 'SocketOption', "return": 'IO[int]'})  #234 (line in Coconut source)
    def getSocketOption(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #234 (line in Coconut source)
        """
    getSocketOption :: Socket -> SocketOption -> IO Int
    """  #234 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #234 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #234 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #234 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #234 (line in Coconut source)
        if not _coconut_match_check_3:  #239 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #239 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #239 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #239 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_23  #239 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_24  #239 (line in Coconut source)
                if not _coconut_match_kwargs:  #239 (line in Coconut source)
                    _coconut_match_check_3 = True  #239 (line in Coconut source)
            if _coconut_match_check_3:  #239 (line in Coconut source)
                s = _coconut_match_set_name_s  #239 (line in Coconut source)
                option = _coconut_match_set_name_option  #239 (line in Coconut source)
                if option == Linger:  #239 (line in Coconut source)

                    return _coconut_tail_call_of(getSockOpt(StructLinger, s, option).__fmap__)(  #240 (line in Coconut source)
                        lambda linger: linger.sl_linger if linger.sl_onoff else 0)  #241 (line in Coconut source)
                else:  #239 (line in Coconut source)
                    _coconut_match_check_3 = False  #239 (line in Coconut source)

        if not _coconut_match_check_3:  #243 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #243 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #243 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #243 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #243 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_25  #243 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_26  #243 (line in Coconut source)
                if not _coconut_match_kwargs:  #243 (line in Coconut source)
                    _coconut_match_check_3 = True  #243 (line in Coconut source)
            if _coconut_match_check_3:  #243 (line in Coconut source)
                s = _coconut_match_set_name_s  #243 (line in Coconut source)
                option = _coconut_match_set_name_option  #243 (line in Coconut source)
                if option in (RecvTimeOut, SendTimeOut):  #243 (line in Coconut source)

                    return _coconut_tail_call_of(getSockOpt(SocketTimeout, s, option).__fmap__)(((lambda _coconut_obj: _coconut_obj.microseconds) if TYPE_CHECKING else _coconut.operator.attrgetter("microseconds")))  #244 (line in Coconut source)
                else:  #243 (line in Coconut source)
                    _coconut_match_check_3 = False  #243 (line in Coconut source)

        if not _coconut_match_check_3:  #245 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #245 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #245 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #245 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #245 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_27  #245 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_28  #245 (line in Coconut source)
                if not _coconut_match_kwargs:  #245 (line in Coconut source)
                    _coconut_match_check_3 = True  #245 (line in Coconut source)
            if _coconut_match_check_3:  #245 (line in Coconut source)
                s = _coconut_match_set_name_s  #245 (line in Coconut source)
                option = _coconut_match_set_name_option  #245 (line in Coconut source)

                return _coconut_tail_call_of(getSockOpt)(int, s, option)  #245 (line in Coconut source)



        if _coconut_match_check_3 is False:  #234 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getSocketOption', _coconut_match_args, _coconut_match_kwargs)  #234 (line in Coconut source)




@_coconut_tco  #248 (line in Coconut source)
def getSocketType(s: Socket) -> IO[SocketType]:  #248 (line in Coconut source)
    """
    getSocketType :: Socket -> IO SocketType
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(getSockOpt(int, s, Type).__fmap__)(SocketType)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSocketType)  #248 (line in Coconut source)


__all__ = [  #255 (line in Coconut source)
    "SocketOption",  #256 (line in Coconut source)
    "SockOpt",  #257 (line in Coconut source)
    "AcceptConn",  #258 (line in Coconut source)
    "Debug",  #259 (line in Coconut source)
    "ReuseAddr",  #260 (line in Coconut source)
    "SoDomain",  #261 (line in Coconut source)
    "Type",  #262 (line in Coconut source)
    "SoProtocol",  #263 (line in Coconut source)
    "SoError",  #264 (line in Coconut source)
    "DontRoute",  #265 (line in Coconut source)
    "Broadcast",  #266 (line in Coconut source)
    "SendBuffer",  #267 (line in Coconut source)
    "RecvBuffer",  #268 (line in Coconut source)
    "KeepAlive",  #269 (line in Coconut source)
    "KeepInit",  #270 (line in Coconut source)
    "OOBInline",  #271 (line in Coconut source)
    "Linger",  #272 (line in Coconut source)
    "ReusePort",  #273 (line in Coconut source)
    "RecvLowWater",  #274 (line in Coconut source)
    "SendLowWater",  #275 (line in Coconut source)
    "RecvTimeOut",  #276 (line in Coconut source)
    "SendTimeOut",  #277 (line in Coconut source)
    "UseLoopBack",  #278 (line in Coconut source)
    "MaxSegment",  #279 (line in Coconut source)
    "NoDelay",  #280 (line in Coconut source)
    "UserTimeout",  #281 (line in Coconut source)
    "Cork",  #282 (line in Coconut source)
    "TimeToLive",  #283 (line in Coconut source)
    "RecvIPv4TTL",  #284 (line in Coconut source)
    "RecvIPv4TOS",  #285 (line in Coconut source)
    "RecvIPv4PktInfo",  #286 (line in Coconut source)
    "DontFragment",  #287 (line in Coconut source)
    "IPv6Only",  #288 (line in Coconut source)
    "RecvIPv6HopLimit",  #289 (line in Coconut source)
    "RecvIPv6TClass",  #290 (line in Coconut source)
    "RecvIPv6PktInfo",  #291 (line in Coconut source)
    "MulticastIF",  #292 (line in Coconut source)
    "MulticastTTL",  #293 (line in Coconut source)
    "MulticastLoop",  #294 (line in Coconut source)
    "AddMembership",  #295 (line in Coconut source)
    "DropMembership",  #296 (line in Coconut source)
    "UnsupportedSocketOption",  #297 (line in Coconut source)
    "isSupportedSocketOption",  #298 (line in Coconut source)
    "whenSupported",  #299 (line in Coconut source)
    "StructLinger",  #300 (line in Coconut source)
    "SocketTimeout",  #301 (line in Coconut source)
    "MulticastGroup",  #302 (line in Coconut source)
    "SockOptValue",  #303 (line in Coconut source)
    "setSockOpt",  #304 (line in Coconut source)
    "setSockOptValue",  #305 (line in Coconut source)
    "getSockOpt",  #306 (line in Coconut source)
    "setSocketOption",  #307 (line in Coconut source)
    "getSocketOption",  #308 (line in Coconut source)
    "getSocketType"]  #309 (line in Coconut source)
