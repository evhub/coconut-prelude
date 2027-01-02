#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x8910802f

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/GRPC/Client/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Client (the grapesy package): clients of gRPC.

    sayHello = Protobuf("helloworld.Greeter", "SayHello", HelloRequest, HelloReply)

    @do
    async def main(conn: Connection) -> IO[Unit]:
        reply = await nonStreaming(conn, sayHello, HelloRequest("you"))
        return putStrLn(reply.message)

    withConnection(defaultConnParams, ServerInsecure(Address("localhost", 50051)), main)

A call goes wrong with a GrpcException. Those that go on longer, or need
metadata, are made with withRPC, and send and receive one message at a time:

    withRPC(conn, CallParams(callTimeout=Just(Timeout(Second(), 5))), chat, talk)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.Network.GRPC.Client.Connection import Address  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import AnyReconnectDecision  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import closeConnection  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import Connection  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ConnectionOutOfScope  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ConnParams  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import defaultConnParams  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import DontReconnect  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import dontReconnect  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import DoReconnect  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import exponentialBackoff  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import NoServerValidation  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import openConnection  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import Reconnect  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ReconnectPolicy  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ReconnectTo  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ReconnectToNew  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ReconnectToOriginal  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ReconnectToPrevious  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import Server  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ServerInsecure  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ServerSecure  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ServerValidation  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import ValidateServer  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import withConnection  #19 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import Call  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import CallHasEnded  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import CallParams  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import CallSetupInvalidResponseHeaders  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import defaultCallParams  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import expectCancellation  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvFinalOutput  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvNextOutput  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvNextOutputElem  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvOutput  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvOutputWithMeta  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvResponseInitialMetadata  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvResponseMetadata  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvTrailers  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import sendEndOfInput  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import sendFinalInput  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import sendInput  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import sendInputWithMeta  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import sendNextInput  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import ServerDisconnected  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import setOnCancellation  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import waitForTrailers  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import withRPC  #46 (line in Coconut source)
from prelude.Network.GRPC.Client.StreamType import biDiStreaming  #71 (line in Coconut source)
from prelude.Network.GRPC.Client.StreamType import clientStreaming  #71 (line in Coconut source)
from prelude.Network.GRPC.Client.StreamType import clientStreaming_  #71 (line in Coconut source)
from prelude.Network.GRPC.Client.StreamType import nonStreaming  #71 (line in Coconut source)
from prelude.Network.GRPC.Client.StreamType import serverStreaming  #71 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Hour  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Microsecond  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Millisecond  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Minute  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Nanosecond  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Second  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Timeout  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import TimeoutUnit  #78 (line in Coconut source)

__all__ = [  #89 (line in Coconut source)
    "Address",  #90 (line in Coconut source)
    "AnyReconnectDecision",  #91 (line in Coconut source)
    "biDiStreaming",  #92 (line in Coconut source)
    "Call",  #93 (line in Coconut source)
    "CallHasEnded",  #94 (line in Coconut source)
    "CallParams",  #95 (line in Coconut source)
    "CallSetupInvalidResponseHeaders",  #96 (line in Coconut source)
    "clientStreaming",  #97 (line in Coconut source)
    "clientStreaming_",  #98 (line in Coconut source)
    "closeConnection",  #99 (line in Coconut source)
    "Connection",  #100 (line in Coconut source)
    "ConnectionOutOfScope",  #101 (line in Coconut source)
    "ConnParams",  #102 (line in Coconut source)
    "defaultCallParams",  #103 (line in Coconut source)
    "defaultConnParams",  #104 (line in Coconut source)
    "DontReconnect",  #105 (line in Coconut source)
    "dontReconnect",  #106 (line in Coconut source)
    "DoReconnect",  #107 (line in Coconut source)
    "expectCancellation",  #108 (line in Coconut source)
    "exponentialBackoff",  #109 (line in Coconut source)
    "Hour",  #110 (line in Coconut source)
    "Microsecond",  #111 (line in Coconut source)
    "Millisecond",  #112 (line in Coconut source)
    "Minute",  #113 (line in Coconut source)
    "Nanosecond",  #114 (line in Coconut source)
    "nonStreaming",  #115 (line in Coconut source)
    "NoServerValidation",  #116 (line in Coconut source)
    "openConnection",  #117 (line in Coconut source)
    "Reconnect",  #118 (line in Coconut source)
    "ReconnectPolicy",  #119 (line in Coconut source)
    "ReconnectTo",  #120 (line in Coconut source)
    "ReconnectToNew",  #121 (line in Coconut source)
    "ReconnectToOriginal",  #122 (line in Coconut source)
    "ReconnectToPrevious",  #123 (line in Coconut source)
    "recvFinalOutput",  #124 (line in Coconut source)
    "recvNextOutput",  #125 (line in Coconut source)
    "recvNextOutputElem",  #126 (line in Coconut source)
    "recvOutput",  #127 (line in Coconut source)
    "recvOutputWithMeta",  #128 (line in Coconut source)
    "recvResponseInitialMetadata",  #129 (line in Coconut source)
    "recvResponseMetadata",  #130 (line in Coconut source)
    "recvTrailers",  #131 (line in Coconut source)
    "Second",  #132 (line in Coconut source)
    "sendEndOfInput",  #133 (line in Coconut source)
    "sendFinalInput",  #134 (line in Coconut source)
    "sendInput",  #135 (line in Coconut source)
    "sendInputWithMeta",  #136 (line in Coconut source)
    "sendNextInput",  #137 (line in Coconut source)
    "Server",  #138 (line in Coconut source)
    "ServerDisconnected",  #139 (line in Coconut source)
    "ServerInsecure",  #140 (line in Coconut source)
    "ServerSecure",  #141 (line in Coconut source)
    "serverStreaming",  #142 (line in Coconut source)
    "ServerValidation",  #143 (line in Coconut source)
    "Timeout",  #144 (line in Coconut source)
    "TimeoutUnit",  #145 (line in Coconut source)
    "setOnCancellation",  #146 (line in Coconut source)
    "ValidateServer",  #147 (line in Coconut source)
    "waitForTrailers",  #148 (line in Coconut source)
    "withConnection",  #149 (line in Coconut source)
    "withRPC"]  #150 (line in Coconut source)
