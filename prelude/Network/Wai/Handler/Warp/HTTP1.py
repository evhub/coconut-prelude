#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5269f263

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../../../prelude-source/Network/Wai/Handler/Warp/HTTP1.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Handler.Warp.HTTP1: requests and responses one after another on a connection.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-4])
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

if TYPE_CHECKING:
    _coconut_recursive_func_0 = None  # type: _coconut.typing.Any


import time as _time  #5 (line in Coconut source)
if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.Control.Exception import SomeAsyncException  #8 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #9 (line in Coconut source)
from prelude.Data.ByteString.Builder import toLazyByteString  #9 (line in Coconut source)
from prelude.Data.List import lookup  #10 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hConnection  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentLength  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hDate  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hServer  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hTransferEncoding  #11 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import badRequest400  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import requestHeaderFieldsTooLarge431  #20 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import decodePathSegments  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import extractPath  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseQuery  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http11  #26 (line in Coconut source)
from prelude.Network.Wai import Application  #27 (line in Coconut source)
from prelude.Network.Wai import ChunkedBody  #27 (line in Coconut source)
from prelude.Network.Wai import FilePart  #27 (line in Coconut source)
from prelude.Network.Wai import KnownLength  #27 (line in Coconut source)
from prelude.Network.Wai import Request  #27 (line in Coconut source)
from prelude.Network.Wai import Response  #27 (line in Coconut source)
from prelude.Network.Wai import ResponseBuilder  #27 (line in Coconut source)
from prelude.Network.Wai import ResponseFile  #27 (line in Coconut source)
from prelude.Network.Wai import ResponseRaw  #27 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #27 (line in Coconut source)
from prelude.Network.Wai import ResponseStream  #27 (line in Coconut source)
from prelude.Network.Wai import SockAddr  #27 (line in Coconut source)
from prelude.Network.Wai import StreamingBody  #27 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #27 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import addHeader  #43 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import answeredFile  #43 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import fileNotFound  #43 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import httpDate  #43 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.File import without  #43 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import InvalidRequest  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import Settings  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import altSvc  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import plainText  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp.Settings import tell  #50 (line in Coconut source)
from prelude.Network.Wai.Internal import _pieces_of  #57 (line in Coconut source)
import prelude.base.http1 as _H  #58 (line in Coconut source)
from prelude.base.io import IO  #59 (line in Coconut source)
from prelude.base.io import unIO  #59 (line in Coconut source)
from prelude.base.types import Just  #60 (line in Coconut source)
from prelude.base.types import Maybe  #60 (line in Coconut source)
from prelude.base.types import Unit  #60 (line in Coconut source)
from prelude.base.types import maybe  #60 (line in Coconut source)
from prelude.base.types import nothing  #60 (line in Coconut source)


# Receiving requests:

_BAD_LINE = _H.HttpError("the first line isn't that of a request")  #65 (line in Coconut source)


def _parse_request_line(line: bytes) -> (_coconut.typing.Tuple[bytes, bytes, HttpVersion]):  #68 (line in Coconut source)
    parts = line.split(b" ")  #69 (line in Coconut source)
    if (  #70 (line in Coconut source)
        len(parts) != 3  #71 (line in Coconut source)
        or not _H._NAME.fullmatch(parts[0])  #72 (line in Coconut source)
        or any((c <= 0x20 or c == 0x7f for c in parts[1]))  #73 (line in Coconut source)
        or not parts[1]):  #74 (line in Coconut source)
        raise _BAD_LINE  #76 (line in Coconut source)
    major, dot, minor = (  #77 (line in Coconut source)
        parts[2].removeprefix(b"HTTP/").partition(b".")  #78 (line in Coconut source)
        if parts[2].startswith(b"HTTP/")  #79 (line in Coconut source)
        else (b"", b"", b""))  #80 (line in Coconut source)
    if not (dot and major == b"1" and minor.isdigit()):  #82 (line in Coconut source)
        raise _BAD_LINE  #83 (line in Coconut source)
    return (parts[0], parts[1], http10 if int(minor) == 0 else http11)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_parse_request_line)  #68 (line in Coconut source)


def _body_pieces(connection: _H.Connection, headers: _coconut.typing.Sequence[Header]) -> (_coconut.typing.Tuple[_coconut.typing.Iterable[bytes], T.Any]):  #87 (line in Coconut source)
    """The pieces of a request's body, and how long it is."""  #88 (line in Coconut source)
    size = _H.content_length(headers)  #89 (line in Coconut source)
    if _H.header_values(b"transfer-encoding", headers):  #90 (line in Coconut source)
        # (with both, two servers could disagree about where the next request starts)
        if size is not None or not _H.is_chunked(headers):  #92 (line in Coconut source)
            raise _H.HttpError("the body's length isn't clear")  #93 (line in Coconut source)
        return (_H.in_chunks(connection), ChunkedBody())  #94 (line in Coconut source)
    return (_H.with_length(connection, size or 0), KnownLength(size or 0))  #95 (line in Coconut source)


#: how HTTP/2's preface starts, as if it were a request
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_body_pieces)  #87 (line in Coconut source)


PREFACE_LINE = b"PRI * HTTP/2.0"  #99 (line in Coconut source)


class StartsHTTP2(Exception):  #102 (line in Coconut source)
    """What was received is the start of HTTP/2, after this line of it."""  #103 (line in Coconut source)


class _Turn():  #106 (line in Coconut source)
    """One request on a connection, and what's happened to it."""  #107 (line in Coconut source)
    __slots__ = (  #108 (line in Coconut source)
        "connection",  #109 (line in Coconut source)
        "settings",  #110 (line in Coconut source)
        "request",  #111 (line in Coconut source)
        "pieces",  #112 (line in Coconut source)
        "started",  #113 (line in Coconut source)
        "keep",  #114 (line in Coconut source)
        "awaits_continue")  #115 (line in Coconut source)

    def __init__(  #118 (line in Coconut source)
        self,  #119 (line in Coconut source)
        connection: _H.Connection,  #120 (line in Coconut source)
        settings: Settings,  #121 (line in Coconut source)
        addr: SockAddr,  #122 (line in Coconut source)
        is_secure: bool,  #123 (line in Coconut source)
        mayUpgrade: bool  #124 (line in Coconut source)
        ) -> None:  #125 (line in Coconut source)
        connection.set_timeout(settings.settingsTimeout)  #126 (line in Coconut source)
        # (an empty line before a request is ignored)
        line = _H.read_line(connection) or _H.read_line(connection)  #128 (line in Coconut source)
        if mayUpgrade and line == PREFACE_LINE:  #129 (line in Coconut source)
            raise StartsHTTP2()  #130 (line in Coconut source)
        method, target, version = _parse_request_line(line)  #131 (line in Coconut source)
        headers = _H.read_headers(connection)  #132 (line in Coconut source)
        pieces, size = _body_pieces(connection, headers)  #133 (line in Coconut source)
        path, question, query = extractPath(target).partition(b"?")  #134 (line in Coconut source)
        options = _H.header_tokens(b"connection", headers)  #135 (line in Coconut source)
        self.connection = connection  # NOQA (a request's state)  #136 (line in Coconut source)
        self.settings = settings  # NOQA (a request's state)  #137 (line in Coconut source)
        self.pieces = iter(pieces)  # NOQA (a request's state)  #138 (line in Coconut source)
        self.started = False  # NOQA (whether there's been a response)  #139 (line in Coconut source)
        self.keep = b"close" not in options and (version == http11 or b"keep-alive" in options)  # NOQA (whether to go on)  #140 (line in Coconut source)
        self.awaits_continue = version == http11 and b"100-continue" in _H.header_tokens(b"expect", headers)  # NOQA (as above)  #141 (line in Coconut source)
        self.request = Request(requestMethod=method, httpVersion=version, rawPathInfo=path, rawQueryString=question + query, requestHeaders=headers, isSecure=is_secure, remoteHost=addr, pathInfo=[] if settings.settingsNoParsePath else decodePathSegments(path), queryString=parseQuery(query), requestBody=IO(self.read_body), requestBodyLength=size, requestSendEarlyHints=lambda hints: IO(lambda: ((__coconut_none_coalesce_0__ if (__coconut_none_coalesce_0__ := self.send_hints(hints)) else () if __coconut_none_coalesce_0__ is None else __coconut_none_coalesce_0__) if TYPE_CHECKING else () if (__coconut_none_coalesce_0__ := self.send_hints(hints)) is None else __coconut_none_coalesce_0__)))  # NOQA (a request's state)  #142 (line in Coconut source)


    def read_body(self) -> bytes:  #157 (line in Coconut source)
        """The next piece of the body, or b"" at the end."""  #158 (line in Coconut source)
        if self.awaits_continue and not self.started:  #159 (line in Coconut source)
            # (the client's waiting to be told whether to send it)
            self.connection.send(b"HTTP/1.1 100 Continue\r\n\r\n")  #161 (line in Coconut source)
        self.awaits_continue = False  # NOQA (it only needs that once)  #162 (line in Coconut source)
        self.connection.set_timeout(self.settings.settingsTimeout)  #163 (line in Coconut source)
        return next(self.pieces, b"")  #164 (line in Coconut source)


    def send(self, data: bytes) -> None:  #166 (line in Coconut source)
        self.connection.set_timeout(self.settings.settingsTimeout)  #167 (line in Coconut source)
        self.connection.send(data)  #168 (line in Coconut source)


    def send_hints(self, hints: ResponseHeaders) -> None:  #170 (line in Coconut source)
        if self.request.httpVersion == http11 and not self.started:  #171 (line in Coconut source)
            self.send(b"HTTP/1.1 103 Early Hints\r\n" + _H.render_headers(hints))  #172 (line in Coconut source)


    @_coconut_tco  #174 (line in Coconut source)
    def skip_body(self) -> bool:  #174 (line in Coconut source)
        """Skip what's left of the body, unless there's too much, returning whether it did."""  #175 (line in Coconut source)
        if self.awaits_continue:  #176 (line in Coconut source)
            return False  #177 (line in Coconut source)
        limit = maybe(float("inf"), ident, self.settings.settingsMaximumBodyFlush)  #178 (line in Coconut source)
        return _coconut_tail_call_of(self._skip)(limit)  #179 (line in Coconut source)


    @_coconut_tco  #181 (line in Coconut source)
    def _skip(self, left: float) -> bool:  #181 (line in Coconut source)
        while True:  #181 (line in Coconut source)
            piece = self.read_body()  #182 (line in Coconut source)
            if not piece:  #185 (line in Coconut source)
                return True  #185 (line in Coconut source)
            if left >= len(piece):  #187 (line in Coconut source)
                _coconut_tre_method_0 = self._skip  #183 (line in Coconut source)
                try:  #183 (line in Coconut source)
                    _coconut_tre_check_0 = _coconut_tre_method_0.__func__ is _coconut_recursive_func_0 and _coconut_tre_method_0.__self__ is self  # type: ignore[attr-defined, union-attr, unused-ignore]  #183 (line in Coconut source)
                except (_coconut.NameError, _coconut.AttributeError):  #186 (line in Coconut source)
                    _coconut_tre_check_0 = False  #186 (line in Coconut source)
                if not TYPE_CHECKING and _coconut_tre_check_0:  #186 (line in Coconut source)
                    (left,) = (left - len(piece),)  #186 (line in Coconut source)
                    continue  #186 (line in Coconut source)
                else:  #186 (line in Coconut source)
                    return _coconut_tail_call_of(_coconut_tre_method_0)(left - len(piece))  #186 (line in Coconut source)
            return False  #187 (line in Coconut source)
            return None  #181 (line in Coconut source)





    if not TYPE_CHECKING:  #181 (line in Coconut source)
        global _coconut_recursive_func_0  #181 (line in Coconut source)
        _coconut_recursive_func_0 = _skip  #181 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #183 (line in Coconut source)

# Sending responses:
def _send_head(turn: _Turn, status: Status, headers: ResponseHeaders) -> None:  #195 (line in Coconut source)
    settings = turn.settings  #196 (line in Coconut source)
    version = turn.request.httpVersion  #197 (line in Coconut source)
    if b"close" in _H.header_tokens(b"connection", headers):  #198 (line in Coconut source)
        turn.keep = False  # NOQA (a request's state)  #199 (line in Coconut source)
    named = (  #200 (line in Coconut source)
        addHeader(hServer, settings.settingsServerName, headers)  #201 (line in Coconut source)
        if settings.settingsServerName  #202 (line in Coconut source)
        else headers)  #203 (line in Coconut source)
    dated = addHeader(hDate, httpDate(_time.time()), named)  #205 (line in Coconut source)
    extras = [*(  #206 (line in Coconut source)
            [(hConnection, b"close" if not turn.keep else b"keep-alive"),]  #208 (line in Coconut source)
            if turn.keep == (version == http10)  #209 (line in Coconut source)
            else []),  #210 (line in Coconut source)
        *altSvc(settings)]  #212 (line in Coconut source)
    rendered = _H.render_headers(  #214 (line in Coconut source)
        [*dated, *(header for header in extras if lookup(header[0], headers) == nothing)])  #215 (line in Coconut source)
    message = bytes((c for c in status.statusMessage if c >= 0x20 and c != 0x7f))  #217 (line in Coconut source)
    turn.started = True  # NOQA (a request's state)  #218 (line in Coconut source)
    turn.send(  #219 (line in Coconut source)
        b"HTTP/%d.%d %03d %b\r\n" % (*version, status.statusCode, message) + rendered)  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_head)  #195 (line in Coconut source)


def _has_body(turn: _Turn, status: Status) -> bool:  #224 (line in Coconut source)
    return (turn.request.requestMethod != b"HEAD"  #225 (line in Coconut source)
        and status.statusCode >= 200  #226 (line in Coconut source)
        and status.statusCode not in (204, 304))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_has_body)  #224 (line in Coconut source)


def _allows_length(status: Status) -> bool:  #231 (line in Coconut source)
    return (status.statusCode >= 200 and status.statusCode != 204)  #232 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_allows_length)  #231 (line in Coconut source)


if TYPE_CHECKING:  #236 (line in Coconut source)
    def _send_response(turn: _Turn, res: Response) -> None:  #236 (line in Coconut source)
        """Send a response."""  #236 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #236 (line in Coconut source)
            if _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseBuilder, 3)[0] or ResponseBuilder) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseStream, 3)[0] or ResponseStream) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseFile, 4)[0] or ResponseFile) or _coconut.isinstance(res, _coconut.unhandled_data_type(ResponseRaw, 2)[0] or ResponseRaw):  #236 (line in Coconut source)
                pass  #236 (line in Coconut source)
            else:  #236 (line in Coconut source)
                _coconut.match_must_be_total(res)  #236 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #239 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #261 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #263 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, ResponseRaw, 'ResponseRaw', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder):  #239 (line in Coconut source)
            _coconut_case_status_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[0]  #239 (line in Coconut source)
            _coconut_case_headers_0 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[1]  #239 (line in Coconut source)
            builder = _coconut.data_fields_tuple(_coconut.fields_of(ResponseBuilder)(res))[2]  #239 (line in Coconut source)
            _coconut_case_body_0 = toLazyByteString(builder)  #240 (line in Coconut source)
            framed = without((hTransferEncoding,), _coconut_case_headers_0)  #241 (line in Coconut source)
            # (without a body, as for a HEAD, the application can say how long it would have been)
            if _has_body(turn, _coconut_case_status_0):  #243 (line in Coconut source)
                _send_head(  #244 (line in Coconut source)
                    turn,  #245 (line in Coconut source)
                    _coconut_case_status_0, [  #246 (line in Coconut source)
                        *without((hContentLength,), framed),  #248 (line in Coconut source)
                        (hContentLength, b"%d" % len(_coconut_case_body_0))])  #249 (line in Coconut source)
                turn.send(_coconut_case_body_0)  #252 (line in Coconut source)
            else:  #253 (line in Coconut source)
                _send_head(  #254 (line in Coconut source)
                    turn,  #255 (line in Coconut source)
                    _coconut_case_status_0,  #256 (line in Coconut source)
                    addHeader(hContentLength, b"%d" % len(_coconut_case_body_0), framed) if _allows_length(  #257 (line in Coconut source)
                    _coconut_case_status_0) else framed)  #259 (line in Coconut source)

            return None  #239 (line in Coconut source)
        if _coconut.isinstance(res, ResponseStream):  #261 (line in Coconut source)
            _coconut_case_status_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[0]  #261 (line in Coconut source)
            _coconut_case_headers_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[1]  #261 (line in Coconut source)
            _coconut_case_body_1 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseStream)(res))[2]  #261 (line in Coconut source)
            _send_stream(turn, _coconut_case_status_1, without((hTransferEncoding,), _coconut_case_headers_1), _coconut_case_body_1)  #262 (line in Coconut source)
            return None  #261 (line in Coconut source)
        if _coconut.isinstance(res, ResponseFile):  #263 (line in Coconut source)
            _coconut_case_status_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[0]  #263 (line in Coconut source)
            _coconut_case_headers_2 = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[1]  #263 (line in Coconut source)
            path = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[2]  #263 (line in Coconut source)
            part = _coconut.data_fields_tuple(_coconut.fields_of(ResponseFile)(res))[3]  #263 (line in Coconut source)
            _send_file(turn, _coconut_case_status_2, _coconut_case_headers_2, path, part)  #264 (line in Coconut source)
            return None  #263 (line in Coconut source)
        if _coconut.isinstance(res, ResponseRaw):  #265 (line in Coconut source)
            raw = _coconut.data_fields_tuple(_coconut.fields_of(ResponseRaw)(res))[0]  #265 (line in Coconut source)
            turn.started = True  # NOQA (a request's state)  #266 (line in Coconut source)
            turn.keep = False  # NOQA (a request's state)  #267 (line in Coconut source)
            turn.connection.set_timeout(None)  #268 (line in Coconut source)
            received = (iter)(_H.until_closed(turn.connection))  #269 (line in Coconut source)
            unIO(  #270 (line in Coconut source)
                raw(  #271 (line in Coconut source)
                    IO(lambda: next(received, b"")),  #272 (line in Coconut source)
                    lambda data: IO(lambda: ((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := turn.connection.send(data)) else () if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else () if (__coconut_none_coalesce_1__ := turn.connection.send(data)) is None else __coconut_none_coalesce_1__))))  #273 (line in Coconut source)


            return None  #265 (line in Coconut source)
        raise _coconut.NotImplementedError  #236 (line in Coconut source)
else:  #236 (line in Coconut source)
    @_coconut_match_params('2 turn, res', {"turn": '_Turn', "res": 'Response', "return": 'None'})  #236 (line in Coconut source)
    def _send_response(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #236 (line in Coconut source)
        """Send a response."""  #236 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #236 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #236 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #236 (line in Coconut source)
        if not _coconut_match_check_0:  #239 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #239 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #239 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1]  #239 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ResponseBuilder if TYPE_CHECKING or _coconut_type(ResponseBuilder) is _coconut_type else _coconut_checkable(ResponseBuilder)):  #239 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3)  # type: _coconut_matched_fields  #239 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #239 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_1[0]  #239 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_1[1]  #239 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_1[2]  #239 (line in Coconut source)
                        if not _coconut_match_kwargs:  #239 (line in Coconut source)
                            _coconut_match_check_0 = True  #239 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_1 is None:  #239 (line in Coconut source)
                        _coconut_match_check_0 = None  #239 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_0, ResponseBuilder, 'ResponseBuilder', 3, ())  #239 (line in Coconut source)
            if _coconut_match_check_0:  #239 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #239 (line in Coconut source)
                status = _coconut_match_set_name_status  #239 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #239 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #239 (line in Coconut source)

                body = toLazyByteString(builder)  #240 (line in Coconut source)
                framed = without((hTransferEncoding,), headers)  #241 (line in Coconut source)

                if _has_body(turn, status):  #243 (line in Coconut source)
                    _send_head(  #244 (line in Coconut source)
                        turn,  #245 (line in Coconut source)
                        status, [  #246 (line in Coconut source)
                            *without((hContentLength,), framed),  #248 (line in Coconut source)
                            (hContentLength, b"%d" % len(body))])  #249 (line in Coconut source)
                    turn.send(body)  #252 (line in Coconut source)
                else:  #253 (line in Coconut source)
                    _send_head(  #254 (line in Coconut source)
                        turn,  #255 (line in Coconut source)
                        status,  #256 (line in Coconut source)
                        addHeader(hContentLength, b"%d" % len(body), framed) if _allows_length(  #257 (line in Coconut source)
                            status  #258 (line in Coconut source)
                        ) else framed)  #259 (line in Coconut source)

        if not _coconut_match_check_0:  #261 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #261 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #261 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[1]  #261 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ResponseStream if TYPE_CHECKING or _coconut_type(ResponseStream) is _coconut_type else _coconut_checkable(ResponseStream)):  #261 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_fields(_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3)  # type: _coconut_matched_fields  #261 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #261 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_3[0]  #261 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_3[1]  #261 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_3[2]  #261 (line in Coconut source)
                        if not _coconut_match_kwargs:  #261 (line in Coconut source)
                            _coconut_match_check_0 = True  #261 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_3 is None:  #261 (line in Coconut source)
                        _coconut_match_check_0 = None  #261 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_2, ResponseStream, 'ResponseStream', 3, ())  #261 (line in Coconut source)
            if _coconut_match_check_0:  #261 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #261 (line in Coconut source)
                status = _coconut_match_set_name_status  #261 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #261 (line in Coconut source)
                body = _coconut_match_set_name_body  #261 (line in Coconut source)

                _send_stream(turn, status, without((hTransferEncoding,), headers), body)  #262 (line in Coconut source)

        if not _coconut_match_check_0:  #263 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #263 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[1]  #263 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ResponseFile if TYPE_CHECKING or _coconut_type(ResponseFile) is _coconut_type else _coconut_checkable(ResponseFile)):  #263 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_fields(_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4)  # type: _coconut_matched_fields  #263 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #263 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_5[0]  #263 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_5[1]  #263 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_5[2]  #263 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_5[3]  #263 (line in Coconut source)
                        if not _coconut_match_kwargs:  #263 (line in Coconut source)
                            _coconut_match_check_0 = True  #263 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_5 is None:  #263 (line in Coconut source)
                        _coconut_match_check_0 = None  #263 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_4, ResponseFile, 'ResponseFile', 4, ())  #263 (line in Coconut source)
            if _coconut_match_check_0:  #263 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #263 (line in Coconut source)
                status = _coconut_match_set_name_status  #263 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #263 (line in Coconut source)
                path = _coconut_match_set_name_path  #263 (line in Coconut source)
                part = _coconut_match_set_name_part  #263 (line in Coconut source)

                _send_file(turn, status, headers, path, part)  #264 (line in Coconut source)

        if not _coconut_match_check_0:  #265 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("turn" not in _coconut_match_kwargs):  #265 (line in Coconut source)
                _coconut_match_set_name_turn = _coconut_match_args[0]  #265 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #265 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResponseRaw if TYPE_CHECKING or _coconut_type(ResponseRaw) is _coconut_type else _coconut_checkable(ResponseRaw)):  #265 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_fields(_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2)  # type: _coconut_matched_fields  #265 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #265 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_7[0]  #265 (line in Coconut source)
                        if not _coconut_match_kwargs:  #265 (line in Coconut source)
                            _coconut_match_check_0 = True  #265 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_7 is None:  #265 (line in Coconut source)
                        _coconut_match_check_0 = None  #265 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2, ())  #265 (line in Coconut source)
            if _coconut_match_check_0:  #265 (line in Coconut source)
                turn = _coconut_match_set_name_turn  #265 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #265 (line in Coconut source)

                turn.started = True  # NOQA (a request's state)  #266 (line in Coconut source)
                turn.keep = False  # NOQA (a request's state)  #267 (line in Coconut source)
                turn.connection.set_timeout(None)  #268 (line in Coconut source)
                received = (iter)(_H.until_closed(turn.connection))  #269 (line in Coconut source)
                unIO(  #270 (line in Coconut source)
                    raw(  #271 (line in Coconut source)
                        IO(lambda: next(received, b"")),  #272 (line in Coconut source)
                        lambda data: IO(lambda: ((__coconut_none_coalesce_1__ if (__coconut_none_coalesce_1__ := turn.connection.send(data)) else () if __coconut_none_coalesce_1__ is None else __coconut_none_coalesce_1__) if TYPE_CHECKING else () if (__coconut_none_coalesce_1__ := turn.connection.send(data)) is None else __coconut_none_coalesce_1__))))  #273 (line in Coconut source)



        if not _coconut_match_check_0:  #236 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _send_response', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #236 (line in Coconut source)




@_coconut_tco  #278 (line in Coconut source)
def _send_stream(  #278 (line in Coconut source)
    turn: _Turn,  #279 (line in Coconut source)
    status: Status,  #280 (line in Coconut source)
    headers: ResponseHeaders,  #281 (line in Coconut source)
    body: StreamingBody  #282 (line in Coconut source)
    ) -> None:  #283 (line in Coconut source)
    has_length = lookup(hContentLength, headers) != nothing  #284 (line in Coconut source)
    chunked = not has_length and turn.request.httpVersion == http11  #285 (line in Coconut source)
    if not has_length and not chunked:  #286 (line in Coconut source)
        # (the only way for HTTP/1.0 to say where it ends)
        turn.keep = False  # NOQA (a request's state)  #288 (line in Coconut source)
    if not _has_body(turn, status):  #289 (line in Coconut source)
        return _coconut_tail_call_of(_send_head)(turn, status, headers)  #290 (line in Coconut source)
    _send_head(  #291 (line in Coconut source)
        turn, status, [*headers, (hTransferEncoding, b"chunked")] if chunked else headers)  #292 (line in Coconut source)
    framed = _H.as_chunk if chunked else ident  #294 (line in Coconut source)

    @_coconut_tco  #296 (line in Coconut source)
    def write(data: _coconut.typing.Union[Builder, bytes]) -> IO[Unit]:  #296 (line in Coconut source)
        return _coconut_tail_call_of(IO)(lambda: (() if  #297 (line in Coconut source)
            (__coconut_none_coalesce_2__ := turn.send(  #298 (line in Coconut source)
                framed(data if (_coconut.isinstance)(data, bytes) else toLazyByteString(data)))) is None else __coconut_none_coalesce_2__))  #299 (line in Coconut source)

    # (everything's sent as soon as it's written)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(write, None, lambda: {"_coconut": lambda: _coconut, "Builder": lambda: Builder, "bytes": lambda: bytes, "IO": lambda: IO, "Unit": lambda: Unit})  #296 (line in Coconut source)


    unIO(body(write, IO.__pure__(())))  #304 (line in Coconut source)
    if chunked:  #305 (line in Coconut source)
        turn.send(_H.LAST_CHUNK)  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_stream)  #278 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _send_file(  #309 (line in Coconut source)
    turn: _Turn,  #310 (line in Coconut source)
    status: Status,  #311 (line in Coconut source)
    headers: ResponseHeaders,  #312 (line in Coconut source)
    path: str,  #313 (line in Coconut source)
    part: Maybe[FilePart]  #314 (line in Coconut source)
    ) -> None:  #315 (line in Coconut source)
    answer = answeredFile(turn.request, status, headers, path, part)  #316 (line in Coconut source)
    if answer is None:  #317 (line in Coconut source)
        return _coconut_tail_call_of(_send_response)(turn, fileNotFound)  #318 (line in Coconut source)
    answered, given, chosen = answer  #319 (line in Coconut source)
    _send_head(turn, answered, given)  #320 (line in Coconut source)
    if chosen is not None and _has_body(turn, answered):  #321 (line in Coconut source)
        (  #322 (line in Coconut source)
            (consume)(  #325 (line in Coconut source)
            (map)(turn.send,  #324 (line in Coconut source)
            _pieces_of(path, Just(chosen)))))  #323 (line in Coconut source)


# One request:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send_file)  #309 (line in Coconut source)


@_coconut_tco  #332 (line in Coconut source)
def _respond(turn: _Turn, res: Response) -> ResponseReceived:  #332 (line in Coconut source)
    if turn.started:  #333 (line in Coconut source)
        raise RuntimeError("the application responded more than once")  #334 (line in Coconut source)
    _send_response(turn, res)  #335 (line in Coconut source)
    size = (  #336 (line in Coconut source)
        (maybe)(nothing, lambda part: Just(part.filePartByteCount), res.part) if  #337 (line in Coconut source)
        (isinstance)(res, ResponseFile)  #338 (line in Coconut source)
        else nothing)  #339 (line in Coconut source)
    unIO(turn.settings.settingsLogger(turn.request, responseStatus(res), size))  #341 (line in Coconut source)
    return _coconut_tail_call_of(ResponseReceived)()  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_respond)  #332 (line in Coconut source)


def _refuse(connection: _H.Connection, settings: Settings, err: _H.HttpError) -> None:  #345 (line in Coconut source)
    """Say that what was received isn't a request."""  #346 (line in Coconut source)
    too_large = (isinstance)(err, (_H.LineTooLong, _H.TooManyHeaders))  #347 (line in Coconut source)
    exc = InvalidRequest(str(err) or type(err).__name__)  #348 (line in Coconut source)
    tell(settings, nothing, exc)  #349 (line in Coconut source)
    status, reason = (  #350 (line in Coconut source)
        (requestHeaderFieldsTooLarge431, b"Request Header Fields Too Large")  #351 (line in Coconut source)
        if too_large  #352 (line in Coconut source)
        else (badRequest400, b"Bad Request"))  #353 (line in Coconut source)
    head = b"HTTP/1.1 %d %b\r\n" % (status.statusCode, status.statusMessage)  #355 (line in Coconut source)
    connection.set_timeout(settings.settingsTimeout)  #356 (line in Coconut source)
    connection.send(  #357 (line in Coconut source)
        head  #358 (line in Coconut source)
        + _H.render_headers([  #359 (line in Coconut source)
                *plainText,  #361 (line in Coconut source)
                (hContentLength, b"%d" % len(reason)),  #362 (line in Coconut source)
                (hConnection, b"close")])  #363 (line in Coconut source)
        + reason)  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_refuse)  #345 (line in Coconut source)


def _answer(turn: _Turn, app: Application) -> None:  #370 (line in Coconut source)
    """Run the application on a request, dealing with whatever goes wrong."""  #371 (line in Coconut source)
    settings = turn.settings  #372 (line in Coconut source)
    try:  #373 (line in Coconut source)
        unIO(app(turn.request, lambda res: IO(lambda: _respond(turn, res))))  #374 (line in Coconut source)
        if not turn.started:  #375 (line in Coconut source)
            raise RuntimeError("the application didn't respond")  #376 (line in Coconut source)
    except SomeAsyncException:  #377 (line in Coconut source)
        raise  #378 (line in Coconut source)
    except Exception as exc:  #379 (line in Coconut source)
        tell(settings, Just(turn.request), exc)  #380 (line in Coconut source)
        if turn.started:  #381 (line in Coconut source)
            # (it's too late to say so, except by ending early)
            turn.keep = False  # NOQA (a request's state)  #383 (line in Coconut source)
        else:  #384 (line in Coconut source)
            _send_response(turn, settings.settingsOnExceptionResponse(exc))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #370 (line in Coconut source)


@_coconut_tco  #388 (line in Coconut source)
def serveOne(  #388 (line in Coconut source)
    connection: _H.Connection,  #389 (line in Coconut source)
    settings: Settings,  #390 (line in Coconut source)
    app: Application,  #391 (line in Coconut source)
    addr: SockAddr,  #392 (line in Coconut source)
    is_secure: bool,  #393 (line in Coconut source)
    mayUpgrade: bool  #394 (line in Coconut source)
    ) -> bool:  #395 (line in Coconut source)
    """
    Deal with a request, returning whether there can be another. If it's the
    first, it may be HTTP/2's preface, which is a StartsHTTP2.
    """  #399 (line in Coconut source)
    try:  #400 (line in Coconut source)
        turn = _Turn(connection, settings, addr, is_secure, mayUpgrade)  #401 (line in Coconut source)
    except _H.ClosedEarly:  #402 (line in Coconut source)
        return False  #403 (line in Coconut source)
    except _H.HttpError as err:  #404 (line in Coconut source)
        _refuse(connection, settings, err)  #405 (line in Coconut source)
        return False  #406 (line in Coconut source)
    _answer(turn, app)  #407 (line in Coconut source)
    if TYPE_CHECKING:  #408 (line in Coconut source)
        return turn.keep and turn.skip_body()  #408 (line in Coconut source)
    else:  #408 (line in Coconut source)
        _coconut_tail_operand_0 = turn.keep  #408 (line in Coconut source)
        if not _coconut_tail_operand_0:  #408 (line in Coconut source)
            return _coconut_tail_operand_0  #408 (line in Coconut source)
        return _coconut_tail_call_of(turn.skip_body)()  #408 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(serveOne)  #388 (line in Coconut source)


__all__ = [  #411 (line in Coconut source)
    "PREFACE_LINE",  #412 (line in Coconut source)
    "serveOne",  #413 (line in Coconut source)
    "StartsHTTP2"]  #414 (line in Coconut source)
