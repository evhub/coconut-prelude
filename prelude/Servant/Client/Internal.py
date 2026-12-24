#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xe58ff571

# Compiled with Coconut version 3.4.0-post_dev37
# This file was compiled from ../../../prelude-source/Servant/Client/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Client.Internal: turning a route's arguments into a request, and the
response into a result. What's meant to be used is exported by Servant.Client.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev37', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #13 (line in Coconut source)
from prelude.Control.Exception import finally_  #14 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #16 (line in Coconut source)
from prelude.Data.ByteString.Base64 import encode as encodeBase64  #17 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #18 (line in Coconut source)
from prelude.Data.Conduit import fuse  #18 (line in Coconut source)
from prelude.Data.List import lookup  #19 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #20 (line in Coconut source)
import prelude.Network.HTTP.Client as _Client  #21 (line in Coconut source)
from prelude.Network.HTTP.Conduit import bodyReaderSource  #22 (line in Coconut source)
from prelude.Network.HTTP.Conduit import requestBodySourceChunked  #22 (line in Coconut source)
from prelude.Network.HTTP.Media import MediaType  #23 (line in Coconut source)
from prelude.Network.HTTP.Media import matches  #23 (line in Coconut source)
from prelude.Network.HTTP.Media import parseAccept  #23 (line in Coconut source)
from prelude.Network.HTTP.Media import renderHeader  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAccept  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import renderStdMethod  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #26 (line in Coconut source)
import prelude.Servant.API.Internal as _A  #27 (line in Coconut source)
from prelude.Servant.API.ContentTypes import Accept  #28 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  #28 (line in Coconut source)
from prelude.Servant.API.ContentTypes import contentType  #28 (line in Coconut source)
from prelude.Servant.API.Modifiers import isRequired  #29 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import Headers  #30 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeadersOf  #30 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import buildHeadersTo  #30 (line in Coconut source)
from prelude.Servant.API.Stream import toSourceIO  #31 (line in Coconut source)
from prelude.Servant.Internal import BaseUrl  #32 (line in Coconut source)
from prelude.Servant.Internal import ClientEnv  #32 (line in Coconut source)
from prelude.Servant.Internal import ClientM  #32 (line in Coconut source)
from prelude.Servant.Internal import ConnectionError  #32 (line in Coconut source)
from prelude.Servant.Internal import DecodeFailure  #32 (line in Coconut source)
from prelude.Servant.Internal import FailureResponse  #32 (line in Coconut source)
from prelude.Servant.Internal import Https  #32 (line in Coconut source)
from prelude.Servant.Internal import InvalidContentTypeHeader  #32 (line in Coconut source)
from prelude.Servant.Internal import Request  #32 (line in Coconut source)
from prelude.Servant.Internal import Response  #32 (line in Coconut source)
from prelude.Servant.Internal import UnsupportedContentType  #32 (line in Coconut source)
from prelude.Web.HttpApiData import toHeader  #45 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #45 (line in Coconut source)
from prelude.Web.HttpApiData import toUrlPiece  #45 (line in Coconut source)

# Requests:


@_coconut_tco  #50 (line in Coconut source)
def appendToPath(piece: str, req: Request) -> Request:  #50 (line in Coconut source)
    """
    appendToPath :: Builder -> Request -> Request
    -- (given a piece of the path that isn't encoded yet)
    """  #54 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestPath=req.requestPath + b"/" + urlEncode(False, piece.encode()))  #55 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendToPath)  #50 (line in Coconut source)


@_coconut_tco  #58 (line in Coconut source)
def appendToQueryString(name: str, value: Maybe[str], req: Request) -> Request:  #58 (line in Coconut source)
    """
    appendToQueryString :: Text -> Maybe ByteString -> Request -> Request
    """  #61 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestQueryString=(*req.requestQueryString, (name.encode(), fmap(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), value))))  #62 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendToQueryString)  #58 (line in Coconut source)


@_coconut_tco  #65 (line in Coconut source)
def addHeader(name: T.Any, value: T.Any, req: Request) -> Request:  #65 (line in Coconut source)
    """
    addHeader :: ToHttpApiData a => HeaderName -> a -> Request -> Request
    """  #68 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestHeaders=(*req.requestHeaders, (_header_name(name), toHeader(value))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #65 (line in Coconut source)


@_coconut_tco  #72 (line in Coconut source)
def setRequestBody(body: T.Any, media: MediaType, req: Request) -> Request:  #72 (line in Coconut source)
    """
    setRequestBody :: RequestBody -> MediaType -> Request -> Request
    -- the body is bytes, or a conduit of them
    """  #76 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestBody=Just((body, media)))  #77 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBody)  #72 (line in Coconut source)


@_coconut_tco  #80 (line in Coconut source)
def basicAuthReq(user: _A.BasicAuthData, req: Request) -> Request:  #80 (line in Coconut source)
    """
    basicAuthReq :: BasicAuthData -> Request -> Request
    """  #83 (line in Coconut source)
    return _coconut_tail_call_of(addHeader)(hAuthorization, b"Basic " + encodeBase64(user.basicAuthUsername + b":" + user.basicAuthPassword), req)  #84 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicAuthReq)  #80 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _optional(mods: T.Any, x: T.Any) -> T.List[T.Any]:  #87 (line in Coconut source)
    """The argument for a query parameter or header, if there is one."""  #88 (line in Coconut source)
    if isRequired(mods):  #89 (line in Coconut source)
        return [x,]  #89 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda value: [value,], x)  #89 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #87 (line in Coconut source)


if TYPE_CHECKING:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    def addToRequest(part: T.Any, args: T.Tuple[T.Any, ...], req: Request) -> Request:  #92 (line in Coconut source)
        """
    What a part of a route does to a request, given its argument if it has one.
    For one of your own, define an __addToRequest__(req, *args) method.
    """  #92 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #102 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.QueryString, '_A.QueryString', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _A.HeaderOf, '_A.HeaderOf', 3)  # type: _coconut_matched_fields  #108 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _A.ReqBodyOf, '_A.ReqBodyOf', 3)  # type: _coconut_matched_fields  #110 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _A.StreamBody, '_A.StreamBody', 3)  # type: _coconut_matched_fields  #111 (line in Coconut source)
        _coconut_case_part_0 = part  #98 (line in Coconut source)
        if (defines)(_coconut_case_part_0, "__addToRequest__"):  #98 (line in Coconut source)
            return method(_coconut_case_part_0, "__addToRequest__")(req, *args)  #98 (line in Coconut source)
        if _coconut.isinstance(part, str):  #99 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #99 (line in Coconut source)
            return appendToPath(_coconut_case_name_0, req)  #99 (line in Coconut source)
        _coconut_case_item_0 = part  #100 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.CaptureOf, _coconut.typing.cast(_A.CaptureOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #100 (line in Coconut source)
        _coconut_case_item_1 = args  #100 (line in Coconut source)
        if _coconut.bool():  #100 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #100 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #100 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #100 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #100 (line in Coconut source)
            return appendToPath(toUrlPiece(_coconut_case_x_0), req)  #100 (line in Coconut source)
        _coconut_case_item_2 = part  #101 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.CaptureAll, _coconut.typing.cast(_A.CaptureAll, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #101 (line in Coconut source)
        _coconut_case_item_3 = args  #101 (line in Coconut source)
        if _coconut.bool():  #101 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #101 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #101 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #101 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #101 (line in Coconut source)
            return reduce(lambda req, x: appendToPath(toUrlPiece(x), req), _coconut_case_xs_0, req)  #101 (line in Coconut source)
        _coconut_case_item_4 = part  #102 (line in Coconut source)
        _coconut_case_item_5 = args  #102 (line in Coconut source)
        if _coconut.bool():  #102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _A.QueryParamOf)  #102 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #102 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #102 (line in Coconut source)
            _coconut_case_mods_0 = _coconut.fields_of(_A.QueryParamOf)(_coconut_case_item_4)[0]  #102 (line in Coconut source)
            _coconut_case_name_1 = _coconut.fields_of(_A.QueryParamOf)(_coconut_case_item_4)[1]  #102 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #102 (line in Coconut source)
            return reduce(lambda req, x: appendToQueryString(_coconut_case_name_1, Just(toQueryParam(x)), req), _optional(_coconut_case_mods_0, _coconut_case_x_1), req)  #103 (line in Coconut source)
        _coconut_case_item_6 = part  #104 (line in Coconut source)
        _coconut_case_item_7 = args  #104 (line in Coconut source)
        if _coconut.bool():  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _A.QueryParams)  #104 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #104 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #104 (line in Coconut source)
            _coconut_case_name_2 = _coconut.fields_of(_A.QueryParams)(_coconut_case_item_6)[0]  #104 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #104 (line in Coconut source)
            return reduce(lambda req, x: appendToQueryString(_coconut_case_name_2, Just(toQueryParam(x)), req), _coconut_case_xs_1, req)  #105 (line in Coconut source)
        _coconut_case_item_8 = part  #106 (line in Coconut source)
        _coconut_case_item_9 = args  #106 (line in Coconut source)
        if _coconut.bool():  #106 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _A.QueryFlag)  #106 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #106 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 1  #106 (line in Coconut source)
            _coconut_case_name_3 = _coconut.fields_of(_A.QueryFlag)(_coconut_case_item_8)[0]  #106 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #106 (line in Coconut source)
            return appendToQueryString(_coconut_case_name_3, nothing, req) if _coconut_case_x_2 else req  #106 (line in Coconut source)
        _coconut_case_item_10 = part  #107 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.QueryString, _coconut.typing.cast(_A.QueryString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #107 (line in Coconut source)
        _coconut_case_item_11 = args  #107 (line in Coconut source)
        if _coconut.bool():  #107 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_2)  #107 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #107 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 1  #107 (line in Coconut source)
            query = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #107 (line in Coconut source)
            return req._replace(requestQueryString=(*req.requestQueryString, *query))  #107 (line in Coconut source)
        _coconut_case_item_12 = part  #108 (line in Coconut source)
        _coconut_case_item_13 = args  #108 (line in Coconut source)
        if _coconut.bool():  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _A.HeaderOf)  #108 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #108 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 1  #108 (line in Coconut source)
            _coconut_case_mods_1 = _coconut.fields_of(_A.HeaderOf)(_coconut_case_item_12)[0]  #108 (line in Coconut source)
            _coconut_case_name_4 = _coconut.fields_of(_A.HeaderOf)(_coconut_case_item_12)[1]  #108 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #108 (line in Coconut source)
            return reduce(lambda req, x: addHeader(_coconut_case_name_4, x, req), _optional(_coconut_case_mods_1, _coconut_case_x_3), req)  #109 (line in Coconut source)
        _coconut_case_item_14 = part  #110 (line in Coconut source)
        _coconut_case_item_15 = args  #110 (line in Coconut source)
        if _coconut.bool():  #110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _A.ReqBodyOf)  #110 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence)  #110 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 1  #110 (line in Coconut source)
            ctypes = _coconut.fields_of(_A.ReqBodyOf)(_coconut_case_item_14)[1]  #110 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #110 (line in Coconut source)
            return setRequestBody(ctypes[0].mimeRender(_coconut_case_x_4), contentType(ctypes[0]), req)  #110 (line in Coconut source)
        _coconut_case_item_16 = part  #111 (line in Coconut source)
        _coconut_case_item_17 = args  #111 (line in Coconut source)
        if _coconut.bool():  #111 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _A.StreamBody)  #111 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #111 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 1  #111 (line in Coconut source)
            framing = _coconut.fields_of(_A.StreamBody)(_coconut_case_item_16)[0]  #111 (line in Coconut source)
            ctype = _coconut.fields_of(_A.StreamBody)(_coconut_case_item_16)[1]  #111 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #111 (line in Coconut source)
            return setRequestBody(fuse(toSourceIO(_coconut_case_xs_2), framing.framingRender(ctype.mimeRender)), contentType(ctype), req)  #112 (line in Coconut source)
        _coconut_case_item_18 = part  #113 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.BasicAuth, _coconut.typing.cast(_A.BasicAuth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #113 (line in Coconut source)
        _coconut_case_item_19 = args  #113 (line in Coconut source)
        if _coconut.bool():  #113 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_18, _coconut_case_instance_3)  #113 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _coconut.abc.Sequence)  #113 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_19) == 1  #113 (line in Coconut source)
            user = _coconut_case_item_19[0]  # pyright: ignore[reportGeneralTypeIssues]  #113 (line in Coconut source)
            return basicAuthReq(user, req)  #113 (line in Coconut source)
        _coconut_case_item_20 = part  #114 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.AuthProtect, _coconut.typing.cast(_A.AuthProtect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #114 (line in Coconut source)
        _coconut_case_item_21 = args  #114 (line in Coconut source)
        if _coconut.bool():  #114 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_20, _coconut_case_instance_4)  #114 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #114 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 1  #114 (line in Coconut source)
            auth = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #114 (line in Coconut source)
            return auth.authenticate(auth.authClientData, req)  #114 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 0:  #115 (line in Coconut source)
            return req  #115 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #116 (line in Coconut source)
        return noInstance("HasClient", _coconut_case_part_1)  #116 (line in Coconut source)


else:  #92 (line in Coconut source)
    @_coconut_tco  #92 (line in Coconut source)
    @_coconut_match_params('0 part, args, req', {"part": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "req": 'Request', "return": 'Request'})  #96 (line in Coconut source)
    def addToRequest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #92 (line in Coconut source)
        """
    What a part of a route does to a request, given its argument if it has one.
    For one of your own, define an __addToRequest__(req, *args) method.
    """  #92 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #92 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #92 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #92 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #92 (line in Coconut source)
        if not _coconut_match_check_0:  #98 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #98 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #98 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #98 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #98 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #98 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_0  #98 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_1  #98 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_2  #98 (line in Coconut source)
                if not _coconut_match_kwargs:  #98 (line in Coconut source)
                    _coconut_match_check_0 = True  #98 (line in Coconut source)
            if _coconut_match_check_0:  #98 (line in Coconut source)
                part = _coconut_match_set_name_part  #98 (line in Coconut source)
                args = _coconut_match_set_name_args  #98 (line in Coconut source)
                req = _coconut_match_set_name_req  #98 (line in Coconut source)
                if (defines)(part, "__addToRequest__"):  #98 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__addToRequest__"))(req, *args)  #98 (line in Coconut source)
                else:  #98 (line in Coconut source)
                    _coconut_match_check_0 = False  #98 (line in Coconut source)

        if not _coconut_match_check_0:  #99 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #99 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #99 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #99 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #99 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #99 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_3  #99 (line in Coconut source)
                    if not _coconut_match_kwargs:  #99 (line in Coconut source)
                        _coconut_match_check_0 = True  #99 (line in Coconut source)
            if _coconut_match_check_0:  #99 (line in Coconut source)
                name = _coconut_match_set_name_name  #99 (line in Coconut source)
                req = _coconut_match_set_name_req  #99 (line in Coconut source)

                return _coconut_tail_call_of(appendToPath)(name, req)  #99 (line in Coconut source)

        if not _coconut_match_check_0:  #100 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #100 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #100 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureOf):  #100 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #100 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #100 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #100 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #100 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_5  #100 (line in Coconut source)
                        if not _coconut_match_kwargs:  #100 (line in Coconut source)
                            _coconut_match_check_0 = True  #100 (line in Coconut source)
            if _coconut_match_check_0:  #100 (line in Coconut source)
                x = _coconut_match_set_name_x  #100 (line in Coconut source)
                req = _coconut_match_set_name_req  #100 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #100 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #100 (line in Coconut source)

                return _coconut_tail_call_of(appendToPath)(toUrlPiece(x), req)  #100 (line in Coconut source)

        if not _coconut_match_check_0:  #101 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #101 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #101 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureAll):  #101 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #101 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #101 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 1):  #101 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_6[0]  #101 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_7  #101 (line in Coconut source)
                        if not _coconut_match_kwargs:  #101 (line in Coconut source)
                            _coconut_match_check_0 = True  #101 (line in Coconut source)
            if _coconut_match_check_0:  #101 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #101 (line in Coconut source)
                req = _coconut_match_set_name_req  #101 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #101 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #101 (line in Coconut source)

                return reduce(lambda req, x: appendToPath(toUrlPiece(x), req), xs, req)  #101 (line in Coconut source)

        if not _coconut_match_check_0:  #102 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #102 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #102 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #102 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #102 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #102 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, _A.QueryParamOf)) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 1):  #102 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #102 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9[0]  #102 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_10  #102 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #102 (line in Coconut source)
                        _coconut_match_set_name_mods = _coconut_match_temp_11[0]  #102 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[1]  #102 (line in Coconut source)
                        if not _coconut_match_kwargs:  #102 (line in Coconut source)
                            _coconut_match_check_0 = True  #102 (line in Coconut source)
            if _coconut_match_check_0:  #102 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #102 (line in Coconut source)
                name = _coconut_match_set_name_name  #102 (line in Coconut source)
                x = _coconut_match_set_name_x  #102 (line in Coconut source)
                req = _coconut_match_set_name_req  #102 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #102 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #102 (line in Coconut source)

                return reduce(lambda req, x: appendToQueryString(name, Just(toQueryParam(x)), req), _optional(mods, x), req)  #103 (line in Coconut source)

        if not _coconut_match_check_0:  #104 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #104 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #104 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #104 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #104 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #104 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, _A.QueryParams)) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 1):  #104 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #104 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_13[0]  #104 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_14  #104 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #104 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #104 (line in Coconut source)
                        if not _coconut_match_kwargs:  #104 (line in Coconut source)
                            _coconut_match_check_0 = True  #104 (line in Coconut source)
            if _coconut_match_check_0:  #104 (line in Coconut source)
                name = _coconut_match_set_name_name  #104 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #104 (line in Coconut source)
                req = _coconut_match_set_name_req  #104 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #104 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #104 (line in Coconut source)

                return reduce(lambda req, x: appendToQueryString(name, Just(toQueryParam(x)), req), xs, req)  #105 (line in Coconut source)

        if not _coconut_match_check_0:  #106 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #106 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #106 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #106 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #106 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #106 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, _A.QueryFlag)) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 1):  #106 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_16, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #106 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17[0]  #106 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_18  #106 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #106 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_19[0]  #106 (line in Coconut source)
                        if not _coconut_match_kwargs:  #106 (line in Coconut source)
                            _coconut_match_check_0 = True  #106 (line in Coconut source)
            if _coconut_match_check_0:  #106 (line in Coconut source)
                name = _coconut_match_set_name_name  #106 (line in Coconut source)
                x = _coconut_match_set_name_x  #106 (line in Coconut source)
                req = _coconut_match_set_name_req  #106 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #106 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #106 (line in Coconut source)

                if x:  #106 (line in Coconut source)
                    return _coconut_tail_call_of(appendToQueryString)(name, nothing, req)  #106 (line in Coconut source)
                return req  #106 (line in Coconut source)

        if not _coconut_match_check_0:  #107 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #107 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #107 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #107 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #107 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #107 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, _A.QueryString)) and ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 1):  #107 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_20, _A.QueryString, '_A.QueryString', 0)  # type: _coconut_matched_fields  #107 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_21[0]  #107 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_22  #107 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #107 (line in Coconut source)
                        if not _coconut_match_kwargs:  #107 (line in Coconut source)
                            _coconut_match_check_0 = True  #107 (line in Coconut source)
            if _coconut_match_check_0:  #107 (line in Coconut source)
                query = _coconut_match_set_name_query  #107 (line in Coconut source)
                req = _coconut_match_set_name_req  #107 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #107 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #107 (line in Coconut source)

                return _coconut_tail_call_of(req._replace)(requestQueryString=(*req.requestQueryString, *query))  #107 (line in Coconut source)

        if not _coconut_match_check_0:  #108 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #108 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #108 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #108 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #108 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #108 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, _A.HeaderOf)) and ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 1):  #108 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_24, _A.HeaderOf, '_A.HeaderOf', 3)  # type: _coconut_matched_fields  #108 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25[0]  #108 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_26  #108 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #108 (line in Coconut source)
                        _coconut_match_set_name_mods = _coconut_match_temp_27[0]  #108 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_27[1]  #108 (line in Coconut source)
                        if not _coconut_match_kwargs:  #108 (line in Coconut source)
                            _coconut_match_check_0 = True  #108 (line in Coconut source)
            if _coconut_match_check_0:  #108 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #108 (line in Coconut source)
                name = _coconut_match_set_name_name  #108 (line in Coconut source)
                x = _coconut_match_set_name_x  #108 (line in Coconut source)
                req = _coconut_match_set_name_req  #108 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #108 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #108 (line in Coconut source)

                return reduce(lambda req, x: addHeader(name, x, req), _optional(mods, x), req)  #109 (line in Coconut source)

        if not _coconut_match_check_0:  #110 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #110 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #110 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #110 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #110 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #110 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_28, _A.ReqBodyOf)) and ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 1):  #110 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_28, _A.ReqBodyOf, '_A.ReqBodyOf', 3)  # type: _coconut_matched_fields  #110 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29[0]  #110 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_30  #110 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #110 (line in Coconut source)
                        _coconut_match_set_name_ctypes = _coconut_match_temp_31[1]  #110 (line in Coconut source)
                        if not _coconut_match_kwargs:  #110 (line in Coconut source)
                            _coconut_match_check_0 = True  #110 (line in Coconut source)
            if _coconut_match_check_0:  #110 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #110 (line in Coconut source)
                x = _coconut_match_set_name_x  #110 (line in Coconut source)
                req = _coconut_match_set_name_req  #110 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #110 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #110 (line in Coconut source)

                return _coconut_tail_call_of(setRequestBody)(ctypes[0].mimeRender(x), contentType(ctypes[0]), req)  #110 (line in Coconut source)

        if not _coconut_match_check_0:  #111 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #111 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #111 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #111 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #111 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #111 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_32, _A.StreamBody)) and ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 1):  #111 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_32, _A.StreamBody, '_A.StreamBody', 3)  # type: _coconut_matched_fields  #111 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_33[0]  #111 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_34  #111 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #111 (line in Coconut source)
                        _coconut_match_set_name_framing = _coconut_match_temp_35[0]  #111 (line in Coconut source)
                        _coconut_match_set_name_ctype = _coconut_match_temp_35[1]  #111 (line in Coconut source)
                        if not _coconut_match_kwargs:  #111 (line in Coconut source)
                            _coconut_match_check_0 = True  #111 (line in Coconut source)
            if _coconut_match_check_0:  #111 (line in Coconut source)
                framing = _coconut_match_set_name_framing  #111 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #111 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #111 (line in Coconut source)
                req = _coconut_match_set_name_req  #111 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #111 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #111 (line in Coconut source)

                return _coconut_tail_call_of(setRequestBody)(fuse(toSourceIO(xs), framing.framingRender(ctype.mimeRender)), contentType(ctype), req)  #112 (line in Coconut source)

        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.BasicAuth):  #113 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #113 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #113 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 1):  #113 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_36[0]  #113 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_37  #113 (line in Coconut source)
                        if not _coconut_match_kwargs:  #113 (line in Coconut source)
                            _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                user = _coconut_match_set_name_user  #113 (line in Coconut source)
                req = _coconut_match_set_name_req  #113 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #113 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #113 (line in Coconut source)

                return _coconut_tail_call_of(basicAuthReq)(user, req)  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #114 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #114 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #114 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.AuthProtect):  #114 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1]  #114 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #114 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 1):  #114 (line in Coconut source)
                        _coconut_match_set_name_auth = _coconut_match_temp_38[0]  #114 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_39  #114 (line in Coconut source)
                        if not _coconut_match_kwargs:  #114 (line in Coconut source)
                            _coconut_match_check_0 = True  #114 (line in Coconut source)
            if _coconut_match_check_0:  #114 (line in Coconut source)
                auth = _coconut_match_set_name_auth  #114 (line in Coconut source)
                req = _coconut_match_set_name_req  #114 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #114 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #114 (line in Coconut source)

                return _coconut_tail_call_of(auth.authenticate)(auth.authClientData, req)  #114 (line in Coconut source)

        if not _coconut_match_check_0:  #115 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #115 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #115 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #115 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #115 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 0):  #115 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_41  #115 (line in Coconut source)
                    if not _coconut_match_kwargs:  #115 (line in Coconut source)
                        _coconut_match_check_0 = True  #115 (line in Coconut source)
            if _coconut_match_check_0:  #115 (line in Coconut source)
                req = _coconut_match_set_name_req  #115 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #115 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #115 (line in Coconut source)

                return req  #115 (line in Coconut source)

        if not _coconut_match_check_0:  #116 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #116 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs):  #116 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_args[0]  #116 (line in Coconut source)
                if not _coconut_match_kwargs:  #116 (line in Coconut source)
                    _coconut_match_check_0 = True  #116 (line in Coconut source)
            if _coconut_match_check_0:  #116 (line in Coconut source)
                part = _coconut_match_set_name_part  #116 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasClient", part)  #116 (line in Coconut source)



        if _coconut_match_check_0 is False:  #92 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addToRequest:', _coconut_match_args, _coconut_match_kwargs)  #92 (line in Coconut source)




def _query_item(name: bytes, value: Maybe[bytes]) -> bytes:  #119 (line in Coconut source)
    return urlEncode(True, name) + maybe(b"", lambda x: b"=" + urlEncode(True, x), value)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_item)  #119 (line in Coconut source)


@_coconut_tco  #123 (line in Coconut source)
def defaultMakeClientRequest(base: BaseUrl, req: Request) -> IO[_Client.Request]:  #123 (line in Coconut source)
    """
    defaultMakeClientRequest :: BaseUrl -> Request -> IO Client.Request
    -- the request of http-client's that a request is
    """  #127 (line in Coconut source)
    _coconut_where_items_0 = [_query_item(name, value) for name, value in req.requestQueryString]  #139 (line in Coconut source)
    _coconut_where_accept_0 = [(hAccept, renderHeader(req.requestAccept)),] if req.requestAccept else []  #140 (line in Coconut source)
    if TYPE_CHECKING:  #141 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([([(hContentType, renderHeader(media)),]) for [_coconut_wildcard, media] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #141 (line in Coconut source)
    else:  #141 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #141 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #141 (line in Coconut source)
            _coconut_match_check_1 = False  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_match_set_name_media = _coconut_sentinel  #141 (line in Coconut source)
                media = _coconut_sentinel  #141 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #141 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #141 (line in Coconut source)
            if _coconut_match_args_len == 1:  #141 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #141 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #141 (line in Coconut source)
                    _coconut_match_set_name_media = _coconut_match_temp_42[1]  #141 (line in Coconut source)
                    if not _coconut_match_kwargs:  #141 (line in Coconut source)
                        _coconut_match_check_1 = True  #141 (line in Coconut source)
            if _coconut_match_check_1:  #141 (line in Coconut source)
                media = _coconut_match_set_name_media  #141 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #141 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'content = maybe([], (def ((_, media)) => [(hContentType, renderHeader(media))]), req.requestBody)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
            if _coconut_match_check_1 is False:  #141 (line in Coconut source)
                raise _coconut_FunctionMatchError('content = maybe([], (def ((_, media)) => [(hContentType, renderHeader(media))]), req.requestBody)', _coconut_match_args, _coconut_match_kwargs)  #141 (line in Coconut source)
            return [(hContentType, renderHeader(media)),]  #141 (line in Coconut source)

    _coconut_where_content_0 = maybe([], (((lambda _coconut_lambda_arg_0: ([([(hContentType, renderHeader(media)),]) for [_coconut_wildcard, media] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), req.requestBody)  #141 (line in Coconut source)
    _coconut_where_headers_0 = [  #142 (line in Coconut source)
        *_coconut_where_accept_0, *_coconut_where_content_0, *((name, x) for name, x in req.requestHeaders if name not in (hAccept, hContentType))]  #143 (line in Coconut source)


    return _coconut_tail_call_of(IO.__pure__)(_Client.defaultRequest._replace(  #128 (line in Coconut source)
        method=req.requestMethod,  #129 (line in Coconut source)
        secure=base.baseUrlScheme == Https(),  #130 (line in Coconut source)
        host=base.baseUrlHost.encode(),  #131 (line in Coconut source)
        port=base.baseUrlPort,  #132 (line in Coconut source)
        path=base.baseUrlPath.encode() + req.requestPath or b"/",  #133 (line in Coconut source)
        queryString=b"?" + b"&".join(_coconut_where_items_0) if _coconut_where_items_0 else b"",  #134 (line in Coconut source)
        requestHeaders=_coconut_where_headers_0,  #135 (line in Coconut source)
        requestBody=maybe(_Client.RequestBodyBS(b""), _coconut_base_compose(_coconut.operator.itemgetter((0)), (_request_body, 0, False)), req.requestBody),  #136 (line in Coconut source)
        requestVersion=req.requestHttpVersion))  #137 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMakeClientRequest)  #123 (line in Coconut source)


if TYPE_CHECKING:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    def _request_body(body: T.Any) -> _Client.RequestBody:  #147 (line in Coconut source)

        if _coconut.isinstance(body, bytes):  #149 (line in Coconut source)
            _coconut_case_body_0 = body  #149 (line in Coconut source)
            return _Client.RequestBodyBS(_coconut_case_body_0)  #149 (line in Coconut source)
        return requestBodySourceChunked(body)  #150 (line in Coconut source)


# Responses:


else:  #147 (line in Coconut source)
    @_coconut_tco  #147 (line in Coconut source)
    @_coconut_match_params('0 body', {"body": 'T.Any', "return": '_Client.RequestBody'})  #148 (line in Coconut source)
    def _request_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #147 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #147 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #147 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #147 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #147 (line in Coconut source)
        if not _coconut_match_check_2:  #149 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #149 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("body" in _coconut_match_kwargs)):  #149 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("body")  #149 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, bytes):  #149 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_43  #149 (line in Coconut source)
                    if not _coconut_match_kwargs:  #149 (line in Coconut source)
                        _coconut_match_check_2 = True  #149 (line in Coconut source)
            if _coconut_match_check_2:  #149 (line in Coconut source)
                body = _coconut_match_set_name_body  #149 (line in Coconut source)

                return _coconut_tail_call_of(_Client.RequestBodyBS)(body)  #149 (line in Coconut source)

        if not _coconut_match_check_2:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("body" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("body")  #150 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_44  #150 (line in Coconut source)
                if not _coconut_match_kwargs:  #150 (line in Coconut source)
                    _coconut_match_check_2 = True  #150 (line in Coconut source)
            if _coconut_match_check_2:  #150 (line in Coconut source)
                body = _coconut_match_set_name_body  #150 (line in Coconut source)

                return _coconut_tail_call_of(requestBodySourceChunked)(body)  #150 (line in Coconut source)






        if _coconut_match_check_2 is False:  #147 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _request_body:', _coconut_match_args, _coconut_match_kwargs)  #147 (line in Coconut source)




@_coconut_tco  #156 (line in Coconut source)
def performRequest(open_: T.Any, env: ClientEnv, req: Request) -> IO[T.Any]:  #156 (line in Coconut source)
    """The response that env's server gives, by a function like responseOpenHistory."""  #157 (line in Coconut source)
    return _coconut_tail_call_of((bind))((env.makeClientRequest or defaultMakeClientRequest)(env.baseUrl, req),  #158 (line in Coconut source)
        (lambda request: maybe(  #159 (line in Coconut source)
            fmap(((lambda _coconut_obj: _coconut_obj.hrFinalResponse) if TYPE_CHECKING else _coconut.operator.attrgetter("hrFinalResponse")), open_(request, env.manager)), _coconut_partial(_with_cookies, open_, env, request), env.cookieJar)))  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performRequest)  #156 (line in Coconut source)


@do  #165 (line in Coconut source)
async def _with_cookies(open_: T.Any, env: ClientEnv, req: _Client.Request, jar: T.Any) -> IO[T.Any]:  #166 (line in Coconut source)
    """Sends the cookies in a TVar's jar, and keeps the ones that come back."""  #167 (line in Coconut source)
    before = await readTVarIO(jar)  #168 (line in Coconut source)
    res = (await open_(req._replace(cookieJar=Just(before)), env.manager)).hrFinalResponse  #169 (line in Coconut source)
# (another request might have changed it in the meantime)
    await atomically(modifyTVar(jar, lambda now: (  #171 (line in Coconut source)
        res.responseCookieJar if now == before else (mappend)(now, res.responseCookieJar))))  #172 (line in Coconut source)
    return IO.__pure__(res)  #174 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_cookies)  #165 (line in Coconut source)


@_coconut_tco  #177 (line in Coconut source)
def _whole(req: _Client.Request, manager: T.Any) -> IO[T.Any]:  #177 (line in Coconut source)
    """responseOpenHistory, with all of the body read."""  #178 (line in Coconut source)
    return _coconut_tail_call_of(_Client.withResponseHistory)(req, manager, lambda got: fmap(  #179 (line in Coconut source)
        lambda pieces: got._replace(hrFinalResponse=got.hrFinalResponse._replace(responseBody=b"".join(pieces))),  #180 (line in Coconut source)
        _Client.brConsume(got.hrFinalResponse.responseBody)))  #181 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #177 (line in Coconut source)


@_coconut_tco  #185 (line in Coconut source)
def _received(res: T.Any) -> Response[T.Any]:  #185 (line in Coconut source)
    return _coconut_tail_call_of(Response)(res.responseStatus, res.responseHeaders, res.responseVersion, res.responseBody)  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_received)  #185 (line in Coconut source)


def _is_accepted(statuses: _coconut.typing.Optional[T.Container[int]], code: int) -> bool:  #189 (line in Coconut source)
    return (200 <= code < 300 if statuses is None else code in statuses)  #190 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_accepted)  #189 (line in Coconut source)


@_coconut_tco  #194 (line in Coconut source)
def _clientM(run: _coconut.typing.Callable[[ClientEnv], IO[Either[T.Any, T.Any]]]) -> ClientM[T.Any]:  #194 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: ExceptT(run(env)))  #194 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clientM)  #194 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def runRequestAcceptStatus(statuses: _coconut.typing.Optional[T.Container[int]], req: Request) -> ClientM[Response[bytes]]:  #197 (line in Coconut source)
    """
    runRequestAcceptStatus :: RunClient m => Maybe [Status] -> Request -> m Response
    -- throws a FailureResponse for any other status (or for None, any that
    --  isn't a 2xx), and a ConnectionError if there isn't a response
    """  #202 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: runReaderT(env.middleware(_coconut_partial(_send, statuses))(req), env))  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRequestAcceptStatus)  #197 (line in Coconut source)


@_coconut_tco  #206 (line in Coconut source)
def _send(statuses: T.Any, req: Request) -> ClientM[Response[bytes]]:  #206 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(lambda env: fmap(_coconut_partial(either, _coconut_base_compose(ConnectionError, (Left, 0, False)), _coconut_partial(_check_status, statuses, req)), try_(  #207 (line in Coconut source)
        fmap(_received, performRequest(_whole, env, req)), _Client.HttpException)))  #208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #206 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def _check_status(statuses: T.Any, req: Request, res: Response[bytes]) -> Either[T.Any, Response[bytes]]:  #212 (line in Coconut source)
    if _is_accepted(statuses, res.responseStatusCode.statusCode):  #213 (line in Coconut source)
        return _coconut_tail_call_of(Right)(res)  #213 (line in Coconut source)
    return _coconut_tail_call_of(Left)(FailureResponse(req, res))  #213 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_status)  #212 (line in Coconut source)


@_coconut_tco  #216 (line in Coconut source)
def _opened(req: Request, statuses: T.Any) -> ClientM[Response[T.Any]]:  #216 (line in Coconut source)
    """A response whose body is still to be read (by way of a BodyReader, with what closes it)."""  #217 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(lambda env: fmap(_coconut_partial(either, _coconut_base_compose(ConnectionError, (Left, 0, False)), ident), try_(  #218 (line in Coconut source)
        (bind)(performRequest(_Client.responseOpenHistory, env, req), _coconut_partial(_check_opened, statuses, req)),  #219 (line in Coconut source)
        _Client.HttpException)))  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #216 (line in Coconut source)


@_coconut_tco  #224 (line in Coconut source)
def _check_opened(statuses: T.Any, req: Request, res: T.Any) -> IO[Either[T.Any, T.Any]]:  #224 (line in Coconut source)
    if _is_accepted(statuses, res.responseStatus.statusCode):  #225 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Right(res))  #225 (line in Coconut source)
    return _coconut_tail_call_of(((finally_)(_Client.brConsume(res.responseBody), _Client.responseClose(res))  #226 (line in Coconut source)
        ).__fmap__)(lambda pieces: Left(FailureResponse(req, _received(res._replace(responseBody=b"".join(pieces))))))  #227 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_opened)  #224 (line in Coconut source)


@_coconut_tco  #230 (line in Coconut source)
def _fail(err: T.Any) -> ClientM[T.Any]:  #230 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(const(IO.__pure__(Left(err))))  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #230 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _content_type(res: Response[T.Any]) -> Maybe[MediaType]:  #233 (line in Coconut source)
    return _coconut_tail_call_of(parseAccept)(MediaType, fromMaybe(b"application/octet-stream", lookup(hContentType, res.responseHeaders)))  #234 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content_type)  #233 (line in Coconut source)


@_coconut_tco  #237 (line in Coconut source)
def decodedAs(res: Response[bytes], ctype: T.Type[Accept], tp: T.Any) -> Either[T.Any, T.Any]:  #237 (line in Coconut source)
    """
    decodedAs :: (MimeUnrender ct a, RunClient m) => Response -> Proxy ct -> m a
    -- what's in a response, or the ClientError if it isn't that
    """  #241 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(Left(InvalidContentTypeHeader(res)), _coconut_partial(_decoded, res, ctype, tp), _content_type(res))  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodedAs)  #237 (line in Coconut source)


@_coconut_tco  #245 (line in Coconut source)
def _decoded(res: Response[bytes], ctype: T.Type[Accept], tp: T.Any, media: MediaType) -> Either[T.Any, T.Any]:  #245 (line in Coconut source)
    if any(((matches)(media, accepted) for accepted in ctype.contentTypes())):  #248 (line in Coconut source)
        return _coconut_tail_call_of(either)(lambda message: Left(DecodeFailure(message, res)), Right, ctype.mimeUnrender(tp, res.responseBody))  #247 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #248 (line in Coconut source)
            UnsupportedContentType(media, res))  #249 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #245 (line in Coconut source)


if TYPE_CHECKING:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    def resultOf(tp: T.Any, ctypes: T.Any, res: Response[bytes]) -> Either[T.Any, T.Any]:  #254 (line in Coconut source)
        """
    What's in a response, for an API that has this type for it: headers with
    something else, nothing, or something in the first of the content types.
    """  #254 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #260 (line in Coconut source)
        if _coconut.isinstance(tp, HeadersOf):  #260 (line in Coconut source)
            headers = _coconut.fields_of(HeadersOf)(tp)[0]  #260 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.fields_of(HeadersOf)(tp)[1]  #260 (line in Coconut source)
            return fmap(_coconut_complex_partial(Headers, {1: buildHeadersTo(headers, res.responseHeaders)}, 2, ()), resultOf(_coconut_case_tp_0, ctypes, res))  #261 (line in Coconut source)
        _coconut_case_tp_1 = tp  #262 (line in Coconut source)
        if _coconut_case_tp_1 is NoContent:  #262 (line in Coconut source)
            return Right(NoContent())  #262 (line in Coconut source)
        if _coconut.isinstance(ctypes, _coconut.abc.Sequence) and not _coconut.isinstance(ctypes, (_coconut.str, _coconut.bytes)) and _coconut.len(ctypes) >= 1:  #263 (line in Coconut source)
            ctype = ctypes[0]  # pyright: ignore[reportGeneralTypeIssues]  #263 (line in Coconut source)
            return decodedAs(res, ctype, tp)  #263 (line in Coconut source)


        raise _coconut.NotImplementedError  #254 (line in Coconut source)
else:  #254 (line in Coconut source)
    @_coconut_tco  #254 (line in Coconut source)
    @_coconut_match_params('0 tp, ctypes, res', {"tp": 'T.Any', "ctypes": 'T.Any', "res": 'Response[bytes]', "return": 'Either[T.Any, T.Any]'})  #258 (line in Coconut source)
    def resultOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #254 (line in Coconut source)
        """
    What's in a response, for an API that has this type for it: headers with
    something else, nothing, or something in the first of the content types.
    """  #254 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #254 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #254 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #254 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #254 (line in Coconut source)
        if not _coconut_match_check_3:  #260 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #260 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #260 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #260 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctypes")  #260 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #260 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, HeadersOf):  #260 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_45, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #260 (line in Coconut source)
                    _coconut_match_set_name_ctypes = _coconut_match_temp_46  #260 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_47  #260 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #260 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_48[0]  #260 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_48[1]  #260 (line in Coconut source)
                        if not _coconut_match_kwargs:  #260 (line in Coconut source)
                            _coconut_match_check_3 = True  #260 (line in Coconut source)
            if _coconut_match_check_3:  #260 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #260 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #260 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #260 (line in Coconut source)
                res = _coconut_match_set_name_res  #260 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_complex_partial(Headers, {1: buildHeadersTo(headers, res.responseHeaders)}, 2, ()), resultOf(tp, ctypes, res))  #261 (line in Coconut source)

        if not _coconut_match_check_3:  #262 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #262 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #262 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #262 (line in Coconut source)
                if not _coconut_match_kwargs:  #262 (line in Coconut source)
                    _coconut_match_check_3 = True  #262 (line in Coconut source)
            if _coconut_match_check_3:  #262 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #262 (line in Coconut source)
                if tp is NoContent:  #262 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(NoContent())  #262 (line in Coconut source)
                else:  #262 (line in Coconut source)
                    _coconut_match_check_3 = False  #262 (line in Coconut source)

        if not _coconut_match_check_3:  #263 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #263 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #263 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #263 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #263 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) >= 1):  #263 (line in Coconut source)
                    _coconut_match_set_name_ctype = _coconut_match_temp_49[0]  #263 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_50  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_3 = True  #263 (line in Coconut source)
            if _coconut_match_check_3:  #263 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #263 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #263 (line in Coconut source)
                res = _coconut_match_set_name_res  #263 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #263 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def resultOf:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #263 (line in Coconut source)

                return _coconut_tail_call_of(decodedAs)(res, ctype, tp)  #263 (line in Coconut source)



        if _coconut_match_check_3 is False:  #254 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resultOf:', _coconut_match_args, _coconut_match_kwargs)  #254 (line in Coconut source)




@_coconut_tco  #266 (line in Coconut source)
def _asking(end: T.Any, req: Request) -> Request:  #266 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestMethod=renderStdMethod(end.method), requestAccept=(contentType(end.contentTypes[0]),))  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #266 (line in Coconut source)


@_coconut_tco  #270 (line in Coconut source)
def _then(m: ClientM[T.Any], use: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]]) -> ClientM[T.Any]:  #270 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda res: _clientM(const(IO.__pure__(use(res))))))  #271 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #270 (line in Coconut source)


if TYPE_CHECKING:  #274 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    def runEndpoint(end: T.Any, req: Request) -> T.Any:  #274 (line in Coconut source)
        """
    What a client does at the end of a route, with the request that has been put
    together along it. For one of your own, define a __runEndpoint__(req) method.
    """  #274 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, _A.NoContentVerb, '_A.NoContentVerb', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _A.StreamOf, '_A.StreamOf', 5)  # type: _coconut_matched_fields  #292 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _A.EmptyAPI, '_A.EmptyAPI', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        _coconut_case_end_0 = end  #280 (line in Coconut source)
        if (defines)(_coconut_case_end_0, "__runEndpoint__"):  #280 (line in Coconut source)
            return method(_coconut_case_end_0, "__runEndpoint__")(req)  #280 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #281 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_5):  #281 (line in Coconut source)
            _coconut_case_end_1 = _coconut_sentinel  #281 (line in Coconut source)
            return _then(runRequestAcceptStatus([_coconut_case_end_1.status,], _asking(_coconut_case_end_1, req)), _coconut_partial(resultOf, _coconut_case_end_1.result, _coconut_case_end_1.contentTypes))  #282 (line in Coconut source)
        if _coconut.isinstance(end, _A.NoContentVerb):  #283 (line in Coconut source)
            _coconut_case_verb_0 = _coconut.fields_of(_A.NoContentVerb)(end)[0]  #283 (line in Coconut source)
            return _then(  #284 (line in Coconut source)
                runRequestAcceptStatus([204,], req._replace(requestMethod=renderStdMethod(_coconut_case_verb_0))), const(Right(NoContent())))  #285 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #287 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_6):  #287 (line in Coconut source)
            _coconut_case_end_2 = _coconut_sentinel  #287 (line in Coconut source)
            return _then(runRequestAcceptStatus(_coconut_case_end_2.results.keys(), _asking(_coconut_case_end_2, req)), lambda res: fmap(  #288 (line in Coconut source)
                _coconut_partial(_A.WithStatus, res.responseStatusCode.statusCode),  #289 (line in Coconut source)
                resultOf(_coconut_case_end_2.results[res.responseStatusCode.statusCode], _coconut_case_end_2.contentTypes, res)))  #290 (line in Coconut source)
        if _coconut.isinstance(end, _A.StreamOf):  #292 (line in Coconut source)
            _coconut_case_verb_1 = _coconut.fields_of(_A.StreamOf)(end)[0]  #292 (line in Coconut source)
            status = _coconut.fields_of(_A.StreamOf)(end)[1]  #292 (line in Coconut source)
            framing = _coconut.fields_of(_A.StreamOf)(end)[2]  #292 (line in Coconut source)
            ctype = _coconut.fields_of(_A.StreamOf)(end)[3]  #292 (line in Coconut source)
            tp = _coconut.fields_of(_A.StreamOf)(end)[4]  #292 (line in Coconut source)
            asking = req._replace(requestMethod=renderStdMethod(_coconut_case_verb_1), requestAccept=(contentType(ctype),))  #293 (line in Coconut source)
            read = lambda res: fuse(  #294 (line in Coconut source)
                bracketP(IO.__pure__(res), _Client.responseClose, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.responseBody) if TYPE_CHECKING else _coconut.operator.attrgetter("responseBody")), (bodyReaderSource, 0, False))),  #295 (line in Coconut source)
                framing.framingUnrender(_coconut_partial(ctype.mimeUnrender, tp)))  #296 (line in Coconut source)
            return fmap(read, _opened(asking, [status,]))  #298 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.Raw, _coconut.typing.cast(_A.Raw, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #299 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_7):  #299 (line in Coconut source)
            return lambda verb: runRequestAcceptStatus(None, req._replace(requestMethod=verb))  #299 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.EmptyAPI, _coconut.typing.cast(_A.EmptyAPI, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #300 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_8):  #300 (line in Coconut source)
            return EmptyClient()  #300 (line in Coconut source)
        _coconut_case_end_3 = _coconut_sentinel  #301 (line in Coconut source)
        return noInstance("HasClient", _coconut_case_end_3)  #301 (line in Coconut source)


else:  #274 (line in Coconut source)
    @_coconut_tco  #274 (line in Coconut source)
    @_coconut_match_params('0 end, req', {"end": 'T.Any', "req": 'Request', "return": 'T.Any'})  #278 (line in Coconut source)
    def runEndpoint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #274 (line in Coconut source)
        """
    What a client does at the end of a route, with the request that has been put
    together along it. For one of your own, define a __runEndpoint__(req) method.
    """  #274 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #274 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #274 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #274 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #274 (line in Coconut source)
        if not _coconut_match_check_4:  #280 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #280 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #280 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #280 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_51  #280 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_52  #280 (line in Coconut source)
                if not _coconut_match_kwargs:  #280 (line in Coconut source)
                    _coconut_match_check_4 = True  #280 (line in Coconut source)
            if _coconut_match_check_4:  #280 (line in Coconut source)
                end = _coconut_match_set_name_end  #280 (line in Coconut source)
                req = _coconut_match_set_name_req  #280 (line in Coconut source)
                if (defines)(end, "__runEndpoint__"):  #280 (line in Coconut source)

                    return _coconut_tail_call_of(method(end, "__runEndpoint__"))(req)  #280 (line in Coconut source)
                else:  #280 (line in Coconut source)
                    _coconut_match_check_4 = False  #280 (line in Coconut source)

        if not _coconut_match_check_4:  #281 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #281 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #281 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #281 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #281 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, _A.Verb):  #281 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_53  #281 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_54  #281 (line in Coconut source)
                    if not _coconut_match_kwargs:  #281 (line in Coconut source)
                        _coconut_match_check_4 = True  #281 (line in Coconut source)
            if _coconut_match_check_4:  #281 (line in Coconut source)
                end = _coconut_match_set_name_end  #281 (line in Coconut source)
                req = _coconut_match_set_name_req  #281 (line in Coconut source)

                return _coconut_tail_call_of(_then)(runRequestAcceptStatus([end.status,], _asking(end, req)), _coconut_partial(resultOf, end.result, end.contentTypes))  #282 (line in Coconut source)

        if not _coconut_match_check_4:  #283 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #283 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #283 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, _A.NoContentVerb):  #283 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, _A.NoContentVerb, '_A.NoContentVerb', 1)  # type: _coconut_matched_fields  #283 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_56  #283 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #283 (line in Coconut source)
                        _coconut_match_set_name_verb = _coconut_match_temp_57[0]  #283 (line in Coconut source)
                        if not _coconut_match_kwargs:  #283 (line in Coconut source)
                            _coconut_match_check_4 = True  #283 (line in Coconut source)
            if _coconut_match_check_4:  #283 (line in Coconut source)
                verb = _coconut_match_set_name_verb  #283 (line in Coconut source)
                req = _coconut_match_set_name_req  #283 (line in Coconut source)

                return _coconut_tail_call_of(_then)(  #284 (line in Coconut source)
                    runRequestAcceptStatus([204,], req._replace(requestMethod=renderStdMethod(verb))), const(Right(NoContent())))  #285 (line in Coconut source)

        if not _coconut_match_check_4:  #287 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #287 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #287 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_58, _A.UVerb):  #287 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_58  #287 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_59  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_4 = True  #287 (line in Coconut source)
            if _coconut_match_check_4:  #287 (line in Coconut source)
                end = _coconut_match_set_name_end  #287 (line in Coconut source)
                req = _coconut_match_set_name_req  #287 (line in Coconut source)

                return _coconut_tail_call_of(_then)(runRequestAcceptStatus(end.results.keys(), _asking(end, req)), lambda res: fmap(  #288 (line in Coconut source)
                    _coconut_partial(_A.WithStatus, res.responseStatusCode.statusCode),  #289 (line in Coconut source)
                    resultOf(end.results[res.responseStatusCode.statusCode], end.contentTypes, res)))  #290 (line in Coconut source)

        if not _coconut_match_check_4:  #292 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #292 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #292 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #292 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #292 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, _A.StreamOf):  #292 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, _A.StreamOf, '_A.StreamOf', 5)  # type: _coconut_matched_fields  #292 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_61  #292 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #292 (line in Coconut source)
                        _coconut_match_set_name_verb = _coconut_match_temp_62[0]  #292 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_62[1]  #292 (line in Coconut source)
                        _coconut_match_set_name_framing = _coconut_match_temp_62[2]  #292 (line in Coconut source)
                        _coconut_match_set_name_ctype = _coconut_match_temp_62[3]  #292 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_62[4]  #292 (line in Coconut source)
                        if not _coconut_match_kwargs:  #292 (line in Coconut source)
                            _coconut_match_check_4 = True  #292 (line in Coconut source)
            if _coconut_match_check_4:  #292 (line in Coconut source)
                verb = _coconut_match_set_name_verb  #292 (line in Coconut source)
                status = _coconut_match_set_name_status  #292 (line in Coconut source)
                framing = _coconut_match_set_name_framing  #292 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #292 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #292 (line in Coconut source)
                req = _coconut_match_set_name_req  #292 (line in Coconut source)

                asking = req._replace(requestMethod=renderStdMethod(verb), requestAccept=(contentType(ctype),))  #293 (line in Coconut source)
                read = lambda res: fuse(  #294 (line in Coconut source)
                    bracketP(IO.__pure__(res), _Client.responseClose, _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.responseBody) if TYPE_CHECKING else _coconut.operator.attrgetter("responseBody")), (bodyReaderSource, 0, False))),  #295 (line in Coconut source)
                    framing.framingUnrender(_coconut_partial(ctype.mimeUnrender, tp)))  #296 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(read, _opened(asking, [status,]))  #298 (line in Coconut source)

        if not _coconut_match_check_4:  #299 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #299 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #299 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #299 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #299 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, _A.Raw):  #299 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #299 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_64  #299 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #299 (line in Coconut source)
                        if not _coconut_match_kwargs:  #299 (line in Coconut source)
                            _coconut_match_check_4 = True  #299 (line in Coconut source)
            if _coconut_match_check_4:  #299 (line in Coconut source)
                req = _coconut_match_set_name_req  #299 (line in Coconut source)

                return lambda verb: runRequestAcceptStatus(None, req._replace(requestMethod=verb))  #299 (line in Coconut source)

        if not _coconut_match_check_4:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 2:  #300 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #300 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, _A.EmptyAPI):  #300 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, _A.EmptyAPI, '_A.EmptyAPI', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_4 = True  #300 (line in Coconut source)
            if _coconut_match_check_4:  #300 (line in Coconut source)

                return EmptyClient()  #300 (line in Coconut source)

        if not _coconut_match_check_4:  #301 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #301 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("end" not in _coconut_match_kwargs):  #301 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #301 (line in Coconut source)
                if not _coconut_match_kwargs:  #301 (line in Coconut source)
                    _coconut_match_check_4 = True  #301 (line in Coconut source)
            if _coconut_match_check_4:  #301 (line in Coconut source)
                end = _coconut_match_set_name_end  #301 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasClient", end)  #301 (line in Coconut source)



        if _coconut_match_check_4 is False:  #274 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runEndpoint:', _coconut_match_args, _coconut_match_kwargs)  #274 (line in Coconut source)




class EmptyClient(_coconut.collections.namedtuple("EmptyClient", ())):  #304 (line in Coconut source)
    """
    data EmptyClient = EmptyClient
    """  #307 (line in Coconut source)


    __slots__ = ()  #304 (line in Coconut source)
    _coconut_is_data = True  #304 (line in Coconut source)
    __match_args__ = ()  #304 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #304 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #304 (line in Coconut source)
    def __eq__(self, other):  #304 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #304 (line in Coconut source)
    def __hash__(self):  #304 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #304 (line in Coconut source)
    if not TYPE_CHECKING:  #304 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #304 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #304 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #304 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #304 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #304 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #304 (line in Coconut source)

__all__ = [  #310 (line in Coconut source)
    "appendToPath",  #311 (line in Coconut source)
    "appendToQueryString",  #312 (line in Coconut source)
    "addHeader",  #313 (line in Coconut source)
    "setRequestBody",  #314 (line in Coconut source)
    "basicAuthReq",  #315 (line in Coconut source)
    "addToRequest",  #316 (line in Coconut source)
    "defaultMakeClientRequest",  #317 (line in Coconut source)
    "performRequest",  #318 (line in Coconut source)
    "runRequestAcceptStatus",  #319 (line in Coconut source)
    "decodedAs",  #320 (line in Coconut source)
    "resultOf",  #321 (line in Coconut source)
    "runEndpoint",  #322 (line in Coconut source)
    "EmptyClient"]  #323 (line in Coconut source)
