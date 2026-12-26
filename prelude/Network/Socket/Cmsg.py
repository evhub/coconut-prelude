#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xcea1ec08

# Compiled with Coconut version 3.4.0-post_dev75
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

if not TYPE_CHECKING and _coconut_sys.version_info < (3, 11):
    BaseExceptionGroup, ExceptionGroup = _coconut.BaseExceptionGroup, _coconut.ExceptionGroup


import socket as _socket  #9 (line in Coconut source)
import sys as _sys  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)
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


class CmsgId(_coconut.NamedTuple("CmsgId", [("level", 'int'), ("kind", 'int')])):  #25 (line in Coconut source)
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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        level: int  #25 (line in Coconut source)
        kind: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (level, kind,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __show__(self) -> str:  #31 (line in Coconut source)
        return ((f"CmsgId {self.level} {self.kind}" if (__coconut_none_coalesce_0__ := _names.get((self.level, self.kind))) is None else __coconut_none_coalesce_0__))  #32 (line in Coconut source)


    @_coconut_tco  #35 (line in Coconut source)
    def __repr__(self) -> str:  #35 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #35 (line in Coconut source)


    # (on other systems, some are received under the names of the options that ask for them)

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('level', 'kind'))  #35 (line in Coconut source)

_BSD: bool = _sys.platform == "darwin" or "bsd" in _sys.platform  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)


def _id(level: str, name: str) -> CmsgId:  #42 (line in Coconut source)
    number = _number(name)  #43 (line in Coconut source)
    return CmsgId(_number(level) if number >= 0 else -1, number)  #44 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_id)  #42 (line in Coconut source)


UnsupportedCmsgId: CmsgId = CmsgId(-1, -1)  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
CmsgIdIPv4TTL: CmsgId = _id("IPPROTO_IP", "IP_RECVTTL" if _BSD else "IP_TTL")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
CmsgIdIPv6HopLimit: CmsgId = _id("IPPROTO_IPV6", "IPV6_HOPLIMIT")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
CmsgIdIPv4TOS: CmsgId = _id("IPPROTO_IP", "IP_RECVTOS" if _BSD else "IP_TOS")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
CmsgIdIPv6TClass: CmsgId = _id("IPPROTO_IPV6", "IPV6_TCLASS")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
CmsgIdIPv4PktInfo: CmsgId = _id("IPPROTO_IP", "IP_PKTINFO")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
CmsgIdIPv6PktInfo: CmsgId = _id("IPPROTO_IPV6", "IPV6_PKTINFO")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
#: CmsgIdFds :: CmsgId
#: -- file descriptors, through a socket of AF_UNIX
CmsgIdFds: CmsgId = CmsgId(_socket.SOL_SOCKET, _number("SCM_RIGHTS"))  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)

_names: T.Dict[(_coconut.typing.Tuple[int, int]), str] = {  #58 (line in Coconut source)
    (i.level, i.kind): name  #59 (line in Coconut source)
    for name, i in globals().items()  #60 (line in Coconut source)
    if (isinstance)(i, CmsgId) and i.kind >= 0  #61 (line in Coconut source)
    } | {(-1, -1): "UnsupportedCmsgId"}  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)


class Cmsg(_coconut.NamedTuple("Cmsg", [("cmsgId", 'CmsgId'), ("cmsgData", 'bytes')])):  #65 (line in Coconut source)
    """
    data Cmsg = Cmsg {cmsgId :: CmsgId, cmsgData :: ByteString}
    """  #68 (line in Coconut source)


    __slots__ = ()  #65 (line in Coconut source)
    _coconut_is_data = True  #65 (line in Coconut source)
    __match_args__ = ('cmsgId', 'cmsgData')  #65 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #65 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #65 (line in Coconut source)
    def __eq__(self, other):  #65 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #65 (line in Coconut source)
    def __hash__(self):  #65 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #65 (line in Coconut source)
    if not TYPE_CHECKING:  #65 (line in Coconut source)
        cmsgId: CmsgId  #65 (line in Coconut source)
        cmsgData: bytes  #65 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #65 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #65 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #65 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #65 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #65 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (cmsgId, cmsgData,) = _coconut.data_field_getters(2)  #65 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #65 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('cmsgId', 'cmsgData'))  #65 (line in Coconut source)

def lookupCmsg(which: CmsgId, messages: _coconut.typing.Sequence[Cmsg]) -> Maybe[Cmsg]:  #71 (line in Coconut source)
    """
    lookupCmsg :: CmsgId -> [Cmsg] -> Maybe Cmsg
    """  #74 (line in Coconut source)
    return next((Just(m) for m in messages if m.cmsgId == which), nothing)  #75 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(lookupCmsg)  #71 (line in Coconut source)


def filterCmsg(which: CmsgId, messages: _coconut.typing.Sequence[Cmsg]) -> _coconut.typing.Sequence[Cmsg]:  #78 (line in Coconut source)
    """
    filterCmsg :: CmsgId -> [Cmsg] -> [Cmsg]
    """  #81 (line in Coconut source)
    return [m for m in messages if m.cmsgId == which]  #82 (line in Coconut source)


# Their types:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(filterCmsg)  #78 (line in Coconut source)


class ControlMessage(T.Protocol):  #88 (line in Coconut source)
    """
    class ControlMessage a where {controlMessageId :: CmsgId; encodeCmsg :: a -> Cmsg; decodeCmsg :: Cmsg -> Maybe a}
    -- __controlMessageId__ gives the kind, __encodeCmsg__ the bytes of a
    --  value, and __decodeCmsg__ the value of some bytes, if they're long enough
    """  #93 (line in Coconut source)

    @staticmethod  #95 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #96 (line in Coconut source)
        raise NotImplementedError  #97 (line in Coconut source)


    def __encodeCmsg__(self) -> bytes:  #99 (line in Coconut source)
        raise NotImplementedError  #100 (line in Coconut source)


    @staticmethod  #102 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[T.Any]:  #103 (line in Coconut source)
        raise NotImplementedError  #104 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #104 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #104 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def _decoded(form: str, make: _coconut.typing.Callable[..., T.Any], bs: bytes) -> Maybe[T.Any]:  #107 (line in Coconut source)
    if len(bs) >= calcsize(form):  #108 (line in Coconut source)
        return _coconut_tail_call_of(Just)(make(*unpack_from(form, bs)))  #108 (line in Coconut source)
    return nothing  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #107 (line in Coconut source)


class IPv4TTL(_coconut.NamedTuple("IPv4TTL", [("ttl", 'int')])):  #111 (line in Coconut source)
    """
    newtype IPv4TTL = IPv4TTL CInt
    -- how many more routers it could have gone through
    """  #115 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('ttl',)  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        ttl: int  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (ttl,) = _coconut.data_field_getters(1)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)

    @staticmethod  #116 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #117 (line in Coconut source)
        return CmsgIdIPv4TTL  #117 (line in Coconut source)


    @_coconut_tco  #119 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #119 (line in Coconut source)
        return _coconut_tail_call_of(pack)("b" if _BSD else "i", self.ttl)  #119 (line in Coconut source)


    @staticmethod  #121 (line in Coconut source)
    @_coconut_tco  #122 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv4TTL]:  #122 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)(  #122 (line in Coconut source)
            "b" if _BSD else "i", IPv4TTL, bs)  #123 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('ttl',))  #122 (line in Coconut source)

class IPv6HopLimit(_coconut.NamedTuple("IPv6HopLimit", [("hops", 'int')])):  #127 (line in Coconut source)
    """
    newtype IPv6HopLimit = IPv6HopLimit CInt
    """  #130 (line in Coconut source)
    __slots__ = ()  #127 (line in Coconut source)
    _coconut_is_data = True  #127 (line in Coconut source)
    __match_args__ = ('hops',)  #127 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #127 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #127 (line in Coconut source)
    def __eq__(self, other):  #127 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #127 (line in Coconut source)
    def __hash__(self):  #127 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #127 (line in Coconut source)
    if not TYPE_CHECKING:  #127 (line in Coconut source)
        hops: int  #127 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #127 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #127 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #127 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #127 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #127 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (hops,) = _coconut.data_field_getters(1)  #127 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #127 (line in Coconut source)

    @staticmethod  #131 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #132 (line in Coconut source)
        return CmsgIdIPv6HopLimit  #132 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #134 (line in Coconut source)
        return _coconut_tail_call_of(pack)("i", self.hops)  #134 (line in Coconut source)


    @staticmethod  #136 (line in Coconut source)
    @_coconut_tco  #137 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv6HopLimit]:  #137 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)(  #137 (line in Coconut source)
            "i", IPv6HopLimit, bs)  #138 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('hops',))  #137 (line in Coconut source)

class IPv4TOS(_coconut.NamedTuple("IPv4TOS", [("tos", 'int')])):  #142 (line in Coconut source)
    """
    newtype IPv4TOS = IPv4TOS CChar
    """  #145 (line in Coconut source)
    __slots__ = ()  #142 (line in Coconut source)
    _coconut_is_data = True  #142 (line in Coconut source)
    __match_args__ = ('tos',)  #142 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #142 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #142 (line in Coconut source)
    def __eq__(self, other):  #142 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #142 (line in Coconut source)
    def __hash__(self):  #142 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #142 (line in Coconut source)
    if not TYPE_CHECKING:  #142 (line in Coconut source)
        tos: int  #142 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #142 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #142 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #142 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #142 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #142 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tos,) = _coconut.data_field_getters(1)  #142 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #142 (line in Coconut source)

    @staticmethod  #146 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #147 (line in Coconut source)
        return CmsgIdIPv4TOS  #147 (line in Coconut source)


    @_coconut_tco  #149 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #149 (line in Coconut source)
        return _coconut_tail_call_of(pack)("b", self.tos)  #149 (line in Coconut source)


    @staticmethod  #151 (line in Coconut source)
    @_coconut_tco  #152 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv4TOS]:  #152 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)("b", IPv4TOS, bs)  #152 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tos',))  #152 (line in Coconut source)

class IPv6TClass(_coconut.NamedTuple("IPv6TClass", [("tclass", 'int')])):  #155 (line in Coconut source)
    """
    newtype IPv6TClass = IPv6TClass CInt
    """  #158 (line in Coconut source)
    __slots__ = ()  #155 (line in Coconut source)
    _coconut_is_data = True  #155 (line in Coconut source)
    __match_args__ = ('tclass',)  #155 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #155 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #155 (line in Coconut source)
    def __eq__(self, other):  #155 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #155 (line in Coconut source)
    def __hash__(self):  #155 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #155 (line in Coconut source)
    if not TYPE_CHECKING:  #155 (line in Coconut source)
        tclass: int  #155 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #155 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #155 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #155 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #155 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #155 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tclass,) = _coconut.data_field_getters(1)  #155 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #155 (line in Coconut source)

    @staticmethod  #159 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #160 (line in Coconut source)
        return CmsgIdIPv6TClass  #160 (line in Coconut source)


    @_coconut_tco  #162 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #162 (line in Coconut source)
        return _coconut_tail_call_of(pack)("i", self.tclass)  #162 (line in Coconut source)


    @staticmethod  #164 (line in Coconut source)
    @_coconut_tco  #165 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv6TClass]:  #165 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)("i", IPv6TClass, bs)  #165 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tclass',))  #165 (line in Coconut source)

class IPv4PktInfo(_coconut.NamedTuple("IPv4PktInfo", [("interface", 'int'), ("source", 'HostAddress'), ("host", 'HostAddress')])):  #168 (line in Coconut source)
    """
    data IPv4PktInfo = IPv4PktInfo Int HostAddress HostAddress
    -- the interface that it came by, the address there, and the address that it was sent to
    """  #172 (line in Coconut source)

    __slots__ = ()  #168 (line in Coconut source)
    _coconut_is_data = True  #168 (line in Coconut source)
    __match_args__ = ('interface', 'source', 'host')  #168 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #168 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #168 (line in Coconut source)
    def __eq__(self, other):  #168 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #168 (line in Coconut source)
    def __hash__(self):  #168 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        interface: int  #168 (line in Coconut source)
        source: HostAddress  #168 (line in Coconut source)
        host: HostAddress  #168 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #168 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #168 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #168 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #168 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #168 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interface, source, host,) = _coconut.data_field_getters(3)  #168 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #168 (line in Coconut source)

    def __show__(self) -> str:  #174 (line in Coconut source)
        return f"IPv4PktInfo {self.interface} {_tuple(hostAddressToTuple(self.source))} {_tuple(hostAddressToTuple(self.host))}"  #175 (line in Coconut source)


    @staticmethod  #177 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #178 (line in Coconut source)
        return CmsgIdIPv4PktInfo  #178 (line in Coconut source)


    @_coconut_tco  #180 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #180 (line in Coconut source)
        return _coconut_tail_call_of(pack)(  #180 (line in Coconut source)
            "iII", self.interface, self.source, self.host)  #181 (line in Coconut source)


    @staticmethod  #184 (line in Coconut source)
    @_coconut_tco  #185 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv4PktInfo]:  #185 (line in Coconut source)
        return _coconut_tail_call_of(_decoded)(  #185 (line in Coconut source)
            "iII", IPv4PktInfo, bs)  #186 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interface', 'source', 'host'))  #185 (line in Coconut source)

class IPv6PktInfo(_coconut.NamedTuple("IPv6PktInfo", [("interface", 'int'), ("host", 'HostAddress6')])):  #190 (line in Coconut source)
    """
    data IPv6PktInfo = IPv6PktInfo Int HostAddress6
    """  #193 (line in Coconut source)

    __slots__ = ()  #190 (line in Coconut source)
    _coconut_is_data = True  #190 (line in Coconut source)
    __match_args__ = ('interface', 'host')  #190 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #190 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #190 (line in Coconut source)
    def __eq__(self, other):  #190 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #190 (line in Coconut source)
    def __hash__(self):  #190 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #190 (line in Coconut source)
    if not TYPE_CHECKING:  #190 (line in Coconut source)
        interface: int  #190 (line in Coconut source)
        host: HostAddress6  #190 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #190 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #190 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #190 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #190 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #190 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (interface, host,) = _coconut.data_field_getters(2)  #190 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #190 (line in Coconut source)

    def __show__(self) -> str:  #195 (line in Coconut source)
        return (f"IPv6PktInfo {self.interface} {_tuple(hostAddress6ToTuple(self.host))}")  #196 (line in Coconut source)


    @staticmethod  #199 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #200 (line in Coconut source)
        return CmsgIdIPv6PktInfo  #200 (line in Coconut source)


    def __encodeCmsg__(self) -> bytes:  #202 (line in Coconut source)
        return pack(">4I", *self.host) + pack(  #202 (line in Coconut source)
            "i", self.interface)  #203 (line in Coconut source)


    @staticmethod  #206 (line in Coconut source)
    @_coconut_tco  #207 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[IPv6PktInfo]:  #207 (line in Coconut source)
        if len(bs) >= 20:  #210 (line in Coconut source)
            return _coconut_tail_call_of((Just))(IPv6PktInfo(*unpack_from("i", bs, 16), unpack_from(">4I", bs)))  #209 (line in Coconut source)
        return nothing  #211 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('interface', 'host'))  #208 (line in Coconut source)

def _tuple(xs: _coconut.typing.Sequence[int]) -> str:  #215 (line in Coconut source)
    return "(" + ",".join(map(str, xs)) + ")"  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_tuple)  #215 (line in Coconut source)


class Fds(_coconut.NamedTuple("Fds", [("fds", '_coconut.typing.Sequence[int]')])):  #218 (line in Coconut source)
    """
    -- file descriptors ([Fd] in Haskell)
    """  #221 (line in Coconut source)
    __slots__ = ()  #218 (line in Coconut source)
    _coconut_is_data = True  #218 (line in Coconut source)
    __match_args__ = ('fds',)  #218 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #218 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #218 (line in Coconut source)
    def __eq__(self, other):  #218 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #218 (line in Coconut source)
    def __hash__(self):  #218 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #218 (line in Coconut source)
    if not TYPE_CHECKING:  #218 (line in Coconut source)
        fds: _coconut.typing.Sequence[int]  #218 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #218 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #218 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #218 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #218 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #218 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (fds,) = _coconut.data_field_getters(1)  #218 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #218 (line in Coconut source)

    @staticmethod  #222 (line in Coconut source)
    def __controlMessageId__() -> CmsgId:  #223 (line in Coconut source)
        return CmsgIdFds  #223 (line in Coconut source)


    @_coconut_tco  #225 (line in Coconut source)
    def __encodeCmsg__(self) -> bytes:  #225 (line in Coconut source)
        return _coconut_tail_call_of(array("i", self.fds).tobytes)()  #225 (line in Coconut source)


    @staticmethod  #227 (line in Coconut source)
    @_coconut_tco  #228 (line in Coconut source)
    def __decodeCmsg__(bs: bytes, /) -> Maybe[Fds]:  #228 (line in Coconut source)
        return _coconut_tail_call_of(Just)(Fds(list(array("i", bs[:len(bs) - len(bs) % array("i").itemsize]))))  #229 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('fds',))  #229 (line in Coconut source)

@_coconut_tco  #232 (line in Coconut source)
def controlMessageId(tp: type[ControlMessage]) -> CmsgId:  #232 (line in Coconut source)
    """
    controlMessageId :: ControlMessage a => CmsgId
    -- the kind of a type of control messages
    """  #236 (line in Coconut source)
    return _coconut_tail_call_of(tp.__controlMessageId__)()  #237 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(controlMessageId)  #232 (line in Coconut source)


def encodeCmsg(message: ControlMessage) -> Cmsg:  #240 (line in Coconut source)
    """
    encodeCmsg :: ControlMessage a => a -> Cmsg
    """  #243 (line in Coconut source)
    return Cmsg(message.__controlMessageId__(), message.__encodeCmsg__())  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeCmsg)  #240 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", bound='ControlMessage', infer_variance=True)  #247 (line in Coconut source)

@_coconut_tco  #251 (line in Coconut source)
def decodeCmsg(tp: type[_coconut_typevar_A_0], message: Cmsg) -> Maybe[_coconut_typevar_A_0]:  #247 (line in Coconut source)
    """
    decodeCmsg :: ControlMessage a => Cmsg -> Maybe a
    -- a message as that type, unless it's of another
    """  #251 (line in Coconut source)
    if message.cmsgId == tp.__controlMessageId__():  #254 (line in Coconut source)
        return _coconut_tail_call_of(tp.__decodeCmsg__)(message.cmsgData)  #253 (line in Coconut source)
    return nothing  #255 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodeCmsg)  #247 (line in Coconut source)


__all__ = [  #259 (line in Coconut source)
    "CmsgId",  #260 (line in Coconut source)
    "UnsupportedCmsgId",  #261 (line in Coconut source)
    "CmsgIdIPv4TTL",  #262 (line in Coconut source)
    "CmsgIdIPv6HopLimit",  #263 (line in Coconut source)
    "CmsgIdIPv4TOS",  #264 (line in Coconut source)
    "CmsgIdIPv6TClass",  #265 (line in Coconut source)
    "CmsgIdIPv4PktInfo",  #266 (line in Coconut source)
    "CmsgIdIPv6PktInfo",  #267 (line in Coconut source)
    "CmsgIdFds",  #268 (line in Coconut source)
    "Cmsg",  #269 (line in Coconut source)
    "lookupCmsg",  #270 (line in Coconut source)
    "filterCmsg",  #271 (line in Coconut source)
    "ControlMessage",  #272 (line in Coconut source)
    "IPv4TTL",  #273 (line in Coconut source)
    "IPv6HopLimit",  #274 (line in Coconut source)
    "IPv4TOS",  #275 (line in Coconut source)
    "IPv6TClass",  #276 (line in Coconut source)
    "IPv4PktInfo",  #277 (line in Coconut source)
    "IPv6PktInfo",  #278 (line in Coconut source)
    "Fds",  #279 (line in Coconut source)
    "controlMessageId",  #280 (line in Coconut source)
    "encodeCmsg",  #281 (line in Coconut source)
    "decodeCmsg"]  #282 (line in Coconut source)
