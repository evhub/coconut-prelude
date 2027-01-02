#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc258b62a

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/GRPC/Server/Handler.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Server.Handler (the grapesy package): what answers calls, and
which requests are calls.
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Either  #10 (line in Coconut source)
from prelude.base.types import Just  #10 (line in Coconut source)
from prelude.base.types import Left  #10 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import Nothing  #10 (line in Coconut source)
from prelude.base.types import Right  #10 (line in Coconut source)
from prelude.Control.Exception import throwIO  #11 (line in Coconut source)
from prelude.Control.Exception import try_  #11 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #12 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #13 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #14 (line in Coconut source)
from prelude.Network.GRPC.Internal import CallSetupUnsupportedCompression  #15 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import Call  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import CallSetupInvalidRequestHeaders  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import ServerParams  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import finishCall  #16 (line in Coconut source)
from prelude.Network.GRPC.Server.Call import setupCall  #16 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import buildTrailers  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import grpcExceptionToTrailers  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import prettyInvalidHeaders  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import statusInvalidHeaders  #23 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import RPC  #29 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import rpcPath  #29 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcDeadlineExceeded  #30 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcException  #30 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnimplemented  #30 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Timeout  #33 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import timeoutToMicro  #33 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Aux  #34 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Request  #34 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Respond  #34 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Response  #34 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Server  #34 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import requestMethod  #34 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import requestPath  #34 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import responseBuilder  #34 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import responseNoBody  #34 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import methodPost  #45 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import badRequest400  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import methodNotAllowed405  #46 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #46 (line in Coconut source)
from prelude.System.Timeout import timeout  #47 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #50 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #50 (line in Coconut source)
if TYPE_CHECKING:  #50 (line in Coconut source)
    class _coconut_data_fields_RpcHandler(_coconut.typing.Tuple['RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]', '_coconut.typing.Callable[[Call[_coconut_typevar_I_0, _coconut_typevar_O_0]], IO[T.Any]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #50 (line in Coconut source)
        __match_args__ = ('handlerRPC', 'runRpcHandler')  #50 (line in Coconut source)
        def __new__(cls,  #50 (line in Coconut source)
            handlerRPC: 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]',  #51 (line in Coconut source)
            runRpcHandler: '_coconut.typing.Callable[[Call[_coconut_typevar_I_0, _coconut_typevar_O_0]], IO[T.Any]]'):  #52 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def handlerRPC(self) -> 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
        @_coconut.property  #50 (line in Coconut source)
        def runRpcHandler(self) -> '_coconut.typing.Callable[[Call[_coconut_typevar_I_0, _coconut_typevar_O_0]], IO[T.Any]]':  #50 (line in Coconut source)
            raise _coconut.NotImplementedError()  #50 (line in Coconut source)
else:  #50 (line in Coconut source)
    class _coconut_data_fields_RpcHandler(_coconut.NamedTuple("RpcHandler", [("handlerRPC", 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]'), ("runRpcHandler", '_coconut.typing.Callable[[Call[_coconut_typevar_I_0, _coconut_typevar_O_0]], IO[T.Any]]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #50 (line in Coconut source)
        __slots__ = ()  #50 (line in Coconut source)
class RpcHandler(_coconut_data_fields_RpcHandler[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #50 (line in Coconut source)
    """
    data RpcHandler m rpc
    -- (any of them go together in a list, so SomeRpcHandler is the same here)
    """  #57 (line in Coconut source)


    __slots__ = ()  #50 (line in Coconut source)
    _coconut_is_data = True  #50 (line in Coconut source)
    __match_args__ = ('handlerRPC', 'runRpcHandler')  #50 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #50 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #50 (line in Coconut source)
    def __eq__(self, other):  #50 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #50 (line in Coconut source)
    def __hash__(self):  #50 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #50 (line in Coconut source)
    if not TYPE_CHECKING:  #50 (line in Coconut source)
        handlerRPC: RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]  #50 (line in Coconut source)
        runRpcHandler: _coconut.typing.Callable[[Call[_coconut_typevar_I_0, _coconut_typevar_O_0]], IO[T.Any]]  #50 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #50 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #50 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #50 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #50 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #50 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #50 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (handlerRPC, runRpcHandler,) = _coconut.data_field_getters(2)  #50 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #50 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('handlerRPC', 'runRpcHandler'))  #50 (line in Coconut source)

if TYPE_CHECKING:  #60 (line in Coconut source)
    SomeRpcHandler = _coconut.TypeAliasType("SomeRpcHandler", 'RpcHandler[T.Any, T.Any]')  # type: _coconut.typing.TypeAlias  #60 (line in Coconut source)
else:  #60 (line in Coconut source)
    SomeRpcHandler = _coconut_type_alias('SomeRpcHandler', 'RpcHandler[T.Any, T.Any]', _coconut.globals())  #60 (line in Coconut source)



_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #63 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #63 (line in Coconut source)

def mkRpcHandler(  #63 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_1, _coconut_typevar_O_1],  #64 (line in Coconut source)
    handler: _coconut.typing.Callable[[Call[_coconut_typevar_I_1, _coconut_typevar_O_1]], IO[T.Any]]  #65 (line in Coconut source)
    ) -> RpcHandler[_coconut_typevar_I_1, _coconut_typevar_O_1]:  #66 (line in Coconut source)
    """
    mkRpcHandler :: (Call rpc -> IO ()) -> RpcHandler IO rpc
    -- the handler sends and receives messages in any order, and has to end
    --  with a final output or trailers
    """  #71 (line in Coconut source)
    return RpcHandler(rpc, handler)  #72 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkRpcHandler)  #63 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #75 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #75 (line in Coconut source)

def hoistRpcHandler(  #75 (line in Coconut source)
    func: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]],  #76 (line in Coconut source)
    handler: RpcHandler[_coconut_typevar_I_2, _coconut_typevar_O_2]  #77 (line in Coconut source)
    ) -> RpcHandler[_coconut_typevar_I_2, _coconut_typevar_O_2]:  #78 (line in Coconut source)
    """
    hoistRpcHandler :: (forall a. m a -> n a) -> RpcHandler m rpc -> RpcHandler n rpc
    """  #81 (line in Coconut source)
    return RpcHandler(handler.handlerRPC, lambda rpcCall: func(handler.runRpcHandler(rpcCall)))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(hoistRpcHandler)  #75 (line in Coconut source)


def mkGrpcServer(params: ServerParams, handlers: _coconut.typing.Iterable[RpcHandler[T.Any, T.Any]]) -> Server:  #85 (line in Coconut source)
    """
    mkGrpcServer :: ServerParams -> [SomeRpcHandler IO] -> Server
    -- (Haskell's is in IO)
    """  #89 (line in Coconut source)
    table = frozendict({rpcPath(handler.handlerRPC): handler for handler in handlers})  #90 (line in Coconut source)

    @_coconut_tco  #92 (line in Coconut source)
    def server(req: Request, _aux: Aux, respond: Respond) -> IO[T.Any]:  #92 (line in Coconut source)
        return _coconut_tail_call_of(params.serverTopLevel)(_request(params, table, req, respond))  #93 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(server, None, lambda: {"Request": lambda: Request, "Aux": lambda: Aux, "Respond": lambda: Respond, "IO": lambda: IO, "T": lambda: T})  #92 (line in Coconut source)


    return server  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mkGrpcServer)  #85 (line in Coconut source)


@do  #98 (line in Coconut source)
@_coconut_lazy_annotated  #99 (line in Coconut source)
async def _request(  #99 (line in Coconut source)
    params: ServerParams,  #100 (line in Coconut source)
    table: T.Mapping[bytes, RpcHandler[T.Any, T.Any]],  #101 (line in Coconut source)
    req: Request,  #102 (line in Coconut source)
    respond: Respond  #103 (line in Coconut source)
    ) -> IO[T.Any]:  #104 (line in Coconut source)
    found = _handler(params, table, req)  #105 (line in Coconut source)
    _coconut_case_match_to_0 = found  #106 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
    if TYPE_CHECKING:  #107 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #107 (line in Coconut source)
        _coconut_match_set_name_response = _coconut.unmatched  #107 (line in Coconut source)
        response = _coconut.unmatched  #107 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #107 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #107 (line in Coconut source)
            _coconut_match_set_name_response = _coconut_match_temp_0[0]  #107 (line in Coconut source)
            _coconut_case_match_check_0 = True  #107 (line in Coconut source)
    if _coconut_case_match_check_0:  #107 (line in Coconut source)
        response = _coconut_match_set_name_response  #107 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #107 (line in Coconut source)
        return respond(response, [])  #108 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #109 (line in Coconut source)
        if TYPE_CHECKING:  #109 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #109 (line in Coconut source)
            _coconut_match_set_name_handler = _coconut.unmatched  #109 (line in Coconut source)
            handler = _coconut.unmatched  #109 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #109 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #109 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #109 (line in Coconut source)
                _coconut_match_set_name_handler = _coconut_match_temp_1[0]  #109 (line in Coconut source)
                _coconut_case_match_check_0 = True  #109 (line in Coconut source)
        if _coconut_case_match_check_0:  #109 (line in Coconut source)
            handler = _coconut_match_set_name_handler  #109 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #109 (line in Coconut source)
            started = await try_(setupCall(params, handler.handlerRPC, req, respond))  #110 (line in Coconut source)
            return (  #111 (line in Coconut source)
                _handled(started.x, handler)  #112 (line in Coconut source)
                if (isinstance)(started, Right)  #113 (line in Coconut source)
                else _not_started(params, respond, started.x))  #114 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #106 (line in Coconut source)
        if TYPE_CHECKING:  #106 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #106 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #106 (line in Coconut source)
                _coconut.match_already_handled()  #106 (line in Coconut source)
            else:  #106 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #106 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #106 (line in Coconut source)
            assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Left, 1)[0] or Left, _coconut.unhandled_data_type(Right, 1)[0] or Right))  #106 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _plain(status: T.Any, headers: T.Any, body: bytes) -> Response:  #118 (line in Coconut source)
    return _coconut_tail_call_of(responseBuilder)(  #118 (line in Coconut source)
        status, headers, byteString(body))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_plain)  #118 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def _handler(  #123 (line in Coconut source)
    params: ServerParams,  #124 (line in Coconut source)
    table: T.Mapping[bytes, RpcHandler[T.Any, T.Any]],  #125 (line in Coconut source)
    req: Request  #126 (line in Coconut source)
    ) -> Either[Response, RpcHandler[T.Any, T.Any]]:  #127 (line in Coconut source)
    method = fromMaybe(b"", requestMethod(req))  #128 (line in Coconut source)
    path = fromMaybe(b"", requestPath(req))  #129 (line in Coconut source)
    if method != methodPost:  #130 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_plain(methodNotAllowed405, [(mk(b"Allow"), b"POST"),], (  #131 (line in Coconut source)
            b"Unexpected :method " + method  #132 (line in Coconut source)
            + b".\nThe only method supported by gRPC is POST.\n")))  #133 (line in Coconut source)
    parts = path.split(b"/")  #135 (line in Coconut source)
    if len(parts) != 3 or parts[0] or not (parts[1] and parts[2]):  #136 (line in Coconut source)
        return _coconut_tail_call_of(Left)(_plain(badRequest400, [], b"Invalid path " + path))  #137 (line in Coconut source)
    _coconut_where_name_0 = ((lambda _coconut_obj: _coconut_obj.decode("utf-8", "replace")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8", "replace"))  #149 (line in Coconut source)


    if path in table:  #140 (line in Coconut source)
        return _coconut_tail_call_of(Right)(table[path])  #139 (line in Coconut source)
    return _coconut_tail_call_of(Left)(responseNoBody(ok200, list(buildTrailers(  #141 (line in Coconut source)
            None,  #142 (line in Coconut source)
            params.serverContentType,  #143 (line in Coconut source)
            grpcExceptionToTrailers(GrpcException(GrpcUnimplemented(), Just(  #144 (line in Coconut source)
                f"Method {_coconut_where_name_0(parts[1])}.{_coconut_where_name_0(parts[2])} not implemented")))))))  #145 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handler)  #123 (line in Coconut source)


@do  #152 (line in Coconut source)
@_coconut_lazy_annotated  #153 (line in Coconut source)
async def _not_started(  #153 (line in Coconut source)
    params: ServerParams,  #154 (line in Coconut source)
    respond: Respond,  #155 (line in Coconut source)
    err: BaseException  #156 (line in Coconut source)
    ) -> IO[T.Any]:  #157 (line in Coconut source)
    await respond(_refusal(err), [])  #158 (line in Coconut source)
    return throwIO(err)  #159 (line in Coconut source)



if TYPE_CHECKING:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    def _refusal(err: BaseException) -> Response:  #162 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, CallSetupInvalidRequestHeaders, 'CallSetupInvalidRequestHeaders', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
        if _coconut.isinstance(err, CallSetupInvalidRequestHeaders):  #164 (line in Coconut source)
            invalid = _coconut.data_fields_tuple(_coconut.fields_of(CallSetupInvalidRequestHeaders)(err))[0]  #164 (line in Coconut source)
            return _plain(  #164 (line in Coconut source)
                statusInvalidHeaders(invalid), [], prettyInvalidHeaders(invalid))  #165 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(CallSetupUnsupportedCompression, _coconut.typing.cast(CallSetupUnsupportedCompression, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #167 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_0):  #167 (line in Coconut source)
            _coconut_case_err_0 = err  #167 (line in Coconut source)
            return _plain(  #167 (line in Coconut source)
                badRequest400, [], f"Unsupported compression: {_coconut_case_err_0}".encode())  #168 (line in Coconut source)
        return _raise(err)  #170 (line in Coconut source)


else:  #162 (line in Coconut source)
    @_coconut_tco  #162 (line in Coconut source)
    @_coconut_match_params('0 err', {"err": 'BaseException', "return": 'Response'})  #162 (line in Coconut source)
    def _refusal(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #162 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #162 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #162 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #162 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #162 (line in Coconut source)
        if not _coconut_match_check_0:  #164 (line in Coconut source)
            if _coconut_match_args_len == 1:  #164 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #164 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, CallSetupInvalidRequestHeaders if TYPE_CHECKING or _coconut_type(CallSetupInvalidRequestHeaders) is _coconut_type else _coconut_checkable(CallSetupInvalidRequestHeaders)):  #164 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, CallSetupInvalidRequestHeaders, 'CallSetupInvalidRequestHeaders', 1)  # type: _coconut_matched_fields  #164 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #164 (line in Coconut source)
                        _coconut_match_set_name_invalid = _coconut_match_temp_3[0]  #164 (line in Coconut source)
                        if not _coconut_match_kwargs:  #164 (line in Coconut source)
                            _coconut_match_check_0 = True  #164 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #164 (line in Coconut source)
                        _coconut_match_check_0 = None  #164 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, CallSetupInvalidRequestHeaders, 'CallSetupInvalidRequestHeaders', 1, ())  #164 (line in Coconut source)
            if _coconut_match_check_0:  #164 (line in Coconut source)
                invalid = _coconut_match_set_name_invalid  #164 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(  #164 (line in Coconut source)
                    statusInvalidHeaders(invalid), [], prettyInvalidHeaders(invalid))  #165 (line in Coconut source)

        if not _coconut_match_check_0:  #167 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #167 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)):  #167 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #167 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_4, CallSetupUnsupportedCompression):  #167 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_4  #167 (line in Coconut source)
                    if not _coconut_match_kwargs:  #167 (line in Coconut source)
                        _coconut_match_check_0 = True  #167 (line in Coconut source)
            if _coconut_match_check_0:  #167 (line in Coconut source)
                err = _coconut_match_set_name_err  #167 (line in Coconut source)

                return _coconut_tail_call_of(_plain)(  #167 (line in Coconut source)
                    badRequest400, [], f"Unsupported compression: {err}".encode())  #168 (line in Coconut source)

        if not _coconut_match_check_0:  #170 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #170 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)):  #170 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #170 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_5  #170 (line in Coconut source)
                if not _coconut_match_kwargs:  #170 (line in Coconut source)
                    _coconut_match_check_0 = True  #170 (line in Coconut source)
            if _coconut_match_check_0:  #170 (line in Coconut source)
                err = _coconut_match_set_name_err  #170 (line in Coconut source)

                return _coconut_tail_call_of(_raise)(err)  #170 (line in Coconut source)



        if not _coconut_match_check_0:  #162 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _refusal', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #162 (line in Coconut source)




def _raise(err: BaseException) -> T.Any:  #173 (line in Coconut source)
    raise err  #174 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raise)  #173 (line in Coconut source)


@do  #177 (line in Coconut source)
@_coconut_lazy_annotated  #178 (line in Coconut source)
async def _handled(  #178 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #179 (line in Coconut source)
    handler: RpcHandler[T.Any, T.Any]  #180 (line in Coconut source)
    ) -> IO[T.Any]:  #181 (line in Coconut source)
    result = await try_(  #182 (line in Coconut source)
        _within(rpcCall.callRequestHeaders.requestTimeout, IO(  #183 (line in Coconut source)
            lambda: handler.runRpcHandler(rpcCall)  #184 (line in Coconut source)
        ).__bind__(ident)),  #185 (line in Coconut source)
        BaseException)  #186 (line in Coconut source)
    return finishCall(rpcCall, result)  #188 (line in Coconut source)



if TYPE_CHECKING:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def _within(limit: Maybe[Timeout], action: IO[T.Any]) -> IO[T.Any]:  #191 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #191 (line in Coconut source)
            if _coconut.isinstance(limit, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(limit, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #191 (line in Coconut source)
                pass  #191 (line in Coconut source)
            else:  #191 (line in Coconut source)
                _coconut.match_must_be_total(limit)  #191 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #193 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #193 (line in Coconut source)
        if _coconut.is_instance(limit, _coconut_case_instance_1):  #193 (line in Coconut source)
            return action  #193 (line in Coconut source)
        if _coconut.isinstance(limit, Just):  #194 (line in Coconut source)
            _coconut_case_limit_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(limit))[0]  #194 (line in Coconut source)
            return timeout(timeoutToMicro(_coconut_case_limit_0), action).__bind__(  #194 (line in Coconut source)
                lambda result: (  #195 (line in Coconut source)
                    IO.__pure__(result.x)  #196 (line in Coconut source)
                    if (isinstance)(result, Just)  #197 (line in Coconut source)
                    else throwIO(GrpcException(GrpcDeadlineExceeded()))))  #198 (line in Coconut source)


        raise _coconut.NotImplementedError  #191 (line in Coconut source)
else:  #191 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    @_coconut_match_params('1 limit, action', {"limit": 'Maybe[Timeout]', "action": 'IO[T.Any]', "return": 'IO[T.Any]'})  #191 (line in Coconut source)
    def _within(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #191 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #191 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #191 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #191 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #191 (line in Coconut source)
        if not _coconut_match_check_1:  #193 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #193 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)):  #193 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[0]  #193 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #193 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #193 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_6, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #193 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_7  #193 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #193 (line in Coconut source)
                        if not _coconut_match_kwargs:  #193 (line in Coconut source)
                            _coconut_match_check_1 = True  #193 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #193 (line in Coconut source)
                        _coconut_match_check_1 = None  #193 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Nothing, 'Nothing', 0, ())  #193 (line in Coconut source)
            if _coconut_match_check_1:  #193 (line in Coconut source)
                action = _coconut_match_set_name_action  #193 (line in Coconut source)

                return action  #193 (line in Coconut source)

        if not _coconut_match_check_1:  #194 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #194 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("action" in _coconut_match_kwargs)):  #194 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0]  #194 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("action")  #194 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #194 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #194 (line in Coconut source)
                    _coconut_match_set_name_action = _coconut_match_temp_10  #194 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #194 (line in Coconut source)
                        _coconut_match_set_name_limit = _coconut_match_temp_11[0]  #194 (line in Coconut source)
                        if not _coconut_match_kwargs:  #194 (line in Coconut source)
                            _coconut_match_check_1 = True  #194 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #194 (line in Coconut source)
                        _coconut_match_check_1 = None  #194 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #194 (line in Coconut source)
            if _coconut_match_check_1:  #194 (line in Coconut source)
                limit = _coconut_match_set_name_limit  #194 (line in Coconut source)
                action = _coconut_match_set_name_action  #194 (line in Coconut source)

                return _coconut_tail_call_of(timeout(timeoutToMicro(limit), action).__bind__)(  #194 (line in Coconut source)
                    lambda result: (  #195 (line in Coconut source)
                        IO.__pure__(result.x)  #196 (line in Coconut source)
                        if (isinstance)(result, Just)  #197 (line in Coconut source)
                        else throwIO(GrpcException(GrpcDeadlineExceeded()))))  #198 (line in Coconut source)



        if not _coconut_match_check_1:  #191 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _within', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #191 (line in Coconut source)




__all__ = [  #203 (line in Coconut source)
    "hoistRpcHandler",  #204 (line in Coconut source)
    "mkGrpcServer",  #205 (line in Coconut source)
    "mkRpcHandler",  #206 (line in Coconut source)
    "RpcHandler",  #207 (line in Coconut source)
    "SomeRpcHandler"]  #208 (line in Coconut source)
