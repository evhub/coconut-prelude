#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe49a7007

# Compiled with Coconut version 3.4.0-post_dev142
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
    user = (
        parseRequest_("https://api.github.com/users/octocat")
        |> setRequestHeader$("User-Agent", ["me"])
        |> httpJSON$(User)
        |> unIO
        |> getResponseBody
    )

    # building a request
    request = (
        parseRequest_("POST http://httpbin.org/post")
        |> setRequestQueryString$([(b"q", Just(b"1"))])
        |> setRequestBodyJSON$({"name": "Ann"})
        |> setRequestBasicAuth$("user", "password")
    )

They share one Manager, which keeps connections open for later requests.
Where Haskell has a ByteString or a HeaderName, this also takes a str, as
Haskell does with OverloadedStrings. The functions that make a request are in
IO: in another monad, use liftIO(httpLBS(req)).
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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
if TYPE_CHECKING:
    from __coconut__ import TYPE_CHECKING, Expected, reduce, takewhile, dropwhile, tee, count, makedata, derive_data_methods, consume, process_map, thread_map, addpattern, recursive_generator, starmap, reiterable, scan, groupsof, memoize, zip_longest, override, flatten, ident, call, safe_call, flip, const, lift, lift_apart, all_equal, collectby, mapreduce, multi_enumerate, cartesian_product, multiset, frozendict, sentinel, cycle, iterate, unfold, windowsof, and_then, and_then_await, async_map, py_bytes, py_chr, py_dict, py_hex, py_input, py_int, py_map, py_object, py_oct, py_open, py_print, py_range, py_str, py_super, py_zip, py_filter, py_reversed, py_enumerate, py_repr, py_breakpoint, py_min, py_max, py_sum, py_pow, py_round, py_isinstance, py_issubclass, MatchError, CoconutWarning, MYPY, enumerate, filter, isinstance, issubclass, map, max, min, reversed, zip, concurrent_map, datamaker, of, parallel_map, prepattern, recursive_iterator  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
else:
    from __coconut__ import *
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



if TYPE_CHECKING:  #33 (line in Coconut source)
    import typing as T  #33 (line in Coconut source)
else:  #33 (line in Coconut source)
    try:  #33 (line in Coconut source)
        T = _coconut.typing  #33 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #33 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #33 (line in Coconut source)

from prelude.base.classes import bind  #35 (line in Coconut source)
from prelude.base.classes import fmap  #35 (line in Coconut source)
from prelude.base.io import IO  #36 (line in Coconut source)
from prelude.base.types import Either  #37 (line in Coconut source)
from prelude.base.types import Just  #37 (line in Coconut source)
from prelude.base.types import Left  #37 (line in Coconut source)
from prelude.base.types import Maybe  #37 (line in Coconut source)
from prelude.base.types import Right  #37 (line in Coconut source)
from prelude.base.types import Unit  #37 (line in Coconut source)
from prelude.base.types import either  #37 (line in Coconut source)
from prelude.Control.Exception import bracket  #38 (line in Coconut source)
from prelude.Control.Exception import throwIO  #38 (line in Coconut source)
from prelude.Control.Monad.IO.Unlift import withRunInIO  #39 (line in Coconut source)
from prelude.Data.Aeson import Error  #40 (line in Coconut source)
from prelude.Data.Aeson import Success  #40 (line in Coconut source)
from prelude.Data.Aeson import encode  #40 (line in Coconut source)
from prelude.Data.Aeson import fromJSON  #40 (line in Coconut source)
from prelude.Data.Conduit import ConduitT  #41 (line in Coconut source)
from prelude.Data.Conduit import Source  #41 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #41 (line in Coconut source)
from prelude.Data.Conduit import fuse  #41 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #41 (line in Coconut source)
from prelude.Network.HTTP.Client import HttpException  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import HttpExceptionRequest  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import InvalidUrlException  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBody  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyIO  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyLBS  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import ResponseTimeout  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import applyBasicAuth  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import applyBearerAuth  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultRequest  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest_  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrlThrow  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import responseClose  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import responseOpen  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import setQueryString  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import setRequestCheckStatus  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import setRequestIgnoreStatus  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import streamFile  #42 (line in Coconut source)
from prelude.Network.HTTP.Client import urlEncodedBody  #42 (line in Coconut source)
import prelude.Network.HTTP.Client as _Client  #69 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import getGlobalManager  #70 (line in Coconut source)
from prelude.Network.HTTP.Conduit import bodyReaderSource  #71 (line in Coconut source)
from prelude.Network.HTTP.Conduit import requestBodySource  #71 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import HeaderName  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import RequestHeaders  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAccept  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #72 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #83 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #84 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import QueryItem  #84 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseQuery  #84 (line in Coconut source)
from prelude.typevars import TypeForm  #85 (line in Coconut source)
import prelude.Data.Aeson as _Aeson  #86 (line in Coconut source)


if TYPE_CHECKING:  #89 (line in Coconut source)
    _Name = _coconut.TypeAliasType("_Name", '_coconut.typing.Union[HeaderName, bytes, str]')  # type: _coconut.typing.TypeAlias  #89 (line in Coconut source)
else:  #89 (line in Coconut source)
    _Name = _coconut_type_alias('_Name', '_coconut.typing.Union[HeaderName, bytes, str]', _coconut.globals())  #89 (line in Coconut source)



# Performing requests:


@_coconut_tco  #95 (line in Coconut source)
def httpBS(req: Request) -> IO[Response[bytes]]:  #95 (line in Coconut source)
    """
    httpBS :: MonadIO m => Request -> m (Response ByteString)
    """  #98 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getGlobalManager, (lambda manager: _Client.httpLbs(req, manager)))  #99 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpBS)  #95 (line in Coconut source)


httpLBS = httpBS  #102 (line in Coconut source)
httpLbs = httpBS  #103 (line in Coconut source)


@_coconut_tco  #106 (line in Coconut source)
def httpNoBody(req: Request) -> IO[Response[Unit]]:  #106 (line in Coconut source)
    """
    httpNoBody :: MonadIO m => Request -> m (Response ())
    """  #109 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getGlobalManager, (lambda manager: _Client.httpNoBody(req, manager)))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpNoBody)  #106 (line in Coconut source)


class JSONException(Exception):  #113 (line in Coconut source)
    """
    data JSONException
        = JSONParseException Request (Response ()) ParseError
        | JSONConversionException Request (Response Value) String
    -- a response that isn't JSON, or not JSON for the type that was wanted
    """  #119 (line in Coconut source)

    def __init__(self, request: Request, response: Response[T.Any], reason: str) -> None:  #121 (line in Coconut source)
        super().__init__(request, response, reason)  #122 (line in Coconut source)
        self.request = request  # NOQA (an exception's fields)  #123 (line in Coconut source)
        self.response = response  # NOQA (an exception's fields)  #124 (line in Coconut source)
        self.reason = reason  # NOQA (an exception's fields)  #125 (line in Coconut source)


    def __str__(self) -> str:  #127 (line in Coconut source)
        return self.reason  #127 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #127 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #127 (line in Coconut source)

class JSONParseException(JSONException):  #130 (line in Coconut source)
    """JSONParseException :: Request -> Response () -> ParseError -> JSONException"""  #131 (line in Coconut source)


class JSONConversionException(JSONException):  #134 (line in Coconut source)
    """JSONConversionException :: Request -> Response Value -> String -> JSONException"""  #135 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _from_json(  #138 (line in Coconut source)
    tp: T.Any,  #139 (line in Coconut source)
    req: Request,  #140 (line in Coconut source)
    res: Response[bytes]  #141 (line in Coconut source)
    ) -> Either[JSONException, T.Any]:  #142 (line in Coconut source)
    return _coconut_tail_call_of(either)(  #142 (line in Coconut source)
        lambda reason: Left(JSONParseException(req, fmap(const(()), res), reason)),  #143 (line in Coconut source)
        lambda value: _converted(tp, value, req, fmap(const(value), res)),  #144 (line in Coconut source)
        _Aeson.eitherDecode(_Aeson.Value, res.responseBody))  #145 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_json)  #138 (line in Coconut source)


@_coconut_tco  #149 (line in Coconut source)
def _converted(  #149 (line in Coconut source)
    tp: T.Any,  #150 (line in Coconut source)
    value: _Aeson.Value,  #151 (line in Coconut source)
    req: Request,  #152 (line in Coconut source)
    res: Response[_Aeson.Value]  #153 (line in Coconut source)
    ) -> Either[JSONException, T.Any]:  #154 (line in Coconut source)
    _coconut_case_match_to_0 = fromJSON(tp, value)  #155 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #156 (line in Coconut source)
    if TYPE_CHECKING:  #156 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #156 (line in Coconut source)
        _coconut_match_set_name_reason = _coconut.unmatched  #156 (line in Coconut source)
        reason = _coconut.unmatched  #156 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_0, Error if TYPE_CHECKING or _coconut_type(Error) is _coconut_type else _coconut_checkable(Error)):  #156 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, Error, 'Error', 1)  # type: _coconut_matched_fields  #156 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #156 (line in Coconut source)
            _coconut_match_set_name_reason = _coconut_match_temp_0[0]  #156 (line in Coconut source)
            _coconut_case_match_check_0 = True  #156 (line in Coconut source)
    if _coconut_case_match_check_0:  #156 (line in Coconut source)
        reason = _coconut_match_set_name_reason  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #156 (line in Coconut source)
        return _coconut_tail_call_of(Left)(JSONConversionException(req, res, reason))  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #157 (line in Coconut source)
        if TYPE_CHECKING:  #157 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #157 (line in Coconut source)
            _coconut_match_set_name_x = _coconut.unmatched  #157 (line in Coconut source)
            x = _coconut.unmatched  #157 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Success if TYPE_CHECKING or _coconut_type(Success) is _coconut_type else _coconut_checkable(Success)):  #157 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_0, Success, 'Success', 1)  # type: _coconut_matched_fields  #157 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #157 (line in Coconut source)
                _coconut_match_set_name_x = _coconut_match_temp_1[0]  #157 (line in Coconut source)
                _coconut_case_match_check_0 = True  #157 (line in Coconut source)
        if _coconut_case_match_check_0:  #157 (line in Coconut source)
            x = _coconut_match_set_name_x  #157 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #157 (line in Coconut source)
            return _coconut_tail_call_of(Right)(x)  #157 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #155 (line in Coconut source)
        if TYPE_CHECKING:  #155 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #155 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Error, 1)[0] or Error) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Success, 1)[0] or Success):  #155 (line in Coconut source)
                _coconut.match_already_handled()  #155 (line in Coconut source)
            else:  #155 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_0)  #155 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #155 (line in Coconut source)

    raise _coconut_MatchError('match fromJSON(tp, value):', _coconut_case_match_to_0)  #155 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_converted)  #149 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #160 (line in Coconut source)

@_coconut_tco  #167 (line in Coconut source)
def httpJSONEither(  #160 (line in Coconut source)
    tp: TypeForm[_coconut_typevar_A_0],  #161 (line in Coconut source)
    req: Request  #162 (line in Coconut source)
    ) -> IO[Response[Either[JSONException, _coconut_typevar_A_0]]]:  #163 (line in Coconut source)
    """
    httpJSONEither :: (MonadIO m, FromJSON a) => Request -> m (Response (Either JSONException a))
    -- takes the type to read, as decode does
    """  #167 (line in Coconut source)
    _coconut_where_accepting_0 = addRequestHeader(hAccept, b"application/json", req)  #171 (line in Coconut source)


    return _coconut_tail_call_of(fmap)(  #168 (line in Coconut source)
        lambda res: fmap(const(_from_json(tp, _coconut_where_accepting_0, res)), res), httpBS(_coconut_where_accepting_0))  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpJSONEither)  #160 (line in Coconut source)


_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #174 (line in Coconut source)

@_coconut_tco  #178 (line in Coconut source)
def httpJSON(tp: TypeForm[_coconut_typevar_A_1], req: Request) -> IO[Response[_coconut_typevar_A_1]]:  #174 (line in Coconut source)
    """
    httpJSON :: (MonadIO m, FromJSON a) => Request -> m (Response a)
    -- takes the type to read, and throws a JSONException if it isn't one
    """  #178 (line in Coconut source)
    return _coconut_tail_call_of((bind))(httpJSONEither(tp, req), (lambda res: (  #179 (line in Coconut source)
        either(throwIO, lambda x: IO.__pure__(fmap(const(x), res)), res.responseBody))))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpJSON)  #174 (line in Coconut source)


@_coconut_tco  #184 (line in Coconut source)
def _with_source(res: Response[T.Any]) -> Response[Source[bytes]]:  #184 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(  #184 (line in Coconut source)
        bodyReaderSource, res)  #185 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_source)  #184 (line in Coconut source)


_open: _coconut.typing.Callable[[Request], IO[Response[T.Any]]] = lambda req: (bind)(getGlobalManager,  #189 (line in Coconut source)
    (lambda manager: responseOpen(req, manager)))  #190 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def withResponse(req: Request, use: _coconut.typing.Callable[[Response[Source[bytes]]], T.Any]) -> T.Any:  #194 (line in Coconut source)
    """
    withResponse :: (MonadUnliftIO m, MonadIO n) => Request -> (Response (ConduitM i ByteString n ()) -> m a) -> m a
    -- with the body as a conduit
    """  #198 (line in Coconut source)
    return _coconut_tail_call_of(withRunInIO)(lambda run: bracket(_open(req), responseClose, _coconut_base_compose(_with_source, (use, 0, False), (run, 0, False))))  #199 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withResponse)  #194 (line in Coconut source)


@_coconut_tco  #202 (line in Coconut source)
def httpSink(  #202 (line in Coconut source)
    req: Request,  #203 (line in Coconut source)
    sink: _coconut.typing.Callable[[Response[Unit]], ConduitT[bytes, T.Any, T.Any]]  #204 (line in Coconut source)
    ) -> T.Any:  #205 (line in Coconut source)
    """
    httpSink :: MonadUnliftIO m => Request -> (Response () -> ConduitM ByteString Void m a) -> m a
    -- runs a conduit on the body, chosen by the rest of the response
    """  #209 (line in Coconut source)
    return _coconut_tail_call_of(withResponse)(  #210 (line in Coconut source)
        req, lambda res: runConduit((fuse)(res.responseBody, sink(fmap(const(()), res)))))  #211 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpSink)  #202 (line in Coconut source)


@_coconut_tco  #215 (line in Coconut source)
def httpSource(  #215 (line in Coconut source)
    req: Request,  #216 (line in Coconut source)
    use: _coconut.typing.Callable[[Response[Source[bytes]]], ConduitT[T.Any, T.Any, T.Any]]  #217 (line in Coconut source)
    ) -> ConduitT[T.Any, T.Any, T.Any]:  #218 (line in Coconut source)
    """
    httpSource :: (MonadResource m, MonadIO n) =>
        Request -> (Response (ConduitM i ByteString n ()) -> ConduitM i o m r) -> ConduitM i o m r
    -- the response in a conduit, such as
    --  httpSource(req, getResponseBody) .| ...
    """  #224 (line in Coconut source)
    return _coconut_tail_call_of(bracketP)(_open(req), responseClose, _coconut_base_compose(_with_source, (use, 0, False)))  #225 (line in Coconut source)


# Requests:

#: parseRequestThrow :: MonadThrow m => String -> m Request
#: -- for a request that throws unless the status is one of success
if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpSource)  #215 (line in Coconut source)


parseRequestThrow = parseUrlThrow  #232 (line in Coconut source)


@_coconut_tco  #235 (line in Coconut source)
def parseRequestThrow_(url: str) -> Request:  #235 (line in Coconut source)
    """
    parseRequestThrow_ :: String -> Request
    """  #238 (line in Coconut source)
    return _coconut_tail_call_of((setRequestCheckStatus))(  #239 (line in Coconut source)
        (parseRequest_)(url))  #241 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseRequestThrow_)  #235 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def setRequestMethod(method: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #246 (line in Coconut source)
    """
    setRequestMethod :: ByteString -> Request -> Request
    """  #249 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(method=_to_bytes(method))  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestMethod)  #246 (line in Coconut source)


@_coconut_tco  #253 (line in Coconut source)
def setRequestSecure(secure: bool, req: Request) -> Request:  #253 (line in Coconut source)
    """
    setRequestSecure :: Bool -> Request -> Request
    -- whether to use https (which doesn't change the port)
    """  #257 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(secure=secure)  #258 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestSecure)  #253 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def setRequestHost(host: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #261 (line in Coconut source)
    """
    setRequestHost :: ByteString -> Request -> Request
    """  #264 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(host=_to_bytes(host))  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestHost)  #261 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def setRequestPort(port: int, req: Request) -> Request:  #268 (line in Coconut source)
    """
    setRequestPort :: Int -> Request -> Request
    """  #271 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(port=port)  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestPort)  #268 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def setRequestPath(path: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #275 (line in Coconut source)
    """
    setRequestPath :: ByteString -> Request -> Request
    """  #278 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(path=_to_bytes(path))  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestPath)  #275 (line in Coconut source)


def _values(name: _Name, headers: _coconut.typing.Sequence[Header]) -> _coconut.typing.Sequence[bytes]:  #282 (line in Coconut source)
    _coconut_where_wanted_0 = _header_name(name)  #284 (line in Coconut source)


    return [value for other, value in map(_to_header, headers) if other == _coconut_where_wanted_0]  #283 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_values)  #282 (line in Coconut source)


@_coconut_tco  #287 (line in Coconut source)
def addRequestHeader(name: _Name, value: _coconut.typing.Union[bytes, str], req: Request) -> Request:  #287 (line in Coconut source)
    """
    addRequestHeader :: HeaderName -> ByteString -> Request -> Request
    -- as well as any that it has already
    """  #291 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestHeaders=[_to_header((name, value)), *req.requestHeaders])  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addRequestHeader)  #287 (line in Coconut source)


@_coconut_tco  #295 (line in Coconut source)
def getRequestHeader(name: _Name, req: Request) -> _coconut.typing.Sequence[bytes]:  #295 (line in Coconut source)
    """
    getRequestHeader :: HeaderName -> Request -> [ByteString]
    """  #298 (line in Coconut source)
    return _coconut_tail_call_of(_values)(name, req.requestHeaders)  #299 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestHeader)  #295 (line in Coconut source)


@_coconut_tco  #302 (line in Coconut source)
def setRequestHeader(name: _Name, values: _coconut.typing.Sequence[(_coconut.typing.Union[bytes, str])], req: Request) -> Request:  #302 (line in Coconut source)
    """
    setRequestHeader :: HeaderName -> [ByteString] -> Request -> Request
    -- in place of any that it has already
    """  #306 (line in Coconut source)
    _coconut_where_others_0 = [  #310 (line in Coconut source)
        header  #311 (line in Coconut source)
        for header in map(_to_header, req.requestHeaders)  #312 (line in Coconut source)
        if header[0] != _header_name(name)]  #313 (line in Coconut source)


    return _coconut_tail_call_of(req._replace)(  #307 (line in Coconut source)
        requestHeaders=[*_coconut_where_others_0, *(_to_header((name, value)) for value in values)])  #308 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestHeader)  #302 (line in Coconut source)


@_coconut_tco  #317 (line in Coconut source)
def setRequestHeaders(headers: _coconut.typing.Sequence[(_coconut.typing.Tuple[_Name, _coconut.typing.Union[bytes, str]])], req: Request) -> Request:  #317 (line in Coconut source)
    """
    setRequestHeaders :: RequestHeaders -> Request -> Request
    -- in place of all of them
    """  #321 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestHeaders=(list)((map)(_to_header, headers)))  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestHeaders)  #317 (line in Coconut source)


@_coconut_tco  #325 (line in Coconut source)
def getRequestQueryString(req: Request) -> Query:  #325 (line in Coconut source)
    """
    getRequestQueryString :: Request -> Query
    """  #328 (line in Coconut source)
    return _coconut_tail_call_of(parseQuery)(req.queryString)  #329 (line in Coconut source)


#: setRequestQueryString :: Query -> Request -> Request
if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestQueryString)  #325 (line in Coconut source)


setRequestQueryString = setQueryString  #333 (line in Coconut source)


@_coconut_tco  #336 (line in Coconut source)
def addToRequestQueryString(query: Query, req: Request) -> Request:  #336 (line in Coconut source)
    """
    addToRequestQueryString :: Query -> Request -> Request
    -- before what's there already
    """  #340 (line in Coconut source)
    return _coconut_tail_call_of(setQueryString)([*query, *getRequestQueryString(req)], req)  #341 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addToRequestQueryString)  #336 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def setRequestBody(body: RequestBody, req: Request) -> Request:  #344 (line in Coconut source)
    """
    setRequestBody :: RequestBody -> Request -> Request
    """  #347 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestBody=body)  #348 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBody)  #344 (line in Coconut source)


@_coconut_tco  #351 (line in Coconut source)
def setRequestBodyJSON(x: T.Any, req: Request) -> Request:  #351 (line in Coconut source)
    """
    setRequestBodyJSON :: ToJSON a => a -> Request -> Request
    -- (this doesn't change the method, which is probably GET, to POST)
    """  #355 (line in Coconut source)
    return _coconut_tail_call_of((setRequestBody))(RequestBodyLBS(encode(x)),  #356 (line in Coconut source)
        (setRequestHeader)(hContentType, [b"application/json; charset=utf-8",], req))  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyJSON)  #351 (line in Coconut source)


@_coconut_tco  #363 (line in Coconut source)
def setRequestBodyLBS(contents: bytes, req: Request) -> Request:  #363 (line in Coconut source)
    """
    setRequestBodyLBS :: ByteString -> Request -> Request
    """  #366 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBody)(RequestBodyLBS(contents), req)  #367 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyLBS)  #363 (line in Coconut source)


@_coconut_tco  #370 (line in Coconut source)
def setRequestBodySource(size: int, source: Source[bytes], req: Request) -> Request:  #370 (line in Coconut source)
    """
    setRequestBodySource :: Int64 -> ConduitM () ByteString IO () -> Request -> Request
    -- given how long it is
    """  #374 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBody)(requestBodySource(size, source), req)  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodySource)  #370 (line in Coconut source)


@_coconut_tco  #378 (line in Coconut source)
def setRequestBodyFile(path: str, req: Request) -> Request:  #378 (line in Coconut source)
    """
    setRequestBodyFile :: FilePath -> Request -> Request
    """  #381 (line in Coconut source)
    return _coconut_tail_call_of(setRequestBody)(RequestBodyIO(streamFile(path)), req)  #382 (line in Coconut source)


#: setRequestBodyURLEncoded :: [(ByteString, ByteString)] -> Request -> Request
#: -- what's in a form, with the method set to POST
if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyFile)  #378 (line in Coconut source)


setRequestBodyURLEncoded = urlEncodedBody  #387 (line in Coconut source)

#: setRequestBasicAuth :: ByteString -> ByteString -> Request -> Request
setRequestBasicAuth = applyBasicAuth  #390 (line in Coconut source)

#: setRequestBearerAuth :: ByteString -> Request -> Request
setRequestBearerAuth = applyBearerAuth  #393 (line in Coconut source)


@_coconut_tco  #396 (line in Coconut source)
def setRequestManager(manager: Manager, req: Request) -> Request:  #396 (line in Coconut source)
    """
    setRequestManager :: Manager -> Request -> Request
    -- instead of the one that they all share
    """  #400 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestManagerOverride=Just(manager))  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestManager)  #396 (line in Coconut source)


@_coconut_tco  #404 (line in Coconut source)
def setRequestProxy(proxy: Maybe[Proxy], req: Request) -> Request:  #404 (line in Coconut source)
    """
    setRequestProxy :: Maybe Proxy -> Request -> Request
    """  #407 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(proxy=proxy)  #408 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestProxy)  #404 (line in Coconut source)


@_coconut_tco  #411 (line in Coconut source)
def setRequestResponseTimeout(timeout: ResponseTimeout, req: Request) -> Request:  #411 (line in Coconut source)
    """
    setRequestResponseTimeout :: ResponseTimeout -> Request -> Request
    -- such as responseTimeoutMicro(5 * 10**6), from Network.HTTP.Client
    """  #415 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(responseTimeout=timeout)  #416 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestResponseTimeout)  #411 (line in Coconut source)


def getResponseStatus(res: Response[T.Any]) -> Status:  #422 (line in Coconut source)
    """
    getResponseStatus :: Response a -> Status
    """  #425 (line in Coconut source)
    return res.responseStatus  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseStatus)  #422 (line in Coconut source)


def getResponseStatusCode(res: Response[T.Any]) -> int:  #429 (line in Coconut source)
    """
    getResponseStatusCode :: Response a -> Int
    """  #432 (line in Coconut source)
    return res.responseStatus.statusCode  #433 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseStatusCode)  #429 (line in Coconut source)


@_coconut_tco  #436 (line in Coconut source)
def getResponseHeader(name: _Name, res: Response[T.Any]) -> _coconut.typing.Sequence[bytes]:  #436 (line in Coconut source)
    """
    getResponseHeader :: HeaderName -> Response a -> [ByteString]
    """  #439 (line in Coconut source)
    return _coconut_tail_call_of(_values)(name, res.responseHeaders)  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseHeader)  #436 (line in Coconut source)


def getResponseHeaders(res: Response[T.Any]) -> ResponseHeaders:  #443 (line in Coconut source)
    """
    getResponseHeaders :: Response a -> [(HeaderName, ByteString)]
    """  #446 (line in Coconut source)
    return res.responseHeaders  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseHeaders)  #443 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #450 (line in Coconut source)

def getResponseBody(res: Response[_coconut_typevar_A_2]) -> _coconut_typevar_A_2:  #450 (line in Coconut source)
    """
    getResponseBody :: Response a -> a
    """  #453 (line in Coconut source)
    return res.responseBody  #454 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getResponseBody)  #450 (line in Coconut source)


__all__ = [  #457 (line in Coconut source)
    "HttpException",  #458 (line in Coconut source)
    "HttpExceptionRequest",  #459 (line in Coconut source)
    "InvalidUrlException",  #460 (line in Coconut source)
    "Proxy",  #461 (line in Coconut source)
    "Request",  #462 (line in Coconut source)
    "Response",  #463 (line in Coconut source)
    "defaultRequest",  #464 (line in Coconut source)
    "parseRequest",  #465 (line in Coconut source)
    "parseRequest_",  #466 (line in Coconut source)
    "setRequestCheckStatus",  #467 (line in Coconut source)
    "setRequestIgnoreStatus",  #468 (line in Coconut source)
    "Header",  #469 (line in Coconut source)
    "Query",  #470 (line in Coconut source)
    "QueryItem",  #471 (line in Coconut source)
    "RequestHeaders",  #472 (line in Coconut source)
    "ResponseHeaders",  #473 (line in Coconut source)
    "httpBS",  #474 (line in Coconut source)
    "httpLBS",  #475 (line in Coconut source)
    "httpLbs",  #476 (line in Coconut source)
    "httpNoBody",  #477 (line in Coconut source)
    "JSONException",  #478 (line in Coconut source)
    "JSONParseException",  #479 (line in Coconut source)
    "JSONConversionException",  #480 (line in Coconut source)
    "httpJSONEither",  #481 (line in Coconut source)
    "httpJSON",  #482 (line in Coconut source)
    "withResponse",  #483 (line in Coconut source)
    "httpSink",  #484 (line in Coconut source)
    "httpSource",  #485 (line in Coconut source)
    "parseRequestThrow",  #486 (line in Coconut source)
    "parseRequestThrow_",  #487 (line in Coconut source)
    "setRequestMethod",  #488 (line in Coconut source)
    "setRequestSecure",  #489 (line in Coconut source)
    "setRequestHost",  #490 (line in Coconut source)
    "setRequestPort",  #491 (line in Coconut source)
    "setRequestPath",  #492 (line in Coconut source)
    "addRequestHeader",  #493 (line in Coconut source)
    "getRequestHeader",  #494 (line in Coconut source)
    "setRequestHeader",  #495 (line in Coconut source)
    "setRequestHeaders",  #496 (line in Coconut source)
    "getRequestQueryString",  #497 (line in Coconut source)
    "setRequestQueryString",  #498 (line in Coconut source)
    "addToRequestQueryString",  #499 (line in Coconut source)
    "setRequestBody",  #500 (line in Coconut source)
    "setRequestBodyJSON",  #501 (line in Coconut source)
    "setRequestBodyLBS",  #502 (line in Coconut source)
    "setRequestBodySource",  #503 (line in Coconut source)
    "setRequestBodyFile",  #504 (line in Coconut source)
    "setRequestBodyURLEncoded",  #505 (line in Coconut source)
    "setRequestBasicAuth",  #506 (line in Coconut source)
    "setRequestBearerAuth",  #507 (line in Coconut source)
    "setRequestManager",  #508 (line in Coconut source)
    "setRequestProxy",  #509 (line in Coconut source)
    "setRequestResponseTimeout",  #510 (line in Coconut source)
    "getResponseStatus",  #511 (line in Coconut source)
    "getResponseStatusCode",  #512 (line in Coconut source)
    "getResponseHeader",  #513 (line in Coconut source)
    "getResponseHeaders",  #514 (line in Coconut source)
    "getResponseBody",  #515 (line in Coconut source)
    "RequestBodyBS"]  #516 (line in Coconut source)
