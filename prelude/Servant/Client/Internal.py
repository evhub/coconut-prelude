#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x85870c06

# Compiled with Coconut version 3.4.0-post_dev39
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
    _coconut_header_info = ('3.4.0-post_dev39', '39', True)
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
from prelude.Network.HTTP.Types.Method import renderStdMethod  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #31 (line in Coconut source)
import prelude.Servant.API.Internal as _A  #32 (line in Coconut source)
from prelude.Servant.API.ContentTypes import Accept  #33 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  #33 (line in Coconut source)
from prelude.Servant.API.ContentTypes import contentType  #33 (line in Coconut source)
from prelude.Servant.API.Modifiers import isRequired  #34 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import Headers  #35 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeadersOf  #35 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import buildHeadersTo  #35 (line in Coconut source)
from prelude.Servant.API.Stream import toSourceIO  #36 (line in Coconut source)
from prelude.Servant.Internal import BaseUrl  #37 (line in Coconut source)
from prelude.Servant.Internal import ClientEnv  #37 (line in Coconut source)
from prelude.Servant.Internal import ClientM  #37 (line in Coconut source)
from prelude.Servant.Internal import ConnectionError  #37 (line in Coconut source)
from prelude.Servant.Internal import DecodeFailure  #37 (line in Coconut source)
from prelude.Servant.Internal import FailureResponse  #37 (line in Coconut source)
from prelude.Servant.Internal import Https  #37 (line in Coconut source)
from prelude.Servant.Internal import InvalidContentTypeHeader  #37 (line in Coconut source)
from prelude.Servant.Internal import Request  #37 (line in Coconut source)
from prelude.Servant.Internal import Response  #37 (line in Coconut source)
from prelude.Servant.Internal import UnsupportedContentType  #37 (line in Coconut source)
from prelude.Web.HttpApiData import toHeader  #50 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #50 (line in Coconut source)
from prelude.Web.HttpApiData import toUrlPiece  #50 (line in Coconut source)

# Requests:


@_coconut_tco  #55 (line in Coconut source)
def appendToPath(piece: str, req: Request) -> Request:  #55 (line in Coconut source)
    """
    appendToPath :: Builder -> Request -> Request
    -- (given a piece of the path that isn't encoded yet)
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestPath=req.requestPath + b"/" + urlEncode(False, piece.encode()))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendToPath)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def appendToQueryString(name: str, value: Maybe[str], req: Request) -> Request:  #63 (line in Coconut source)
    """
    appendToQueryString :: Text -> Maybe ByteString -> Request -> Request
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #67 (line in Coconut source)
        requestQueryString=(  #68 (line in Coconut source)
            *req.requestQueryString, (name.encode(), fmap(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), value))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendToQueryString)  #63 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def addHeader(name: T.Any, value: T.Any, req: Request) -> Request:  #74 (line in Coconut source)
    """
    addHeader :: ToHttpApiData a => HeaderName -> a -> Request -> Request
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #78 (line in Coconut source)
        requestHeaders=(*req.requestHeaders, (_header_name(name), toHeader(value))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #74 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def setRequestBody(body: T.Any, media: MediaType, req: Request) -> Request:  #83 (line in Coconut source)
    """
    setRequestBody :: RequestBody -> MediaType -> Request -> Request
    -- the body is bytes, or a conduit of them
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestBody=Just((body, media)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBody)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def basicAuthReq(user: _A.BasicAuthData, req: Request) -> Request:  #91 (line in Coconut source)
    """
    basicAuthReq :: BasicAuthData -> Request -> Request
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(addHeader)(  #95 (line in Coconut source)
        hAuthorization,  #96 (line in Coconut source)
        b"Basic " + encodeBase64(user.basicAuthUsername + b":" + user.basicAuthPassword),  #97 (line in Coconut source)
        req)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicAuthReq)  #91 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _optional(mods: T.Any, x: T.Any) -> T.List[T.Any]:  #102 (line in Coconut source)
    """The argument for a query parameter or header, if there is one."""  #103 (line in Coconut source)
    if isRequired(mods):  #104 (line in Coconut source)
        return [x,]  #104 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda value: [value,], x)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #102 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def addToRequest(part: T.Any, args: T.Tuple[T.Any, ...], req: Request) -> Request:  #107 (line in Coconut source)
        """
    What a part of a route does to a request, given its argument if it has one.
    For one of your own, define an __addToRequest__(req, *args) method.
    """  #107 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #123 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.QueryString, '_A.QueryString', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _A.HeaderOf, '_A.HeaderOf', 3)  # type: _coconut_matched_fields  #139 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _A.ReqBodyOf, '_A.ReqBodyOf', 3)  # type: _coconut_matched_fields  #141 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _A.StreamBody, '_A.StreamBody', 3)  # type: _coconut_matched_fields  #144 (line in Coconut source)
        _coconut_case_part_0 = part  #113 (line in Coconut source)
        if (defines)(_coconut_case_part_0, "__addToRequest__"):  #116 (line in Coconut source)
            return method(_coconut_case_part_0, "__addToRequest__")(req, *args)  #117 (line in Coconut source)
        if _coconut.isinstance(part, str):  #118 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #118 (line in Coconut source)
            return appendToPath(_coconut_case_name_0, req)  #118 (line in Coconut source)
        _coconut_case_item_0 = part  #119 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.CaptureOf, _coconut.typing.cast(_A.CaptureOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #119 (line in Coconut source)
        _coconut_case_item_1 = args  #119 (line in Coconut source)
        if _coconut.bool():  #119 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #119 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #119 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #119 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #119 (line in Coconut source)
            return appendToPath(toUrlPiece(_coconut_case_x_0), req)  #119 (line in Coconut source)
        _coconut_case_item_2 = part  #120 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.CaptureAll, _coconut.typing.cast(_A.CaptureAll, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        _coconut_case_item_3 = args  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #120 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #120 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            return reduce(  #120 (line in Coconut source)
                lambda req, x: appendToPath(toUrlPiece(x), req), _coconut_case_xs_0, req)  #121 (line in Coconut source)
        _coconut_case_item_4 = part  #123 (line in Coconut source)
        _coconut_case_item_5 = args  #123 (line in Coconut source)
        if _coconut.bool():  #123 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _A.QueryParamOf)  #123 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #123 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #123 (line in Coconut source)
            _coconut_case_mods_0 = _coconut.fields_of(_A.QueryParamOf)(_coconut_case_item_4)[0]  #123 (line in Coconut source)
            _coconut_case_name_1 = _coconut.fields_of(_A.QueryParamOf)(_coconut_case_item_4)[1]  #123 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #123 (line in Coconut source)
            return reduce(  #124 (line in Coconut source)
                lambda req, x: appendToQueryString(_coconut_case_name_1, Just(toQueryParam(x)), req),  #125 (line in Coconut source)
                _optional(_coconut_case_mods_0, _coconut_case_x_1),  #126 (line in Coconut source)
                req)  #127 (line in Coconut source)
        _coconut_case_item_6 = part  #129 (line in Coconut source)
        _coconut_case_item_7 = args  #129 (line in Coconut source)
        if _coconut.bool():  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _A.QueryParams)  #129 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #129 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #129 (line in Coconut source)
            _coconut_case_name_2 = _coconut.fields_of(_A.QueryParams)(_coconut_case_item_6)[0]  #129 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #129 (line in Coconut source)
            return reduce(  #130 (line in Coconut source)
                lambda req, x: appendToQueryString(_coconut_case_name_2, Just(toQueryParam(x)), req), _coconut_case_xs_1, req)  #131 (line in Coconut source)
        _coconut_case_item_8 = part  #133 (line in Coconut source)
        _coconut_case_item_9 = args  #133 (line in Coconut source)
        if _coconut.bool():  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _A.QueryFlag)  #133 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #133 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 1  #133 (line in Coconut source)
            _coconut_case_name_3 = _coconut.fields_of(_A.QueryFlag)(_coconut_case_item_8)[0]  #133 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #133 (line in Coconut source)
            return (appendToQueryString(_coconut_case_name_3, nothing, req) if _coconut_case_x_2 else req)  #134 (line in Coconut source)
        _coconut_case_item_10 = part  #136 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.QueryString, _coconut.typing.cast(_A.QueryString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #136 (line in Coconut source)
        _coconut_case_item_11 = args  #136 (line in Coconut source)
        if _coconut.bool():  #136 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_2)  #136 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #136 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 1  #136 (line in Coconut source)
            query = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #136 (line in Coconut source)
            return req._replace(  #136 (line in Coconut source)
                requestQueryString=(*req.requestQueryString, *query))  #137 (line in Coconut source)
        _coconut_case_item_12 = part  #139 (line in Coconut source)
        _coconut_case_item_13 = args  #139 (line in Coconut source)
        if _coconut.bool():  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _A.HeaderOf)  #139 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #139 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 1  #139 (line in Coconut source)
            _coconut_case_mods_1 = _coconut.fields_of(_A.HeaderOf)(_coconut_case_item_12)[0]  #139 (line in Coconut source)
            _coconut_case_name_4 = _coconut.fields_of(_A.HeaderOf)(_coconut_case_item_12)[1]  #139 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #139 (line in Coconut source)
            return reduce(lambda req, x: addHeader(_coconut_case_name_4, x, req), _optional(_coconut_case_mods_1, _coconut_case_x_3), req)  #140 (line in Coconut source)
        _coconut_case_item_14 = part  #141 (line in Coconut source)
        _coconut_case_item_15 = args  #141 (line in Coconut source)
        if _coconut.bool():  #141 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _A.ReqBodyOf)  #141 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence)  #141 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 1  #141 (line in Coconut source)
            ctypes = _coconut.fields_of(_A.ReqBodyOf)(_coconut_case_item_14)[1]  #141 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #141 (line in Coconut source)
            return setRequestBody(  #141 (line in Coconut source)
                ctypes[0].mimeRender(_coconut_case_x_4), contentType(ctypes[0]), req)  #142 (line in Coconut source)
        _coconut_case_item_16 = part  #144 (line in Coconut source)
        _coconut_case_item_17 = args  #144 (line in Coconut source)
        if _coconut.bool():  #144 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _A.StreamBody)  #144 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #144 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 1  #144 (line in Coconut source)
            framing = _coconut.fields_of(_A.StreamBody)(_coconut_case_item_16)[0]  #144 (line in Coconut source)
            ctype = _coconut.fields_of(_A.StreamBody)(_coconut_case_item_16)[1]  #144 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #144 (line in Coconut source)
            return setRequestBody(  #145 (line in Coconut source)
                fuse(toSourceIO(_coconut_case_xs_2), framing.framingRender(ctype.mimeRender)),  #146 (line in Coconut source)
                contentType(ctype),  #147 (line in Coconut source)
                req)  #148 (line in Coconut source)
        _coconut_case_item_18 = part  #150 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.BasicAuth, _coconut.typing.cast(_A.BasicAuth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #150 (line in Coconut source)
        _coconut_case_item_19 = args  #150 (line in Coconut source)
        if _coconut.bool():  #150 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_18, _coconut_case_instance_3)  #150 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _coconut.abc.Sequence)  #150 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_19) == 1  #150 (line in Coconut source)
            user = _coconut_case_item_19[0]  # pyright: ignore[reportGeneralTypeIssues]  #150 (line in Coconut source)
            return basicAuthReq(user, req)  #150 (line in Coconut source)
        _coconut_case_item_20 = part  #151 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.AuthProtect, _coconut.typing.cast(_A.AuthProtect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #151 (line in Coconut source)
        _coconut_case_item_21 = args  #151 (line in Coconut source)
        if _coconut.bool():  #151 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_20, _coconut_case_instance_4)  #151 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #151 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 1  #151 (line in Coconut source)
            auth = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #151 (line in Coconut source)
            return auth.authenticate(  #151 (line in Coconut source)
                auth.authClientData, req)  #152 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 0:  #154 (line in Coconut source)
            return req  #154 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #155 (line in Coconut source)
        return noInstance("HasClient", _coconut_case_part_1)  #155 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('0 part, args, req', {"part": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "req": 'Request', "return": 'Request'})  #111 (line in Coconut source)
    def addToRequest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """
    What a part of a route does to a request, given its argument if it has one.
    For one of your own, define an __addToRequest__(req, *args) method.
    """  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #113 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #113 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #113 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_0  #113 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_1  #113 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_2  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                part = _coconut_match_set_name_part  #113 (line in Coconut source)
                args = _coconut_match_set_name_args  #113 (line in Coconut source)
                req = _coconut_match_set_name_req  #113 (line in Coconut source)
                if (defines)(part, "__addToRequest__"):  #116 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__addToRequest__"))(req, *args)  #117 (line in Coconut source)
                else:  #116 (line in Coconut source)
                    _coconut_match_check_0 = False  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #118 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #118 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #118 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], str):  #118 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #118 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #118 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_3  #118 (line in Coconut source)
                    if not _coconut_match_kwargs:  #118 (line in Coconut source)
                        _coconut_match_check_0 = True  #118 (line in Coconut source)
            if _coconut_match_check_0:  #118 (line in Coconut source)
                name = _coconut_match_set_name_name  #118 (line in Coconut source)
                req = _coconut_match_set_name_req  #118 (line in Coconut source)

                return _coconut_tail_call_of(appendToPath)(name, req)  #118 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureOf):  #119 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #119 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #119 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_4) == 1):  #119 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #119 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_5  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                x = _coconut_match_set_name_x  #119 (line in Coconut source)
                req = _coconut_match_set_name_req  #119 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #119 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #119 (line in Coconut source)

                return _coconut_tail_call_of(appendToPath)(toUrlPiece(x), req)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureAll):  #120 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #120 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #120 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_6) == 1):  #120 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_6[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_7  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #120 (line in Coconut source)
                req = _coconut_match_set_name_req  #120 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #120 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                return reduce(  #120 (line in Coconut source)
                    lambda req, x: appendToPath(toUrlPiece(x), req), xs, req)  #121 (line in Coconut source)

        if not _coconut_match_check_0:  #123 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #123 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #123 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #123 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #123 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #123 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_8, _A.QueryParamOf)) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_9) == 1):  #123 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #123 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9[0]  #123 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_10  #123 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #123 (line in Coconut source)
                        _coconut_match_set_name_mods = _coconut_match_temp_11[0]  #123 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[1]  #123 (line in Coconut source)
                        if not _coconut_match_kwargs:  #123 (line in Coconut source)
                            _coconut_match_check_0 = True  #123 (line in Coconut source)
            if _coconut_match_check_0:  #123 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #123 (line in Coconut source)
                name = _coconut_match_set_name_name  #123 (line in Coconut source)
                x = _coconut_match_set_name_x  #123 (line in Coconut source)
                req = _coconut_match_set_name_req  #123 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #123 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #123 (line in Coconut source)

                return reduce(  #124 (line in Coconut source)
                    lambda req, x: appendToQueryString(name, Just(toQueryParam(x)), req),  #125 (line in Coconut source)
                    _optional(mods, x),  #126 (line in Coconut source)
                    req)  #127 (line in Coconut source)

        if not _coconut_match_check_0:  #129 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #129 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #129 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #129 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #129 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #129 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_12, _A.QueryParams)) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_13) == 1):  #129 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #129 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_13[0]  #129 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_14  #129 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #129 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #129 (line in Coconut source)
                        if not _coconut_match_kwargs:  #129 (line in Coconut source)
                            _coconut_match_check_0 = True  #129 (line in Coconut source)
            if _coconut_match_check_0:  #129 (line in Coconut source)
                name = _coconut_match_set_name_name  #129 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #129 (line in Coconut source)
                req = _coconut_match_set_name_req  #129 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #129 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #129 (line in Coconut source)

                return reduce(  #130 (line in Coconut source)
                    lambda req, x: appendToQueryString(name, Just(toQueryParam(x)), req), xs, req)  #131 (line in Coconut source)

        if not _coconut_match_check_0:  #133 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #133 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #133 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #133 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #133 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #133 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_16, _A.QueryFlag)) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_17) == 1):  #133 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_16, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #133 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17[0]  #133 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_18  #133 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #133 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_19[0]  #133 (line in Coconut source)
                        if not _coconut_match_kwargs:  #133 (line in Coconut source)
                            _coconut_match_check_0 = True  #133 (line in Coconut source)
            if _coconut_match_check_0:  #133 (line in Coconut source)
                name = _coconut_match_set_name_name  #133 (line in Coconut source)
                x = _coconut_match_set_name_x  #133 (line in Coconut source)
                req = _coconut_match_set_name_req  #133 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #133 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #133 (line in Coconut source)

                if x:  #134 (line in Coconut source)
                    return _coconut_tail_call_of(appendToQueryString)(name, nothing, req)  #134 (line in Coconut source)
                return req  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #136 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #136 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #136 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #136 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #136 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #136 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_20, _A.QueryString)) and ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_21) == 1):  #136 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_20, _A.QueryString, '_A.QueryString', 0)  # type: _coconut_matched_fields  #136 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_21[0]  #136 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_22  #136 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #136 (line in Coconut source)
                        if not _coconut_match_kwargs:  #136 (line in Coconut source)
                            _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)
                query = _coconut_match_set_name_query  #136 (line in Coconut source)
                req = _coconut_match_set_name_req  #136 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #136 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #136 (line in Coconut source)

                return _coconut_tail_call_of(req._replace)(  #136 (line in Coconut source)
                    requestQueryString=(*req.requestQueryString, *query))  #137 (line in Coconut source)

        if not _coconut_match_check_0:  #139 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #139 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #139 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #139 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #139 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #139 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_24, _A.HeaderOf)) and ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_25) == 1):  #139 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_24, _A.HeaderOf, '_A.HeaderOf', 3)  # type: _coconut_matched_fields  #139 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25[0]  #139 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_26  #139 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #139 (line in Coconut source)
                        _coconut_match_set_name_mods = _coconut_match_temp_27[0]  #139 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_27[1]  #139 (line in Coconut source)
                        if not _coconut_match_kwargs:  #139 (line in Coconut source)
                            _coconut_match_check_0 = True  #139 (line in Coconut source)
            if _coconut_match_check_0:  #139 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #139 (line in Coconut source)
                name = _coconut_match_set_name_name  #139 (line in Coconut source)
                x = _coconut_match_set_name_x  #139 (line in Coconut source)
                req = _coconut_match_set_name_req  #139 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #139 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #139 (line in Coconut source)

                return reduce(lambda req, x: addHeader(name, x, req), _optional(mods, x), req)  #140 (line in Coconut source)

        if not _coconut_match_check_0:  #141 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #141 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #141 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #141 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #141 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #141 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_28, _A.ReqBodyOf)) and ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_29) == 1):  #141 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_28, _A.ReqBodyOf, '_A.ReqBodyOf', 3)  # type: _coconut_matched_fields  #141 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29[0]  #141 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_30  #141 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #141 (line in Coconut source)
                        _coconut_match_set_name_ctypes = _coconut_match_temp_31[1]  #141 (line in Coconut source)
                        if not _coconut_match_kwargs:  #141 (line in Coconut source)
                            _coconut_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_match_check_0:  #141 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #141 (line in Coconut source)
                x = _coconut_match_set_name_x  #141 (line in Coconut source)
                req = _coconut_match_set_name_req  #141 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #141 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)

                return _coconut_tail_call_of(setRequestBody)(  #141 (line in Coconut source)
                    ctypes[0].mimeRender(x), contentType(ctypes[0]), req)  #142 (line in Coconut source)

        if not _coconut_match_check_0:  #144 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #144 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #144 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #144 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #144 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #144 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_32, _A.StreamBody)) and ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_33) == 1):  #144 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_32, _A.StreamBody, '_A.StreamBody', 3)  # type: _coconut_matched_fields  #144 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_33[0]  #144 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_34  #144 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #144 (line in Coconut source)
                        _coconut_match_set_name_framing = _coconut_match_temp_35[0]  #144 (line in Coconut source)
                        _coconut_match_set_name_ctype = _coconut_match_temp_35[1]  #144 (line in Coconut source)
                        if not _coconut_match_kwargs:  #144 (line in Coconut source)
                            _coconut_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_match_check_0:  #144 (line in Coconut source)
                framing = _coconut_match_set_name_framing  #144 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #144 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #144 (line in Coconut source)
                req = _coconut_match_set_name_req  #144 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #144 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)

                return _coconut_tail_call_of(setRequestBody)(  #145 (line in Coconut source)
                    fuse(toSourceIO(xs), framing.framingRender(ctype.mimeRender)),  #146 (line in Coconut source)
                    contentType(ctype),  #147 (line in Coconut source)
                    req)  #148 (line in Coconut source)

        if not _coconut_match_check_0:  #150 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #150 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #150 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.BasicAuth):  #150 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #150 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #150 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_36) == 1):  #150 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_36[0]  #150 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_37  #150 (line in Coconut source)
                        if not _coconut_match_kwargs:  #150 (line in Coconut source)
                            _coconut_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_match_check_0:  #150 (line in Coconut source)
                user = _coconut_match_set_name_user  #150 (line in Coconut source)
                req = _coconut_match_set_name_req  #150 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #150 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)

                return _coconut_tail_call_of(basicAuthReq)(user, req)  #150 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.AuthProtect):  #151 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1]  #151 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #151 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_38) == 1):  #151 (line in Coconut source)
                        _coconut_match_set_name_auth = _coconut_match_temp_38[0]  #151 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_39  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                auth = _coconut_match_set_name_auth  #151 (line in Coconut source)
                req = _coconut_match_set_name_req  #151 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #151 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)

                return _coconut_tail_call_of(auth.authenticate)(  #151 (line in Coconut source)
                    auth.authClientData, req)  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #154 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #154 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #154 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #154 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #154 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_40) == 0):  #154 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_41  #154 (line in Coconut source)
                    if not _coconut_match_kwargs:  #154 (line in Coconut source)
                        _coconut_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_match_check_0:  #154 (line in Coconut source)
                req = _coconut_match_set_name_req  #154 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #154 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def addToRequest:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)

                return req  #154 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs):  #155 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_args[0]  #155 (line in Coconut source)
                if not _coconut_match_kwargs:  #155 (line in Coconut source)
                    _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                part = _coconut_match_set_name_part  #155 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasClient", part)  #155 (line in Coconut source)



        if _coconut_match_check_0 is False:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addToRequest:', _coconut_match_args, _coconut_match_kwargs)  #107 (line in Coconut source)




def _query_item(name: bytes, value: Maybe[bytes]) -> bytes:  #158 (line in Coconut source)
    return urlEncode(True, name) + maybe(b"", lambda x: b"=" + urlEncode(True, x), value)  #159 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_item)  #158 (line in Coconut source)


@_coconut_tco  #162 (line in Coconut source)
def defaultMakeClientRequest(base: BaseUrl, req: Request) -> IO[_Client.Request]:  #162 (line in Coconut source)
    """
    defaultMakeClientRequest :: BaseUrl -> Request -> IO Client.Request
    -- the request of http-client's that a request is
    """  #166 (line in Coconut source)
    _coconut_where_items_0 = [_query_item(name, value) for name, value in req.requestQueryString]  #178 (line in Coconut source)
    _coconut_where_accept_0 = (  #179 (line in Coconut source)
        [(hAccept, renderHeader(req.requestAccept)),] if req.requestAccept else [])  #180 (line in Coconut source)
    if TYPE_CHECKING:  #182 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([([(hContentType, renderHeader(media)),]) for [_coconut_wildcard, media] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #182 (line in Coconut source)
    else:  #182 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #182 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #182 (line in Coconut source)
            _coconut_match_check_1 = False  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_match_set_name_media = _coconut_sentinel  #182 (line in Coconut source)
                media = _coconut_sentinel  #182 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #182 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #182 (line in Coconut source)
            if _coconut_match_args_len == 1:  #182 (line in Coconut source)
                _coconut_match_temp_42 = _coconut_match_args[0]  #182 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_42) == 2):  #182 (line in Coconut source)
                    _coconut_match_set_name_media = _coconut_match_temp_42[1]  #182 (line in Coconut source)
                    if not _coconut_match_kwargs:  #182 (line in Coconut source)
                        _coconut_match_check_1 = True  #182 (line in Coconut source)
            if _coconut_match_check_1:  #182 (line in Coconut source)
                media = _coconut_match_set_name_media  #182 (line in Coconut source)
            if _coconut_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #182 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'content = maybe([], (def ((_, media)) => [(hContentType, renderHeader(media))]), req.requestBody)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)
            if _coconut_match_check_1 is False:  #182 (line in Coconut source)
                raise _coconut_FunctionMatchError('content = maybe([], (def ((_, media)) => [(hContentType, renderHeader(media))]), req.requestBody)', _coconut_match_args, _coconut_match_kwargs)  #182 (line in Coconut source)
            return [(hContentType, renderHeader(media)),]  #182 (line in Coconut source)

    _coconut_where_content_0 = maybe([], (((lambda _coconut_lambda_arg_0: ([([(hContentType, renderHeader(media)),]) for [_coconut_wildcard, media] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)), req.requestBody)  #182 (line in Coconut source)
    _coconut_where_headers_0 = [  #183 (line in Coconut source)
        *_coconut_where_accept_0, *_coconut_where_content_0, *(  #185 (line in Coconut source)
            (name, x)  #187 (line in Coconut source)
            for name, x in req.requestHeaders  #188 (line in Coconut source)
            if name not in (hAccept, hContentType))]  #189 (line in Coconut source)


    return _coconut_tail_call_of(IO.__pure__)(_Client.defaultRequest._replace(  #167 (line in Coconut source)
        method=req.requestMethod,  #168 (line in Coconut source)
        secure=base.baseUrlScheme == Https(),  #169 (line in Coconut source)
        host=base.baseUrlHost.encode(),  #170 (line in Coconut source)
        port=base.baseUrlPort,  #171 (line in Coconut source)
        path=base.baseUrlPath.encode() + req.requestPath or b"/",  #172 (line in Coconut source)
        queryString=b"?" + b"&".join(_coconut_where_items_0) if _coconut_where_items_0 else b"",  #173 (line in Coconut source)
        requestHeaders=_coconut_where_headers_0,  #174 (line in Coconut source)
        requestBody=maybe(_Client.RequestBodyBS(b""), _coconut_base_compose(_coconut.operator.itemgetter((0)), (_request_body, 0, False)), req.requestBody),  #175 (line in Coconut source)
        requestVersion=req.requestHttpVersion))  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMakeClientRequest)  #162 (line in Coconut source)


if TYPE_CHECKING:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    def _request_body(body: T.Any) -> _Client.RequestBody:  #194 (line in Coconut source)

        if _coconut.isinstance(body, bytes):  #196 (line in Coconut source)
            _coconut_case_body_0 = body  #196 (line in Coconut source)
            return _Client.RequestBodyBS(_coconut_case_body_0)  #196 (line in Coconut source)
        return requestBodySourceChunked(body)  #197 (line in Coconut source)


# Responses:


else:  #194 (line in Coconut source)
    @_coconut_tco  #194 (line in Coconut source)
    @_coconut_match_params('0 body', {"body": 'T.Any', "return": '_Client.RequestBody'})  #195 (line in Coconut source)
    def _request_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #194 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #194 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #194 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #194 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #194 (line in Coconut source)
        if not _coconut_match_check_2:  #196 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #196 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("body" in _coconut_match_kwargs)):  #196 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("body")  #196 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_43, bytes):  #196 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_43  #196 (line in Coconut source)
                    if not _coconut_match_kwargs:  #196 (line in Coconut source)
                        _coconut_match_check_2 = True  #196 (line in Coconut source)
            if _coconut_match_check_2:  #196 (line in Coconut source)
                body = _coconut_match_set_name_body  #196 (line in Coconut source)

                return _coconut_tail_call_of(_Client.RequestBodyBS)(body)  #196 (line in Coconut source)

        if not _coconut_match_check_2:  #197 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #197 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("body" in _coconut_match_kwargs)):  #197 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("body")  #197 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_44  #197 (line in Coconut source)
                if not _coconut_match_kwargs:  #197 (line in Coconut source)
                    _coconut_match_check_2 = True  #197 (line in Coconut source)
            if _coconut_match_check_2:  #197 (line in Coconut source)
                body = _coconut_match_set_name_body  #197 (line in Coconut source)

                return _coconut_tail_call_of(requestBodySourceChunked)(body)  #197 (line in Coconut source)






        if _coconut_match_check_2 is False:  #194 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _request_body:', _coconut_match_args, _coconut_match_kwargs)  #194 (line in Coconut source)




@_coconut_tco  #203 (line in Coconut source)
def performRequest(open_: T.Any, env: ClientEnv, req: Request) -> IO[T.Any]:  #203 (line in Coconut source)
    """The response that env's server gives, by a function like responseOpenHistory."""  #204 (line in Coconut source)
    return _coconut_tail_call_of((bind))((env.makeClientRequest or defaultMakeClientRequest)(env.baseUrl, req),  #205 (line in Coconut source)
        (lambda request: maybe(  #206 (line in Coconut source)
            fmap(((lambda _coconut_obj: _coconut_obj.hrFinalResponse) if TYPE_CHECKING else _coconut.operator.attrgetter("hrFinalResponse")), open_(request, env.manager)),  #207 (line in Coconut source)
            _coconut_partial(_with_cookies, open_, env, request),  #208 (line in Coconut source)
            env.cookieJar)))  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performRequest)  #203 (line in Coconut source)


@do  #214 (line in Coconut source)
async def _with_cookies(  #215 (line in Coconut source)
    open_: T.Any,  #216 (line in Coconut source)
    env: ClientEnv,  #217 (line in Coconut source)
    req: _Client.Request,  #218 (line in Coconut source)
    jar: T.Any  #219 (line in Coconut source)
    ) -> IO[T.Any]:  #220 (line in Coconut source)
    """Sends the cookies in a TVar's jar, and keeps the ones that come back."""  #221 (line in Coconut source)
    before = await readTVarIO(jar)  #222 (line in Coconut source)
    res = (  #223 (line in Coconut source)
        await open_(req._replace(cookieJar=Just(before)), env.manager)  #224 (line in Coconut source)
        ).hrFinalResponse  #225 (line in Coconut source)
# (another request might have changed it in the meantime)
    await atomically(modifyTVar(jar, lambda now: (  #227 (line in Coconut source)
        res.responseCookieJar if now == before else (mappend)(now, res.responseCookieJar))))  #228 (line in Coconut source)
    return IO.__pure__(res)  #230 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with_cookies)  #214 (line in Coconut source)


@_coconut_tco  #233 (line in Coconut source)
def _whole(req: _Client.Request, manager: T.Any) -> IO[T.Any]:  #233 (line in Coconut source)
    """responseOpenHistory, with all of the body read."""  #234 (line in Coconut source)
    return _coconut_tail_call_of(_Client.withResponseHistory)(req, manager, lambda got: fmap(  #235 (line in Coconut source)
        lambda pieces: got._replace(  #236 (line in Coconut source)
            hrFinalResponse=got.hrFinalResponse._replace(responseBody=b"".join(pieces))),  #237 (line in Coconut source)
        _Client.brConsume(got.hrFinalResponse.responseBody)))  #239 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #233 (line in Coconut source)


@_coconut_tco  #243 (line in Coconut source)
def _received(res: T.Any) -> Response[T.Any]:  #243 (line in Coconut source)
    return _coconut_tail_call_of(Response)(  #244 (line in Coconut source)
        res.responseStatus, res.responseHeaders, res.responseVersion, res.responseBody)  #245 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_received)  #243 (line in Coconut source)


def _is_accepted(statuses: _coconut.typing.Optional[T.Container[int]], code: int) -> bool:  #249 (line in Coconut source)
    return (200 <= code < 300 if statuses is None else code in statuses)  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_accepted)  #249 (line in Coconut source)


@_coconut_tco  #254 (line in Coconut source)
def _clientM(  #254 (line in Coconut source)
    run: _coconut.typing.Callable[[ClientEnv], IO[Either[T.Any, T.Any]]]  #255 (line in Coconut source)
    ) -> ClientM[T.Any]:  #256 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: ExceptT(run(env)))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clientM)  #254 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def runRequestAcceptStatus(  #259 (line in Coconut source)
    statuses: _coconut.typing.Optional[T.Container[int]],  #260 (line in Coconut source)
    req: Request  #261 (line in Coconut source)
    ) -> ClientM[Response[bytes]]:  #262 (line in Coconut source)
    """
    runRequestAcceptStatus :: RunClient m => Maybe [Status] -> Request -> m Response
    -- throws a FailureResponse for any other status (or for None, any that
    --  isn't a 2xx), and a ConnectionError if there isn't a response
    """  #267 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: runReaderT(env.middleware(_coconut_partial(_send, statuses))(req), env))  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRequestAcceptStatus)  #259 (line in Coconut source)


@_coconut_tco  #271 (line in Coconut source)
def _send(statuses: T.Any, req: Request) -> ClientM[Response[bytes]]:  #271 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(lambda env: fmap(_coconut_partial(either, _coconut_base_compose(ConnectionError, (Left, 0, False)), _coconut_partial(_check_status, statuses, req)), try_(  #272 (line in Coconut source)
        fmap(_received, performRequest(_whole, env, req)), _Client.HttpException)))  #273 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #271 (line in Coconut source)


@_coconut_tco  #277 (line in Coconut source)
def _check_status(  #277 (line in Coconut source)
    statuses: T.Any,  #278 (line in Coconut source)
    req: Request,  #279 (line in Coconut source)
    res: Response[bytes]  #280 (line in Coconut source)
    ) -> Either[T.Any, Response[bytes]]:  #281 (line in Coconut source)
    if _is_accepted(statuses, res.responseStatusCode.statusCode):  #284 (line in Coconut source)
        return _coconut_tail_call_of(Right)(res)  #283 (line in Coconut source)
    return _coconut_tail_call_of(Left)(FailureResponse(req, res))  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_status)  #277 (line in Coconut source)


@_coconut_tco  #289 (line in Coconut source)
def _opened(req: Request, statuses: T.Any) -> ClientM[Response[T.Any]]:  #289 (line in Coconut source)
    """A response whose body is still to be read (by way of a BodyReader, with what closes it)."""  #290 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(lambda env: fmap(_coconut_partial(either, _coconut_base_compose(ConnectionError, (Left, 0, False)), ident), try_(  #291 (line in Coconut source)
        (bind)(performRequest(_Client.responseOpenHistory, env, req), _coconut_partial(_check_opened,  #292 (line in Coconut source)
            statuses, req)),  #293 (line in Coconut source)
        _Client.HttpException)))  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #289 (line in Coconut source)


@_coconut_tco  #299 (line in Coconut source)
def _check_opened(  #299 (line in Coconut source)
    statuses: T.Any,  #300 (line in Coconut source)
    req: Request,  #301 (line in Coconut source)
    res: T.Any  #302 (line in Coconut source)
    ) -> IO[Either[T.Any, T.Any]]:  #303 (line in Coconut source)
    if _is_accepted(statuses, res.responseStatus.statusCode):  #304 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Right(res))  #304 (line in Coconut source)
    return _coconut_tail_call_of(((finally_)(_Client.brConsume(res.responseBody), _Client.responseClose(res))  #305 (line in Coconut source)
        ).__fmap__)(lambda pieces: Left(FailureResponse(req, _received(res._replace(responseBody=b"".join(pieces))))))  #306 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_opened)  #299 (line in Coconut source)


@_coconut_tco  #309 (line in Coconut source)
def _fail(err: T.Any) -> ClientM[T.Any]:  #309 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(const(IO.__pure__(Left(err))))  #309 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #309 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _content_type(res: Response[T.Any]) -> Maybe[MediaType]:  #312 (line in Coconut source)
    return _coconut_tail_call_of(parseAccept)(  #313 (line in Coconut source)
        MediaType,  #314 (line in Coconut source)
        fromMaybe(  #315 (line in Coconut source)
            b"application/octet-stream", lookup(hContentType, res.responseHeaders)))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content_type)  #312 (line in Coconut source)


@_coconut_tco  #321 (line in Coconut source)
def decodedAs(  #321 (line in Coconut source)
    res: Response[bytes],  #322 (line in Coconut source)
    ctype: T.Type[Accept],  #323 (line in Coconut source)
    tp: T.Any  #324 (line in Coconut source)
    ) -> Either[T.Any, T.Any]:  #325 (line in Coconut source)
    """
    decodedAs :: (MimeUnrender ct a, RunClient m) => Response -> Proxy ct -> m a
    -- what's in a response, or the ClientError if it isn't that
    """  #329 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #330 (line in Coconut source)
        Left(InvalidContentTypeHeader(res)),  #331 (line in Coconut source)
        _coconut_partial(_decoded, res, ctype, tp),  #332 (line in Coconut source)
        _content_type(res))  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodedAs)  #321 (line in Coconut source)


@_coconut_tco  #337 (line in Coconut source)
def _decoded(  #337 (line in Coconut source)
    res: Response[bytes],  #338 (line in Coconut source)
    ctype: T.Type[Accept],  #339 (line in Coconut source)
    tp: T.Any,  #340 (line in Coconut source)
    media: MediaType  #341 (line in Coconut source)
    ) -> Either[T.Any, T.Any]:  #342 (line in Coconut source)
    if any(((matches)(media, accepted) for accepted in ctype.contentTypes())):  #349 (line in Coconut source)
        return _coconut_tail_call_of(either)(  #344 (line in Coconut source)
                lambda message: Left(DecodeFailure(message, res)),  #345 (line in Coconut source)
                Right,  #346 (line in Coconut source)
                ctype.mimeUnrender(tp, res.responseBody))  #347 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #349 (line in Coconut source)
            UnsupportedContentType(media, res))  #350 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #337 (line in Coconut source)


if TYPE_CHECKING:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    def resultOf(tp: T.Any, ctypes: T.Any, res: Response[bytes]) -> Either[T.Any, T.Any]:  #355 (line in Coconut source)
        """
    What's in a response, for an API that has this type for it: headers with
    something else, nothing, or something in the first of the content types.
    """  #355 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #361 (line in Coconut source)
        if _coconut.isinstance(tp, HeadersOf):  #361 (line in Coconut source)
            headers = _coconut.fields_of(HeadersOf)(tp)[0]  #361 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.fields_of(HeadersOf)(tp)[1]  #361 (line in Coconut source)
            return fmap(  #362 (line in Coconut source)
                _coconut_complex_partial(Headers, {1: buildHeadersTo(headers, res.responseHeaders)}, 2, ()),  #363 (line in Coconut source)
                resultOf(_coconut_case_tp_0, ctypes, res))  #364 (line in Coconut source)
        _coconut_case_tp_1 = tp  #366 (line in Coconut source)
        if _coconut_case_tp_1 is NoContent:  #366 (line in Coconut source)
            return Right(NoContent())  #366 (line in Coconut source)
        if _coconut.isinstance(ctypes, _coconut.abc.Sequence) and not _coconut.isinstance(ctypes, (_coconut.str, _coconut.bytes)) and _coconut.len(ctypes) >= 1:  #367 (line in Coconut source)
            ctype = ctypes[0]  # pyright: ignore[reportGeneralTypeIssues]  #367 (line in Coconut source)
            return decodedAs(res, ctype, tp)  #367 (line in Coconut source)


        raise _coconut.NotImplementedError  #355 (line in Coconut source)
else:  #355 (line in Coconut source)
    @_coconut_tco  #355 (line in Coconut source)
    @_coconut_match_params('0 tp, ctypes, res', {"tp": 'T.Any', "ctypes": 'T.Any', "res": 'Response[bytes]', "return": 'Either[T.Any, T.Any]'})  #359 (line in Coconut source)
    def resultOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #355 (line in Coconut source)
        """
    What's in a response, for an API that has this type for it: headers with
    something else, nothing, or something in the first of the content types.
    """  #355 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #355 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #355 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #355 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #355 (line in Coconut source)
        if not _coconut_match_check_3:  #361 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #361 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #361 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #361 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctypes")  #361 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #361 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, HeadersOf):  #361 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_45, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #361 (line in Coconut source)
                    _coconut_match_set_name_ctypes = _coconut_match_temp_46  #361 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_47  #361 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #361 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_48[0]  #361 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_48[1]  #361 (line in Coconut source)
                        if not _coconut_match_kwargs:  #361 (line in Coconut source)
                            _coconut_match_check_3 = True  #361 (line in Coconut source)
            if _coconut_match_check_3:  #361 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #361 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #361 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #361 (line in Coconut source)
                res = _coconut_match_set_name_res  #361 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_complex_partial(  #362 (line in Coconut source)
                    Headers, {1: buildHeadersTo(headers, res.responseHeaders)}, 2, ()),  #363 (line in Coconut source)
                    resultOf(tp, ctypes, res))  #364 (line in Coconut source)

        if not _coconut_match_check_3:  #366 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #366 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #366 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #366 (line in Coconut source)
                if not _coconut_match_kwargs:  #366 (line in Coconut source)
                    _coconut_match_check_3 = True  #366 (line in Coconut source)
            if _coconut_match_check_3:  #366 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #366 (line in Coconut source)
                if tp is NoContent:  #366 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(NoContent())  #366 (line in Coconut source)
                else:  #366 (line in Coconut source)
                    _coconut_match_check_3 = False  #366 (line in Coconut source)

        if not _coconut_match_check_3:  #367 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #367 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #367 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #367 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #367 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #367 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_49) >= 1):  #367 (line in Coconut source)
                    _coconut_match_set_name_ctype = _coconut_match_temp_49[0]  #367 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_50  #367 (line in Coconut source)
                    if not _coconut_match_kwargs:  #367 (line in Coconut source)
                        _coconut_match_check_3 = True  #367 (line in Coconut source)
            if _coconut_match_check_3:  #367 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #367 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #367 (line in Coconut source)
                res = _coconut_match_set_name_res  #367 (line in Coconut source)
                if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #367 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case def resultOf:\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #367 (line in Coconut source)

                return _coconut_tail_call_of(decodedAs)(res, ctype, tp)  #367 (line in Coconut source)



        if _coconut_match_check_3 is False:  #355 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resultOf:', _coconut_match_args, _coconut_match_kwargs)  #355 (line in Coconut source)




@_coconut_tco  #370 (line in Coconut source)
def _asking(end: T.Any, req: Request) -> Request:  #370 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #371 (line in Coconut source)
        requestMethod=renderStdMethod(end.method),  #372 (line in Coconut source)
        requestAccept=(contentType(end.contentTypes[0]),))  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #370 (line in Coconut source)


@_coconut_tco  #377 (line in Coconut source)
def _then(m: ClientM[T.Any], use: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]]) -> ClientM[T.Any]:  #377 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda res: _clientM(const(IO.__pure__(use(res))))))  #378 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #377 (line in Coconut source)


if TYPE_CHECKING:  #381 (line in Coconut source)
    @_coconut_tco  #381 (line in Coconut source)
    def runEndpoint(end: T.Any, req: Request) -> T.Any:  #381 (line in Coconut source)
        """
    What a client does at the end of a route, with the request that has been put
    together along it. For one of your own, define a __runEndpoint__(req) method.
    """  #381 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, _A.NoContentVerb, '_A.NoContentVerb', 1)  # type: _coconut_matched_fields  #396 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _A.StreamOf, '_A.StreamOf', 5)  # type: _coconut_matched_fields  #410 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #423 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _A.EmptyAPI, '_A.EmptyAPI', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
        _coconut_case_end_0 = end  #387 (line in Coconut source)
        if (defines)(_coconut_case_end_0, "__runEndpoint__"):  #389 (line in Coconut source)
            return method(_coconut_case_end_0, "__runEndpoint__")(req)  #390 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #391 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_5):  #391 (line in Coconut source)
            _coconut_case_end_1 = _coconut_sentinel  #391 (line in Coconut source)
            return _then(  #392 (line in Coconut source)
                runRequestAcceptStatus([_coconut_case_end_1.status,], _asking(_coconut_case_end_1, req)),  #393 (line in Coconut source)
                _coconut_partial(resultOf, _coconut_case_end_1.result, _coconut_case_end_1.contentTypes))  #394 (line in Coconut source)
        if _coconut.isinstance(end, _A.NoContentVerb):  #396 (line in Coconut source)
            _coconut_case_verb_0 = _coconut.fields_of(_A.NoContentVerb)(end)[0]  #396 (line in Coconut source)
            return _then(  #397 (line in Coconut source)
                runRequestAcceptStatus(  #398 (line in Coconut source)
                    [204,], req._replace(requestMethod=renderStdMethod(_coconut_case_verb_0))),  #399 (line in Coconut source)
                const(Right(NoContent())))  #401 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #403 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_6):  #403 (line in Coconut source)
            _coconut_case_end_2 = _coconut_sentinel  #403 (line in Coconut source)
            return _then(runRequestAcceptStatus(_coconut_case_end_2.results.keys(), _asking(_coconut_case_end_2, req)), lambda res: fmap(  #404 (line in Coconut source)
                _coconut_partial(_A.WithStatus, res.responseStatusCode.statusCode),  #405 (line in Coconut source)
                resultOf(  #406 (line in Coconut source)
                    _coconut_case_end_2.results[res.responseStatusCode.statusCode], _coconut_case_end_2.contentTypes, res)))  #407 (line in Coconut source)
        if _coconut.isinstance(end, _A.StreamOf):  #410 (line in Coconut source)
            _coconut_case_verb_1 = _coconut.fields_of(_A.StreamOf)(end)[0]  #410 (line in Coconut source)
            status = _coconut.fields_of(_A.StreamOf)(end)[1]  #410 (line in Coconut source)
            framing = _coconut.fields_of(_A.StreamOf)(end)[2]  #410 (line in Coconut source)
            ctype = _coconut.fields_of(_A.StreamOf)(end)[3]  #410 (line in Coconut source)
            tp = _coconut.fields_of(_A.StreamOf)(end)[4]  #410 (line in Coconut source)
            asking = req._replace(  #411 (line in Coconut source)
                requestMethod=renderStdMethod(_coconut_case_verb_1), requestAccept=(contentType(ctype),))  #412 (line in Coconut source)
            read = lambda res: fuse(  #414 (line in Coconut source)
                bracketP(  #415 (line in Coconut source)
                    IO.__pure__(res),  #416 (line in Coconut source)
                    _Client.responseClose,  #417 (line in Coconut source)
                    _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.responseBody) if TYPE_CHECKING else _coconut.operator.attrgetter("responseBody")), (bodyReaderSource, 0, False))),  #418 (line in Coconut source)
                framing.framingUnrender(_coconut_partial(ctype.mimeUnrender, tp)))  #420 (line in Coconut source)
            return fmap(read, _opened(asking, [status,]))  #422 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.Raw, _coconut.typing.cast(_A.Raw, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #423 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_7):  #423 (line in Coconut source)
            return lambda verb: runRequestAcceptStatus(  #423 (line in Coconut source)
                None, req._replace(requestMethod=verb))  #424 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.EmptyAPI, _coconut.typing.cast(_A.EmptyAPI, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #426 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_8):  #426 (line in Coconut source)
            return EmptyClient()  #426 (line in Coconut source)
        _coconut_case_end_3 = _coconut_sentinel  #427 (line in Coconut source)
        return noInstance("HasClient", _coconut_case_end_3)  #427 (line in Coconut source)


else:  #381 (line in Coconut source)
    @_coconut_tco  #381 (line in Coconut source)
    @_coconut_match_params('0 end, req', {"end": 'T.Any', "req": 'Request', "return": 'T.Any'})  #385 (line in Coconut source)
    def runEndpoint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #381 (line in Coconut source)
        """
    What a client does at the end of a route, with the request that has been put
    together along it. For one of your own, define a __runEndpoint__(req) method.
    """  #381 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #381 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #381 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #381 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #381 (line in Coconut source)
        if not _coconut_match_check_4:  #387 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #387 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #387 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #387 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #387 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_51  #387 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_52  #387 (line in Coconut source)
                if not _coconut_match_kwargs:  #387 (line in Coconut source)
                    _coconut_match_check_4 = True  #387 (line in Coconut source)
            if _coconut_match_check_4:  #387 (line in Coconut source)
                end = _coconut_match_set_name_end  #387 (line in Coconut source)
                req = _coconut_match_set_name_req  #387 (line in Coconut source)
                if (defines)(end, "__runEndpoint__"):  #389 (line in Coconut source)

                    return _coconut_tail_call_of(method(end, "__runEndpoint__"))(req)  #390 (line in Coconut source)
                else:  #389 (line in Coconut source)
                    _coconut_match_check_4 = False  #387 (line in Coconut source)

        if not _coconut_match_check_4:  #391 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #391 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #391 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #391 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #391 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, _A.Verb):  #391 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_53  #391 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_54  #391 (line in Coconut source)
                    if not _coconut_match_kwargs:  #391 (line in Coconut source)
                        _coconut_match_check_4 = True  #391 (line in Coconut source)
            if _coconut_match_check_4:  #391 (line in Coconut source)
                end = _coconut_match_set_name_end  #391 (line in Coconut source)
                req = _coconut_match_set_name_req  #391 (line in Coconut source)

                return _coconut_tail_call_of(_then)(  #392 (line in Coconut source)
                    runRequestAcceptStatus([end.status,], _asking(end, req)),  #393 (line in Coconut source)
                    _coconut_partial(resultOf, end.result, end.contentTypes))  #394 (line in Coconut source)

        if not _coconut_match_check_4:  #396 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #396 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #396 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #396 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #396 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_55, _A.NoContentVerb):  #396 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, _A.NoContentVerb, '_A.NoContentVerb', 1)  # type: _coconut_matched_fields  #396 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_56  #396 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #396 (line in Coconut source)
                        _coconut_match_set_name_verb = _coconut_match_temp_57[0]  #396 (line in Coconut source)
                        if not _coconut_match_kwargs:  #396 (line in Coconut source)
                            _coconut_match_check_4 = True  #396 (line in Coconut source)
            if _coconut_match_check_4:  #396 (line in Coconut source)
                verb = _coconut_match_set_name_verb  #396 (line in Coconut source)
                req = _coconut_match_set_name_req  #396 (line in Coconut source)

                return _coconut_tail_call_of(_then)(  #397 (line in Coconut source)
                    runRequestAcceptStatus(  #398 (line in Coconut source)
                        [204,], req._replace(requestMethod=renderStdMethod(verb))),  #399 (line in Coconut source)
                    const(Right(NoContent())))  #401 (line in Coconut source)

        if not _coconut_match_check_4:  #403 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #403 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #403 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #403 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #403 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_58, _A.UVerb):  #403 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_58  #403 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_59  #403 (line in Coconut source)
                    if not _coconut_match_kwargs:  #403 (line in Coconut source)
                        _coconut_match_check_4 = True  #403 (line in Coconut source)
            if _coconut_match_check_4:  #403 (line in Coconut source)
                end = _coconut_match_set_name_end  #403 (line in Coconut source)
                req = _coconut_match_set_name_req  #403 (line in Coconut source)

                return _coconut_tail_call_of(_then)(runRequestAcceptStatus(end.results.keys(), _asking(end, req)), lambda res: fmap(  #404 (line in Coconut source)
                    _coconut_partial(_A.WithStatus, res.responseStatusCode.statusCode),  #405 (line in Coconut source)
                    resultOf(  #406 (line in Coconut source)
                        end.results[res.responseStatusCode.statusCode], end.contentTypes, res)))  #407 (line in Coconut source)

        if not _coconut_match_check_4:  #410 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #410 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #410 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #410 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #410 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_60, _A.StreamOf):  #410 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, _A.StreamOf, '_A.StreamOf', 5)  # type: _coconut_matched_fields  #410 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_61  #410 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #410 (line in Coconut source)
                        _coconut_match_set_name_verb = _coconut_match_temp_62[0]  #410 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_62[1]  #410 (line in Coconut source)
                        _coconut_match_set_name_framing = _coconut_match_temp_62[2]  #410 (line in Coconut source)
                        _coconut_match_set_name_ctype = _coconut_match_temp_62[3]  #410 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_62[4]  #410 (line in Coconut source)
                        if not _coconut_match_kwargs:  #410 (line in Coconut source)
                            _coconut_match_check_4 = True  #410 (line in Coconut source)
            if _coconut_match_check_4:  #410 (line in Coconut source)
                verb = _coconut_match_set_name_verb  #410 (line in Coconut source)
                status = _coconut_match_set_name_status  #410 (line in Coconut source)
                framing = _coconut_match_set_name_framing  #410 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #410 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #410 (line in Coconut source)
                req = _coconut_match_set_name_req  #410 (line in Coconut source)

                asking = req._replace(  #411 (line in Coconut source)
                    requestMethod=renderStdMethod(verb), requestAccept=(contentType(ctype),))  #412 (line in Coconut source)
                read = lambda res: fuse(  #414 (line in Coconut source)
                    bracketP(  #415 (line in Coconut source)
                        IO.__pure__(res),  #416 (line in Coconut source)
                        _Client.responseClose,  #417 (line in Coconut source)
                        _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.responseBody) if TYPE_CHECKING else _coconut.operator.attrgetter("responseBody")), (bodyReaderSource, 0, False))),  #418 (line in Coconut source)
                    framing.framingUnrender(_coconut_partial(ctype.mimeUnrender, tp)))  #420 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(read, _opened(asking, [status,]))  #422 (line in Coconut source)

        if not _coconut_match_check_4:  #423 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #423 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #423 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #423 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #423 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_63, _A.Raw):  #423 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #423 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_64  #423 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #423 (line in Coconut source)
                        if not _coconut_match_kwargs:  #423 (line in Coconut source)
                            _coconut_match_check_4 = True  #423 (line in Coconut source)
            if _coconut_match_check_4:  #423 (line in Coconut source)
                req = _coconut_match_set_name_req  #423 (line in Coconut source)

                return lambda verb: runRequestAcceptStatus(  #423 (line in Coconut source)
                    None, req._replace(requestMethod=verb))  #424 (line in Coconut source)

        if not _coconut_match_check_4:  #426 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #426 (line in Coconut source)
            if _coconut_match_args_len == 2:  #426 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #426 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_66, _A.EmptyAPI):  #426 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, _A.EmptyAPI, '_A.EmptyAPI', 0)  # type: _coconut_matched_fields  #426 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #426 (line in Coconut source)
                        if not _coconut_match_kwargs:  #426 (line in Coconut source)
                            _coconut_match_check_4 = True  #426 (line in Coconut source)
            if _coconut_match_check_4:  #426 (line in Coconut source)

                return EmptyClient()  #426 (line in Coconut source)

        if not _coconut_match_check_4:  #427 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #427 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("end" not in _coconut_match_kwargs):  #427 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #427 (line in Coconut source)
                if not _coconut_match_kwargs:  #427 (line in Coconut source)
                    _coconut_match_check_4 = True  #427 (line in Coconut source)
            if _coconut_match_check_4:  #427 (line in Coconut source)
                end = _coconut_match_set_name_end  #427 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasClient", end)  #427 (line in Coconut source)



        if _coconut_match_check_4 is False:  #381 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runEndpoint:', _coconut_match_args, _coconut_match_kwargs)  #381 (line in Coconut source)




class EmptyClient(_coconut.collections.namedtuple("EmptyClient", ())):  #430 (line in Coconut source)
    """
    data EmptyClient = EmptyClient
    """  #433 (line in Coconut source)


    __slots__ = ()  #430 (line in Coconut source)
    _coconut_is_data = True  #430 (line in Coconut source)
    __match_args__ = ()  #430 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #430 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #430 (line in Coconut source)
    def __eq__(self, other):  #430 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #430 (line in Coconut source)
    def __hash__(self):  #430 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #430 (line in Coconut source)
    if not TYPE_CHECKING:  #430 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #430 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #430 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #430 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #430 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #430 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #430 (line in Coconut source)

__all__ = [  #436 (line in Coconut source)
    "appendToPath",  #437 (line in Coconut source)
    "appendToQueryString",  #438 (line in Coconut source)
    "addHeader",  #439 (line in Coconut source)
    "setRequestBody",  #440 (line in Coconut source)
    "basicAuthReq",  #441 (line in Coconut source)
    "addToRequest",  #442 (line in Coconut source)
    "defaultMakeClientRequest",  #443 (line in Coconut source)
    "performRequest",  #444 (line in Coconut source)
    "runRequestAcceptStatus",  #445 (line in Coconut source)
    "decodedAs",  #446 (line in Coconut source)
    "resultOf",  #447 (line in Coconut source)
    "runEndpoint",  #448 (line in Coconut source)
    "EmptyClient"]  #449 (line in Coconut source)
