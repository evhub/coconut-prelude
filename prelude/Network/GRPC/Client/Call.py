#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xbc0424d7

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../prelude-source/Network/GRPC/Client/Call.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Client.Call (the grapesy package): calls, which send and receive
messages one at a time.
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
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #11 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #11 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #12 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #12 (line in Coconut source)
from prelude.Control.Exception import catch  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Control.Exception import try_  #13 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCase  #14 (line in Coconut source)
from prelude.Control.Monad.Catch import ExitCaseSuccess  #14 (line in Coconut source)
from prelude.Control.Monad.Catch import generalBracket  #14 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #15 (line in Coconut source)
from prelude.Control.Monad.STM import TVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #15 (line in Coconut source)
from prelude.Control.Monad.STM import check  #15 (line in Coconut source)
from prelude.Control.Monad.STM import newTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import orElse  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVar  #15 (line in Coconut source)
from prelude.Control.Monad.STM import readTVarIO  #15 (line in Coconut source)
from prelude.Control.Monad.STM import writeTVar  #15 (line in Coconut source)
from prelude.Data.IORef import IORef  #26 (line in Coconut source)
from prelude.Data.IORef import newIORef  #26 (line in Coconut source)
from prelude.Data.IORef import readIORef  #26 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #26 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import Connection  #27 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import getConnectionToServer  #27 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import getOutboundCompression  #27 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import noteDisconnected  #27 (line in Coconut source)
from prelude.Network.GRPC.Client.Connection import updateConnectionMeta  #27 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import AnyNextElem  #34 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import NextElem  #34 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import NoNextElem  #34 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import AnyStreamElem  #35 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import FinalElem  #35 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import NoMoreElems  #35 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import StreamElem  #35 (line in Coconut source)
from prelude.Network.GRPC.Internal import CallSetupUnsupportedCompression  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import Failure  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import Incoming  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import Outgoing  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import TooFewOutputs  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import RecvAfterFinal  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import TooManyOutputs  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import UnexpectedTrailersOnly  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import failWith  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import isFinished  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import newFailure  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import newIncoming  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import newOutgoing  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import recvBoth  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import recvEither  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import sendBytes  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import sendMessage  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import sendingBody  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import skipAll  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import stopSending  #38 (line in Coconut source)
from prelude.Network.GRPC.Internal import unlessFailed  #38 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import Compression  #61 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import compressionIsIdentity  #61 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import getSupported  #61 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import noCompression  #61 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import CustomMetadata  #64 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import AnyInvalidHeader  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import MessageTypeDefault  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ProperTrailers  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import RequestHeaders  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ResponseHeaders  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import buildRequestHeaders  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import checkContentType  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import classifyServerResponse  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import grpcClassifyTermination  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import parseProperTrailers  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import prettyInvalidHeaders  #65 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import InboundMeta  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import OutboundMeta  #78 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import RPC  #79 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import rpcPath  #79 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcCancelled  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcDeadlineExceeded  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcError  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcException  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcInternal  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcPermissionDenied  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcResourceExhausted  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnavailable  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnknown  #80 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import Timeout  #91 (line in Coconut source)
from prelude.Network.GRPC.Spec.Timeout import timeoutToMicro  #91 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import RequestGivenUp  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import Response  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import SendRequest  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import StreamTerminated  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import getResponseBodyChunk_  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import getResponseTrailers  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import requestStreamingIface  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import responseHeaders  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import responseStatus  #92 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Client import setRequestGiveUp  #92 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #104 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import methodPost  #105 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #106 (line in Coconut source)
from prelude.Network.HTTP2.Client import BadThingHappen  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import Cancel  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import ConnectionErrorIsReceived  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import ConnectionErrorIsSent  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import ConnectionIsClosed  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import ConnectionIsReset  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import ConnectionIsTimeout  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import EnhanceYourCalm  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import ErrorCode  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import HTTP2Error  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import InadequateSecurity  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import RefusedStream  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import RequestIsUnprocessed  #107 (line in Coconut source)
from prelude.Network.HTTP2.Client import StreamErrorIsReceived  #107 (line in Coconut source)


class CallParams(_coconut.NamedTuple("CallParams", [("callTimeout", 'Maybe[Timeout]'), ("callRequestMetadata", '_coconut.typing.Sequence[CustomMetadata]')])):  #125 (line in Coconut source)
    """
    data CallParams rpc = CallParams {
        callTimeout :: Maybe Timeout,
            -- after which the call ends with GrpcDeadlineExceeded
        callRequestMetadata :: [CustomMetadata]
    }
    """  #135 (line in Coconut source)
    __slots__ = ()  #125 (line in Coconut source)
    _coconut_is_data = True  #125 (line in Coconut source)
    __match_args__ = ('callTimeout', 'callRequestMetadata')  #125 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #125 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #125 (line in Coconut source)
    def __eq__(self, other):  #125 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #125 (line in Coconut source)
    def __hash__(self):  #125 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        callTimeout: Maybe[Timeout]  #125 (line in Coconut source)
        callRequestMetadata: _coconut.typing.Sequence[CustomMetadata]  #125 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #125 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #125 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #125 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #125 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #125 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (callTimeout, callRequestMetadata,) = _coconut.data_field_getters(2)  #125 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #125 (line in Coconut source)
    def __new__(cls,  #125 (line in Coconut source)
        callTimeout: Maybe[Timeout]=nothing,  #126 (line in Coconut source)
        callRequestMetadata: _coconut.typing.Sequence[CustomMetadata]=()):  #127 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (callTimeout, callRequestMetadata))  #125 (line in Coconut source)
    if not TYPE_CHECKING:  #125 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1]}  #125 (line in Coconut source)
        _field_defaults = {"callTimeout": __new__.__defaults__[0], "callRequestMetadata": __new__.__defaults__[1]}  #125 (line in Coconut source)
    __record_syntax__ = True  #136 (line in Coconut source)


    #: defaultCallParams :: CallParams rpc
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('callTimeout', 'callRequestMetadata'))  #136 (line in Coconut source)

defaultCallParams: CallParams = CallParams()  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


class ServerDisconnected(Exception):  #143 (line in Coconut source)
    """
    data ServerDisconnected = ServerDisconnected {serverDisconnectedException :: SomeException}
    -- an exception: the connection was lost during a call
    """  #147 (line in Coconut source)
    __match_args__ = ("serverDisconnectedException",)  #148 (line in Coconut source)

    def __init__(self, serverDisconnectedException: BaseException):  #150 (line in Coconut source)
        super().__init__(serverDisconnectedException)  #151 (line in Coconut source)
        self.serverDisconnectedException = serverDisconnectedException  # NOQA (an exception's field)  #152 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's field)  #152 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's field)  #152 (line in Coconut source)

class CallSetupInvalidResponseHeaders(Exception):  #155 (line in Coconut source)
    """
    CallSetupInvalidResponseHeaders :: InvalidHeaders HandledSynthesized -> CallSetupFailure
    -- an exception, if connVerifyHeaders says so
    """  #159 (line in Coconut source)
    __match_args__ = ("invalidHeaders",)  #160 (line in Coconut source)

    def __init__(self, invalidHeaders: _coconut.typing.Sequence[AnyInvalidHeader]):  #162 (line in Coconut source)
        super().__init__(prettyInvalidHeaders(invalidHeaders).decode("utf-8", "replace"))  #163 (line in Coconut source)
        self.invalidHeaders = invalidHeaders  # NOQA (an exception's field)  #164 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's field)  #164 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's field)  #164 (line in Coconut source)

class CallHasEnded(Exception):  #167 (line in Coconut source)
    """
    data GrpcNormalTermination = GrpcNormalTermination
    -- an exception: the server has answered, and doesn't take any more inputs
    """  #171 (line in Coconut source)


class _Answer(_coconut.NamedTuple("_Answer", [("headers", 'Either[ProperTrailers, ResponseHeaders]'), ("incoming", 'Incoming[ProperTrailers]')])):  #174 (line in Coconut source)
    __slots__ = ()  #174 (line in Coconut source)
    _coconut_is_data = True  #174 (line in Coconut source)
    __match_args__ = ('headers', 'incoming')  #174 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #174 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #174 (line in Coconut source)
    def __eq__(self, other):  #174 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #174 (line in Coconut source)
    def __hash__(self):  #174 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #174 (line in Coconut source)
    if not TYPE_CHECKING:  #174 (line in Coconut source)
        headers: Either[ProperTrailers, ResponseHeaders]  #174 (line in Coconut source)
        incoming: Incoming[ProperTrailers]  #174 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #174 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #174 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #174 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #174 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #174 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (headers, incoming,) = _coconut.data_field_getters(2)  #174 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #174 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('headers', 'incoming'))  #174 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #180 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #180 (line in Coconut source)
if TYPE_CHECKING:  #180 (line in Coconut source)
    class _coconut_data_fields_Call(_coconut.typing.Tuple['RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]', 'Compression', 'Outgoing', 'TVar[Maybe[_Answer]]', 'Failure', 'TVar[bool]', 'TVar[T.Tuple[T.Any, ...]]', 'IORef[_coconut.typing.Callable[[GrpcException], IO[T.Any]]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #180 (line in Coconut source)
        __match_args__ = ('callRPC', 'compression', 'outgoing', 'answer', 'failure', 'isClosing', 'threads', 'onCancellation')  #180 (line in Coconut source)
        def __new__(cls,  #180 (line in Coconut source)
            callRPC: 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]',  #181 (line in Coconut source)
            compression: 'Compression',  #182 (line in Coconut source)
            outgoing: 'Outgoing',  #183 (line in Coconut source)
            answer: 'TVar[Maybe[_Answer]]',  #184 (line in Coconut source)
            failure: 'Failure',  #185 (line in Coconut source)
            # (that the call is over, and its stream with it)
            isClosing: 'TVar[bool]',  #187 (line in Coconut source)
            threads: 'TVar[T.Tuple[T.Any, ...]]',  #188 (line in Coconut source)
            onCancellation: 'IORef[_coconut.typing.Callable[[GrpcException], IO[T.Any]]]'):  #189 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def callRPC(self) -> 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def compression(self) -> 'Compression':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def outgoing(self) -> 'Outgoing':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def answer(self) -> 'TVar[Maybe[_Answer]]':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def failure(self) -> 'Failure':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def isClosing(self) -> 'TVar[bool]':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def threads(self) -> 'TVar[T.Tuple[T.Any, ...]]':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
        @_coconut.property  #180 (line in Coconut source)
        def onCancellation(self) -> 'IORef[_coconut.typing.Callable[[GrpcException], IO[T.Any]]]':  #180 (line in Coconut source)
            raise _coconut.NotImplementedError()  #180 (line in Coconut source)
else:  #180 (line in Coconut source)
    class _coconut_data_fields_Call(_coconut.NamedTuple("Call", [("callRPC", 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]'), ("compression", 'Compression'), ("outgoing", 'Outgoing'), ("answer", 'TVar[Maybe[_Answer]]'), ("failure", 'Failure'), ("isClosing", 'TVar[bool]'), ("threads", 'TVar[T.Tuple[T.Any, ...]]'), ("onCancellation", 'IORef[_coconut.typing.Callable[[GrpcException], IO[T.Any]]]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #180 (line in Coconut source)
        __slots__ = ()  #180 (line in Coconut source)
class Call(_coconut_data_fields_Call[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #180 (line in Coconut source)
    """
    data Call rpc
    """  #193 (line in Coconut source)


    __slots__ = ()  #180 (line in Coconut source)
    _coconut_is_data = True  #180 (line in Coconut source)
    __match_args__ = ('callRPC', 'compression', 'outgoing', 'answer', 'failure', 'isClosing', 'threads', 'onCancellation')  #180 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #180 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #180 (line in Coconut source)
    def __eq__(self, other):  #180 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #180 (line in Coconut source)
    def __hash__(self):  #180 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #180 (line in Coconut source)
    if not TYPE_CHECKING:  #180 (line in Coconut source)
        callRPC: RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]  #180 (line in Coconut source)
        compression: Compression  #180 (line in Coconut source)
        outgoing: Outgoing  #180 (line in Coconut source)
        answer: TVar[Maybe[_Answer]]  #180 (line in Coconut source)
        failure: Failure  #180 (line in Coconut source)
        isClosing: TVar[bool]  #180 (line in Coconut source)
        threads: TVar[T.Tuple[T.Any, ...]]  #180 (line in Coconut source)
        onCancellation: IORef[_coconut.typing.Callable[[GrpcException], IO[T.Any]]]  #180 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #180 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #180 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #180 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #180 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #180 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #180 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (callRPC, compression, outgoing, answer, failure, isClosing, threads, onCancellation,) = _coconut.data_field_getters(8)  #180 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #180 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('callRPC', 'compression', 'outgoing', 'answer', 'failure', 'isClosing', 'threads', 'onCancellation'))  #180 (line in Coconut source)

_NO_ANSWER: Maybe[_Answer] = Nothing()  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)
_NO_THREADS: T.Tuple[T.Any, ...] = ()  #197 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #197 (line in Coconut source)
_THROWN: _coconut.typing.Callable[[GrpcException], IO[T.Any]] = throwIO  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)


# Setting up:


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #204 (line in Coconut source)
_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #204 (line in Coconut source)

@_coconut_tco  #214 (line in Coconut source)
def withRPC(  #204 (line in Coconut source)
    conn: Connection,  #205 (line in Coconut source)
    params: CallParams,  #206 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_1, _coconut_typevar_O_1],  #207 (line in Coconut source)
    action: _coconut.typing.Callable[[Call[_coconut_typevar_I_1, _coconut_typevar_O_1]], IO[_coconut_typevar_A_0]]  #208 (line in Coconut source)
    ) -> IO[_coconut_typevar_A_0]:  #209 (line in Coconut source)
    """
    withRPC :: Connection -> CallParams rpc -> Proxy rpc -> (Call rpc -> IO a) -> IO a
    -- makes a call. If the action ends before the server has said everything,
    --  that's told to cancel it, and it's a GrpcCancelled here
    """  #214 (line in Coconut source)
    return _coconut_tail_call_of(generalBracket(  #215 (line in Coconut source)
        _startRPC(conn, params, rpc), _closeRPC, action  #216 (line in Coconut source)
        ).__fmap__)(_coconut.operator.itemgetter((0)))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withRPC)  #204 (line in Coconut source)


@_coconut_tco  #220 (line in Coconut source)
def _request_headers(  #220 (line in Coconut source)
    conn: Connection,  #221 (line in Coconut source)
    params: CallParams,  #222 (line in Coconut source)
    compression: Compression  #223 (line in Coconut source)
    ) -> RequestHeaders:  #224 (line in Coconut source)
    return _coconut_tail_call_of(RequestHeaders)(  #225 (line in Coconut source)
        requestTimeout=(  #226 (line in Coconut source)
            params.callTimeout  #227 (line in Coconut source)
            if (isinstance)(params.callTimeout, Just)  #228 (line in Coconut source)
            else conn.connParams.connDefaultTimeout),  #229 (line in Coconut source)
        requestCompression=(  #231 (line in Coconut source)
            nothing  #232 (line in Coconut source)
            if compressionIsIdentity(compression)  #233 (line in Coconut source)
            else Just(compression.compressionId)),  #234 (line in Coconut source)
        requestAcceptCompression=Just(conn.connParams.connCompression.offer),  #236 (line in Coconut source)
        requestContentType=conn.connParams.connContentType,  #237 (line in Coconut source)
        requestMessageType=Just(MessageTypeDefault()),  #238 (line in Coconut source)
        requestUserAgent=Just(b"grpc-coconut-prelude"),  #239 (line in Coconut source)
        requestIncludeTE=True,  #240 (line in Coconut source)
        requestMetadata=params.callRequestMetadata)  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request_headers)  #220 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #246 (line in Coconut source)
_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #246 (line in Coconut source)

@do  #245 (line in Coconut source)
@_coconut_lazy_annotated  #246 (line in Coconut source)
async def _startRPC(  #246 (line in Coconut source)
    conn: Connection,  #247 (line in Coconut source)
    params: CallParams,  #248 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_2, _coconut_typevar_O_2]  #249 (line in Coconut source)
    ) -> IO[Call[_coconut_typevar_I_2, _coconut_typevar_O_2]]:  #250 (line in Coconut source)
    send = await atomically(getConnectionToServer(conn))  #251 (line in Coconut source)
    compression = await getOutboundCompression(conn)  #252 (line in Coconut source)
    outgoing = await newOutgoing()  #253 (line in Coconut source)
    answer = await newTVarIO(_NO_ANSWER)  #254 (line in Coconut source)
    failure = await newFailure()  #255 (line in Coconut source)
    isClosing = await newTVarIO(False)  #256 (line in Coconut source)
    threads = await newTVarIO(_NO_THREADS)  #257 (line in Coconut source)
    cancelled = await newIORef(_THROWN)  #258 (line in Coconut source)
    rpcCall = Call(  #259 (line in Coconut source)
        rpc, compression, outgoing, answer, failure, isClosing, threads, cancelled)  #260 (line in Coconut source)
    headers = _request_headers(conn, params, compression)  #262 (line in Coconut source)
    worker = await async_(_requesting(conn, send, rpcCall, headers))  #263 (line in Coconut source)
    timer = await (  #264 (line in Coconut source)
        forkIO(_timing_out(rpcCall, headers.requestTimeout.x))  #265 (line in Coconut source)
        if (isinstance)(headers.requestTimeout, Just)  #266 (line in Coconut source)
        else IO.__pure__(None))  #267 (line in Coconut source)
    await atomically(writeTVar(threads, (worker, timer)))  #269 (line in Coconut source)
    return IO.__pure__(rpcCall)  #270 (line in Coconut source)



_LONG = 10**15  #273 (line in Coconut source)


@do  #276 (line in Coconut source)
@_coconut_lazy_annotated  #277 (line in Coconut source)
async def _timing_out(rpcCall: Call[T.Any, T.Any], after: Timeout) -> IO[T.Any]:  #277 (line in Coconut source)
    await threadDelay(min(timeoutToMicro(after), _LONG))  #278 (line in Coconut source)
    return atomically(failWith(rpcCall.failure, GrpcException(GrpcDeadlineExceeded())))  #279 (line in Coconut source)


#: what ends all of a connection's calls

_CONNECTION_ERRORS = (  #283 (line in Coconut source)
    BadThingHappen,  #284 (line in Coconut source)
    ConnectionErrorIsReceived,  #285 (line in Coconut source)
    ConnectionErrorIsSent,  #286 (line in Coconut source)
    ConnectionIsClosed,  #287 (line in Coconut source)
    ConnectionIsReset,  #288 (line in Coconut source)
    ConnectionIsTimeout,  #289 (line in Coconut source)
    RequestIsUnprocessed)  #290 (line in Coconut source)


@do  #294 (line in Coconut source)
@_coconut_lazy_annotated  #295 (line in Coconut source)
async def _requesting(  #295 (line in Coconut source)
    conn: Connection,  #296 (line in Coconut source)
    send: SendRequest,  #297 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #298 (line in Coconut source)
    headers: RequestHeaders  #299 (line in Coconut source)
    ) -> IO[T.Any]:  #300 (line in Coconut source)
    """Makes the request, and keeps it open for as long as the call goes on."""  #301 (line in Coconut source)
    req = requestStreamingIface(  #302 (line in Coconut source)
        methodPost,  #303 (line in Coconut source)
        rpcPath(rpcCall.callRPC),  #304 (line in Coconut source)
        list(buildRequestHeaders(rpcCall.callRPC, headers)),  #305 (line in Coconut source)
        _coconut_partial(sendingBody, rpcCall.outgoing))  #306 (line in Coconut source)

    @do  #309 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Response": lambda: not TYPE_CHECKING and Response, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #310 (line in Coconut source)
    async def answered(res: Response) -> IO[T.Any]:  #310 (line in Coconut source)
        answer = await _answer(conn, rpcCall.callRPC, res)  #311 (line in Coconut source)
        await atomically(writeTVar(rpcCall.answer, Just(answer)))  #312 (line in Coconut source)
        return atomically(readTVar(rpcCall.isClosing).__bind__(check))  #313 (line in Coconut source)


    result = await try_(  #315 (line in Coconut source)
        send(setRequestGiveUp(req, _over(rpcCall)), answered), BaseException)  #316 (line in Coconut source)
    if (isinstance)(result, Right):  #318 (line in Coconut source)
        return IO.__pure__(())  #319 (line in Coconut source)
    await (  #320 (line in Coconut source)
        atomically(noteDisconnected(conn, send))  #321 (line in Coconut source)
        if (isinstance)(result.x, _CONNECTION_ERRORS)  #322 (line in Coconut source)
        else IO.__pure__(()))  #323 (line in Coconut source)
    return atomically(failWith(rpcCall.failure, _explained(result.x)))  #325 (line in Coconut source)



@do  #328 (line in Coconut source)
@_coconut_lazy_annotated  #329 (line in Coconut source)
async def _over(rpcCall: Call[T.Any, T.Any]) -> STM[T.Any]:  #329 (line in Coconut source)
    """Waits until nothing else should happen in a call."""  #330 (line in Coconut source)
    isClosing = await readTVar(rpcCall.isClosing)  #331 (line in Coconut source)
    failure = await readTVar(rpcCall.failure)  #332 (line in Coconut source)
    return check(isClosing or (isinstance)(failure, Just))  #333 (line in Coconut source)



def _header_list(res: Response) -> T.List[Header]:  #336 (line in Coconut source)
    return [(token.tokenKey, value)  #337 (line in Coconut source)
        for token, value in responseHeaders(res)[0]  #338 (line in Coconut source)
        if not token.tokenKey.foldedCase.startswith(b":")]  #339 (line in Coconut source)


#: how much of an error's page is told
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header_list)  #336 (line in Coconut source)


_MUCH = 65536  #344 (line in Coconut source)


@do  #347 (line in Coconut source)
@_coconut_lazy_annotated  #348 (line in Coconut source)
async def _page(res: Response, before: bytes) -> IO[bytes]:  #348 (line in Coconut source)
    """The start of a response's body."""  #349 (line in Coconut source)
    chunk, isLast = await getResponseBodyChunk_(res)  #350 (line in Coconut source)
    page = before + chunk  #351 (line in Coconut source)
    return IO.__pure__(page) if isLast or len(page) > _MUCH else _page(res, page)  #352 (line in Coconut source)



@do  #355 (line in Coconut source)
@_coconut_lazy_annotated  #356 (line in Coconut source)
async def _answer(  #356 (line in Coconut source)
    conn: Connection,  #357 (line in Coconut source)
    rpc: RPC[T.Any, T.Any],  #358 (line in Coconut source)
    res: Response  #359 (line in Coconut source)
    ) -> IO[_Answer]:  #360 (line in Coconut source)
    """What a response starts with, or an exception if it isn't one to a call."""  #361 (line in Coconut source)
    found = responseStatus(res)  #362 (line in Coconut source)
    status = found.x if (isinstance)(found, Just) else Status(200)  #363 (line in Coconut source)
    headers = _header_list(res)  #364 (line in Coconut source)
    body = b"" if status.statusCode == 200 else await _page(res, b"")  #365 (line in Coconut source)
    _coconut_case_match_to_0 = classifyServerResponse(rpc, status, headers, body)  #366 (line in Coconut source)
    if not TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_sentinel  #367 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #367 (line in Coconut source)
    if TYPE_CHECKING:  #367 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #367 (line in Coconut source)
        _coconut_match_set_name_err = _coconut.unmatched  #367 (line in Coconut source)
        err = _coconut.unmatched  #367 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #367 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Left, 'Left', 1)  # type: _coconut_matched_fields  #367 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #367 (line in Coconut source)
            _coconut_match_set_name_err = _coconut_match_temp_1[0]  #367 (line in Coconut source)
            _coconut_case_match_check_0 = True  #367 (line in Coconut source)
    if _coconut_case_match_check_0:  #367 (line in Coconut source)
        err = _coconut_match_set_name_err  #367 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #367 (line in Coconut source)
        return throwIO(err)  #368 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #369 (line in Coconut source)
        if not TYPE_CHECKING:  #369 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))  #369 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #369 (line in Coconut source)
            if TYPE_CHECKING:  #369 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #369 (line in Coconut source)
                _coconut_match_set_name_trailers = _coconut.unmatched  #369 (line in Coconut source)
                trailers = _coconut.unmatched  #369 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #369 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1)  # type: _coconut_matched_fields  #369 (line in Coconut source)
                if _coconut_match_temp_0 is not None:  #369 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_0[0]  #369 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #369 (line in Coconut source)
                        _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #369 (line in Coconut source)
                        if _coconut_match_temp_3 is not None:  #369 (line in Coconut source)
                            _coconut_match_set_name_trailers = _coconut_match_temp_3[0]  #369 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #369 (line in Coconut source)
            if _coconut_case_match_check_0:  #369 (line in Coconut source)
                trailers = _coconut_match_set_name_trailers  #369 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #369 (line in Coconut source)
            await _or_throw(  #370 (line in Coconut source)
                checkContentType(rpc, headers)  #371 (line in Coconut source)
                if conn.connParams.connVerifyHeaders and status.statusCode == 200  #372 (line in Coconut source)
                else Right(()))  #373 (line in Coconut source)
            await _verified(conn, trailers.properTrailersInvalid)  #375 (line in Coconut source)
            incoming = await newIncoming(  #376 (line in Coconut source)
                noCompression, IO.__pure__((b"", True)), IO.__pure__(trailers))  #377 (line in Coconut source)
            return IO.__pure__(_Answer(Left(trailers), incoming))  #379 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #380 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #380 (line in Coconut source)
            if TYPE_CHECKING:  #380 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #380 (line in Coconut source)
                _coconut_match_set_name_head = _coconut.unmatched  #380 (line in Coconut source)
                head = _coconut.unmatched  #380 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_0, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right))):  #380 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_case_match_to_0, Right, 'Right', 1) if TYPE_CHECKING or _coconut_match_temp_0 is not _coconut_case_match_to_0 else _coconut_case_match_to_0  # type: _coconut_matched_fields  #380 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #380 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_temp_4[0]  #380 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_5, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #380 (line in Coconut source)
                        _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Right, 'Right', 1)  # type: _coconut_matched_fields  #380 (line in Coconut source)
                        if _coconut_match_temp_6 is not None:  #380 (line in Coconut source)
                            _coconut_match_set_name_head = _coconut_match_temp_6[0]  #380 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #380 (line in Coconut source)
            if _coconut_case_match_check_0:  #380 (line in Coconut source)
                head = _coconut_match_set_name_head  #380 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #380 (line in Coconut source)
            await _verified(conn, head.responseInvalid)  #381 (line in Coconut source)
            await atomically(updateConnectionMeta(conn, head))  #382 (line in Coconut source)
            compression = await _decompressing(conn, head.responseCompression)  #383 (line in Coconut source)
            messages = await newIncoming(  #384 (line in Coconut source)
                compression, getResponseBodyChunk_(res), _trailers(rpc, res))  #385 (line in Coconut source)
            return IO.__pure__(_Answer(Right(head), messages))  #387 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #366 (line in Coconut source)
        if TYPE_CHECKING:  #366 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #366 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #366 (line in Coconut source)
                _coconut.match_already_handled()  #366 (line in Coconut source)
            elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #366 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #366 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Right)(_coconut_case_match_to_0))[0]  #366 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Left, 1)[0] or Left) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Right, 1)[0] or Right):  #366 (line in Coconut source)
                    _coconut.match_already_handled()  #366 (line in Coconut source)
                else:  #366 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #366 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #366 (line in Coconut source)
            else:  #366 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #366 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #366 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _verified(conn: Connection, invalid: _coconut.typing.Sequence[AnyInvalidHeader]) -> IO[T.Any]:  #390 (line in Coconut source)
    if invalid and conn.connParams.connVerifyHeaders:  #392 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(CallSetupInvalidResponseHeaders(invalid))  #391 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_verified)  #390 (line in Coconut source)


if TYPE_CHECKING:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    def _decompressing(conn: Connection, name: Maybe[str]) -> IO[Compression]:  #397 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #397 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(name, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #397 (line in Coconut source)
                pass  #397 (line in Coconut source)
            else:  #397 (line in Coconut source)
                _coconut.match_must_be_total(name)  #397 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #399 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #399 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_0):  #399 (line in Coconut source)
            return IO.__pure__(noCompression)  #399 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #400 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #400 (line in Coconut source)
            found = getSupported(conn.connParams.connCompression, _coconut_case_name_0)  #401 (line in Coconut source)
            return (  #402 (line in Coconut source)
                throwIO(CallSetupUnsupportedCompression(_coconut_case_name_0))  #403 (line in Coconut source)
                if found is None  #404 (line in Coconut source)
                else IO.__pure__(found))  #405 (line in Coconut source)


        raise _coconut.NotImplementedError  #397 (line in Coconut source)
else:  #397 (line in Coconut source)
    @_coconut_tco  #397 (line in Coconut source)
    @_coconut_match_params('2 conn, name', {"conn": 'Connection', "name": 'Maybe[str]', "return": 'IO[Compression]'})  #397 (line in Coconut source)
    def _decompressing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #397 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #397 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #397 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #397 (line in Coconut source)
        if not _coconut_match_check_0:  #399 (line in Coconut source)
            if _coconut_match_args_len == 2:  #399 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[1]  #399 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_7, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #399 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_fields(_coconut_match_temp_7, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #399 (line in Coconut source)
                    if _coconut_match_temp_8 is not None:  #399 (line in Coconut source)
                        if not _coconut_match_kwargs:  #399 (line in Coconut source)
                            _coconut_match_check_0 = True  #399 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_8 is None:  #399 (line in Coconut source)
                        _coconut_match_check_0 = None  #399 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_7, Nothing, 'Nothing', 0, ())  #399 (line in Coconut source)
            if _coconut_match_check_0:  #399 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(noCompression)  #399 (line in Coconut source)

        if not _coconut_match_check_0:  #400 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("conn" not in _coconut_match_kwargs):  #400 (line in Coconut source)
                _coconut_match_set_name_conn = _coconut_match_args[0]  #400 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #400 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_9, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #400 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_fields(_coconut_match_temp_9, Just, 'Just', 1)  # type: _coconut_matched_fields  #400 (line in Coconut source)
                    if _coconut_match_temp_10 is not None:  #400 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_10[0]  #400 (line in Coconut source)
                        if not _coconut_match_kwargs:  #400 (line in Coconut source)
                            _coconut_match_check_0 = True  #400 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_10 is None:  #400 (line in Coconut source)
                        _coconut_match_check_0 = None  #400 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_9, Just, 'Just', 1, ())  #400 (line in Coconut source)
            if _coconut_match_check_0:  #400 (line in Coconut source)
                conn = _coconut_match_set_name_conn  #400 (line in Coconut source)
                name = _coconut_match_set_name_name  #400 (line in Coconut source)

                found = getSupported(conn.connParams.connCompression, name)  #401 (line in Coconut source)
                if found is None:  #404 (line in Coconut source)
                    return _coconut_tail_call_of(throwIO)(CallSetupUnsupportedCompression(name))  #403 (line in Coconut source)
                return _coconut_tail_call_of(IO.__pure__)(found)  #405 (line in Coconut source)



        if not _coconut_match_check_0:  #397 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decompressing', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #397 (line in Coconut source)




@do  #409 (line in Coconut source)
@_coconut_lazy_annotated  #410 (line in Coconut source)
async def _trailers(rpc: RPC[T.Any, T.Any], res: Response) -> IO[ProperTrailers]:  #410 (line in Coconut source)
    table = await getResponseTrailers(res)  #411 (line in Coconut source)
    return (  #412 (line in Coconut source)
        IO.__pure__(parseProperTrailers(  #413 (line in Coconut source)
            rpc, [(token.tokenKey, value) for token, value in table.x[0]]))  #414 (line in Coconut source)
        if (isinstance)(table, Just) and table.x[0]  #416 (line in Coconut source)
        else throwIO(GrpcException(  #417 (line in Coconut source)
            GrpcUnknown(), Just("Call closed without trailers"))))  #418 (line in Coconut source)


# What went wrong:



_BY_CODE: T.Mapping[ErrorCode, GrpcError] = _coconut_frozendict({Cancel: GrpcCancelled(),  #426 (line in Coconut source)
    RefusedStream: GrpcUnavailable(),  #428 (line in Coconut source)
    EnhanceYourCalm: GrpcResourceExhausted(),  #429 (line in Coconut source)
    InadequateSecurity: GrpcPermissionDenied()})  #430 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #426 (line in Coconut source)


if TYPE_CHECKING:  #434 (line in Coconut source)
    @_coconut_tco  #434 (line in Coconut source)
    def _explained(err: BaseException) -> BaseException:  #434 (line in Coconut source)
        """
    What a call ends with if its stream did with an exception (as gRPC's
    protocol says for the codes that the server can reset it with).
    """  #434 (line in Coconut source)

        _coconut_case_fields_2 = _coconut_match_fields(None, StreamErrorIsReceived, 'StreamErrorIsReceived', 2)  # type: _coconut_matched_fields  #440 (line in Coconut source)
        if _coconut.isinstance(err, StreamErrorIsReceived):  #440 (line in Coconut source)
            code = _coconut.data_fields_tuple(_coconut.fields_of(StreamErrorIsReceived)(err))[0]  #440 (line in Coconut source)
            return GrpcException(  #440 (line in Coconut source)
                _BY_CODE.get(code, GrpcInternal()),  #441 (line in Coconut source)
                Just(f"The server reset the stream: {code!r}"))  #442 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(RequestIsUnprocessed, _coconut.typing.cast(RequestIsUnprocessed, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #444 (line in Coconut source)
        if _coconut.is_instance(err, _coconut_case_instance_1):  #444 (line in Coconut source)
            _coconut_case_err_0 = err  #444 (line in Coconut source)
            return GrpcException(  #444 (line in Coconut source)
                GrpcUnavailable(), Just("The server is going away"))  #445 (line in Coconut source)
        if _coconut.bool():  #447 (line in Coconut source)
            _coconut_case_err_1 = _coconut_sentinel  #447 (line in Coconut source)
            return ServerDisconnected(_coconut_case_err_1)  #447 (line in Coconut source)
        _coconut_case_err_2 = _coconut_sentinel  #448 (line in Coconut source)
        return _coconut_case_err_2  #448 (line in Coconut source)


else:  #434 (line in Coconut source)
    @_coconut_tco  #434 (line in Coconut source)
    @_coconut_match_params('0 err', {"err": 'BaseException', "return": 'BaseException'})  #434 (line in Coconut source)
    def _explained(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #434 (line in Coconut source)
        """
    What a call ends with if its stream did with an exception (as gRPC's
    protocol says for the codes that the server can reset it with).
    """  #434 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #434 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #434 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #434 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #434 (line in Coconut source)
        if not _coconut_match_check_1:  #440 (line in Coconut source)
            if _coconut_match_args_len == 1:  #440 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0]  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, StreamErrorIsReceived if TYPE_CHECKING or _coconut_type(StreamErrorIsReceived) is _coconut_type else _coconut_checkable(StreamErrorIsReceived)):  #440 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, StreamErrorIsReceived, 'StreamErrorIsReceived', 2)  # type: _coconut_matched_fields  #440 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #440 (line in Coconut source)
                        _coconut_match_set_name_code = _coconut_match_temp_12[0]  #440 (line in Coconut source)
                        if not _coconut_match_kwargs:  #440 (line in Coconut source)
                            _coconut_match_check_1 = True  #440 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #440 (line in Coconut source)
                        _coconut_match_check_1 = None  #440 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_11, StreamErrorIsReceived, 'StreamErrorIsReceived', 2, ())  #440 (line in Coconut source)
            if _coconut_match_check_1:  #440 (line in Coconut source)
                code = _coconut_match_set_name_code  #440 (line in Coconut source)

                return _coconut_tail_call_of(GrpcException)(  #440 (line in Coconut source)
                    _BY_CODE.get(code, GrpcInternal()),  #441 (line in Coconut source)
                    Just(f"The server reset the stream: {code!r}"))  #442 (line in Coconut source)

        if not _coconut_match_check_1:  #444 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #444 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)):  #444 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #444 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_13, RequestIsUnprocessed):  #444 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_13  #444 (line in Coconut source)
                    if not _coconut_match_kwargs:  #444 (line in Coconut source)
                        _coconut_match_check_1 = True  #444 (line in Coconut source)
            if _coconut_match_check_1:  #444 (line in Coconut source)
                err = _coconut_match_set_name_err  #444 (line in Coconut source)

                return _coconut_tail_call_of(GrpcException)(  #444 (line in Coconut source)
                    GrpcUnavailable(), Just("The server is going away"))  #445 (line in Coconut source)

        if not _coconut_match_check_1:  #447 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #447 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)):  #447 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #447 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_14, (HTTP2Error, OSError)):  #447 (line in Coconut source)
                    _coconut_match_set_name_err = _coconut_match_temp_14  #447 (line in Coconut source)
                    if not _coconut_match_kwargs:  #447 (line in Coconut source)
                        _coconut_match_check_1 = True  #447 (line in Coconut source)
            if _coconut_match_check_1:  #447 (line in Coconut source)
                err = _coconut_match_set_name_err  #447 (line in Coconut source)

                return ServerDisconnected(err)  #447 (line in Coconut source)

        if not _coconut_match_check_1:  #448 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #448 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("err" in _coconut_match_kwargs)):  #448 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("err")  #448 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_15  #448 (line in Coconut source)
                if not _coconut_match_kwargs:  #448 (line in Coconut source)
                    _coconut_match_check_1 = True  #448 (line in Coconut source)
            if _coconut_match_check_1:  #448 (line in Coconut source)
                err = _coconut_match_set_name_err  #448 (line in Coconut source)

                return err  #448 (line in Coconut source)



        if not _coconut_match_check_1:  #434 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _explained', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #434 (line in Coconut source)




@do  #451 (line in Coconut source)
@_coconut_lazy_annotated  #452 (line in Coconut source)
async def _answered(rpcCall: Call[T.Any, T.Any]) -> STM[_Answer]:  #452 (line in Coconut source)
    answer = await readTVar(rpcCall.answer)  #453 (line in Coconut source)
    return STM.__pure__(answer.x) if (isinstance)(answer, Just) else STM.__empty__()  #454 (line in Coconut source)



@_coconut_tco  #457 (line in Coconut source)
def _waited(rpcCall: Call[T.Any, T.Any]) -> IO[_Answer]:  #457 (line in Coconut source)
    return _coconut_tail_call_of(atomically)(  #457 (line in Coconut source)
        (orElse)  #458 (line in Coconut source)
        (  #457 (line in Coconut source)
        unlessFailed(rpcCall.failure), _answered(rpcCall)))  #458 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_waited)  #457 (line in Coconut source)


@do  #462 (line in Coconut source)
@_coconut_lazy_annotated  #463 (line in Coconut source)
async def _why(rpcCall: Call[T.Any, T.Any], err: BaseException) -> IO[T.Any]:  #463 (line in Coconut source)
    """Throws what was wrong with a call when sending or receiving failed."""  #464 (line in Coconut source)
    failure = await readTVarIO(rpcCall.failure)  #465 (line in Coconut source)
    if (isinstance)(failure, Just):  #466 (line in Coconut source)
        return throwIO(failure.x)  #467 (line in Coconut source)
    if (isinstance)(err, StreamErrorIsReceived) or (isinstance)(err, StreamTerminated):  #468 (line in Coconut source)
        # (the server can have answered without waiting for all of the inputs)
        answer = await _waited(rpcCall)  #470 (line in Coconut source)
        told = await try_(skipAll(answer.incoming))  #471 (line in Coconut source)
        ended = (  #472 (line in Coconut source)
            grpcClassifyTermination(told.x).__fmap__(lambda _: CallHasEnded())  #473 (line in Coconut source)
            if (isinstance)(told, Right)  #474 (line in Coconut source)
            else Left(_explained(err)))  #475 (line in Coconut source)
        return throwIO(ended.x)  #477 (line in Coconut source)
    return throwIO(_explained(err))  #478 (line in Coconut source)



_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #481 (line in Coconut source)

@_coconut_tco  #482 (line in Coconut source)
def _explaining(rpcCall: Call[T.Any, T.Any], action: IO[_coconut_typevar_A_1]) -> IO[_coconut_typevar_A_1]:  #481 (line in Coconut source)
    @_coconut_tco  #482 (line in Coconut source)
    def handler(  #482 (line in Coconut source)
        err: _coconut.typing.Union[HTTP2Error, RequestGivenUp, StreamTerminated, OSError]) -> IO[_coconut_typevar_A_1]:  #484 (line in Coconut source)
        return _coconut_tail_call_of(_why)(rpcCall, err)  #484 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"_coconut": lambda: _coconut, "HTTP2Error": lambda: HTTP2Error, "RequestGivenUp": lambda: RequestGivenUp, "StreamTerminated": lambda: StreamTerminated, "OSError": lambda: OSError, "IO": lambda: IO, "_coconut_typevar_A_1": lambda: _coconut_typevar_A_1})  #482 (line in Coconut source)


    return _coconut_tail_call_of(catch)(action, handler)  #486 (line in Coconut source)


# The end:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explaining)  #481 (line in Coconut source)


@do  #492 (line in Coconut source)
@_coconut_lazy_annotated  #493 (line in Coconut source)
async def _closeRPC(  #493 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #494 (line in Coconut source)
    exit_case: ExitCase[T.Any]  #495 (line in Coconut source)
    ) -> IO[T.Any]:  #496 (line in Coconut source)
    answer = await readTVarIO(rpcCall.answer)  #497 (line in Coconut source)
    failure = await readTVarIO(rpcCall.failure)  #498 (line in Coconut source)
    isDone = (isinstance)(failure, Just) or (  #499 (line in Coconut source)
        (isinstance)(answer, Just) and await isFinished(answer.x.incoming))  #500 (line in Coconut source)
    await atomically(  #502 (line in Coconut source)
        stopSending(rpcCall.outgoing, False)  #503 (line in Coconut source)
        .__bind__(lambda _: writeTVar(rpcCall.isClosing, True)))  #504 (line in Coconut source)
    worker, timer = await readTVarIO(rpcCall.threads)  #506 (line in Coconut source)
    await (killThread(timer) if timer is not None else IO.__pure__(()))  #507 (line in Coconut source)
    await waitCatch(T.cast(T.Any, worker))  #508 (line in Coconut source)
    return (  #509 (line in Coconut source)
        readIORef(rpcCall.onCancellation).__bind__(lambda handler: handler(  #510 (line in Coconut source)
            GrpcException(GrpcCancelled(), Just("Channel discarded by client"))))  #511 (line in Coconut source)
        if (isinstance)(exit_case, ExitCaseSuccess) and not isDone  #513 (line in Coconut source)
        else IO.__pure__(()))  #514 (line in Coconut source)



@_coconut_tco  #518 (line in Coconut source)
def setOnCancellation(  #518 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #519 (line in Coconut source)
    handler: _coconut.typing.Callable[[GrpcException], IO[T.Any]]  #520 (line in Coconut source)
    ) -> IO[Unit]:  #521 (line in Coconut source)
    """
    setOnCancellation :: Call rpc -> (GrpcException -> IO ()) -> IO ()
    -- what's done if the call's action ends before the call has, instead of
    --  throwing a GrpcCancelled
    """  #526 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(rpcCall.onCancellation, handler)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setOnCancellation)  #518 (line in Coconut source)


@_coconut_tco  #530 (line in Coconut source)
def expectCancellation(rpcCall: Call[T.Any, T.Any]) -> IO[Unit]:  #530 (line in Coconut source)
    """
    expectCancellation :: Call rpc -> IO ()
    """  #533 (line in Coconut source)
    return _coconut_tail_call_of(setOnCancellation)(rpcCall, lambda _err: IO.__pure__(()))  #534 (line in Coconut source)


# Sending:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(expectCancellation)  #530 (line in Coconut source)


if TYPE_CHECKING:  #540 (line in Coconut source)
    _coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #540 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    def sendInputWithMeta(rpcCall: Call[_coconut_typevar_I_3, T.Any], elem: AnyStreamElem[T.Any, (_coconut.typing.Tuple[OutboundMeta, _coconut_typevar_I_3])]) -> IO[Unit]:  #540 (line in Coconut source)
        """
    sendInputWithMeta :: Call rpc -> StreamElem NoMetadata (OutboundMeta, Input rpc) -> IO ()
    """  #540 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #540 (line in Coconut source)
            if _coconut.isinstance(elem, _coconut.unhandled_data_type(NoMoreElems, 1)[0] or NoMoreElems) or _coconut.isinstance(elem, _coconut.unhandled_data_type(StreamElem, 1)[0] or StreamElem) and _coconut.isinstance(elem, _coconut.unhandled_data_type(FinalElem, 2)[0] or FinalElem):  #540 (line in Coconut source)
                pass  #540 (line in Coconut source)
            elif _coconut.isinstance(elem, _coconut.unhandled_data_type(StreamElem, 1)[0] or StreamElem):  #540 (line in Coconut source)
                _coconut.match_unhandled(elem)  #540 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(StreamElem)(elem))[0]  #540 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #540 (line in Coconut source)
                    pass  #540 (line in Coconut source)
                else:  #540 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #540 (line in Coconut source)
            elif _coconut.isinstance(elem, _coconut.unhandled_data_type(FinalElem, 2)[0] or FinalElem):  #540 (line in Coconut source)
                _coconut.match_unhandled(elem)  #540 (line in Coconut source)
                _coconut_exhaustiveness_field_2 = _coconut.data_fields_tuple(_coconut.fields_of(FinalElem)(elem))[0]  #540 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_2) == 2:  #540 (line in Coconut source)
                    pass  #540 (line in Coconut source)
                else:  #540 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_2, _coconut_exhaustiveness_field_2 if not _coconut.isinstance(_coconut_exhaustiveness_field_2, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #540 (line in Coconut source)
            else:  #540 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #540 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, StreamElem, 'StreamElem', 1)  # type: _coconut_matched_fields  #548 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, FinalElem, 'FinalElem', 2)  # type: _coconut_matched_fields  #549 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, NoMoreElems, 'NoMoreElems', 1)  # type: _coconut_matched_fields  #550 (line in Coconut source)
        if _coconut.isinstance(elem, StreamElem) and _coconut.bool():  #548 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(StreamElem)(elem))[0]  #548 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #548 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #548 (line in Coconut source)
            _coconut_case_meta_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #548 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #548 (line in Coconut source)
            return _send(rpcCall, _coconut_case_meta_0, _coconut_case_x_0, False)  #548 (line in Coconut source)
        if _coconut.isinstance(elem, FinalElem) and _coconut.bool():  #549 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(FinalElem)(elem))[0]  #549 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #549 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #549 (line in Coconut source)
            _coconut_case_meta_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #549 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #549 (line in Coconut source)
            return _send(rpcCall, _coconut_case_meta_1, _coconut_case_x_1, True)  #549 (line in Coconut source)
        if _coconut.isinstance(elem, NoMoreElems):  #550 (line in Coconut source)
            return _explaining(  #550 (line in Coconut source)
                rpcCall, sendBytes(rpcCall.outgoing, unlessFailed(rpcCall.failure), b"", True))  #551 (line in Coconut source)


        raise _coconut.NotImplementedError  #540 (line in Coconut source)
else:  #540 (line in Coconut source)
    @_coconut_tco  #540 (line in Coconut source)
    @_coconut_match_params('2 rpcCall, elem', {"return": 'IO[Unit]'})  #540 (line in Coconut source)
    def sendInputWithMeta(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #540 (line in Coconut source)
        """
    sendInputWithMeta :: Call rpc -> StreamElem NoMetadata (OutboundMeta, Input rpc) -> IO ()
    """  #540 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #540 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #540 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #540 (line in Coconut source)
        if not _coconut_match_check_2:  #548 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rpcCall" not in _coconut_match_kwargs):  #548 (line in Coconut source)
                _coconut_match_set_name_rpcCall = _coconut_match_args[0]  #548 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[1]  #548 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_16, StreamElem if TYPE_CHECKING or _coconut_type(StreamElem) is _coconut_type else _coconut_checkable(StreamElem)):  #548 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_16, StreamElem, 'StreamElem', 1)  # type: _coconut_matched_fields  #548 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #548 (line in Coconut source)
                        _coconut_match_temp_18 = _coconut_match_temp_17[0]  #548 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list) or _coconut.isinstance(_coconut_match_temp_18, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_18, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_18) == 2):  #548 (line in Coconut source)
                            _coconut_match_set_name_meta = _coconut_match_temp_18[0]  #548 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_18[1]  #548 (line in Coconut source)
                            if not _coconut_match_kwargs:  #548 (line in Coconut source)
                                _coconut_match_check_2 = True  #548 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #548 (line in Coconut source)
                        _coconut_match_check_2 = None  #548 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_16, StreamElem, 'StreamElem', 1, ())  #548 (line in Coconut source)
            if _coconut_match_check_2:  #548 (line in Coconut source)
                rpcCall = _coconut_match_set_name_rpcCall  #548 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #548 (line in Coconut source)
                x = _coconut_match_set_name_x  #548 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_18, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_18, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_18, _coconut.str_like_types)):  #548 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(rpcCall, StreamElem((meta, x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #548 (line in Coconut source)

                return _coconut_tail_call_of(_send)(rpcCall, meta, x, False)  #548 (line in Coconut source)

        if not _coconut_match_check_2:  #549 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rpcCall" not in _coconut_match_kwargs):  #549 (line in Coconut source)
                _coconut_match_set_name_rpcCall = _coconut_match_args[0]  #549 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #549 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_19, FinalElem if TYPE_CHECKING or _coconut_type(FinalElem) is _coconut_type else _coconut_checkable(FinalElem)):  #549 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_19, FinalElem, 'FinalElem', 2)  # type: _coconut_matched_fields  #549 (line in Coconut source)
                    if _coconut_match_temp_20 is not None:  #549 (line in Coconut source)
                        _coconut_match_temp_21 = _coconut_match_temp_20[0]  #549 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 2):  #549 (line in Coconut source)
                            _coconut_match_set_name_meta = _coconut_match_temp_21[0]  #549 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_21[1]  #549 (line in Coconut source)
                            if not _coconut_match_kwargs:  #549 (line in Coconut source)
                                _coconut_match_check_2 = True  #549 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #549 (line in Coconut source)
                        _coconut_match_check_2 = None  #549 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_19, FinalElem, 'FinalElem', 2, ())  #549 (line in Coconut source)
            if _coconut_match_check_2:  #549 (line in Coconut source)
                rpcCall = _coconut_match_set_name_rpcCall  #549 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #549 (line in Coconut source)
                x = _coconut_match_set_name_x  #549 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #549 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(rpcCall, FinalElem((meta, x), _))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #549 (line in Coconut source)

                return _coconut_tail_call_of(_send)(rpcCall, meta, x, True)  #549 (line in Coconut source)

        if not _coconut_match_check_2:  #550 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rpcCall" not in _coconut_match_kwargs):  #550 (line in Coconut source)
                _coconut_match_set_name_rpcCall = _coconut_match_args[0]  #550 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #550 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, NoMoreElems if TYPE_CHECKING or _coconut_type(NoMoreElems) is _coconut_type else _coconut_checkable(NoMoreElems)):  #550 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_22, NoMoreElems, 'NoMoreElems', 1)  # type: _coconut_matched_fields  #550 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #550 (line in Coconut source)
                        if not _coconut_match_kwargs:  #550 (line in Coconut source)
                            _coconut_match_check_2 = True  #550 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #550 (line in Coconut source)
                        _coconut_match_check_2 = None  #550 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_22, NoMoreElems, 'NoMoreElems', 1, ())  #550 (line in Coconut source)
            if _coconut_match_check_2:  #550 (line in Coconut source)
                rpcCall = _coconut_match_set_name_rpcCall  #550 (line in Coconut source)

                return _coconut_tail_call_of(_explaining)(  #550 (line in Coconut source)
                    rpcCall, sendBytes(rpcCall.outgoing, unlessFailed(rpcCall.failure), b"", True))  #551 (line in Coconut source)



        if not _coconut_match_check_2:  #540 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sendInputWithMeta[I]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #540 (line in Coconut source)




_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #555 (line in Coconut source)

@_coconut_tco  #561 (line in Coconut source)
def _send(  #555 (line in Coconut source)
    rpcCall: Call[_coconut_typevar_I_4, T.Any],  #556 (line in Coconut source)
    meta: OutboundMeta,  #557 (line in Coconut source)
    x: _coconut_typevar_I_4,  #558 (line in Coconut source)
    isLast: bool  #559 (line in Coconut source)
    ) -> IO[Unit]:  #560 (line in Coconut source)
    return _coconut_tail_call_of(IO(lambda: rpcCall.callRPC.rpcSerializeInput(x)).__bind__)(lambda message: _explaining(  #561 (line in Coconut source)
        rpcCall,  #562 (line in Coconut source)
        sendMessage(  #563 (line in Coconut source)
            rpcCall.outgoing,  #564 (line in Coconut source)
            unlessFailed(rpcCall.failure),  #565 (line in Coconut source)
            rpcCall.compression,  #566 (line in Coconut source)
            meta,  #567 (line in Coconut source)
            message,  #568 (line in Coconut source)
            isLast)))  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #555 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #574 (line in Coconut source)

@_coconut_tco  #577 (line in Coconut source)
def sendInput(rpcCall: Call[_coconut_typevar_I_5, T.Any], elem: AnyStreamElem[T.Any, _coconut_typevar_I_5]) -> IO[Unit]:  #574 (line in Coconut source)
    """
    sendInput :: Call rpc -> StreamElem NoMetadata (Input rpc) -> IO ()
    """  #577 (line in Coconut source)
    return _coconut_tail_call_of(sendInputWithMeta)(rpcCall, elem.__fmap__(lambda x: (OutboundMeta(), x)))  #578 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendInput)  #574 (line in Coconut source)


_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #581 (line in Coconut source)

@_coconut_tco  #584 (line in Coconut source)
def sendNextInput(rpcCall: Call[_coconut_typevar_I_6, T.Any], x: _coconut_typevar_I_6) -> IO[Unit]:  #581 (line in Coconut source)
    """
    sendNextInput :: Call rpc -> Input rpc -> IO ()
    """  #584 (line in Coconut source)
    return _coconut_tail_call_of(_send)(rpcCall, OutboundMeta(), x, False)  #585 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendNextInput)  #581 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #588 (line in Coconut source)

@_coconut_tco  #591 (line in Coconut source)
def sendFinalInput(rpcCall: Call[_coconut_typevar_I_7, T.Any], x: _coconut_typevar_I_7) -> IO[Unit]:  #588 (line in Coconut source)
    """
    sendFinalInput :: Call rpc -> Input rpc -> IO ()
    """  #591 (line in Coconut source)
    return _coconut_tail_call_of(_send)(rpcCall, OutboundMeta(), x, True)  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendFinalInput)  #588 (line in Coconut source)


@_coconut_tco  #595 (line in Coconut source)
def sendEndOfInput(rpcCall: Call[T.Any, T.Any]) -> IO[Unit]:  #595 (line in Coconut source)
    """
    sendEndOfInput :: Call rpc -> IO ()
    """  #598 (line in Coconut source)
    return _coconut_tail_call_of(sendInput)(rpcCall, NoMoreElems(()))  #599 (line in Coconut source)


# Receiving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendEndOfInput)  #595 (line in Coconut source)


@_coconut_tco  #605 (line in Coconut source)
def _ended(  #605 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #606 (line in Coconut source)
    trailers: ProperTrailers  #607 (line in Coconut source)
    ) -> IO[_coconut.typing.Sequence[CustomMetadata]]:  #608 (line in Coconut source)
    """What there is at the end, after which the server doesn't want any inputs."""  #609 (line in Coconut source)
    return _coconut_tail_call_of(atomically(stopSending(rpcCall.outgoing, False)).__bind__)(  #610 (line in Coconut source)
        lambda _: _or_throw(grpcClassifyTermination(trailers)))  #611 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ended)  #605 (line in Coconut source)


if TYPE_CHECKING:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    def _or_throw(result: Either[BaseException, T.Any]) -> IO[T.Any]:  #615 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #615 (line in Coconut source)
            if _coconut.isinstance(result, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(result, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #615 (line in Coconut source)
                pass  #615 (line in Coconut source)
            else:  #615 (line in Coconut source)
                _coconut.match_must_be_total(result)  #615 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, Right, 'Right', 1)  # type: _coconut_matched_fields  #617 (line in Coconut source)
        _coconut_case_fields_7 = _coconut_match_fields(None, Left, 'Left', 1)  # type: _coconut_matched_fields  #618 (line in Coconut source)
        if _coconut.isinstance(result, Right):  #617 (line in Coconut source)
            x = _coconut.data_fields_tuple(_coconut.fields_of(Right)(result))[0]  #617 (line in Coconut source)
            return IO.__pure__(x)  #617 (line in Coconut source)
        if _coconut.isinstance(result, Left):  #618 (line in Coconut source)
            err = _coconut.data_fields_tuple(_coconut.fields_of(Left)(result))[0]  #618 (line in Coconut source)
            return throwIO(err)  #618 (line in Coconut source)


        raise _coconut.NotImplementedError  #615 (line in Coconut source)
else:  #615 (line in Coconut source)
    @_coconut_tco  #615 (line in Coconut source)
    @_coconut_match_params('1 result', {"result": 'Either[BaseException, T.Any]', "return": 'IO[T.Any]'})  #615 (line in Coconut source)
    def _or_throw(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #615 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #615 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #615 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #615 (line in Coconut source)
        if not _coconut_match_check_3:  #617 (line in Coconut source)
            if _coconut_match_args_len == 1:  #617 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #617 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #617 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_24, Right, 'Right', 1)  # type: _coconut_matched_fields  #617 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #617 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_25[0]  #617 (line in Coconut source)
                        if not _coconut_match_kwargs:  #617 (line in Coconut source)
                            _coconut_match_check_3 = True  #617 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_25 is None:  #617 (line in Coconut source)
                        _coconut_match_check_3 = None  #617 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_24, Right, 'Right', 1, ())  #617 (line in Coconut source)
            if _coconut_match_check_3:  #617 (line in Coconut source)
                x = _coconut_match_set_name_x  #617 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(x)  #617 (line in Coconut source)

        if not _coconut_match_check_3:  #618 (line in Coconut source)
            if _coconut_match_args_len == 1:  #618 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0]  #618 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_26, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #618 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_26, Left, 'Left', 1)  # type: _coconut_matched_fields  #618 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #618 (line in Coconut source)
                        _coconut_match_set_name_err = _coconut_match_temp_27[0]  #618 (line in Coconut source)
                        if not _coconut_match_kwargs:  #618 (line in Coconut source)
                            _coconut_match_check_3 = True  #618 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #618 (line in Coconut source)
                        _coconut_match_check_3 = None  #618 (line in Coconut source)
                        _coconut_match_left_out_3 = (_coconut_match_temp_26, Left, 'Left', 1, ())  #618 (line in Coconut source)
            if _coconut_match_check_3:  #618 (line in Coconut source)
                err = _coconut_match_set_name_err  #618 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(err)  #618 (line in Coconut source)



        if not _coconut_match_check_3:  #615 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _or_throw', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_3)  #615 (line in Coconut source)




_coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #621 (line in Coconut source)

@_coconut_tco  #621 (line in Coconut source)
def _output(  #621 (line in Coconut source)
    rpcCall: Call[T.Any, _coconut_typevar_O_3],  #622 (line in Coconut source)
    message: (_coconut.typing.Tuple[InboundMeta, bytes])  #623 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[InboundMeta, _coconut_typevar_O_3])]:  #624 (line in Coconut source)
    return _coconut_tail_call_of(IO(  #624 (line in Coconut source)
        lambda: rpcCall.callRPC.rpcDeserializeOutput(message[1])  #625 (line in Coconut source)
        ).__bind__)(lambda result: (  #626 (line in Coconut source)
        IO.__pure__((message[0], result.x))  #627 (line in Coconut source)
        if (isinstance)(result, Right)  #628 (line in Coconut source)
        else throwIO(GrpcException(  #629 (line in Coconut source)
            GrpcInternal(), Just(f"Could not read an output: {result.x}")))))  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_output)  #621 (line in Coconut source)


_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #636 (line in Coconut source)

@do  #635 (line in Coconut source)
@_coconut_lazy_annotated  #636 (line in Coconut source)
async def recvOutputWithMeta(  #636 (line in Coconut source)
    rpcCall: Call[T.Any, _coconut_typevar_O_4]  #637 (line in Coconut source)
    ) -> IO[AnyStreamElem[_coconut.typing.Sequence[CustomMetadata], (_coconut.typing.Tuple[InboundMeta, _coconut_typevar_O_4])]]:  #638 (line in Coconut source)
    """
    recvOutputWithMeta :: Call rpc -> IO (StreamElem ProperTrailers' (InboundMeta, Output rpc))
    """  #641 (line in Coconut source)
    answer = await _explaining(rpcCall, _waited(rpcCall))  #642 (line in Coconut source)
    message, trailers = await _explaining(rpcCall, recvBoth(answer.incoming))  #643 (line in Coconut source)
    if (isinstance)(message, Nothing):  #644 (line in Coconut source)
        return (  #645 (line in Coconut source)
            _ended(rpcCall, trailers.x).__fmap__(NoMoreElems)  #646 (line in Coconut source)
            if (isinstance)(trailers, Just)  #647 (line in Coconut source)
            else throwIO(RecvAfterFinal()))  #648 (line in Coconut source)
    output = await _output(rpcCall, message.x)  #650 (line in Coconut source)
    return (  #651 (line in Coconut source)
        _ended(rpcCall, trailers.x).__fmap__(lambda metadata: FinalElem(output, metadata))  #652 (line in Coconut source)
        if (isinstance)(trailers, Just)  #653 (line in Coconut source)
        else IO.__pure__(StreamElem(output)))  #654 (line in Coconut source)



_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #658 (line in Coconut source)

@_coconut_tco  #662 (line in Coconut source)
def recvOutput(rpcCall: Call[T.Any, _coconut_typevar_O_5]) -> IO[AnyStreamElem[_coconut.typing.Sequence[CustomMetadata], _coconut_typevar_O_5]]:  #658 (line in Coconut source)
    """
    recvOutput :: Call rpc -> IO (StreamElem (ResponseTrailingMetadata rpc) (Output rpc))
    -- throws the server's GrpcException, if there's one
    """  #662 (line in Coconut source)
    return _coconut_tail_call_of(recvOutputWithMeta(rpcCall).__fmap__)(_coconut.operator.methodcaller("__fmap__", _coconut.operator.itemgetter((1))))  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvOutput)  #658 (line in Coconut source)


_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #667 (line in Coconut source)

@do  #666 (line in Coconut source)
@_coconut_lazy_annotated  #667 (line in Coconut source)
async def _next_output(  #667 (line in Coconut source)
    rpcCall: Call[T.Any, _coconut_typevar_O_6]  #668 (line in Coconut source)
    ) -> IO[Either[_coconut.typing.Sequence[CustomMetadata], _coconut_typevar_O_6]]:  #669 (line in Coconut source)
    answer = await _explaining(rpcCall, _waited(rpcCall))  #670 (line in Coconut source)
    message = await _explaining(rpcCall, recvEither(answer.incoming))  #671 (line in Coconut source)
    return (  #672 (line in Coconut source)
        _output(rpcCall, message.x).__fmap__(lambda output: Right(output[1]))  #673 (line in Coconut source)
        if (isinstance)(message, Right)  #674 (line in Coconut source)
        else _ended(rpcCall, message.x).__fmap__(Left))  #675 (line in Coconut source)



_coconut_typevar_O_7 = _coconut.typing.TypeVar("_coconut_typevar_O_7", infer_variance=True)  #679 (line in Coconut source)

@_coconut_tco  #682 (line in Coconut source)
def recvNextOutputElem(rpcCall: Call[T.Any, _coconut_typevar_O_7]) -> IO[AnyNextElem[_coconut_typevar_O_7]]:  #679 (line in Coconut source)
    """
    recvNextOutputElem :: Call rpc -> IO (NextElem (Output rpc))
    """  #682 (line in Coconut source)
    return _coconut_tail_call_of(_next_output(rpcCall).__fmap__)(  #683 (line in Coconut source)
        lambda elem: NextElem(elem.x) if (isinstance)(elem, Right) else NoNextElem())  #684 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvNextOutputElem)  #679 (line in Coconut source)


@do  #688 (line in Coconut source)
@_coconut_lazy_annotated  #689 (line in Coconut source)
async def recvResponseMetadata(  #689 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any]  #690 (line in Coconut source)
    ) -> IO[Either[_coconut.typing.Sequence[CustomMetadata], _coconut.typing.Sequence[CustomMetadata]]]:  #691 (line in Coconut source)
    """
    recvResponseMetadata :: Call rpc -> IO (ResponseMetadata rpc)
    -- Right is what the response starts with, and Left what it ended with, if
    --  the server has answered without any messages
    """  #696 (line in Coconut source)
    answer = await _explaining(rpcCall, _waited(rpcCall))  #697 (line in Coconut source)
    _coconut_case_match_to_1 = answer.headers  #698 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #699 (line in Coconut source)
    if TYPE_CHECKING:  #699 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #699 (line in Coconut source)
        _coconut_match_set_name_headers = _coconut.unmatched  #699 (line in Coconut source)
        headers = _coconut.unmatched  #699 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #699 (line in Coconut source)
        _coconut_match_temp_28 = _coconut_match_fields(_coconut_case_match_to_1, Right, 'Right', 1)  # type: _coconut_matched_fields  #699 (line in Coconut source)
        if _coconut_match_temp_28 is not None:  #699 (line in Coconut source)
            _coconut_match_set_name_headers = _coconut_match_temp_28[0]  #699 (line in Coconut source)
            _coconut_case_match_check_1 = True  #699 (line in Coconut source)
    if _coconut_case_match_check_1:  #699 (line in Coconut source)
        headers = _coconut_match_set_name_headers  #699 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #699 (line in Coconut source)
        return IO.__pure__(Right(headers.responseMetadata))  #700 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #701 (line in Coconut source)
        if TYPE_CHECKING:  #701 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #701 (line in Coconut source)
            _coconut_match_set_name_trailers = _coconut.unmatched  #701 (line in Coconut source)
            trailers = _coconut.unmatched  #701 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #701 (line in Coconut source)
            _coconut_match_temp_29 = _coconut_match_fields(_coconut_case_match_to_1, Left, 'Left', 1)  # type: _coconut_matched_fields  #701 (line in Coconut source)
            if _coconut_match_temp_29 is not None:  #701 (line in Coconut source)
                _coconut_match_set_name_trailers = _coconut_match_temp_29[0]  #701 (line in Coconut source)
                _coconut_case_match_check_1 = True  #701 (line in Coconut source)
        if _coconut_case_match_check_1:  #701 (line in Coconut source)
            trailers = _coconut_match_set_name_trailers  #701 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #701 (line in Coconut source)
            return _ended(rpcCall, trailers).__fmap__(Left)  #702 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #698 (line in Coconut source)
        if TYPE_CHECKING:  #698 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #698 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #698 (line in Coconut source)
                _coconut.match_already_handled()  #698 (line in Coconut source)
            else:  #698 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #698 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #698 (line in Coconut source)
            assert not _coconut.isinstance(answer.headers, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #698 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def recvResponseInitialMetadata(rpcCall: Call[T.Any, T.Any]) -> IO[_coconut.typing.Sequence[CustomMetadata]]:  #705 (line in Coconut source)
    """
    recvResponseInitialMetadata :: Call rpc -> IO (ResponseInitialMetadata rpc)
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(recvResponseMetadata(rpcCall).__bind__)(lambda metadata: (  #709 (line in Coconut source)
        IO.__pure__(metadata.x)  #710 (line in Coconut source)
        if (isinstance)(metadata, Right)  #711 (line in Coconut source)
        else throwIO(UnexpectedTrailersOnly(metadata.x))))  #712 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvResponseInitialMetadata)  #705 (line in Coconut source)


_coconut_typevar_O_8 = _coconut.typing.TypeVar("_coconut_typevar_O_8", infer_variance=True)  #716 (line in Coconut source)

@_coconut_tco  #719 (line in Coconut source)
def recvNextOutput(rpcCall: Call[T.Any, _coconut_typevar_O_8]) -> IO[_coconut_typevar_O_8]:  #716 (line in Coconut source)
    """
    recvNextOutput :: Call rpc -> IO (Output rpc)
    """  #719 (line in Coconut source)
    return _coconut_tail_call_of(_next_output(rpcCall).__bind__)(lambda elem: (  #720 (line in Coconut source)
        IO.__pure__(elem.x)  #721 (line in Coconut source)
        if (isinstance)(elem, Right)  #722 (line in Coconut source)
        else throwIO(TooFewOutputs(elem.x))))  #723 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvNextOutput)  #716 (line in Coconut source)


_coconut_typevar_O_9 = _coconut.typing.TypeVar("_coconut_typevar_O_9", infer_variance=True)  #728 (line in Coconut source)

@do  #727 (line in Coconut source)
@_coconut_lazy_annotated  #728 (line in Coconut source)
async def recvFinalOutput(rpcCall: Call[T.Any, _coconut_typevar_O_9]) -> IO[(_coconut.typing.Tuple[_coconut_typevar_O_9, _coconut.typing.Sequence[CustomMetadata]])]:  #728 (line in Coconut source)
    """
    recvFinalOutput :: Call rpc -> IO (Output rpc, ResponseTrailingMetadata rpc)
    """  #731 (line in Coconut source)
    first = await recvOutput(rpcCall)  #732 (line in Coconut source)
    _coconut_case_match_to_2 = first  #733 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #734 (line in Coconut source)
    if TYPE_CHECKING:  #734 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #734 (line in Coconut source)
        _coconut_match_set_name_metadata = _coconut.unmatched  #734 (line in Coconut source)
        metadata = _coconut.unmatched  #734 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, NoMoreElems if TYPE_CHECKING or _coconut_type(NoMoreElems) is _coconut_type else _coconut_checkable(NoMoreElems)):  #734 (line in Coconut source)
        _coconut_match_temp_30 = _coconut_match_fields(_coconut_case_match_to_2, NoMoreElems, 'NoMoreElems', 1)  # type: _coconut_matched_fields  #734 (line in Coconut source)
        if _coconut_match_temp_30 is not None:  #734 (line in Coconut source)
            _coconut_match_set_name_metadata = _coconut_match_temp_30[0]  #734 (line in Coconut source)
            _coconut_case_match_check_2 = True  #734 (line in Coconut source)
    if _coconut_case_match_check_2:  #734 (line in Coconut source)
        metadata = _coconut_match_set_name_metadata  #734 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #734 (line in Coconut source)
        return throwIO(TooFewOutputs(metadata))  #735 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #736 (line in Coconut source)
        if TYPE_CHECKING:  #736 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #736 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #736 (line in Coconut source)
            _coconut_match_set_name_metadata = _coconut.unmatched  #736 (line in Coconut source)
            x = _coconut.unmatched  #736 (line in Coconut source)
            metadata = _coconut.unmatched  #736 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, FinalElem if TYPE_CHECKING or _coconut_type(FinalElem) is _coconut_type else _coconut_checkable(FinalElem)):  #736 (line in Coconut source)
            _coconut_match_temp_31 = _coconut_match_fields(_coconut_case_match_to_2, FinalElem, 'FinalElem', 2)  # type: _coconut_matched_fields  #736 (line in Coconut source)
            if _coconut_match_temp_31 is not None:  #736 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_31[0]  #736 (line in Coconut source)
                _coconut_match_set_name_metadata = _coconut_match_temp_31[1]  #736 (line in Coconut source)
                _coconut_case_match_check_2 = True  #736 (line in Coconut source)
        if _coconut_case_match_check_2:  #736 (line in Coconut source)
            x = _coconut_match_set_name_x  #736 (line in Coconut source)
            metadata = _coconut_match_set_name_metadata  #736 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #736 (line in Coconut source)
            return IO.__pure__((x, metadata))  #737 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #738 (line in Coconut source)
        if TYPE_CHECKING:  #738 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #738 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #738 (line in Coconut source)
            x = _coconut.unmatched  #738 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, StreamElem if TYPE_CHECKING or _coconut_type(StreamElem) is _coconut_type else _coconut_checkable(StreamElem)):  #738 (line in Coconut source)
            _coconut_match_temp_32 = _coconut_match_fields(_coconut_case_match_to_2, StreamElem, 'StreamElem', 1)  # type: _coconut_matched_fields  #738 (line in Coconut source)
            if _coconut_match_temp_32 is not None:  #738 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_32[0]  #738 (line in Coconut source)
                _coconut_case_match_check_2 = True  #738 (line in Coconut source)
        if _coconut_case_match_check_2:  #738 (line in Coconut source)
            x = _coconut_match_set_name_x  #738 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #738 (line in Coconut source)
            return recvTrailers(rpcCall).__fmap__(lambda metadata: (x, metadata))  #739 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #733 (line in Coconut source)
        if TYPE_CHECKING:  #733 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #733 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(NoMoreElems, 1)[0] or NoMoreElems) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(FinalElem, 2)[0] or FinalElem) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(StreamElem, 1)[0] or StreamElem):  #733 (line in Coconut source)
                _coconut.match_already_handled()  #733 (line in Coconut source)
            else:  #733 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #733 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #733 (line in Coconut source)
            assert not _coconut.isinstance(first, (_coconut.unhandled_data_type(NoMoreElems, 1)[0] or NoMoreElems, _coconut.unhandled_data_type(FinalElem, 2)[0] or FinalElem, _coconut.unhandled_data_type(StreamElem, 1)[0] or StreamElem))  #733 (line in Coconut source)


@_coconut_tco  #742 (line in Coconut source)
def recvTrailers(rpcCall: Call[T.Any, T.Any]) -> IO[_coconut.typing.Sequence[CustomMetadata]]:  #742 (line in Coconut source)
    """
    recvTrailers :: Call rpc -> IO (ResponseTrailingMetadata rpc)
    """  #745 (line in Coconut source)
    return _coconut_tail_call_of(_next_output(rpcCall).__bind__)(lambda elem: (  #746 (line in Coconut source)
        throwIO(TooManyOutputs(elem.x))  #747 (line in Coconut source)
        if (isinstance)(elem, Right)  #748 (line in Coconut source)
        else IO.__pure__(elem.x)))  #749 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvTrailers)  #742 (line in Coconut source)


@do  #753 (line in Coconut source)
@_coconut_lazy_annotated  #754 (line in Coconut source)
async def waitForTrailers(rpcCall: Call[T.Any, T.Any]) -> IO[_coconut.typing.Sequence[CustomMetadata]]:  #754 (line in Coconut source)
    """
    waitForTrailers :: Call rpc -> IO (ResponseTrailingMetadata rpc)
    -- whatever outputs there are before them
    """  #758 (line in Coconut source)
    elem = await _next_output(rpcCall)  #759 (line in Coconut source)
    return (  #760 (line in Coconut source)
        waitForTrailers(rpcCall)  #761 (line in Coconut source)
        if (isinstance)(elem, Right)  #762 (line in Coconut source)
        else IO.__pure__(elem.x))  #763 (line in Coconut source)



__all__ = [  #767 (line in Coconut source)
    "Call",  #768 (line in Coconut source)
    "CallHasEnded",  #769 (line in Coconut source)
    "CallParams",  #770 (line in Coconut source)
    "CallSetupInvalidResponseHeaders",  #771 (line in Coconut source)
    "defaultCallParams",  #772 (line in Coconut source)
    "expectCancellation",  #773 (line in Coconut source)
    "recvFinalOutput",  #774 (line in Coconut source)
    "recvNextOutput",  #775 (line in Coconut source)
    "recvNextOutputElem",  #776 (line in Coconut source)
    "recvOutput",  #777 (line in Coconut source)
    "recvOutputWithMeta",  #778 (line in Coconut source)
    "recvResponseInitialMetadata",  #779 (line in Coconut source)
    "recvResponseMetadata",  #780 (line in Coconut source)
    "recvTrailers",  #781 (line in Coconut source)
    "sendEndOfInput",  #782 (line in Coconut source)
    "sendFinalInput",  #783 (line in Coconut source)
    "sendInput",  #784 (line in Coconut source)
    "sendInputWithMeta",  #785 (line in Coconut source)
    "sendNextInput",  #786 (line in Coconut source)
    "ServerDisconnected",  #787 (line in Coconut source)
    "setOnCancellation",  #788 (line in Coconut source)
    "waitForTrailers",  #789 (line in Coconut source)
    "withRPC"]  #790 (line in Coconut source)
