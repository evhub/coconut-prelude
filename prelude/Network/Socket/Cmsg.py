#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe41a7216

# Compiled with Coconut version 3.4.0-post_dev39
# This file was compiled from ../../../prelude-source/Network/Socket/Cmsg.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Socket.Cmsg (the network package): control messages, which go with
what a socket sends or receives, for Network.Socket.ByteString's sendMsg and
recvMsg.

    ttl = lookupCmsg(CmsgIdIPv4TTL, messages) `bind` decodeCmsg$(IPv4TTL)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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



import socket as _socket  #9 (line in Coconut source)
import sys as _sys  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)
from array import array  #12 (line in Coconut source)
from struct import calcsize  #13 (line in Coconut source)
from struct import pack  #13 (line in Coconut source)
from struct import unpack_from  #13 (line in Coconut source)

from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Network.Socket.Options import _number  #16 (line in Coconut source)
from prelude.Network.Socket.Types import HostAddress  #17 (line in Coconut source)
from prelude.Network.Socket.Types import HostAddress6  #17 (line in Coconut source)
from prelude.Network.Socket.Types import hostAddress6ToTuple  #17 (line in Coconut source)
from prelude.Network.Socket.Types import hostAddressToTuple  #17 (line in Coconut source)


class CmsgId(_coconut.typing.NamedTuple("CmsgId", [("level", 'int'), ("kind", 'int')])):  #25 (line in Coconut source)
    """
    data CmsgId = CmsgId CInt CInt
    -- what kind of control message it is
    """  #29 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('level', 'kind')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        level: int  #25 (line in Coconut source)
        kind: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, kind,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __show__(self) -> str:  #30 (line in Coconut source)
        return ((f"CmsgId {self.level} {self.kind}" if (__coconut_none_coalesce_0__ := _names.get((self.level, self.kind))) is None else __coconut_none_coalesce_0__))  #31 (line in Coconut source)


    @_coconut_tco  #34 (line in Coconut source)
    def __repr__(self) -> str:  #34 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #34 (line in Coconut source)


# (on other systems, some are received under the names of the options that ask for them)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'kind'))  #34 (line in Coconut source)

_BSD: bool = _sys.platform == "darwin" or "bsd" in _sys.platform  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)


def _id(level: str, name: str) -> CmsgId:  #41 (line in Coconut source)
    number = _number(name)  #42 (line in Coconut source)
    return CmsgId(_number(level) if number >= 0 else -1, number)  #43 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_id)  #41 (line in Coconut source)


UnsupportedCmsgId: CmsgId = CmsgId(-1, -1)  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
CmsgIdIPv4TTL: CmsgId = _id("IPPROTO_IP", "IP_RECVTTL" if _BSD else "IP_TTL")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
CmsgIdIPv6HopLimit: CmsgId = _id("IPPROTO_IPV6", "IPV6_HOPLIMIT")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
CmsgIdIPv4TOS: CmsgId = _id("IPPROTO_IP", "IP_RECVTOS" if _BSD else "IP_TOS")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
CmsgIdIPv6TClass: CmsgId = _id("IPPROTO_IPV6", "IPV6_TCLASS")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
CmsgIdIPv4PktInfo: CmsgId = _id("IPPROTO_IP", "IP_PKTINFO")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
CmsgIdIPv6PktInfo: CmsgId = _id("IPPROTO_IPV6", "IPV6_PKTINFO")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
#: CmsgIdFds :: CmsgId
#: -- file descriptors, through a socket of AF_UNIX
CmsgIdFds: CmsgId = CmsgId(_socket.SOL_SOCKET, _number("SCM_RIGHTS"))  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)

_names: T.Dict[(_coconut.typing.Tuple[int, int]), str] = {  #57 (line in Coconut source)
    (i.level, i.kind): name for name, i in globals().items() if (isinstance)(i, CmsgId) and i.kind >= 0  #58 (line in Coconut source)
    } | {(-1, -1): "UnsupportedCmsgId"}  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)


class Cmsg(_coconut.typing.NamedTuple("Cmsg", [("cmsgId", 'CmsgId'), ("cmsgData", 'bytes')])):  #62 (line in Coconut source)
    """
    data Cmsg = Cmsg {cmsgId :: CmsgId, cmsgData :: ByteString}
    """  #65 (line in Coconut source)


    __slots__ = ()  #62 (line in Coconut source)
    _coconut_is_data = True  #62 (line in Coconut source)
    __match_args__ = ('cmsgId', 'cmsgData')  #62 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #62 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #62 (line in Coconut source)
    def __eq__(self, other):  #62 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #62 (line in Coconut source)
    def __hash__(self):  #62 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #62 (line in Coconut source)
    if not TYPE_CHECKING:  #62 (line in Coconut source)
        cmsgId: CmsgId  #62 (line in Coconut source)
        cmsgData: bytes  #62 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #62 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #62 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #62 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #62 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #62 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cmsgId, cmsgData,) = _coconut.data_field_getters(2)  #62 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #62 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cmsgId', 'cmsgData'))  #62 (line in Coconut source)

def lookupCmsg(which: CmsgId, messages: _coconut.typing.Sequence[Cmsg]) -> Maybe[Cmsg]:  #68 (line in Coconut source)
    """
    lookupCmsg :: CmsgId -> [Cmsg] -> Maybe Cmsg
    """  #71 (line in Coconut source)
    return next((Just(m) for m in messages if m.cmsgId == which), nothing)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupCmsg)  #68 (line in Coconut source)


def filterCmsg(which: CmsgId, messages: _coconut.typing.Sequence[Cmsg]) -> _coconut.typing.Sequence[Cmsg]:  #75 (line in Coconut source)
    """
    filterCmsg :: CmsgId -> [Cmsg] -> [Cmsg]
    """  #78 (line in Coconut source)
    return [m for m in messages if m.cmsgId == which]  #79 (line in Coconut source)


# Their types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterCmsg)  #75 (line in Coconut source)


class ControlMessage(T.Protocol):  #85 (line in Coconut source)
    """
    class ControlMessage a where {controlMessageId :: CmsgId; encodeCmsg :: a -> Cmsg; decodeCmsg :: Cmsg -> Maybe a}
    -- __controlMessageId__ gives the kind, __encodeCmsg__ the bytes of a
    --  value, and __decodeCmsg__ the value of some bytes, if they're long enough
    """  #90 (line in Coconut source)

    @staticmethod  #92 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #93 (line in Coconut source)
        raise NotImplementedError  #94 (line in Coconut source)


    def __encodeCmsg__(self) -> bytes:  #96 (line in Coconut source)
        raise NotImplementedError  #97 (line in Coconut source)


    @staticmethod  #99 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[T.Any]:  #100 (line in Coconut source)
        raise NotImplementedError  #101 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #101 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #101 (line in Coconut source)

@_coconut_tco  #104 (line in Coconut source)
def _decoded(form: str, make: _coconut.typing.Callable[..., T.Any], bs: bytes) -> Maybe[T.Any]:  #104 (line in Coconut source)
    if len(bs) >= calcsize(form):  #105 (line in Coconut source)
        return _coconut_tail_call_of(Just)(make(*unpack_from(form, bs)))  #105 (line in Coconut source)
    return nothing  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #104 (line in Coconut source)


class IPv4TTL(_coconut.typing.NamedTuple("IPv4TTL", [("ttl", 'int')])):  #108 (line in Coconut source)
    """
    newtype IPv4TTL = IPv4TTL CInt
    -- how many more routers it could have gone through
    """  #112 (line in Coconut source)
    __slots__ = ()  #108 (line in Coconut source)
    _coconut_is_data = True  #108 (line in Coconut source)
    __match_args__ = ('ttl',)  #108 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #108 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #108 (line in Coconut source)
    def __eq__(self, other):  #108 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #108 (line in Coconut source)
    def __hash__(self):  #108 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #108 (line in Coconut source)
    if not TYPE_CHECKING:  #108 (line in Coconut source)
        ttl: int  #108 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #108 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #108 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #108 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #108 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #108 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ttl,) = _coconut.data_field_getters(1)  #108 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #108 (line in Coconut source)

    @staticmethod  #113 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #114 (line in Coconut source)
        return CmsgIdIPv4TTL  #114 (line in Coconut source)


    @_coconut_tco  #116 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #116 (line in Coconut source)
        return _coconut_tail_call_of(pack)("b" if _BSD else "i", self.ttl)  #116 (line in Coconut source)


    @staticmethod  #118 (line in Coconut source)
    @_coconut_tco  #119 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv4TTL]:  #119 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)(  #119 (line in Coconut source)
            "b" if _BSD else "i", IPv4TTL, bs)  #120 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ttl',))  #119 (line in Coconut source)

class IPv6HopLimit(_coconut.typing.NamedTuple("IPv6HopLimit", [("hops", 'int')])):  #124 (line in Coconut source)
    """
    newtype IPv6HopLimit = IPv6HopLimit CInt
    """  #127 (line in Coconut source)
    __slots__ = ()  #124 (line in Coconut source)
    _coconut_is_data = True  #124 (line in Coconut source)
    __match_args__ = ('hops',)  #124 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #124 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #124 (line in Coconut source)
    def __eq__(self, other):  #124 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #124 (line in Coconut source)
    def __hash__(self):  #124 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #124 (line in Coconut source)
    if not TYPE_CHECKING:  #124 (line in Coconut source)
        hops: int  #124 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #124 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #124 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #124 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #124 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #124 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hops,) = _coconut.data_field_getters(1)  #124 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #124 (line in Coconut source)

    @staticmethod  #128 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #129 (line in Coconut source)
        return CmsgIdIPv6HopLimit  #129 (line in Coconut source)


    @_coconut_tco  #131 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #131 (line in Coconut source)
        return _coconut_tail_call_of(pack)("i", self.hops)  #131 (line in Coconut source)


    @staticmethod  #133 (line in Coconut source)
    @_coconut_tco  #134 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv6HopLimit]:  #134 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)(  #134 (line in Coconut source)
            "i", IPv6HopLimit, bs)  #135 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hops',))  #134 (line in Coconut source)

class IPv4TOS(_coconut.typing.NamedTuple("IPv4TOS", [("tos", 'int')])):  #139 (line in Coconut source)
    """
    newtype IPv4TOS = IPv4TOS CChar
    """  #142 (line in Coconut source)
    __slots__ = ()  #139 (line in Coconut source)
    _coconut_is_data = True  #139 (line in Coconut source)
    __match_args__ = ('tos',)  #139 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #139 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #139 (line in Coconut source)
    def __eq__(self, other):  #139 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #139 (line in Coconut source)
    def __hash__(self):  #139 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #139 (line in Coconut source)
    if not TYPE_CHECKING:  #139 (line in Coconut source)
        tos: int  #139 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #139 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #139 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #139 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #139 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #139 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tos,) = _coconut.data_field_getters(1)  #139 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #139 (line in Coconut source)

    @staticmethod  #143 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #144 (line in Coconut source)
        return CmsgIdIPv4TOS  #144 (line in Coconut source)


    @_coconut_tco  #146 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #146 (line in Coconut source)
        return _coconut_tail_call_of(pack)("b", self.tos)  #146 (line in Coconut source)


    @staticmethod  #148 (line in Coconut source)
    @_coconut_tco  #149 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv4TOS]:  #149 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)("b", IPv4TOS, bs)  #149 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tos',))  #149 (line in Coconut source)

class IPv6TClass(_coconut.typing.NamedTuple("IPv6TClass", [("tclass", 'int')])):  #152 (line in Coconut source)
    """
    newtype IPv6TClass = IPv6TClass CInt
    """  #155 (line in Coconut source)
    __slots__ = ()  #152 (line in Coconut source)
    _coconut_is_data = True  #152 (line in Coconut source)
    __match_args__ = ('tclass',)  #152 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #152 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #152 (line in Coconut source)
    def __eq__(self, other):  #152 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #152 (line in Coconut source)
    def __hash__(self):  #152 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #152 (line in Coconut source)
    if not TYPE_CHECKING:  #152 (line in Coconut source)
        tclass: int  #152 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #152 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #152 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #152 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #152 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #152 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tclass,) = _coconut.data_field_getters(1)  #152 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #152 (line in Coconut source)

    @staticmethod  #156 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #157 (line in Coconut source)
        return CmsgIdIPv6TClass  #157 (line in Coconut source)


    @_coconut_tco  #159 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #159 (line in Coconut source)
        return _coconut_tail_call_of(pack)("i", self.tclass)  #159 (line in Coconut source)


    @staticmethod  #161 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv6TClass]:  #162 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)("i", IPv6TClass, bs)  #162 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tclass',))  #162 (line in Coconut source)

class IPv4PktInfo(_coconut.typing.NamedTuple("IPv4PktInfo", [("interface", 'int'), ("source", 'HostAddress'), ("host", 'HostAddress')])):  #165 (line in Coconut source)
    """
    data IPv4PktInfo = IPv4PktInfo Int HostAddress HostAddress
    -- the interface that it came by, the address there, and the address that it was sent to
    """  #169 (line in Coconut source)

    __slots__ = ()  #165 (line in Coconut source)
    _coconut_is_data = True  #165 (line in Coconut source)
    __match_args__ = ('interface', 'source', 'host')  #165 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #165 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #165 (line in Coconut source)
    def __eq__(self, other):  #165 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #165 (line in Coconut source)
    def __hash__(self):  #165 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #165 (line in Coconut source)
    if not TYPE_CHECKING:  #165 (line in Coconut source)
        interface: int  #165 (line in Coconut source)
        source: HostAddress  #165 (line in Coconut source)
        host: HostAddress  #165 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #165 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #165 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #165 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #165 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #165 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interface, source, host,) = _coconut.data_field_getters(3)  #165 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #165 (line in Coconut source)

    def __show__(self) -> str:  #171 (line in Coconut source)
        return f"IPv4PktInfo {self.interface} {_tuple(hostAddressToTuple(self.source))} {_tuple(hostAddressToTuple(self.host))}"  #172 (line in Coconut source)


    @staticmethod  #174 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #175 (line in Coconut source)
        return CmsgIdIPv4PktInfo  #175 (line in Coconut source)


    @_coconut_tco  #177 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #177 (line in Coconut source)
        return _coconut_tail_call_of(pack)(  #177 (line in Coconut source)
            "iII", self.interface, self.source, self.host)  #178 (line in Coconut source)


    @staticmethod  #181 (line in Coconut source)
    @_coconut_tco  #182 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv4PktInfo]:  #182 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)(  #182 (line in Coconut source)
            "iII", IPv4PktInfo, bs)  #183 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interface', 'source', 'host'))  #182 (line in Coconut source)

class IPv6PktInfo(_coconut.typing.NamedTuple("IPv6PktInfo", [("interface", 'int'), ("host", 'HostAddress6')])):  #187 (line in Coconut source)
    """
    data IPv6PktInfo = IPv6PktInfo Int HostAddress6
    """  #190 (line in Coconut source)
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ('interface', 'host')  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        interface: int  #187 (line in Coconut source)
        host: HostAddress6  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interface, host,) = _coconut.data_field_getters(2)  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

    def __show__(self) -> str:  #191 (line in Coconut source)
        return (f"IPv6PktInfo {self.interface} {_tuple(hostAddress6ToTuple(self.host))}")  #192 (line in Coconut source)


    @staticmethod  #195 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #196 (line in Coconut source)
        return CmsgIdIPv6PktInfo  #196 (line in Coconut source)


    def __encodeCmsg__(self) -> bytes:  #198 (line in Coconut source)
        return pack(">4I", *self.host) + pack(  #198 (line in Coconut source)
            "i", self.interface)  #199 (line in Coconut source)


    @staticmethod  #202 (line in Coconut source)
    @_coconut_tco  #203 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv6PktInfo]:  #203 (line in Coconut source)
        if len(bs) >= 20:  #206 (line in Coconut source)
            return _coconut_tail_call_of((Just))(IPv6PktInfo(*unpack_from("i", bs, 16), unpack_from(">4I", bs)))  #205 (line in Coconut source)
        return nothing  #207 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interface', 'host'))  #204 (line in Coconut source)

def _tuple(xs: _coconut.typing.Sequence[int]) -> str:  #211 (line in Coconut source)
    return "(" + ",".join(map(str, xs)) + ")"  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple)  #211 (line in Coconut source)


class Fds(_coconut.typing.NamedTuple("Fds", [("fds", '_coconut.typing.Sequence[int]')])):  #214 (line in Coconut source)
    """
    -- file descriptors ([Fd] in Haskell)
    """  #217 (line in Coconut source)
    __slots__ = ()  #214 (line in Coconut source)
    _coconut_is_data = True  #214 (line in Coconut source)
    __match_args__ = ('fds',)  #214 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #214 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #214 (line in Coconut source)
    def __eq__(self, other):  #214 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #214 (line in Coconut source)
    def __hash__(self):  #214 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #214 (line in Coconut source)
    if not TYPE_CHECKING:  #214 (line in Coconut source)
        fds: _coconut.typing.Sequence[int]  #214 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #214 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #214 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #214 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #214 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #214 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fds,) = _coconut.data_field_getters(1)  #214 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #214 (line in Coconut source)

    @staticmethod  #218 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #219 (line in Coconut source)
        return CmsgIdFds  #219 (line in Coconut source)


    @_coconut_tco  #221 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #221 (line in Coconut source)
        return _coconut_tail_call_of(array("i", self.fds).tobytes)()  #221 (line in Coconut source)


    @staticmethod  #223 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[Fds]:  #224 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Fds(list(array("i", bs[:len(bs) - len(bs) % array("i").itemsize]))))  #225 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fds',))  #225 (line in Coconut source)

@_coconut_tco  #228 (line in Coconut source)
def controlMessageId(tp: type[ControlMessage]) -> CmsgId:  #228 (line in Coconut source)
    """
    controlMessageId :: ControlMessage a => CmsgId
    -- the kind of a type of control messages
    """  #232 (line in Coconut source)
    return _coconut_tail_call_of(tp.__controlMessageId__)()  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(controlMessageId)  #228 (line in Coconut source)


def encodeCmsg(message: ControlMessage) -> Cmsg:  #236 (line in Coconut source)
    """
    encodeCmsg :: ControlMessage a => a -> Cmsg
    """  #239 (line in Coconut source)
    return Cmsg(message.__controlMessageId__(), message.__encodeCmsg__())  #240 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeCmsg)  #236 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='ControlMessage', infer_variance=True)  #243 (line in Coconut source)

@_coconut_tco  #243 (line in Coconut source)
def decodeCmsg(tp: type[_coconut_typevar_A_0], message: Cmsg) -> Maybe[_coconut_typevar_A_0]:  #243 (line in Coconut source)
    """
    decodeCmsg :: ControlMessage a => Cmsg -> Maybe a
    -- a message as that type, unless it's of another
    """  #247 (line in Coconut source)
    if message.cmsgId == tp.__controlMessageId__():  #250 (line in Coconut source)
        return _coconut_tail_call_of(tp.__decodeCmsg__)(message.cmsgData)  #249 (line in Coconut source)
    return nothing  #251 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeCmsg)  #243 (line in Coconut source)


__all__ = [  #255 (line in Coconut source)
    "CmsgId",  #256 (line in Coconut source)
    "UnsupportedCmsgId",  #257 (line in Coconut source)
    "CmsgIdIPv4TTL",  #258 (line in Coconut source)
    "CmsgIdIPv6HopLimit",  #259 (line in Coconut source)
    "CmsgIdIPv4TOS",  #260 (line in Coconut source)
    "CmsgIdIPv6TClass",  #261 (line in Coconut source)
    "CmsgIdIPv4PktInfo",  #262 (line in Coconut source)
    "CmsgIdIPv6PktInfo",  #263 (line in Coconut source)
    "CmsgIdFds",  #264 (line in Coconut source)
    "Cmsg",  #265 (line in Coconut source)
    "lookupCmsg",  #266 (line in Coconut source)
    "filterCmsg",  #267 (line in Coconut source)
    "ControlMessage",  #268 (line in Coconut source)
    "IPv4TTL",  #269 (line in Coconut source)
    "IPv6HopLimit",  #270 (line in Coconut source)
    "IPv4TOS",  #271 (line in Coconut source)
    "IPv6TClass",  #272 (line in Coconut source)
    "IPv4PktInfo",  #273 (line in Coconut source)
    "IPv6PktInfo",  #274 (line in Coconut source)
    "Fds",  #275 (line in Coconut source)
    "controlMessageId",  #276 (line in Coconut source)
    "encodeCmsg",  #277 (line in Coconut source)
    "decodeCmsg"]  #278 (line in Coconut source)
