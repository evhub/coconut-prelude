#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x2e156936

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP/Semantics/Server.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Semantics.Server (the http-semantics package): a server's
requests and responses.

    @do
    async def server(req: Request, aux: Aux, respond: Respond) -> IO[Unit]:
        body = await getRequestBodyChunk(req)
        return respond(responseBuilder(ok200, [], byteString(body)), [])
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

from prelude.base.io import IO  #13 (line in Coconut source)
from prelude.base.types import Just  #14 (line in Coconut source)
from prelude.base.types import Maybe  #14 (line in Coconut source)
from prelude.base.types import Unit  #14 (line in Coconut source)
from prelude.base.types import nothing  #14 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #15 (line in Coconut source)
from prelude.Data.IORef import readIORef  #16 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import TokenHeaderTable  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Header import getFieldValue  #17 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Status import setStatus  #18 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import Token  #19 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenAuthority  #19 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenMethod  #19 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenPath  #19 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Token import tokenScheme  #19 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import AnyNextTrailersMaker  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Authority  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import ByteCount  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import FileOffset  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import FileSpec  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import InpObj  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import NextTrailersMaker  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBody  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyBuilder  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyFile  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyIface  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyNone  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyStreaming  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutBodyStreamingIface  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import OutObj  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Path  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Scheme  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamCancelled  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamOutOfScope  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamPushedFinal  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import StreamTerminated  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import Trailers  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import TrailersMaker  #22 (line in Coconut source)
from prelude.Network.HTTP.Semantics.Types import defaultTrailersMaker  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #48 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import Method  #49 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #50 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddr  #51 (line in Coconut source)
from prelude.Network.Socket.Types import SockAddrInet  #51 (line in Coconut source)


class Request(_coconut.NamedTuple("Request", [("inpObj", 'InpObj')])):  #54 (line in Coconut source)
    """
    newtype Request
    """  #57 (line in Coconut source)


    __slots__ = ()  #54 (line in Coconut source)
    _coconut_is_data = True  #54 (line in Coconut source)
    __match_args__ = ('inpObj',)  #54 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #54 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #54 (line in Coconut source)
    def __eq__(self, other):  #54 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #54 (line in Coconut source)
    def __hash__(self):  #54 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #54 (line in Coconut source)
    if not TYPE_CHECKING:  #54 (line in Coconut source)
        inpObj: InpObj  #54 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #54 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #54 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #54 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #54 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #54 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (inpObj,) = _coconut.data_field_getters(1)  #54 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #54 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('inpObj',))  #54 (line in Coconut source)

class Response(_coconut.NamedTuple("Response", [("outObj", 'OutObj')])):  #60 (line in Coconut source)
    """
    newtype Response
    """  #63 (line in Coconut source)


    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('outObj',)  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        outObj: OutObj  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (outObj,) = _coconut.data_field_getters(1)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('outObj',))  #60 (line in Coconut source)

class PushPromise(_coconut.NamedTuple("PushPromise", [("promiseRequestPath", 'bytes'), ("promiseResponse", 'Response')])):  #66 (line in Coconut source)
    """
    data PushPromise = PushPromise {promiseRequestPath :: ByteString, promiseResponse :: Response}
    -- an answer to a request that the client would make next
    """  #70 (line in Coconut source)


    __slots__ = ()  #66 (line in Coconut source)
    _coconut_is_data = True  #66 (line in Coconut source)
    __match_args__ = ('promiseRequestPath', 'promiseResponse')  #66 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #66 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #66 (line in Coconut source)
    def __eq__(self, other):  #66 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #66 (line in Coconut source)
    def __hash__(self):  #66 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        promiseRequestPath: bytes  #66 (line in Coconut source)
        promiseResponse: Response  #66 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #66 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #66 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #66 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #66 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #66 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (promiseRequestPath, promiseResponse,) = _coconut.data_field_getters(2)  #66 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #66 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('promiseRequestPath', 'promiseResponse'))  #66 (line in Coconut source)

class Aux(_coconut.NamedTuple("Aux", [("auxMySockAddr", 'SockAddr'), ("auxPeerSockAddr", 'SockAddr'), ("auxSendInformational", '_coconut.typing.Callable[[Status, ResponseHeaders], IO[Unit]]')])):  #73 (line in Coconut source)
    """
    data Aux = Aux {
        auxMySockAddr :: SockAddr,
        auxPeerSockAddr :: SockAddr,
        auxSendInformational :: Status -> ResponseHeaders -> IO ()
            -- a response before the real one, such as 103 Early Hints
    }
    """  #85 (line in Coconut source)


    #: defaultAux :: Aux
    __slots__ = ()  #73 (line in Coconut source)
    _coconut_is_data = True  #73 (line in Coconut source)
    __match_args__ = ('auxMySockAddr', 'auxPeerSockAddr', 'auxSendInformational')  #73 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #73 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #73 (line in Coconut source)
    def __eq__(self, other):  #73 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #73 (line in Coconut source)
    def __hash__(self):  #73 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #73 (line in Coconut source)
    if not TYPE_CHECKING:  #73 (line in Coconut source)
        auxMySockAddr: SockAddr  #73 (line in Coconut source)
        auxPeerSockAddr: SockAddr  #73 (line in Coconut source)
        auxSendInformational: _coconut.typing.Callable[[Status, ResponseHeaders], IO[Unit]]  #73 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #73 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #73 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #73 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #73 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #73 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (auxMySockAddr, auxPeerSockAddr, auxSendInformational,) = _coconut.data_field_getters(3)  #73 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #73 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('auxMySockAddr', 'auxPeerSockAddr', 'auxSendInformational'))  #73 (line in Coconut source)

defaultAux: Aux = Aux(  #89 (line in Coconut source)
    SockAddrInet(0, 0), SockAddrInet(0, 0), lambda _status, _headers: IO.__pure__(()))  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)

#: type Respond = Response -> [PushPromise] -> IO ()
if TYPE_CHECKING:  #94 (line in Coconut source)
    Respond = _coconut.TypeAliasType("Respond", '_coconut.typing.Callable[[Response, _coconut.typing.Sequence[PushPromise]], IO[Unit]]')  # type: _coconut.typing.TypeAlias  #94 (line in Coconut source)
else:  #94 (line in Coconut source)
    Respond = _coconut_type_alias('Respond', '_coconut.typing.Callable[[Response, _coconut.typing.Sequence[PushPromise]], IO[Unit]]', _coconut.globals())  #94 (line in Coconut source)

#: type Server = Request -> Aux -> (Response -> [PushPromise] -> IO ()) -> IO ()
if TYPE_CHECKING:  #96 (line in Coconut source)
    Server = _coconut.TypeAliasType("Server", '_coconut.typing.Callable[[Request, Aux, Respond], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #96 (line in Coconut source)
else:  #96 (line in Coconut source)
    Server = _coconut_type_alias('Server', '_coconut.typing.Callable[[Request, Aux, Respond], IO[T.Any]]', _coconut.globals())  #96 (line in Coconut source)



# Requests:


@_coconut_tco  #102 (line in Coconut source)
def _field(token: Token, req: Request) -> Maybe[bytes]:  #102 (line in Coconut source)
    return _coconut_tail_call_of(getFieldValue)(  #102 (line in Coconut source)
        token, req.inpObj.inpObjHeaders[1])  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_field)  #102 (line in Coconut source)


@_coconut_tco  #107 (line in Coconut source)
def requestMethod(req: Request) -> Maybe[Method]:  #107 (line in Coconut source)
    """
    requestMethod :: Request -> Maybe Method
    """  #110 (line in Coconut source)
    return _coconut_tail_call_of(_field)(tokenMethod, req)  #111 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestMethod)  #107 (line in Coconut source)


@_coconut_tco  #114 (line in Coconut source)
def requestPath(req: Request) -> Maybe[Path]:  #114 (line in Coconut source)
    """
    requestPath :: Request -> Maybe Path
    """  #117 (line in Coconut source)
    return _coconut_tail_call_of(_field)(tokenPath, req)  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestPath)  #114 (line in Coconut source)


@_coconut_tco  #121 (line in Coconut source)
def requestAuthority(req: Request) -> Maybe[Authority]:  #121 (line in Coconut source)
    """
    requestAuthority :: Request -> Maybe Authority
    """  #124 (line in Coconut source)
    return _coconut_tail_call_of(_field(tokenAuthority, req).__fmap__)(((lambda _coconut_obj: _coconut_obj.decode("utf-8", "replace")) if TYPE_CHECKING else _coconut.operator.methodcaller("decode", "utf-8", "replace")))  #125 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestAuthority)  #121 (line in Coconut source)


@_coconut_tco  #128 (line in Coconut source)
def requestScheme(req: Request) -> Maybe[Scheme]:  #128 (line in Coconut source)
    """
    requestScheme :: Request -> Maybe Scheme
    """  #131 (line in Coconut source)
    return _coconut_tail_call_of(_field)(tokenScheme, req)  #132 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestScheme)  #128 (line in Coconut source)


def requestHeaders(req: Request) -> TokenHeaderTable:  #135 (line in Coconut source)
    """
    requestHeaders :: Request -> TokenHeaderTable
    """  #138 (line in Coconut source)
    return req.inpObj.inpObjHeaders  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestHeaders)  #135 (line in Coconut source)


def requestBodySize(req: Request) -> Maybe[int]:  #142 (line in Coconut source)
    """
    requestBodySize :: Request -> Maybe Int
    -- what content-length says
    """  #146 (line in Coconut source)
    return req.inpObj.inpObjBodySize  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(requestBodySize)  #142 (line in Coconut source)


@_coconut_tco  #150 (line in Coconut source)
def getRequestBodyChunk(req: Request) -> IO[bytes]:  #150 (line in Coconut source)
    """
    getRequestBodyChunk :: Request -> IO ByteString
    -- b"" at the end
    """  #154 (line in Coconut source)
    return _coconut_tail_call_of(req.inpObj.inpObjBody.__fmap__)(_coconut.operator.itemgetter((0)))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestBodyChunk)  #150 (line in Coconut source)


def getRequestBodyChunk_(req: Request) -> IO[(_coconut.typing.Tuple[bytes, bool])]:  #158 (line in Coconut source)
    """
    getRequestBodyChunk' :: Request -> IO (ByteString, Bool)
    -- with whether it's the last
    """  #162 (line in Coconut source)
    return req.inpObj.inpObjBody  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestBodyChunk_)  #158 (line in Coconut source)


@_coconut_tco  #166 (line in Coconut source)
def getRequestTrailers(req: Request) -> IO[Maybe[TokenHeaderTable]]:  #166 (line in Coconut source)
    """
    getRequestTrailers :: Request -> IO (Maybe TokenHeaderTable)
    -- once the body has been read
    """  #170 (line in Coconut source)
    return _coconut_tail_call_of(readIORef)(req.inpObj.inpObjTrailers)  #171 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestTrailers)  #166 (line in Coconut source)


def _response(  #177 (line in Coconut source)
    status: Status,  #178 (line in Coconut source)
    headers: ResponseHeaders,  #179 (line in Coconut source)
    body: OutBody) -> Response:  #180 (line in Coconut source)
    return Response(  #181 (line in Coconut source)
        OutObj(setStatus(status, headers), body))  #182 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #177 (line in Coconut source)


@_coconut_tco  #186 (line in Coconut source)
def responseNoBody(status: Status, headers: ResponseHeaders) -> Response:  #186 (line in Coconut source)
    """
    responseNoBody :: Status -> ResponseHeaders -> Response
    """  #189 (line in Coconut source)
    return _coconut_tail_call_of(_response)(status, headers, OutBodyNone())  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseNoBody)  #186 (line in Coconut source)


@_coconut_tco  #193 (line in Coconut source)
def responseFile(status: Status, headers: ResponseHeaders, spec: FileSpec) -> Response:  #193 (line in Coconut source)
    """
    responseFile :: Status -> ResponseHeaders -> FileSpec -> Response
    """  #196 (line in Coconut source)
    return _coconut_tail_call_of(_response)(status, headers, OutBodyFile(spec))  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseFile)  #193 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def responseBuilder(  #200 (line in Coconut source)
    status: Status,  #201 (line in Coconut source)
    headers: ResponseHeaders,  #202 (line in Coconut source)
    builder: Builder  #203 (line in Coconut source)
    ) -> Response:  #204 (line in Coconut source)
    """
    responseBuilder :: Status -> ResponseHeaders -> Builder -> Response
    """  #207 (line in Coconut source)
    return _coconut_tail_call_of(_response)(status, headers, OutBodyBuilder(builder))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseBuilder)  #200 (line in Coconut source)


@_coconut_tco  #211 (line in Coconut source)
def responseStreaming(  #211 (line in Coconut source)
    status: Status,  #212 (line in Coconut source)
    headers: ResponseHeaders,  #213 (line in Coconut source)
    body: _coconut.typing.Callable[[_coconut.typing.Callable[[Builder], IO[Unit]], IO[Unit]], IO[T.Any]]  #214 (line in Coconut source)
    ) -> Response:  #215 (line in Coconut source)
    """
    responseStreaming :: Status -> ResponseHeaders -> ((Builder -> IO ()) -> IO () -> IO ()) -> Response
    -- the body is given an action that adds to it, and one that sends what was added
    """  #219 (line in Coconut source)
    return _coconut_tail_call_of(_response)(status, headers, OutBodyStreaming(body))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseStreaming)  #211 (line in Coconut source)


@_coconut_tco  #223 (line in Coconut source)
def responseStreamingIface(  #223 (line in Coconut source)
    status: Status,  #224 (line in Coconut source)
    headers: ResponseHeaders,  #225 (line in Coconut source)
    body: _coconut.typing.Callable[[OutBodyIface], IO[T.Any]]  #226 (line in Coconut source)
    ) -> Response:  #227 (line in Coconut source)
    """
    responseStreamingIface :: Status -> ResponseHeaders -> (OutBodyIface -> IO ()) -> Response
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(_response)(status, headers, OutBodyStreamingIface(body))  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseStreamingIface)  #223 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def responseBodySize(res: Response) -> Maybe[int]:  #234 (line in Coconut source)
    """
    responseBodySize :: Response -> Maybe Int
    -- a file's
    """  #238 (line in Coconut source)
    _coconut_where_body_0 = res.outObj.outObjBody  #240 (line in Coconut source)


    if (isinstance)(_coconut_where_body_0, OutBodyFile):  #239 (line in Coconut source)
        return _coconut_tail_call_of(Just)(_coconut_where_body_0.spec.size)  #239 (line in Coconut source)
    return nothing  #239 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseBodySize)  #234 (line in Coconut source)


def setResponseTrailersMaker(res: Response, maker: TrailersMaker) -> Response:  #243 (line in Coconut source)
    """
    setResponseTrailersMaker :: Response -> TrailersMaker -> Response
    """  #246 (line in Coconut source)
    return Response(res.outObj._replace(outObjTrailers=maker))  #247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setResponseTrailersMaker)  #243 (line in Coconut source)


def pushPromise(path: bytes, res: Response, _weight: int) -> PushPromise:  #250 (line in Coconut source)
    """
    pushPromise :: ByteString -> Response -> Int -> PushPromise
    """  #253 (line in Coconut source)
    return PushPromise(path, res)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pushPromise)  #250 (line in Coconut source)


__all__ = [  #257 (line in Coconut source)
    "AnyNextTrailersMaker",  #258 (line in Coconut source)
    "Authority",  #259 (line in Coconut source)
    "Aux",  #260 (line in Coconut source)
    "ByteCount",  #261 (line in Coconut source)
    "defaultAux",  #262 (line in Coconut source)
    "defaultTrailersMaker",  #263 (line in Coconut source)
    "FileOffset",  #264 (line in Coconut source)
    "FileSpec",  #265 (line in Coconut source)
    "getRequestBodyChunk",  #266 (line in Coconut source)
    "getRequestBodyChunk_",  #267 (line in Coconut source)
    "getRequestTrailers",  #268 (line in Coconut source)
    "Method",  #269 (line in Coconut source)
    "NextTrailersMaker",  #270 (line in Coconut source)
    "OutBodyIface",  #271 (line in Coconut source)
    "Path",  #272 (line in Coconut source)
    "pushPromise",  #273 (line in Coconut source)
    "PushPromise",  #274 (line in Coconut source)
    "Request",  #275 (line in Coconut source)
    "requestAuthority",  #276 (line in Coconut source)
    "requestBodySize",  #277 (line in Coconut source)
    "requestHeaders",  #278 (line in Coconut source)
    "requestMethod",  #279 (line in Coconut source)
    "requestPath",  #280 (line in Coconut source)
    "requestScheme",  #281 (line in Coconut source)
    "Respond",  #282 (line in Coconut source)
    "Response",  #283 (line in Coconut source)
    "responseBodySize",  #284 (line in Coconut source)
    "responseBuilder",  #285 (line in Coconut source)
    "responseFile",  #286 (line in Coconut source)
    "responseNoBody",  #287 (line in Coconut source)
    "responseStreaming",  #288 (line in Coconut source)
    "responseStreamingIface",  #289 (line in Coconut source)
    "Scheme",  #290 (line in Coconut source)
    "Server",  #291 (line in Coconut source)
    "setResponseTrailersMaker",  #292 (line in Coconut source)
    "StreamCancelled",  #293 (line in Coconut source)
    "StreamOutOfScope",  #294 (line in Coconut source)
    "StreamPushedFinal",  #295 (line in Coconut source)
    "StreamTerminated",  #296 (line in Coconut source)
    "Trailers",  #297 (line in Coconut source)
    "TrailersMaker"]  #298 (line in Coconut source)
