#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x80f3f88e

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Client/StreamType.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Client.StreamType (the grapesy package's Client.StreamType.IO):
calls of each kind of procedure, as functions.

    reply = await nonStreaming(conn, sayHello, HelloRequest("you"))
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



if TYPE_CHECKING:  #8 (line in Coconut source)
    import typing as T  #8 (line in Coconut source)
else:  #8 (line in Coconut source)
    try:  #8 (line in Coconut source)
        T = _coconut.typing  #8 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #8 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #8 (line in Coconut source)

from prelude.base.do_notation import do  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import Call  #12 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import defaultCallParams  #12 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvFinalOutput  #12 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import recvNextOutputElem  #12 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import sendFinalInput  #12 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import sendInput  #12 (line in Coconut source)
from prelude.Network.GRPC.Client.Call import withRPC  #12 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import Connection  #21 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import AnyNextElem  #22 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import toStreamElem  #22 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import RPC  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import BiDiStreaming  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import ClientStreaming  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import NonStreaming  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import ServerStreaming  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import checkStreamingType  #23 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #33 (line in Coconut source)

def _next(rpcCall: Call[_coconut_typevar_I_0, T.Any]) -> _coconut.typing.Callable[[AnyNextElem[_coconut_typevar_I_0]], IO[T.Any]]:  #33 (line in Coconut source)
    return (lambda elem: sendInput(rpcCall, toStreamElem((), elem)))  #34 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #33 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #38 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #38 (line in Coconut source)

@_coconut_tco  #41 (line in Coconut source)
def nonStreaming(conn: Connection, rpc: RPC[_coconut_typevar_I_1, _coconut_typevar_O_0], x: _coconut_typevar_I_1) -> IO[_coconut_typevar_O_0]:  #38 (line in Coconut source)
    """
    nonStreaming :: Connection -> ClientHandler' NonStreaming (ReaderT Connection m) rpc -> Input rpc -> m (Output rpc)
    """  #41 (line in Coconut source)
    checkStreamingType(rpc, NonStreaming())  #42 (line in Coconut source)

    @do  #44 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Call": lambda: not TYPE_CHECKING and Call, "_coconut_typevar_I_1": lambda: not TYPE_CHECKING and _coconut_typevar_I_1, "_coconut_typevar_O_0": lambda: not TYPE_CHECKING and _coconut_typevar_O_0, "IO": lambda: not TYPE_CHECKING and IO})  #45 (line in Coconut source)
    async def run(rpcCall: Call[_coconut_typevar_I_1, _coconut_typevar_O_0]) -> IO[_coconut_typevar_O_0]:  #45 (line in Coconut source)
        await sendFinalInput(rpcCall, x)  #46 (line in Coconut source)
        return recvFinalOutput(rpcCall).__fmap__(_coconut.operator.itemgetter((0)))  #47 (line in Coconut source)


    return _coconut_tail_call_of(withRPC)(conn, defaultCallParams, rpc, run)  #49 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(nonStreaming)  #38 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #52 (line in Coconut source)
_coconut_typevar_R_0 = _coconut.typing.TypeVar("_coconut_typevar_R_0", infer_variance=True)  #52 (line in Coconut source)

@_coconut_tco  #60 (line in Coconut source)
def clientStreaming(  #52 (line in Coconut source)
    conn: Connection,  #53 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_2, _coconut_typevar_O_1],  #54 (line in Coconut source)
    action: _coconut.typing.Callable[[_coconut.typing.Callable[[AnyNextElem[_coconut_typevar_I_2]], IO[T.Any]]], IO[_coconut_typevar_R_0]]  #55 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[_coconut_typevar_O_1, _coconut_typevar_R_0])]:  #56 (line in Coconut source)
    """
    clientStreaming :: Connection -> ClientHandler' ClientStreaming (ReaderT Connection m) rpc -> ((NextElem (Input rpc) -> m ()) -> m r) -> m (Output rpc, r)
    -- the action has to end by sending NoNextElem()
    """  #60 (line in Coconut source)
    checkStreamingType(rpc, ClientStreaming())  #61 (line in Coconut source)

    @do  #63 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Call": lambda: not TYPE_CHECKING and Call, "_coconut_typevar_I_2": lambda: not TYPE_CHECKING and _coconut_typevar_I_2, "_coconut_typevar_O_1": lambda: not TYPE_CHECKING and _coconut_typevar_O_1, "IO": lambda: not TYPE_CHECKING and IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "_coconut_typevar_R_0": lambda: not TYPE_CHECKING and _coconut_typevar_R_0})  #64 (line in Coconut source)
    async def run(rpcCall: Call[_coconut_typevar_I_2, _coconut_typevar_O_1]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_O_1, _coconut_typevar_R_0])]:  #64 (line in Coconut source)
        result = await action(_next(rpcCall))  #65 (line in Coconut source)
        y, _metadata = await recvFinalOutput(rpcCall)  #66 (line in Coconut source)
        return IO.__pure__((y, result))  #67 (line in Coconut source)


    return _coconut_tail_call_of(withRPC)(conn, defaultCallParams, rpc, run)  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientStreaming)  #52 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #72 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #72 (line in Coconut source)

@_coconut_tco  #79 (line in Coconut source)
def clientStreaming_(  #72 (line in Coconut source)
    conn: Connection,  #73 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_3, _coconut_typevar_O_2],  #74 (line in Coconut source)
    action: _coconut.typing.Callable[[_coconut.typing.Callable[[AnyNextElem[_coconut_typevar_I_3]], IO[T.Any]]], IO[T.Any]]  #75 (line in Coconut source)
    ) -> IO[_coconut_typevar_O_2]:  #76 (line in Coconut source)
    """
    clientStreaming_ :: Connection -> ClientHandler' ClientStreaming (ReaderT Connection m) rpc -> ((NextElem (Input rpc) -> m ()) -> m ()) -> m (Output rpc)
    """  #79 (line in Coconut source)
    return _coconut_tail_call_of(clientStreaming(conn, rpc, action).__fmap__)(_coconut.operator.itemgetter((0)))  #80 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(clientStreaming_)  #72 (line in Coconut source)


_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #83 (line in Coconut source)
_coconut_typevar_R_1 = _coconut.typing.TypeVar("_coconut_typevar_R_1", infer_variance=True)  #83 (line in Coconut source)

@_coconut_tco  #91 (line in Coconut source)
def serverStreaming(  #83 (line in Coconut source)
    conn: Connection,  #84 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_4, _coconut_typevar_O_3],  #85 (line in Coconut source)
    x: _coconut_typevar_I_4,  #86 (line in Coconut source)
    action: _coconut.typing.Callable[[IO[AnyNextElem[_coconut_typevar_O_3]]], IO[_coconut_typevar_R_1]]  #87 (line in Coconut source)
    ) -> IO[_coconut_typevar_R_1]:  #88 (line in Coconut source)
    """
    serverStreaming :: Connection -> ClientHandler' ServerStreaming (ReaderT Connection m) rpc -> Input rpc -> (m (NextElem (Output rpc)) -> m r) -> m r
    """  #91 (line in Coconut source)
    checkStreamingType(rpc, ServerStreaming())  #92 (line in Coconut source)

    @do  #94 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Call": lambda: not TYPE_CHECKING and Call, "_coconut_typevar_I_4": lambda: not TYPE_CHECKING and _coconut_typevar_I_4, "_coconut_typevar_O_3": lambda: not TYPE_CHECKING and _coconut_typevar_O_3, "IO": lambda: not TYPE_CHECKING and IO, "_coconut_typevar_R_1": lambda: not TYPE_CHECKING and _coconut_typevar_R_1})  #95 (line in Coconut source)
    async def run(rpcCall: Call[_coconut_typevar_I_4, _coconut_typevar_O_3]) -> IO[_coconut_typevar_R_1]:  #95 (line in Coconut source)
        await sendFinalInput(rpcCall, x)  #96 (line in Coconut source)
        return action(recvNextOutputElem(rpcCall))  #97 (line in Coconut source)


    return _coconut_tail_call_of(withRPC)(conn, defaultCallParams, rpc, run)  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(serverStreaming)  #83 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #102 (line in Coconut source)
_coconut_typevar_R_2 = _coconut.typing.TypeVar("_coconut_typevar_R_2", infer_variance=True)  #102 (line in Coconut source)

@_coconut_tco  #109 (line in Coconut source)
def biDiStreaming(  #102 (line in Coconut source)
    conn: Connection,  #103 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_5, _coconut_typevar_O_4],  #104 (line in Coconut source)
    action: _coconut.typing.Callable[[_coconut.typing.Callable[[AnyNextElem[_coconut_typevar_I_5]], IO[T.Any]], IO[AnyNextElem[_coconut_typevar_O_4]]], IO[_coconut_typevar_R_2]]  #105 (line in Coconut source)
    ) -> IO[_coconut_typevar_R_2]:  #106 (line in Coconut source)
    """
    biDiStreaming :: Connection -> ClientHandler' BiDiStreaming (ReaderT Connection m) rpc -> ((NextElem (Input rpc) -> m ()) -> m (NextElem (Output rpc)) -> m r) -> m r
    """  #109 (line in Coconut source)
    checkStreamingType(rpc, BiDiStreaming())  #110 (line in Coconut source)
    return _coconut_tail_call_of(withRPC)(  #111 (line in Coconut source)
        conn,  #112 (line in Coconut source)
        defaultCallParams,  #113 (line in Coconut source)
        rpc,  #114 (line in Coconut source)
        lambda rpcCall: action(_next(rpcCall), recvNextOutputElem(rpcCall)))  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(biDiStreaming)  #102 (line in Coconut source)


__all__ = [  #119 (line in Coconut source)
    "biDiStreaming",  #120 (line in Coconut source)
    "clientStreaming",  #121 (line in Coconut source)
    "clientStreaming_",  #122 (line in Coconut source)
    "nonStreaming",  #123 (line in Coconut source)
    "serverStreaming"]  #124 (line in Coconut source)
