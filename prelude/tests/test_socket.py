#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x125656fb

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_socket.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for Network.Socket (the network package)."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
from prelude.Control.Monad import forever  #17 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #18 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #18 (line in Coconut source)
from prelude.Control.Monad.STM import check  #18 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #18 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #18 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #18 (line in Coconut source)
from prelude.Network.Socket import AF_INET  #26 (line in Coconut source)
from prelude.Network.Socket import AF_INET6  #26 (line in Coconut source)
from prelude.Network.Socket import AF_UNIX  #26 (line in Coconut source)
from prelude.Network.Socket import AI_ADDRCONFIG  #26 (line in Coconut source)
from prelude.Network.Socket import AI_NUMERICHOST  #26 (line in Coconut source)
from prelude.Network.Socket import AI_NUMERICSERV  #26 (line in Coconut source)
from prelude.Network.Socket import AI_PASSIVE  #26 (line in Coconut source)
from prelude.Network.Socket import AcceptConn  #26 (line in Coconut source)
from prelude.Network.Socket import AddrInfo  #26 (line in Coconut source)
from prelude.Network.Socket import Broadcast  #26 (line in Coconut source)
from prelude.Network.Socket import Cmsg  #26 (line in Coconut source)
from prelude.Network.Socket import CmsgIdFds  #26 (line in Coconut source)
from prelude.Network.Socket import CmsgIdIPv4PktInfo  #26 (line in Coconut source)
from prelude.Network.Socket import CmsgIdIPv4TTL  #26 (line in Coconut source)
from prelude.Network.Socket import Datagram  #26 (line in Coconut source)
from prelude.Network.Socket import Fds  #26 (line in Coconut source)
from prelude.Network.Socket import GeneralFamily  #26 (line in Coconut source)
from prelude.Network.Socket import IPv4PktInfo  #26 (line in Coconut source)
from prelude.Network.Socket import IPv4TTL  #26 (line in Coconut source)
from prelude.Network.Socket import IPv6PktInfo  #26 (line in Coconut source)
from prelude.Network.Socket import IPv6TClass  #26 (line in Coconut source)
from prelude.Network.Socket import Linger  #26 (line in Coconut source)
from prelude.Network.Socket import MSG_PEEK  #26 (line in Coconut source)
from prelude.Network.Socket import MSG_TRUNC  #26 (line in Coconut source)
from prelude.Network.Socket import MulticastGroup  #26 (line in Coconut source)
from prelude.Network.Socket import NI_NUMERICHOST  #26 (line in Coconut source)
from prelude.Network.Socket import NI_NUMERICSERV  #26 (line in Coconut source)
from prelude.Network.Socket import NoDelay  #26 (line in Coconut source)
from prelude.Network.Socket import RecvIPv4PktInfo  #26 (line in Coconut source)
from prelude.Network.Socket import RecvIPv4TTL  #26 (line in Coconut source)
from prelude.Network.Socket import RecvTimeOut  #26 (line in Coconut source)
from prelude.Network.Socket import ReuseAddr  #26 (line in Coconut source)
from prelude.Network.Socket import SeqPacket  #26 (line in Coconut source)
from prelude.Network.Socket import ShutdownSend  #26 (line in Coconut source)
from prelude.Network.Socket import SockAddr  #26 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet  #26 (line in Coconut source)
from prelude.Network.Socket import SockAddrInet6  #26 (line in Coconut source)
from prelude.Network.Socket import SockAddrUnix  #26 (line in Coconut source)
from prelude.Network.Socket import SockOpt  #26 (line in Coconut source)
from prelude.Network.Socket import Socket  #26 (line in Coconut source)
from prelude.Network.Socket import SocketTimeout  #26 (line in Coconut source)
from prelude.Network.Socket import Stream  #26 (line in Coconut source)
from prelude.Network.Socket import StructLinger  #26 (line in Coconut source)
from prelude.Network.Socket import UnsupportedFamily  #26 (line in Coconut source)
from prelude.Network.Socket import UnsupportedSocketOption  #26 (line in Coconut source)
from prelude.Network.Socket import accept  #26 (line in Coconut source)
from prelude.Network.Socket import acceptWith  #26 (line in Coconut source)
from prelude.Network.Socket import addrInfoFlagImplemented  #26 (line in Coconut source)
from prelude.Network.Socket import bind  #26 (line in Coconut source)
from prelude.Network.Socket import close  #26 (line in Coconut source)
from prelude.Network.Socket import connect  #26 (line in Coconut source)
from prelude.Network.Socket import connectWith  #26 (line in Coconut source)
from prelude.Network.Socket import decodeCmsg  #26 (line in Coconut source)
from prelude.Network.Socket import defaultHints  #26 (line in Coconut source)
from prelude.Network.Socket import defaultProtocol  #26 (line in Coconut source)
from prelude.Network.Socket import encodeCmsg  #26 (line in Coconut source)
from prelude.Network.Socket import fdSocket  #26 (line in Coconut source)
from prelude.Network.Socket import filterCmsg  #26 (line in Coconut source)
from prelude.Network.Socket import getAddrInfo  #26 (line in Coconut source)
from prelude.Network.Socket import getNameInfo  #26 (line in Coconut source)
from prelude.Network.Socket import getPeerCredential  #26 (line in Coconut source)
from prelude.Network.Socket import getPeerName  #26 (line in Coconut source)
from prelude.Network.Socket import getSockOpt  #26 (line in Coconut source)
from prelude.Network.Socket import getSocketName  #26 (line in Coconut source)
from prelude.Network.Socket import getSocketOption  #26 (line in Coconut source)
from prelude.Network.Socket import getSocketType  #26 (line in Coconut source)
from prelude.Network.Socket import gracefulClose  #26 (line in Coconut source)
from prelude.Network.Socket import hostAddress6ToTuple  #26 (line in Coconut source)
from prelude.Network.Socket import hostAddressToTuple  #26 (line in Coconut source)
from prelude.Network.Socket import ifIndexToName  #26 (line in Coconut source)
from prelude.Network.Socket import ifNameToIndex  #26 (line in Coconut source)
from prelude.Network.Socket import isClosedSocketError  #26 (line in Coconut source)
from prelude.Network.Socket import isPortUnreachableError  #26 (line in Coconut source)
from prelude.Network.Socket import isSupportedFamily  #26 (line in Coconut source)
from prelude.Network.Socket import isUnixDomainSocketAvailable  #26 (line in Coconut source)
from prelude.Network.Socket import isSupportedSocketOption  #26 (line in Coconut source)
from prelude.Network.Socket import listen  #26 (line in Coconut source)
from prelude.Network.Socket import lookupCmsg  #26 (line in Coconut source)
from prelude.Network.Socket import openSocket  #26 (line in Coconut source)
from prelude.Network.Socket import packFamily  #26 (line in Coconut source)
from prelude.Network.Socket import recvFd  #26 (line in Coconut source)
from prelude.Network.Socket import sendFd  #26 (line in Coconut source)
from prelude.Network.Socket import setSockOpt  #26 (line in Coconut source)
from prelude.Network.Socket import setSocketOption  #26 (line in Coconut source)
from prelude.Network.Socket import shutdown  #26 (line in Coconut source)
from prelude.Network.Socket import socket  #26 (line in Coconut source)
from prelude.Network.Socket import socketPair  #26 (line in Coconut source)
from prelude.Network.Socket import socketPort  #26 (line in Coconut source)
from prelude.Network.Socket import socketPortSafe  #26 (line in Coconut source)
from prelude.Network.Socket import socketToHandle  #26 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress  #26 (line in Coconut source)
from prelude.Network.Socket import tupleToHostAddress6  #26 (line in Coconut source)
from prelude.Network.Socket import unpackFamily  #26 (line in Coconut source)
from prelude.Network.Socket import whenSupported  #26 (line in Coconut source)
from prelude.Network.Socket import withFdSocket  #26 (line in Coconut source)
from prelude.Network.Socket.ByteString import getContents  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import recv  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFrom  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvFromWith  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvMsg  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import recvWith  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import send  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAll  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAllTo  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendAllWith  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendMany  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendManyWithFds  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendMsg  #123 (line in Coconut source)
from prelude.Network.Socket.ByteString import sendTo  #123 (line in Coconut source)
from prelude.System.IO import ReadWriteMode  #139 (line in Coconut source)
from prelude.System.IO import hClose  #139 (line in Coconut source)
from prelude.System.IO import hFlush  #139 (line in Coconut source)
from prelude.System.IO import hGetLine  #139 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #139 (line in Coconut source)
from prelude.System.Timeout import timeout  #140 (line in Coconut source)
from prelude.tests.helpers import raised  #141 (line in Coconut source)

needs_unix_sockets = pytest.mark.skipif(  #143 (line in Coconut source)
    not isUnixDomainSocketAvailable, reason="there are no Unix sockets here")  #144 (line in Coconut source)
localhost = tupleToHostAddress((127, 0, 0, 1))  #146 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #149 (line in Coconut source)

@_coconut_tco  #150 (line in Coconut source)
def with_pair(func: _coconut.typing.Callable[[Socket, Socket], IO[_coconut_typevar_A_0]]) -> _coconut_typevar_A_0:  #149 (line in Coconut source)
    """The result of an action with two sockets that are connected to each other."""  #150 (line in Coconut source)
    if TYPE_CHECKING:  #151 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([((seqM)(close(a), close(b))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #158 (line in Coconut source)
    else:  #151 (line in Coconut source)
        @_coconut_tco  #151 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #151 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #151 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #151 (line in Coconut source)
                a = _coconut.unmatched  #151 (line in Coconut source)
                b = _coconut.unmatched  #151 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #158 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #151 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #151 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #151 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_0[0]  #151 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_0[1]  #151 (line in Coconut source)
            if _coconut_match_kwargs:  #151 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
            a = _coconut_match_set_name_a  #151 (line in Coconut source)
            b = _coconut_match_set_name_b  #151 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #151 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
            return _coconut_tail_call_of((seqM))(close(a), close(b))  #158 (line in Coconut source)

    if TYPE_CHECKING:  #151 (line in Coconut source)
        _coconut_lambda_1 = (lambda _coconut_lambda_arg_0: ([(func(a, b)) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #159 (line in Coconut source)
    else:  #151 (line in Coconut source)
        @_coconut_tco  #151 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #151 (line in Coconut source)
        def _coconut_lambda_1(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_match_set_name_a = _coconut.unmatched  #151 (line in Coconut source)
                _coconut_match_set_name_b = _coconut.unmatched  #151 (line in Coconut source)
                a = _coconut.unmatched  #151 (line in Coconut source)
                b = _coconut.unmatched  #151 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #159 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #151 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #151 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_args[0]  #151 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list) or _coconut.isinstance(_coconut_match_temp_1, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_1, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_1) == 2)):  #151 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
            _coconut_match_set_name_a = _coconut_match_temp_1[0]  #151 (line in Coconut source)
            _coconut_match_set_name_b = _coconut_match_temp_1[1]  #151 (line in Coconut source)
            if _coconut_match_kwargs:  #151 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((a, b))', _coconut_match_args, _coconut_match_kwargs)  #151 (line in Coconut source)
            a = _coconut_match_set_name_a  #151 (line in Coconut source)
            b = _coconut_match_set_name_b  #151 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_1, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_1, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_1, _coconut.str_like_types)):  #151 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((a, b))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
            return _coconut_tail_call_of(func)(a, b)  #159 (line in Coconut source)

    return _coconut_tail_call_of(unIO)(  #151 (line in Coconut source)
        bracket(  #152 (line in Coconut source)
            socketPair(  #153 (line in Coconut source)
                AF_UNIX if isUnixDomainSocketAvailable else AF_INET,  #154 (line in Coconut source)
                Stream,  #155 (line in Coconut source)
                defaultProtocol),  #156 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([((seqM)(close(a), close(b))) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #158 (line in Coconut source)
            (((lambda _coconut_lambda_arg_0: ([(func(a, b)) for [a, b] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_1))))  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_pair)  #149 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #164 (line in Coconut source)

@_coconut_tco  #165 (line in Coconut source)
def with_listener(func: _coconut.typing.Callable[[Socket, SockAddr], IO[_coconut_typevar_A_1]]) -> _coconut_typevar_A_1:  #164 (line in Coconut source)
    @do  #165 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Socket": lambda: not TYPE_CHECKING and Socket})  #166 (line in Coconut source)
    async def listener() -> IO[Socket]:  #166 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #167 (line in Coconut source)
        await setSocketOption(s, ReuseAddr, 1)  #168 (line in Coconut source)
        await bind(s, SockAddrInet(0, localhost))  #169 (line in Coconut source)
        await listen(s, 5)  #170 (line in Coconut source)
        return pure(s)  #171 (line in Coconut source)


    return _coconut_tail_call_of(unIO)(  #173 (line in Coconut source)
        bracket(  #174 (line in Coconut source)
            listener(),  #175 (line in Coconut source)
            close,  #176 (line in Coconut source)
            lambda s: getSocketName(s).__bind__(lambda address: func(s, address))))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(with_listener)  #164 (line in Coconut source)


def test_names() -> None:  #182 (line in Coconut source)
    assert (  #183 (line in Coconut source)
        show(AF_INET) == "AF_INET"  #184 (line in Coconut source)
        and show(GeneralFamily(12345)) == "GeneralFamily 12345")  #185 (line in Coconut source)
    assert unpackFamily(packFamily(AF_INET6)) == AF_INET6 and not isSupportedFamily(  #187 (line in Coconut source)
        UnsupportedFamily)  #188 (line in Coconut source)
    assert show(Stream) == "Stream" and show(SeqPacket) == "SeqPacket"  #190 (line in Coconut source)
    assert show(NoDelay) == "NoDelay" and show(SockOpt(77, 88)) == "SockOpt 77 88"  #191 (line in Coconut source)
    assert show(CmsgIdIPv4TTL) == "CmsgIdIPv4TTL" and (  #192 (line in Coconut source)
        os.name == "nt" or show(CmsgIdFds) == "CmsgIdFds")  #193 (line in Coconut source)
    assert (  #195 (line in Coconut source)
        show(AddrInfo([AI_PASSIVE(),]))  #196 (line in Coconut source)
        == "AddrInfo [AI_PASSIVE] AF_UNSPEC NoSocketType 0 0.0.0.0:0 Nothing")  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_names)  #182 (line in Coconut source)


def test_addresses() -> None:  #201 (line in Coconut source)
    assert hostAddressToTuple(localhost) == (127, 0, 0, 1)  #202 (line in Coconut source)
    parts = (0xfe80, 0, 0, 0, 0, 0, 0xab, 1)  #203 (line in Coconut source)
    assert hostAddress6ToTuple(tupleToHostAddress6(parts)) == parts  #204 (line in Coconut source)
    assert show(SockAddrInet(80, localhost)) == "127.0.0.1:80"  #205 (line in Coconut source)
    assert show(SockAddrInet6(80, 0, tupleToHostAddress6(parts), 0)) == "[fe80::ab:1]:80"  #206 (line in Coconut source)
    assert show(SockAddrUnix("/tmp/s")) == "/tmp/s"  #207 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_addresses)  #201 (line in Coconut source)


def test_looking_up() -> None:  #210 (line in Coconut source)
    hints = defaultHints._replace(  #211 (line in Coconut source)
        addrFlags=[AI_NUMERICHOST(), AI_NUMERICSERV()], addrSocketType=Stream)  #212 (line in Coconut source)
    found = unIO(getAddrInfo(Just(hints), Just("127.0.0.1"), Just("80")))  #214 (line in Coconut source)
    assert [(a.addrFamily, a.addrSocketType, a.addrAddress) for a in found] == [  #215 (line in Coconut source)
        (AF_INET, Stream, SockAddrInet(80, localhost)),]  #216 (line in Coconut source)
    six = unIO(getAddrInfo(Just(hints), Just("::1"), Just("80")))  #218 (line in Coconut source)
    assert show(six[0].addrAddress) == "[::1]:80"  #219 (line in Coconut source)
    assert ((_coconut.isinstance)(  #220 (line in Coconut source)
        raised(lambda: unIO(getAddrInfo(Just(hints), Just("not a number"), nothing))),  #221 (line in Coconut source)
        OSError))  #222 (line in Coconut source)
    numeric = [NI_NUMERICHOST(), NI_NUMERICSERV()]  #224 (line in Coconut source)
    assert unIO(getNameInfo(numeric, True, True, found[0].addrAddress)) == (  #225 (line in Coconut source)
        Just("127.0.0.1"), Just("80"))  #226 (line in Coconut source)
    assert unIO(getNameInfo(numeric, False, True, found[0].addrAddress)) == (  #228 (line in Coconut source)
        nothing, Just("80"))  #229 (line in Coconut source)
    assert addrInfoFlagImplemented(AI_ADDRCONFIG())  #231 (line in Coconut source)
    assert unIO(ifNameToIndex("no such one")) == nothing  #232 (line in Coconut source)
    _coconut_case_match_to_0 = unIO(ifNameToIndex("lo"))  #233 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #234 (line in Coconut source)
    if TYPE_CHECKING:  #234 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #234 (line in Coconut source)
        _coconut_match_set_name_index = _coconut.unmatched  #234 (line in Coconut source)
        index = _coconut.unmatched  #234 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #234 (line in Coconut source)
        _coconut_match_temp_2 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #234 (line in Coconut source)
        if _coconut_match_temp_2 is not None:  #234 (line in Coconut source)
            _coconut_match_set_name_index = _coconut_match_temp_2[0]  #234 (line in Coconut source)
            _coconut_case_match_check_0 = True  #234 (line in Coconut source)
    if _coconut_case_match_check_0:  #234 (line in Coconut source)
        index = _coconut_match_set_name_index  #234 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #234 (line in Coconut source)
        assert unIO(ifIndexToName(index)) == Just("lo")  #235 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #236 (line in Coconut source)
        if TYPE_CHECKING:  #236 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #236 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #236 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #236 (line in Coconut source)
            if _coconut_match_temp_3 is not None:  #236 (line in Coconut source)
                _coconut_case_match_check_0 = True  #236 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #236 (line in Coconut source)
            pass  #237 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING:  #233 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #233 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #233 (line in Coconut source)
                _coconut.match_already_handled()  #233 (line in Coconut source)
            else:  #233 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #233 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #233 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_looking_up)  #210 (line in Coconut source)


def test_connections() -> None:  #240 (line in Coconut source)
    @do  #241 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "SockAddr": lambda: not TYPE_CHECKING and SockAddr, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bytes": lambda: not TYPE_CHECKING and bytes, "bool": lambda: not TYPE_CHECKING and bool})  #242 (line in Coconut source)
    async def talk(listener: Socket, address: SockAddr) -> IO[(_coconut.typing.Tuple[bytes, bytes, bool])]:  #242 (line in Coconut source)
        @do  #243 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bytes": lambda: not TYPE_CHECKING and bytes, "SockAddr": lambda: not TYPE_CHECKING and SockAddr})  #244 (line in Coconut source)
        async def server() -> IO[(_coconut.typing.Tuple[bytes, SockAddr])]:  #244 (line in Coconut source)
            s, peer = await accept(listener)  #245 (line in Coconut source)
            message = await getContents(s)  #246 (line in Coconut source)
            await sendMany(s, [message.upper(), b"!"])  #247 (line in Coconut source)
            await gracefulClose(s, 1000)  #248 (line in Coconut source)
            return pure((message, peer))  #249 (line in Coconut source)


        @do  #251 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bytes": lambda: not TYPE_CHECKING and bytes, "SockAddr": lambda: not TYPE_CHECKING and SockAddr})  #252 (line in Coconut source)
        async def client() -> IO[(_coconut.typing.Tuple[bytes, SockAddr])]:  #252 (line in Coconut source)
            s = await socket(AF_INET, Stream, defaultProtocol)  #253 (line in Coconut source)
            await connect(s, address)  #254 (line in Coconut source)
            name = await getSocketName(s)  #255 (line in Coconut source)
            assert await getPeerName(s) == address  #256 (line in Coconut source)
            await sendAll(s, b"hello " * 100000)  #257 (line in Coconut source)
            await shutdown(s, ShutdownSend())  #258 (line in Coconut source)
            answer = await getContents(s)  #259 (line in Coconut source)
            await close(s)  #260 (line in Coconut source)
            return pure((answer, name))  #261 (line in Coconut source)


        (received, peer), (answer, name) = await concurrently(server(), client())  #263 (line in Coconut source)
        return pure((received, answer, peer == name))  #264 (line in Coconut source)


    received, answer, same = with_listener(talk)  #266 (line in Coconut source)
    assert received == b"hello " * 100000 and answer == received.upper() + b"!" and same  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_connections)  #240 (line in Coconut source)


def test_refused(tmp_path) -> None:  #270 (line in Coconut source)
    @do  #271 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "int": lambda: not TYPE_CHECKING and int})  #272 (line in Coconut source)
    async def port_of_none() -> IO[int]:  #272 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #273 (line in Coconut source)
        await bind(s, SockAddrInet(0, localhost))  #274 (line in Coconut source)
        port = await socketPort(s)  #275 (line in Coconut source)
        await close(s)  #276 (line in Coconut source)
        return pure(port)  #277 (line in Coconut source)


    nobody = SockAddrInet(unIO(port_of_none()), localhost)  #279 (line in Coconut source)
    s = unIO(socket(AF_INET, Stream, defaultProtocol))  #280 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(connect(s, nobody))), ConnectionRefusedError)  #281 (line in Coconut source)
    unIO(close(s))  #282 (line in Coconut source)
    unIO(close(s))  #283 (line in Coconut source)
    err = raised(lambda: unIO(recv(s, 1)))  #284 (line in Coconut source)
    assert (_coconut.isinstance)(err, OSError) and isClosedSocketError(err)  #285 (line in Coconut source)
    # a datagram's sender finds out later
    d = unIO(socket(AF_INET, Datagram, defaultProtocol))  #287 (line in Coconut source)
    unIO(connect(d, nobody))  #288 (line in Coconut source)
    unIO(send(d, b"anyone?"))  #289 (line in Coconut source)
    refused = raised(lambda: unIO(recv(d, 10)))  #290 (line in Coconut source)
    assert (_coconut.isinstance)(refused, OSError) and isPortUnreachableError(refused)  #291 (line in Coconut source)
    unIO(close(d))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_refused)  #270 (line in Coconut source)


@needs_unix_sockets  #295 (line in Coconut source)
@_coconut_lazy_annotated  #296 (line in Coconut source)
def test_short_unix_paths(tmp_path, monkeypatch) -> None:  #296 (line in Coconut source)
    # (as long as the tuples that are IP addresses)
    monkeypatch.chdir(tmp_path)  #298 (line in Coconut source)

    @do  #300 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "IO": lambda: not TYPE_CHECKING and IO, "SockAddr": lambda: not TYPE_CHECKING and SockAddr})  #301 (line in Coconut source)
    async def name_of(path: str) -> IO[SockAddr]:  #301 (line in Coconut source)
        server = await socket(AF_UNIX, Stream, defaultProtocol)  #302 (line in Coconut source)
        await bind(server, SockAddrUnix(path))  #303 (line in Coconut source)
        name = await getSocketName(server)  #304 (line in Coconut source)
        await close(server)  #305 (line in Coconut source)
        return pure(name)  #306 (line in Coconut source)


    paths = ["a", "ab", "abc", "abcd"]  #308 (line in Coconut source)
    assert [unIO(name_of(path)) for path in paths] == [*map(SockAddrUnix, paths),]  #309 (line in Coconut source)



@needs_unix_sockets  #312 (line in Coconut source)
@_coconut_lazy_annotated  #313 (line in Coconut source)
def test_unix_sockets() -> None:  #313 (line in Coconut source)
    # (pytest's own temporary directories have names that are too long for a socket on a Mac)
    with tempfile.TemporaryDirectory() as directory:  #315 (line in Coconut source)
        _use_unix_socket(os.path.join(directory, "s"))  #316 (line in Coconut source)



def _use_unix_socket(path: str) -> None:  #319 (line in Coconut source)
    @do  #320 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #321 (line in Coconut source)
    async def once() -> IO[Unit]:  #321 (line in Coconut source)
        server = await socket(AF_UNIX, Stream, defaultProtocol)  #322 (line in Coconut source)
        # (the second time, the file's still there, but nothing uses it)
        await bind(server, SockAddrUnix(path))  #324 (line in Coconut source)
        await listen(server, 1)  #325 (line in Coconut source)
        assert await getSocketName(server) == SockAddrUnix(path)  #326 (line in Coconut source)
        assert await socketPortSafe(server) == nothing  #327 (line in Coconut source)
        client = await socket(AF_UNIX, Stream, defaultProtocol)  #328 (line in Coconut source)
        await connect(client, SockAddrUnix(path))  #329 (line in Coconut source)
        s, _ = await accept(server)  #330 (line in Coconut source)
        assert await getPeerCredential(s) == (  #331 (line in Coconut source)
            (Just(os.getpid()), Just(os.getuid()), Just(os.getgid()))  #332 (line in Coconut source)
            if (hasattr)(_socket, "SO_PEERCRED")  #333 (line in Coconut source)
            else (nothing, nothing, nothing))  #334 (line in Coconut source)
        other = await socket(AF_UNIX, Stream, defaultProtocol)  #336 (line in Coconut source)
        assert (_coconut.isinstance)(raised(lambda: unIO(bind(other, SockAddrUnix(path)))), OSError)  #337 (line in Coconut source)
        await close(other)  #338 (line in Coconut source)
        await close(s)  #339 (line in Coconut source)
        await close(client)  #340 (line in Coconut source)
        return close(server)  #341 (line in Coconut source)


    unIO(once())  #343 (line in Coconut source)
    unIO(once())  #344 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_use_unix_socket)  #319 (line in Coconut source)


def test_datagrams() -> None:  #347 (line in Coconut source)
    @do  #348 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #349 (line in Coconut source)
    async def talk() -> IO[Unit]:  #349 (line in Coconut source)
        a = await socket(AF_INET, Datagram, defaultProtocol)  #350 (line in Coconut source)
        b = await socket(AF_INET, Datagram, defaultProtocol)  #351 (line in Coconut source)
        await bind(a, SockAddrInet(0, localhost))  #352 (line in Coconut source)
        await bind(b, SockAddrInet(0, localhost))  #353 (line in Coconut source)
        to_a, to_b = await getSocketName(a), await getSocketName(b)  #354 (line in Coconut source)
        await sendTo(a, b"one", to_b)  #355 (line in Coconut source)
        await sendAllTo(a, b"two", to_b)  #356 (line in Coconut source)
        assert await recvFrom(b, 100) == (b"one", to_a)  #357 (line in Coconut source)
        if os.name == "nt":  #358 (line in Coconut source)
            # (which has nothing to do with what's too long, and Python has no sendmsg there)
            assert await recvFrom(b, 3) == (b"two", to_a)  #360 (line in Coconut source)
            await close(a)  #361 (line in Coconut source)
            return close(b)  #362 (line in Coconut source)
        assert await recvFrom(b, 2) == (b"tw", to_a)  #363 (line in Coconut source)
        # with what each came with
        await setSocketOption(b, RecvIPv4TTL, 1)  #365 (line in Coconut source)
        await setSocketOption(b, RecvIPv4PktInfo, 1)  #366 (line in Coconut source)
        await sendMsg(a, to_b, [b"thr", b"ee"], [])  #367 (line in Coconut source)
        address, peeked, _, _ = await recvMsg(b, 100, 256, MSG_PEEK)  #368 (line in Coconut source)
        assert (address, peeked) == (to_a, b"three")  #369 (line in Coconut source)
        _, some, messages, flags = await recvMsg(b, 3, 256)  #370 (line in Coconut source)
        assert some == b"thr" and flags.bits & MSG_TRUNC.bits  #371 (line in Coconut source)
        _coconut_case_match_to_1 = lookupCmsg(CmsgIdIPv4TTL, messages)  #372 (line in Coconut source)
        _coconut_case_match_check_1 = False  # type: _coconut.bool  #373 (line in Coconut source)
        if TYPE_CHECKING:  #373 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #373 (line in Coconut source)
            _coconut_match_set_name_found = _coconut.unmatched  #373 (line in Coconut source)
            found = _coconut.unmatched  #373 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #373 (line in Coconut source)
            _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #373 (line in Coconut source)
            if _coconut_match_temp_4 is not None:  #373 (line in Coconut source)
                _coconut_match_set_name_found = _coconut_match_temp_4[0]  #373 (line in Coconut source)
                _coconut_case_match_check_1 = True  #373 (line in Coconut source)
        if _coconut_case_match_check_1:  #373 (line in Coconut source)
            found = _coconut_match_set_name_found  #373 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #373 (line in Coconut source)
            assert decodeCmsg(IPv4TTL, found) == Just(  #374 (line in Coconut source)
                IPv4TTL(  #375 (line in Coconut source)
                    await getSocketOption(  #376 (line in Coconut source)
                        a, SockOpt(_socket.IPPROTO_IP, _socket.IP_TTL))))  #377 (line in Coconut source)
            assert decodeCmsg(IPv4PktInfo, found) == nothing  #381 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #382 (line in Coconut source)
            if TYPE_CHECKING:  #382 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #382 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #382 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #382 (line in Coconut source)
                if _coconut_match_temp_5 is not None:  #382 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #382 (line in Coconut source)
            if _coconut_case_match_check_1 is True:  #382 (line in Coconut source)
                assert False, messages  #383 (line in Coconut source)
        if _coconut_case_match_check_1 is False:  #372 (line in Coconut source)
            if TYPE_CHECKING:  #372 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #372 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #372 (line in Coconut source)
                    _coconut.match_already_handled()  #372 (line in Coconut source)
                else:  #372 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_1)  #372 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_1)  #372 (line in Coconut source)

        assert [decodeCmsg(IPv4PktInfo, m).__fmap__(((lambda _coconut_obj: _coconut_obj.host) if TYPE_CHECKING else _coconut.operator.attrgetter("host"))) for m in filterCmsg(CmsgIdIPv4PktInfo, messages)] == [  #384 (line in Coconut source)
            Just(localhost),]  #385 (line in Coconut source)
        await close(a)  #387 (line in Coconut source)
        return close(b)  #388 (line in Coconut source)


    unIO(talk())  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_datagrams)  #347 (line in Coconut source)


def test_control_messages() -> None:  #393 (line in Coconut source)
    for_all = [  #394 (line in Coconut source)
        IPv4TTL(3),  #395 (line in Coconut source)
        IPv6TClass(7),  #396 (line in Coconut source)
        IPv4PktInfo(1, localhost, localhost),  #397 (line in Coconut source)
        IPv6PktInfo(2, (1, 2, 3, 4)),  #398 (line in Coconut source)
        Fds([1, 2])]  #399 (line in Coconut source)
    assert [decodeCmsg(type(m), encodeCmsg(m)) for m in for_all] == list(  #401 (line in Coconut source)
        map(Just, for_all))  #402 (line in Coconut source)
    assert decodeCmsg(IPv4TTL, Cmsg(CmsgIdIPv4TTL, b"")) == nothing  #404 (line in Coconut source)
    assert (  #405 (line in Coconut source)
        show(IPv4PktInfo(1, localhost, localhost))  #406 (line in Coconut source)
        == "IPv4PktInfo 1 (127,0,0,1) (127,0,0,1)")  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_control_messages)  #393 (line in Coconut source)


@needs_unix_sockets  #411 (line in Coconut source)
@_coconut_lazy_annotated  #412 (line in Coconut source)
def test_file_descriptors(tmp_path) -> None:  #412 (line in Coconut source)
    @do  #413 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "str": lambda: not TYPE_CHECKING and str, "int": lambda: not TYPE_CHECKING and int})  #414 (line in Coconut source)
    async def pass_on(a: Socket, b: Socket) -> IO[(_coconut.typing.Tuple[str, int])]:  #414 (line in Coconut source)
        with (tmp_path / "x").open("w+") as file:  #415 (line in Coconut source)
            file.write("hello")  #416 (line in Coconut source)
            file.flush()  #417 (line in Coconut source)
            await sendFd(a, file.fileno())  #418 (line in Coconut source)
        fd = await recvFd(b)  #419 (line in Coconut source)
        text = os.pread(fd, 100, 0).decode()  #420 (line in Coconut source)
        os.close(fd)  #421 (line in Coconut source)
        await sendAll(a, b"nothing")  #422 (line in Coconut source)
        return pure((text, await recvFd(b)))  #423 (line in Coconut source)


    assert with_pair(pass_on) == ("hello", -1)  #425 (line in Coconut source)
    assert (  #426 (line in Coconut source)
        with_pair(lambda a, b: (seqM)(sendManyWithFds(a, [b"x", b"y"], []), recv(b, 10)))  #427 (line in Coconut source)
        == b"xy")  #428 (line in Coconut source)



def test_options() -> None:  #432 (line in Coconut source)
    s = unIO(socket(AF_INET, Stream, defaultProtocol))  #433 (line in Coconut source)
    unIO(setSocketOption(s, NoDelay, 1))  #434 (line in Coconut source)
    assert unIO(getSocketOption(s, NoDelay)) != 0  #435 (line in Coconut source)
    unIO(setSocketOption(s, Linger, 5))  #436 (line in Coconut source)
    assert (  #437 (line in Coconut source)
        unIO(getSocketOption(s, Linger)) == 5  #438 (line in Coconut source)
        and unIO(getSockOpt(StructLinger, s, Linger)) == StructLinger(1, 5))  #439 (line in Coconut source)
    unIO(setSockOpt(s, Linger, StructLinger(0, 5)))  #441 (line in Coconut source)
    assert unIO(getSocketOption(s, Linger)) == 0  #442 (line in Coconut source)
    unIO(setSocketOption(s, RecvTimeOut, 1500000))  #443 (line in Coconut source)
    assert unIO(getSockOpt(SocketTimeout, s, RecvTimeOut)) == SocketTimeout(1500000)  #444 (line in Coconut source)
    assert unIO(getSocketType(s)) == Stream  #445 (line in Coconut source)
    if sys.platform != "darwin":  #446 (line in Coconut source)
        # (which a Mac has a number for, but can't tell)
        assert unIO(getSocketOption(s, AcceptConn)) == 0  #448 (line in Coconut source)
    assert isSupportedSocketOption(Broadcast) and not isSupportedSocketOption(  #449 (line in Coconut source)
        UnsupportedSocketOption)  #450 (line in Coconut source)
    assert unIO(whenSupported(UnsupportedSocketOption, IO(lambda: 1 / 0))) == ()  #452 (line in Coconut source)
    assert unIO(withFdSocket(s, lambda fd: pure(fd >= 0)))  #453 (line in Coconut source)
    unIO(close(s))  #454 (line in Coconut source)
    assert unIO(fdSocket(s)) == -1  #455 (line in Coconut source)
    assert MulticastGroup(localhost).interface == 0  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #432 (line in Coconut source)


def test_interrupting() -> None:  #459 (line in Coconut source)
    assert with_pair(lambda a, b: timeout(50000, recv(a, 1))) == nothing  #460 (line in Coconut source)
    assert with_listener(lambda s, _: timeout(50000, accept(s))) == nothing  #461 (line in Coconut source)
    # until what's been sent and not received takes up all of the room there is
    assert (  #463 (line in Coconut source)
        with_pair(lambda a, b: timeout(100000, forever(sendAll(a, bytes(1000000)))))  #464 (line in Coconut source)
        == nothing)  #465 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_interrupting)  #459 (line in Coconut source)


def test_giving_up() -> None:  #469 (line in Coconut source)
    @do  #470 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #471 (line in Coconut source)
    async def give_up(a: Socket, b: Socket) -> IO[Unit]:  #471 (line in Coconut source)
        stopping = await newTVarIO(False)  #472 (line in Coconut source)
        told: STM[Unit] = readTVar(stopping).__bind__(check)  #473 (line in Coconut source)
        await sendAll(b, b"x")  #474 (line in Coconut source)
        assert await recvWith(a, 10, told) == Right(b"x")  #475 (line in Coconut source)
        waiting = await async_(recvWith(a, 10, told))  #476 (line in Coconut source)
        await threadDelay(20000)  #477 (line in Coconut source)
        await atomically(writeTVar(stopping, True))  #478 (line in Coconut source)
        assert await wait(waiting) == Left(())  #479 (line in Coconut source)
        assert await sendAllWith(a, b"y", told) == Left(())  #480 (line in Coconut source)
        assert await recvFromWith(a, 1, told) == Left(())  #481 (line in Coconut source)
        assert await acceptWith(a, told) == Left(())  #482 (line in Coconut source)
        return pure(())  #483 (line in Coconut source)


    assert with_pair(give_up) == ()  #485 (line in Coconut source)

    @do  #487 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "SockAddr": lambda: not TYPE_CHECKING and SockAddr, "IO": lambda: not TYPE_CHECKING and IO, "Unit": lambda: not TYPE_CHECKING and Unit})  #488 (line in Coconut source)
    async def connecting(listener: Socket, address: SockAddr) -> IO[Unit]:  #488 (line in Coconut source)
        s = await socket(AF_INET, Stream, defaultProtocol)  #489 (line in Coconut source)
        assert await connectWith(s, address, STM.__empty__()) == Right(())  #490 (line in Coconut source)
        await close(s)  #491 (line in Coconut source)
        assert (isinstance)((await acceptWith(listener, STM.__empty__())), Right)  #492 (line in Coconut source)
        return pure(())  #493 (line in Coconut source)


    assert with_listener(connecting) == ()  #495 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_giving_up)  #469 (line in Coconut source)


def test_handles() -> None:  #498 (line in Coconut source)
    @do  #499 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Socket": lambda: not TYPE_CHECKING and Socket, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "str": lambda: not TYPE_CHECKING and str})  #500 (line in Coconut source)
    async def lines(a: Socket, b: Socket) -> IO[(_coconut.typing.Tuple[str, str])]:  #500 (line in Coconut source)
        h, k = (  #501 (line in Coconut source)
            await socketToHandle(a, ReadWriteMode()),  #502 (line in Coconut source)
            await socketToHandle(b, ReadWriteMode()))  #503 (line in Coconut source)
        await hPutStrLn(h, "caf\xe9")  #505 (line in Coconut source)
        await hFlush(h)  #506 (line in Coconut source)
        first = await hGetLine(k)  #507 (line in Coconut source)
        await hPutStrLn(k, "and back")  #508 (line in Coconut source)
        await hClose(k)  #509 (line in Coconut source)
        second = await hGetLine(h)  #510 (line in Coconut source)
        await hClose(h)  #511 (line in Coconut source)
        return pure((first, second))  #512 (line in Coconut source)


    assert with_pair(lines) == ("caf\xe9", "and back")  #514 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_handles)  #498 (line in Coconut source)


def test_opening() -> None:  #517 (line in Coconut source)
    @do  #518 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"IO": lambda: not TYPE_CHECKING and IO, "Socket": lambda: not TYPE_CHECKING and Socket})  #519 (line in Coconut source)
    async def opened() -> IO[Socket]:  #519 (line in Coconut source)
        infos = await getAddrInfo(  #520 (line in Coconut source)
            Just(AddrInfo(addrSocketType=Stream)), Just("127.0.0.1"), Just("0"))  #521 (line in Coconut source)
        return openSocket(infos[0])  #523 (line in Coconut source)


    s = unIO(opened())  #525 (line in Coconut source)
    assert unIO(getSocketType(s)) == Stream and show(s).startswith("<socket: ")  #526 (line in Coconut source)
    unIO(close(s))  #527 (line in Coconut source)
    with pytest.raises(OSError, match="[Pp]rotocol|supported|Invalid"):  #528 (line in Coconut source)
        unIO(socket(AF_INET, Stream, 12345))  #529 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_opening)  #517 (line in Coconut source)
