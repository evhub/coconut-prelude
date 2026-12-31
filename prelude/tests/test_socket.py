#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1d10a0e3

# Compiled with Coconut version 3.4.0-post_dev120
# This file was compiled from ../../prelude-source/tests/test_socket.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.Socket (the network package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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



import os  #3 (line in Coconut source)
import socket as _socket  #4 (line in Coconut source)
import sys  #5 (line in Coconut source)
import tempfile  #6 (line in Coconut source)

import pytest  #8 (line in Coconut source)

from prelude import Just  #10 (line in Coconut source)
from prelude import Left  #10 (line in Coconut source)
from prelude import Nothing  #10 (line in Coconut source)
from prelude import Right  #10 (line in Coconut source)
from prelude import nothing  #10 (line in Coconut source)
from prelude import pure  #10 (line in Coconut source)
from prelude import seqM  #10 (line in Coconut source)
from prelude import show  #10 (line in Coconut source)
from prelude.base.do_notation import do  #11 (line in Coconut source)
from prelude.base.io import IO  #12 (line in Coconut source)
from prelude.base.io import unIO  #12 (line in Coconut source)
from prelude.base.types import Unit  #13 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #14 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import concurrently  #15 (line in Coconut source)
from prelude.Control.Concurrent.Async import wait  #15 (line in Coconut source)
from prelude.Control.Exception import bracket  #16 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #17 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #17 (line in Coconut source)
from prelude.Control.Monad.STM import check  #17 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #17 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #17 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #17 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #25 (line in Coconut source)
from prelude.Network.Socket import AF_INET6  #25 (line in Coconut source)
from prelude.Network.Socket import AF_UNIX  #25 (line in Coconut source)
from prelude.Network.Socket import AI_ADDRCONFIG  #25 (line in Coconut source)
from prelude.Network.Socket import AI_NUMERICHOST  #25 (line in Coconut source)
from prelude.Network.Socket import AI_NUMERICSERV  #25 (line in Coconut source)
from prelude.Network.Socket import AI_PASSIVE  #25 (line in Coconut source)
from prelude.Network.Socket import AcceptConn  #25 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #25 (line in Coconut source)
from prelude.Network.Socket import Broadcast  #25 (line in Coconut source)
from prelude.Network.Socket import Cmsg  #25 (line in Coconut source)
from prelude.Network.Socket import CmsgIdFds  #25 (line in Coconut source)
from prelude.Network.Socket import CmsgIdIPv4PktInfo  #25 (line in Coconut source)
from prelude.Network.Socket import CmsgIdIPv4TTL  #25 (line in Coconut source)
from prelude.Network.Socket import Datagram  #25 (line in Coconut source)
from prelude.Network.Socket import Fds  #25 (line in Coconut source)
from prelude.Network.Socket import GeneralFamily  #25 (line in Coconut source)
from prelude.Network.Socket import IPv4PktInfo  #25 (line in Coconut source)
from prelude.Network.Socket import IPv4TTL  #25 (line in Coconut source)
from prelude.Network.Socket import IPv6PktInfo  #25 (line in Coconut source)
from prelude.Network.Socket import IPv6TClass  #25 (line in Coconut source)
from prelude.Network.Socket import Linger  #25 (line in Coconut source)
from prelude.Network.Socket import MSG_PEEK  #25 (line in Coconut source)
from prelude.Network.Socket import MSG_TRUNC  #25 (line in Coconut source)
from prelude.Network.Socket import MulticastGroup  #25 (line in Coconut source)
from prelude.Network.Socket import NI_NUMERICHOST  #25 (line in Coconut source)
from prelude.Network.Socket import NI_NUMERICSERV  #25 (line in Coconut source)
from prelude.Network.Socket import NoDelay  #25 (line in Coconut source)
from prelude.Network.Socket import RecvIPv4PktInfo  #25 (line in Coconut source)
from prelude.Network.Socket import RecvIPv4TTL  #25 (line in Coconut source)
from prelude.Network.Socket import RecvTimeOut  #25 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #25 (line in Coconut source)
from prelude.Network.Socket import SeqPacket  #25 (line in Coconut source)
from prelude.Network.Socket import ShutdownSend  #25 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #25 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #25 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet6  #25 (line in Coconut source)
from prelude.Network.Socket import SockAddrUnix  #25 (line in Coconut source)
from prelude.Network.Socket import SockOpt  #25 (line in Coconut source)
from prelude.Network.Socket import Socket  #25 (line in Coconut source)
from prelude.Network.Socket import SocketTimeout  #25 (line in Coconut source)
from prelude.Network.Socket import Stream  #25 (line in Coconut source)
from prelude.Network.Socket import StructLinger  #25 (line in Coconut source)
from prelude.Network.Socket import UnsupportedFamily  #25 (line in Coconut source)
from prelude.Network.Socket import UnsupportedSocketOption  #25 (line in Coconut source)
from prelude.Network.Socket import accept  #25 (line in Coconut source)
from prelude.Network.Socket import acceptWith  #25 (line in Coconut source)
from prelude.Network.Socket import addrInfoFlagImplemented  #25 (line in Coconut source)
from prelude.Network.Socket import bind  #25 (line in Coconut source)
from prelude.Network.Socket import close  #25 (line in Coconut source)
from prelude.Network.Socket import connect  #25 (line in Coconut source)
from prelude.Network.Socket import connectWith  #25 (line in Coconut source)
from prelude.Network.Socket import decodeCmsg  #25 (line in Coconut source)
from prelude.Network.Socket import defaultHints  #25 (line in Coconut source)
from prelude.Network.Socket import defaultProtocol  #25 (line in Coconut source)
from prelude.Network.Socket import encodeCmsg  #25 (line in Coconut source)
from prelude.Network.Socket import fdSocket  #25 (line in Coconut source)
from prelude.Network.Socket import filterCmsg  #25 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #25 (line in Coconut source)
from prelude.Network.Socket import getNameInfo  #25 (line in Coconut source)
from prelude.Network.Socket import getPeerCredential  #25 (line in Coconut source)
from prelude.Network.Socket import getPeerName  #25 (line in Coconut source)
from prelude.Network.Socket import getSockOpt  #25 (line in Coconut source)
from prelude.Network.Socket import getSocketName  #25 (line in Coconut source)
from prelude.Network.Socket import getSocketOption  #25 (line in Coconut source)
from prelude.Network.Socket import getSocketType  #25 (line in Coconut source)
from prelude.Network.Socket import gracefulClose  #25 (line in Coconut source)
from prelude.Network.Socket import hostAddress6ToTuple  #25 (line in Coconut source)
from prelude.Network.Socket import hostAddressToTuple  #25 (line in Coconut source)
from prelude.Network.Socket import ifIndexToName  #25 (line in Coconut source)
from prelude.Network.Socket import ifNameToIndex  #25 (line in Coconut source)
from prelude.Network.Socket import isClosedSocketError  #25 (line in Coconut source)
from prelude.Network.Socket import isPortUnreachableError  #25 (line in Coconut source)
from prelude.Network.Socket import isSupportedFamily  #25 (line in Coconut source)
from prelude.Network.Socket import isUnixDomainSocketAvailable  #25 (line in Coconut source)
from prelude.Network.Socket import isSupportedSocketOption  #25 (line in Coconut source)
from prelude.Network.Socket import listen  #25 (line in Coconut source)
from prelude.Network.Socket import lookupCmsg  #25 (line in Coconut source)
from prelude.Network.Socket import openSocket  #25 (line in Coconut source)
from prelude.Network.Socket import packFamily  #25 (line in Coconut source)
from prelude.Network.Socket import recvFd  #25 (line in Coconut source)
from prelude.Network.Socket import sendFd  #25 (line in Coconut source)
from prelude.Network.Socket import setSockOpt  #25 (line in Coconut source)
from prelude.Network.Socket import setSocketOption  #25 (line in Coconut source)
from prelude.Network.Socket import shutdown  #25 (line in Coconut source)
from prelude.Network.Socket import socket  #25 (line in Coconut source)
from prelude.Network.Socket import socketPair  #25 (line in Coconut source)
from prelude.Network.Socket import socketPort  #25 (line in Coconut source)
from prelude.Network.Socket import socketPortSafe  #25 (line in Coconut source)
from prelude.Network.Socket import socketToHandle  #25 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress  #25 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress6  #25 (line in Coconut source)
from prelude.Network.Socket import unpackFamily  #25 (line in Coconut source)
from prelude.Network.Socket import whenSupported  #25 (line in Coconut source)
from prelude.Network.Socket import withFdSocket  #25 (line in Coconut source)
from prelude.Network.Socket.ByteString import getContents  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFrom  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFromWith  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvMsg  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvWith  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import send  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAll  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAllTo  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAllWith  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendMany  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendManyWithFds  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendMsg  #122 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendTo  #122 (line in Coconut source)
from prelude.System.IO import ReadWriteMode  #138 (line in Coconut source)
from prelude.System.IO import hClose  #138 (line in Coconut source)
from prelude.System.IO import hFlush  #138 (line in Coconut source)
from prelude.System.IO import hGetLine  #138 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #138 (line in Coconut source)
from prelude.System.Timeout import timeout  #139 (line in Coconut source)
from prelude.tests.helpers import raised  #140 (line in Coconut source)

needs_unix_sockets = pytest.mark.skipif(  #142 (line in Coconut source)
    not isUnixDomainSocketAvailable, reason="there are no Unix sockets here")  #143 (line in Coconut source)
localhost = tupleToHostAddress((127, 0, 0, 1))  #145 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #148 (line in Coconut source)

@_coconut_tco  #149 (line in Coconut source)
def with_pair(func: _coconut.typing.Callable[[Socket, Socket], IO[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #148 (line in Coconut source)
    """The result of an action with two sockets that are connected to each other."""  #149 (line in Coconut source)
    if TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((seqM)(close(a), close(b))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #153 (line in Coconut source)
    else:  #150 (line in Coconut source)
        @_coconut_tco  #150 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #150 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #150 (line in Coconut source)
                a = _coconut_sentinel  #150 (line in Coconut source)
                b = _coconut_sentinel  #150 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #150 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #150 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #150 (line in Coconut source)
            if _coconut_match_kwargs:  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            a = _coconut_match_set_name_a  #150 (line in Coconut source)
            b = _coconut_match_set_name_b  #150 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(close(a), close(b))  #153 (line in Coconut source)

    if TYPE_CHECKING:  #150 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(a, b)) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #154 (line in Coconut source)
    else:  #150 (line in Coconut source)
        @_coconut_tco  #150 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #150 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_match_set_name_a = _coconut_sentinel  #150 (line in Coconut source)
                _coconut_match_set_name_b = _coconut_sentinel  #150 (line in Coconut source)
                a = _coconut_sentinel  #150 (line in Coconut source)
                b = _coconut_sentinel  #150 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #154 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #150 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #150 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #150 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[1]  #150 (line in Coconut source)
            if _coconut_match_kwargs:  #150 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #150 (line in Coconut source)
            a = _coconut_match_set_name_a  #150 (line in Coconut source)
            b = _coconut_match_set_name_b  #150 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
            return _coconut_tail_call_of(func)(a, b)  #154 (line in Coconut source)

    return _coconut_tail_call_of(unIO)(  #150 (line in Coconut source)
        bracket(  #151 (line in Coconut source)
            socketPair(AF_UNIX if isUnixDomainSocketAvailable else AF_INET, Stream, defaultProtocol),  #152 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((seqM)(close(a), close(b))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #153 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(func(a, b)) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))))  #154 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_pair)  #148 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #159 (line in Coconut source)

@_coconut_tco  #160 (line in Coconut source)
def with_listener(func: _coconut.typing.Callable[[Socket, SockAddr], IO[_coconut_typevar_A_1]]) -> _coconut_typevar_A_1:  #159 (line in Coconut source)
    @do  #160 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Socket": lambda: not TYPE_CHECKING and Socket})  #161 (line in Coconut source)
    async def listener() -> IO[Socket]:  #161 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #162 (line in Coconut source)
        await setSocketOption(s, ReuseAddr, 1)  #163 (line in Coconut source)
        await bind(s, SockAddrInet(0, localhost))  #164 (line in Coconut source)
        await listen(s, 5)  #165 (line in Coconut source)
        return pure(s)  #166 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(  #168 (line in Coconut source)
        bracket(  #169 (line in Coconut source)
            listener(),  #170 (line in Coconut source)
            close,  #171 (line in Coconut source)
            lambda s: getSocketName(s).__bind__(lambda address: func(s, address))))  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_listener)  #159 (line in Coconut source)


def test_names() -> None:  #177 (line in Coconut source)
    assert (  #178 (line in Coconut source)
        show(AF_INET) == "AF_INET"  #179 (line in Coconut source)
        and show(GeneralFamily(12345)) == "GeneralFamily 12345")  #180 (line in Coconut source)
    assert unpackFamily(packFamily(AF_INET6)) == AF_INET6 and not isSupportedFamily(  #182 (line in Coconut source)
        UnsupportedFamily)  #183 (line in Coconut source)
    assert show(Stream) == "Stream" and show(SeqPacket) == "SeqPacket"  #185 (line in Coconut source)
    assert show(NoDelay) == "NoDelay" and show(SockOpt(77, 88)) == "SockOpt 77 88"  #186 (line in Coconut source)
    assert show(CmsgIdIPv4TTL) == "CmsgIdIPv4TTL" and show(CmsgIdFds) == "CmsgIdFds"  #187 (line in Coconut source)
    assert (  #188 (line in Coconut source)
        show(AddrInfo([AI_PASSIVE(),]))  #189 (line in Coconut source)
        == "AddrInfo [AI_PASSIVE] AF_UNSPEC NoSocketType 0 0.0.0.0:0 Nothing")  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #177 (line in Coconut source)


def test_addresses() -> None:  #194 (line in Coconut source)
    assert hostAddressToTuple(localhost) == (127, 0, 0, 1)  #195 (line in Coconut source)
    parts = (0xfe80, 0, 0, 0, 0, 0, 0xab, 1)  #196 (line in Coconut source)
    assert hostAddress6ToTuple(tupleToHostAddress6(parts)) == parts  #197 (line in Coconut source)
    assert show(SockAddrInet(80, localhost)) == "127.0.0.1:80"  #198 (line in Coconut source)
    assert show(SockAddrInet6(80, 0, tupleToHostAddress6(parts), 0)) == "[fe80::ab:1]:80"  #199 (line in Coconut source)
    assert show(SockAddrUnix("/tmp/s")) == "/tmp/s"  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_addresses)  #194 (line in Coconut source)


def test_looking_up() -> None:  #203 (line in Coconut source)
    hints = defaultHints._replace(  #204 (line in Coconut source)
        addrFlags=[AI_NUMERICHOST(), AI_NUMERICSERV()], addrSocketType=Stream)  #205 (line in Coconut source)
    found = unIO(getAddrInfo(Just(hints), Just("127.0.0.1"), Just("80")))  #207 (line in Coconut source)
    assert [(a.addrFamily, a.addrSocketType, a.addrAddress) for a in found] == [  #208 (line in Coconut source)
        (AF_INET, Stream, SockAddrInet(80, localhost)),]  #209 (line in Coconut source)
    six = unIO(getAddrInfo(Just(hints), Just("::1"), Just("80")))  #211 (line in Coconut source)
    assert show(six[0].addrAddress) == "[::1]:80"  #212 (line in Coconut source)
    assert (  #213 (line in Coconut source)
        (isinstance)(  #215 (line in Coconut source)
        raised(lambda: unIO(getAddrInfo(Just(hints), Just("not a number"), nothing))),  #214 (line in Coconut source)
        OSError))  #215 (line in Coconut source)
    numeric = [NI_NUMERICHOST(), NI_NUMERICSERV()]  #217 (line in Coconut source)
    assert unIO(getNameInfo(numeric, True, True, found[0].addrAddress)) == (  #218 (line in Coconut source)
        Just("127.0.0.1"), Just("80"))  #219 (line in Coconut source)
    assert unIO(getNameInfo(numeric, False, True, found[0].addrAddress)) == (  #221 (line in Coconut source)
        nothing, Just("80"))  #222 (line in Coconut source)
    assert addrInfoFlagImplemented(AI_ADDRCONFIG())  #224 (line in Coconut source)
    assert unIO(ifNameToIndex("no such one")) == nothing  #225 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(ifNameToIndex("lo"))  #226 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #227 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #227 (line in Coconut source)
        _coconut_match_set_name_index = _coconut_sentinel  #227 (line in Coconut source)
        index = _coconut_sentinel  #227 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #227 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #227 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #227 (line in Coconut source)
            _coconut_match_set_name_index = _coconut_match_temp_2[0]  #227 (line in Coconut source)
            _coconut_case_match_check_0 = True  #227 (line in Coconut source)
    if _coconut_case_match_check_0:  #227 (line in Coconut source)
        index = _coconut_match_set_name_index  #227 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #227 (line in Coconut source)
        assert unIO(ifIndexToName(index)) == Just("lo")  #228 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING:  #229 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #229 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing):  #229 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #229 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #229 (line in Coconut source)
                _coconut_case_match_check_0 = True  #229 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #229 (line in Coconut source)
            pass  #230 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #226 (line in Coconut source)
        if TYPE_CHECKING:  #226 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #226 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #226 (line in Coconut source)
                _coconut.match_already_handled()  #226 (line in Coconut source)
            else:  #226 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #226 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #226 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_looking_up)  #203 (line in Coconut source)


def test_connections() -> None:  #233 (line in Coconut source)
    @do  #234 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "SockAddr": lambda: not TYPE_CHECKING and SockAddr, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bytes": lambda: not TYPE_CHECKING and bytes, "bool": lambda: not TYPE_CHECKING and bool})  #235 (line in Coconut source)
    async def talk(listener: Socket, address: SockAddr) -> IO[(_coconut.typing.Tuple[bytes, bytes, bool])]:  #235 (line in Coconut source)
        @do  #236 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bytes": lambda: not TYPE_CHECKING and bytes, "SockAddr": lambda: not TYPE_CHECKING and SockAddr})  #237 (line in Coconut source)
        async def server() -> IO[(_coconut.typing.Tuple[bytes, SockAddr])]:  #237 (line in Coconut source)
            s, peer = await accept(listener)  #238 (line in Coconut source)
            message = await getContents(s)  #239 (line in Coconut source)
            await sendMany(s, [message.upper(), b"!"])  #240 (line in Coconut source)
            await gracefulClose(s, 1000)  #241 (line in Coconut source)
            return pure((message, peer))  #242 (line in Coconut source)


        @do  #244 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bytes": lambda: not TYPE_CHECKING and bytes, "SockAddr": lambda: not TYPE_CHECKING and SockAddr})  #245 (line in Coconut source)
        async def client() -> IO[(_coconut.typing.Tuple[bytes, SockAddr])]:  #245 (line in Coconut source)
            s = await socket(AF_INET, Stream, defaultProtocol)  #246 (line in Coconut source)
            await connect(s, address)  #247 (line in Coconut source)
            name = await getSocketName(s)  #248 (line in Coconut source)
            assert await getPeerName(s) == address  #249 (line in Coconut source)
            await sendAll(s, b"hello " * 100000)  #250 (line in Coconut source)
            await shutdown(s, ShutdownSend())  #251 (line in Coconut source)
            answer = await getContents(s)  #252 (line in Coconut source)
            await close(s)  #253 (line in Coconut source)
            return pure((answer, name))  #254 (line in Coconut source)


        (received, peer), (answer, name) = await concurrently(server(), client())  #256 (line in Coconut source)
        return pure((received, answer, peer == name))  #257 (line in Coconut source)


    received, answer, same = with_listener(talk)  #259 (line in Coconut source)
    assert received == b"hello " * 100000 and answer == received.upper() + b"!" and same  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_connections)  #233 (line in Coconut source)


def test_refused(tmp_path) -> None:  #263 (line in Coconut source)
    @do  #264 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #265 (line in Coconut source)
    async def port_of_none() -> IO[int]:  #265 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #266 (line in Coconut source)
        await bind(s, SockAddrInet(0, localhost))  #267 (line in Coconut source)
        port = await socketPort(s)  #268 (line in Coconut source)
        await close(s)  #269 (line in Coconut source)
        return pure(port)  #270 (line in Coconut source)


    nobody = SockAddrInet(unIO(port_of_none()), localhost)  #272 (line in Coconut source)
    s = unIO(socket(AF_INET, Stream, defaultProtocol))  #273 (line in Coconut source)
    assert (isinstance)(raised(lambda: unIO(connect(s, nobody))), ConnectionRefusedError)  #274 (line in Coconut source)
    unIO(close(s))  #275 (line in Coconut source)
    unIO(close(s))  #276 (line in Coconut source)
    err = raised(lambda: unIO(recv(s, 1)))  #277 (line in Coconut source)
    assert (isinstance)(err, OSError) and isClosedSocketError(err)  #278 (line in Coconut source)
    # a datagram's sender finds out later
    d = unIO(socket(AF_INET, Datagram, defaultProtocol))  #280 (line in Coconut source)
    unIO(connect(d, nobody))  #281 (line in Coconut source)
    unIO(send(d, b"anyone?"))  #282 (line in Coconut source)
    refused = raised(lambda: unIO(recv(d, 10)))  #283 (line in Coconut source)
    assert (isinstance)(refused, OSError) and isPortUnreachableError(refused)  #284 (line in Coconut source)
    unIO(close(d))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_refused)  #263 (line in Coconut source)


@needs_unix_sockets  #288 (line in Coconut source)
@_coconut_lazy_annotated  #289 (line in Coconut source)
def test_short_unix_paths(tmp_path, monkeypatch) -> None:  #289 (line in Coconut source)
    # (as long as the tuples that are IP addresses)
    monkeypatch.chdir(tmp_path)  #291 (line in Coconut source)

    @do  #293 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "IO": lambda: not TYPE_CHECKING and IO, "SockAddr": lambda: not TYPE_CHECKING and SockAddr})  #294 (line in Coconut source)
    async def name_of(path: str) -> IO[SockAddr]:  #294 (line in Coconut source)
        server = await socket(AF_UNIX, Stream, defaultProtocol)  #295 (line in Coconut source)
        await bind(server, SockAddrUnix(path))  #296 (line in Coconut source)
        name = await getSocketName(server)  #297 (line in Coconut source)
        await close(server)  #298 (line in Coconut source)
        return pure(name)  #299 (line in Coconut source)


    paths = ["a", "ab", "abc", "abcd"]  #301 (line in Coconut source)
    assert [unIO(name_of(path)) for path in paths] == [*map(SockAddrUnix, paths),]  #302 (line in Coconut source)



@needs_unix_sockets  #305 (line in Coconut source)
@_coconut_lazy_annotated  #306 (line in Coconut source)
def test_unix_sockets() -> None:  #306 (line in Coconut source)
    # (pytest's own temporary directories have names that are too long for a socket on a Mac)
    with tempfile.TemporaryDirectory() as directory:  #308 (line in Coconut source)
        _use_unix_socket(os.path.join(directory, "s"))  #309 (line in Coconut source)



def _use_unix_socket(path: str) -> None:  #312 (line in Coconut source)

    @do  #314 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #315 (line in Coconut source)
    async def once() -> IO[Unit]:  #315 (line in Coconut source)
        server = await socket(AF_UNIX, Stream, defaultProtocol)  #316 (line in Coconut source)
        # (the second time, the file's still there, but nothing uses it)
        await bind(server, SockAddrUnix(path))  #318 (line in Coconut source)
        await listen(server, 1)  #319 (line in Coconut source)
        assert await getSocketName(server) == SockAddrUnix(path)  #320 (line in Coconut source)
        assert await socketPortSafe(server) == nothing  #321 (line in Coconut source)
        client = await socket(AF_UNIX, Stream, defaultProtocol)  #322 (line in Coconut source)
        await connect(client, SockAddrUnix(path))  #323 (line in Coconut source)
        s, _ = await accept(server)  #324 (line in Coconut source)
        assert await getPeerCredential(s) == (  #325 (line in Coconut source)
            (Just(os.getpid()), Just(os.getuid()), Just(os.getgid()))  #326 (line in Coconut source)
            if (hasattr)(_socket, "SO_PEERCRED")  #327 (line in Coconut source)
            else (nothing, nothing, nothing))  #328 (line in Coconut source)
        other = await socket(AF_UNIX, Stream, defaultProtocol)  #330 (line in Coconut source)
        assert (isinstance)(raised(lambda: unIO(bind(other, SockAddrUnix(path)))), OSError)  #331 (line in Coconut source)
        await close(other)  #332 (line in Coconut source)
        await close(s)  #333 (line in Coconut source)
        await close(client)  #334 (line in Coconut source)
        return close(server)  #335 (line in Coconut source)


    unIO(once())  #337 (line in Coconut source)
    unIO(once())  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_use_unix_socket)  #312 (line in Coconut source)


def test_datagrams() -> None:  #341 (line in Coconut source)
    @do  #342 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #343 (line in Coconut source)
    async def talk() -> IO[Unit]:  #343 (line in Coconut source)
        a = await socket(AF_INET, Datagram, defaultProtocol)  #344 (line in Coconut source)
        b = await socket(AF_INET, Datagram, defaultProtocol)  #345 (line in Coconut source)
        await bind(a, SockAddrInet(0, localhost))  #346 (line in Coconut source)
        await bind(b, SockAddrInet(0, localhost))  #347 (line in Coconut source)
        to_a, to_b = await getSocketName(a), await getSocketName(b)  #348 (line in Coconut source)
        await sendTo(a, b"one", to_b)  #349 (line in Coconut source)
        await sendAllTo(a, b"two", to_b)  #350 (line in Coconut source)
        assert await recvFrom(b, 100) == (b"one", to_a)  #351 (line in Coconut source)
        assert await recvFrom(b, 2) == (b"tw", to_a)  #352 (line in Coconut source)
        # with what each came with
        await setSocketOption(b, RecvIPv4TTL, 1)  #354 (line in Coconut source)
        await setSocketOption(b, RecvIPv4PktInfo, 1)  #355 (line in Coconut source)
        await sendMsg(a, to_b, [b"thr", b"ee"], [])  #356 (line in Coconut source)
        address, peeked, _, _ = await recvMsg(b, 100, 256, MSG_PEEK)  #357 (line in Coconut source)
        assert (address, peeked) == (to_a, b"three")  #358 (line in Coconut source)
        _, some, messages, flags = await recvMsg(b, 3, 256)  #359 (line in Coconut source)
        assert some == b"thr" and flags.bits & MSG_TRUNC.bits  #360 (line in Coconut source)
        _coconut_case_match_to_1 = lookupCmsg(CmsgIdIPv4TTL, messages)  #361 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #362 (line in Coconut source)
        if TYPE_CHECKING:  #362 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #362 (line in Coconut source)
            _coconut_match_set_name_found = _coconut_sentinel  #362 (line in Coconut source)
            found = _coconut_sentinel  #362 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just):  #362 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #362 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #362 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_4[0]  #362 (line in Coconut source)
                _coconut_case_match_check_1 = True  #362 (line in Coconut source)
        if _coconut_case_match_check_1:  #362 (line in Coconut source)
            found = _coconut_match_set_name_found  #362 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #362 (line in Coconut source)
            assert decodeCmsg(IPv4TTL, found) == Just(  #363 (line in Coconut source)
                IPv4TTL(  #364 (line in Coconut source)
                    await getSocketOption(  #365 (line in Coconut source)
                        a, SockOpt(_socket.IPPROTO_IP, _socket.IP_TTL))))  #366 (line in Coconut source)
            assert decodeCmsg(IPv4PktInfo, found) == nothing  #370 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #371 (line in Coconut source)
            if TYPE_CHECKING:  #371 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #371 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing):  #371 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #371 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #371 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #371 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #371 (line in Coconut source)
                assert False, messages  #372 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #361 (line in Coconut source)
            if TYPE_CHECKING:  #361 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #361 (line in Coconut source)
                    _coconut.match_already_handled()  #361 (line in Coconut source)
                else:  #361 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #361 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #361 (line in Coconut source)

        assert [decodeCmsg(IPv4PktInfo, m).__fmap__(((lambda _coconut_obj: _coconut_obj.host) if TYPE_CHECKING else _coconut.operator.attrgetter("host"))) for m in filterCmsg(CmsgIdIPv4PktInfo, messages)] == [  #373 (line in Coconut source)
            Just(localhost),]  #374 (line in Coconut source)
        await close(a)  #376 (line in Coconut source)
        return close(b)  #377 (line in Coconut source)


    unIO(talk())  #379 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_datagrams)  #341 (line in Coconut source)


def test_control_messages() -> None:  #382 (line in Coconut source)
    for_all = [  #383 (line in Coconut source)
        IPv4TTL(3),  #384 (line in Coconut source)
        IPv6TClass(7),  #385 (line in Coconut source)
        IPv4PktInfo(1, localhost, localhost),  #386 (line in Coconut source)
        IPv6PktInfo(2, (1, 2, 3, 4)),  #387 (line in Coconut source)
        Fds([1, 2])]  #388 (line in Coconut source)
    assert [decodeCmsg(type(m), encodeCmsg(m)) for m in for_all] == list(  #390 (line in Coconut source)
        map(Just, for_all))  #391 (line in Coconut source)
    assert decodeCmsg(IPv4TTL, Cmsg(CmsgIdIPv4TTL, b"")) == nothing  #393 (line in Coconut source)
    assert (  #394 (line in Coconut source)
        show(IPv4PktInfo(1, localhost, localhost))  #395 (line in Coconut source)
        == "IPv4PktInfo 1 (127,0,0,1) (127,0,0,1)")  #396 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_control_messages)  #382 (line in Coconut source)


@needs_unix_sockets  #400 (line in Coconut source)
@_coconut_lazy_annotated  #401 (line in Coconut source)
def test_file_descriptors(tmp_path) -> None:  #401 (line in Coconut source)
    @do  #402 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "str": lambda: not TYPE_CHECKING and str, "int": lambda: not TYPE_CHECKING and int})  #403 (line in Coconut source)
    async def pass_on(a: Socket, b: Socket) -> IO[(_coconut.typing.Tuple[str, int])]:  #403 (line in Coconut source)
        with (tmp_path / "x").open("w+") as file:  #404 (line in Coconut source)
            file.write("hello")  #405 (line in Coconut source)
            file.flush()  #406 (line in Coconut source)
            await sendFd(a, file.fileno())  #407 (line in Coconut source)
        fd = await recvFd(b)  #408 (line in Coconut source)
        text = os.pread(fd, 100, 0).decode()  #409 (line in Coconut source)
        os.close(fd)  #410 (line in Coconut source)
        await sendAll(a, b"nothing")  #411 (line in Coconut source)
        return pure((text, await recvFd(b)))  #412 (line in Coconut source)


    assert with_pair(pass_on) == ("hello", -1)  #414 (line in Coconut source)
    assert (  #415 (line in Coconut source)
        with_pair(lambda a, b: (seqM)(sendManyWithFds(a, [b"x", b"y"], []), recv(b, 10)))  #416 (line in Coconut source)
        == b"xy")  #417 (line in Coconut source)



def test_options() -> None:  #421 (line in Coconut source)
    s = unIO(socket(AF_INET, Stream, defaultProtocol))  #422 (line in Coconut source)
    unIO(setSocketOption(s, NoDelay, 1))  #423 (line in Coconut source)
    assert unIO(getSocketOption(s, NoDelay)) != 0  #424 (line in Coconut source)
    unIO(setSocketOption(s, Linger, 5))  #425 (line in Coconut source)
    assert (  #426 (line in Coconut source)
        unIO(getSocketOption(s, Linger)) == 5  #427 (line in Coconut source)
        and unIO(getSockOpt(StructLinger, s, Linger)) == StructLinger(1, 5))  #428 (line in Coconut source)
    unIO(setSockOpt(s, Linger, StructLinger(0, 5)))  #430 (line in Coconut source)
    assert unIO(getSocketOption(s, Linger)) == 0  #431 (line in Coconut source)
    unIO(setSocketOption(s, RecvTimeOut, 1500000))  #432 (line in Coconut source)
    assert unIO(getSockOpt(SocketTimeout, s, RecvTimeOut)) == SocketTimeout(1500000)  #433 (line in Coconut source)
    assert unIO(getSocketType(s)) == Stream  #434 (line in Coconut source)
    if sys.platform != "darwin":  #435 (line in Coconut source)
        # (which a Mac has a number for, but can't tell)
        assert unIO(getSocketOption(s, AcceptConn)) == 0  #437 (line in Coconut source)
    assert isSupportedSocketOption(Broadcast) and not isSupportedSocketOption(  #438 (line in Coconut source)
        UnsupportedSocketOption)  #439 (line in Coconut source)
    assert unIO(whenSupported(UnsupportedSocketOption, IO(lambda: 1 / 0))) == ()  #441 (line in Coconut source)
    assert unIO(withFdSocket(s, lambda fd: pure(fd >= 0)))  #442 (line in Coconut source)
    unIO(close(s))  #443 (line in Coconut source)
    assert unIO(fdSocket(s)) == -1  #444 (line in Coconut source)
    assert MulticastGroup(localhost).interface == 0  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #421 (line in Coconut source)


def test_interrupting() -> None:  #448 (line in Coconut source)
    assert with_pair(lambda a, b: timeout(50000, recv(a, 1))) == nothing  #449 (line in Coconut source)
    assert with_listener(lambda s, _: timeout(50000, accept(s))) == nothing  #450 (line in Coconut source)
    # until what's been sent and not received takes up all of the room there is
    assert (  #452 (line in Coconut source)
        with_pair(lambda a, b: timeout(100000, sendAll(a, bytes(50000000)))) == nothing)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interrupting)  #448 (line in Coconut source)


def test_giving_up() -> None:  #457 (line in Coconut source)
    @do  #458 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #459 (line in Coconut source)
    async def give_up(a: Socket, b: Socket) -> IO[Unit]:  #459 (line in Coconut source)
        stopping = await newTVarIO(False)  #460 (line in Coconut source)
        told: STM[Unit] = readTVar(stopping).__bind__(check)  #461 (line in Coconut source)
        await sendAll(b, b"x")  #462 (line in Coconut source)
        assert await recvWith(a, 10, told) == Right(b"x")  #463 (line in Coconut source)
        waiting = await async_(recvWith(a, 10, told))  #464 (line in Coconut source)
        await threadDelay(20000)  #465 (line in Coconut source)
        await atomically(writeTVar(stopping, True))  #466 (line in Coconut source)
        assert await wait(waiting) == Left(())  #467 (line in Coconut source)
        assert await sendAllWith(a, b"y", told) == Left(())  #468 (line in Coconut source)
        assert await recvFromWith(a, 1, told) == Left(())  #469 (line in Coconut source)
        assert await acceptWith(a, told) == Left(())  #470 (line in Coconut source)
        return pure(())  #471 (line in Coconut source)


    assert with_pair(give_up) == ()  #473 (line in Coconut source)

    @do  #475 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "SockAddr": lambda: not TYPE_CHECKING and SockAddr, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #476 (line in Coconut source)
    async def connecting(listener: Socket, address: SockAddr) -> IO[Unit]:  #476 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #477 (line in Coconut source)
        assert await connectWith(s, address, STM.__empty__()) == Right(())  #478 (line in Coconut source)
        await close(s)  #479 (line in Coconut source)
        assert (isinstance)((await acceptWith(listener, STM.__empty__())), Right)  #480 (line in Coconut source)
        return pure(())  #481 (line in Coconut source)


    assert with_listener(connecting) == ()  #483 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_giving_up)  #457 (line in Coconut source)


def test_handles() -> None:  #486 (line in Coconut source)
    @do  #487 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "str": lambda: not TYPE_CHECKING and str})  #488 (line in Coconut source)
    async def lines(a: Socket, b: Socket) -> IO[(_coconut.typing.Tuple[str, str])]:  #488 (line in Coconut source)
        h, k = (  #489 (line in Coconut source)
            await socketToHandle(a, ReadWriteMode()),  #490 (line in Coconut source)
            await socketToHandle(b, ReadWriteMode()))  #491 (line in Coconut source)
        await hPutStrLn(h, "caf\xe9")  #493 (line in Coconut source)
        await hFlush(h)  #494 (line in Coconut source)
        first = await hGetLine(k)  #495 (line in Coconut source)
        await hPutStrLn(k, "and back")  #496 (line in Coconut source)
        await hClose(k)  #497 (line in Coconut source)
        second = await hGetLine(h)  #498 (line in Coconut source)
        await hClose(h)  #499 (line in Coconut source)
        return pure((first, second))  #500 (line in Coconut source)


    assert with_pair(lines) == ("caf\xe9", "and back")  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_handles)  #486 (line in Coconut source)


def test_opening() -> None:  #505 (line in Coconut source)
    @do  #506 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Socket": lambda: not TYPE_CHECKING and Socket})  #507 (line in Coconut source)
    async def opened() -> IO[Socket]:  #507 (line in Coconut source)
        infos = await getAddrInfo(  #508 (line in Coconut source)
            Just(AddrInfo(addrSocketType=Stream)), Just("127.0.0.1"), Just("0"))  #509 (line in Coconut source)
        return openSocket(infos[0])  #511 (line in Coconut source)


    s = unIO(opened())  #513 (line in Coconut source)
    assert unIO(getSocketType(s)) == Stream and show(s).startswith("<socket: ")  #514 (line in Coconut source)
    unIO(close(s))  #515 (line in Coconut source)
    with pytest.raises(OSError, match="Protocol|supported|Invalid"):  #516 (line in Coconut source)
        unIO(socket(AF_INET, Stream, 12345))  #517 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_opening)  #505 (line in Coconut source)
