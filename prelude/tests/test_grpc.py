#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc10f6e2d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_grpc.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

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

import time as _time  #1 (line in Coconut source)
if TYPE_CHECKING:  #2 (line in Coconut source)
    import typing as T  #2 (line in Coconut source)
else:  #2 (line in Coconut source)
    try:  #2 (line in Coconut source)
        T = _coconut.typing  #2 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #2 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #2 (line in Coconut source)

from prelude.base.do_notation import do  #4 (line in Coconut source)
from prelude.base.foldable import mapM_  #5 (line in Coconut source)
from prelude.base.io import IO  #6 (line in Coconut source)
from prelude.base.io import unIO  #6 (line in Coconut source)
from prelude.base.types import Just  #7 (line in Coconut source)
from prelude.base.types import Left  #7 (line in Coconut source)
from prelude.base.types import Maybe  #7 (line in Coconut source)
from prelude.base.types import Right  #7 (line in Coconut source)
from prelude.base.types import nothing  #7 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #10 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import mapConcurrently  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newEmptyMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import putMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import takeMVar  #12 (line in Coconut source)
from prelude.Control.Exception import throwIO  #15 (line in Coconut source)
from prelude.Control.Exception import try_  #15 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #16 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #17 (line in Coconut source)
from prelude.Data.IORef import IORef  #18 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #18 (line in Coconut source)
from prelude.Data.IORef import newIORef  #18 (line in Coconut source)
from prelude.Data.IORef import readIORef  #18 (line in Coconut source)
from prelude.Data.Maybe import fromJust  #21 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #21 (line in Coconut source)
from prelude.Network.GRPC.Client import Address  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import CallHasEnded  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import CallParams  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import CallSetupInvalidResponseHeaders  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import ConnParams  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import Connection  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import ConnectionOutOfScope  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import DoReconnect  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import Microsecond  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import Millisecond  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import NoServerValidation  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import Reconnect  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import ReconnectPolicy  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import ReconnectToNew  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import ServerDisconnected  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import ServerInsecure  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import ServerSecure  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import Timeout  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import ValidateServer  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import biDiStreaming  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import clientStreaming_  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import defaultCallParams  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import defaultConnParams  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import dontReconnect  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import expectCancellation  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import exponentialBackoff  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import nonStreaming  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import recvFinalOutput  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import recvNextOutput  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import recvOutput  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import recvOutputWithMeta  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import recvResponseInitialMetadata  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import recvResponseMetadata  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import recvTrailers  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import sendEndOfInput  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import sendFinalInput  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import sendInputWithMeta  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import sendNextInput  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import serverStreaming  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import setOnCancellation  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import waitForTrailers  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import withConnection  #22 (line in Coconut source)
from prelude.Network.GRPC.Client import withRPC  #22 (line in Coconut source)
from prelude.Network.GRPC.Common import BiDiStreaming  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import ClientStreaming  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import CustomMetadata  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import FinalElem  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcCancelled  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcDeadlineExceeded  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcException  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcInternal  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcInvalidArgument  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcNotFound  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcUnauthenticated  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcUnimplemented  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import GrpcUnknown  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import JsonRpc  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import NextElem  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import NoMoreElems  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import NoNextElem  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import NonStreaming  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import OutboundMeta  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import Protobuf  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import RawRpc  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import RecvAfterFinal  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import SendAfterFinal  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import ServerStreaming  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import StreamElem  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import TooFewInputs  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import TooFewOutputs  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import TooManyInputs  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import TooManyOutputs  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import UnexpectedTrailersOnly  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import defaultHTTP2Settings  #67 (line in Coconut source)
from prelude.Network.GRPC.Common import throwGrpcError  #67 (line in Coconut source)
import prelude.Network.GRPC.Common.Compression as Compr  #101 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import collect  #102 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import forM_  #102 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import whileNext_  #102 (line in Coconut source)
from prelude.Network.GRPC.Common.Protobuf import ProtobufError  #103 (line in Coconut source)
from prelude.Network.GRPC.Common.Protobuf import pack  #103 (line in Coconut source)
from prelude.Network.GRPC.Common.Protobuf import throwProtobufErrorHom  #103 (line in Coconut source)
from prelude.Network.GRPC.Common.Protobuf import toProtobufErrorHom  #103 (line in Coconut source)
from prelude.Network.GRPC.Common.Protobuf import unpack  #103 (line in Coconut source)
import prelude.Network.GRPC.Server as Server  #106 (line in Coconut source)
from prelude.Network.GRPC.Server import ClientDisconnected  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import HandlerTerminated  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import InsecureConfig  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import ResponseAlreadyInitiated  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import RpcHandler  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import SecureConfig  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import ServerConfig  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import ServerParams  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import forkServer  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import getServerPort  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import mkBiDiStreaming  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import mkClientStreaming  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import mkGrpcServer  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import mkNonStreaming  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import mkRpcHandler  #107 (line in Coconut source)
from prelude.Network.GRPC.Server import mkServerStreaming  #107 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Response  #125 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Trailers  #125 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import responseBuilder  #125 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import responseStreamingIface  #125 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import setResponseTrailersMaker  #125 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import NextTrailersMaker  #132 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import badRequest400  #133 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #133 (line in Coconut source)
import prelude.Network.HTTP2.TLS.Client as HTTP2  #134 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import getResponseBodyChunk  #135 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import requestBuilder  #135 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import responseHeaders  #135 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import responseStatus  #135 (line in Coconut source)
from prelude.System.Timeout import timeout  #138 (line in Coconut source)
from prelude.tests.helpers import certificate  #139 (line in Coconut source)
import pytest  #140 (line in Coconut source)


class HelloRequest(_coconut.NamedTuple("HelloRequest", [("name", 'str')])):  #143 (line in Coconut source)
    __slots__ = ()  #143 (line in Coconut source)
    _coconut_is_data = True  #143 (line in Coconut source)
    __match_args__ = ('name',)  #143 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #143 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #143 (line in Coconut source)
    def __eq__(self, other):  #143 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #143 (line in Coconut source)
    def __hash__(self):  #143 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        name: str  #143 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #143 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #143 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #143 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #143 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #143 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name,) = _coconut.data_field_getters(1)  #143 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #143 (line in Coconut source)
    def __new__(cls, name: str=""):  #143 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (name,))  #143 (line in Coconut source)
    if not TYPE_CHECKING:  #143 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #143 (line in Coconut source)
        _field_defaults = {"name": __new__.__defaults__[0]}  #143 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name',))  #143 (line in Coconut source)


class HelloReply(_coconut.NamedTuple("HelloReply", [("message", 'str')])):  #146 (line in Coconut source)
    __slots__ = ()  #146 (line in Coconut source)
    _coconut_is_data = True  #146 (line in Coconut source)
    __match_args__ = ('message',)  #146 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #146 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #146 (line in Coconut source)
    def __eq__(self, other):  #146 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #146 (line in Coconut source)
    def __hash__(self):  #146 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        message: str  #146 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #146 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #146 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #146 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #146 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #146 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message,) = _coconut.data_field_getters(1)  #146 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #146 (line in Coconut source)
    def __new__(cls, message: str=""):  #146 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (message,))  #146 (line in Coconut source)
    if not TYPE_CHECKING:  #146 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0]}  #146 (line in Coconut source)
        _field_defaults = {"message": __new__.__defaults__[0]}  #146 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message',))  #146 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _greeter(name: str, tp: T.Any) -> T.Any:  #149 (line in Coconut source)
    return _coconut_tail_call_of(Protobuf)(  #149 (line in Coconut source)
        "helloworld.Greeter", name, HelloRequest, HelloReply, tp)  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_greeter)  #149 (line in Coconut source)


sayHello = _greeter("SayHello", NonStreaming())  #154 (line in Coconut source)
many = _greeter("Many", ServerStreaming())  #155 (line in Coconut source)
together = _greeter("Together", ClientStreaming())  #156 (line in Coconut source)
chat = _greeter("Chat", BiDiStreaming())  #157 (line in Coconut source)
raw = RawRpc("Test", "raw")  #158 (line in Coconut source)

_QUIET = ServerParams(serverTopLevel=ident)  #160 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #163 (line in Coconut source)

@_coconut_tco  #169 (line in Coconut source)
def _served(  #163 (line in Coconut source)
    handlers: _coconut.typing.Sequence[RpcHandler[T.Any, T.Any]],  #164 (line in Coconut source)
    client: _coconut.typing.Callable[[Connection], IO[_coconut_typevar_A_0]],  #165 (line in Coconut source)
    params: ConnParams=defaultConnParams,  #166 (line in Coconut source)
    settings: ServerParams=_QUIET) -> _coconut_typevar_A_0:  #167 (line in Coconut source)
    """What a client gets from a server of these."""  #169 (line in Coconut source)
    return _coconut_tail_call_of(_with_server)(mkGrpcServer(settings, handlers), lambda port: withConnection(  #170 (line in Coconut source)
        params, ServerInsecure(Address("127.0.0.1", port)), client))  #171 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_served)  #163 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #175 (line in Coconut source)

@_coconut_tco  #175 (line in Coconut source)
def _with_server(server: T.Any, action: _coconut.typing.Callable[[int], IO[_coconut_typevar_A_1]]) -> _coconut_typevar_A_1:  #175 (line in Coconut source)
    return _coconut_tail_call_of(_in_time)(forkServer(  #175 (line in Coconut source)
        defaultHTTP2Settings,  #176 (line in Coconut source)
        ServerConfig(Just(InsecureConfig(Just("127.0.0.1"), 0))),  #177 (line in Coconut source)
        server,  #178 (line in Coconut source)
        lambda running: getServerPort(running).__bind__(action)))  #179 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_server)  #175 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #183 (line in Coconut source)

def _in_time(action: IO[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #183 (line in Coconut source)
    result = unIO(timeout(60000000, action))  #184 (line in Coconut source)
    assert (isinstance)(result, Just)  #185 (line in Coconut source)
    return result.x  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_in_time)  #183 (line in Coconut source)


def _error(result: T.Any) -> GrpcException:  #189 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, GrpcException)  #190 (line in Coconut source)
    return result.x  #191 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_error)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _echo(rpcCall: T.Any) -> IO[T.Any]:  #194 (line in Coconut source)
    return _coconut_tail_call_of(Server.recvFinalInput(rpcCall).__bind__)(  #194 (line in Coconut source)
        lambda x: Server.sendFinalOutput(rpcCall, x))  #195 (line in Coconut source)


# The kinds of streaming:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echo)  #194 (line in Coconut source)


@do  #202 (line in Coconut source)
@_coconut_lazy_annotated  #203 (line in Coconut source)
async def _count(req: HelloRequest, send: T.Any) -> IO[T.Any]:  #203 (line in Coconut source)
    await mapM_(lambda i: send(NextElem(HelloReply(f"{req.name}{i}"))), range(3))  #204 (line in Coconut source)
    return send(NoNextElem())  #205 (line in Coconut source)



@do  #208 (line in Coconut source)
@_coconut_lazy_annotated  #209 (line in Coconut source)
async def _reply_to_each(recv: T.Any, send: T.Any) -> IO[T.Any]:  #209 (line in Coconut source)
    await whileNext_(recv, lambda req: send(NextElem(HelloReply(f"re: {req.name}"))))  #210 (line in Coconut source)
    return send(NoNextElem())  #211 (line in Coconut source)



_GREETER: _coconut.typing.Sequence[RpcHandler[T.Any, T.Any]] = [  #214 (line in Coconut source)
    mkNonStreaming(sayHello, lambda req: IO.__pure__(HelloReply(f"Hello {req.name}"))),  #215 (line in Coconut source)
    mkServerStreaming(many, _count),  #216 (line in Coconut source)
    mkClientStreaming(together, lambda recv: collect(recv).__fmap__(  #217 (line in Coconut source)
        lambda reqs: HelloReply("+".join([req.name for req in reqs])))),  #218 (line in Coconut source)
    mkBiDiStreaming(chat, _reply_to_each)]  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #214 (line in Coconut source)


@do  #224 (line in Coconut source)
@_coconut_lazy_annotated  #225 (line in Coconut source)
async def _talk(send: T.Any, recv: T.Any) -> IO[T.Any]:  #225 (line in Coconut source)
    await send(NextElem(HelloRequest("a")))  #226 (line in Coconut source)
    first = await recv  #227 (line in Coconut source)
    await send(NextElem(HelloRequest("b")))  #228 (line in Coconut source)
    second = await recv  #229 (line in Coconut source)
    await send(NoNextElem())  #230 (line in Coconut source)
    third = await recv  #231 (line in Coconut source)
    return IO.__pure__([first, second, third])  #232 (line in Coconut source)



@do  #235 (line in Coconut source)
@_coconut_lazy_annotated  #236 (line in Coconut source)
async def _each_kind(conn: Connection) -> IO[T.Any]:  #236 (line in Coconut source)
    hello = await nonStreaming(conn, sayHello, HelloRequest("you"))  #237 (line in Coconut source)
    counted = await serverStreaming(conn, many, HelloRequest("n"), collect)  #238 (line in Coconut source)
    joined = await clientStreaming_(  #239 (line in Coconut source)
        conn, together, _coconut_partial(forM_, [HelloRequest("x"), HelloRequest("y")]))  #240 (line in Coconut source)
    talked = await biDiStreaming(conn, chat, _talk)  #242 (line in Coconut source)
    return IO.__pure__((hello, list(counted), joined, talked))  #243 (line in Coconut source)



def test_kinds_of_streaming() -> None:  #246 (line in Coconut source)
    hello, counted, joined, talked = _served(_GREETER, _each_kind)  #247 (line in Coconut source)
    assert hello == HelloReply("Hello you")  #248 (line in Coconut source)
    assert counted == [HelloReply("n0"), HelloReply("n1"), HelloReply("n2")]  #249 (line in Coconut source)
    assert joined == HelloReply("x+y")  #250 (line in Coconut source)
    assert talked == [  #251 (line in Coconut source)
        NextElem(HelloReply("re: a")), NextElem(HelloReply("re: b")), NoNextElem()]  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_kinds_of_streaming)  #246 (line in Coconut source)


def test_many_at_once() -> None:  #256 (line in Coconut source)
    names = [HelloRequest(str(i)) for i in range(30)]  #257 (line in Coconut source)
    replies = _served(  #258 (line in Coconut source)
        _GREETER, lambda conn: mapConcurrently(_coconut_partial(nonStreaming, conn, sayHello), names))  #259 (line in Coconut source)
    assert replies == [HelloReply(f"Hello {i}") for i in range(30)]  #261 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_many_at_once)  #256 (line in Coconut source)


def test_wrong_kind_of_streaming() -> None:  #264 (line in Coconut source)
    with pytest.raises(TypeError, match="SayHello isn't ServerStreaming"):  #265 (line in Coconut source)
        mkServerStreaming(sayHello, _count)  #266 (line in Coconut source)
    with pytest.raises(TypeError, match="Many isn't NonStreaming"):  #267 (line in Coconut source)
        nonStreaming(T.cast(T.Any, None), many, HelloRequest(""))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_kind_of_streaming)  #264 (line in Coconut source)


def test_json() -> None:  #271 (line in Coconut source)
    hello = JsonRpc("Greeter", "SayHello", HelloRequest, HelloReply)  #272 (line in Coconut source)
    handler = mkNonStreaming(hello, lambda req: IO.__pure__(HelloReply(req.name * 2)))  #273 (line in Coconut source)
    assert _served(  #274 (line in Coconut source)
        [handler,], _coconut_complex_partial(nonStreaming, {1: hello, 2: HelloRequest("ab")}, 3, ())  #275 (line in Coconut source)
        ) == HelloReply("abab")  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #271 (line in Coconut source)


def test_big_messages() -> None:  #279 (line in Coconut source)
    message = bytes(range(256)) * 8000  #280 (line in Coconut source)
    params = defaultConnParams._replace(connCompression=Compr.none)  #281 (line in Coconut source)
    assert _served(  #282 (line in Coconut source)
        [mkRpcHandler(raw, _echo),], _coconut_complex_partial(nonStreaming, {1: raw, 2: message}, 3, ()), params  #283 (line in Coconut source)
        ) == message  #284 (line in Coconut source)


# Ends of streams:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_big_messages)  #279 (line in Coconut source)


@do  #290 (line in Coconut source)
@_coconut_lazy_annotated  #291 (line in Coconut source)
async def _after_the_end(conn: Connection) -> IO[T.Any]:  #291 (line in Coconut source)
    @do  #292 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #293 (line in Coconut source)
    async def run(rpcCall: T.Any) -> IO[T.Any]:  #293 (line in Coconut source)
        await mapM_(lambda _: sendNextInput(rpcCall, HelloRequest("a")), range(10))  #294 (line in Coconut source)
        await sendEndOfInput(rpcCall)  #295 (line in Coconut source)
        sent = await try_(sendNextInput(rpcCall, HelloRequest("")))  #296 (line in Coconut source)
        out, _metadata = await recvFinalOutput(rpcCall)  #297 (line in Coconut source)
        received = await try_(recvOutput(rpcCall))  #298 (line in Coconut source)
        return IO.__pure__((sent, out, received))  #299 (line in Coconut source)


    return withRPC(conn, defaultCallParams, together, run)  #301 (line in Coconut source)



def test_after_the_end() -> None:  #304 (line in Coconut source)
    sent, out, received = _served(_GREETER, _after_the_end)  #305 (line in Coconut source)
    assert (isinstance)(sent.x, SendAfterFinal)  #306 (line in Coconut source)
    assert out == HelloReply("+".join("a" * 10))  #307 (line in Coconut source)
    assert (isinstance)(received.x, RecvAfterFinal)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_after_the_end)  #304 (line in Coconut source)


@do  #311 (line in Coconut source)
@_coconut_lazy_annotated  #312 (line in Coconut source)
async def _output_then_trailers(rpcCall: T.Any) -> IO[T.Any]:  #312 (line in Coconut source)
    await sendFinalInput(rpcCall, b"x")  #313 (line in Coconut source)
    out = await recvNextOutput(rpcCall)  #314 (line in Coconut source)
    trailers = await recvTrailers(rpcCall)  #315 (line in Coconut source)
    return IO.__pure__((out, trailers))  #316 (line in Coconut source)



def test_trailers_after_final_output() -> None:  #319 (line in Coconut source)
    assert _served(  #320 (line in Coconut source)
        [mkRpcHandler(raw, _echo),],  #321 (line in Coconut source)
        _coconut_complex_partial(withRPC, {1: defaultCallParams, 2: raw, 3: _output_then_trailers}, 4, ())  #322 (line in Coconut source)
        ) == (b"x", ())  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trailers_after_final_output)  #319 (line in Coconut source)


@do  #326 (line in Coconut source)
@_coconut_lazy_annotated  #327 (line in Coconut source)
async def _noting(seen: MVar[T.Any], read: T.Any, rpcCall: T.Any) -> IO[T.Any]:  #327 (line in Coconut source)
    result = await read(rpcCall)  #328 (line in Coconut source)
    await putMVar(seen, result)  #329 (line in Coconut source)
    return Server.sendFinalOutput(rpcCall, b"")  #330 (line in Coconut source)



@_coconut_tco  #333 (line in Coconut source)
def _seen_by(read: T.Any, client: T.Any) -> T.Any:  #333 (line in Coconut source)
    """What a handler gets by reading like this, when a client does that."""  #334 (line in Coconut source)
    seen = unIO(newEmptyMVar)  #335 (line in Coconut source)
    return _coconut_tail_call_of(_served)([mkRpcHandler(raw, _coconut_partial(_noting, seen, read)),], lambda conn: try_(  #336 (line in Coconut source)
        withRPC(conn, defaultCallParams, raw, client)  #337 (line in Coconut source)
        ).__bind__(lambda _: takeMVar(seen)))  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_seen_by)  #333 (line in Coconut source)


@_coconut_tco  #341 (line in Coconut source)
def _two(read: T.Any, then: T.Any, rpcCall: T.Any) -> IO[T.Any]:  #341 (line in Coconut source)
    return _coconut_tail_call_of(read(rpcCall).__bind__)(  #341 (line in Coconut source)
        lambda x: try_(then(rpcCall)).__fmap__(lambda y: (x, y)))  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_two)  #341 (line in Coconut source)


def test_final_input() -> None:  #346 (line in Coconut source)
    client = lambda rpcCall: (  #347 (line in Coconut source)
        sendFinalInput(rpcCall, b"x").__bind__(lambda _: recvFinalOutput(rpcCall)))  #348 (line in Coconut source)
    assert _seen_by(Server.recvInput, client) == FinalElem(b"x", ())  #350 (line in Coconut source)
    assert _seen_by(  #351 (line in Coconut source)
        _coconut_partial(_two, Server.recvNextInput, Server.recvEndOfInput), client  #352 (line in Coconut source)
        ) == (b"x", Right(()))  #353 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_final_input)  #346 (line in Coconut source)


@do  #356 (line in Coconut source)
@_coconut_lazy_annotated  #357 (line in Coconut source)
async def _sends(xs: _coconut.typing.Sequence[bytes], rpcCall: T.Any) -> IO[T.Any]:  #357 (line in Coconut source)
    await mapM_(_coconut_partial(sendNextInput, rpcCall), xs)  #358 (line in Coconut source)
    await sendEndOfInput(rpcCall)  #359 (line in Coconut source)
    return recvFinalOutput(rpcCall)  #360 (line in Coconut source)



def test_wrong_number_of_inputs() -> None:  #363 (line in Coconut source)
    assert (  #364 (line in Coconut source)
        (isinstance)(_seen_by(_coconut_forward_compose(Server.recvFinalInput, try_), _coconut_partial(_sends, [])).x, TooFewInputs))  #365 (line in Coconut source)
    wrong = _seen_by(_coconut_forward_compose(Server.recvFinalInput, try_), _coconut_partial(_sends, [b"a", b"b"])).x  #367 (line in Coconut source)
    assert (isinstance)(wrong, TooManyInputs) and wrong.args == (b"b",)  #368 (line in Coconut source)
    assert _seen_by(Server.recvFinalInput, _coconut_partial(_sends, [b"a",])) == b"a"  #369 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_number_of_inputs)  #363 (line in Coconut source)


@do  #372 (line in Coconut source)
@_coconut_lazy_annotated  #373 (line in Coconut source)
async def _spam(outputs: _coconut.typing.Sequence[bytes], rpcCall: T.Any) -> IO[T.Any]:  #373 (line in Coconut source)
    await mapM_(_coconut_partial(Server.sendNextOutput, rpcCall), outputs)  #374 (line in Coconut source)
    return Server.sendTrailers(rpcCall, [CustomMetadata("x-end", b"1"),])  #375 (line in Coconut source)



@pytest.mark.parametrize("outputs, expected", [  #378 (line in Coconut source)
    ([], TooFewOutputs), ([b"a", b"b"], TooManyOutputs)])  #379 (line in Coconut source)
def test_wrong_number_of_outputs(outputs, expected):  #381 (line in Coconut source)
    result = _served(  #382 (line in Coconut source)
        [mkRpcHandler(raw, _coconut_partial(_spam, outputs)),],  #383 (line in Coconut source)
        lambda conn: try_(nonStreaming(conn, raw, b"")))  #384 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, expected)  #386 (line in Coconut source)



def test_wait_for_trailers() -> None:  #389 (line in Coconut source)
    assert _served(  #390 (line in Coconut source)
        [mkRpcHandler(raw, _coconut_partial(_spam, [b"a",] * 20)),],  #391 (line in Coconut source)
        _coconut_complex_partial(withRPC, {1: defaultCallParams, 2: raw, 3: waitForTrailers}, 4, ())  #392 (line in Coconut source)
        ) == (CustomMetadata("x-end", b"1"),)  #393 (line in Coconut source)


# Metadata:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wait_for_trailers)  #389 (line in Coconut source)


@do  #399 (line in Coconut source)
@_coconut_lazy_annotated  #400 (line in Coconut source)
async def _with_metadata(rpcCall: T.Any) -> IO[T.Any]:  #400 (line in Coconut source)
    given = await Server.getRequestMetadata(rpcCall)  #401 (line in Coconut source)
    await Server.setResponseInitialMetadata(rpcCall, [  #402 (line in Coconut source)
        CustomMetadata("x-initial", b"first"),  #403 (line in Coconut source)
        CustomMetadata("some-bin", bytes(range(256)))])  #404 (line in Coconut source)
    await Server.initiateResponse(rpcCall)  #406 (line in Coconut source)
    late = await try_(Server.setResponseInitialMetadata(rpcCall, []))  #407 (line in Coconut source)
    assert (isinstance)(late, Left) and (isinstance)(late.x, ResponseAlreadyInitiated)  #408 (line in Coconut source)
    await Server.recvFinalInput(rpcCall)  #409 (line in Coconut source)
    return Server.sendFinalOutput(rpcCall, b"out", given)  #410 (line in Coconut source)



@do  #413 (line in Coconut source)
@_coconut_lazy_annotated  #414 (line in Coconut source)
async def _reads_metadata(rpcCall: T.Any) -> IO[T.Any]:  #414 (line in Coconut source)
    initial = await recvResponseInitialMetadata(rpcCall)  # (before any input)  #415 (line in Coconut source)
    await sendFinalInput(rpcCall, b"")  #416 (line in Coconut source)
    out = await recvFinalOutput(rpcCall)  #417 (line in Coconut source)
    return IO.__pure__((initial, out))  #418 (line in Coconut source)



def test_metadata() -> None:  #421 (line in Coconut source)
    sent = (  #422 (line in Coconut source)
        CustomMetadata("x-a", b"1"),  #423 (line in Coconut source)
        CustomMetadata("x-a", b"2"),  #424 (line in Coconut source)
        CustomMetadata("b-bin", b"\0"))  #425 (line in Coconut source)
    assert _served(  #427 (line in Coconut source)
        [mkRpcHandler(raw, _with_metadata),],  #428 (line in Coconut source)
        _coconut_complex_partial(withRPC, {1: CallParams(callRequestMetadata=sent), 2: raw, 3: _reads_metadata}, 4, ())  #429 (line in Coconut source)
        ) == ((  #430 (line in Coconut source)
            CustomMetadata("x-initial", b"first"),  #432 (line in Coconut source)
            CustomMetadata("some-bin", bytes(range(256)))),  #433 (line in Coconut source)
        (b"out", sent))  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_metadata)  #421 (line in Coconut source)


@pytest.mark.parametrize("calls, trailers, size", [  #439 (line in Coconut source)
    (1, 2, 1000),  #440 (line in Coconut source)
    (3, 2, 1000),  #441 (line in Coconut source)
    (1, 2, 4000),  #442 (line in Coconut source)
    (3, 40, 100),  #443 (line in Coconut source)
    (2, 80, 100),  #444 (line in Coconut source)
    (1, 200, 100)])  #445 (line in Coconut source)
def test_long_trailers(calls, trailers, size):  #447 (line in Coconut source)
    metadata = tuple([  #448 (line in Coconut source)
        CustomMetadata(f"trailer{i:03}-bin", bytes([i,]) * size) for i in range(trailers)])  #449 (line in Coconut source)
    handler = mkRpcHandler(raw, lambda rpcCall: Server.recvFinalInput(rpcCall).__bind__(  #451 (line in Coconut source)
        lambda _: Server.sendFinalOutput(rpcCall, b"", metadata)))  #452 (line in Coconut source)
    client = lambda rpcCall: (  #454 (line in Coconut source)
        sendFinalInput(rpcCall, b"").__bind__(lambda _: recvFinalOutput(rpcCall)))  #455 (line in Coconut source)
    assert _served([handler,], lambda conn: mapM_(lambda _: (  #457 (line in Coconut source)
        withRPC(conn, defaultCallParams, raw, client).__fmap__(_coconut_partial(_same, metadata)))  #458 (line in Coconut source)
        , range(calls))) == ()  #459 (line in Coconut source)



def _same(expected: T.Any, result: T.Any) -> None:  #462 (line in Coconut source)
    assert result == (b"", expected)  #463 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_same)  #462 (line in Coconut source)


def test_trailers_only() -> None:  #466 (line in Coconut source)
    metadata = [CustomMetadata("x-a", b"1"),]  #467 (line in Coconut source)
    handler = mkRpcHandler(raw, lambda rpcCall: Server.sendTrailersOnly(rpcCall, metadata))  #468 (line in Coconut source)

    @do  #470 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #471 (line in Coconut source)
    async def client(rpcCall: T.Any) -> IO[T.Any]:  #471 (line in Coconut source)
        first = await recvResponseMetadata(rpcCall)  #472 (line in Coconut source)
        initial = await try_(recvResponseInitialMetadata(rpcCall))  #473 (line in Coconut source)
        last = await recvOutput(rpcCall)  #474 (line in Coconut source)
        return IO.__pure__((first, initial, last))  #475 (line in Coconut source)


    first, initial, last = _served(  #477 (line in Coconut source)
        [handler,], _coconut_complex_partial(withRPC, {1: defaultCallParams, 2: raw, 3: client}, 4, ()))  #478 (line in Coconut source)
    assert first == Left(tuple(metadata))  #480 (line in Coconut source)
    assert (isinstance)(initial, Left) and (isinstance)(initial.x, UnexpectedTrailersOnly)  #481 (line in Coconut source)
    assert last == NoMoreElems(tuple(metadata))  #482 (line in Coconut source)


# Errors:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trailers_only)  #466 (line in Coconut source)


@_coconut_tco  #488 (line in Coconut source)
def _failure_of(handler: T.Any) -> GrpcException:  #488 (line in Coconut source)
    return _coconut_tail_call_of(_error)(_served(  #488 (line in Coconut source)
        [mkNonStreaming(raw, handler),], lambda conn: try_(nonStreaming(conn, raw, b""))))  #489 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_failure_of)  #488 (line in Coconut source)


def _raising(err: BaseException, _x: T.Any) -> T.Any:  #493 (line in Coconut source)
    raise err  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_raising)  #493 (line in Coconut source)


def test_errors() -> None:  #497 (line in Coconut source)
    err = _failure_of(lambda _: throwIO(GrpcException(  #498 (line in Coconut source)
        GrpcNotFound(),  #499 (line in Coconut source)
        Just("no søch thing\n"),  #500 (line in Coconut source)
        Just(b"\0\1"),  #501 (line in Coconut source)
        [CustomMetadata("x-why", b"lost"),])))  #502 (line in Coconut source)
    assert (err.grpcError, err.grpcErrorMessage, err.grpcErrorDetails) == (  #504 (line in Coconut source)
        GrpcNotFound(), Just("no søch thing\n"), Just(b"\0\1"))  #505 (line in Coconut source)
    assert err.grpcErrorMetadata == (CustomMetadata("x-why", b"lost"),)  #507 (line in Coconut source)
    plain = _failure_of(lambda _: throwGrpcError(GrpcUnauthenticated()))  #508 (line in Coconut source)
    assert plain.grpcError == GrpcUnauthenticated()  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_errors)  #497 (line in Coconut source)


@pytest.mark.parametrize("handler", [  #512 (line in Coconut source)
    lambda _: throwIO(KeyError("secret")), _coconut_partial(_raising, KeyError("secret"))])  #513 (line in Coconut source)
def test_other_exceptions(handler):  #515 (line in Coconut source)
    err = _failure_of(handler)  #516 (line in Coconut source)
    assert err.grpcError == GrpcUnknown()  #517 (line in Coconut source)
    assert err.grpcErrorMessage == Just("Server-side exception: 'secret'")  #518 (line in Coconut source)



def test_what_clients_are_told() -> None:  #521 (line in Coconut source)
    told = ServerParams(  #522 (line in Coconut source)
        serverTopLevel=ident, serverExceptionToClient=lambda _: IO.__pure__(nothing))  #523 (line in Coconut source)
    err = _error(_served(  #525 (line in Coconut source)
        [mkNonStreaming(raw, lambda _: throwIO(KeyError("secret"))),],  #526 (line in Coconut source)
        lambda conn: try_(nonStreaming(conn, raw, b"")),  #527 (line in Coconut source)
        settings=told))  #528 (line in Coconut source)
    assert err.grpcError == GrpcUnknown()  #530 (line in Coconut source)
    assert "secret" not in fromMaybe("", err.grpcErrorMessage)  #531 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_clients_are_told)  #521 (line in Coconut source)


def test_error_after_outputs() -> None:  #534 (line in Coconut source)
    @do  #535 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"bytes": lambda: not TYPE_CHECKING and bytes, "T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #536 (line in Coconut source)
    async def handler(_x: bytes, send: T.Any) -> IO[T.Any]:  #536 (line in Coconut source)
        await send(NextElem(b"one"))  #537 (line in Coconut source)
        return throwGrpcError(GrpcInternal())  #538 (line in Coconut source)


    @do  #540 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #541 (line in Coconut source)
    async def client(recv: T.Any) -> IO[T.Any]:  #541 (line in Coconut source)
        first = await recv  #542 (line in Coconut source)
        second = await try_(recv)  #543 (line in Coconut source)
        return IO.__pure__((first, second))  #544 (line in Coconut source)


    first, second = _served(  #546 (line in Coconut source)
        [mkServerStreaming(raw, handler),], _coconut_complex_partial(serverStreaming, {1: raw, 2: b"", 3: client}, 4, ()))  #547 (line in Coconut source)
    assert first == NextElem(b"one")  #549 (line in Coconut source)
    assert _error(second).grpcError == GrpcInternal()  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_error_after_outputs)  #534 (line in Coconut source)


def test_handler_without_an_end() -> None:  #553 (line in Coconut source)
    errs: IORef[T.Any] = unIO(newIORef(()))  #554 (line in Coconut source)
    noted = ServerParams(serverTopLevel=lambda handler: try_(handler).__bind__(  #555 (line in Coconut source)
        lambda result: modifyIORef(errs, lambda before: (*before, result))))  #556 (line in Coconut source)
    err = _error(_served(  #558 (line in Coconut source)
        [mkRpcHandler(raw, lambda rpcCall: Server.sendNextOutput(rpcCall, b"a")),],  #559 (line in Coconut source)
        lambda conn: try_(serverStreaming(conn, raw, b"", collect)),  #560 (line in Coconut source)
        settings=noted))  #561 (line in Coconut source)
    assert err.grpcError == GrpcUnknown()  #563 (line in Coconut source)
    told = T.cast(T.Any, unIO(readIORef(errs)))  #564 (line in Coconut source)
    assert len(told) == 1 and (isinstance)(told[0].x, HandlerTerminated)  #565 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_handler_without_an_end)  #553 (line in Coconut source)


def test_unimplemented() -> None:  #568 (line in Coconut source)
    err = _error(  #569 (line in Coconut source)
        _served([], lambda conn: try_(nonStreaming(conn, sayHello, HelloRequest("")))))  #570 (line in Coconut source)
    assert err.grpcError == GrpcUnimplemented()  #572 (line in Coconut source)
    assert err.grpcErrorMessage == Just(  #573 (line in Coconut source)
        "Method helloworld.Greeter.SayHello not implemented")  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unimplemented)  #568 (line in Coconut source)


class FieldViolation(_coconut.NamedTuple("FieldViolation", [("field", 'str'), ("description", 'str')])):  #578 (line in Coconut source)
    __slots__ = ()  #578 (line in Coconut source)
    _coconut_is_data = True  #578 (line in Coconut source)
    __match_args__ = ('field', 'description')  #578 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #578 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #578 (line in Coconut source)
    def __eq__(self, other):  #578 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #578 (line in Coconut source)
    def __hash__(self):  #578 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #578 (line in Coconut source)
    if not TYPE_CHECKING:  #578 (line in Coconut source)
        field: str  #578 (line in Coconut source)
        description: str  #578 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #578 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #578 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #578 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #578 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #578 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (field, description,) = _coconut.data_field_getters(2)  #578 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #578 (line in Coconut source)
    def __new__(cls, field: str="", description: str=""):  #578 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (field, description))  #578 (line in Coconut source)
    if not TYPE_CHECKING:  #578 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #578 (line in Coconut source)
        _field_defaults = {"field": __new__.__defaults__[0], "description": __new__.__defaults__[1]}  #578 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('field', 'description'))  #578 (line in Coconut source)


def test_protobuf_errors() -> None:  #581 (line in Coconut source)
    details = (FieldViolation("name", "is empty"), FieldViolation("age"))  #582 (line in Coconut source)
    err = _failure_of(lambda _: throwProtobufErrorHom(  #583 (line in Coconut source)
        ProtobufError(GrpcInvalidArgument(), Just("wrong"), details), "google.rpc"))  #584 (line in Coconut source)
    assert toProtobufErrorHom(FieldViolation, err) == Right(  #586 (line in Coconut source)
        ProtobufError(GrpcInvalidArgument(), Just("wrong"), details))  #587 (line in Coconut source)
    assert (isinstance)(toProtobufErrorHom(HelloReply, err), Left)  #589 (line in Coconut source)
    without = GrpcException(GrpcInternal(), Just("x"))  #590 (line in Coconut source)
    assert toProtobufErrorHom(HelloReply, without) == Right(  #591 (line in Coconut source)
        ProtobufError(GrpcInternal(), Just("x")))  #592 (line in Coconut source)
    packed = pack(HelloReply("a"), "helloworld")  #594 (line in Coconut source)
    assert packed.type_url == "type.googleapis.com/helloworld.HelloReply", TYPE_CHECKING or _coconut_assert_msg('packed.type_url == "type.googleapis.com/helloworld.HelloReply"', 'packed.type_url', packed.type_url)  #595 (line in Coconut source)
    assert unpack(HelloReply, packed) == Right(HelloReply("a"))  #596 (line in Coconut source)


# Leaving early:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_protobuf_errors)  #581 (line in Coconut source)


@do  #602 (line in Coconut source)
@_coconut_lazy_annotated  #603 (line in Coconut source)
async def _until_cancelled(seen: MVar[T.Any], rpcCall: T.Any) -> IO[T.Any]:  #603 (line in Coconut source)
    @do  #604 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"bytes": lambda: not TYPE_CHECKING and bytes, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #605 (line in Coconut source)
    async def echo(x: bytes) -> IO[T.Any]:  #605 (line in Coconut source)
        await Server.sendNextOutput(rpcCall, x)  #606 (line in Coconut source)
        await threadDelay(10000)  #607 (line in Coconut source)
        return echo(x)  #608 (line in Coconut source)


    x = await Server.recvNextInput(rpcCall)  #610 (line in Coconut source)
    result = await try_(echo(x))  #611 (line in Coconut source)
    return putMVar(seen, result)  #612 (line in Coconut source)



@_coconut_tco  #615 (line in Coconut source)
def _leaving(send: T.Any, leave: T.Any) -> (_coconut.typing.Tuple[T.Any, T.Any]):  #615 (line in Coconut source)
    seen = unIO(newEmptyMVar)  #616 (line in Coconut source)

    @do  #618 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #619 (line in Coconut source)
    async def client(rpcCall: T.Any) -> IO[T.Any]:  #619 (line in Coconut source)
        await send(rpcCall, b"ABC")  #620 (line in Coconut source)
        first = await recvOutput(rpcCall)  #621 (line in Coconut source)
        assert first == StreamElem(b"ABC")  #622 (line in Coconut source)
        return leave(rpcCall)  #623 (line in Coconut source)


    @do  #625 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #626 (line in Coconut source)
    async def both(conn: Connection) -> IO[T.Any]:  #626 (line in Coconut source)
        mine = await try_(withRPC(conn, defaultCallParams, raw, client))  #627 (line in Coconut source)
        theirs = await takeMVar(seen)  #628 (line in Coconut source)
        return IO.__pure__((mine, theirs))  #629 (line in Coconut source)


    return _coconut_tail_call_of(_served)([mkRpcHandler(raw, _coconut_partial(_until_cancelled, seen)),], both)  #631 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_leaving)  #615 (line in Coconut source)


@pytest.mark.parametrize("send", [sendNextInput, sendFinalInput])  #634 (line in Coconut source)
def test_leaving_early(send):  #635 (line in Coconut source)
    mine, theirs = _leaving(send, lambda _: IO.__pure__(()))  #636 (line in Coconut source)
    assert _error(mine).grpcError == GrpcCancelled()  #637 (line in Coconut source)
    assert (isinstance)(theirs.x, ClientDisconnected)  #638 (line in Coconut source)

    expected, _ = _leaving(send, expectCancellation)  #640 (line in Coconut source)
    assert expected == Right(())  #641 (line in Coconut source)

    thrown, disconnected = _leaving(send, lambda _: throwIO(KeyError("mine")))  #643 (line in Coconut source)
    assert (_coconut.isinstance)(thrown.x, KeyError)  #644 (line in Coconut source)
    assert (isinstance)(disconnected.x, ClientDisconnected)  #645 (line in Coconut source)



def test_what_is_done_about_leaving() -> None:  #648 (line in Coconut source)
    told: IORef[T.Any] = unIO(newIORef(None))  #649 (line in Coconut source)
    mine, _theirs = _leaving(sendNextInput, lambda rpcCall: setOnCancellation(  #650 (line in Coconut source)
        rpcCall, lambda err: modifyIORef(told, lambda _: err)))  #651 (line in Coconut source)
    assert mine == Right(())  #653 (line in Coconut source)
    err = unIO(readIORef(told))  #654 (line in Coconut source)
    assert (isinstance)(err, GrpcException) and err.grpcError == GrpcCancelled()  #655 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_what_is_done_about_leaving)  #648 (line in Coconut source)


@do  #658 (line in Coconut source)
@_coconut_lazy_annotated  #659 (line in Coconut source)
async def _answer_at_once(rpcCall: T.Any) -> IO[T.Any]:  #659 (line in Coconut source)
    return (Server.sendFinalOutput(rpcCall, b"enough"))  #660 (line in Coconut source)



def test_server_that_has_enough() -> None:  #664 (line in Coconut source)
    @do  #665 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #666 (line in Coconut source)
    async def client(rpcCall: T.Any) -> IO[T.Any]:  #666 (line in Coconut source)
        out = await recvFinalOutput(rpcCall)  #667 (line in Coconut source)
        sent = await try_(_sending_on(rpcCall))  #668 (line in Coconut source)
        return IO.__pure__((out, sent))  #669 (line in Coconut source)


    out, sent = _served(  #671 (line in Coconut source)
        [mkRpcHandler(raw, _answer_at_once),], _coconut_complex_partial(withRPC, {1: defaultCallParams, 2: raw, 3: client}, 4, ()))  #672 (line in Coconut source)
    assert out == (b"enough", ())  #674 (line in Coconut source)
    assert (isinstance)(sent, Left) and (isinstance)(sent.x, CallHasEnded)  #675 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_server_that_has_enough)  #664 (line in Coconut source)


@do  #678 (line in Coconut source)
@_coconut_lazy_annotated  #679 (line in Coconut source)
async def _sending_on(rpcCall: T.Any) -> IO[T.Any]:  #679 (line in Coconut source)
    await sendNextInput(rpcCall, b"more" * 10000)  #680 (line in Coconut source)
    return _sending_on(rpcCall)  #681 (line in Coconut source)


# Time limits:



@_coconut_tco  #687 (line in Coconut source)
def _sleepy(_x: bytes) -> IO[bytes]:  #687 (line in Coconut source)
    return _coconut_tail_call_of(threadDelay(20000000).__fmap__)(lambda _: b"late")  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sleepy)  #687 (line in Coconut source)


@_coconut_tco  #690 (line in Coconut source)
def _limited(rpcCall: T.Any) -> IO[T.Any]:  #690 (line in Coconut source)
    return _coconut_tail_call_of(sendFinalInput(rpcCall, b"").__bind__)(lambda _: recvFinalOutput(rpcCall))  #691 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limited)  #690 (line in Coconut source)


def test_deadline() -> None:  #694 (line in Coconut source)
    start = _time.monotonic()  #695 (line in Coconut source)
    err = _error(_served([mkNonStreaming(raw, _sleepy),], lambda conn: try_(withRPC(  #696 (line in Coconut source)
        conn, CallParams(callTimeout=Just(Timeout(Millisecond(), 200))), raw, _limited))))  #697 (line in Coconut source)
    assert err.grpcError == GrpcDeadlineExceeded()  #699 (line in Coconut source)
    assert 0.2 <= _time.monotonic() - start < 15  #700 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deadline)  #694 (line in Coconut source)


def test_deadline_on_the_server() -> None:  #703 (line in Coconut source)
    """The server knows too, and stops its handler (if there was time to start it)."""  #704 (line in Coconut source)
    seen = unIO(newEmptyMVar)  #705 (line in Coconut source)
    handler = mkNonStreaming(raw, lambda x: try_(_sleepy(x), BaseException).__bind__(  #706 (line in Coconut source)
        lambda result: putMVar(seen, result).__fmap__(lambda _: b"")))  #707 (line in Coconut source)

    @do  #710 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Connection": lambda: not TYPE_CHECKING and Connection, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #711 (line in Coconut source)
    async def client(conn: Connection) -> IO[T.Any]:  #711 (line in Coconut source)
        params = CallParams(callTimeout=Just(Timeout(Millisecond(), 2000)))  #712 (line in Coconut source)
        await try_(withRPC(conn, params, raw, _limited))  #713 (line in Coconut source)
        return takeMVar(seen)  #714 (line in Coconut source)


    assert (isinstance)(_served([handler,], client), Left)  #716 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_deadline_on_the_server)  #703 (line in Coconut source)


def test_default_deadline() -> None:  #719 (line in Coconut source)
    params = ConnParams(connDefaultTimeout=Just(Timeout(Microsecond(), 200000)))  #720 (line in Coconut source)
    err = _error(_served(  #721 (line in Coconut source)
        [mkNonStreaming(raw, _sleepy),],  #722 (line in Coconut source)
        lambda conn: try_(nonStreaming(conn, raw, b"")),  #723 (line in Coconut source)
        params))  #724 (line in Coconut source)
    assert err.grpcError == GrpcDeadlineExceeded()  #726 (line in Coconut source)


# Compression:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_default_deadline)  #719 (line in Coconut source)


_LONG = b"John" * 100  #732 (line in Coconut source)


@do  #735 (line in Coconut source)
@_coconut_lazy_annotated  #736 (line in Coconut source)
async def _compressed(rpcCall: T.Any) -> IO[T.Any]:  #736 (line in Coconut source)
    await sendFinalInput(rpcCall, _LONG)  #737 (line in Coconut source)
    elem = await recvOutputWithMeta(rpcCall)  #738 (line in Coconut source)
    await waitForTrailers(rpcCall) if (isinstance)(elem, StreamElem) else IO.__pure__(())  #739 (line in Coconut source)
    return IO.__pure__(T.cast(T.Any, elem).elem)  #740 (line in Coconut source)



def _sizes(client: ConnParams, server: ServerParams) -> T.Any:  #743 (line in Coconut source)
    """Of two calls: what came back, and how long it, and what was sent, were."""  #744 (line in Coconut source)
    sent: IORef[T.Any] = unIO(newIORef(()))  #745 (line in Coconut source)

    @do  #747 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #748 (line in Coconut source)
    async def handler(rpcCall: T.Any) -> IO[T.Any]:  #748 (line in Coconut source)
        elem = T.cast(T.Any, await Server.recvInputWithMeta(rpcCall)).elem  #749 (line in Coconut source)
        await modifyIORef(sent, lambda seen: (*seen, elem[0].inboundCompressedSize))  #750 (line in Coconut source)
        return Server.sendFinalOutput(rpcCall, elem[1])  #751 (line in Coconut source)


    call_ = _coconut_complex_partial(withRPC, {1: defaultCallParams, 2: raw, 3: _compressed}, 4, ())  #753 (line in Coconut source)
    first, second = _served(  #754 (line in Coconut source)
        [mkRpcHandler(raw, handler),],  #755 (line in Coconut source)
        lambda conn: call_(conn).__bind__(  #756 (line in Coconut source)
            lambda x: call_(conn).__fmap__(lambda y: (x, y))),  #757 (line in Coconut source)
        client,  #759 (line in Coconut source)
        server)  #760 (line in Coconut source)
    assert first[1] == second[1] == _LONG  #762 (line in Coconut source)
    back = (first[0].inboundCompressedSize, second[0].inboundCompressedSize)  #763 (line in Coconut source)
    return ([(isinstance)(x, Just) for x in unIO(readIORef(sent))], [  #764 (line in Coconut source)
        (isinstance)(x, Just) for x in back])  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sizes)  #743 (line in Coconut source)


def test_compression() -> None:  #769 (line in Coconut source)
    # (a client doesn't know what the server can read before the first answer)
    assert _sizes(defaultConnParams, _QUIET) == ([False, True], [True, True])  #771 (line in Coconut source)
    assert _sizes(ConnParams(connInitCompression=Just(Compr.gzip)), _QUIET) == (  #772 (line in Coconut source)
        [True, True], [True, True])  #773 (line in Coconut source)
    assert _sizes(ConnParams(connCompression=Compr.none), _QUIET) == (  #775 (line in Coconut source)
        [False, False], [False, False])  #776 (line in Coconut source)
    only = _QUIET._replace(serverCompression=Compr.only(Compr.deflate))  #778 (line in Coconut source)
    assert _sizes(defaultConnParams, only) == ([False, True], [True, True])  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_compression)  #769 (line in Coconut source)


def test_message_that_is_not_compressed() -> None:  #782 (line in Coconut source)
    @do  #783 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #784 (line in Coconut source)
    async def client(rpcCall: T.Any) -> IO[T.Any]:  #784 (line in Coconut source)
        meta = OutboundMeta(outboundEnableCompression=False)  #785 (line in Coconut source)
        await sendInputWithMeta(rpcCall, FinalElem((meta, _LONG), ()))  #786 (line in Coconut source)
        return recvFinalOutput(rpcCall)  #787 (line in Coconut source)


    size = lambda elem: elem.elem[0].inboundCompressedSize  #789 (line in Coconut source)
    seen = unIO(newEmptyMVar)  #790 (line in Coconut source)
    handler = _coconut_lambda_partial(_noting, seen, lambda rpcCall: Server.recvInputWithMeta(rpcCall).__fmap__(size))  #791 (line in Coconut source)
    params = ConnParams(connInitCompression=Just(Compr.gzip))  #792 (line in Coconut source)
    _served(  #793 (line in Coconut source)
        [mkRpcHandler(raw, handler),], _coconut_complex_partial(withRPC, {1: defaultCallParams, 2: raw, 3: client}, 4, ()), params)  #794 (line in Coconut source)
    assert unIO(takeMVar(seen)) == nothing  #796 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_message_that_is_not_compressed)  #782 (line in Coconut source)


def test_unsupported_compression() -> None:  #799 (line in Coconut source)
    params = ConnParams(connInitCompression=Just(Compr.gzip))  #800 (line in Coconut source)
    err = _error(_served(  #801 (line in Coconut source)
        [mkRpcHandler(raw, _echo),],  #802 (line in Coconut source)
        lambda conn: try_(nonStreaming(conn, raw, _LONG)),  #803 (line in Coconut source)
        params,  #804 (line in Coconut source)
        _QUIET._replace(serverCompression=Compr.none)))  #805 (line in Coconut source)
    assert "Unsupported compression: gzip" in fromMaybe("", err.grpcErrorMessage)  #807 (line in Coconut source)


# Servers that aren't right:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unsupported_compression)  #799 (line in Coconut source)


_PLAIN = [(mk(b"content-type"), b"application/grpc"),]  #813 (line in Coconut source)


@_coconut_tco  #816 (line in Coconut source)
def _answers(response: Response, params: ConnParams=defaultConnParams) -> T.Any:  #816 (line in Coconut source)
    """The first output of a server that always responds with this."""  #817 (line in Coconut source)
    return _coconut_tail_call_of(_with_server)(  #818 (line in Coconut source)
        lambda _req, _aux, respond: respond(response, []),  #819 (line in Coconut source)
        lambda port: withConnection(  #820 (line in Coconut source)
            params,  #821 (line in Coconut source)
            ServerInsecure(Address("127.0.0.1", port)),  #822 (line in Coconut source)
            lambda conn: try_(withRPC(conn, defaultCallParams, raw, lambda rpcCall: (  #823 (line in Coconut source)
                sendFinalInput(rpcCall, b"").__bind__(lambda _: recvOutput(rpcCall)))))))  #824 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answers)  #816 (line in Coconut source)


@_coconut_tco  #830 (line in Coconut source)
def _with_trailers(  #830 (line in Coconut source)
    trailers: T.Any,  #831 (line in Coconut source)
    headers: T.Any=_PLAIN,  #832 (line in Coconut source)
    body: bytes=b""  #833 (line in Coconut source)
    ) -> Response:  #834 (line in Coconut source)
    @_coconut_tco  #835 (line in Coconut source)
    def maker(piece: Maybe[bytes]) -> IO[T.Any]:  #835 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(  #835 (line in Coconut source)
            NextTrailersMaker(maker) if (isinstance)(piece, Just)  #836 (line in Coconut source)
            else Trailers([(mk(name), value) for name, value in trailers]))  #837 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(maker, None, lambda: {"Maybe": lambda: Maybe, "bytes": lambda: bytes, "IO": lambda: IO, "T": lambda: T})  #835 (line in Coconut source)


    return _coconut_tail_call_of(setResponseTrailersMaker)(  #840 (line in Coconut source)
        responseStreamingIface(ok200, headers, _coconut.operator.methodcaller("outBodyPush", byteString(body))), maker)  #841 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_trailers)  #830 (line in Coconut source)


def test_status_of_http() -> None:  #845 (line in Coconut source)
    bare = _error(_answers(responseBuilder(badRequest400, _PLAIN, byteString(b""))))  #846 (line in Coconut source)
    assert bare.grpcError == GrpcInternal()  #847 (line in Coconut source)
    told = _error(_answers(responseBuilder(  #848 (line in Coconut source)
        badRequest400, _PLAIN, byteString(b"Server supplied custom error"))))  #849 (line in Coconut source)
    assert told.grpcError == GrpcInternal()  #851 (line in Coconut source)
    assert "Server supplied custom error" in fromMaybe("", told.grpcErrorMessage)  #852 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_status_of_http)  #845 (line in Coconut source)


@pytest.mark.parametrize("headers", [  #855 (line in Coconut source)
    [(mk(b"content-type"), b"someInvalidContentType"),], [],  #856 (line in Coconut source)
    [(mk(b"grpc-status"), b"0"), (mk(b"content-type"), b"someInvalidContentType")],  #858 (line in Coconut source)
    [(mk(b"grpc-status"), b"0"),]])  #859 (line in Coconut source)
def test_wrong_content_type(headers):  #861 (line in Coconut source)
    strict = ConnParams(connVerifyHeaders=True)  #862 (line in Coconut source)
    err = _error(_answers(responseBuilder(ok200, headers, byteString(b"")), strict))  #863 (line in Coconut source)
    assert err.grpcError == GrpcUnknown()  #864 (line in Coconut source)



def test_trailers_that_are_not_right() -> None:  #867 (line in Coconut source)
    no_status = _error(_answers(_with_trailers([(b"grpc-message", b"but no status"),])))  #868 (line in Coconut source)
    assert no_status.grpcError == GrpcUnknown()  #869 (line in Coconut source)
    assert "grpc-status" in fromMaybe("", no_status.grpcErrorMessage)  #870 (line in Coconut source)
    assert _answers(_with_trailers([(b"grpc-status", b"0"),])) == Right(NoMoreElems(()))  #871 (line in Coconut source)
    assert _error(_answers(_with_trailers([]))).grpcError == GrpcUnknown()  #872 (line in Coconut source)
    odd = _error(_answers(_with_trailers([(b"grpc-status", b"banana"),])))  #873 (line in Coconut source)
    assert odd.grpcError == GrpcUnknown()  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_trailers_that_are_not_right)  #867 (line in Coconut source)


def test_wrong_messages() -> None:  #877 (line in Coconut source)
    ended = [(b"grpc-status", b"0"),]  #878 (line in Coconut source)
    cut = _error(_answers(_with_trailers(ended, body=b"\0\0\0\0\5ab")))  #879 (line in Coconut source)
    assert cut.grpcError == GrpcInternal()  #880 (line in Coconut source)
    assert "middle of a message" in fromMaybe("", cut.grpcErrorMessage)  #881 (line in Coconut source)
    squeezed = [*_PLAIN, (mk(b"grpc-encoding"), b"gzip")]  #882 (line in Coconut source)
    bad = _error(_answers(_with_trailers(ended, squeezed, b"\1\0\0\0\2ab")))  #883 (line in Coconut source)
    assert bad.grpcError == GrpcInternal()  #884 (line in Coconut source)
    unknown = _answers(_with_trailers(ended, [*_PLAIN, (mk(b"grpc-encoding"), b"zip")]))  #885 (line in Coconut source)
    assert (isinstance)(unknown, Left)  #886 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_wrong_messages)  #877 (line in Coconut source)


def test_verified_headers() -> None:  #889 (line in Coconut source)
    odd = [*_PLAIN, (mk(b"some-bin"), b"*not base64*")]  #890 (line in Coconut source)
    lax = _answers(_with_trailers([(b"grpc-status", b"0"),], odd))  #891 (line in Coconut source)
    assert lax == Right(NoMoreElems(()))  #892 (line in Coconut source)
    strict = _answers(  #893 (line in Coconut source)
        _with_trailers([(b"grpc-status", b"0"),], odd), ConnParams(connVerifyHeaders=True))  #894 (line in Coconut source)
    assert (isinstance)(strict, Left)  #896 (line in Coconut source)
    assert (isinstance)(strict.x, CallSetupInvalidResponseHeaders)  #897 (line in Coconut source)


# Requests that aren't calls:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_verified_headers)  #889 (line in Coconut source)


def _asked(method: bytes, path: bytes, headers: T.Any) -> (_coconut.typing.Tuple[int, bytes]):  #903 (line in Coconut source)
    @_coconut_tco  #904 (line in Coconut source)
    def ask(port: int) -> IO[T.Any]:  #904 (line in Coconut source)
        return _coconut_tail_call_of(HTTP2.runH2C)(  #904 (line in Coconut source)
            HTTP2.defaultSettings,  #905 (line in Coconut source)
            "127.0.0.1",  #906 (line in Coconut source)
            port,  #907 (line in Coconut source)
            lambda send, _aux: send(  #908 (line in Coconut source)
                requestBuilder(method, path, headers, byteString(b"")),  #909 (line in Coconut source)
                lambda res: getResponseBodyChunk(res).__fmap__(  #910 (line in Coconut source)
                    lambda body: (  #911 (line in Coconut source)
                        fromJust(responseStatus(res)).statusCode,  #912 (line in Coconut source)
                        body,  #913 (line in Coconut source)
                        responseHeaders(res)[0]))))  #914 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #904 (line in Coconut source)


    code, body, fields = _with_server(mkGrpcServer(_QUIET, _GREETER), ask)  #920 (line in Coconut source)
    allow = [value for token, value in fields if token.tokenKey == mk(b"allow")]  #921 (line in Coconut source)
    assert allow == ([b"POST",] if code == 405 else [])  #922 (line in Coconut source)
    return (code, body)  #923 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asked)  #903 (line in Coconut source)


def test_requests_that_are_not_calls() -> None:  #926 (line in Coconut source)
    path = b"/helloworld.Greeter/SayHello"  #927 (line in Coconut source)
    code, body = _asked(b"GET", path, _PLAIN)  #928 (line in Coconut source)
    assert code == 405 and b"Unexpected :method GET" in body  #929 (line in Coconut source)
    assert _asked(b"POST", b"/only", _PLAIN) == (400, b"Invalid path /only")  #930 (line in Coconut source)
    encoded = [*_PLAIN, (mk(b"grpc-encoding"), b"zip")]  #931 (line in Coconut source)
    assert _asked(b"POST", path, encoded) == (400, b"Unsupported compression: zip")  #932 (line in Coconut source)
    timed = [*_PLAIN, (mk(b"grpc-timeout"), b"soon")]  #933 (line in Coconut source)
    assert _asked(b"POST", path, timed)[0] == 400  #934 (line in Coconut source)


# Connections:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_requests_that_are_not_calls)  #926 (line in Coconut source)


@_coconut_tco  #940 (line in Coconut source)
def _hello(conn: Connection) -> IO[T.Any]:  #940 (line in Coconut source)
    return _coconut_tail_call_of(nonStreaming)(  #940 (line in Coconut source)
        conn, sayHello, HelloRequest("x"))  #941 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_hello)  #940 (line in Coconut source)


def test_nobody_there() -> None:  #945 (line in Coconut source)
    port = _with_server(mkGrpcServer(_QUIET, []), IO.__pure__)  #946 (line in Coconut source)
    result = _in_time(withConnection(  #947 (line in Coconut source)
        defaultConnParams, ServerInsecure(Address("127.0.0.1", port)), _coconut_forward_compose(_hello, try_)))  #948 (line in Coconut source)
    assert (isinstance)(result, Left) and (_coconut.isinstance)(result.x, OSError)  #950 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_nobody_there)  #945 (line in Coconut source)


def test_closed_connection() -> None:  #953 (line in Coconut source)
    conn = _served(_GREETER, IO.__pure__)  #954 (line in Coconut source)
    result = unIO(try_(_hello(conn)))  #955 (line in Coconut source)
    assert (isinstance)(result, Left) and (isinstance)(result.x, ConnectionOutOfScope)  #956 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_closed_connection)  #953 (line in Coconut source)


def test_reconnecting() -> None:  #959 (line in Coconut source)
    """A server that's gone during a call, and another one that takes its place."""  #960 (line in Coconut source)
    connected = unIO(newIORef(0))  #961 (line in Coconut source)
    inside = unIO(newEmptyMVar)  #962 (line in Coconut source)
    stuck = mkNonStreaming(sayHello, lambda _: putMVar(inside, ()).__bind__(  #963 (line in Coconut source)
        lambda _: threadDelay(30000000)))  #964 (line in Coconut source)

    @_coconut_tco  #967 (line in Coconut source)
    def policy(port: int) -> ReconnectPolicy:  #967 (line in Coconut source)
        return _coconut_tail_call_of(ReconnectPolicy)(IO.__pure__(DoReconnect(  #967 (line in Coconut source)
            Reconnect(  #968 (line in Coconut source)
                ReconnectToNew(ServerInsecure(Address("127.0.0.1", port))), dontReconnect))))  #969 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(policy, None, lambda: {"int": lambda: int, "ReconnectPolicy": lambda: ReconnectPolicy})  #967 (line in Coconut source)


    @do  #973 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"int": lambda: not TYPE_CHECKING and int, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #974 (line in Coconut source)
    async def both(port: int) -> IO[T.Any]:  #974 (line in Coconut source)
        """Of the server that stays."""  #975 (line in Coconut source)
        params = ConnParams(  #976 (line in Coconut source)
            connReconnectPolicy=policy(port),  #977 (line in Coconut source)
            connOnConnection=modifyIORef(connected, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))))  #978 (line in Coconut source)
        going = await newEmptyMVar  #980 (line in Coconut source)
        gone = await newEmptyMVar  #981 (line in Coconut source)

        @do  #983 (line in Coconut source)
        @_coconut_lazy_annotated_in(None, lambda: {"T": lambda: not TYPE_CHECKING and T, "IO": lambda: not TYPE_CHECKING and IO})  #984 (line in Coconut source)
        async def first(running: T.Any) -> IO[T.Any]:  #984 (line in Coconut source)
            await getServerPort(running).__bind__(_coconut_partial(putMVar, going))  #985 (line in Coconut source)
            return takeMVar(inside)  #986 (line in Coconut source)


        await forkIO(forkServer(  #988 (line in Coconut source)
            defaultHTTP2Settings,  #989 (line in Coconut source)
            ServerConfig(Just(InsecureConfig(Just("127.0.0.1"), 0))),  #990 (line in Coconut source)
            mkGrpcServer(_QUIET, [stuck,]),  #991 (line in Coconut source)
            first  #992 (line in Coconut source)
            ).__bind__(_coconut_partial(putMVar, gone)))  #993 (line in Coconut source)
        other = await takeMVar(going)  #994 (line in Coconut source)
        return withConnection(  #995 (line in Coconut source)
            params,  #996 (line in Coconut source)
            ServerInsecure(Address("127.0.0.1", other)),  #997 (line in Coconut source)
            lambda conn: try_(_hello(conn)).__bind__(  #998 (line in Coconut source)
                lambda lost: _hello(conn).__fmap__(lambda found: (lost, found))))  #999 (line in Coconut source)


    lost, found = _with_server(mkGrpcServer(_QUIET, _GREETER), both)  #1003 (line in Coconut source)
    assert (isinstance)(lost, Left)  #1004 (line in Coconut source)
    assert (isinstance)(lost.x, (ServerDisconnected, GrpcException))  #1005 (line in Coconut source)
    assert found == HelloReply("Hello x")  #1006 (line in Coconut source)
    assert unIO(readIORef(connected)) == 2  #1007 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_reconnecting)  #959 (line in Coconut source)


def test_backoff() -> None:  #1010 (line in Coconut source)
    waited: IORef[T.Any] = unIO(newIORef(()))  #1011 (line in Coconut source)
    wait = lambda micros: modifyIORef(waited, lambda before: (*before, micros))  #1012 (line in Coconut source)
    port = _with_server(mkGrpcServer(_QUIET, []), IO.__pure__)  #1013 (line in Coconut source)
    params = ConnParams(connReconnectPolicy=exponentialBackoff(wait, 2, (1, 1.5), 3))  #1014 (line in Coconut source)
    result = _in_time(withConnection(  #1015 (line in Coconut source)
        params, ServerInsecure(Address("127.0.0.1", port)), _coconut_forward_compose(_hello, try_)))  #1016 (line in Coconut source)
    assert (isinstance)(result, Left)  #1018 (line in Coconut source)
    times = unIO(readIORef(waited))  #1019 (line in Coconut source)
    assert len(times) == 3  #1020 (line in Coconut source)
    assert all((1000000 * 2**i <= x <= 1500000 * 2**i for i, x in enumerate(times)))  #1021 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_backoff)  #1010 (line in Coconut source)


def test_tls(tmp_path) -> None:  #1024 (line in Coconut source)
    cert, key = certificate(tmp_path)  #1025 (line in Coconut source)

    @_coconut_tco  #1027 (line in Coconut source)
    def asked(port: int) -> IO[T.Any]:  #1027 (line in Coconut source)
        address = Address("localhost", port)  #1028 (line in Coconut source)
        ask = lambda validation: withConnection(  #1029 (line in Coconut source)
            defaultConnParams, ServerSecure(validation, address), _coconut_forward_compose(_hello, try_))  #1030 (line in Coconut source)
        return _coconut_tail_call_of(ask(ValidateServer(Just(cert))).__bind__)(lambda known: (  #1032 (line in Coconut source)
            ask(NoServerValidation()).__bind__(lambda anyone: (  #1033 (line in Coconut source)
                ask(ValidateServer()).__fmap__(lambda nobody: (known, anyone, nobody))))))  #1034 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(asked, None, lambda: {"int": lambda: int, "IO": lambda: IO, "T": lambda: T})  #1027 (line in Coconut source)


    known, anyone, nobody = _in_time(forkServer(  #1038 (line in Coconut source)
        defaultHTTP2Settings,  #1039 (line in Coconut source)
        ServerConfig(serverSecure=Just(SecureConfig("localhost", 0, cert, key))),  #1040 (line in Coconut source)
        mkGrpcServer(_QUIET, _GREETER),  #1041 (line in Coconut source)
        lambda running: getServerPort(running).__bind__(asked)))  #1042 (line in Coconut source)
    assert known == anyone == Right(HelloReply("Hello x"))  #1044 (line in Coconut source)
    assert (isinstance)(nobody, Left)  #1045 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_tls)  #1024 (line in Coconut source)
