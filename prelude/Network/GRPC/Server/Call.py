#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6e6a8349

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/GRPC/Server/Call.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.GRPC.Server.Call (the grapesy package): calls, as their handlers see
them.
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
from prelude.base.types import Unit  #10 (line in Coconut source)
from prelude.Control.Concurrent.Async import Async  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import async_  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import cancel  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitCatch  #11 (line in Coconut source)
from prelude.Control.Concurrent.Async import waitSTM  #11 (line in Coconut source)
from prelude.Control.Concurrent.MVar import MVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import modifyMVarMasked  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import newMVar  #12 (line in Coconut source)
from prelude.Control.Concurrent.MVar import readMVar  #12 (line in Coconut source)
from prelude.Control.Exception import catch  #13 (line in Coconut source)
from prelude.Control.Exception import throwIO  #13 (line in Coconut source)
from prelude.Control.Monad.STM import STM  #14 (line in Coconut source)
from prelude.Control.Monad.STM import atomically  #14 (line in Coconut source)
from prelude.Data.IORef import IORef  #15 (line in Coconut source)
from prelude.Data.IORef import newIORef  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #15 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #15 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import AnyNextElem  #16 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import NextElem  #16 (line in Coconut source)
from prelude.Network.GRPC.Common.NextElem import NoNextElem  #16 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import AnyStreamElem  #17 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import FinalElem  #17 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import NoMoreElems  #17 (line in Coconut source)
from prelude.Network.GRPC.Common.StreamElem import StreamElem  #17 (line in Coconut source)
from prelude.Network.GRPC.Internal import CallSetupUnsupportedCompression  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import Incoming  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import Outgoing  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import TooFewInputs  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import TooManyInputs  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import newIncoming  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import newOutgoing  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import recvBoth  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import recvEither  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import sendBytes  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import sendMessage  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import sendingBody  #20 (line in Coconut source)
from prelude.Network.GRPC.Internal import stopSending  #20 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import Compression  #35 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import Negotation  #35 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import defaultNegotation  #35 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import getSupported  #35 (line in Coconut source)
from prelude.Network.GRPC.Spec.Compression import noCompression  #35 (line in Coconut source)
from prelude.Network.GRPC.Spec.CustomMetadata import CustomMetadata  #38 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import AnyInvalidHeader  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ContentType  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ContentTypeDefault  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ProperTrailers  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import RequestHeaders  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import ResponseHeaders  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import allPotentialTrailers  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import buildProperTrailers  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import buildResponseHeaders  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import buildTrailers  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import grpcExceptionToTrailers  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import parseRequestHeaders  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Headers import prettyInvalidHeaders  #39 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import InboundMeta  #54 (line in Coconut source)
from prelude.Network.GRPC.Spec.Messages import OutboundMeta  #54 (line in Coconut source)
from prelude.Network.GRPC.Spec.RPC import RPC  #55 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcException  #56 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcInternal  #56 (line in Coconut source)
from prelude.Network.GRPC.Spec.Status import GrpcUnknown  #56 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Request  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Respond  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Response  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import StreamTerminated  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import Trailers  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import getRequestBodyChunk_  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import requestHeaders  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import responseNoBody  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import responseStreamingIface  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Server import setResponseTrailersMaker  #59 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import NextTrailersMaker  #71 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import ok200  #73 (line in Coconut source)
from prelude.Network.HTTP2.H2.Types import HTTP2Error  #74 (line in Coconut source)
from prelude.System.IO import hPutStrLn  #75 (line in Coconut source)
from prelude.System.IO import stderr  #75 (line in Coconut source)


class ServerParams(_coconut.NamedTuple("ServerParams", [("serverCompression", 'Negotation'), ("serverTopLevel", '_coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]'), ("serverExceptionToClient", '_coconut.typing.Callable[[BaseException], IO[Maybe[str]]]'), ("serverContentType", 'Maybe[ContentType]'), ("serverVerifyHeaders", 'bool')])):  #78 (line in Coconut source)
    """
    data ServerParams = ServerParams {
        serverCompression :: Negotation,
        serverTopLevel :: IO () -> IO (),
            -- what runs each handler (by default, it prints exceptions)
        serverExceptionToClient :: SomeException -> IO (Maybe Text),
            -- what a client is told about an exception that isn't a GrpcException
        serverContentType :: Maybe ContentType,
        serverVerifyHeaders :: Bool
            -- whether a request's head has to be right in every way
    }
    """  #98 (line in Coconut source)
    __slots__ = ()  #78 (line in Coconut source)
    _coconut_is_data = True  #78 (line in Coconut source)
    __match_args__ = ('serverCompression', 'serverTopLevel', 'serverExceptionToClient', 'serverContentType', 'serverVerifyHeaders')  #78 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #78 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #78 (line in Coconut source)
    def __eq__(self, other):  #78 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #78 (line in Coconut source)
    def __hash__(self):  #78 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        serverCompression: Negotation  #78 (line in Coconut source)
        serverTopLevel: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]  #78 (line in Coconut source)
        serverExceptionToClient: _coconut.typing.Callable[[BaseException], IO[Maybe[str]]]  #78 (line in Coconut source)
        serverContentType: Maybe[ContentType]  #78 (line in Coconut source)
        serverVerifyHeaders: bool  #78 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #78 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #78 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #78 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #78 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #78 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (serverCompression, serverTopLevel, serverExceptionToClient, serverContentType, serverVerifyHeaders,) = _coconut.data_field_getters(5)  #78 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #78 (line in Coconut source)
    def __new__(cls,  #78 (line in Coconut source)
        serverCompression: Negotation=defaultNegotation,  #79 (line in Coconut source)
        serverTopLevel: _coconut.typing.Callable[[IO[T.Any]], IO[T.Any]]=lambda handler: defaultServerTopLevel(handler),  #80 (line in Coconut source)
        serverExceptionToClient: _coconut.typing.Callable[[BaseException], IO[  #81 (line in Coconut source)
            Maybe[str]]]=  #82 (line in Coconut source)
        lambda err: defaultServerExceptionToClient(err),  #83 (line in Coconut source)
        serverContentType: Maybe[ContentType]=Just(ContentTypeDefault()),  #84 (line in Coconut source)
        serverVerifyHeaders: bool=False):  #85 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (serverCompression, serverTopLevel, serverExceptionToClient, serverContentType, serverVerifyHeaders))  #78 (line in Coconut source)
    if not TYPE_CHECKING:  #78 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4]}  #78 (line in Coconut source)
        _field_defaults = {"serverCompression": __new__.__defaults__[0], "serverTopLevel": __new__.__defaults__[1], "serverExceptionToClient": __new__.__defaults__[2], "serverContentType": __new__.__defaults__[3], "serverVerifyHeaders": __new__.__defaults__[4]}  #78 (line in Coconut source)
    __record_syntax__ = True  #99 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('serverCompression', 'serverTopLevel', 'serverExceptionToClient', 'serverContentType', 'serverVerifyHeaders'))  #99 (line in Coconut source)

@_coconut_tco  #102 (line in Coconut source)
def defaultServerTopLevel(handler: IO[T.Any]) -> IO[T.Any]:  #102 (line in Coconut source)
    """
    defaultServerTopLevel :: IO () -> IO ()
    """  #105 (line in Coconut source)

    @_coconut_tco  #107 (line in Coconut source)
    def shown(err: Exception) -> IO[T.Any]:  #107 (line in Coconut source)
        return _coconut_tail_call_of(hPutStrLn)(stderr, f"{type(err).__name__}: {err}")  #108 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(shown, None, lambda: {"Exception": lambda: Exception, "IO": lambda: IO, "T": lambda: T})  #107 (line in Coconut source)


    return _coconut_tail_call_of(catch)(handler, shown)  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultServerTopLevel)  #102 (line in Coconut source)


@_coconut_tco  #113 (line in Coconut source)
def defaultServerExceptionToClient(err: BaseException) -> IO[Maybe[str]]:  #113 (line in Coconut source)
    """
    defaultServerExceptionToClient :: SomeException -> IO (Maybe Text)
    """  #116 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(Just(f"Server-side exception: {err}"))  #117 (line in Coconut source)


#: defaultServerParams :: ServerParams
if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultServerExceptionToClient)  #113 (line in Coconut source)


defaultServerParams: ServerParams = ServerParams()  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)


# What goes wrong:


class CallSetupInvalidRequestHeaders(Exception):  #127 (line in Coconut source)
    """
    CallSetupInvalidRequestHeaders :: InvalidHeaders HandledSynthesized -> CallSetupFailure
    """  #130 (line in Coconut source)
    __match_args__ = ("invalidHeaders",)  #131 (line in Coconut source)

    def __init__(self, invalidHeaders: _coconut.typing.Sequence[AnyInvalidHeader]):  #133 (line in Coconut source)
        super().__init__(prettyInvalidHeaders(invalidHeaders).decode("utf-8", "replace"))  #134 (line in Coconut source)
        self.invalidHeaders = invalidHeaders  # NOQA (an exception's field)  #135 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's field)  #135 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's field)  #135 (line in Coconut source)

class ClientDisconnected(Exception):  #138 (line in Coconut source)
    """
    data ClientDisconnected = ClientDisconnected {clientDisconnectedException :: SomeException}
    -- an exception: the client has cancelled the call, or is gone
    """  #142 (line in Coconut source)
    __match_args__ = ("clientDisconnectedException",)  #143 (line in Coconut source)

    def __init__(self, clientDisconnectedException: BaseException):  #145 (line in Coconut source)
        super().__init__(clientDisconnectedException)  #146 (line in Coconut source)
        self.clientDisconnectedException = clientDisconnectedException  # NOQA (an exception's field)  #147 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  # NOQA (an exception's field)  #147 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  # NOQA (an exception's field)  #147 (line in Coconut source)

class HandlerTerminated(Exception):  #150 (line in Coconut source)
    """
    data HandlerTerminated = HandlerTerminated
    -- an exception: a handler ended without saying that there are no more outputs
    """  #154 (line in Coconut source)


class ResponseAlreadyInitiated(Exception):  #157 (line in Coconut source)
    """
    data ResponseAlreadyInitiated = ResponseAlreadyInitiated
    -- an exception: it's too late for what was to be in a response's head
    """  #161 (line in Coconut source)


# Calls:


class _Started(_coconut.NamedTuple("_Started", [("responding", 'Async[T.Any]'), ("hasMessages", 'bool')])):  #167 (line in Coconut source)
    __slots__ = ()  #167 (line in Coconut source)
    _coconut_is_data = True  #167 (line in Coconut source)
    __match_args__ = ('responding', 'hasMessages')  #167 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #167 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #167 (line in Coconut source)
    def __eq__(self, other):  #167 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #167 (line in Coconut source)
    def __hash__(self):  #167 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #167 (line in Coconut source)
        responding: Async[T.Any]  #167 (line in Coconut source)
        hasMessages: bool  #167 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #167 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #167 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #167 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #167 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #167 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (responding, hasMessages,) = _coconut.data_field_getters(2)  #167 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #167 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('responding', 'hasMessages'))  #167 (line in Coconut source)

class _Head(_coconut.NamedTuple("_Head", [("metadata", '_coconut.typing.Sequence[CustomMetadata]'), ("trailers", 'Maybe[_coconut.typing.Sequence[str]]')])):  #169 (line in Coconut source)
    __slots__ = ()  #169 (line in Coconut source)
    _coconut_is_data = True  #169 (line in Coconut source)
    __match_args__ = ('metadata', 'trailers')  #169 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #169 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #169 (line in Coconut source)
    def __eq__(self, other):  #169 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #169 (line in Coconut source)
    def __hash__(self):  #169 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #169 (line in Coconut source)
    if not TYPE_CHECKING:  #169 (line in Coconut source)
        metadata: _coconut.typing.Sequence[CustomMetadata]  #169 (line in Coconut source)
        trailers: Maybe[_coconut.typing.Sequence[str]]  #169 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #169 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #169 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #169 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #169 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #169 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (metadata, trailers,) = _coconut.data_field_getters(2)  #169 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #169 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('metadata', 'trailers'))  #169 (line in Coconut source)


_coconut_typevar_I_0 = _coconut.typing.TypeVar("_coconut_typevar_I_0", infer_variance=True)  #172 (line in Coconut source)
_coconut_typevar_O_0 = _coconut.typing.TypeVar("_coconut_typevar_O_0", infer_variance=True)  #172 (line in Coconut source)
if TYPE_CHECKING:  #172 (line in Coconut source)
    class _coconut_data_fields_Call(_coconut.typing.Tuple['RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]', 'ServerParams', 'RequestHeaders', 'Respond', 'Incoming[Unit]', 'Outgoing', 'Compression', 'IORef[_Head]', 'IORef[_coconut.typing.Sequence[Header]]', 'MVar[Maybe[_Started]]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #172 (line in Coconut source)
        __match_args__ = ('callRPC', 'callParams', 'callRequestHeaders', 'respond', 'incoming', 'outgoing', 'compression', 'head', 'trailers', 'started')  #172 (line in Coconut source)
        def __new__(cls,  #172 (line in Coconut source)
            callRPC: 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]',  #173 (line in Coconut source)
            callParams: 'ServerParams',  #174 (line in Coconut source)
            callRequestHeaders: 'RequestHeaders',  #175 (line in Coconut source)
            respond: 'Respond',  #176 (line in Coconut source)
            incoming: 'Incoming[Unit]',  #177 (line in Coconut source)
            outgoing: 'Outgoing',  #178 (line in Coconut source)
            compression: 'Compression',  #179 (line in Coconut source)
            head: 'IORef[_Head]',  #180 (line in Coconut source)
            trailers: 'IORef[_coconut.typing.Sequence[Header]]',  #181 (line in Coconut source)
            started: 'MVar[Maybe[_Started]]'):  #182 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def callRPC(self) -> 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def callParams(self) -> 'ServerParams':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def callRequestHeaders(self) -> 'RequestHeaders':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def respond(self) -> 'Respond':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def incoming(self) -> 'Incoming[Unit]':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def outgoing(self) -> 'Outgoing':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def compression(self) -> 'Compression':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def head(self) -> 'IORef[_Head]':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def trailers(self) -> 'IORef[_coconut.typing.Sequence[Header]]':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
        @_coconut.property  #172 (line in Coconut source)
        def started(self) -> 'MVar[Maybe[_Started]]':  #172 (line in Coconut source)
            raise _coconut.NotImplementedError()  #172 (line in Coconut source)
else:  #172 (line in Coconut source)
    class _coconut_data_fields_Call(_coconut.NamedTuple("Call", [("callRPC", 'RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]'), ("callParams", 'ServerParams'), ("callRequestHeaders", 'RequestHeaders'), ("respond", 'Respond'), ("incoming", 'Incoming[Unit]'), ("outgoing", 'Outgoing'), ("compression", 'Compression'), ("head", 'IORef[_Head]'), ("trailers", 'IORef[_coconut.typing.Sequence[Header]]'), ("started", 'MVar[Maybe[_Started]]')]), _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #172 (line in Coconut source)
        __slots__ = ()  #172 (line in Coconut source)
class Call(_coconut_data_fields_Call[_coconut_typevar_I_0, _coconut_typevar_O_0], _coconut.typing.Generic[_coconut_typevar_I_0, _coconut_typevar_O_0]):  #172 (line in Coconut source)
    """
    data Call rpc
    """  #186 (line in Coconut source)


    __slots__ = ()  #172 (line in Coconut source)
    _coconut_is_data = True  #172 (line in Coconut source)
    __match_args__ = ('callRPC', 'callParams', 'callRequestHeaders', 'respond', 'incoming', 'outgoing', 'compression', 'head', 'trailers', 'started')  #172 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #172 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #172 (line in Coconut source)
    def __eq__(self, other):  #172 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #172 (line in Coconut source)
    def __hash__(self):  #172 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #172 (line in Coconut source)
    if not TYPE_CHECKING:  #172 (line in Coconut source)
        callRPC: RPC[_coconut_typevar_I_0, _coconut_typevar_O_0]  #172 (line in Coconut source)
        callParams: ServerParams  #172 (line in Coconut source)
        callRequestHeaders: RequestHeaders  #172 (line in Coconut source)
        respond: Respond  #172 (line in Coconut source)
        incoming: Incoming[Unit]  #172 (line in Coconut source)
        outgoing: Outgoing  #172 (line in Coconut source)
        compression: Compression  #172 (line in Coconut source)
        head: IORef[_Head]  #172 (line in Coconut source)
        trailers: IORef[_coconut.typing.Sequence[Header]]  #172 (line in Coconut source)
        started: MVar[Maybe[_Started]]  #172 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #172 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #172 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #172 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #172 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #172 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #172 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (callRPC, callParams, callRequestHeaders, respond, incoming, outgoing, compression, head, trailers, started,) = _coconut.data_field_getters(10)  #172 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #172 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('callRPC', 'callParams', 'callRequestHeaders', 'respond', 'incoming', 'outgoing', 'compression', 'head', 'trailers', 'started'))  #172 (line in Coconut source)

_NOT_STARTED: Maybe[_Started] = Nothing()  #189 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)
_NO_TRAILERS: _coconut.typing.Sequence[Header] = ()  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #190 (line in Coconut source)
_ESSENTIAL = (b"grpc-timeout", b"grpc-encoding")  #191 (line in Coconut source)


def _essential(invalid: AnyInvalidHeader) -> bool:  #194 (line in Coconut source)
    return invalid.name in _ESSENTIAL  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_essential)  #194 (line in Coconut source)


_coconut_typevar_I_1 = _coconut.typing.TypeVar("_coconut_typevar_I_1", infer_variance=True)  #198 (line in Coconut source)
_coconut_typevar_O_1 = _coconut.typing.TypeVar("_coconut_typevar_O_1", infer_variance=True)  #198 (line in Coconut source)

@do  #197 (line in Coconut source)
@_coconut_lazy_annotated  #198 (line in Coconut source)
async def setupCall(  #198 (line in Coconut source)
    params: ServerParams,  #199 (line in Coconut source)
    rpc: RPC[_coconut_typevar_I_1, _coconut_typevar_O_1],  #200 (line in Coconut source)
    req: Request,  #201 (line in Coconut source)
    respond: Respond  #202 (line in Coconut source)
    ) -> IO[Call[_coconut_typevar_I_1, _coconut_typevar_O_1]]:  #203 (line in Coconut source)
    """
    setupCall :: SupportsServerRpc rpc => ConnectionToClient -> ServerContext -> IO (Call rpc)
    """  #206 (line in Coconut source)
    headers = parseRequestHeaders(  #207 (line in Coconut source)
        rpc, [(token.tokenKey, value) for token, value in requestHeaders(req)[0]  #208 (line in Coconut source)
            if not token.tokenKey.foldedCase.startswith(b":")])  #209 (line in Coconut source)
    invalid = [  #211 (line in Coconut source)
        x for x in headers.requestInvalid  #212 (line in Coconut source)
        if params.serverVerifyHeaders or _essential(x)]  #213 (line in Coconut source)
    if invalid:  #215 (line in Coconut source)
        return throwIO(CallSetupInvalidRequestHeaders(invalid))  #216 (line in Coconut source)
    decompression = await _decompressing(params, headers.requestCompression)  #217 (line in Coconut source)
    incoming = await newIncoming(  #218 (line in Coconut source)
        decompression, getRequestBodyChunk_(req), IO.__pure__(()))  #219 (line in Coconut source)
    outgoing = await newOutgoing()  #221 (line in Coconut source)
    head = await newIORef(_Head((), Just(())))  #222 (line in Coconut source)
    trailers = await newIORef(_NO_TRAILERS)  #223 (line in Coconut source)
    started = await newMVar(_NOT_STARTED)  #224 (line in Coconut source)
    return IO.__pure__(Call(  #225 (line in Coconut source)
        rpc,  #226 (line in Coconut source)
        params,  #227 (line in Coconut source)
        headers,  #228 (line in Coconut source)
        respond,  #229 (line in Coconut source)
        incoming,  #230 (line in Coconut source)
        outgoing,  #231 (line in Coconut source)
        _compressing(params, headers.requestAcceptCompression),  #232 (line in Coconut source)
        head,  #233 (line in Coconut source)
        trailers,  #234 (line in Coconut source)
        started))  #235 (line in Coconut source)



if TYPE_CHECKING:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    def _decompressing(params: ServerParams, name: Maybe[str]) -> IO[Compression]:  #239 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #239 (line in Coconut source)
            if _coconut.isinstance(name, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(name, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #239 (line in Coconut source)
                pass  #239 (line in Coconut source)
            else:  #239 (line in Coconut source)
                _coconut.match_must_be_total(name)  #239 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #241 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #241 (line in Coconut source)
        if _coconut.is_instance(name, _coconut_case_instance_0):  #241 (line in Coconut source)
            return IO.__pure__(noCompression)  #241 (line in Coconut source)
        if _coconut.isinstance(name, Just):  #242 (line in Coconut source)
            _coconut_case_name_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(name))[0]  #242 (line in Coconut source)
            found = getSupported(params.serverCompression, _coconut_case_name_0)  #243 (line in Coconut source)
            return (  #244 (line in Coconut source)
                throwIO(CallSetupUnsupportedCompression(_coconut_case_name_0))  #245 (line in Coconut source)
                if found is None  #246 (line in Coconut source)
                else IO.__pure__(found))  #247 (line in Coconut source)


        raise _coconut.NotImplementedError  #239 (line in Coconut source)
else:  #239 (line in Coconut source)
    @_coconut_tco  #239 (line in Coconut source)
    @_coconut_match_params('2 params, name', {"params": 'ServerParams', "name": 'Maybe[str]', "return": 'IO[Compression]'})  #239 (line in Coconut source)
    def _decompressing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #239 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #239 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #239 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #239 (line in Coconut source)
        if not _coconut_match_check_0:  #241 (line in Coconut source)
            if _coconut_match_args_len == 2:  #241 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #241 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #241 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #241 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #241 (line in Coconut source)
                        if not _coconut_match_kwargs:  #241 (line in Coconut source)
                            _coconut_match_check_0 = True  #241 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #241 (line in Coconut source)
                        _coconut_match_check_0 = None  #241 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, Nothing, 'Nothing', 0, ())  #241 (line in Coconut source)
            if _coconut_match_check_0:  #241 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(noCompression)  #241 (line in Coconut source)

        if not _coconut_match_check_0:  #242 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("params" not in _coconut_match_kwargs):  #242 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[0]  #242 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #242 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #242 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #242 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #242 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_3[0]  #242 (line in Coconut source)
                        if not _coconut_match_kwargs:  #242 (line in Coconut source)
                            _coconut_match_check_0 = True  #242 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #242 (line in Coconut source)
                        _coconut_match_check_0 = None  #242 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, Just, 'Just', 1, ())  #242 (line in Coconut source)
            if _coconut_match_check_0:  #242 (line in Coconut source)
                params = _coconut_match_set_name_params  #242 (line in Coconut source)
                name = _coconut_match_set_name_name  #242 (line in Coconut source)

                found = getSupported(params.serverCompression, name)  #243 (line in Coconut source)
                if found is None:  #246 (line in Coconut source)
                    return _coconut_tail_call_of(throwIO)(CallSetupUnsupportedCompression(name))  #245 (line in Coconut source)
                return _coconut_tail_call_of(IO.__pure__)(found)  #247 (line in Coconut source)



        if not _coconut_match_check_0:  #239 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _decompressing', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #239 (line in Coconut source)




if TYPE_CHECKING:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    def _compressing(params: ServerParams, accepted: Maybe[_coconut.typing.Sequence[str]]) -> Compression:  #251 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_1() -> None:  #251 (line in Coconut source)
            if _coconut.isinstance(accepted, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing) or _coconut.isinstance(accepted, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #251 (line in Coconut source)
                pass  #251 (line in Coconut source)
            else:  #251 (line in Coconut source)
                _coconut.match_must_be_total(accepted)  #251 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #253 (line in Coconut source)
        if _coconut.is_instance(accepted, _coconut_case_instance_1):  #253 (line in Coconut source)
            return noCompression  #253 (line in Coconut source)
        if _coconut.isinstance(accepted, Just):  #254 (line in Coconut source)
            names = _coconut.data_fields_tuple(_coconut.fields_of(Just)(accepted))[0]  #254 (line in Coconut source)
            return params.serverCompression.choose(names)  #254 (line in Coconut source)


        # Starting a response:


        raise _coconut.NotImplementedError  #251 (line in Coconut source)
else:  #251 (line in Coconut source)
    @_coconut_tco  #251 (line in Coconut source)
    @_coconut_match_params('2 params, accepted', {"params": 'ServerParams', "accepted": 'Maybe[_coconut.typing.Sequence[str]]', "return": 'Compression'})  #251 (line in Coconut source)
    def _compressing(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #251 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #251 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #251 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #251 (line in Coconut source)
        if not _coconut_match_check_1:  #253 (line in Coconut source)
            if _coconut_match_args_len == 2:  #253 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #253 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #253 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #253 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #253 (line in Coconut source)
                        if not _coconut_match_kwargs:  #253 (line in Coconut source)
                            _coconut_match_check_1 = True  #253 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #253 (line in Coconut source)
                        _coconut_match_check_1 = None  #253 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_4, Nothing, 'Nothing', 0, ())  #253 (line in Coconut source)
            if _coconut_match_check_1:  #253 (line in Coconut source)

                return noCompression  #253 (line in Coconut source)

        if not _coconut_match_check_1:  #254 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("params" not in _coconut_match_kwargs):  #254 (line in Coconut source)
                _coconut_match_set_name_params = _coconut_match_args[0]  #254 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #254 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #254 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, Just, 'Just', 1)  # type: _coconut_matched_fields  #254 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #254 (line in Coconut source)
                        _coconut_match_set_name_names = _coconut_match_temp_7[0]  #254 (line in Coconut source)
                        if not _coconut_match_kwargs:  #254 (line in Coconut source)
                            _coconut_match_check_1 = True  #254 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #254 (line in Coconut source)
                        _coconut_match_check_1 = None  #254 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_6, Just, 'Just', 1, ())  #254 (line in Coconut source)
            if _coconut_match_check_1:  #254 (line in Coconut source)
                params = _coconut_match_set_name_params  #254 (line in Coconut source)
                names = _coconut_match_set_name_names  #254 (line in Coconut source)

                return _coconut_tail_call_of(params.serverCompression.choose)(names)  #254 (line in Coconut source)






        if not _coconut_match_check_1:  #251 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _compressing', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_1 is None and _coconut_match_left_out_1)  #251 (line in Coconut source)




@_coconut_tco  #260 (line in Coconut source)
def _messages(rpcCall: Call[T.Any, T.Any], head: _Head) -> Response:  #260 (line in Coconut source)
    """A response with messages, and trailers after them."""  #261 (line in Coconut source)
    _coconut_where_headers_0 = buildResponseHeaders(rpcCall.callRPC, ResponseHeaders(  #266 (line in Coconut source)
        Just(rpcCall.compression.compressionId),  #267 (line in Coconut source)
        Just(rpcCall.callParams.serverCompression.offer),  #268 (line in Coconut source)
        rpcCall.callParams.serverContentType,  #269 (line in Coconut source)
        head.trailers.__fmap__(allPotentialTrailers),  #270 (line in Coconut source)
        head.metadata))  #271 (line in Coconut source)

    @_coconut_tco  #274 (line in Coconut source)
    def _coconut_where_trailersOf_0(piece: Maybe[bytes]) -> IO[T.Any]:  #274 (line in Coconut source)
        if (isinstance)(piece, Just):  #276 (line in Coconut source)
            return _coconut_tail_call_of(IO.__pure__)(NextTrailersMaker(_coconut_where_trailersOf_0))  #275 (line in Coconut source)
        return _coconut_tail_call_of(readIORef(rpcCall.trailers).__fmap__)(lambda fields: Trailers(list(fields)))  #277 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_trailersOf_0, None, lambda: {"Maybe": lambda: Maybe, "bytes": lambda: bytes, "IO": lambda: IO, "T": lambda: T})  #274 (line in Coconut source)


    return _coconut_tail_call_of(setResponseTrailersMaker)(  #262 (line in Coconut source)
        responseStreamingIface(ok200, list(_coconut_where_headers_0), _coconut_partial(sendingBody, rpcCall.outgoing)), _coconut_where_trailersOf_0)  #263 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_messages)  #260 (line in Coconut source)


@do  #281 (line in Coconut source)
@_coconut_lazy_annotated  #282 (line in Coconut source)
async def _start(  #282 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #283 (line in Coconut source)
    begin: _coconut.typing.Callable[[_Head], Response],  #284 (line in Coconut source)
    hasMessages: bool  #285 (line in Coconut source)
    ) -> IO[bool]:  #286 (line in Coconut source)
    """Starts the response, unless it has been, which is the result."""  #287 (line in Coconut source)

    @do  #289 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"Maybe": lambda: not TYPE_CHECKING and Maybe, "_Started": lambda: not TYPE_CHECKING and _Started, "IO": lambda: not TYPE_CHECKING and  #290 (line in Coconut source)
        IO, "_coconut": lambda: not TYPE_CHECKING and _coconut, "bool": lambda: not TYPE_CHECKING and bool})  #292 (line in Coconut source)
    async def starting(  #290 (line in Coconut source)
        before: Maybe[_Started]  #291 (line in Coconut source)
        ) -> IO[(_coconut.typing.Tuple[Maybe[_Started], bool])]:  #292 (line in Coconut source)
        if (isinstance)(before, Just):  #293 (line in Coconut source)
            return IO.__pure__((before, False))  #294 (line in Coconut source)
        head = await readIORef(rpcCall.head)  #295 (line in Coconut source)
        responding = await async_(rpcCall.respond(begin(head), []))  #296 (line in Coconut source)
        return IO.__pure__((Just(_Started(responding, hasMessages)), True))  #297 (line in Coconut source)


    return modifyMVarMasked(rpcCall.started, starting)  #299 (line in Coconut source)



@_coconut_tco  #302 (line in Coconut source)
def initiateResponse(rpcCall: Call[T.Any, T.Any]) -> IO[Unit]:  #302 (line in Coconut source)
    """
    initiateResponse :: Call rpc -> IO ()
    -- sends the response's head now, instead of with the first output
    """  #306 (line in Coconut source)
    return _coconut_tail_call_of(_start(rpcCall, _coconut_partial(_messages, rpcCall), True).__fmap__)(lambda _: ())  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(initiateResponse)  #302 (line in Coconut source)


@_coconut_tco  #310 (line in Coconut source)
def _trailers_only(rpcCall: Call[T.Any, T.Any], trailers: ProperTrailers) -> IO[bool]:  #310 (line in Coconut source)
    return _coconut_tail_call_of(_start)(  #311 (line in Coconut source)
        rpcCall,  #312 (line in Coconut source)
        lambda _head: responseNoBody(ok200, list(buildTrailers(  #313 (line in Coconut source)
            rpcCall.callRPC, rpcCall.callParams.serverContentType, trailers))),  #314 (line in Coconut source)
        False)  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_trailers_only)  #310 (line in Coconut source)


@_coconut_tco  #320 (line in Coconut source)
def sendTrailersOnly(  #320 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #321 (line in Coconut source)
    metadata: _coconut.typing.Sequence[CustomMetadata]=()  #322 (line in Coconut source)
    ) -> IO[Unit]:  #323 (line in Coconut source)
    """
    sendTrailersOnly :: Call rpc -> ResponseTrailingMetadata rpc -> IO ()
    -- answers without any outputs
    """  #327 (line in Coconut source)
    return _coconut_tail_call_of(_trailers_only(rpcCall, ProperTrailers(  #328 (line in Coconut source)
        properTrailersMetadata=metadata  #329 (line in Coconut source)
        )).__bind__)(  #330 (line in Coconut source)
        lambda isFirst: IO.__pure__(()) if isFirst else throwIO(ResponseAlreadyInitiated()))  #331 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendTrailersOnly)  #320 (line in Coconut source)


@_coconut_tco  #335 (line in Coconut source)
def getRequestHeaders(rpcCall: Call[T.Any, T.Any]) -> IO[RequestHeaders]:  #335 (line in Coconut source)
    """
    getRequestHeaders :: Call rpc -> IO RequestHeaders'
    """  #338 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(rpcCall.callRequestHeaders)  #339 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestHeaders)  #335 (line in Coconut source)


@_coconut_tco  #342 (line in Coconut source)
def getRequestMetadata(rpcCall: Call[T.Any, T.Any]) -> IO[_coconut.typing.Sequence[CustomMetadata]]:  #342 (line in Coconut source)
    """
    getRequestMetadata :: Call rpc -> IO (RequestMetadata rpc)
    """  #345 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(rpcCall.callRequestHeaders.requestMetadata)  #346 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestMetadata)  #342 (line in Coconut source)


@_coconut_tco  #349 (line in Coconut source)
def setResponseInitialMetadata(  #349 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #350 (line in Coconut source)
    metadata: _coconut.typing.Sequence[CustomMetadata]  #351 (line in Coconut source)
    ) -> IO[Unit]:  #352 (line in Coconut source)
    """
    setResponseInitialMetadata :: Call rpc -> ResponseInitialMetadata rpc -> IO ()
    -- before the first output
    """  #356 (line in Coconut source)
    return _coconut_tail_call_of(setResponseInitialMetadataAndTrailers)(rpcCall, metadata, Just(()))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setResponseInitialMetadata)  #349 (line in Coconut source)


@do  #360 (line in Coconut source)
@_coconut_lazy_annotated  #361 (line in Coconut source)
async def setResponseInitialMetadataAndTrailers(  #361 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #362 (line in Coconut source)
    metadata: _coconut.typing.Sequence[CustomMetadata],  #363 (line in Coconut source)
    trailers: Maybe[_coconut.typing.Sequence[str]]  #364 (line in Coconut source)
    ) -> IO[Unit]:  #365 (line in Coconut source)
    """
    setResponseInitialMetadataAndTrailers :: Call rpc -> ResponseInitialMetadata rpc -> Maybe [HeaderName] -> IO ()
    -- also with the names of what there will be in the trailers (or Nothing, to
    --  say nothing about trailers)
    """  #370 (line in Coconut source)
    return (  #371 (line in Coconut source)
        throwIO(ResponseAlreadyInitiated())  #372 (line in Coconut source)
        if (isinstance)(await readMVar(rpcCall.started), Just)  #373 (line in Coconut source)
        else writeIORef(rpcCall.head, _Head(metadata, trailers)))  #374 (line in Coconut source)


# Sending:



@do  #381 (line in Coconut source)
@_coconut_lazy_annotated  #382 (line in Coconut source)
async def _waited(rpcCall: Call[T.Any, T.Any]) -> IO[STM[T.Any]]:  #382 (line in Coconut source)
    """What throws an exception if the response fails before there are any messages."""  #383 (line in Coconut source)
    started = await readMVar(rpcCall.started)  #384 (line in Coconut source)
    return IO.__pure__(  #385 (line in Coconut source)
        waitSTM(started.x.responding).__bind__(lambda _: STM.__empty__())  #386 (line in Coconut source)
        if (isinstance)(started, Just)  #387 (line in Coconut source)
        else STM.__empty__())  #388 (line in Coconut source)



_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #392 (line in Coconut source)

@_coconut_tco  #393 (line in Coconut source)
def _explaining(action: IO[_coconut_typevar_A_0]) -> IO[_coconut_typevar_A_0]:  #392 (line in Coconut source)
    @_coconut_tco  #393 (line in Coconut source)
    def handler(err: _coconut.typing.Union[HTTP2Error, StreamTerminated, OSError]) -> IO[_coconut_typevar_A_0]:  #393 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(  #393 (line in Coconut source)
            ClientDisconnected(err))  #394 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(handler, None, lambda: {"_coconut": lambda: _coconut, "HTTP2Error": lambda: HTTP2Error, "StreamTerminated": lambda: StreamTerminated, "OSError": lambda: OSError, "IO": lambda: IO, "_coconut_typevar_A_0": lambda: _coconut_typevar_A_0})  #393 (line in Coconut source)


    return _coconut_tail_call_of(catch)(action, handler)  #397 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_explaining)  #392 (line in Coconut source)


@do  #400 (line in Coconut source)
@_coconut_lazy_annotated  #401 (line in Coconut source)
async def _begun(rpcCall: Call[T.Any, T.Any]) -> IO[STM[T.Any]]:  #401 (line in Coconut source)
    await initiateResponse(rpcCall)  #402 (line in Coconut source)
    started = await readMVar(rpcCall.started)  #403 (line in Coconut source)
    return (  #404 (line in Coconut source)
        throwIO(ResponseAlreadyInitiated())  #405 (line in Coconut source)
        if (isinstance)(started, Just) and not started.x.hasMessages  #406 (line in Coconut source)
        else _waited(rpcCall))  #407 (line in Coconut source)



_coconut_typevar_O_2 = _coconut.typing.TypeVar("_coconut_typevar_O_2", infer_variance=True)  #412 (line in Coconut source)

@do  #411 (line in Coconut source)
@_coconut_lazy_annotated  #412 (line in Coconut source)
async def _send(  #412 (line in Coconut source)
    rpcCall: Call[T.Any, _coconut_typevar_O_2],  #413 (line in Coconut source)
    meta: OutboundMeta,  #414 (line in Coconut source)
    x: _coconut_typevar_O_2,  #415 (line in Coconut source)
    isLast: bool  #416 (line in Coconut source)
    ) -> IO[Unit]:  #417 (line in Coconut source)
    message = await IO(lambda: rpcCall.callRPC.rpcSerializeOutput(x))  #418 (line in Coconut source)
    failed = await _begun(rpcCall)  #419 (line in Coconut source)
    return _explaining(sendMessage(  #420 (line in Coconut source)
        rpcCall.outgoing, failed, rpcCall.compression, meta, message, isLast))  #421 (line in Coconut source)



@do  #425 (line in Coconut source)
@_coconut_lazy_annotated  #426 (line in Coconut source)
async def _send_end(rpcCall: Call[T.Any, T.Any]) -> IO[Unit]:  #426 (line in Coconut source)
    failed = await _begun(rpcCall)  #427 (line in Coconut source)
    return _explaining(sendBytes(rpcCall.outgoing, failed, b"", True))  #428 (line in Coconut source)



@_coconut_tco  #431 (line in Coconut source)
def _set_trailers(  #431 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #432 (line in Coconut source)
    metadata: _coconut.typing.Sequence[CustomMetadata]  #433 (line in Coconut source)
    ) -> IO[Unit]:  #434 (line in Coconut source)
    return _coconut_tail_call_of(writeIORef)(  #434 (line in Coconut source)
        rpcCall.trailers,  #435 (line in Coconut source)
        buildProperTrailers(ProperTrailers(properTrailersMetadata=metadata)))  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_set_trailers)  #431 (line in Coconut source)


if TYPE_CHECKING:  #440 (line in Coconut source)
    _coconut_typevar_O_3 = _coconut.typing.TypeVar("_coconut_typevar_O_3", infer_variance=True)  #440 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    def sendOutputWithMeta(rpcCall: Call[T.Any, _coconut_typevar_O_3], elem: AnyStreamElem[_coconut.typing.Sequence[CustomMetadata], (_coconut.typing.Tuple[OutboundMeta, _coconut_typevar_O_3])]) -> IO[Unit]:  #440 (line in Coconut source)
        """
    sendOutputWithMeta :: Call rpc -> StreamElem (ResponseTrailingMetadata rpc) (OutboundMeta, Output rpc) -> IO ()
    """  #440 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_2() -> None:  #440 (line in Coconut source)
            if _coconut.isinstance(elem, _coconut.unhandled_data_type(NoMoreElems, 1)[0] or NoMoreElems) or _coconut.isinstance(elem, _coconut.unhandled_data_type(StreamElem, 1)[0] or StreamElem) and _coconut.isinstance(elem, _coconut.unhandled_data_type(FinalElem, 2)[0] or FinalElem):  #440 (line in Coconut source)
                pass  #440 (line in Coconut source)
            elif _coconut.isinstance(elem, _coconut.unhandled_data_type(StreamElem, 1)[0] or StreamElem):  #440 (line in Coconut source)
                _coconut.match_unhandled(elem)  #440 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(StreamElem)(elem))[0]  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_0) == 2:  #440 (line in Coconut source)
                    pass  #440 (line in Coconut source)
                else:  #440 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_0, _coconut_exhaustiveness_field_0 if not _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #440 (line in Coconut source)
            elif _coconut.isinstance(elem, _coconut.unhandled_data_type(FinalElem, 2)[0] or FinalElem):  #440 (line in Coconut source)
                _coconut.match_unhandled(elem)  #440 (line in Coconut source)
                _coconut_exhaustiveness_field_1 = _coconut.data_fields_tuple(_coconut.fields_of(FinalElem)(elem))[0]  #440 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) and _coconut.len(_coconut_exhaustiveness_field_1) == 2:  #440 (line in Coconut source)
                    pass  #440 (line in Coconut source)
                else:  #440 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_exhaustiveness_field_1, _coconut_exhaustiveness_field_1 if not _coconut.isinstance(_coconut_exhaustiveness_field_1, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #440 (line in Coconut source)
            else:  #440 (line in Coconut source)
                _coconut.match_must_be_total(elem)  #440 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, StreamElem, 'StreamElem', 1)  # type: _coconut_matched_fields  #448 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, FinalElem, 'FinalElem', 2)  # type: _coconut_matched_fields  #449 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, NoMoreElems, 'NoMoreElems', 1)  # type: _coconut_matched_fields  #452 (line in Coconut source)
        if _coconut.isinstance(elem, StreamElem) and _coconut.bool():  #448 (line in Coconut source)
            _coconut_case_item_0 = _coconut.data_fields_tuple(_coconut.fields_of(StreamElem)(elem))[0]  #448 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_0, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_0, (_coconut.str, _coconut.bytes))  #448 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_0) == 2  #448 (line in Coconut source)
            _coconut_case_meta_0 = _coconut_case_item_0[0]  # pyright: ignore[reportGeneralTypeIssues]  #448 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_0[1]  # pyright: ignore[reportGeneralTypeIssues]  #448 (line in Coconut source)
            return _send(rpcCall, _coconut_case_meta_0, _coconut_case_x_0, False)  #448 (line in Coconut source)
        if _coconut.isinstance(elem, FinalElem) and _coconut.bool():  #449 (line in Coconut source)
            _coconut_case_item_1 = _coconut.data_fields_tuple(_coconut.fields_of(FinalElem)(elem))[0]  #449 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence) and not _coconut.isinstance(_coconut_case_item_1, (_coconut.str, _coconut.bytes))  #449 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 2  #449 (line in Coconut source)
            _coconut_case_meta_1 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #449 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_1[1]  # pyright: ignore[reportGeneralTypeIssues]  #449 (line in Coconut source)
            _coconut_case_metadata_0 = _coconut.data_fields_tuple(_coconut.fields_of(FinalElem)(elem))[1]  #449 (line in Coconut source)
            return _set_trailers(  #449 (line in Coconut source)
                rpcCall,  #450 (line in Coconut source)
                _coconut_case_metadata_0).__bind__(lambda _: _send(rpcCall, _coconut_case_meta_1, _coconut_case_x_1, True))  #451 (line in Coconut source)
        if _coconut.isinstance(elem, NoMoreElems):  #452 (line in Coconut source)
            _coconut_case_metadata_1 = _coconut_sentinel  #452 (line in Coconut source)
            return _set_trailers(  #452 (line in Coconut source)
                rpcCall,  #453 (line in Coconut source)
                _coconut_case_metadata_1).__bind__(lambda _: _send_end(rpcCall))  #454 (line in Coconut source)


        raise _coconut.NotImplementedError  #440 (line in Coconut source)
else:  #440 (line in Coconut source)
    @_coconut_tco  #440 (line in Coconut source)
    @_coconut_match_params('2 rpcCall, elem', {"return": 'IO[Unit]'})  #440 (line in Coconut source)
    def sendOutputWithMeta(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #440 (line in Coconut source)
        """
    sendOutputWithMeta :: Call rpc -> StreamElem (ResponseTrailingMetadata rpc) (OutboundMeta, Output rpc) -> IO ()
    """  #440 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #440 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #440 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #440 (line in Coconut source)
        if not _coconut_match_check_2:  #448 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rpcCall" not in _coconut_match_kwargs):  #448 (line in Coconut source)
                _coconut_match_set_name_rpcCall = _coconut_match_args[0]  #448 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1]  #448 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_8, StreamElem if TYPE_CHECKING or _coconut_type(StreamElem) is _coconut_type else _coconut_checkable(StreamElem)):  #448 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_fields(_coconut_match_temp_8, StreamElem, 'StreamElem', 1)  # type: _coconut_matched_fields  #448 (line in Coconut source)
                    if _coconut_match_temp_9 is not None:  #448 (line in Coconut source)
                        _coconut_match_temp_10 = _coconut_match_temp_9[0]  #448 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list) or _coconut.isinstance(_coconut_match_temp_10, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_10, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_10) == 2):  #448 (line in Coconut source)
                            _coconut_match_set_name_meta = _coconut_match_temp_10[0]  #448 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_10[1]  #448 (line in Coconut source)
                            if not _coconut_match_kwargs:  #448 (line in Coconut source)
                                _coconut_match_check_2 = True  #448 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_9 is None:  #448 (line in Coconut source)
                        _coconut_match_check_2 = None  #448 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_8, StreamElem, 'StreamElem', 1, ())  #448 (line in Coconut source)
            if _coconut_match_check_2:  #448 (line in Coconut source)
                rpcCall = _coconut_match_set_name_rpcCall  #448 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #448 (line in Coconut source)
                x = _coconut_match_set_name_x  #448 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_10, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_10, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_10, _coconut.str_like_types)):  #448 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(rpcCall, StreamElem((meta, x)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #448 (line in Coconut source)

                return _coconut_tail_call_of(_send)(rpcCall, meta, x, False)  #448 (line in Coconut source)

        if not _coconut_match_check_2:  #449 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rpcCall" not in _coconut_match_kwargs):  #449 (line in Coconut source)
                _coconut_match_set_name_rpcCall = _coconut_match_args[0]  #449 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1]  #449 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_11, FinalElem if TYPE_CHECKING or _coconut_type(FinalElem) is _coconut_type else _coconut_checkable(FinalElem)):  #449 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_fields(_coconut_match_temp_11, FinalElem, 'FinalElem', 2)  # type: _coconut_matched_fields  #449 (line in Coconut source)
                    if _coconut_match_temp_12 is not None:  #449 (line in Coconut source)
                        _coconut_match_temp_13 = _coconut_match_temp_12[0]  #449 (line in Coconut source)
                        _coconut_match_set_name_metadata = _coconut_match_temp_12[1]  #449 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 2):  #449 (line in Coconut source)
                            _coconut_match_set_name_meta = _coconut_match_temp_13[0]  #449 (line in Coconut source)
                            _coconut_match_set_name_x = _coconut_match_temp_13[1]  #449 (line in Coconut source)
                            if not _coconut_match_kwargs:  #449 (line in Coconut source)
                                _coconut_match_check_2 = True  #449 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_12 is None:  #449 (line in Coconut source)
                        _coconut_match_check_2 = None  #449 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_11, FinalElem, 'FinalElem', 2, ())  #449 (line in Coconut source)
            if _coconut_match_check_2:  #449 (line in Coconut source)
                rpcCall = _coconut_match_set_name_rpcCall  #449 (line in Coconut source)
                meta = _coconut_match_set_name_meta  #449 (line in Coconut source)
                x = _coconut_match_set_name_x  #449 (line in Coconut source)
                metadata = _coconut_match_set_name_metadata  #449 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #449 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(rpcCall, FinalElem((meta, x), metadata))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #449 (line in Coconut source)

                return _coconut_tail_call_of(_set_trailers(  #449 (line in Coconut source)
                    rpcCall, metadata  #450 (line in Coconut source)
                    ).__bind__)(lambda _: _send(rpcCall, meta, x, True))  #451 (line in Coconut source)

        if not _coconut_match_check_2:  #452 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("rpcCall" not in _coconut_match_kwargs):  #452 (line in Coconut source)
                _coconut_match_set_name_rpcCall = _coconut_match_args[0]  #452 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #452 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, NoMoreElems if TYPE_CHECKING or _coconut_type(NoMoreElems) is _coconut_type else _coconut_checkable(NoMoreElems)):  #452 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_14, NoMoreElems, 'NoMoreElems', 1)  # type: _coconut_matched_fields  #452 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #452 (line in Coconut source)
                        _coconut_match_set_name_metadata = _coconut_match_temp_15[0]  #452 (line in Coconut source)
                        if not _coconut_match_kwargs:  #452 (line in Coconut source)
                            _coconut_match_check_2 = True  #452 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #452 (line in Coconut source)
                        _coconut_match_check_2 = None  #452 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_14, NoMoreElems, 'NoMoreElems', 1, ())  #452 (line in Coconut source)
            if _coconut_match_check_2:  #452 (line in Coconut source)
                rpcCall = _coconut_match_set_name_rpcCall  #452 (line in Coconut source)
                metadata = _coconut_match_set_name_metadata  #452 (line in Coconut source)

                return _coconut_tail_call_of(_set_trailers(  #452 (line in Coconut source)
                    rpcCall, metadata  #453 (line in Coconut source)
                    ).__bind__)(lambda _: _send_end(rpcCall))  #454 (line in Coconut source)



        if not _coconut_match_check_2:  #440 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def sendOutputWithMeta[O]', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_2)  #440 (line in Coconut source)




_coconut_typevar_O_4 = _coconut.typing.TypeVar("_coconut_typevar_O_4", infer_variance=True)  #457 (line in Coconut source)

@_coconut_tco  #463 (line in Coconut source)
def sendOutput(  #457 (line in Coconut source)
    rpcCall: Call[T.Any, _coconut_typevar_O_4],  #458 (line in Coconut source)
    elem: AnyStreamElem[_coconut.typing.Sequence[CustomMetadata], _coconut_typevar_O_4]  #459 (line in Coconut source)
    ) -> IO[Unit]:  #460 (line in Coconut source)
    """
    sendOutput :: Call rpc -> StreamElem (ResponseTrailingMetadata rpc) (Output rpc) -> IO ()
    """  #463 (line in Coconut source)
    return _coconut_tail_call_of(sendOutputWithMeta)(rpcCall, elem.__fmap__(lambda x: (OutboundMeta(), x)))  #464 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendOutput)  #457 (line in Coconut source)


_coconut_typevar_O_5 = _coconut.typing.TypeVar("_coconut_typevar_O_5", infer_variance=True)  #467 (line in Coconut source)

@_coconut_tco  #470 (line in Coconut source)
def sendNextOutput(rpcCall: Call[T.Any, _coconut_typevar_O_5], x: _coconut_typevar_O_5) -> IO[Unit]:  #467 (line in Coconut source)
    """
    sendNextOutput :: Call rpc -> Output rpc -> IO ()
    """  #470 (line in Coconut source)
    return _coconut_tail_call_of(_send)(rpcCall, OutboundMeta(), x, False)  #471 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendNextOutput)  #467 (line in Coconut source)


_coconut_typevar_O_6 = _coconut.typing.TypeVar("_coconut_typevar_O_6", infer_variance=True)  #474 (line in Coconut source)

@_coconut_tco  #481 (line in Coconut source)
def sendFinalOutput(  #474 (line in Coconut source)
    rpcCall: Call[T.Any, _coconut_typevar_O_6],  #475 (line in Coconut source)
    x: _coconut_typevar_O_6,  #476 (line in Coconut source)
    metadata: _coconut.typing.Sequence[CustomMetadata]=()  #477 (line in Coconut source)
    ) -> IO[Unit]:  #478 (line in Coconut source)
    """
    sendFinalOutput :: Call rpc -> (Output rpc, ResponseTrailingMetadata rpc) -> IO ()
    """  #481 (line in Coconut source)
    return _coconut_tail_call_of(sendOutput)(rpcCall, FinalElem(x, metadata))  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendFinalOutput)  #474 (line in Coconut source)


@_coconut_tco  #485 (line in Coconut source)
def sendTrailers(  #485 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #486 (line in Coconut source)
    metadata: _coconut.typing.Sequence[CustomMetadata]=()  #487 (line in Coconut source)
    ) -> IO[Unit]:  #488 (line in Coconut source)
    """
    sendTrailers :: Call rpc -> ResponseTrailingMetadata rpc -> IO ()
    """  #491 (line in Coconut source)
    return _coconut_tail_call_of(sendOutput)(rpcCall, NoMoreElems(metadata))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendTrailers)  #485 (line in Coconut source)


@do  #495 (line in Coconut source)
@_coconut_lazy_annotated  #496 (line in Coconut source)
async def _send_proper(  #496 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #497 (line in Coconut source)
    trailers: ProperTrailers  #498 (line in Coconut source)
    ) -> IO[bool]:  #499 (line in Coconut source)
    """Ends a call, if it hasn't been."""  #500 (line in Coconut source)
    isFirst = await _trailers_only(rpcCall, trailers)  #501 (line in Coconut source)
    started = await readMVar(rpcCall.started)  #502 (line in Coconut source)
    isEnded = isFirst or await readIORef(rpcCall.outgoing.isFinal) or (  #503 (line in Coconut source)
        (isinstance)(started, Just) and not started.x.hasMessages)  #504 (line in Coconut source)
    if isEnded:  #506 (line in Coconut source)
        return IO.__pure__(isFirst)  #507 (line in Coconut source)
    await writeIORef(rpcCall.trailers, buildProperTrailers(trailers))  #508 (line in Coconut source)
    await _send_end(rpcCall)  #509 (line in Coconut source)
    return IO.__pure__(True)  #510 (line in Coconut source)



@_coconut_tco  #513 (line in Coconut source)
def sendGrpcException(rpcCall: Call[T.Any, T.Any], err: GrpcException) -> IO[Unit]:  #513 (line in Coconut source)
    """
    sendGrpcException :: Call rpc -> GrpcException -> IO ()
    """  #516 (line in Coconut source)
    return _coconut_tail_call_of(_send_proper(rpcCall, grpcExceptionToTrailers(err)).__fmap__)(lambda _: ())  #517 (line in Coconut source)


# Receiving:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(sendGrpcException)  #513 (line in Coconut source)


_coconut_typevar_I_2 = _coconut.typing.TypeVar("_coconut_typevar_I_2", infer_variance=True)  #523 (line in Coconut source)

@_coconut_tco  #523 (line in Coconut source)
def _input(  #523 (line in Coconut source)
    rpcCall: Call[_coconut_typevar_I_2, T.Any],  #524 (line in Coconut source)
    message: (_coconut.typing.Tuple[InboundMeta, bytes])  #525 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[InboundMeta, _coconut_typevar_I_2])]:  #526 (line in Coconut source)
    return _coconut_tail_call_of(IO(  #526 (line in Coconut source)
        lambda: rpcCall.callRPC.rpcDeserializeInput(message[1])  #527 (line in Coconut source)
        ).__bind__)(lambda result: (  #528 (line in Coconut source)
        IO.__pure__((message[0], result.x))  #529 (line in Coconut source)
        if (isinstance)(result, Right)  #530 (line in Coconut source)
        else throwIO(GrpcException(  #531 (line in Coconut source)
            GrpcInternal(), Just(f"Could not read an input: {result.x}")))))  #532 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_input)  #523 (line in Coconut source)


_coconut_typevar_I_3 = _coconut.typing.TypeVar("_coconut_typevar_I_3", infer_variance=True)  #538 (line in Coconut source)

@do  #537 (line in Coconut source)
@_coconut_lazy_annotated  #538 (line in Coconut source)
async def recvInputWithMeta(  #538 (line in Coconut source)
    rpcCall: Call[_coconut_typevar_I_3, T.Any]  #539 (line in Coconut source)
    ) -> IO[AnyStreamElem[Unit, (_coconut.typing.Tuple[InboundMeta, _coconut_typevar_I_3])]]:  #540 (line in Coconut source)
    """
    recvInputWithMeta :: Call rpc -> IO (StreamElem NoMetadata (InboundMeta, Input rpc))
    """  #543 (line in Coconut source)
    message, end = await _explaining(recvBoth(rpcCall.incoming))  #544 (line in Coconut source)
    if (isinstance)(message, Nothing):  #545 (line in Coconut source)
        return IO.__pure__(NoMoreElems(()))  #546 (line in Coconut source)
    return _input(rpcCall, message.x).__fmap__(  #547 (line in Coconut source)
        lambda x: FinalElem(x, ()) if (isinstance)(end, Just) else StreamElem(x))  #548 (line in Coconut source)



_coconut_typevar_I_4 = _coconut.typing.TypeVar("_coconut_typevar_I_4", infer_variance=True)  #552 (line in Coconut source)

@_coconut_tco  #555 (line in Coconut source)
def recvInput(rpcCall: Call[_coconut_typevar_I_4, T.Any]) -> IO[AnyStreamElem[Unit, _coconut_typevar_I_4]]:  #552 (line in Coconut source)
    """
    recvInput :: Call rpc -> IO (StreamElem NoMetadata (Input rpc))
    """  #555 (line in Coconut source)
    return _coconut_tail_call_of(recvInputWithMeta(rpcCall).__fmap__)(_coconut.operator.methodcaller("__fmap__", _coconut.operator.itemgetter((1))))  #556 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvInput)  #552 (line in Coconut source)


_coconut_typevar_I_5 = _coconut.typing.TypeVar("_coconut_typevar_I_5", infer_variance=True)  #560 (line in Coconut source)

@do  #559 (line in Coconut source)
@_coconut_lazy_annotated  #560 (line in Coconut source)
async def _next_input(rpcCall: Call[_coconut_typevar_I_5, T.Any]) -> IO[Either[Unit, _coconut_typevar_I_5]]:  #560 (line in Coconut source)
    message = await _explaining(recvEither(rpcCall.incoming))  #561 (line in Coconut source)
    return (  #562 (line in Coconut source)
        _input(rpcCall, message.x).__fmap__(lambda x: Right(x[1]))  #563 (line in Coconut source)
        if (isinstance)(message, Right)  #564 (line in Coconut source)
        else IO.__pure__(Left(())))  #565 (line in Coconut source)



_coconut_typevar_I_6 = _coconut.typing.TypeVar("_coconut_typevar_I_6", infer_variance=True)  #569 (line in Coconut source)

@_coconut_tco  #572 (line in Coconut source)
def recvNextInputElem(rpcCall: Call[_coconut_typevar_I_6, T.Any]) -> IO[AnyNextElem[_coconut_typevar_I_6]]:  #569 (line in Coconut source)
    """
    recvNextInputElem :: Call rpc -> IO (NextElem (Input rpc))
    """  #572 (line in Coconut source)
    return _coconut_tail_call_of(_next_input(rpcCall).__fmap__)(  #573 (line in Coconut source)
        lambda elem: NextElem(elem.x) if (isinstance)(elem, Right) else NoNextElem())  #574 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvNextInputElem)  #569 (line in Coconut source)


_coconut_typevar_I_7 = _coconut.typing.TypeVar("_coconut_typevar_I_7", infer_variance=True)  #578 (line in Coconut source)

@_coconut_tco  #581 (line in Coconut source)
def recvNextInput(rpcCall: Call[_coconut_typevar_I_7, T.Any]) -> IO[_coconut_typevar_I_7]:  #578 (line in Coconut source)
    """
    recvNextInput :: Call rpc -> IO (Input rpc)
    """  #581 (line in Coconut source)
    return _coconut_tail_call_of(_next_input(rpcCall).__bind__)(lambda elem: (  #582 (line in Coconut source)
        IO.__pure__(elem.x) if (isinstance)(elem, Right) else throwIO(TooFewInputs())))  #583 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvNextInput)  #578 (line in Coconut source)


@_coconut_tco  #587 (line in Coconut source)
def recvEndOfInput(rpcCall: Call[T.Any, T.Any]) -> IO[Unit]:  #587 (line in Coconut source)
    """
    recvEndOfInput :: Call rpc -> IO ()
    """  #590 (line in Coconut source)
    return _coconut_tail_call_of(_next_input(rpcCall).__bind__)(lambda elem: (  #591 (line in Coconut source)
        throwIO(TooManyInputs(elem.x))  #592 (line in Coconut source)
        if (isinstance)(elem, Right)  #593 (line in Coconut source)
        else IO.__pure__(())))  #594 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(recvEndOfInput)  #587 (line in Coconut source)


_coconut_typevar_I_8 = _coconut.typing.TypeVar("_coconut_typevar_I_8", infer_variance=True)  #599 (line in Coconut source)

@do  #598 (line in Coconut source)
@_coconut_lazy_annotated  #599 (line in Coconut source)
async def recvFinalInput(rpcCall: Call[_coconut_typevar_I_8, T.Any]) -> IO[_coconut_typevar_I_8]:  #599 (line in Coconut source)
    """
    recvFinalInput :: Call rpc -> IO (Input rpc)
    """  #602 (line in Coconut source)
    first = await recvInput(rpcCall)  #603 (line in Coconut source)
    _coconut_case_match_to_0 = first  #604 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #605 (line in Coconut source)
    if TYPE_CHECKING:  #605 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #605 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, NoMoreElems if TYPE_CHECKING or _coconut_type(NoMoreElems) is _coconut_type else _coconut_checkable(NoMoreElems)):  #605 (line in Coconut source)
        _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_0, NoMoreElems, 'NoMoreElems', 1)  # type: _coconut_matched_fields  #605 (line in Coconut source)
        if _coconut_match_temp_16 is not None:  #605 (line in Coconut source)
            _coconut_case_match_check_0 = True  #605 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #605 (line in Coconut source)
        return throwIO(TooFewInputs())  #606 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #607 (line in Coconut source)
        if TYPE_CHECKING:  #607 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #607 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #607 (line in Coconut source)
            x = _coconut.unmatched  #607 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, FinalElem if TYPE_CHECKING or _coconut_type(FinalElem) is _coconut_type else _coconut_checkable(FinalElem)):  #607 (line in Coconut source)
            _coconut_match_temp_17 = _coconut_match_fields(_coconut_case_match_to_0, FinalElem, 'FinalElem', 2)  # type: _coconut_matched_fields  #607 (line in Coconut source)
            if _coconut_match_temp_17 is not None:  #607 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_17[0]  #607 (line in Coconut source)
                _coconut_case_match_check_0 = True  #607 (line in Coconut source)
        if _coconut_case_match_check_0:  #607 (line in Coconut source)
            x = _coconut_match_set_name_x  #607 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #607 (line in Coconut source)
            return IO.__pure__(x)  #608 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #609 (line in Coconut source)
        if TYPE_CHECKING:  #609 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #609 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #609 (line in Coconut source)
            x = _coconut.unmatched  #609 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, StreamElem if TYPE_CHECKING or _coconut_type(StreamElem) is _coconut_type else _coconut_checkable(StreamElem)):  #609 (line in Coconut source)
            _coconut_match_temp_18 = _coconut_match_fields(_coconut_case_match_to_0, StreamElem, 'StreamElem', 1)  # type: _coconut_matched_fields  #609 (line in Coconut source)
            if _coconut_match_temp_18 is not None:  #609 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_18[0]  #609 (line in Coconut source)
                _coconut_case_match_check_0 = True  #609 (line in Coconut source)
        if _coconut_case_match_check_0:  #609 (line in Coconut source)
            x = _coconut_match_set_name_x  #609 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #609 (line in Coconut source)
            return recvEndOfInput(rpcCall).__fmap__(lambda _: x)  #610 (line in Coconut source)


    # The end:


    if _coconut_case_match_check_0 is False:  #604 (line in Coconut source)
        if TYPE_CHECKING:  #604 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #604 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(NoMoreElems, 1)[0] or NoMoreElems) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(FinalElem, 2)[0] or FinalElem) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(StreamElem, 1)[0] or StreamElem):  #604 (line in Coconut source)
                _coconut.match_already_handled()  #604 (line in Coconut source)
            else:  #604 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #604 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #604 (line in Coconut source)
            assert not _coconut.isinstance(first, (_coconut.unhandled_data_type(NoMoreElems, 1)[0] or NoMoreElems, _coconut.unhandled_data_type(FinalElem, 2)[0] or FinalElem, _coconut.unhandled_data_type(StreamElem, 1)[0] or StreamElem))  #604 (line in Coconut source)


@do  #616 (line in Coconut source)
@_coconut_lazy_annotated  #617 (line in Coconut source)
async def serverExceptionToClientError(  #617 (line in Coconut source)
    params: ServerParams,  #618 (line in Coconut source)
    err: BaseException  #619 (line in Coconut source)
    ) -> IO[ProperTrailers]:  #620 (line in Coconut source)
    """
    serverExceptionToClientError :: ServerParams -> SomeException -> IO ProperTrailers
    """  #623 (line in Coconut source)
    if (isinstance)(err, GrpcException):  #624 (line in Coconut source)
        return IO.__pure__(grpcExceptionToTrailers(err))  #625 (line in Coconut source)
    message = await params.serverExceptionToClient(err)  #626 (line in Coconut source)
    return IO.__pure__(ProperTrailers(Just(GrpcUnknown()), message))  #627 (line in Coconut source)



@do  #630 (line in Coconut source)
@_coconut_lazy_annotated  #631 (line in Coconut source)
async def finishCall(  #631 (line in Coconut source)
    rpcCall: Call[T.Any, T.Any],  #632 (line in Coconut source)
    result: Either[BaseException, T.Any]  #633 (line in Coconut source)
    ) -> IO[T.Any]:  #634 (line in Coconut source)
    """
    Tells the client how its handler has ended, and throws an exception if that
    wasn't as it should.
    """  #638 (line in Coconut source)
    err = result.x if (isinstance)(result, Left) else HandlerTerminated()  #639 (line in Coconut source)
    wasOpen = await (  #640 (line in Coconut source)
        serverExceptionToClientError(rpcCall.callParams, err).__bind__(  #641 (line in Coconut source)
            _coconut_partial(_telling, rpcCall))  #642 (line in Coconut source)
        if (_coconut.isinstance)(err, Exception)  #644 (line in Coconut source)
        else IO.__pure__(False))  #645 (line in Coconut source)
    started = await readMVar(rpcCall.started)  #647 (line in Coconut source)
    await atomically(stopSending(rpcCall.outgoing, False))  #648 (line in Coconut source)
    if (isinstance)(started, Just):  #649 (line in Coconut source)
        # (an exception that's from another thread ends everything now)
        await (  #651 (line in Coconut source)
            waitCatch(started.x.responding)  #652 (line in Coconut source)
            if (_coconut.isinstance)(err, Exception)  #653 (line in Coconut source)
            else cancel(started.x.responding))  #654 (line in Coconut source)
    return (  #656 (line in Coconut source)
        throwIO(err)  #657 (line in Coconut source)
        if (isinstance)(result, Left) or wasOpen  #658 (line in Coconut source)
        else IO.__pure__(()))  #659 (line in Coconut source)



@_coconut_tco  #663 (line in Coconut source)
def _telling(rpcCall: Call[T.Any, T.Any], trailers: ProperTrailers) -> IO[bool]:  #663 (line in Coconut source)
    """Whether there was still something to tell the client, which can be gone."""  #664 (line in Coconut source)
    @_coconut_tco  #665 (line in Coconut source)
    def gone(_err: Exception) -> IO[bool]:  #665 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(False)  #665 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(gone, None, lambda: {"Exception": lambda: Exception, "IO": lambda: IO, "bool": lambda: bool})  #665 (line in Coconut source)


    return _coconut_tail_call_of(catch)(_send_proper(rpcCall, trailers), gone)  #666 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_telling)  #663 (line in Coconut source)


__all__ = [  #669 (line in Coconut source)
    "Call",  #670 (line in Coconut source)
    "CallSetupInvalidRequestHeaders",  #671 (line in Coconut source)
    "ClientDisconnected",  #672 (line in Coconut source)
    "defaultServerExceptionToClient",  #673 (line in Coconut source)
    "defaultServerParams",  #674 (line in Coconut source)
    "defaultServerTopLevel",  #675 (line in Coconut source)
    "finishCall",  #676 (line in Coconut source)
    "getRequestHeaders",  #677 (line in Coconut source)
    "getRequestMetadata",  #678 (line in Coconut source)
    "HandlerTerminated",  #679 (line in Coconut source)
    "initiateResponse",  #680 (line in Coconut source)
    "recvEndOfInput",  #681 (line in Coconut source)
    "recvFinalInput",  #682 (line in Coconut source)
    "recvInput",  #683 (line in Coconut source)
    "recvInputWithMeta",  #684 (line in Coconut source)
    "recvNextInput",  #685 (line in Coconut source)
    "recvNextInputElem",  #686 (line in Coconut source)
    "ResponseAlreadyInitiated",  #687 (line in Coconut source)
    "sendFinalOutput",  #688 (line in Coconut source)
    "sendGrpcException",  #689 (line in Coconut source)
    "sendNextOutput",  #690 (line in Coconut source)
    "sendOutput",  #691 (line in Coconut source)
    "sendOutputWithMeta",  #692 (line in Coconut source)
    "sendTrailers",  #693 (line in Coconut source)
    "sendTrailersOnly",  #694 (line in Coconut source)
    "serverExceptionToClientError",  #695 (line in Coconut source)
    "ServerParams",  #696 (line in Coconut source)
    "setResponseInitialMetadata",  #697 (line in Coconut source)
    "setResponseInitialMetadataAndTrailers",  #698 (line in Coconut source)
    "setupCall"]  #699 (line in Coconut source)
