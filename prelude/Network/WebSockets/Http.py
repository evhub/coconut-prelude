#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x817cb19a

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Network/WebSockets/Http.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.WebSockets.Http: the request and the response that a WebSocket starts with.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



import re as _re  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.types import Just  #8 (line in Coconut source)
from prelude.base.types import Maybe  #8 (line in Coconut source)
from prelude.base.types import maybe  #8 (line in Coconut source)
import prelude.base.http1 as _H  #9 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #10 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #10 (line in Coconut source)
from prelude.Data.List import lookup  #11 (line in Coconut source)
from prelude.Network.WebSockets.Types import ConnectionClosed  #12 (line in Coconut source)
from prelude.Network.WebSockets.Types import ParseException  #12 (line in Coconut source)


#: type Headers = [(CI ByteString, ByteString)]
if TYPE_CHECKING:  #16 (line in Coconut source)
    Headers = _coconut.TypeAliasType("Headers", '_coconut.typing.Sequence[(_coconut.typing.Tuple[CI[bytes], bytes])]')  # type: _coconut.typing.TypeAlias  #16 (line in Coconut source)
else:  #16 (line in Coconut source)
    Headers = _coconut_type_alias('Headers', '_coconut.typing.Sequence[(_coconut.typing.Tuple[CI[bytes], bytes])]', _coconut.globals())  #16 (line in Coconut source)



class RequestHead(_coconut.NamedTuple("RequestHead", [("requestPath", 'bytes'), ("requestHeaders", 'Headers'), ("requestSecure", 'bool')])):  #19 (line in Coconut source)
    """
    data RequestHead = RequestHead {requestPath :: ByteString, requestHeaders :: Headers, requestSecure :: Bool}
    """  #22 (line in Coconut source)


    __slots__ = ()  #19 (line in Coconut source)
    _coconut_is_data = True  #19 (line in Coconut source)
    __match_args__ = ('requestPath', 'requestHeaders', 'requestSecure')  #19 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #19 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #19 (line in Coconut source)
    def __eq__(self, other):  #19 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #19 (line in Coconut source)
    def __hash__(self):  #19 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #19 (line in Coconut source)
    if not TYPE_CHECKING:  #19 (line in Coconut source)
        requestPath: bytes  #19 (line in Coconut source)
        requestHeaders: Headers  #19 (line in Coconut source)
        requestSecure: bool  #19 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #19 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #19 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #19 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #19 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #19 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestPath, requestHeaders, requestSecure,) = _coconut.data_field_getters(3)  #19 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #19 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestPath', 'requestHeaders', 'requestSecure'))  #19 (line in Coconut source)

class Request(_coconut.NamedTuple("Request", [("head", 'RequestHead'), ("body", 'bytes')])):  #25 (line in Coconut source)
    """
    data Request = Request RequestHead ByteString
    """  #28 (line in Coconut source)


    __slots__ = ()  #25 (line in Coconut source)
    _coconut_is_data = True  #25 (line in Coconut source)
    __match_args__ = ('head', 'body')  #25 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #25 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #25 (line in Coconut source)
    def __eq__(self, other):  #25 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #25 (line in Coconut source)
    def __hash__(self):  #25 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #25 (line in Coconut source)
    if not TYPE_CHECKING:  #25 (line in Coconut source)
        head: RequestHead  #25 (line in Coconut source)
        body: bytes  #25 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #25 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #25 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #25 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #25 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #25 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, body,) = _coconut.data_field_getters(2)  #25 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #25 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'body'))  #25 (line in Coconut source)

class ResponseHead(_coconut.NamedTuple("ResponseHead", [("responseCode", 'int'), ("responseMessage", 'bytes'), ("responseHeaders", 'Headers')])):  #31 (line in Coconut source)
    """
    data ResponseHead = ResponseHead {responseCode :: Int, responseMessage :: ByteString, responseHeaders :: Headers}
    """  #34 (line in Coconut source)


    __slots__ = ()  #31 (line in Coconut source)
    _coconut_is_data = True  #31 (line in Coconut source)
    __match_args__ = ('responseCode', 'responseMessage', 'responseHeaders')  #31 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #31 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #31 (line in Coconut source)
    def __eq__(self, other):  #31 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #31 (line in Coconut source)
    def __hash__(self):  #31 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #31 (line in Coconut source)
    if not TYPE_CHECKING:  #31 (line in Coconut source)
        responseCode: int  #31 (line in Coconut source)
        responseMessage: bytes  #31 (line in Coconut source)
        responseHeaders: Headers  #31 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #31 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #31 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #31 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #31 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #31 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (responseCode, responseMessage, responseHeaders,) = _coconut.data_field_getters(3)  #31 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #31 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('responseCode', 'responseMessage', 'responseHeaders'))  #31 (line in Coconut source)

class Response(_coconut.NamedTuple("Response", [("head", 'ResponseHead'), ("body", 'bytes')])):  #37 (line in Coconut source)
    """
    data Response = Response ResponseHead ByteString
    """  #40 (line in Coconut source)


    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('head', 'body')  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        head: ResponseHead  #37 (line in Coconut source)
        body: bytes  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (head, body,) = _coconut.data_field_getters(2)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('head', 'body'))  #37 (line in Coconut source)

class HandshakeException(Exception):  #43 (line in Coconut source)
    """
    data HandshakeException
        = NotSupported
        | MalformedRequest RequestHead String
        | MalformedResponse ResponseHead String
        | RequestRejected RequestHead ResponseHead
        | ConnectionTimeout
        | OtherHandshakeException String
    -- the connection couldn't start; catch this for any of them
    """  #53 (line in Coconut source)


class NotSupported(HandshakeException):  #56 (line in Coconut source)
    """The request is for another version of the protocol."""  #57 (line in Coconut source)


class MalformedRequest(HandshakeException):  #60 (line in Coconut source)
    """The request (the first argument) isn't one for a WebSocket, for the reason that's the second."""  #61 (line in Coconut source)


class MalformedResponse(HandshakeException):  #64 (line in Coconut source)
    """The response (the first argument) isn't from a WebSocket server, for the reason that's the second."""  #65 (line in Coconut source)


class RequestRejected(HandshakeException):  #68 (line in Coconut source)
    """The server refused the request (the first argument) with a response (the second)."""  #69 (line in Coconut source)


class ConnectionTimeout(HandshakeException):  #72 (line in Coconut source)
    """The server didn't answer."""  #73 (line in Coconut source)


class OtherHandshakeException(HandshakeException):  #76 (line in Coconut source)
    """Something else went wrong."""  #77 (line in Coconut source)


# Writing:


def encodeRequestHead(head: RequestHead) -> bytes:  #83 (line in Coconut source)
    """
    encodeRequestHead :: RequestHead -> Builder
    """  #86 (line in Coconut source)
    return (  #87 (line in Coconut source)
        b"GET "  #88 (line in Coconut source)
        + head.requestPath  #89 (line in Coconut source)
        + b" HTTP/1.1\r\n"  #90 (line in Coconut source)
        + _H.render_headers(head.requestHeaders))  #91 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRequestHead)  #83 (line in Coconut source)


def encodeRequest(request: Request) -> bytes:  #95 (line in Coconut source)
    """
    encodeRequest :: Request -> Builder
    """  #98 (line in Coconut source)
    return encodeRequestHead(request.head) + request.body  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeRequest)  #95 (line in Coconut source)


def encodeResponseHead(head: ResponseHead) -> bytes:  #102 (line in Coconut source)
    """
    encodeResponseHead :: ResponseHead -> Builder
    """  #105 (line in Coconut source)
    return (  #106 (line in Coconut source)
        b"HTTP/1.1 %d %b\r\n" % (head.responseCode, head.responseMessage)  #107 (line in Coconut source)
        + _H.render_headers(head.responseHeaders))  #108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeResponseHead)  #102 (line in Coconut source)


def encodeResponse(response: Response) -> bytes:  #112 (line in Coconut source)
    """
    encodeResponse :: Response -> Builder
    """  #115 (line in Coconut source)
    return encodeResponseHead(response.head) + response.body  #116 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(encodeResponse)  #112 (line in Coconut source)


def response101(headers: Headers, body: bytes) -> Response:  #119 (line in Coconut source)
    """
    response101 :: Headers -> ByteString -> Response
    """  #122 (line in Coconut source)
    return Response(  #123 (line in Coconut source)
        ResponseHead(  #124 (line in Coconut source)
            101,  #125 (line in Coconut source)
            b"WebSocket Protocol Handshake",  #126 (line in Coconut source)
            [(mk(b"Upgrade"), b"websocket"), (mk(b"Connection"), b"Upgrade"), *headers]),  #127 (line in Coconut source)
        body)  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(response101)  #119 (line in Coconut source)


def response400(headers: Headers, body: bytes) -> Response:  #133 (line in Coconut source)
    """
    response400 :: Headers -> ByteString -> Response
    """  #136 (line in Coconut source)
    return Response(ResponseHead(400, b"Bad Request", headers), body)  #137 (line in Coconut source)


# Reading, from anything with a reader:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(response400)  #133 (line in Coconut source)


_REQUEST_LINE = _re.compile(br"GET ([^ ]+) HTTP/1\.1")  #143 (line in Coconut source)
_STATUS_LINE = _re.compile(br"HTTP/1\.1 ([0-9]{3})(?: (.*))?")  #144 (line in Coconut source)


def _head_lines(source: T.Any) -> (_coconut.typing.Tuple[bytes, Headers]):  #147 (line in Coconut source)
    """The first line, and the headers."""  #148 (line in Coconut source)
    try:  #149 (line in Coconut source)
        return (_H.read_line(source), _H.read_headers(source))  #150 (line in Coconut source)
    except _H.ClosedEarly:  #151 (line in Coconut source)
        raise ConnectionClosed() from None  #152 (line in Coconut source)
    except _H.HttpError as err:  #153 (line in Coconut source)
        raise ParseException(  #154 (line in Coconut source)
            f"the headers aren't HTTP's: {type(err).__name__}: {err}"  #155 (line in Coconut source)
            ) from None  #156 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_head_lines)  #147 (line in Coconut source)


def _read_request_head(source: T.Any, secure: bool) -> RequestHead:  #159 (line in Coconut source)
    line, headers = _head_lines(source)  #160 (line in Coconut source)
    found = _REQUEST_LINE.fullmatch(line)  #161 (line in Coconut source)
    if not found:  #162 (line in Coconut source)
        raise ParseException(f"not a request for a WebSocket: {line!r}")  #163 (line in Coconut source)
    return RequestHead(found.group(1), headers, secure)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_request_head)  #159 (line in Coconut source)


def _read_response_head(source: T.Any) -> ResponseHead:  #167 (line in Coconut source)
    line, headers = _head_lines(source)  #168 (line in Coconut source)
    found = _STATUS_LINE.fullmatch(line)  #169 (line in Coconut source)
    if not found:  #170 (line in Coconut source)
        raise ParseException(f"not a response: {line!r}")  #171 (line in Coconut source)
    return ResponseHead(int(found.group(1)), found.group(2) or b"", headers)  #172 (line in Coconut source)


# Headers:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_response_head)  #167 (line in Coconut source)


def getRequestHeader(head: RequestHead, name: CI[bytes]) -> bytes:  #178 (line in Coconut source)
    """
    getRequestHeader :: RequestHead -> CI ByteString -> Either HandshakeException ByteString
    -- raises a MalformedRequest if there isn't one, instead of returning it
    """  #182 (line in Coconut source)
    _coconut_case_match_to_0 = lookup(name, head.requestHeaders)  #183 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #184 (line in Coconut source)
    if TYPE_CHECKING:  #184 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #184 (line in Coconut source)
        value = _coconut_sentinel  #184 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Just):  #184 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #184 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #184 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_0[0]  #184 (line in Coconut source)
            _coconut_case_match_check_0 = True  #184 (line in Coconut source)
    if _coconut_case_match_check_0:  #184 (line in Coconut source)
        value = _coconut_match_set_name_value  #184 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #184 (line in Coconut source)
        return value  #185 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #186 (line in Coconut source)
        raise MalformedRequest(  #187 (line in Coconut source)
            head, f"Header missing: {name.original.decode('latin-1')}")  #188 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestHeader)  #178 (line in Coconut source)


def getResponseHeader(head: ResponseHead, name: CI[bytes]) -> bytes:  #192 (line in Coconut source)
    """
    getResponseHeader :: ResponseHead -> CI ByteString -> Either HandshakeException ByteString
    -- raises a MalformedResponse if there isn't one, instead of returning it
    """  #196 (line in Coconut source)
    _coconut_case_match_to_1 = lookup(name, head.responseHeaders)  #197 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #198 (line in Coconut source)
    if TYPE_CHECKING:  #198 (line in Coconut source)
        _coconut_match_set_name_value = _coconut_sentinel  #198 (line in Coconut source)
        value = _coconut_sentinel  #198 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just):  #198 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #198 (line in Coconut source)
        if _coconut_match_temp_1 is not None:  #198 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_1[0]  #198 (line in Coconut source)
            _coconut_case_match_check_1 = True  #198 (line in Coconut source)
    if _coconut_case_match_check_1:  #198 (line in Coconut source)
        value = _coconut_match_set_name_value  #198 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #198 (line in Coconut source)
        return value  #199 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #200 (line in Coconut source)
        raise MalformedResponse(  #201 (line in Coconut source)
            head, f"Header missing: {name.original.decode('latin-1')}")  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseHeader)  #192 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def getRequestSecWebSocketVersion(head: RequestHead) -> Maybe[bytes]:  #206 (line in Coconut source)
    """
    getRequestSecWebSocketVersion :: RequestHead -> Maybe ByteString
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(lookup)(mk(b"Sec-WebSocket-Version"), head.requestHeaders)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestSecWebSocketVersion)  #206 (line in Coconut source)


@_coconut_tco  #213 (line in Coconut source)
def getRequestSubprotocols(head: RequestHead) -> T.List[bytes]:  #213 (line in Coconut source)
    """
    getRequestSubprotocols :: RequestHead -> [ByteString]
    -- the protocols that the client would like to use over the WebSocket,
    --  best first; the one that's chosen goes in an AcceptRequest
    """  #218 (line in Coconut source)
    _coconut_where_asked_0 = lookup(mk(b"Sec-WebSocket-Protocol"), head.requestHeaders)  #222 (line in Coconut source)


    return _coconut_tail_call_of(maybe)(  #219 (line in Coconut source)
        [], lambda names: [name for name in _re.split(br"[, ]", names) if name], _coconut_where_asked_0)  #220 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestSubprotocols)  #213 (line in Coconut source)


__all__ = [  #225 (line in Coconut source)
    "RequestHead",  #226 (line in Coconut source)
    "Request",  #227 (line in Coconut source)
    "ResponseHead",  #228 (line in Coconut source)
    "Response",  #229 (line in Coconut source)
    "HandshakeException",  #230 (line in Coconut source)
    "NotSupported",  #231 (line in Coconut source)
    "MalformedRequest",  #232 (line in Coconut source)
    "MalformedResponse",  #233 (line in Coconut source)
    "RequestRejected",  #234 (line in Coconut source)
    "ConnectionTimeout",  #235 (line in Coconut source)
    "OtherHandshakeException",  #236 (line in Coconut source)
    "encodeRequestHead",  #237 (line in Coconut source)
    "encodeRequest",  #238 (line in Coconut source)
    "encodeResponseHead",  #239 (line in Coconut source)
    "encodeResponse",  #240 (line in Coconut source)
    "response101",  #241 (line in Coconut source)
    "response400",  #242 (line in Coconut source)
    "getRequestHeader",  #243 (line in Coconut source)
    "getResponseHeader",  #244 (line in Coconut source)
    "getRequestSecWebSocketVersion",  #245 (line in Coconut source)
    "getRequestSubprotocols",  #246 (line in Coconut source)
    "Headers"]  #247 (line in Coconut source)
