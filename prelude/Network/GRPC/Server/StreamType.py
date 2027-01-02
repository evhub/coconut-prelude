#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x24864240

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/GRPC/Server/StreamType.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Server.StreamType (the grapesy package): handlers of each kind of
procedure, which don't need to know about calls.

    handlers = [
        mkNonStreaming(sayHello, req => IO.__pure__(HelloReply("Hello " + req.name))),
        mkServerStreaming(listFeatures, findFeatures),
    ]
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.do_notation import do  #13 (line in Coconut source)
from prelude.base.io import IO  #14 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import AnyNextElem  #15 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import toStreamElem  #15 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import Call  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import recvFinalInput  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import recvNextInputElem  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import sendFinalOutput  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import sendOutput  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Handler import RpcHandler  #19 (line in Coconut source)
from prelude.Network.GRPC.Server.Handler import mkRpcHandler  #19 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import RPC  #20 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import BiDiStreaming  #20 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import ClientStreaming  #20 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import NonStreaming  #20 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import ServerStreaming  #20 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import checkStreamingType  #20 (line in Coconut source)


_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #30 (line in Coconut source)

def _next(rpcCall: Call[T.Any, _coconut_typevar_O_0]) -> _coconut.typing.Callable[[AnyNextElem[_coconut_typevar_O_0]], IO[T.Any]]:  #30 (line in Coconut source)
    return (lambda elem: sendOutput(rpcCall, toStreamElem((), elem)))  #31 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_next)  #30 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #35 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #35 (line in Coconut source)

@_coconut_tco  #38 (line in Coconut source)
def mkNonStreaming(rpc: RPC[_coconut_typevar_I_0, _coconut_typevar_O_1], handler: _coconut.typing.Callable[[_coconut_typevar_I_0], IO[_coconut_typevar_O_1]]) -> RpcHandler[_coconut_typevar_I_0, _coconut_typevar_O_1]:  #35 (line in Coconut source)
    """
    mkNonStreaming :: SupportsStreamingType rpc NonStreaming => (Input rpc -> m (Output rpc)) -> ServerHandler' NonStreaming m rpc
    """  #38 (line in Coconut source)
    checkStreamingType(rpc, NonStreaming())  #39 (line in Coconut source)

    @do  #41 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Call": lambda: not TYPE_CHECKING and Call, "_coconut_typevar_I_0": lambda: not TYPE_CHECKING and _coconut_typevar_I_0, "_coconut_typevar_O_1": lambda: not TYPE_CHECKING and _coconut_typevar_O_1, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #42 (line in Coconut source)
    async def run(rpcCall: Call[_coconut_typevar_I_0, _coconut_typevar_O_1]) -> IO[T.Any]:  #42 (line in Coconut source)
        x = await recvFinalInput(rpcCall)  #43 (line in Coconut source)
        y = await handler(x)  #44 (line in Coconut source)
        return sendFinalOutput(rpcCall, y)  #45 (line in Coconut source)


    return _coconut_tail_call_of(mkRpcHandler)(rpc, run)  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkNonStreaming)  #35 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #50 (line in Coconut source)

@_coconut_tco  #56 (line in Coconut source)
def mkClientStreaming(  #50 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_1, _coconut_typevar_O_2],  #51 (line in Coconut source)
    handler: _coconut.typing.Callable[[IO[AnyNextElem[_coconut_typevar_I_1]]], IO[_coconut_typevar_O_2]]  #52 (line in Coconut source)
    ) -> RpcHandler[_coconut_typevar_I_1, _coconut_typevar_O_2]:  #53 (line in Coconut source)
    """
    mkClientStreaming :: SupportsStreamingType rpc ClientStreaming => (IO (NextElem (Input rpc)) -> m (Output rpc)) -> ServerHandler' ClientStreaming m rpc
    """  #56 (line in Coconut source)
    checkStreamingType(rpc, ClientStreaming())  #57 (line in Coconut source)

    @do  #59 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Call": lambda: not TYPE_CHECKING and Call, "_coconut_typevar_I_1": lambda: not TYPE_CHECKING and _coconut_typevar_I_1, "_coconut_typevar_O_2": lambda: not TYPE_CHECKING and _coconut_typevar_O_2, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #60 (line in Coconut source)
    async def run(rpcCall: Call[_coconut_typevar_I_1, _coconut_typevar_O_2]) -> IO[T.Any]:  #60 (line in Coconut source)
        y = await handler(recvNextInputElem(rpcCall))  #61 (line in Coconut source)
        return sendFinalOutput(rpcCall, y)  #62 (line in Coconut source)


    return _coconut_tail_call_of(mkRpcHandler)(rpc, run)  #64 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkClientStreaming)  #50 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #67 (line in Coconut source)
_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #67 (line in Coconut source)

@_coconut_tco  #74 (line in Coconut source)
def mkServerStreaming(  #67 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_2, _coconut_typevar_O_3],  #68 (line in Coconut source)
    handler: _coconut.typing.Callable[[_coconut_typevar_I_2, _coconut.typing.Callable[[AnyNextElem[_coconut_typevar_O_3]], IO[T.Any]]], IO[T.Any]]  #69 (line in Coconut source)
    ) -> RpcHandler[_coconut_typevar_I_2, _coconut_typevar_O_3]:  #70 (line in Coconut source)
    """
    mkServerStreaming :: SupportsStreamingType rpc ServerStreaming => (Input rpc -> (NextElem (Output rpc) -> IO ()) -> m ()) -> ServerHandler' ServerStreaming m rpc
    -- which has to end by sending NoNextElem()
    """  #74 (line in Coconut source)
    checkStreamingType(rpc, ServerStreaming())  #75 (line in Coconut source)

    @do  #77 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Call": lambda: not TYPE_CHECKING and Call, "_coconut_typevar_I_2": lambda: not TYPE_CHECKING and _coconut_typevar_I_2, "_coconut_typevar_O_3": lambda: not TYPE_CHECKING and _coconut_typevar_O_3, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #78 (line in Coconut source)
    async def run(rpcCall: Call[_coconut_typevar_I_2, _coconut_typevar_O_3]) -> IO[T.Any]:  #78 (line in Coconut source)
        x = await recvFinalInput(rpcCall)  #79 (line in Coconut source)
        return handler(x, _next(rpcCall))  #80 (line in Coconut source)


    return _coconut_tail_call_of(mkRpcHandler)(rpc, run)  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkServerStreaming)  #67 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #85 (line in Coconut source)
_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #85 (line in Coconut source)

@_coconut_tco  #92 (line in Coconut source)
def mkBiDiStreaming(  #85 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_3, _coconut_typevar_O_4],  #86 (line in Coconut source)
    handler: _coconut.typing.Callable[[IO[AnyNextElem[_coconut_typevar_I_3]], _coconut.typing.Callable[[AnyNextElem[_coconut_typevar_O_4]], IO[T.Any]]], IO[T.Any]]  #87 (line in Coconut source)
    ) -> RpcHandler[_coconut_typevar_I_3, _coconut_typevar_O_4]:  #88 (line in Coconut source)
    """
    mkBiDiStreaming :: SupportsStreamingType rpc BiDiStreaming => (IO (NextElem (Input rpc)) -> (NextElem (Output rpc) -> IO ()) -> m ()) -> ServerHandler' BiDiStreaming m rpc
    -- which has to end by sending NoNextElem()
    """  #92 (line in Coconut source)
    checkStreamingType(rpc, BiDiStreaming())  #93 (line in Coconut source)
    return _coconut_tail_call_of(mkRpcHandler)(  #94 (line in Coconut source)
        rpc, lambda rpcCall: handler(recvNextInputElem(rpcCall), _next(rpcCall)))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkBiDiStreaming)  #85 (line in Coconut source)


__all__ = [  #99 (line in Coconut source)
    "mkBiDiStreaming",  #100 (line in Coconut source)
    "mkClientStreaming",  #101 (line in Coconut source)
    "mkNonStreaming",  #102 (line in Coconut source)
    "mkServerStreaming"]  #103 (line in Coconut source)
