#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0f4994d

# Compiled with Coconut version 3.4.0-post_dev140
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
    _coconut_header_info = ('3.4.0-post_dev140', '39', True)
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import os as _os  #11 (line in Coconut source)
import socket as _socket  #12 (line in Coconut source)
import sys as _sys  #13 (line in Coconut source)
if TYPE_CHECKING:  #14 (line in Coconut source)
    import typing as T  #14 (line in Coconut source)
else:  #14 (line in Coconut source)
    try:  #14 (line in Coconut source)
        T = _coconut.typing  #14 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #14 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #14 (line in Coconut source)
from struct import calcsize  #15 (line in Coconut source)
from struct import pack  #15 (line in Coconut source)
from struct import unpack  #15 (line in Coconut source)

from prelude.base.io import IO  #17 (line in Coconut source)
from prelude.base.types import Unit  #18 (line in Coconut source)
from prelude.Network.Socket.Types import HostAddress  #19 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #19 (line in Coconut source)
from prelude.Network.Socket.Types import SocketType  #19 (line in Coconut source)
from prelude.Network.Socket.Types import hostAddressToTuple  #19 (line in Coconut source)
from prelude.typevars import TypeForm  #25 (line in Coconut source)


class SocketOption(_coconut.NamedTuple("SocketOption", [("level", 'int'), ("name", 'int')])):  #28 (line in Coconut source)
    """
    data SocketOption = SockOpt CInt CInt
    -- the level that has the option, and its number there
    """  #32 (line in Coconut source)

    __slots__ = ()  #28 (line in Coconut source)
    _coconut_is_data = True  #28 (line in Coconut source)
    __match_args__ = ('level', 'name')  #28 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #28 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #28 (line in Coconut source)
    def __eq__(self, other):  #28 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #28 (line in Coconut source)
    def __hash__(self):  #28 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #28 (line in Coconut source)
    if not TYPE_CHECKING:  #28 (line in Coconut source)
        level: int  #28 (line in Coconut source)
        name: int  #28 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #28 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #28 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #28 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #28 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, name,) = _coconut.data_field_getters(2)  #28 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #28 (line in Coconut source)

    def __show__(self) -> str:  #34 (line in Coconut source)
        return ((f"SockOpt {self.level} {self.name}" if (__coconut_none_coalesce_0__ := _names.get((self.level, self.name))) is None else __coconut_none_coalesce_0__))  #35 (line in Coconut source)


    @_coconut_tco  #38 (line in Coconut source)
    def __repr__(self) -> str:  #38 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #38 (line in Coconut source)


    #: SockOpt :: CInt -> CInt -> SocketOption

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'name'))  #38 (line in Coconut source)

SockOpt = SocketOption  #42 (line in Coconut source)

# (some that Python's module doesn't have, or only has in later versions)
_OTHERS: T.Dict[str, int] = {  #45 (line in Coconut source)
    "SO_ACCEPTCONN": 30,  #46 (line in Coconut source)
    "SO_DOMAIN": 39,  #47 (line in Coconut source)
    "SO_PROTOCOL": 38,  #48 (line in Coconut source)
    "SO_REUSEPORT": 15,  #49 (line in Coconut source)
    "TCP_USER_TIMEOUT": 18,  #50 (line in Coconut source)
    "IP_PKTINFO": 8,  #51 (line in Coconut source)
    "IP_RECVTTL": 12, "IP_RECVTOS": 13, "IP_MTU_DISCOVER": 10  #52 (line in Coconut source)
    } if _sys.platform == "linux" else {  #53 (line in Coconut source)
    "IP_PKTINFO": 26, "IP_RECVTTL": 24, "IP_RECVTOS": 27, "IP_DONTFRAG": 28  #54 (line in Coconut source)
    } if _sys.platform == "darwin" else {}  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def _number(name: str) -> int:  #58 (line in Coconut source)
    return _coconut_tail_call_of(getattr)(_socket, name, _OTHERS.get(name, -1))  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_number)  #58 (line in Coconut source)


def _option(level: str, *names: str) -> SocketOption:  #61 (line in Coconut source)
    """The first of the options that there is."""  #62 (line in Coconut source)
    number = next(filter((_coconut_complex_partial(_coconut.operator.ge, {1: 0}, 2, ())), map(_number, names)), -1)  #63 (line in Coconut source)
    return SocketOption(_number(level) if number >= 0 else -1, number)  #64 (line in Coconut source)


#: AcceptConn :: SocketOption
#: -- 1 if it's listening; it can only be read
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_option)  #61 (line in Coconut source)


AcceptConn: SocketOption = _option("SOL_SOCKET", "SO_ACCEPTCONN")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
Debug: SocketOption = _option("SOL_SOCKET", "SO_DEBUG")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
#: ReuseAddr :: SocketOption
#: -- whether a server can use an address that was in use until just now
ReuseAddr: SocketOption = _option("SOL_SOCKET", "SO_REUSEADDR")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
SoDomain: SocketOption = _option("SOL_SOCKET", "SO_DOMAIN")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
Type: SocketOption = _option("SOL_SOCKET", "SO_TYPE")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
SoProtocol: SocketOption = _option("SOL_SOCKET", "SO_PROTOCOL")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
SoError: SocketOption = _option("SOL_SOCKET", "SO_ERROR")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
DontRoute: SocketOption = _option("SOL_SOCKET", "SO_DONTROUTE")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
Broadcast: SocketOption = _option("SOL_SOCKET", "SO_BROADCAST")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
SendBuffer: SocketOption = _option("SOL_SOCKET", "SO_SNDBUF")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
RecvBuffer: SocketOption = _option("SOL_SOCKET", "SO_RCVBUF")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
KeepAlive: SocketOption = _option("SOL_SOCKET", "SO_KEEPALIVE")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
KeepInit: SocketOption = _option("IPPROTO_TCP", "TCP_KEEPINIT", "TCP_CONNECTIONTIMEOUT")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
OOBInline: SocketOption = _option("SOL_SOCKET", "SO_OOBINLINE")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
#: Linger :: SocketOption
#: -- how many seconds closing it waits for what hasn't been sent; 0 is not at all
Linger: SocketOption = _option("SOL_SOCKET", "SO_LINGER")  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
ReusePort: SocketOption = _option("SOL_SOCKET", "SO_REUSEPORT")  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
RecvLowWater: SocketOption = _option("SOL_SOCKET", "SO_RCVLOWAT")  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
SendLowWater: SocketOption = _option("SOL_SOCKET", "SO_SNDLOWAT")  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
#: RecvTimeOut :: SocketOption
#: -- in microseconds; it does nothing to these sockets, which never block
RecvTimeOut: SocketOption = _option("SOL_SOCKET", "SO_RCVTIMEO")  #93 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
SendTimeOut: SocketOption = _option("SOL_SOCKET", "SO_SNDTIMEO")  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #94 (line in Coconut source)
UseLoopBack: SocketOption = _option("SOL_SOCKET", "SO_USELOOPBACK")  #95 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #95 (line in Coconut source)
MaxSegment: SocketOption = _option("IPPROTO_TCP", "TCP_MAXSEG")  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
#: NoDelay :: SocketOption
#: -- whether small pieces are sent at once, rather than waiting for more
NoDelay: SocketOption = _option("IPPROTO_TCP", "TCP_NODELAY")  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
UserTimeout: SocketOption = _option("IPPROTO_TCP", "TCP_USER_TIMEOUT")  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
Cork: SocketOption = _option("IPPROTO_TCP", "TCP_CORK")  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
TimeToLive: SocketOption = _option("IPPROTO_IP", "IP_TTL")  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
RecvIPv4TTL: SocketOption = _option("IPPROTO_IP", "IP_RECVTTL")  #103 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
RecvIPv4TOS: SocketOption = _option("IPPROTO_IP", "IP_RECVTOS")  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)
RecvIPv4PktInfo: SocketOption = _option("IPPROTO_IP", "IP_RECVPKTINFO", "IP_PKTINFO")  #105 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #105 (line in Coconut source)
DontFragment: SocketOption = _option("IPPROTO_IP", "IP_DONTFRAG", "IP_MTU_DISCOVER")  #106 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
IPv6Only: SocketOption = _option("IPPROTO_IPV6", "IPV6_V6ONLY")  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #107 (line in Coconut source)
RecvIPv6HopLimit: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVHOPLIMIT")  #108 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #108 (line in Coconut source)
RecvIPv6TClass: SocketOption = _option("IPPROTO_IPV6", "IPV6_RECVTCLASS")  #109 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
RecvIPv6PktInfo: SocketOption = _option(  #110 (line in Coconut source)
    "IPPROTO_IPV6", "IPV6_RECVPKTINFO", "IPV6_PKTINFO")  #111 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #110 (line in Coconut source)
MulticastIF: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_IF")  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #113 (line in Coconut source)
MulticastTTL: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_TTL")  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)
MulticastLoop: SocketOption = _option("IPPROTO_IP", "IP_MULTICAST_LOOP")  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
#: AddMembership :: SocketOption
#: -- joins a MulticastGroup
AddMembership: SocketOption = _option("IPPROTO_IP", "IP_ADD_MEMBERSHIP")  #118 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
DropMembership: SocketOption = _option("IPPROTO_IP", "IP_DROP_MEMBERSHIP")  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)
UnsupportedSocketOption: SocketOption = SocketOption(-1, -1)  #120 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #120 (line in Coconut source)

_names: T.Dict[(_coconut.typing.Tuple[int, int]), str] = {  #122 (line in Coconut source)
    (option.level, option.name): name  #123 (line in Coconut source)
    for name, option in globals().items()  #124 (line in Coconut source)
    if (_coconut.isinstance)(option, SocketOption) and option.name >= 0  #125 (line in Coconut source)
    } | {(-1, -1): "UnsupportedSocketOption"}  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)


def isSupportedSocketOption(option: SocketOption) -> bool:  #129 (line in Coconut source)
    """
    isSupportedSocketOption :: SocketOption -> Bool
    """  #132 (line in Coconut source)
    return option != UnsupportedSocketOption  #133 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isSupportedSocketOption)  #129 (line in Coconut source)


@_coconut_tco  #136 (line in Coconut source)
def whenSupported(option: SocketOption, action: IO[T.Any]) -> IO[Unit]:  #136 (line in Coconut source)
    """
    whenSupported :: SocketOption -> IO a -> IO ()
    """  #139 (line in Coconut source)
    if isSupportedSocketOption(option):  #140 (line in Coconut source)
        return _coconut_tail_call_of(action.__fmap__)(lambda _: ())  #140 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #140 (line in Coconut source)


# Values:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(whenSupported)  #136 (line in Coconut source)


class StructLinger(_coconut.NamedTuple("StructLinger", [("sl_onoff", 'int'), ("sl_linger", 'int')])):  #146 (line in Coconut source)
    """
    data StructLinger = StructLinger {sl_onoff :: CInt, sl_linger :: CInt}
    -- whether closing a socket waits, and for how many seconds
    """  #150 (line in Coconut source)


    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('sl_onoff', 'sl_linger')  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        sl_onoff: int  #146 (line in Coconut source)
        sl_linger: int  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (sl_onoff, sl_linger,) = _coconut.data_field_getters(2)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('sl_onoff', 'sl_linger'))  #146 (line in Coconut source)

class SocketTimeout(_coconut.NamedTuple("SocketTimeout", [("microseconds", 'int')])):  #153 (line in Coconut source)
    """
    newtype SocketTimeout = SocketTimeout Word32
    """  #156 (line in Coconut source)


    __slots__ = ()  #153 (line in Coconut source)
    _coconut_is_data = True  #153 (line in Coconut source)
    __match_args__ = ('microseconds',)  #153 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #153 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #153 (line in Coconut source)
    def __eq__(self, other):  #153 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #153 (line in Coconut source)
    def __hash__(self):  #153 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #153 (line in Coconut source)
    if not TYPE_CHECKING:  #153 (line in Coconut source)
        microseconds: int  #153 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #153 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #153 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #153 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #153 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #153 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (microseconds,) = _coconut.data_field_getters(1)  #153 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #153 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('microseconds',))  #153 (line in Coconut source)

class MulticastGroup(_coconut.NamedTuple("MulticastGroup", [("group", 'HostAddress'), ("interface", 'HostAddress')])):  #159 (line in Coconut source)
    """
    data MulticastGroup = MulticastGroup HostAddress HostAddress
    -- a group's address, and the address of the interface to join it on (or
    --  0 for the system's choice)
    """  #164 (line in Coconut source)


    #: data SockOptValue
    #: -- (which needs no constructor here)
    __slots__ = ()  #159 (line in Coconut source)
    _coconut_is_data = True  #159 (line in Coconut source)
    __match_args__ = ('group', 'interface')  #159 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #159 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #159 (line in Coconut source)
    def __eq__(self, other):  #159 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #159 (line in Coconut source)
    def __hash__(self):  #159 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        group: HostAddress  #159 (line in Coconut source)
        interface: HostAddress  #159 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #159 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #159 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #159 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #159 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #159 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (group, interface,) = _coconut.data_field_getters(2)  #159 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #159 (line in Coconut source)
    def __new__(cls, group: HostAddress, interface: HostAddress=0):  #159 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (group, interface))  #159 (line in Coconut source)
    if not TYPE_CHECKING:  #159 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #159 (line in Coconut source)
        _field_defaults = {"interface": __new__.__defaults__[0]}  #159 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('group', 'interface'))  #159 (line in Coconut source)

if TYPE_CHECKING:  #169 (line in Coconut source)
    SockOptValue = _coconut.TypeAliasType("SockOptValue", '_coconut.typing.Union[int, StructLinger, SocketTimeout, MulticastGroup, bytes]')  # type: _coconut.typing.TypeAlias  #169 (line in Coconut source)
else:  #169 (line in Coconut source)
    SockOptValue = _coconut_type_alias('SockOptValue', '_coconut.typing.Union[int, StructLinger, SocketTimeout, MulticastGroup, bytes]', _coconut.globals())  #169 (line in Coconut source)



_LINGER = "HH" if _os.name == "nt" else "ii"  #172 (line in Coconut source)


if TYPE_CHECKING:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    def _packed(value: SockOptValue) -> _coconut.typing.Union[int, bytes]:  #175 (line in Coconut source)
        """What the system takes for a value."""  #175 (line in Coconut source)

        if _coconut.isinstance(value, StructLinger):  #178 (line in Coconut source)
            on = value.sl_onoff  #178 (line in Coconut source)
            seconds = value.sl_linger  #178 (line in Coconut source)
            return pack(_LINGER, on, seconds)  #178 (line in Coconut source)
        # (Windows takes milliseconds)
        if _coconut.isinstance(value, SocketTimeout):  #180 (line in Coconut source)
            _coconut_case_us_0 = value.microseconds  #180 (line in Coconut source)
            if _os.name == "nt":  #180 (line in Coconut source)
                return -(-_coconut_case_us_0 // 1000)  #180 (line in Coconut source)
        if _coconut.isinstance(value, SocketTimeout):  #181 (line in Coconut source)
            _coconut_case_us_1 = value.microseconds  #181 (line in Coconut source)
            return pack("@ll", _coconut_case_us_1 // 1000000, _coconut_case_us_1 % 1000000)  #181 (line in Coconut source)
        if _coconut.isinstance(value, MulticastGroup):  #182 (line in Coconut source)
            group = value.group  #182 (line in Coconut source)
            interface = value.interface  #182 (line in Coconut source)
            return bytes(  #182 (line in Coconut source)
                (*hostAddressToTuple(group), *hostAddressToTuple(interface)))  #183 (line in Coconut source)
        return value  #185 (line in Coconut source)


else:  #175 (line in Coconut source)
    @_coconut_tco  #175 (line in Coconut source)
    @_coconut_match_params('0 value', {"value": 'SockOptValue', "return": '_coconut.typing.Union[int, bytes]'})  #175 (line in Coconut source)
    def _packed(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #175 (line in Coconut source)
        """What the system takes for a value."""  #175 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #175 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #175 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #175 (line in Coconut source)
        if not _coconut_match_check_0:  #178 (line in Coconut source)
            if _coconut_match_args_len == 1:  #178 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #178 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, StructLinger):  #178 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is StructLinger and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, StructLinger, 'StructLinger', 2)  #178 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #178 (line in Coconut source)
                        _coconut_match_set_name_on = _coconut_match_temp_1[0]  #178 (line in Coconut source)
                        _coconut_match_set_name_seconds = _coconut_match_temp_1[1]  #178 (line in Coconut source)
                        if not _coconut_match_kwargs:  #178 (line in Coconut source)
                            _coconut_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_match_check_0:  #178 (line in Coconut source)
                on = _coconut_match_set_name_on  #178 (line in Coconut source)
                seconds = _coconut_match_set_name_seconds  #178 (line in Coconut source)

                return _coconut_tail_call_of(pack)(_LINGER, on, seconds)  #178 (line in Coconut source)


        if not _coconut_match_check_0:  #180 (line in Coconut source)
            if _coconut_match_args_len == 1:  #180 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #180 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, SocketTimeout):  #180 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_temp_2 if _coconut_type(_coconut_match_temp_2) is SocketTimeout and _coconut.len(_coconut_match_temp_2) == 1 else _coconut_match_data_fields(_coconut_match_temp_2, SocketTimeout, 'SocketTimeout', 1)  #180 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #180 (line in Coconut source)
                        _coconut_match_set_name_us = _coconut_match_temp_3[0]  #180 (line in Coconut source)
                        if not _coconut_match_kwargs:  #180 (line in Coconut source)
                            _coconut_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_match_check_0:  #180 (line in Coconut source)
                us = _coconut_match_set_name_us  #180 (line in Coconut source)
                if _os.name == "nt":  #180 (line in Coconut source)

                    return -(-us // 1000)  #180 (line in Coconut source)
                else:  #180 (line in Coconut source)
                    _coconut_match_check_0 = False  #180 (line in Coconut source)

        if not _coconut_match_check_0:  #181 (line in Coconut source)
            if _coconut_match_args_len == 1:  #181 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #181 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, SocketTimeout):  #181 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4 if _coconut_type(_coconut_match_temp_4) is SocketTimeout and _coconut.len(_coconut_match_temp_4) == 1 else _coconut_match_data_fields(_coconut_match_temp_4, SocketTimeout, 'SocketTimeout', 1)  #181 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #181 (line in Coconut source)
                        _coconut_match_set_name_us = _coconut_match_temp_5[0]  #181 (line in Coconut source)
                        if not _coconut_match_kwargs:  #181 (line in Coconut source)
                            _coconut_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_match_check_0:  #181 (line in Coconut source)
                us = _coconut_match_set_name_us  #181 (line in Coconut source)

                return _coconut_tail_call_of(pack)("@ll", us // 1000000, us % 1000000)  #181 (line in Coconut source)

        if not _coconut_match_check_0:  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #182 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, MulticastGroup):  #182 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is MulticastGroup and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, MulticastGroup, 'MulticastGroup', 2)  #182 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #182 (line in Coconut source)
                        _coconut_match_set_name_group = _coconut_match_temp_7[0]  #182 (line in Coconut source)
                        _coconut_match_set_name_interface = _coconut_match_temp_7[1]  #182 (line in Coconut source)
                        if not _coconut_match_kwargs:  #182 (line in Coconut source)
                            _coconut_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_match_check_0:  #182 (line in Coconut source)
                group = _coconut_match_set_name_group  #182 (line in Coconut source)
                interface = _coconut_match_set_name_interface  #182 (line in Coconut source)

                return bytes(  #182 (line in Coconut source)
                    (*hostAddressToTuple(group), *hostAddressToTuple(interface)))  #183 (line in Coconut source)

        if not _coconut_match_check_0:  #185 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("value" in _coconut_match_kwargs)):  #185 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("value")  #185 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_8  #185 (line in Coconut source)
                if not _coconut_match_kwargs:  #185 (line in Coconut source)
                    _coconut_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_match_check_0:  #185 (line in Coconut source)
                value = _coconut_match_set_name_value  #185 (line in Coconut source)

                return value  #185 (line in Coconut source)



        if _coconut_match_check_0 is False:  #175 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _packed', _coconut_match_args, _coconut_match_kwargs)  #175 (line in Coconut source)




@_coconut_tco  #188 (line in Coconut source)
def setSockOpt(s: Socket, option: SocketOption, value: SockOptValue) -> IO[Unit]:  #188 (line in Coconut source)
    """
    setSockOpt :: Storable a => Socket -> SocketOption -> a -> IO ()
    -- sets an option to an int, or one of the types of values above
    """  #192 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: s.sock.setsockopt(option.level, option.name, _packed(value)) or ())  #193 (line in Coconut source)


#: setSockOptValue :: Socket -> SocketOption -> SockOptValue -> IO ()
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSockOpt)  #188 (line in Coconut source)


setSockOptValue = setSockOpt  #197 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #200 (line in Coconut source)

@_coconut_tco  #204 (line in Coconut source)
def getSockOpt(tp: TypeForm[_coconut_typevar_A_0], s: Socket, option: SocketOption) -> IO[_coconut_typevar_A_0]:  #200 (line in Coconut source)
    """
    getSockOpt :: Storable a => Socket -> SocketOption -> IO a
    -- an option's value, as that type: getSockOpt(StructLinger, s, Linger)
    """  #204 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _unpacked(tp, s, option))  #205 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSockOpt)  #200 (line in Coconut source)


if TYPE_CHECKING:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    def _unpacked(tp: T.Any, s: Socket, option: SocketOption) -> T.Any:  #208 (line in Coconut source)

        _coconut_case_tp_0 = tp  #210 (line in Coconut source)
        if _coconut_case_tp_0 is StructLinger:  #210 (line in Coconut source)
            return StructLinger(  #211 (line in Coconut source)
                *unpack(  #212 (line in Coconut source)
                    _LINGER, s.sock.getsockopt(option.level, option.name, calcsize(_LINGER))))  #213 (line in Coconut source)
        _coconut_case_tp_1 = tp  #216 (line in Coconut source)
        if _coconut_case_tp_1 is SocketTimeout and _os.name == "nt":  #216 (line in Coconut source)
            return SocketTimeout(  #216 (line in Coconut source)
                s.sock.getsockopt(option.level, option.name) * 1000)  #217 (line in Coconut source)
        _coconut_case_tp_2 = tp  #219 (line in Coconut source)
        if _coconut_case_tp_2 is SocketTimeout:  #219 (line in Coconut source)
            seconds, us = unpack(  #220 (line in Coconut source)
                "@ll", s.sock.getsockopt(option.level, option.name, calcsize("@ll")))  #221 (line in Coconut source)
            return SocketTimeout(seconds * 1000000 + us)  #223 (line in Coconut source)
        _coconut_case_tp_3 = tp  #224 (line in Coconut source)
        if _coconut_case_tp_3 is bytes:  #224 (line in Coconut source)
            return s.sock.getsockopt(  #224 (line in Coconut source)
                option.level, option.name, 1024)  #225 (line in Coconut source)
        return s.sock.getsockopt(option.level, option.name)  #227 (line in Coconut source)


else:  #208 (line in Coconut source)
    @_coconut_tco  #208 (line in Coconut source)
    @_coconut_match_params('0 tp, s, option', {"tp": 'T.Any', "s": 'Socket', "option": 'SocketOption', "return": 'T.Any'})  #208 (line in Coconut source)
    def _unpacked(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #208 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #208 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #208 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #208 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #208 (line in Coconut source)
        if not _coconut_match_check_1:  #210 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #210 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #210 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #210 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #210 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #210 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_9  #210 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_10  #210 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_11  #210 (line in Coconut source)
                if not _coconut_match_kwargs:  #210 (line in Coconut source)
                    _coconut_match_check_1 = True  #210 (line in Coconut source)
            if _coconut_match_check_1:  #210 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #210 (line in Coconut source)
                s = _coconut_match_set_name_s  #210 (line in Coconut source)
                option = _coconut_match_set_name_option  #210 (line in Coconut source)
                if tp is StructLinger:  #210 (line in Coconut source)

                    return StructLinger(  #211 (line in Coconut source)
                        *unpack(  #212 (line in Coconut source)
                            _LINGER, s.sock.getsockopt(option.level, option.name, calcsize(_LINGER))))  #213 (line in Coconut source)
                else:  #210 (line in Coconut source)
                    _coconut_match_check_1 = False  #210 (line in Coconut source)

        if not _coconut_match_check_1:  #216 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #216 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #216 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #216 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #216 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #216 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_12  #216 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_13  #216 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_14  #216 (line in Coconut source)
                if not _coconut_match_kwargs:  #216 (line in Coconut source)
                    _coconut_match_check_1 = True  #216 (line in Coconut source)
            if _coconut_match_check_1:  #216 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #216 (line in Coconut source)
                s = _coconut_match_set_name_s  #216 (line in Coconut source)
                option = _coconut_match_set_name_option  #216 (line in Coconut source)
                if tp is SocketTimeout and _os.name == "nt":  #216 (line in Coconut source)

                    return SocketTimeout(  #216 (line in Coconut source)
                        s.sock.getsockopt(option.level, option.name) * 1000)  #217 (line in Coconut source)
                else:  #216 (line in Coconut source)
                    _coconut_match_check_1 = False  #216 (line in Coconut source)

        if not _coconut_match_check_1:  #219 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #219 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #219 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #219 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_15  #219 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_16  #219 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_17  #219 (line in Coconut source)
                if not _coconut_match_kwargs:  #219 (line in Coconut source)
                    _coconut_match_check_1 = True  #219 (line in Coconut source)
            if _coconut_match_check_1:  #219 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #219 (line in Coconut source)
                s = _coconut_match_set_name_s  #219 (line in Coconut source)
                option = _coconut_match_set_name_option  #219 (line in Coconut source)
                if tp is SocketTimeout:  #219 (line in Coconut source)

                    seconds, us = unpack(  #220 (line in Coconut source)
                        "@ll", s.sock.getsockopt(option.level, option.name, calcsize("@ll")))  #221 (line in Coconut source)
                    return SocketTimeout(seconds * 1000000 + us)  #223 (line in Coconut source)
                else:  #219 (line in Coconut source)
                    _coconut_match_check_1 = False  #219 (line in Coconut source)

        if not _coconut_match_check_1:  #224 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("tp" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("tp")  #224 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #224 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #224 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_temp_18  #224 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_19  #224 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_20  #224 (line in Coconut source)
                if not _coconut_match_kwargs:  #224 (line in Coconut source)
                    _coconut_match_check_1 = True  #224 (line in Coconut source)
            if _coconut_match_check_1:  #224 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #224 (line in Coconut source)
                s = _coconut_match_set_name_s  #224 (line in Coconut source)
                option = _coconut_match_set_name_option  #224 (line in Coconut source)
                if tp is bytes:  #224 (line in Coconut source)

                    return _coconut_tail_call_of(s.sock.getsockopt)(  #224 (line in Coconut source)
                        option.level, option.name, 1024)  #225 (line in Coconut source)
                else:  #224 (line in Coconut source)
                    _coconut_match_check_1 = False  #224 (line in Coconut source)

        if not _coconut_match_check_1:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("option" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("s")  #227 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("option")  #227 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_21  #227 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_22  #227 (line in Coconut source)
                if not _coconut_match_kwargs:  #227 (line in Coconut source)
                    _coconut_match_check_1 = True  #227 (line in Coconut source)
            if _coconut_match_check_1:  #227 (line in Coconut source)
                s = _coconut_match_set_name_s  #227 (line in Coconut source)
                option = _coconut_match_set_name_option  #227 (line in Coconut source)

                return _coconut_tail_call_of(s.sock.getsockopt)(option.level, option.name)  #227 (line in Coconut source)



        if _coconut_match_check_1 is False:  #208 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _unpacked', _coconut_match_args, _coconut_match_kwargs)  #208 (line in Coconut source)




@_coconut_tco  #230 (line in Coconut source)
def setSocketOption(s: Socket, option: SocketOption, value: int) -> IO[Unit]:  #230 (line in Coconut source)
    """
    setSocketOption :: Socket -> SocketOption -> Int -> IO ()
    -- (Linger's value is in seconds, and the timeouts' in microseconds)
    """  #234 (line in Coconut source)
    return _coconut_tail_call_of(setSockOpt)(s, option, _as_value(option, value))  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setSocketOption)  #230 (line in Coconut source)


if TYPE_CHECKING:  #238 (line in Coconut source)
    def _as_value(option: SocketOption, value: int) -> SockOptValue:  #238 (line in Coconut source)

        if option == Linger:  #240 (line in Coconut source)
            return StructLinger(int(value != 0), value)  #240 (line in Coconut source)
        if option in (RecvTimeOut, SendTimeOut):  #241 (line in Coconut source)
            return SocketTimeout(value)  #241 (line in Coconut source)
        return value  #242 (line in Coconut source)


else:  #238 (line in Coconut source)
    @_coconut_match_params('0 option, value', {"option": 'SocketOption', "value": 'int', "return": 'SockOptValue'})  #238 (line in Coconut source)
    def _as_value(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #238 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #238 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #238 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #238 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #238 (line in Coconut source)
        if not _coconut_match_check_2:  #240 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #240 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #240 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #240 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #240 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_23  #240 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_24  #240 (line in Coconut source)
                if not _coconut_match_kwargs:  #240 (line in Coconut source)
                    _coconut_match_check_2 = True  #240 (line in Coconut source)
            if _coconut_match_check_2:  #240 (line in Coconut source)
                option = _coconut_match_set_name_option  #240 (line in Coconut source)
                value = _coconut_match_set_name_value  #240 (line in Coconut source)
                if option == Linger:  #240 (line in Coconut source)

                    return StructLinger(int(value != 0), value)  #240 (line in Coconut source)
                else:  #240 (line in Coconut source)
                    _coconut_match_check_2 = False  #240 (line in Coconut source)

        if not _coconut_match_check_2:  #241 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #241 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("option" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #241 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("option")  #241 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #241 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_25  #241 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_26  #241 (line in Coconut source)
                if not _coconut_match_kwargs:  #241 (line in Coconut source)
                    _coconut_match_check_2 = True  #241 (line in Coconut source)
            if _coconut_match_check_2:  #241 (line in Coconut source)
                option = _coconut_match_set_name_option  #241 (line in Coconut source)
                value = _coconut_match_set_name_value  #241 (line in Coconut source)
                if option in (RecvTimeOut, SendTimeOut):  #241 (line in Coconut source)

                    return SocketTimeout(value)  #241 (line in Coconut source)
                else:  #241 (line in Coconut source)
                    _coconut_match_check_2 = False  #241 (line in Coconut source)

        if not _coconut_match_check_2:  #242 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("value" in _coconut_match_kwargs)):  #242 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("value")  #242 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_match_temp_27  #242 (line in Coconut source)
                if not _coconut_match_kwargs:  #242 (line in Coconut source)
                    _coconut_match_check_2 = True  #242 (line in Coconut source)
            if _coconut_match_check_2:  #242 (line in Coconut source)
                value = _coconut_match_set_name_value  #242 (line in Coconut source)

                return value  #242 (line in Coconut source)



        if _coconut_match_check_2 is False:  #238 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _as_value', _coconut_match_args, _coconut_match_kwargs)  #238 (line in Coconut source)




if TYPE_CHECKING:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    def getSocketOption(s: Socket, option: SocketOption) -> IO[int]:  #245 (line in Coconut source)
        """
    getSocketOption :: Socket -> SocketOption -> IO Int
    """  #245 (line in Coconut source)

        if option == Linger:  #250 (line in Coconut source)
            return getSockOpt(StructLinger, s, option).__fmap__(  #251 (line in Coconut source)
                lambda linger: linger.sl_linger if linger.sl_onoff else 0)  #252 (line in Coconut source)
        if option in (RecvTimeOut, SendTimeOut):  #254 (line in Coconut source)
            return getSockOpt(SocketTimeout, s, option).__fmap__(((lambda _coconut_obj: _coconut_obj.microseconds) if TYPE_CHECKING else _coconut.operator.attrgetter("microseconds")))  #255 (line in Coconut source)
        return getSockOpt(int, s, option)  #256 (line in Coconut source)


else:  #245 (line in Coconut source)
    @_coconut_tco  #245 (line in Coconut source)
    @_coconut_match_params('0 s, option', {"s": 'Socket', "option": 'SocketOption', "return": 'IO[int]'})  #245 (line in Coconut source)
    def getSocketOption(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #245 (line in Coconut source)
        """
    getSocketOption :: Socket -> SocketOption -> IO Int
    """  #245 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #245 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #245 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #245 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #245 (line in Coconut source)
        if not _coconut_match_check_3:  #250 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #250 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #250 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #250 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #250 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_28  #250 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_29  #250 (line in Coconut source)
                if not _coconut_match_kwargs:  #250 (line in Coconut source)
                    _coconut_match_check_3 = True  #250 (line in Coconut source)
            if _coconut_match_check_3:  #250 (line in Coconut source)
                s = _coconut_match_set_name_s  #250 (line in Coconut source)
                option = _coconut_match_set_name_option  #250 (line in Coconut source)
                if option == Linger:  #250 (line in Coconut source)

                    return _coconut_tail_call_of(getSockOpt(StructLinger, s, option).__fmap__)(  #251 (line in Coconut source)
                        lambda linger: linger.sl_linger if linger.sl_onoff else 0)  #252 (line in Coconut source)
                else:  #250 (line in Coconut source)
                    _coconut_match_check_3 = False  #250 (line in Coconut source)

        if not _coconut_match_check_3:  #254 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #254 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #254 (line in Coconut source)
                _coconut_match_temp_31 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #254 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_30  #254 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_31  #254 (line in Coconut source)
                if not _coconut_match_kwargs:  #254 (line in Coconut source)
                    _coconut_match_check_3 = True  #254 (line in Coconut source)
            if _coconut_match_check_3:  #254 (line in Coconut source)
                s = _coconut_match_set_name_s  #254 (line in Coconut source)
                option = _coconut_match_set_name_option  #254 (line in Coconut source)
                if option in (RecvTimeOut, SendTimeOut):  #254 (line in Coconut source)

                    return _coconut_tail_call_of(getSockOpt(SocketTimeout, s, option).__fmap__)(((lambda _coconut_obj: _coconut_obj.microseconds) if TYPE_CHECKING else _coconut.operator.attrgetter("microseconds")))  #255 (line in Coconut source)
                else:  #254 (line in Coconut source)
                    _coconut_match_check_3 = False  #254 (line in Coconut source)

        if not _coconut_match_check_3:  #256 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #256 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("s" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("option" in _coconut_match_kwargs)):  #256 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("s")  #256 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("option")  #256 (line in Coconut source)
                _coconut_match_set_name_s = _coconut_match_temp_32  #256 (line in Coconut source)
                _coconut_match_set_name_option = _coconut_match_temp_33  #256 (line in Coconut source)
                if not _coconut_match_kwargs:  #256 (line in Coconut source)
                    _coconut_match_check_3 = True  #256 (line in Coconut source)
            if _coconut_match_check_3:  #256 (line in Coconut source)
                s = _coconut_match_set_name_s  #256 (line in Coconut source)
                option = _coconut_match_set_name_option  #256 (line in Coconut source)

                return _coconut_tail_call_of(getSockOpt)(int, s, option)  #256 (line in Coconut source)



        if _coconut_match_check_3 is False:  #245 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def getSocketOption', _coconut_match_args, _coconut_match_kwargs)  #245 (line in Coconut source)




@_coconut_tco  #259 (line in Coconut source)
def getSocketType(s: Socket) -> IO[SocketType]:  #259 (line in Coconut source)
    """
    getSocketType :: Socket -> IO SocketType
    """  #262 (line in Coconut source)
    return _coconut_tail_call_of(getSockOpt(int, s, Type).__fmap__)(SocketType)  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getSocketType)  #259 (line in Coconut source)


__all__ = [  #266 (line in Coconut source)
    "SocketOption",  #267 (line in Coconut source)
    "SockOpt",  #268 (line in Coconut source)
    "AcceptConn",  #269 (line in Coconut source)
    "Debug",  #270 (line in Coconut source)
    "ReuseAddr",  #271 (line in Coconut source)
    "SoDomain",  #272 (line in Coconut source)
    "Type",  #273 (line in Coconut source)
    "SoProtocol",  #274 (line in Coconut source)
    "SoError",  #275 (line in Coconut source)
    "DontRoute",  #276 (line in Coconut source)
    "Broadcast",  #277 (line in Coconut source)
    "SendBuffer",  #278 (line in Coconut source)
    "RecvBuffer",  #279 (line in Coconut source)
    "KeepAlive",  #280 (line in Coconut source)
    "KeepInit",  #281 (line in Coconut source)
    "OOBInline",  #282 (line in Coconut source)
    "Linger",  #283 (line in Coconut source)
    "ReusePort",  #284 (line in Coconut source)
    "RecvLowWater",  #285 (line in Coconut source)
    "SendLowWater",  #286 (line in Coconut source)
    "RecvTimeOut",  #287 (line in Coconut source)
    "SendTimeOut",  #288 (line in Coconut source)
    "UseLoopBack",  #289 (line in Coconut source)
    "MaxSegment",  #290 (line in Coconut source)
    "NoDelay",  #291 (line in Coconut source)
    "UserTimeout",  #292 (line in Coconut source)
    "Cork",  #293 (line in Coconut source)
    "TimeToLive",  #294 (line in Coconut source)
    "RecvIPv4TTL",  #295 (line in Coconut source)
    "RecvIPv4TOS",  #296 (line in Coconut source)
    "RecvIPv4PktInfo",  #297 (line in Coconut source)
    "DontFragment",  #298 (line in Coconut source)
    "IPv6Only",  #299 (line in Coconut source)
    "RecvIPv6HopLimit",  #300 (line in Coconut source)
    "RecvIPv6TClass",  #301 (line in Coconut source)
    "RecvIPv6PktInfo",  #302 (line in Coconut source)
    "MulticastIF",  #303 (line in Coconut source)
    "MulticastTTL",  #304 (line in Coconut source)
    "MulticastLoop",  #305 (line in Coconut source)
    "AddMembership",  #306 (line in Coconut source)
    "DropMembership",  #307 (line in Coconut source)
    "UnsupportedSocketOption",  #308 (line in Coconut source)
    "isSupportedSocketOption",  #309 (line in Coconut source)
    "whenSupported",  #310 (line in Coconut source)
    "StructLinger",  #311 (line in Coconut source)
    "SocketTimeout",  #312 (line in Coconut source)
    "MulticastGroup",  #313 (line in Coconut source)
    "SockOptValue",  #314 (line in Coconut source)
    "setSockOpt",  #315 (line in Coconut source)
    "setSockOptValue",  #316 (line in Coconut source)
    "getSockOpt",  #317 (line in Coconut source)
    "setSocketOption",  #318 (line in Coconut source)
    "getSocketOption",  #319 (line in Coconut source)
    "getSocketType"]  #320 (line in Coconut source)
