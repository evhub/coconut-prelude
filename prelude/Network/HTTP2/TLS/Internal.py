#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8df5c3bf

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/HTTP2/TLS/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP2.TLS.Internal: what reads and writes TLS connections, for
HTTP/2 or for anything else.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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



import socket as _socket  #6 (line in Coconut source)
import ssl as _ssl  #7 (line in Coconut source)
if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

import prelude.base.http1 as _H  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.io import unIO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Nothing  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import Unit  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #13 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #13 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #13 (line in Coconut source)
from prelude.Data.IORef import atomicModifyIORef  #14 (line in Coconut source)
from prelude.Data.IORef import newIORef  #14 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import Config  #15 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import HTTP2Error  #15 (line in Coconut source)
from prelude.Network.Socket import Socket  #16 (line in Coconut source)
from prelude.Network.Socket.Syscall import getPeerName  #17 (line in Coconut source)
from prelude.Network.Socket.Syscall import getSocketName  #17 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #18 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrInet  #18 (line in Coconut source)


#: type PortNumber = Int
if TYPE_CHECKING:  #22 (line in Coconut source)
    PortNumber = _coconut.TypeAliasType("PortNumber", 'int')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    PortNumber = _coconut_type_alias('PortNumber', 'int', _coconut.globals())  #22 (line in Coconut source)


NEVER: STM[T.Any] = STM.__empty__()  #24 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #24 (line in Coconut source)


class HandshakeFailed(HTTP2Error):  #27 (line in Coconut source)
    """HandshakeFailed :: TLSError -> TLSException"""  #28 (line in Coconut source)

    def __init__(self, why: str):  #30 (line in Coconut source)
        super().__init__(why)  #31 (line in Coconut source)
        self.why = why  # NOQA (an exception is a class)  #32 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception is a class)  #32 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception is a class)  #32 (line in Coconut source)

class GivenUp(HTTP2Error):  #35 (line in Coconut source)
    """What was to be given up on has been."""  #36 (line in Coconut source)


class IOBackend(_coconut.NamedTuple("IOBackend", [("send", '_coconut.typing.Callable[[bytes], IO[Unit]]'), ("sendWith", '_coconut.typing.Callable[[bytes, STM[T.Any]], IO[Either[T.Any, Unit]]]'), ("sendMany", '_coconut.typing.Callable[[_coconut.typing.Iterable[bytes]], IO[Unit]]'), ("sendManyWith", '_coconut.typing.Callable[[_coconut.typing.Iterable[bytes], STM[T.Any]], IO[Either[T.Any, Unit]]]'), ("recv", 'IO[bytes]'), ("recvWith", '_coconut.typing.Callable[[STM[T.Any]], IO[Either[T.Any, bytes]]]'), ("requestSock", 'Socket'), ("mySockAddr", 'SockAddr'), ("peerSockAddr", 'SockAddr')])):  #39 (line in Coconut source)
    """
    data IOBackend = IOBackend {
        send :: ByteString -> IO (),
        sendWith :: ByteString -> STM g -> IO (Either g ()),
        sendMany :: [ByteString] -> IO (),
        sendManyWith :: [ByteString] -> STM g -> IO (Either g ()),
        recv :: IO ByteString,                     -- b"" at the end
        recvWith :: STM g -> IO (Either g ByteString),
        requestSock :: Socket,
        mySockAddr :: SockAddr,
        peerSockAddr :: SockAddr
    }
    -- how to talk on a connection. Each "With" stops, with what the STM
    --  gives, once that doesn't retry any more
    """  #64 (line in Coconut source)


    __slots__ = ()  #39 (line in Coconut source)
    _coconut_is_data = True  #39 (line in Coconut source)
    __match_args__ = ('send', 'sendWith', 'sendMany', 'sendManyWith', 'recv', 'recvWith', 'requestSock', 'mySockAddr', 'peerSockAddr')  #39 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #39 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #39 (line in Coconut source)
    def __eq__(self, other):  #39 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #39 (line in Coconut source)
    def __hash__(self):  #39 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #39 (line in Coconut source)
    if not TYPE_CHECKING:  #39 (line in Coconut source)
        send: _coconut.typing.Callable[[bytes], IO[Unit]]  #39 (line in Coconut source)
        sendWith: _coconut.typing.Callable[[bytes, STM[T.Any]], IO[Either[T.Any, Unit]]]  #39 (line in Coconut source)
        sendMany: _coconut.typing.Callable[[_coconut.typing.Iterable[bytes]], IO[Unit]]  #39 (line in Coconut source)
        sendManyWith: _coconut.typing.Callable[[_coconut.typing.Iterable[bytes], STM[T.Any]], IO[Either[T.Any, Unit]]]  #39 (line in Coconut source)
        recv: IO[bytes]  #39 (line in Coconut source)
        recvWith: _coconut.typing.Callable[[STM[T.Any]], IO[Either[T.Any, bytes]]]  #39 (line in Coconut source)
        requestSock: Socket  #39 (line in Coconut source)
        mySockAddr: SockAddr  #39 (line in Coconut source)
        peerSockAddr: SockAddr  #39 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #39 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #39 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #39 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #39 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #39 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (send, sendWith, sendMany, sendManyWith, recv, recvWith, requestSock, mySockAddr, peerSockAddr,) = _coconut.data_field_getters(9)  #39 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #39 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('send', 'sendWith', 'sendMany', 'sendManyWith', 'recv', 'recvWith', 'requestSock', 'mySockAddr', 'peerSockAddr'))  #39 (line in Coconut source)

@_coconut_tco  #67 (line in Coconut source)
def _fired(giveUp: STM[T.Any]) -> Maybe[T.Any]:  #67 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(atomically(  #67 (line in Coconut source)
        (orElse)(giveUp.__fmap__(Just), STM.__pure__(nothing))))  #68 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fired)  #67 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #73 (line in Coconut source)
def _unless(giveUp: STM[T.Any], operation: _coconut.typing.Callable[[_coconut.typing.Callable[[], bool]], _coconut_typevar_A_0]) -> Either[T.Any, _coconut_typevar_A_0]:  #72 (line in Coconut source)
    """An operation that's told whether it has been given up on."""  #73 (line in Coconut source)
    gave: T.List[T.Any] = []  #74 (line in Coconut source)

    def is_given_up() -> bool:  #76 (line in Coconut source)
        _coconut_case_match_to_0 = _fired(giveUp)  #77 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #78 (line in Coconut source)
        if TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #78 (line in Coconut source)
            _coconut_match_set_name_why = _coconut.unmatched  #78 (line in Coconut source)
            why = _coconut.unmatched  #78 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #78 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #78 (line in Coconut source)
            if _coconut_match_temp_0 is not None:  #78 (line in Coconut source)
                _coconut_match_set_name_why = _coconut_match_temp_0[0]  #78 (line in Coconut source)
                _coconut_case_match_check_0 = True  #78 (line in Coconut source)
        if _coconut_case_match_check_0:  #78 (line in Coconut source)
            why = _coconut_match_set_name_why  #78 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            gave.append(why)  # NOQA (what the operation stops for)  #79 (line in Coconut source)
            return True  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #81 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #81 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #81 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
                return False  #82 (line in Coconut source)

        if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #77 (line in Coconut source)
                    _coconut.match_already_handled()  #77 (line in Coconut source)
                else:  #77 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #77 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #77 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(is_given_up, None, lambda: {"bool": lambda: bool})  #76 (line in Coconut source)


    try:  #84 (line in Coconut source)
        return Right(operation(is_given_up))  #85 (line in Coconut source)
    except _H.GivenUp:  #86 (line in Coconut source)
        return _coconut_tail_call_of(Left)(gave[0] if gave else ())  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unless)  #72 (line in Coconut source)


def _addressed(sock: Socket) -> (_coconut.typing.Tuple[SockAddr, SockAddr]):  #90 (line in Coconut source)
    """This side's address, and the other one's."""  #91 (line in Coconut source)
    try:  #92 (line in Coconut source)
        return (unIO(getSocketName(sock)), unIO(getPeerName(sock)))  #93 (line in Coconut source)
    except OSError:  #94 (line in Coconut source)
        return (SockAddrInet(0, 0), SockAddrInet(0, 0))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_addressed)  #90 (line in Coconut source)


def _send_at_once(sock: Socket) -> None:  #98 (line in Coconut source)
    """Without waiting for what was sent to arrive before sending a bit more."""  #99 (line in Coconut source)
    try:  #100 (line in Coconut source)
        sock.sock.setsockopt(_socket.IPPROTO_TCP, _socket.TCP_NODELAY, 1)  #101 (line in Coconut source)
    except OSError:  #102 (line in Coconut source)
        pass  # (it's not TCP, or it's already closed)  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_at_once)  #98 (line in Coconut source)


class Talker():  #106 (line in Coconut source)
    """
    A connection over TCP, or over TLS, whose handshake is yet to come. A
    timeout is in seconds, and 0 is for none; it starts again with each thing
    that's sent, and with each that's received if it's longer than `slowloris`.
    """  #111 (line in Coconut source)

    def __init__(  #113 (line in Coconut source)
        self,  #114 (line in Coconut source)
        sock: Socket,  #115 (line in Coconut source)
        context: _coconut.typing.Optional[_ssl.SSLContext],  #116 (line in Coconut source)
        timeout: int,  #117 (line in Coconut source)
        slowloris: int=0,  #118 (line in Coconut source)
        options: T.Mapping[str, T.Any]=_coconut_frozendict()):  #119 (line in Coconut source)
        _send_at_once(sock)  #121 (line in Coconut source)
        self.sock = sock  # NOQA (it's a class for its connection)  #122 (line in Coconut source)
        self.addresses = _addressed(sock)  # NOQA (as above)  #123 (line in Coconut source)
        self.timeout = timeout  # NOQA (as above)  #124 (line in Coconut source)
        self.slowloris = slowloris  # NOQA (as above)  #125 (line in Coconut source)
        self.isSecure = context is not None  # NOQA (as above)  #126 (line in Coconut source)
        self.connection = _H.Connection(sock.sock if context is None else context.wrap_socket(sock.sock, do_handshake_on_connect=False, **options))  # NOQA (as above)  #127 (line in Coconut source)
        self.restart()  #132 (line in Coconut source)


    @_coconut_tco  #134 (line in Coconut source)
    def restart(self) -> None:  #134 (line in Coconut source)
        return _coconut_tail_call_of(self.connection.set_timeout)(  #134 (line in Coconut source)
            self.timeout if self.timeout > 0 else None)  #135 (line in Coconut source)


    @_coconut_tco  #138 (line in Coconut source)
    def handshake(self, giveUp: STM[T.Any]) -> Either[T.Any, None]:  #138 (line in Coconut source)
        def shake(is_given_up: _coconut.typing.Callable[[], bool]) -> None:  #139 (line in Coconut source)
            self.connection.is_read_given_up = is_given_up  # NOQA (its state)  #140 (line in Coconut source)
            self.connection.handshake()  #141 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(shake, None, lambda: {"_coconut": lambda: _coconut, "bool": lambda: bool})  #139 (line in Coconut source)


        if self.isSecure:  #143 (line in Coconut source)
            return _coconut_tail_call_of(_unless)(giveUp, shake)  #143 (line in Coconut source)
        return _coconut_tail_call_of(Right)(None)  #143 (line in Coconut source)


    def requireH2(self) -> None:  #145 (line in Coconut source)
        """An exception if it wasn't agreed on that this is HTTP/2."""  #146 (line in Coconut source)
        if self.isSecure and self.connection.sock.selected_alpn_protocol() != "h2":  #147 (line in Coconut source)
            raise HandshakeFailed("the other side doesn't speak HTTP/2")  #148 (line in Coconut source)


    @_coconut_tco  #150 (line in Coconut source)
    def config(self, before: bytes=b"") -> Config:  #150 (line in Coconut source)
        """For HTTP/2, which has timeouts of its own."""  #151 (line in Coconut source)
        self.connection.set_timeout(None)  #152 (line in Coconut source)
        return _coconut_tail_call_of(configOf(self.connection, self.timeout * 1000000, before)._replace)(  #153 (line in Coconut source)
            confMySockAddr=self.addresses[0], confPeerSockAddr=self.addresses[1])  #154 (line in Coconut source)


    def _received(self, is_given_up: _coconut.typing.Callable[[], bool]) -> bytes:  #157 (line in Coconut source)
        self.connection.is_read_given_up = is_given_up  # NOQA (its state)  #158 (line in Coconut source)
        piece = self.connection.reader.read1(16384)  #159 (line in Coconut source)
        if len(piece) > self.slowloris:  #160 (line in Coconut source)
            self.restart()  #161 (line in Coconut source)
        return piece  #162 (line in Coconut source)


    def _sent(self, data: bytes, is_given_up: _coconut.typing.Callable[[], bool]) -> Unit:  #164 (line in Coconut source)
        self.connection.send_unless(data, is_given_up)  #165 (line in Coconut source)
        self.restart()  #166 (line in Coconut source)
        return ()  #167 (line in Coconut source)


    def backend(self) -> IOBackend:  #169 (line in Coconut source)
        self.connection.share()  #170 (line in Coconut source)

        @_coconut_tco  #172 (line in Coconut source)
        def sendWith(data: bytes, giveUp: STM[T.Any]) -> IO[Either[T.Any, Unit]]:  #172 (line in Coconut source)
            return _coconut_tail_call_of(IO)(  #172 (line in Coconut source)
                lambda: _unless(giveUp, _coconut_partial(self._sent, data)))  #173 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendWith, None, lambda: {"bytes": lambda: bytes, "STM": lambda: STM, "T": lambda: T, "IO": lambda: IO, "Either": lambda: Either, "Unit": lambda: Unit})  #172 (line in Coconut source)


        @_coconut_tco  #176 (line in Coconut source)
        def recvWith(giveUp: STM[T.Any]) -> IO[Either[T.Any, bytes]]:  #176 (line in Coconut source)
            return _coconut_tail_call_of(IO)(  #176 (line in Coconut source)
                lambda: _unless(giveUp, self._received))  #177 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvWith, None, lambda: {"STM": lambda: STM, "T": lambda: T, "IO": lambda: IO, "Either": lambda: Either, "bytes": lambda: bytes})  #176 (line in Coconut source)


        @_coconut_tco  #180 (line in Coconut source)
        def send(data: bytes) -> IO[Unit]:  #180 (line in Coconut source)
            return _coconut_tail_call_of(sendWith(data, NEVER).__fmap__)(lambda _done: ())  #180 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(send, None, lambda: {"bytes": lambda: bytes, "IO": lambda: IO, "Unit": lambda: Unit})  #180 (line in Coconut source)


        return IOBackend(  #181 (line in Coconut source)
            send,  #182 (line in Coconut source)
            sendWith,  #183 (line in Coconut source)
            lambda pieces: send(b"".join(pieces)),  #184 (line in Coconut source)
            lambda pieces, giveUp: sendWith(b"".join(pieces), giveUp),  #185 (line in Coconut source)
            recvWith(NEVER).__fmap__(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x"))),  #186 (line in Coconut source)
            recvWith,  #187 (line in Coconut source)
            self.sock,  #188 (line in Coconut source)
            self.addresses[0],  #189 (line in Coconut source)
            self.addresses[1])  #190 (line in Coconut source)


    @_coconut_tco  #193 (line in Coconut source)
    def close(self) -> None:  #193 (line in Coconut source)
        return _coconut_tail_call_of(self.connection.close)()  #193 (line in Coconut source)


    @_coconut_tco  #195 (line in Coconut source)
    def finish(self) -> None:  #195 (line in Coconut source)
        return _coconut_tail_call_of(self.connection.finish)()  #195 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #195 (line in Coconut source)

@_coconut_tco  #198 (line in Coconut source)
def configOf(connection: _H.Connection, timeout: int, before: bytes=b"") -> Config:  #198 (line in Coconut source)
    """
    What HTTP/2 needs of a connection, of which the first bytes may have been
    read before. The timeout is in microseconds.
    """  #202 (line in Coconut source)
    connection.share()  #203 (line in Coconut source)
    left = unIO(newIORef(before))  #204 (line in Coconut source)

    def read(n: int, is_given_up: _coconut.typing.Callable[[], bool]) -> bytes:  #206 (line in Coconut source)
        first = unIO(atomicModifyIORef(left, lambda data: (data[n:], data[:n])))  #207 (line in Coconut source)
        rest = n - len(first)  #208 (line in Coconut source)
        return first + (connection.read_unless(rest, is_given_up) if rest else b"")  #209 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(read, None, lambda: {"int": lambda: int, "_coconut": lambda: _coconut, "bool": lambda: bool, "bytes": lambda: bytes})  #206 (line in Coconut source)


    @_coconut_tco  #211 (line in Coconut source)
    def readWith(n: int, giveUp: STM[T.Any]) -> IO[Either[T.Any, bytes]]:  #211 (line in Coconut source)
        return _coconut_tail_call_of(IO)(  #211 (line in Coconut source)
            lambda: _unless(giveUp, _coconut_partial(read, n)))  #212 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(readWith, None, lambda: {"int": lambda: int, "STM": lambda: STM, "T": lambda: T, "IO": lambda: IO, "Either": lambda: Either, "bytes": lambda: bytes})  #211 (line in Coconut source)


    @_coconut_tco  #215 (line in Coconut source)
    def sendWith(data: bytes, giveUp: STM[T.Any]) -> IO[Either[T.Any, Unit]]:  #215 (line in Coconut source)
        return _coconut_tail_call_of(IO)(  #215 (line in Coconut source)
            lambda: _unless(  #216 (line in Coconut source)
                giveUp, lambda is_given_up: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := connection.send_unless(data, is_given_up)) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := connection.send_unless(data, is_given_up)) is None else __coconut_none_coalesce_0__)))  #217 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendWith, None, lambda: {"bytes": lambda: bytes, "STM": lambda: STM, "T": lambda: T, "IO": lambda: IO, "Either": lambda: Either, "Unit": lambda: Unit})  #215 (line in Coconut source)


    return _coconut_tail_call_of(Config)(  #221 (line in Coconut source)
        lambda data: sendWith(data, NEVER).__fmap__(lambda _done: ()),  #222 (line in Coconut source)
        lambda n: readWith(n, NEVER).__fmap__(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x"))),  #223 (line in Coconut source)
        Just(sendWith),  #224 (line in Coconut source)
        Just(readWith),  #225 (line in Coconut source)
        confTimeout=timeout)  #226 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(configOf)  #198 (line in Coconut source)


__all__ = [  #230 (line in Coconut source)
    "configOf",  #231 (line in Coconut source)
    "GivenUp",  #232 (line in Coconut source)
    "HandshakeFailed",  #233 (line in Coconut source)
    "IOBackend",  #234 (line in Coconut source)
    "NEVER",  #235 (line in Coconut source)
    "PortNumber",  #236 (line in Coconut source)
    "Talker"]  #237 (line in Coconut source)
