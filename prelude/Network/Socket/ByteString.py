#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa0047872

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Network/Socket/ByteString.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Socket.ByteString (the network package): sending and receiving bytes.

    @do
    async def echo(s: Socket) -> IO[Unit]:
        message = await recv(s, 1024)
        return sendAll(s, message) `seqM` echo(s) if message else pure(())

recv gives b"" once the other side has nothing more to send.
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



import socket as _socket  #12 (line in Coconut source)

from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.base.types import Either  #15 (line in Coconut source)
from prelude.base.types import Left  #15 (line in Coconut source)
from prelude.base.types import Right  #15 (line in Coconut source)
from prelude.base.types import Unit  #15 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #16 (line in Coconut source)
from prelude.Network.Socket.Cmsg import Cmsg  #17 (line in Coconut source)
from prelude.Network.Socket.Cmsg import CmsgId  #17 (line in Coconut source)
from prelude.Network.Socket.Cmsg import Fds  #17 (line in Coconut source)
from prelude.Network.Socket.Cmsg import encodeCmsg  #17 (line in Coconut source)
from prelude.Network.Socket.Syscall import _once_ready  #18 (line in Coconut source)
from prelude.Network.Socket.Syscall import _once_ready_with  #18 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #19 (line in Coconut source)
from prelude.Network.Socket.Types import Socket  #19 (line in Coconut source)
from prelude.Network.Socket.Types import _from_python  #19 (line in Coconut source)
from prelude.Network.Socket.Types import _to_python  #19 (line in Coconut source)


# Flags:


class MsgFlag(_coconut.NamedTuple("MsgFlag", [("bits", 'int')])):  #25 (line in Coconut source)
    """
    newtype MsgFlag = MsgFlag CInt
    -- a monoid: MSG_PEEK <> MSG_WAITALL
    """  #29 (line in Coconut source)
    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('bits',)  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        bits: int  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (bits,) = _coconut.data_field_getters(1)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)

    def __mappend__(self, other: MsgFlag) -> MsgFlag:  #30 (line in Coconut source)
        return MsgFlag(self.bits | other.bits)  #30 (line in Coconut source)


    @staticmethod  #32 (line in Coconut source)
    def __mempty__() -> MsgFlag:  #33 (line in Coconut source)
        return MsgFlag(0)  #33 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('bits',))  #33 (line in Coconut source)

def _flag(name: str) -> MsgFlag:  #36 (line in Coconut source)
    return MsgFlag(int(getattr(_socket, name, 0)))  #36 (line in Coconut source)


#: MSG_OOB :: MsgFlag
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_flag)  #36 (line in Coconut source)


MSG_OOB: MsgFlag = _flag("MSG_OOB")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
MSG_DONTROUTE: MsgFlag = _flag("MSG_DONTROUTE")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
#: MSG_PEEK :: MsgFlag
#: -- leaves what's received to be received again
MSG_PEEK: MsgFlag = _flag("MSG_PEEK")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
MSG_EOR: MsgFlag = _flag("MSG_EOR")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
#: MSG_TRUNC :: MsgFlag
#: -- given for a datagram that didn't fit
MSG_TRUNC: MsgFlag = _flag("MSG_TRUNC")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
MSG_CTRUNC: MsgFlag = _flag("MSG_CTRUNC")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
MSG_WAITALL: MsgFlag = _flag("MSG_WAITALL")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)

_NO_FLAGS = MsgFlag(0)  #52 (line in Coconut source)


# Sending:


@_coconut_tco  #58 (line in Coconut source)
def send(s: Socket, data: bytes) -> IO[int]:  #58 (line in Coconut source)
    """
    send :: Socket -> ByteString -> IO Int
    -- sends some of the bytes, and gives how many
    """  #62 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready(s, True, lambda: s.sock.send(data)))  #63 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(send)  #58 (line in Coconut source)


@_coconut_tco  #66 (line in Coconut source)
def sendAll(s: Socket, data: bytes) -> IO[Unit]:  #66 (line in Coconut source)
    """
    sendAll :: Socket -> ByteString -> IO ()
    """  #69 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _send_all(s, memoryview(data)))  #70 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendAll)  #66 (line in Coconut source)


@_coconut_tco  #73 (line in Coconut source)
def _send_all(s: Socket, data: memoryview) -> Unit:  #73 (line in Coconut source)
    if not data:  #74 (line in Coconut source)
        return ()  #75 (line in Coconut source)
    return _coconut_tail_call_of(_send_all)(s, data[_once_ready(s, True, lambda: s.sock.send(data)):])  #76 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_all)  #73 (line in Coconut source)


@_coconut_tco  #79 (line in Coconut source)
def sendTo(s: Socket, data: bytes, address: SockAddr) -> IO[int]:  #79 (line in Coconut source)
    """
    sendTo :: Socket -> ByteString -> SockAddr -> IO Int
    -- sends a datagram
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready(s, True, lambda: s.sock.sendto(data, _to_python(address))))  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendTo)  #79 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def sendAllTo(s: Socket, data: bytes, address: SockAddr) -> IO[Unit]:  #87 (line in Coconut source)
    """
    sendAllTo :: Socket -> ByteString -> SockAddr -> IO ()
    """  #90 (line in Coconut source)
    return _coconut_tail_call_of(sendTo(s, data, address).__bind__)(  #91 (line in Coconut source)
        lambda sent: sendAllTo(s, data[sent:], address) if sent < len(data) else IO.__pure__(()))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendAllTo)  #87 (line in Coconut source)


@_coconut_tco  #98 (line in Coconut source)
def sendMany(s: Socket, pieces: _coconut.typing.Iterable[bytes]) -> IO[Unit]:  #98 (line in Coconut source)
    """
    sendMany :: Socket -> [ByteString] -> IO ()
    """  #101 (line in Coconut source)
    return _coconut_tail_call_of(sendAll)(s, b"".join(pieces))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMany)  #98 (line in Coconut source)


@_coconut_tco  #105 (line in Coconut source)
def sendManyTo(s: Socket, pieces: _coconut.typing.Iterable[bytes], address: SockAddr) -> IO[Unit]:  #105 (line in Coconut source)
    """
    sendManyTo :: Socket -> [ByteString] -> SockAddr -> IO ()
    """  #108 (line in Coconut source)
    return _coconut_tail_call_of(sendAllTo)(s, b"".join(pieces), address)  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendManyTo)  #105 (line in Coconut source)


@_coconut_tco  #112 (line in Coconut source)
def sendManyWithFds(s: Socket, pieces: _coconut.typing.Iterable[bytes], fds: _coconut.typing.Sequence[int]) -> IO[Unit]:  #112 (line in Coconut source)
    """
    sendManyWithFds :: Socket -> [ByteString] -> [Fd] -> IO ()
    -- sends file descriptors as well, by a Unix socket
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _send_with_fds(s, b"".join(pieces), fds))  #117 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendManyWithFds)  #112 (line in Coconut source)


@_coconut_tco  #120 (line in Coconut source)
def _send_with_fds(s: Socket, data: bytes, fds: _coconut.typing.Sequence[int]) -> Unit:  #120 (line in Coconut source)
    sent = _once_ready(  #121 (line in Coconut source)
        s, True, lambda: s.sock.sendmsg([data,], [_as_python(encodeCmsg(Fds(fds))),]))  #122 (line in Coconut source)
    return _coconut_tail_call_of(_send_all)(s, memoryview(data)[sent:])  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_with_fds)  #120 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #127 (line in Coconut source)

@_coconut_tco  #131 (line in Coconut source)
def sendWith(s: Socket, data: bytes, giveUp: STM[_coconut_typevar_A_0]) -> IO[Either[_coconut_typevar_A_0, int]]:  #127 (line in Coconut source)
    """
    sendWith :: Socket -> ByteString -> STM a -> IO (Either a Int)
    -- send, unless giveUp stops retrying before it can
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready_with(s, True, giveUp, lambda: s.sock.send(data)))  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendWith)  #127 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #135 (line in Coconut source)

@_coconut_tco  #139 (line in Coconut source)
def sendAllWith(s: Socket, data: bytes, giveUp: STM[_coconut_typevar_A_1]) -> IO[Either[_coconut_typevar_A_1, Unit]]:  #135 (line in Coconut source)
    """
    sendAllWith :: Socket -> ByteString -> STM a -> IO (Either a ())
    -- (some of it can have been sent when it's given up on)
    """  #139 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _send_all_with(s, memoryview(data), giveUp))  #140 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendAllWith)  #135 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #143 (line in Coconut source)

@_coconut_tco  #144 (line in Coconut source)
def _send_all_with(s: Socket, data: memoryview, giveUp: STM[_coconut_typevar_A_2]) -> Either[_coconut_typevar_A_2, Unit]:  #143 (line in Coconut source)
    if not data:  #144 (line in Coconut source)
        return _coconut_tail_call_of(Right)(())  #145 (line in Coconut source)
    _coconut_case_match_to_0 = _once_ready_with(s, True, giveUp, lambda: s.sock.send(data))  #146 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #147 (line in Coconut source)
    if TYPE_CHECKING:  #147 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #147 (line in Coconut source)
        _coconut_match_set_name_x = _coconut_sentinel  #147 (line in Coconut source)
        x = _coconut_sentinel  #147 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left):  #147 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #147 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #147 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_0[0]  #147 (line in Coconut source)
            _coconut_case_match_check_0 = True  #147 (line in Coconut source)
    if _coconut_case_match_check_0:  #147 (line in Coconut source)
        x = _coconut_match_set_name_x  #147 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
        return _coconut_tail_call_of(Left)(x)  #148 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #149 (line in Coconut source)
        if TYPE_CHECKING:  #149 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #149 (line in Coconut source)
            _coconut_match_set_name_sent = _coconut_sentinel  #149 (line in Coconut source)
            sent = _coconut_sentinel  #149 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right):  #149 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #149 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #149 (line in Coconut source)
                _coconut_match_set_name_sent = _coconut_match_temp_1[0]  #149 (line in Coconut source)
                _coconut_case_match_check_0 = True  #149 (line in Coconut source)
        if _coconut_case_match_check_0:  #149 (line in Coconut source)
            sent = _coconut_match_set_name_sent  #149 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
            return _coconut_tail_call_of(_send_all_with)(s, data[sent:], giveUp)  #150 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #146 (line in Coconut source)
        if TYPE_CHECKING:  #146 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #146 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #146 (line in Coconut source)
                _coconut.match_already_handled()  #146 (line in Coconut source)
            else:  #146 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #146 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #146 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_all_with)  #143 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #156 (line in Coconut source)
def sendManyWith(s: Socket, pieces: _coconut.typing.Iterable[bytes], giveUp: STM[_coconut_typevar_A_3]) -> IO[Either[_coconut_typevar_A_3, Unit]]:  #153 (line in Coconut source)
    """
    sendManyWith :: Socket -> [ByteString] -> STM a -> IO (Either a ())
    """  #156 (line in Coconut source)
    return _coconut_tail_call_of(sendAllWith)(s, b"".join(pieces), giveUp)  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendManyWith)  #153 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #168 (line in Coconut source)
def sendToWith(  #160 (line in Coconut source)
    s: Socket,  #161 (line in Coconut source)
    data: bytes,  #162 (line in Coconut source)
    address: SockAddr,  #163 (line in Coconut source)
    giveUp: STM[_coconut_typevar_A_4]  #164 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_A_4, int]]:  #165 (line in Coconut source)
    """
    sendToWith :: Socket -> ByteString -> SockAddr -> STM a -> IO (Either a Int)
    """  #168 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #169 (line in Coconut source)
        lambda: _once_ready_with(  #170 (line in Coconut source)
            s, True, giveUp, lambda: s.sock.sendto(data, _to_python(address))))  #171 (line in Coconut source)


# Receiving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendToWith)  #160 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def recv(s: Socket, most: int) -> IO[bytes]:  #179 (line in Coconut source)
    """
    recv :: Socket -> Int -> IO ByteString
    -- what there is, up to that many bytes, waiting until there's something
    """  #183 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready(s, False, lambda: s.sock.recv(most)))  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recv)  #179 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #187 (line in Coconut source)

@_coconut_tco  #191 (line in Coconut source)
def recvWith(s: Socket, most: int, giveUp: STM[_coconut_typevar_A_5]) -> IO[Either[_coconut_typevar_A_5, bytes]]:  #187 (line in Coconut source)
    """
    recvWith :: Socket -> Int -> STM a -> IO (Either a ByteString)
    -- recv, unless giveUp stops retrying first
    """  #191 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready_with(s, False, giveUp, lambda: s.sock.recv(most)))  #192 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvWith)  #187 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def getContents(s: Socket) -> IO[bytes]:  #195 (line in Coconut source)
    """
    getContents :: Socket -> IO ByteString
    -- everything until the other side has nothing more to send (lazily, in
    --  Haskell's Network.Socket.ByteString.Lazy)
    """  #200 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: b"".join(iter(lambda: _once_ready(s, False, lambda: s.sock.recv(65536)), b"")))  #201 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getContents)  #195 (line in Coconut source)


def _received_from(s: Socket, most: int) -> (_coconut.typing.Tuple[bytes, SockAddr]):  #204 (line in Coconut source)
    data, address = s.sock.recvfrom(most)  #205 (line in Coconut source)
    # (a connection doesn't say, since it's always the same)
    return (data, _from_python(s.sock.getpeername() if address is None else address))  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_received_from)  #204 (line in Coconut source)


@_coconut_tco  #210 (line in Coconut source)
def recvFrom(s: Socket, most: int) -> IO[(_coconut.typing.Tuple[bytes, SockAddr])]:  #210 (line in Coconut source)
    """
    recvFrom :: Socket -> Int -> IO (ByteString, SockAddr)
    -- a datagram, and who it's from
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready(s, False, lambda: _received_from(s, most)))  #215 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvFrom)  #210 (line in Coconut source)


_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #218 (line in Coconut source)

@_coconut_tco  #225 (line in Coconut source)
def recvFromWith(  #218 (line in Coconut source)
    s: Socket,  #219 (line in Coconut source)
    most: int,  #220 (line in Coconut source)
    giveUp: STM[_coconut_typevar_A_6]  #221 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_A_6, (_coconut.typing.Tuple[bytes, SockAddr])]]:  #222 (line in Coconut source)
    """
    recvFromWith :: Socket -> Int -> STM a -> IO (Either a (ByteString, SockAddr))
    """  #225 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready_with(s, False, giveUp, lambda: _received_from(s, most)))  #226 (line in Coconut source)


# With control messages:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvFromWith)  #218 (line in Coconut source)


def _as_python(message: Cmsg) -> (_coconut.typing.Tuple[int, int, bytes]):  #232 (line in Coconut source)
    return (message.cmsgId.level, message.cmsgId.kind, message.cmsgData)  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_as_python)  #232 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def _send_message(  #237 (line in Coconut source)
    s: Socket,  #238 (line in Coconut source)
    address: SockAddr,  #239 (line in Coconut source)
    pieces: _coconut.typing.Sequence[bytes],  #240 (line in Coconut source)
    messages: _coconut.typing.Sequence[Cmsg],  #241 (line in Coconut source)
    flags: MsgFlag  #242 (line in Coconut source)
    ) -> int:  #243 (line in Coconut source)
    return _coconut_tail_call_of(s.sock.sendmsg)(  #244 (line in Coconut source)
        pieces, list(map(_as_python, messages)), flags.bits, _to_python(address))  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_message)  #237 (line in Coconut source)


def _receive_message(  #249 (line in Coconut source)
    s: Socket,  #250 (line in Coconut source)
    most: int,  #251 (line in Coconut source)
    most_control: int,  #252 (line in Coconut source)
    flags: MsgFlag) -> (  #253 (line in Coconut source)
    _coconut.typing.Tuple[SockAddr, bytes, _coconut.typing.Sequence[Cmsg], MsgFlag]):  #254 (line in Coconut source)
    data, messages, given, address = s.sock.recvmsg(most, most_control, flags.bits)  #255 (line in Coconut source)
    return (  #256 (line in Coconut source)
        _from_python(address or s.sock.getpeername()),  #257 (line in Coconut source)
        data,  #258 (line in Coconut source)
        [Cmsg(CmsgId(level, kind), content) for level, kind, content in messages],  #259 (line in Coconut source)
        MsgFlag(given))  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive_message)  #249 (line in Coconut source)


@_coconut_tco  #264 (line in Coconut source)
def sendMsg(  #264 (line in Coconut source)
    s: Socket,  #265 (line in Coconut source)
    address: SockAddr,  #266 (line in Coconut source)
    pieces: _coconut.typing.Sequence[bytes],  #267 (line in Coconut source)
    messages: _coconut.typing.Sequence[Cmsg],  #268 (line in Coconut source)
    flags: MsgFlag=_NO_FLAGS  #269 (line in Coconut source)
    ) -> IO[int]:  #270 (line in Coconut source)
    """
    sendMsg :: Socket -> SockAddr -> [ByteString] -> [Cmsg] -> MsgFlag -> IO Int
    -- sends a datagram with control messages
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #275 (line in Coconut source)
        lambda: _once_ready(  #276 (line in Coconut source)
            s, True, lambda: _send_message(s, address, pieces, messages, flags)))  #277 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMsg)  #264 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #282 (line in Coconut source)

@_coconut_tco  #292 (line in Coconut source)
def sendMsgWith(  #282 (line in Coconut source)
    s: Socket,  #283 (line in Coconut source)
    address: SockAddr,  #284 (line in Coconut source)
    pieces: _coconut.typing.Sequence[bytes],  #285 (line in Coconut source)
    messages: _coconut.typing.Sequence[Cmsg],  #286 (line in Coconut source)
    flags: MsgFlag,  #287 (line in Coconut source)
    giveUp: STM[_coconut_typevar_A_7]  #288 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_A_7, int]]:  #289 (line in Coconut source)
    """
    sendMsgWith :: Socket -> SockAddr -> [ByteString] -> [Cmsg] -> MsgFlag -> STM a -> IO (Either a Int)
    """  #292 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #293 (line in Coconut source)
        lambda: _once_ready_with(  #294 (line in Coconut source)
            s, True, giveUp, lambda: _send_message(s, address, pieces, messages, flags)))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendMsgWith)  #282 (line in Coconut source)


@_coconut_tco  #300 (line in Coconut source)
def recvMsg(  #300 (line in Coconut source)
    s: Socket,  #301 (line in Coconut source)
    most: int,  #302 (line in Coconut source)
    most_control: int,  #303 (line in Coconut source)
    flags: MsgFlag=_NO_FLAGS  #304 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[SockAddr, bytes, _coconut.typing.Sequence[Cmsg], MsgFlag])]:  #305 (line in Coconut source)
    """
    recvMsg :: Socket -> Int -> Int -> MsgFlag -> IO (SockAddr, ByteString, [Cmsg], MsgFlag)
    -- a datagram of up to so many bytes, with control messages of up to so many
    """  #309 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _once_ready(s, False, lambda: _receive_message(s, most, most_control, flags)))  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvMsg)  #300 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #313 (line in Coconut source)

@_coconut_tco  #322 (line in Coconut source)
def recvMsgWith(  #313 (line in Coconut source)
    s: Socket,  #314 (line in Coconut source)
    most: int,  #315 (line in Coconut source)
    most_control: int,  #316 (line in Coconut source)
    flags: MsgFlag,  #317 (line in Coconut source)
    giveUp: STM[_coconut_typevar_A_8]  #318 (line in Coconut source)
    ) -> IO[Either[_coconut_typevar_A_8, (_coconut.typing.Tuple[SockAddr, bytes, _coconut.typing.Sequence[Cmsg], MsgFlag])]]:  #319 (line in Coconut source)
    """
    recvMsgWith :: Socket -> Int -> Int -> MsgFlag -> STM a -> IO (Either a (SockAddr, ByteString, [Cmsg], MsgFlag))
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of(IO)(  #323 (line in Coconut source)
        lambda: _once_ready_with(  #324 (line in Coconut source)
            s, False, giveUp, lambda: _receive_message(s, most, most_control, flags)))  #325 (line in Coconut source)


# File descriptors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvMsgWith)  #313 (line in Coconut source)


@_coconut_tco  #333 (line in Coconut source)
def sendFd(s: Socket, fd: int) -> IO[Unit]:  #333 (line in Coconut source)
    """
    sendFd :: Socket -> CInt -> IO ()
    -- sends an open file to the process on the other side of a Unix socket
    """  #337 (line in Coconut source)
    return _coconut_tail_call_of(sendManyWithFds)(s, [b"\0",], [fd,])  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendFd)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def recvFd(s: Socket) -> IO[int]:  #341 (line in Coconut source)
    """
    recvFd :: Socket -> IO CInt
    -- a file that sendFd sent, or -1
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: _receive_fd(s))  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvFd)  #341 (line in Coconut source)


def _receive_fd(s: Socket) -> int:  #349 (line in Coconut source)
    _, messages, _, _ = _once_ready(s, False, lambda: s.sock.recvmsg(16, 32))  #350 (line in Coconut source)
    return next((  #351 (line in Coconut source)
            fd for level, kind, content in messages  #353 (line in Coconut source)
            if (level, kind) == (_socket.SOL_SOCKET, getattr(_socket, "SCM_RIGHTS", -1))  #354 (line in Coconut source)
            for fd in memoryview(content).cast("i")),  #355 (line in Coconut source)
        -1)  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_receive_fd)  #349 (line in Coconut source)


__all__ = [  #361 (line in Coconut source)
    "MsgFlag",  #362 (line in Coconut source)
    "MSG_OOB",  #363 (line in Coconut source)
    "MSG_DONTROUTE",  #364 (line in Coconut source)
    "MSG_PEEK",  #365 (line in Coconut source)
    "MSG_EOR",  #366 (line in Coconut source)
    "MSG_TRUNC",  #367 (line in Coconut source)
    "MSG_CTRUNC",  #368 (line in Coconut source)
    "MSG_WAITALL",  #369 (line in Coconut source)
    "send",  #370 (line in Coconut source)
    "sendAll",  #371 (line in Coconut source)
    "sendTo",  #372 (line in Coconut source)
    "sendAllTo",  #373 (line in Coconut source)
    "sendMany",  #374 (line in Coconut source)
    "sendManyTo",  #375 (line in Coconut source)
    "sendManyWithFds",  #376 (line in Coconut source)
    "sendWith",  #377 (line in Coconut source)
    "sendAllWith",  #378 (line in Coconut source)
    "sendManyWith",  #379 (line in Coconut source)
    "sendToWith",  #380 (line in Coconut source)
    "recv",  #381 (line in Coconut source)
    "recvWith",  #382 (line in Coconut source)
    "getContents",  #383 (line in Coconut source)
    "recvFrom",  #384 (line in Coconut source)
    "recvFromWith",  #385 (line in Coconut source)
    "sendMsg",  #386 (line in Coconut source)
    "sendMsgWith",  #387 (line in Coconut source)
    "recvMsg",  #388 (line in Coconut source)
    "recvMsgWith",  #389 (line in Coconut source)
    "sendFd",  #390 (line in Coconut source)
    "recvFd"]  #391 (line in Coconut source)
