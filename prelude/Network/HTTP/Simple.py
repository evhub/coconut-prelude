#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa6cdfc38

# Compiled with Coconut version 3.4.0-post_dev31
# This file was compiled from ../../../prelude-source/Network/HTTP/Simple.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Simple (from the http-conduit package): the easiest way to make
an HTTP request.

    res = httpLBS(parseRequest_("https://example.com")) |> unIO
    getResponseStatusCode(res) == 200
    getResponseBody(res)                    # bytes

    # JSON (see Data.Aeson), as a type
    data User(login: str, id: int)
    user = parseRequest_("https://api.github.com/users/octocat")
        |> setRequestHeader$("User-Agent", ["me"])
        |> httpJSON$(User)
        |> unIO
        |> getResponseBody

    # building a request
    parseRequest_("POST http://httpbin.org/post")
        |> setRequestQueryString$([(b"q", Just(b"1"))])
        |> setRequestBodyJSON$({"name": "Ann"})
        |> setRequestBasicAuth$("user", "password")

They share one Manager, which keeps connections open for later requests.
Where Haskell has a ByteString or a HeaderName, this also takes a str, as
Haskell does with OverloadedStrings. The functions that make a request are in
IO: in another monad, use liftIO(httpLBS(req)).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev31', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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
        _coconut_module_name = _coconut_os.path.splitext(_coconut_os.path.basename(_coconut_file_dir))[0]
        if _coconut_module_name and _coconut_module_name[0].isalpha() and all(c.isalpha() or c.isdigit() for c in _coconut_module_name) and _coconut_os.path.exists(_coconut_os.path.join(_coconut_file_dir, "__init__.py")):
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
if _coconut_pop_path:
    _coconut_sys.path.pop(0)
    _coconut_loaded_header = _coconut_sys.modules.get('__coconut__')
    if _coconut_loaded_header is not None:
        _coconut_headers = _coconut_sys.__dict__.setdefault("_coconut_headers", {})
        _coconut_headers.setdefault(getattr(_coconut_loaded_header, "_coconut_header_info", None), _coconut_loaded_header)
        _coconut_headers.setdefault(_coconut_os.path.dirname(getattr(_coconut_loaded_header, "__file__", None) or ""), _coconut_loaded_header)
if _coconut_other_header is not None:
    _coconut_sys.modules['__coconut__'] = _coconut_other_header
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



if TYPE_CHECKING:  #29 (line in Coconut source)
    import typing as T  #29 (line in Coconut source)
else:  #29 (line in Coconut source)
    try:  #29 (line in Coconut source)
        T = _coconut.typing  #29 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #29 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #29 (line in Coconut source)

from prelude.base.classes import bind  #31 (line in Coconut source)
from prelude.base.classes import fmap  #31 (line in Coconut source)
from prelude.base.io import IO  #32 (line in Coconut source)
from prelude.base.types import Either  #33 (line in Coconut source)
from prelude.base.types import Just  #33 (line in Coconut source)
from prelude.base.types import Left  #33 (line in Coconut source)
from prelude.base.types import Maybe  #33 (line in Coconut source)
from prelude.base.types import Right  #33 (line in Coconut source)
from prelude.base.types import Unit  #33 (line in Coconut source)
from prelude.base.types import either  #33 (line in Coconut source)
from prelude.Control.Exception import bracket  #34 (line in Coconut source)
from prelude.Control.Exception import throwIO  #34 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #35 (line in Coconut source)
from prelude.Data.Aeson import Error  #36 (line in Coconut source)
from prelude.Data.Aeson import Success  #36 (line in Coconut source)
from prelude.Data.Aeson import encode  #36 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #36 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #37 (line in Coconut source)
from prelude.Data.Conduit import Source  #37 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #37 (line in Coconut source)
from prelude.Data.Conduit import fuse  #37 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #37 (line in Coconut source)
from prelude.Network.HTTP.Client import HttpException  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import HttpExceptionRequest  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import InvalidUrlException  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBody  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyIO  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyLBS  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import ResponseTimeout  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import applyBasicAuth  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import applyBearerAuth  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultRequest  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest_  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrlThrow  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import responseClose  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import responseOpen  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import setQueryString  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import setRequestCheckStatus  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import setRequestIgnoreStatus  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import streamFile  # NOQA (re-exported)  #38 (line in Coconut source)
from prelude.Network.HTTP.Client import urlEncodedBody  # NOQA (re-exported)  #38 (line in Coconut source)
import prelude.Network.HTTP.Client as _Client  #65 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import getGlobalManager  #66 (line in Coconut source)
from prelude.Network.HTTP.Conduit import bodyReaderSource  #67 (line in Coconut source)
from prelude.Network.HTTP.Conduit import requestBodySource  #67 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import RequestHeaders  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAccept  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  # NOQA (re-exported)  #68 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #79 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import QueryItem  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseQuery  # NOQA (re-exported)  #80 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import renderSimpleQuery  # NOQA (re-exported)  #80 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #81 (line in Coconut source)


if TYPE_CHECKING:  #84 (line in Coconut source)
    _Name = _coconut.TypeAliasType("_Name", '_coconut.typing.Union[HeaderName, bytes, str]')  #84 (line in Coconut source)
else:  #84 (line in Coconut source)
    _Name = _coconut_type_alias('_Name', '_coconut.typing.Union[HeaderName, bytes, str]', _coconut.globals())  #84 (line in Coconut source)



# Performing requests:


@_coconut_tco  #90 (line in Coconut source)
def httpBS(req: Request) -> IO[Response[bytes]]:  #90 (line in Coconut source)
    """
    httpBS :: MonadIO m => Request -> m (Response ByteString)
    """  #93 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getGlobalManager, (lambda manager: _Client.httpLbs(req, manager)))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpBS)  #90 (line in Coconut source)


httpLBS = httpBS  #97 (line in Coconut source)
httpLbs = httpBS  #98 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def httpNoBody(req: Request) -> IO[Response[Unit]]:  #101 (line in Coconut source)
    """
    httpNoBody :: MonadIO m => Request -> m (Response ())
    """  #104 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getGlobalManager, (lambda manager: _Client.httpNoBody(req, manager)))  #105 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpNoBody)  #101 (line in Coconut source)


class JSONException(Exception):  #108 (line in Coconut source)
    """
    data JSONException
        = JSONParseException Request (Response ()) ParseError
        | JSONConversionException Request (Response Value) String
    -- a response that isn't JSON, or not JSON for the type that was wanted
    """  #114 (line in Coconut source)

    def __init__(self, request: Request, response: Response[T.Any], reason: str) -> None:  #116 (line in Coconut source)
        super().__init__(request, response, reason)  #117 (line in Coconut source)
        self.request = request  # NOQA (an exception's fields)  #118 (line in Coconut source)
        self.response = response  # NOQA (an exception's fields)  #119 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #120 (line in Coconut source)


    def __str__(self) -> str:  #122 (line in Coconut source)
        return self.reason  #122 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #122 (line in Coconut source)

class JSONParseException(JSONException):  #125 (line in Coconut source)
    """JSONParseException :: Request -> Response () -> ParseError -> JSONException"""  #126 (line in Coconut source)


class JSONConversionException(JSONException):  #129 (line in Coconut source)
    """JSONConversionException :: Request -> Response Value -> String -> JSONException"""  #130 (line in Coconut source)


@_coconut_tco  #133 (line in Coconut source)
def _from_json(tp: T.Any, req: Request, res: Response[bytes]) -> Either[JSONException, T.Any]:  #133 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #133 (line in Coconut source)
        lambda reason: Left(JSONParseException(req, fmap(const(()), res), reason)),  #134 (line in Coconut source)
        lambda value: _converted(tp, value, req, fmap(const(value), res)),  #135 (line in Coconut source)
        _Aeson.eitherDecode(_Aeson.Value, res.responseBody))  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_json)  #133 (line in Coconut source)


@_coconut_tco  #140 (line in Coconut source)
def _converted(  #140 (line in Coconut source)
    tp: T.Any, value: _Aeson.Value, req: Request, res: Response[_Aeson.Value]  #141 (line in Coconut source)
    ) -> Either[JSONException, T.Any]:  #142 (line in Coconut source)
    _coconut_case_match_to_0 = fromJSON(tp, value)  #143 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #144 (line in Coconut source)
    if TYPE_CHECKING:  #144 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #144 (line in Coconut source)
        _coconut_match_set_name_reason = _coconut_sentinel  #144 (line in Coconut source)
        reason = _coconut_sentinel  #144 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Error):  #144 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Error, 'Error', 1)  # type: _coconut.matched_fields  #144 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #144 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_0[0]  #144 (line in Coconut source)
            _coconut_case_match_check_0 = True  #144 (line in Coconut source)
    if _coconut_case_match_check_0:  #144 (line in Coconut source)
        reason = _coconut_match_set_name_reason  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
        return _coconut_tail_call_of(Left)(JSONConversionException(req, res, reason))  #144 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #145 (line in Coconut source)
        if TYPE_CHECKING:  #145 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #145 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_sentinel  #145 (line in Coconut source)
            x = _coconut_sentinel  #145 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Success):  #145 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 1)  # type: _coconut.matched_fields  #145 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #145 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #145 (line in Coconut source)
                _coconut_case_match_check_0 = True  #145 (line in Coconut source)
        if _coconut_case_match_check_0:  #145 (line in Coconut source)
            x = _coconut_match_set_name_x  #145 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #145 (line in Coconut source)
            return _coconut_tail_call_of(Right)(x)  #145 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #143 (line in Coconut source)
        if TYPE_CHECKING:  #143 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #143 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Error, 1)[0] or Error) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 1)[0] or Success):  #143 (line in Coconut source)
                _coconut.match_already_handled()  #143 (line in Coconut source)
            else:  #143 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #143 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #143 (line in Coconut source)

    raise _coconut_MatchError('match fromJSON(tp, value):', _coconut_case_match_to_0)  #143 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #140 (line in Coconut source)


@_coconut_tco  #148 (line in Coconut source)
def httpJSONEither(tp: T.Any, req: Request) -> IO[Response[Either[JSONException, T.Any]]]:  #148 (line in Coconut source)
    """
    httpJSONEither :: (MonadIO m, FromJSON a) => Request -> m (Response (Either JSONException a))
    -- takes the type to read, as decode does
    """  #152 (line in Coconut source)
    _coconut_where_accepting_0 = addRequestHeader(hAccept, b"application/json", req)  #154 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(lambda res: fmap(const(_from_json(tp, _coconut_where_accepting_0, res)), res), httpBS(_coconut_where_accepting_0))  #153 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpJSONEither)  #148 (line in Coconut source)


@_coconut_tco  #157 (line in Coconut source)
def httpJSON(tp: T.Any, req: Request) -> IO[Response[T.Any]]:  #157 (line in Coconut source)
    """
    httpJSON :: (MonadIO m, FromJSON a) => Request -> m (Response a)
    -- takes the type to read, and throws a JSONException if it isn't one
    """  #161 (line in Coconut source)
    return _coconut_tail_call_of((bind))(httpJSONEither(tp, req), (lambda res: (  #162 (line in Coconut source)
        either(throwIO, lambda x: IO.__pure__(fmap(const(x), res)), res.responseBody))))  #163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpJSON)  #157 (line in Coconut source)


@_coconut_tco  #167 (line in Coconut source)
def _with_source(res: Response[T.Any]) -> Response[Source[bytes]]:  #167 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(bodyReaderSource, res)  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_source)  #167 (line in Coconut source)


_open: _coconut.typing.Callable[[Request], IO[Response[T.Any]]] = lambda req: (bind)(getGlobalManager, (lambda manager: responseOpen(req, manager)))  #170 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #170 (line in Coconut source)


@_coconut_tco  #173 (line in Coconut source)
def withResponse(req: Request, use: _coconut.typing.Callable[[Response[Source[bytes]]], T.Any]) -> T.Any:  #173 (line in Coconut source)
    """
    withResponse :: (MonadUnliftIO m, MonadIO n) => Request -> (Response (ConduitM i ByteString n ()) -> m a) -> m a
    -- with the body as a conduit
    """  #177 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: bracket(_open(req), responseClose, _coconut_base_compose(_with_source, (use, 0, False), (run, 0, False))))  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponse)  #173 (line in Coconut source)


@_coconut_tco  #181 (line in Coconut source)
def httpSink(req: Request, sink: _coconut.typing.Callable[[Response[Unit]], ConduitT[bytes, T.Any, T.Any]]) -> T.Any:  #181 (line in Coconut source)
    """
    httpSink :: MonadUnliftIO m => Request -> (Response () -> ConduitM ByteString Void m a) -> m a
    -- runs a conduit on the body, chosen by the rest of the response
    """  #185 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(req, lambda res: runConduit((fuse)(res.responseBody, sink(fmap(const(()), res)))))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpSink)  #181 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def httpSource(  #189 (line in Coconut source)
    req: Request, use: _coconut.typing.Callable[[Response[Source[bytes]]], ConduitT[T.Any, T.Any, T.Any]]  #190 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, T.Any]:  #191 (line in Coconut source)
    """
    httpSource :: (MonadResource m, MonadIO n) =>
        Request -> (Response (ConduitM i ByteString n ()) -> ConduitM i o m r) -> ConduitM i o m r
    -- the response in a conduit, such as
    --  httpSource(req, getResponseBody) .| ...
    """  #197 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(_open(req), responseClose, _coconut_base_compose(_with_source, (use, 0, False)))  #198 (line in Coconut source)


# Requests:

#: parseRequestThrow :: MonadThrow m => String -> m Request
#: -- for a request that throws unless the status is one of success
if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpSource)  #189 (line in Coconut source)


parseRequestThrow = parseUrlThrow  #205 (line in Coconut source)


@_coconut_tco  #208 (line in Coconut source)
def parseRequestThrow_(url: str) -> Request:  #208 (line in Coconut source)
    """
    parseRequestThrow_ :: String -> Request
    """  #211 (line in Coconut source)
    return _coconut_tail_call_of((setRequestCheckStatus))(  #212 (line in Coconut source)
        (parseRequest_)(url))  #214 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestThrow_)  #208 (line in Coconut source)


@_coconut_tco  #219 (line in Coconut source)
def setRequestMethod(method: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #219 (line in Coconut source)
    """
    setRequestMethod :: ByteString -> Request -> Request
    """  #222 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(method=_to_bytes(method))  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestMethod)  #219 (line in Coconut source)


@_coconut_tco  #226 (line in Coconut source)
def setRequestSecure(secure: bool, req: Request) -> Request:  #226 (line in Coconut source)
    """
    setRequestSecure :: Bool -> Request -> Request
    -- whether to use https (which doesn't change the port)
    """  #230 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(secure=secure)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestSecure)  #226 (line in Coconut source)


@_coconut_tco  #234 (line in Coconut source)
def setRequestHost(host: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #234 (line in Coconut source)
    """
    setRequestHost :: ByteString -> Request -> Request
    """  #237 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(host=_to_bytes(host))  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestHost)  #234 (line in Coconut source)


@_coconut_tco  #241 (line in Coconut source)
def setRequestPort(port: int, req: Request) -> Request:  #241 (line in Coconut source)
    """
    setRequestPort :: Int -> Request -> Request
    """  #244 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(port=port)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestPort)  #241 (line in Coconut source)


@_coconut_tco  #248 (line in Coconut source)
def setRequestPath(path: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #248 (line in Coconut source)
    """
    setRequestPath :: ByteString -> Request -> Request
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(path=_to_bytes(path))  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestPath)  #248 (line in Coconut source)


def _values(name: _Name, headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Sequence[bytes]:  #255 (line in Coconut source)
    _coconut_where_wanted_0 = _header_name(name)  #257 (line in Coconut source)


    return [value for other, value in map(_to_header, headers) if other == _coconut_where_wanted_0]  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #255 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def addRequestHeader(name: _Name, value: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #260 (line in Coconut source)
    """
    addRequestHeader :: HeaderName -> ByteString -> Request -> Request
    -- as well as any that it has already
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestHeaders=[_to_header((name, value)), *req.requestHeaders])  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addRequestHeader)  #260 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def getRequestHeader(name: _Name, req: Request) -> _coconut.typing.Sequence[bytes]:  #268 (line in Coconut source)
    """
    getRequestHeader :: HeaderName -> Request -> [ByteString]
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(_values)(name, req.requestHeaders)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestHeader)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def setRequestHeader(name: _Name, values: _coconut.typing.Sequence[(_coconut.typing.Union[bytes, str])], req: Request) -> Request:  #275 (line in Coconut source)
    """
    setRequestHeader :: HeaderName -> [ByteString] -> Request -> Request
    -- in place of any that it has already
    """  #279 (line in Coconut source)
    _coconut_where_others_0 = [header for header in map(_to_header, req.requestHeaders) if header[0] != _header_name(name)]  #281 (line in Coconut source)


    return _coconut_tail_call_of(req._replace)(requestHeaders=[*_coconut_where_others_0, *(_to_header((name, value)) for value in values)])  #280 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestHeader)  #275 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def setRequestHeaders(headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Name, _coconut.typing.Union[bytes, str]])], req: Request) -> Request:  #284 (line in Coconut source)
    """
    setRequestHeaders :: RequestHeaders -> Request -> Request
    -- in place of all of them
    """  #288 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestHeaders=(list)((map)(_to_header, headers)))  #289 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestHeaders)  #284 (line in Coconut source)


@_coconut_tco  #292 (line in Coconut source)
def getRequestQueryString(req: Request) -> Query:  #292 (line in Coconut source)
    """
    getRequestQueryString :: Request -> Query
    """  #295 (line in Coconut source)
    return _coconut_tail_call_of(parseQuery)(req.queryString)  #296 (line in Coconut source)


#: setRequestQueryString :: Query -> Request -> Request
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestQueryString)  #292 (line in Coconut source)


setRequestQueryString = setQueryString  #300 (line in Coconut source)


@_coconut_tco  #303 (line in Coconut source)
def addToRequestQueryString(query: Query, req: Request) -> Request:  #303 (line in Coconut source)
    """
    addToRequestQueryString :: Query -> Request -> Request
    -- before what's there already
    """  #307 (line in Coconut source)
    return _coconut_tail_call_of(setQueryString)([*query, *getRequestQueryString(req)], req)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addToRequestQueryString)  #303 (line in Coconut source)


@_coconut_tco  #311 (line in Coconut source)
def setRequestBody(body: RequestBody, req: Request) -> Request:  #311 (line in Coconut source)
    """
    setRequestBody :: RequestBody -> Request -> Request
    """  #314 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestBody=body)  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBody)  #311 (line in Coconut source)


@_coconut_tco  #318 (line in Coconut source)
def setRequestBodyJSON(x: T.Any, req: Request) -> Request:  #318 (line in Coconut source)
    """
    setRequestBodyJSON :: ToJSON a => a -> Request -> Request
    -- (this doesn't change the method, which is probably GET, to POST)
    """  #322 (line in Coconut source)
    return _coconut_tail_call_of((setRequestBody))(RequestBodyLBS(encode(x)),  #323 (line in Coconut source)
        (setRequestHeader)(hContentType, [b"application/json; charset=utf-8",], req))  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyJSON)  #318 (line in Coconut source)


@_coconut_tco  #330 (line in Coconut source)
def setRequestBodyLBS(contents: bytes, req: Request) -> Request:  #330 (line in Coconut source)
    """
    setRequestBodyLBS :: ByteString -> Request -> Request
    """  #333 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBody)(RequestBodyLBS(contents), req)  #334 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyLBS)  #330 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def setRequestBodySource(size: int, source: Source[bytes], req: Request) -> Request:  #337 (line in Coconut source)
    """
    setRequestBodySource :: Int64 -> ConduitM () ByteString IO () -> Request -> Request
    -- given how long it is
    """  #341 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBody)(requestBodySource(size, source), req)  #342 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodySource)  #337 (line in Coconut source)


@_coconut_tco  #345 (line in Coconut source)
def setRequestBodyFile(path: str, req: Request) -> Request:  #345 (line in Coconut source)
    """
    setRequestBodyFile :: FilePath -> Request -> Request
    """  #348 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBody)(RequestBodyIO(streamFile(path)), req)  #349 (line in Coconut source)


#: setRequestBodyURLEncoded :: [(ByteString, ByteString)] -> Request -> Request
#: -- what's in a form, with the method set to POST
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyFile)  #345 (line in Coconut source)


setRequestBodyURLEncoded = urlEncodedBody  #354 (line in Coconut source)

#: setRequestBasicAuth :: ByteString -> ByteString -> Request -> Request
setRequestBasicAuth = applyBasicAuth  #357 (line in Coconut source)

#: setRequestBearerAuth :: ByteString -> Request -> Request
setRequestBearerAuth = applyBearerAuth  #360 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def setRequestManager(manager: Manager, req: Request) -> Request:  #363 (line in Coconut source)
    """
    setRequestManager :: Manager -> Request -> Request
    -- instead of the one that they all share
    """  #367 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestManagerOverride=Just(manager))  #368 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestManager)  #363 (line in Coconut source)


@_coconut_tco  #371 (line in Coconut source)
def setRequestProxy(proxy: Maybe[Proxy], req: Request) -> Request:  #371 (line in Coconut source)
    """
    setRequestProxy :: Maybe Proxy -> Request -> Request
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=proxy)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestProxy)  #371 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def setRequestResponseTimeout(timeout: ResponseTimeout, req: Request) -> Request:  #378 (line in Coconut source)
    """
    setRequestResponseTimeout :: ResponseTimeout -> Request -> Request
    -- such as responseTimeoutMicro(5 * 10**6), from Network.HTTP.Client
    """  #382 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(responseTimeout=timeout)  #383 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestResponseTimeout)  #378 (line in Coconut source)


def getResponseStatus(res: Response[T.Any]) -> Status:  #389 (line in Coconut source)
    """
    getResponseStatus :: Response a -> Status
    """  #392 (line in Coconut source)
    return res.responseStatus  #393 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseStatus)  #389 (line in Coconut source)


def getResponseStatusCode(res: Response[T.Any]) -> int:  #396 (line in Coconut source)
    """
    getResponseStatusCode :: Response a -> Int
    """  #399 (line in Coconut source)
    return res.responseStatus.statusCode  #400 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseStatusCode)  #396 (line in Coconut source)


@_coconut_tco  #403 (line in Coconut source)
def getResponseHeader(name: _Name, res: Response[T.Any]) -> _coconut.typing.Sequence[bytes]:  #403 (line in Coconut source)
    """
    getResponseHeader :: HeaderName -> Response a -> [ByteString]
    """  #406 (line in Coconut source)
    return _coconut_tail_call_of(_values)(name, res.responseHeaders)  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseHeader)  #403 (line in Coconut source)


def getResponseHeaders(res: Response[T.Any]) -> ResponseHeaders:  #410 (line in Coconut source)
    """
    getResponseHeaders :: Response a -> [(HeaderName, ByteString)]
    """  #413 (line in Coconut source)
    return res.responseHeaders  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseHeaders)  #410 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #417 (line in Coconut source)

def getResponseBody(res: Response[_coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #417 (line in Coconut source)
    """
    getResponseBody :: Response a -> a
    """  #420 (line in Coconut source)
    return res.responseBody  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseBody)  #417 (line in Coconut source)


__all__ = [  #424 (line in Coconut source)
    "HttpException",  #425 (line in Coconut source)
    "HttpExceptionRequest",  #426 (line in Coconut source)
    "InvalidUrlException",  #427 (line in Coconut source)
    "Proxy",  #428 (line in Coconut source)
    "Request",  #429 (line in Coconut source)
    "Response",  #430 (line in Coconut source)
    "defaultRequest",  #431 (line in Coconut source)
    "parseRequest",  #432 (line in Coconut source)
    "parseRequest_",  #433 (line in Coconut source)
    "setRequestCheckStatus",  #434 (line in Coconut source)
    "setRequestIgnoreStatus",  #435 (line in Coconut source)
    "Header",  #436 (line in Coconut source)
    "Query",  #437 (line in Coconut source)
    "QueryItem",  #438 (line in Coconut source)
    "RequestHeaders",  #439 (line in Coconut source)
    "ResponseHeaders",  #440 (line in Coconut source)
    "httpBS",  #441 (line in Coconut source)
    "httpLBS",  #442 (line in Coconut source)
    "httpLbs",  #443 (line in Coconut source)
    "httpNoBody",  #444 (line in Coconut source)
    "JSONException",  #445 (line in Coconut source)
    "JSONParseException",  #446 (line in Coconut source)
    "JSONConversionException",  #447 (line in Coconut source)
    "httpJSONEither",  #448 (line in Coconut source)
    "httpJSON",  #449 (line in Coconut source)
    "withResponse",  #450 (line in Coconut source)
    "httpSink",  #451 (line in Coconut source)
    "httpSource",  #452 (line in Coconut source)
    "parseRequestThrow",  #453 (line in Coconut source)
    "parseRequestThrow_",  #454 (line in Coconut source)
    "setRequestMethod",  #455 (line in Coconut source)
    "setRequestSecure",  #456 (line in Coconut source)
    "setRequestHost",  #457 (line in Coconut source)
    "setRequestPort",  #458 (line in Coconut source)
    "setRequestPath",  #459 (line in Coconut source)
    "addRequestHeader",  #460 (line in Coconut source)
    "getRequestHeader",  #461 (line in Coconut source)
    "setRequestHeader",  #462 (line in Coconut source)
    "setRequestHeaders",  #463 (line in Coconut source)
    "getRequestQueryString",  #464 (line in Coconut source)
    "setRequestQueryString",  #465 (line in Coconut source)
    "addToRequestQueryString",  #466 (line in Coconut source)
    "setRequestBody",  #467 (line in Coconut source)
    "setRequestBodyJSON",  #468 (line in Coconut source)
    "setRequestBodyLBS",  #469 (line in Coconut source)
    "setRequestBodySource",  #470 (line in Coconut source)
    "setRequestBodyFile",  #471 (line in Coconut source)
    "setRequestBodyURLEncoded",  #472 (line in Coconut source)
    "setRequestBasicAuth",  #473 (line in Coconut source)
    "setRequestBearerAuth",  #474 (line in Coconut source)
    "setRequestManager",  #475 (line in Coconut source)
    "setRequestProxy",  #476 (line in Coconut source)
    "setRequestResponseTimeout",  #477 (line in Coconut source)
    "getResponseStatus",  #478 (line in Coconut source)
    "getResponseStatusCode",  #479 (line in Coconut source)
    "getResponseHeader",  #480 (line in Coconut source)
    "getResponseHeaders",  #481 (line in Coconut source)
    "getResponseBody"]  #482 (line in Coconut source)
