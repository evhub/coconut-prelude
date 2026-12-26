#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb299e40b

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../prelude-source/tests/test_socket.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.Socket (the network package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



import os  #3 (line in Coconut source)
import socket as _socket  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Nothing  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import pure  #8 (line in Coconut source)
from prelude import seqM  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.io import IO  #10 (line in Coconut source)
from prelude.base.io import unIO  #10 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #13 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #13 (line in Coconut source)
from prelude.Control.Exception import bracket  #14 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Monad.STM import check  #15 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #15 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #23 (line in Coconut source)
from prelude.Network.Socket import AF_INET6  #23 (line in Coconut source)
from prelude.Network.Socket import AF_UNIX  #23 (line in Coconut source)
from prelude.Network.Socket import AI_ADDRCONFIG  #23 (line in Coconut source)
from prelude.Network.Socket import AI_NUMERICHOST  #23 (line in Coconut source)
from prelude.Network.Socket import AI_NUMERICSERV  #23 (line in Coconut source)
from prelude.Network.Socket import AI_PASSIVE  #23 (line in Coconut source)
from prelude.Network.Socket import AcceptConn  #23 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #23 (line in Coconut source)
from prelude.Network.Socket import Broadcast  #23 (line in Coconut source)
from prelude.Network.Socket import Cmsg  #23 (line in Coconut source)
from prelude.Network.Socket import CmsgIdFds  #23 (line in Coconut source)
from prelude.Network.Socket import CmsgIdIPv4PktInfo  #23 (line in Coconut source)
from prelude.Network.Socket import CmsgIdIPv4TTL  #23 (line in Coconut source)
from prelude.Network.Socket import Datagram  #23 (line in Coconut source)
from prelude.Network.Socket import Fds  #23 (line in Coconut source)
from prelude.Network.Socket import GeneralFamily  #23 (line in Coconut source)
from prelude.Network.Socket import IPv4PktInfo  #23 (line in Coconut source)
from prelude.Network.Socket import IPv4TTL  #23 (line in Coconut source)
from prelude.Network.Socket import IPv6PktInfo  #23 (line in Coconut source)
from prelude.Network.Socket import IPv6TClass  #23 (line in Coconut source)
from prelude.Network.Socket import Linger  #23 (line in Coconut source)
from prelude.Network.Socket import MSG_PEEK  #23 (line in Coconut source)
from prelude.Network.Socket import MSG_TRUNC  #23 (line in Coconut source)
from prelude.Network.Socket import MulticastGroup  #23 (line in Coconut source)
from prelude.Network.Socket import NI_NUMERICHOST  #23 (line in Coconut source)
from prelude.Network.Socket import NI_NUMERICSERV  #23 (line in Coconut source)
from prelude.Network.Socket import NoDelay  #23 (line in Coconut source)
from prelude.Network.Socket import RecvIPv4PktInfo  #23 (line in Coconut source)
from prelude.Network.Socket import RecvIPv4TTL  #23 (line in Coconut source)
from prelude.Network.Socket import RecvTimeOut  #23 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #23 (line in Coconut source)
from prelude.Network.Socket import SeqPacket  #23 (line in Coconut source)
from prelude.Network.Socket import ShutdownSend  #23 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #23 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #23 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet6  #23 (line in Coconut source)
from prelude.Network.Socket import SockAddrUnix  #23 (line in Coconut source)
from prelude.Network.Socket import SockOpt  #23 (line in Coconut source)
from prelude.Network.Socket import Socket  #23 (line in Coconut source)
from prelude.Network.Socket import SocketTimeout  #23 (line in Coconut source)
from prelude.Network.Socket import Stream  #23 (line in Coconut source)
from prelude.Network.Socket import StructLinger  #23 (line in Coconut source)
from prelude.Network.Socket import UnsupportedFamily  #23 (line in Coconut source)
from prelude.Network.Socket import UnsupportedSocketOption  #23 (line in Coconut source)
from prelude.Network.Socket import accept  #23 (line in Coconut source)
from prelude.Network.Socket import acceptWith  #23 (line in Coconut source)
from prelude.Network.Socket import addrInfoFlagImplemented  #23 (line in Coconut source)
from prelude.Network.Socket import bind  #23 (line in Coconut source)
from prelude.Network.Socket import close  #23 (line in Coconut source)
from prelude.Network.Socket import connect  #23 (line in Coconut source)
from prelude.Network.Socket import connectWith  #23 (line in Coconut source)
from prelude.Network.Socket import decodeCmsg  #23 (line in Coconut source)
from prelude.Network.Socket import defaultHints  #23 (line in Coconut source)
from prelude.Network.Socket import defaultProtocol  #23 (line in Coconut source)
from prelude.Network.Socket import encodeCmsg  #23 (line in Coconut source)
from prelude.Network.Socket import fdSocket  #23 (line in Coconut source)
from prelude.Network.Socket import filterCmsg  #23 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #23 (line in Coconut source)
from prelude.Network.Socket import getNameInfo  #23 (line in Coconut source)
from prelude.Network.Socket import getPeerCredential  #23 (line in Coconut source)
from prelude.Network.Socket import getPeerName  #23 (line in Coconut source)
from prelude.Network.Socket import getSockOpt  #23 (line in Coconut source)
from prelude.Network.Socket import getSocketName  #23 (line in Coconut source)
from prelude.Network.Socket import getSocketOption  #23 (line in Coconut source)
from prelude.Network.Socket import getSocketType  #23 (line in Coconut source)
from prelude.Network.Socket import gracefulClose  #23 (line in Coconut source)
from prelude.Network.Socket import hostAddress6ToTuple  #23 (line in Coconut source)
from prelude.Network.Socket import hostAddressToTuple  #23 (line in Coconut source)
from prelude.Network.Socket import ifIndexToName  #23 (line in Coconut source)
from prelude.Network.Socket import ifNameToIndex  #23 (line in Coconut source)
from prelude.Network.Socket import isClosedSocketError  #23 (line in Coconut source)
from prelude.Network.Socket import isPortUnreachableError  #23 (line in Coconut source)
from prelude.Network.Socket import isSupportedFamily  #23 (line in Coconut source)
from prelude.Network.Socket import isSupportedSocketOption  #23 (line in Coconut source)
from prelude.Network.Socket import listen  #23 (line in Coconut source)
from prelude.Network.Socket import lookupCmsg  #23 (line in Coconut source)
from prelude.Network.Socket import openSocket  #23 (line in Coconut source)
from prelude.Network.Socket import packFamily  #23 (line in Coconut source)
from prelude.Network.Socket import recvFd  #23 (line in Coconut source)
from prelude.Network.Socket import sendFd  #23 (line in Coconut source)
from prelude.Network.Socket import setSockOpt  #23 (line in Coconut source)
from prelude.Network.Socket import setSocketOption  #23 (line in Coconut source)
from prelude.Network.Socket import shutdown  #23 (line in Coconut source)
from prelude.Network.Socket import socket  #23 (line in Coconut source)
from prelude.Network.Socket import socketPair  #23 (line in Coconut source)
from prelude.Network.Socket import socketPort  #23 (line in Coconut source)
from prelude.Network.Socket import socketPortSafe  #23 (line in Coconut source)
from prelude.Network.Socket import socketToHandle  #23 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress  #23 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress6  #23 (line in Coconut source)
from prelude.Network.Socket import unpackFamily  #23 (line in Coconut source)
from prelude.Network.Socket import whenSupported  #23 (line in Coconut source)
from prelude.Network.Socket import withFdSocket  #23 (line in Coconut source)
from prelude.Network.Socket.ByteString import getContents  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFrom  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFromWith  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvMsg  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvWith  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import send  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAll  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAllTo  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAllWith  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendMany  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendManyWithFds  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendMsg  #119 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendTo  #119 (line in Coconut source)
from prelude.System.IO import ReadWriteMode  #135 (line in Coconut source)
from prelude.System.IO import hClose  #135 (line in Coconut source)
from prelude.System.IO import hFlush  #135 (line in Coconut source)
from prelude.System.IO import hGetLine  #135 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #135 (line in Coconut source)
from prelude.System.Timeout import timeout  #136 (line in Coconut source)
from prelude.tests.helpers import raised  #137 (line in Coconut source)

localhost = tupleToHostAddress((127, 0, 0, 1))  #139 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #142 (line in Coconut source)

@_coconut_tco  #143 (line in Coconut source)
def with_pair(func: _coconut.typing.Callable[[Socket, Socket], IO[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #142 (line in Coconut source)
    """The result of an action with two sockets that are connected to each other."""  #143 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((seqM)(close(a), close(b))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #147 (line in Coconut source)
    else:  #144 (line in Coconut source)
        @_coconut_tco  #144 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #144 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #144 (line in Coconut source)
                a = _coconut_sentinel  #144 (line in Coconut source)
                b = _coconut_sentinel  #144 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #144 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #144 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #144 (line in Coconut source)
            if _coconut_match_kwargs:  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            a = _coconut_match_set_name_a  #144 (line in Coconut source)
            b = _coconut_match_set_name_b  #144 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #144 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(close(a), close(b))  #147 (line in Coconut source)

    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(a, b)) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #148 (line in Coconut source)
    else:  #144 (line in Coconut source)
        @_coconut_tco  #144 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #144 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #144 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #144 (line in Coconut source)
                a = _coconut_sentinel  #144 (line in Coconut source)
                b = _coconut_sentinel  #144 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #148 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #144 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #144 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #144 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[1]  #144 (line in Coconut source)
            if _coconut_match_kwargs:  #144 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #144 (line in Coconut source)
            a = _coconut_match_set_name_a  #144 (line in Coconut source)
            b = _coconut_match_set_name_b  #144 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #144 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
            return _coconut_tail_call_of(func)(a, b)  #148 (line in Coconut source)

    return _coconut_tail_call_of(unIO)(  #144 (line in Coconut source)
        bracket(  #145 (line in Coconut source)
            socketPair(AF_UNIX, Stream, defaultProtocol),  #146 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((seqM)(close(a), close(b))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #147 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(func(a, b)) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_pair)  #142 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #153 (line in Coconut source)

@_coconut_tco  #154 (line in Coconut source)
def with_listener(func: _coconut.typing.Callable[[Socket, SockAddr], IO[_coconut_typevar_A_1]]) -> _coconut_typevar_A_1:  #153 (line in Coconut source)
    @do  #154 (line in Coconut source)
    async def listener() -> IO[Socket]:  #155 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #156 (line in Coconut source)
        await setSocketOption(s, ReuseAddr, 1)  #157 (line in Coconut source)
        await bind(s, SockAddrInet(0, localhost))  #158 (line in Coconut source)
        await listen(s, 5)  #159 (line in Coconut source)
        return pure(s)  #160 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(listener, None, lambda: {"IO": lambda: IO, "Socket": lambda: Socket})  #154 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(  #162 (line in Coconut source)
        bracket(  #163 (line in Coconut source)
            listener(),  #164 (line in Coconut source)
            close,  #165 (line in Coconut source)
            lambda s: getSocketName(s).__bind__(lambda address: func(s, address))))  #166 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_listener)  #153 (line in Coconut source)


def test_names() -> None:  #171 (line in Coconut source)
    assert (  #172 (line in Coconut source)
        show(AF_INET) == "AF_INET"  #173 (line in Coconut source)
        and show(GeneralFamily(12345)) == "GeneralFamily 12345")  #174 (line in Coconut source)
    assert unpackFamily(packFamily(AF_INET6)) == AF_INET6 and not isSupportedFamily(  #176 (line in Coconut source)
        UnsupportedFamily)  #177 (line in Coconut source)
    assert show(Stream) == "Stream" and show(SeqPacket) == "SeqPacket"  #179 (line in Coconut source)
    assert show(NoDelay) == "NoDelay" and show(SockOpt(77, 88)) == "SockOpt 77 88"  #180 (line in Coconut source)
    assert show(CmsgIdIPv4TTL) == "CmsgIdIPv4TTL" and show(CmsgIdFds) == "CmsgIdFds"  #181 (line in Coconut source)
    assert (  #182 (line in Coconut source)
        show(AddrInfo([AI_PASSIVE(),]))  #183 (line in Coconut source)
        == "AddrInfo [AI_PASSIVE] AF_UNSPEC NoSocketType 0 0.0.0.0:0 Nothing")  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #171 (line in Coconut source)


def test_addresses() -> None:  #188 (line in Coconut source)
    assert hostAddressToTuple(localhost) == (127, 0, 0, 1)  #189 (line in Coconut source)
    parts = (0xfe80, 0, 0, 0, 0, 0, 0xab, 1)  #190 (line in Coconut source)
    assert hostAddress6ToTuple(tupleToHostAddress6(parts)) == parts  #191 (line in Coconut source)
    assert show(SockAddrInet(80, localhost)) == "127.0.0.1:80"  #192 (line in Coconut source)
    assert show(SockAddrInet6(80, 0, tupleToHostAddress6(parts), 0)) == "[fe80::ab:1]:80"  #193 (line in Coconut source)
    assert show(SockAddrUnix("/tmp/s")) == "/tmp/s"  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_addresses)  #188 (line in Coconut source)


def test_looking_up() -> None:  #197 (line in Coconut source)
    hints = defaultHints._replace(  #198 (line in Coconut source)
        addrFlags=[AI_NUMERICHOST(), AI_NUMERICSERV()], addrSocketType=Stream)  #199 (line in Coconut source)
    found = unIO(getAddrInfo(Just(hints), Just("127.0.0.1"), Just("80")))  #201 (line in Coconut source)
    assert [(a.addrFamily, a.addrSocketType, a.addrAddress) for a in found] == [  #202 (line in Coconut source)
        (AF_INET, Stream, SockAddrInet(80, localhost)),]  #203 (line in Coconut source)
    six = unIO(getAddrInfo(Just(hints), Just("::1"), Just("80")))  #205 (line in Coconut source)
    assert show(six[0].addrAddress) == "[::1]:80"  #206 (line in Coconut source)
    assert (  #207 (line in Coconut source)
        (isinstance)(  #209 (line in Coconut source)
        raised(lambda: unIO(getAddrInfo(Just(hints), Just("not a number"), nothing))),  #208 (line in Coconut source)
        OSError))  #209 (line in Coconut source)
    numeric = [NI_NUMERICHOST(), NI_NUMERICSERV()]  #211 (line in Coconut source)
    assert unIO(getNameInfo(numeric, True, True, found[0].addrAddress)) == (  #212 (line in Coconut source)
        Just("127.0.0.1"), Just("80"))  #213 (line in Coconut source)
    assert unIO(getNameInfo(numeric, False, True, found[0].addrAddress)) == (  #215 (line in Coconut source)
        nothing, Just("80"))  #216 (line in Coconut source)
    assert addrInfoFlagImplemented(AI_ADDRCONFIG())  #218 (line in Coconut source)
    assert unIO(ifNameToIndex("no such one")) == nothing  #219 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(ifNameToIndex("lo"))  #220 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #221 (line in Coconut source)
    if TYPE_CHECKING:  #221 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #221 (line in Coconut source)
        _coconut_match_set_name_index = _coconut_sentinel  #221 (line in Coconut source)
        index = _coconut_sentinel  #221 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #221 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #221 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #221 (line in Coconut source)
            _coconut_match_set_name_index = _coconut_match_temp_2[0]  #221 (line in Coconut source)
            _coconut_case_match_check_0 = True  #221 (line in Coconut source)
    if _coconut_case_match_check_0:  #221 (line in Coconut source)
        index = _coconut_match_set_name_index  #221 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #221 (line in Coconut source)
        assert unIO(ifIndexToName(index)) == Just("lo")  #222 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #223 (line in Coconut source)
        if TYPE_CHECKING:  #223 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #223 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #223 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #223 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #223 (line in Coconut source)
                _coconut_case_match_check_0 = True  #223 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #223 (line in Coconut source)
            pass  #224 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #220 (line in Coconut source)
        if TYPE_CHECKING:  #220 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #220 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #220 (line in Coconut source)
                _coconut.match_already_handled()  #220 (line in Coconut source)
            else:  #220 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #220 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_looking_up)  #197 (line in Coconut source)


def test_connections() -> None:  #227 (line in Coconut source)
    @do  #228 (line in Coconut source)
    async def talk(listener: Socket, address: SockAddr) -> IO[(_coconut.typing.Tuple[bytes, bytes, bool])]:  #229 (line in Coconut source)
        @do  #230 (line in Coconut source)
        async def server() -> IO[(_coconut.typing.Tuple[bytes, SockAddr])]:  #231 (line in Coconut source)
            s, peer = await accept(listener)  #232 (line in Coconut source)
            message = await getContents(s)  #233 (line in Coconut source)
            await sendMany(s, [message.upper(), b"!"])  #234 (line in Coconut source)
            await gracefulClose(s, 1000)  #235 (line in Coconut source)
            return pure((message, peer))  #236 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"IO": lambda: IO, "_coconut": lambda: _coconut, "bytes": lambda: bytes, "SockAddr": lambda: SockAddr})  #230 (line in Coconut source)


        @do  #238 (line in Coconut source)
        async def client() -> IO[(_coconut.typing.Tuple[bytes, SockAddr])]:  #239 (line in Coconut source)
            s = await socket(AF_INET, Stream, defaultProtocol)  #240 (line in Coconut source)
            await connect(s, address)  #241 (line in Coconut source)
            name = await getSocketName(s)  #242 (line in Coconut source)
            assert await getPeerName(s) == address  #243 (line in Coconut source)
            await sendAll(s, b"hello " * 100000)  #244 (line in Coconut source)
            await shutdown(s, ShutdownSend())  #245 (line in Coconut source)
            answer = await getContents(s)  #246 (line in Coconut source)
            await close(s)  #247 (line in Coconut source)
            return pure((answer, name))  #248 (line in Coconut source)


        if not TYPE_CHECKING: _coconut_lazy_annotate_def(client, None, lambda: {"IO": lambda: IO, "_coconut": lambda: _coconut, "bytes": lambda: bytes, "SockAddr": lambda: SockAddr})  #238 (line in Coconut source)


        (received, peer), (answer, name) = await concurrently(server(), client())  #250 (line in Coconut source)
        return pure((received, answer, peer == name))  #251 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"Socket": lambda: Socket, "SockAddr": lambda: SockAddr, "IO": lambda: IO, "_coconut": lambda: _coconut, "bytes": lambda: bytes, "bool": lambda: bool})  #228 (line in Coconut source)


    received, answer, same = with_listener(talk)  #253 (line in Coconut source)
    assert received == b"hello " * 100000 and answer == received.upper() + b"!" and same  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_connections)  #227 (line in Coconut source)


def test_refused(tmp_path) -> None:  #257 (line in Coconut source)
    @do  #258 (line in Coconut source)
    async def port_of_none() -> IO[int]:  #259 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #260 (line in Coconut source)
        await bind(s, SockAddrInet(0, localhost))  #261 (line in Coconut source)
        port = await socketPort(s)  #262 (line in Coconut source)
        await close(s)  #263 (line in Coconut source)
        return pure(port)  #264 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(port_of_none, None, lambda: {"IO": lambda: IO, "int": lambda: int})  #258 (line in Coconut source)


    nobody = SockAddrInet(unIO(port_of_none()), localhost)  #266 (line in Coconut source)
    s = unIO(socket(AF_INET, Stream, defaultProtocol))  #267 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(connect(s, nobody))), ConnectionRefusedError)  #268 (line in Coconut source)
    unIO(close(s))  #269 (line in Coconut source)
    unIO(close(s))  #270 (line in Coconut source)
    err = raised(lambda: unIO(recv(s, 1)))  #271 (line in Coconut source)
    assert (isinstance)(err, OSError) and isClosedSocketError(err)  #272 (line in Coconut source)
    # a datagram's sender finds out later
    d = unIO(socket(AF_INET, Datagram, defaultProtocol))  #274 (line in Coconut source)
    unIO(connect(d, nobody))  #275 (line in Coconut source)
    unIO(send(d, b"anyone?"))  #276 (line in Coconut source)
    refused = raised(lambda: unIO(recv(d, 10)))  #277 (line in Coconut source)
    assert (isinstance)(refused, OSError) and isPortUnreachableError(refused)  #278 (line in Coconut source)
    unIO(close(d))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_refused)  #257 (line in Coconut source)


def test_unix_sockets(tmp_path) -> None:  #282 (line in Coconut source)
    path = str(tmp_path / "s")  #283 (line in Coconut source)

    @do  #285 (line in Coconut source)
    async def once() -> IO[Unit]:  #286 (line in Coconut source)
        server = await socket(AF_UNIX, Stream, defaultProtocol)  #287 (line in Coconut source)
        # (the second time, the file's still there, but nothing uses it)
        await bind(server, SockAddrUnix(path))  #289 (line in Coconut source)
        await listen(server, 1)  #290 (line in Coconut source)
        assert await getSocketName(server) == SockAddrUnix(path)  #291 (line in Coconut source)
        assert await socketPortSafe(server) == nothing  #292 (line in Coconut source)
        client = await socket(AF_UNIX, Stream, defaultProtocol)  #293 (line in Coconut source)
        await connect(client, SockAddrUnix(path))  #294 (line in Coconut source)
        s, _ = await accept(server)  #295 (line in Coconut source)
        assert await getPeerCredential(s) == (  #296 (line in Coconut source)
            Just(os.getpid()), Just(os.getuid()), Just(os.getgid()))  #297 (line in Coconut source)
        other = await socket(AF_UNIX, Stream, defaultProtocol)  #299 (line in Coconut source)
        assert (isinstance)(raised(lambda: unIO(bind(other, SockAddrUnix(path)))), OSError)  #300 (line in Coconut source)
        await close(other)  #301 (line in Coconut source)
        await close(s)  #302 (line in Coconut source)
        await close(client)  #303 (line in Coconut source)
        return close(server)  #304 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(once, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #285 (line in Coconut source)


    unIO(once())  #306 (line in Coconut source)
    unIO(once())  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unix_sockets)  #282 (line in Coconut source)


def test_datagrams() -> None:  #310 (line in Coconut source)
    @do  #311 (line in Coconut source)
    async def talk() -> IO[Unit]:  #312 (line in Coconut source)
        a = await socket(AF_INET, Datagram, defaultProtocol)  #313 (line in Coconut source)
        b = await socket(AF_INET, Datagram, defaultProtocol)  #314 (line in Coconut source)
        await bind(a, SockAddrInet(0, localhost))  #315 (line in Coconut source)
        await bind(b, SockAddrInet(0, localhost))  #316 (line in Coconut source)
        to_a, to_b = await getSocketName(a), await getSocketName(b)  #317 (line in Coconut source)
        await sendTo(a, b"one", to_b)  #318 (line in Coconut source)
        await sendAllTo(a, b"two", to_b)  #319 (line in Coconut source)
        assert await recvFrom(b, 100) == (b"one", to_a)  #320 (line in Coconut source)
        assert await recvFrom(b, 2) == (b"tw", to_a)  #321 (line in Coconut source)
        # with what each came with
        await setSocketOption(b, RecvIPv4TTL, 1)  #323 (line in Coconut source)
        await setSocketOption(b, RecvIPv4PktInfo, 1)  #324 (line in Coconut source)
        await sendMsg(a, to_b, [b"thr", b"ee"], [])  #325 (line in Coconut source)
        address, peeked, _, _ = await recvMsg(b, 100, 256, MSG_PEEK)  #326 (line in Coconut source)
        assert (address, peeked) == (to_a, b"three")  #327 (line in Coconut source)
        _, some, messages, flags = await recvMsg(b, 3, 256)  #328 (line in Coconut source)
        assert some == b"thr" and flags.bits & MSG_TRUNC.bits  #329 (line in Coconut source)
        _coconut_case_match_to_1 = lookupCmsg(CmsgIdIPv4TTL, messages)  #330 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #331 (line in Coconut source)
        if TYPE_CHECKING:  #331 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #331 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_sentinel  #331 (line in Coconut source)
            found = _coconut_sentinel  #331 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #331 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #331 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #331 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_4[0]  #331 (line in Coconut source)
                _coconut_case_match_check_1 = True  #331 (line in Coconut source)
        if _coconut_case_match_check_1:  #331 (line in Coconut source)
            found = _coconut_match_set_name_found  #331 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #331 (line in Coconut source)
            assert decodeCmsg(IPv4TTL, found) == Just(  #332 (line in Coconut source)
                IPv4TTL(  #333 (line in Coconut source)
                    await getSocketOption(  #334 (line in Coconut source)
                        a, SockOpt(_socket.IPPROTO_IP, _socket.IP_TTL))))  #335 (line in Coconut source)
            assert decodeCmsg(IPv4PktInfo, found) == nothing  #339 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #340 (line in Coconut source)
            if TYPE_CHECKING:  #340 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #340 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #340 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #340 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #340 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #340 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #340 (line in Coconut source)
                assert False, messages  #341 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #330 (line in Coconut source)
            if TYPE_CHECKING:  #330 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #330 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #330 (line in Coconut source)
                    _coconut.match_already_handled()  #330 (line in Coconut source)
                else:  #330 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #330 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #330 (line in Coconut source)

        assert [decodeCmsg(IPv4PktInfo, m).__fmap__(lambda i: i.host) for m in filterCmsg(CmsgIdIPv4PktInfo, messages)] == [  #342 (line in Coconut source)
            Just(localhost),]  #343 (line in Coconut source)
        await close(a)  #345 (line in Coconut source)
        return close(b)  #346 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"IO": lambda: IO, "Unit": lambda: Unit})  #311 (line in Coconut source)


    unIO(talk())  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_datagrams)  #310 (line in Coconut source)


def test_control_messages() -> None:  #351 (line in Coconut source)
    for_all = [  #352 (line in Coconut source)
        IPv4TTL(3),  #353 (line in Coconut source)
        IPv6TClass(7),  #354 (line in Coconut source)
        IPv4PktInfo(1, localhost, localhost),  #355 (line in Coconut source)
        IPv6PktInfo(2, (1, 2, 3, 4)),  #356 (line in Coconut source)
        Fds([1, 2])]  #357 (line in Coconut source)
    assert [decodeCmsg(type(m), encodeCmsg(m)) for m in for_all] == list(  #359 (line in Coconut source)
        map(Just, for_all))  #360 (line in Coconut source)
    assert decodeCmsg(IPv4TTL, Cmsg(CmsgIdIPv4TTL, b"")) == nothing  #362 (line in Coconut source)
    assert (  #363 (line in Coconut source)
        show(IPv4PktInfo(1, localhost, localhost))  #364 (line in Coconut source)
        == "IPv4PktInfo 1 (127,0,0,1) (127,0,0,1)")  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_control_messages)  #351 (line in Coconut source)


def test_file_descriptors(tmp_path) -> None:  #369 (line in Coconut source)
    @do  #370 (line in Coconut source)
    async def pass_on(a: Socket, b: Socket) -> IO[(_coconut.typing.Tuple[str, int])]:  #371 (line in Coconut source)
        with (tmp_path / "x").open("w+") as file:  #372 (line in Coconut source)
            file.write("hello")  #373 (line in Coconut source)
            file.flush()  #374 (line in Coconut source)
            await sendFd(a, file.fileno())  #375 (line in Coconut source)
        fd = await recvFd(b)  #376 (line in Coconut source)
        text = os.pread(fd, 100, 0).decode()  #377 (line in Coconut source)
        os.close(fd)  #378 (line in Coconut source)
        await sendAll(a, b"nothing")  #379 (line in Coconut source)
        return pure((text, await recvFd(b)))  #380 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(pass_on, None, lambda: {"Socket": lambda: Socket, "IO": lambda: IO, "_coconut": lambda: _coconut, "str": lambda: str, "int": lambda: int})  #370 (line in Coconut source)


    assert with_pair(pass_on) == ("hello", -1)  #382 (line in Coconut source)
    assert (  #383 (line in Coconut source)
        with_pair(lambda a, b: (seqM)(sendManyWithFds(a, [b"x", b"y"], []), recv(b, 10)))  #384 (line in Coconut source)
        == b"xy")  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_file_descriptors)  #369 (line in Coconut source)


def test_options() -> None:  #389 (line in Coconut source)
    s = unIO(socket(AF_INET, Stream, defaultProtocol))  #390 (line in Coconut source)
    unIO(setSocketOption(s, NoDelay, 1))  #391 (line in Coconut source)
    assert unIO(getSocketOption(s, NoDelay)) != 0  #392 (line in Coconut source)
    unIO(setSocketOption(s, Linger, 5))  #393 (line in Coconut source)
    assert (  #394 (line in Coconut source)
        unIO(getSocketOption(s, Linger)) == 5  #395 (line in Coconut source)
        and unIO(getSockOpt(StructLinger, s, Linger)) == StructLinger(1, 5))  #396 (line in Coconut source)
    unIO(setSockOpt(s, Linger, StructLinger(0, 5)))  #398 (line in Coconut source)
    assert unIO(getSocketOption(s, Linger)) == 0  #399 (line in Coconut source)
    unIO(setSocketOption(s, RecvTimeOut, 1500000))  #400 (line in Coconut source)
    assert unIO(getSockOpt(SocketTimeout, s, RecvTimeOut)) == SocketTimeout(1500000)  #401 (line in Coconut source)
    assert unIO(getSocketType(s)) == Stream and unIO(getSocketOption(s, AcceptConn)) == 0  #402 (line in Coconut source)
    assert isSupportedSocketOption(Broadcast) and not isSupportedSocketOption(  #403 (line in Coconut source)
        UnsupportedSocketOption)  #404 (line in Coconut source)
    assert unIO(whenSupported(UnsupportedSocketOption, IO(lambda: 1 / 0))) == ()  #406 (line in Coconut source)
    assert unIO(withFdSocket(s, lambda fd: pure(fd >= 0)))  #407 (line in Coconut source)
    unIO(close(s))  #408 (line in Coconut source)
    assert unIO(fdSocket(s)) == -1  #409 (line in Coconut source)
    assert MulticastGroup(localhost).interface == 0  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #389 (line in Coconut source)


def test_interrupting() -> None:  #413 (line in Coconut source)
    assert with_pair(lambda a, b: timeout(50000, recv(a, 1))) == nothing  #414 (line in Coconut source)
    assert with_listener(lambda s, _: timeout(50000, accept(s))) == nothing  #415 (line in Coconut source)
    # until what's been sent and not received takes up all of the room there is
    assert (  #417 (line in Coconut source)
        with_pair(lambda a, b: timeout(100000, sendAll(a, bytes(50000000)))) == nothing)  #418 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interrupting)  #413 (line in Coconut source)


def test_giving_up() -> None:  #422 (line in Coconut source)
    @do  #423 (line in Coconut source)
    async def give_up(a: Socket, b: Socket) -> IO[Unit]:  #424 (line in Coconut source)
        stopping = await newTVarIO(False)  #425 (line in Coconut source)
        told: STM[Unit] = readTVar(stopping).__bind__(check)  #426 (line in Coconut source)
        await sendAll(b, b"x")  #427 (line in Coconut source)
        assert await recvWith(a, 10, told) == Right(b"x")  #428 (line in Coconut source)
        waiting = await async_(recvWith(a, 10, told))  #429 (line in Coconut source)
        await threadDelay(20000)  #430 (line in Coconut source)
        await atomically(writeTVar(stopping, True))  #431 (line in Coconut source)
        assert await wait(waiting) == Left(())  #432 (line in Coconut source)
        assert await sendAllWith(a, b"y", told) == Left(())  #433 (line in Coconut source)
        assert await recvFromWith(a, 1, told) == Left(())  #434 (line in Coconut source)
        assert await acceptWith(a, told) == Left(())  #435 (line in Coconut source)
        return pure(())  #436 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(give_up, None, lambda: {"Socket": lambda: Socket, "IO": lambda: IO, "Unit": lambda: Unit})  #423 (line in Coconut source)


    assert with_pair(give_up) == ()  #438 (line in Coconut source)

    @do  #440 (line in Coconut source)
    async def connecting(listener: Socket, address: SockAddr) -> IO[Unit]:  #441 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #442 (line in Coconut source)
        assert await connectWith(s, address, STM.__empty__()) == Right(())  #443 (line in Coconut source)
        await close(s)  #444 (line in Coconut source)
        assert (isinstance)((await acceptWith(listener, STM.__empty__())), Right)  #445 (line in Coconut source)
        return pure(())  #446 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(connecting, None, lambda: {"Socket": lambda: Socket, "SockAddr": lambda: SockAddr, "IO": lambda: IO, "Unit": lambda: Unit})  #440 (line in Coconut source)


    assert with_listener(connecting) == ()  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_giving_up)  #422 (line in Coconut source)


def test_handles() -> None:  #451 (line in Coconut source)
    @do  #452 (line in Coconut source)
    async def lines(a: Socket, b: Socket) -> IO[(_coconut.typing.Tuple[str, str])]:  #453 (line in Coconut source)
        h, k = (  #454 (line in Coconut source)
            await socketToHandle(a, ReadWriteMode()),  #455 (line in Coconut source)
            await socketToHandle(b, ReadWriteMode()))  #456 (line in Coconut source)
        await hPutStrLn(h, "caf\xe9")  #458 (line in Coconut source)
        await hFlush(h)  #459 (line in Coconut source)
        first = await hGetLine(k)  #460 (line in Coconut source)
        await hPutStrLn(k, "and back")  #461 (line in Coconut source)
        await hClose(k)  #462 (line in Coconut source)
        second = await hGetLine(h)  #463 (line in Coconut source)
        await hClose(h)  #464 (line in Coconut source)
        return pure((first, second))  #465 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(lines, None, lambda: {"Socket": lambda: Socket, "IO": lambda: IO, "_coconut": lambda: _coconut, "str": lambda: str})  #452 (line in Coconut source)


    assert with_pair(lines) == ("caf\xe9", "and back")  #467 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_handles)  #451 (line in Coconut source)


def test_opening() -> None:  #470 (line in Coconut source)
    @do  #471 (line in Coconut source)
    async def opened() -> IO[Socket]:  #472 (line in Coconut source)
        infos = await getAddrInfo(  #473 (line in Coconut source)
            Just(AddrInfo(addrSocketType=Stream)), Just("127.0.0.1"), Just("0"))  #474 (line in Coconut source)
        return openSocket(infos[0])  #476 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(opened, None, lambda: {"IO": lambda: IO, "Socket": lambda: Socket})  #471 (line in Coconut source)


    s = unIO(opened())  #478 (line in Coconut source)
    assert unIO(getSocketType(s)) == Stream and show(s).startswith("<socket: ")  #479 (line in Coconut source)
    unIO(close(s))  #480 (line in Coconut source)
    with pytest.raises(OSError, match="Protocol|supported|Invalid"):  #481 (line in Coconut source)
        unIO(socket(AF_INET, Stream, 12345))  #482 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_opening)  #470 (line in Coconut source)
