#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x5ce09b7d

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../prelude-source/tests/test_wai.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for wai, wai-extra, warp, and the middleware."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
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



import gzip  #3 (line in Coconut source)
import socket  #4 (line in Coconut source)
import threading  #5 (line in Coconut source)
import time  #6 (line in Coconut source)
if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #7 (line in Coconut source)

import pytest  #9 (line in Coconut source)

from prelude import fmap  #11 (line in Coconut source)
from prelude import Just  #11 (line in Coconut source)
from prelude import Left  #11 (line in Coconut source)
from prelude import Right  #11 (line in Coconut source)
from prelude import IO  #11 (line in Coconut source)
from prelude import Unit  #11 (line in Coconut source)
from prelude import bind  #11 (line in Coconut source)
from prelude import mapM_  #11 (line in Coconut source)
from prelude import nothing  #11 (line in Coconut source)
from prelude import show  #11 (line in Coconut source)
from prelude import unIO  #11 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #12 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #12 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #12 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #13 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #13 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import withInternalState  #14 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #15 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #16 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import status201  #17 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #17 (line in Coconut source)
from prelude.Network.Wai import ChunkedBody  #18 (line in Coconut source)
from prelude.Network.Wai import FilePart  #18 (line in Coconut source)
from prelude.Network.Wai import Request  #18 (line in Coconut source)
from prelude.Network.Wai import Response  #18 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #18 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #18 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #18 (line in Coconut source)
from prelude.Network.Wai import getRequestBodyChunk  #18 (line in Coconut source)
from prelude.Network.Wai import ifRequest  #18 (line in Coconut source)
from prelude.Network.Wai import mapResponseHeaders  #18 (line in Coconut source)
from prelude.Network.Wai import mapResponseStatus  #18 (line in Coconut source)
from prelude.Network.Wai import modifyRequest  #18 (line in Coconut source)
from prelude.Network.Wai import modifyResponse  #18 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #18 (line in Coconut source)
from prelude.Network.Wai import responseFile  #18 (line in Coconut source)
from prelude.Network.Wai import responseHeaders  #18 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #18 (line in Coconut source)
from prelude.Network.Wai import responseRaw  #18 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #18 (line in Coconut source)
from prelude.Network.Wai import responseStream  #18 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #18 (line in Coconut source)
from prelude.Network.Wai.EventSource import CloseEvent  #41 (line in Coconut source)
from prelude.Network.Wai.EventSource import CommentEvent  #41 (line in Coconut source)
from prelude.Network.Wai.EventSource import RetryEvent  #41 (line in Coconut source)
from prelude.Network.Wai.EventSource import ServerEvent_  #41 (line in Coconut source)
from prelude.Network.Wai.EventSource import eventSourceAppChan  #41 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettingsSocket  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setBeforeMainLoop  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setInstallShutdownHandler  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setLogger  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setOnException  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setOnExceptionResponse  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setServerName  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setTimeout  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplication  #42 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplicationSettings  #42 (line in Coconut source)
from prelude.Network.Wai.Handler import Warp  #56 (line in Coconut source)
from prelude.Network.Wai.Header import contentLength  #57 (line in Coconut source)
from prelude.Network.Wai.Header import parseQValueList  #57 (line in Coconut source)
from prelude.Network.Wai.Header import replaceHeader  #57 (line in Coconut source)
from prelude.Network.Wai.Middleware.AcceptOverride import acceptOverride  #58 (line in Coconut source)
from prelude.Network.Wai.Middleware.AddHeaders import addHeaders  #59 (line in Coconut source)
from prelude.Network.Wai.Middleware.Autohead import autohead  #60 (line in Coconut source)
from prelude.Network.Wai.Middleware.CleanPath import cleanPath  #61 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import cors  #62 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import simpleCors  #62 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import simpleCorsResourcePolicy  #62 (line in Coconut source)
from prelude.Network.Wai.Middleware.ForceSSL import forceSSL  #63 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCacheFolder  #64 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCompress  #64 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipIgnore  #64 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipPreCompressed  #64 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipSettings  #64 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import defaultGzipSettings  #64 (line in Coconut source)
from prelude.Network.Wai.Middleware import Gzip  #72 (line in Coconut source)
from prelude.Network.Wai.Middleware.HealthCheckEndpoint import healthCheck  #73 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import basicAuth  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBasicAuth  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBearerAuth  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware import Local  #75 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverride import methodOverride  #76 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverridePost import methodOverridePost  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.RealIp import realIp  #78 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Apache  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Callback_  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormat  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import DetailedSettings  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import DetailedWithSettings  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import FromHeader  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import RequestLoggerSettings  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import mkRequestLogger  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import defaultRequestSizeLimitSettings  #89 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import requestSizeLimitMiddleware  #89 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import setMaxLengthForRequest  #89 (line in Coconut source)
from prelude.Network.Wai.Middleware.Rewrite import rewritePureWithQueries  #94 (line in Coconut source)
from prelude.Network.Wai.Middleware.Rewrite import rewriteRoot  #94 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddleware  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddlewareOn  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddlewareOnRawPathInfo  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import addBase  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import hasSuffix  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import noDots  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import only  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import staticPolicy  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import _coconut_op_U3e_U2d_U3e  #97 (line in Coconut source)
from prelude.Network.Wai.Middleware.StreamFile import streamFile  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.StripHeaders import stripHeader  #99 (line in Coconut source)
from prelude.Network.Wai.Middleware import Timeout  #100 (line in Coconut source)
from prelude.Network.Wai.Middleware.Vhost import redirectWWW  #101 (line in Coconut source)
from prelude.Network.Wai.Middleware.Vhost import vhost  #101 (line in Coconut source)
from prelude.Network.Wai.Parse import FileInfo  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileNumberExceeded  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileSizeExceeded  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxParamSizeExceeded  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import ParamNameTooLong  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import parseContentType  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import parseHttpAccept  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBody  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBodyEx  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestFileSize  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestNumFiles  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestParmsSize  #102 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEnd  #102 (line in Coconut source)
from prelude.Network.Wai.Test import SRequest  #119 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #119 (line in Coconut source)
from prelude.Network.Wai.Test import Session  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertBody  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertBodyContains  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertClientCookieExists  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertClientCookieValue  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertContentType  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertHeader  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertNoHeader  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertStatus  #119 (line in Coconut source)
from prelude.Network.Wai.Test import deleteClientCookie  #119 (line in Coconut source)
from prelude.Network.Wai.Test import assertNoClientCookieExists  #119 (line in Coconut source)
from prelude.Network.Wai.Test import request  #119 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #119 (line in Coconut source)
from prelude.Network.Wai.Test import setPath  #119 (line in Coconut source)
from prelude.Network.Wai.Test import srequest  #119 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mapUrls  #138 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mount  #138 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mountRoot  #138 (line in Coconut source)
from prelude.base.do_notation import do  #139 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #140 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #140 (line in Coconut source)
from prelude.tests.helpers import raised  #141 (line in Coconut source)


if TYPE_CHECKING:  #144 (line in Coconut source)
    _Respond: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[Response], IO[ResponseReceived]]'  #144 (line in Coconut source)
else:  #144 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #144 (line in Coconut source)



@_coconut_tco  #147 (line in Coconut source)
def app(req: Request, respond: _Respond) -> IO[ResponseReceived]:  #147 (line in Coconut source)
    _coconut_case_match_to_0 = req.pathInfo  #148 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #149 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #149 (line in Coconut source)
        _coconut_case_match_check_0 = True  #149 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #149 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = respond(responseLBS(status200, [("Content-Type", "text/plain")], b"Hello!"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #149 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
        return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", "text/plain"),], b"Hello!"))  #149 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
        if not TYPE_CHECKING:  #150 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #150 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #150 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #150 (line in Coconut source)
                _coconut_case_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"] = consumeRequestBodyStrict(req) `bind` (body => respond(responseLBS(status200, [], body)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
            return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: respond(responseLBS(status200, [], body))))  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "show"):  #151 (line in Coconut source)
                _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #151 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["show"] = respond(responseLBS(status200, [], b" ".join([\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b" ".join([  #151 (line in Coconut source)
                req.requestMethod, req.rawPathInfo, req.rawQueryString, *(b"%b=%b" % (k.original, v) for k, v in req.requestHeaders)])))  #152 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "long"):  #154 (line in Coconut source)
                _coconut_case_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #154 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["long"] = respond(responseLBS(status200, [("Content-Type", "text/html")], b"long " * 1000))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", "text/html"),], b"long " * 1000))  #154 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #155 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #155 (line in Coconut source)
            if TYPE_CHECKING:  #155 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #155 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #155 (line in Coconut source)
                _coconut_case_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #155 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"] = respond(responseStream(status200, [("Content-Type", "text/plain")], (write, flush) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #155 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseStream(status200, [("Content-Type", "text/plain"),], lambda write, flush: (  #155 (line in Coconut source)
                mapM_(lambda n: (bind)(write(b"%d," % n), (lambda _: flush)), range(5)))))  #156 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #158 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #158 (line in Coconut source)
            if TYPE_CHECKING:  #158 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #158 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "cookie"):  #158 (line in Coconut source)
                _coconut_case_match_check_0 = True  #158 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #158 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["cookie"] = respond(responseLBS(status200, [("Set-Cookie", "a=1; Path=/")], b""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #158 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #158 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Set-Cookie", "a=1; Path=/"),], b""))  #158 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #159 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #159 (line in Coconut source)
            if TYPE_CHECKING:  #159 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #159 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "ignore"):  #159 (line in Coconut source)
                _coconut_case_match_check_0 = True  #159 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #159 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["ignore"] = respond(responseLBS(status200, [], b"ignored"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #159 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #159 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"ignored"))  #159 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "twice"):  #160 (line in Coconut source)
                _coconut_case_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #160 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["twice"] = respond(responseLBS(status200, [], b"1")) `bind` ((_) => respond(responseLBS(status200, [], b"2")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
            return _coconut_tail_call_of((bind))(respond(responseLBS(status200, [], b"1")), (lambda _: respond(responseLBS(status200, [], b"2"))))  #160 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #161 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #161 (line in Coconut source)
            if TYPE_CHECKING:  #161 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #161 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "raw"):  #161 (line in Coconut source)
                _coconut_case_match_check_0 = True  #161 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #161 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["raw"] = respond(responseRaw((receive, send) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #161 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #161 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseRaw(lambda receive, send:  #161 (line in Coconut source)
                ((bind)(receive, (lambda data: send(b"got " + data))))  #162 (line in Coconut source)
                , responseLBS(status404, [], b"")))  #163 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  # type: ignore  #164 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  # type: ignore  #164 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #164 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  # type: ignore  #164 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "boom"):  # type: ignore  #164 (line in Coconut source)
                _coconut_case_match_check_0 = True  # type: ignore  #164 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  # type: ignore  #164 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["boom"] = IO(() => 1 / 0)  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #164 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  # type: ignore  #164 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: 1 / 0)  # type: ignore  #164 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"What?"))  #165 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #147 (line in Coconut source)


@_coconut_tco  #168 (line in Coconut source)
def ask(tried: T.Any, path: str, method: str="GET", headers: T.Any=(), body: bytes=b"") -> SResponse:  #168 (line in Coconut source)
    _coconut_where_bare_0 = defaultRequest._replace(requestMethod=method.encode(), requestHeaders=[  #170 (line in Coconut source)
        (_CI(name), value.encode()) for name, value in headers])  #171 (line in Coconut source)
    _coconut_where_sent_0 = SRequest(setPath(_coconut_where_bare_0, path), body)  #173 (line in Coconut source)


    return _coconut_tail_call_of((unIO))((runSession)((srequest)(_coconut_where_sent_0), tried))  #169 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #168 (line in Coconut source)


@_coconut_tco  #176 (line in Coconut source)
def _CI(name: str) -> T.Any:  #176 (line in Coconut source)
    return _coconut_tail_call_of(mk)(name.encode())  #176 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_CI)  #176 (line in Coconut source)


@_coconut_tco  #179 (line in Coconut source)
def header(name: str, res: SResponse) -> _coconut.typing.Optional[bytes]:  #179 (line in Coconut source)
    return _coconut_tail_call_of(dict(res.simpleHeaders).get)(_CI(name))  #179 (line in Coconut source)


# Wai itself:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #179 (line in Coconut source)


def test_responses() -> None:  #184 (line in Coconut source)
    res = responseLBS(status200, [("X-A", "b"),], b"body")  #185 (line in Coconut source)
    assert responseStatus(res) == status200  #186 (line in Coconut source)
    assert responseHeaders(mapResponseHeaders(lambda hs: [*hs, (_CI("X-C"), b"d")], res)) == [(_CI("X-A"), b"b"), (_CI("X-C"), b"d")]  #187 (line in Coconut source)
    assert responseStatus(mapResponseStatus(const(status404), responseRaw(lambda _, _send: IO.__pure__(()), res))) == status404  #188 (line in Coconut source)
    assert ask(lambda _req, respond: respond(responseBuilder(status201, [], (_coconut_op_U3c_U3e)(byteString(b"a"), byteString(b"b")))), "/").simpleBody == b"ab"  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses)  #184 (line in Coconut source)


def test_show_request() -> None:  #192 (line in Coconut source)
    shown = show(setPath(defaultRequest, "/a%20b/c?d=e&f"))  #193 (line in Coconut source)
    assert 'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"' in shown, _coconut_assert_msg('\'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"\' in shown', 'shown', shown)  #194 (line in Coconut source)
    assert 'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]' in shown, _coconut_assert_msg('\'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]\' in shown', 'shown', shown)  #195 (line in Coconut source)
    assert "requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown, _coconut_assert_msg('"requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown', 'shown', shown)  #196 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_request)  #192 (line in Coconut source)


def test_basic_middleware() -> None:  #199 (line in Coconut source)
    shout = modifyResponse(_coconut_partial(mapResponseStatus, const(status201)))  #200 (line in Coconut source)
    assert ask(shout(app), "/").simpleStatus == status201  #201 (line in Coconut source)
    assert ask(ifRequest(lambda req: req.pathInfo == ["x",], shout)(app), "/").simpleStatus == status200  #202 (line in Coconut source)
    assert ask(modifyRequest(_coconut_complex_partial(setPath, {1: "/echo"}, 2, ()))(app), "/", body=b"abc").simpleBody == b"abc"  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_middleware)  #199 (line in Coconut source)


@do  #206 (line in Coconut source)
async def _session() -> Session[Unit]:  #207 (line in Coconut source)
    res = await request(setPath(defaultRequest, "/"))  #208 (line in Coconut source)
    await assertStatus(200, res)  #209 (line in Coconut source)
    await assertContentType("text/plain", res)  #210 (line in Coconut source)
    await assertBody(b"Hello!", res)  #211 (line in Coconut source)
    await assertBodyContains(b"ell", res)  #212 (line in Coconut source)
    await assertNoHeader("X-A", res)  #213 (line in Coconut source)
    await assertNoClientCookieExists("no cookie", b"a")  #214 (line in Coconut source)
    cookie = await request(setPath(defaultRequest, "/cookie"))  #215 (line in Coconut source)
    await assertHeader("Set-Cookie", b"a=1; Path=/", cookie)  #216 (line in Coconut source)
    await assertClientCookieExists("cookie", b"a")  #217 (line in Coconut source)
    await assertClientCookieValue("value", b"a", b"1")  #218 (line in Coconut source)
    shown = await request(setPath(defaultRequest, "/show"))  #219 (line in Coconut source)
    await assertBody(b"GET /show  Cookie=a=1", shown)  #220 (line in Coconut source)
    await deleteClientCookie(b"a")  #221 (line in Coconut source)
    again = await request(setPath(defaultRequest, "/show"))  #222 (line in Coconut source)
    return assertBody(b"GET /show ", again)  #223 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_session)  #206 (line in Coconut source)


def test_session() -> None:  #226 (line in Coconut source)
    assert unIO(runSession(_session(), app)) == ()  #227 (line in Coconut source)
    failing = (bind)(request(setPath(defaultRequest, "/")), _coconut_partial(assertStatus, 404))  #228 (line in Coconut source)
    failure = raised(lambda: unIO(runSession(failing, app)))  #229 (line in Coconut source)
    assert "Expected status code 404, but received 200" in str(failure)  #230 (line in Coconut source)


# Headers and forms:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_session)  #226 (line in Coconut source)


def test_header() -> None:  #235 (line in Coconut source)
    assert contentLength([(_CI("content-length"), b"12"),]) == Just(12)  #236 (line in Coconut source)
    assert contentLength([(_CI("Content-Length"), b"-1"),]) == nothing  #237 (line in Coconut source)
    assert replaceHeader("A", b"2", [(_CI("a"), b"1"), (_CI("b"), b"1")]) == [(_CI("A"), b"2"), (_CI("b"), b"1")]  #238 (line in Coconut source)
    assert parseQValueList(b"gzip, br;q=0.5, x;q=0, y;q=1.000, z;q=2") == [  #239 (line in Coconut source)
        (b"gzip", Just(1000)), (b"br", Just(500)), (b"x", Just(0)), (b"y", Just(1000)), (b"z", nothing)]  #240 (line in Coconut source)
    assert parseContentType(b'text/html; charset="utf-8"; x=y') == (b"text/html", [(b"charset", b"utf-8"), (b"x", b"y")])  #242 (line in Coconut source)
    assert parseHttpAccept(b"text/*;q=0.5, */*;q=0.5, text/html, text/plain;q=0.5") == [  #243 (line in Coconut source)
        b"text/html", b"text/plain", b"text/*", b"*/*"]  #244 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header)  #235 (line in Coconut source)


_FORM = b"\r\n".join([  #248 (line in Coconut source)
    b"ignored", b"--XX", b'Content-Disposition: form-data; name="a"', b"", b"1\r\n2--X", b"--XX",  #249 (line in Coconut source)
    b'Content-Disposition: form-data; name="f"; filename="f.txt"', b"Content-Type: text/plain", b"", b"contents\r\n", b"--XX",  #250 (line in Coconut source)
    b'content-disposition: form-data; name="g"; filename=""', b"", b"", b"--XX--", b"ignored"])  #251 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def _form_request(body: bytes, size: int, content_type: str="multipart/form-data; boundary=XX") -> Request:  #255 (line in Coconut source)
    _coconut_where_pieces_0 = iter([body[i:i + size] for i in range(0, len(body), size)])  #259 (line in Coconut source)


    return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(_coconut_where_pieces_0, b"")), defaultRequest._replace(  #256 (line in Coconut source)
        requestMethod=b"POST", requestHeaders=[(_CI("Content-Type"), content_type.encode()),], requestBodyLength=ChunkedBody()))  #257 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_request)  #255 (line in Coconut source)


@pytest.mark.parametrize("size", [1, 2, 3, 7, 50, 1000])  #262 (line in Coconut source)
def test_multipart(size: int) -> None:  #263 (line in Coconut source)
    fields, files = unIO(parseRequestBody(lbsBackEnd, _form_request(_FORM, size)))  #264 (line in Coconut source)
    assert fields == [(b"a", b"1\r\n2--X"),]  #265 (line in Coconut source)
    assert files == [  #266 (line in Coconut source)
        (b"f", FileInfo(b"f.txt", b"text/plain", b"contents\r\n")),  #267 (line in Coconut source)
        (b"g", FileInfo(b"", b"application/octet-stream", b""))]  #268 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multipart)  #262 (line in Coconut source)


def test_form_limits() -> None:  #272 (line in Coconut source)
    parse = lambda options, body=_FORM: raised(lambda: unIO(parseRequestBodyEx(options, lbsBackEnd, _form_request(body, 10))))  #273 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestParmsSize(3, defaultParseRequestBodyOptions)), MaxParamSizeExceeded)  #274 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestNumFiles(1, defaultParseRequestBodyOptions)), MaxFileNumberExceeded)  #275 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestFileSize(5, defaultParseRequestBodyOptions)), MaxFileSizeExceeded)  #276 (line in Coconut source)
    long_name = _FORM.replace(b'name="a"', b'name="' + b"a" * 33 + b'"')  #277 (line in Coconut source)
    assert (isinstance)(parse(defaultParseRequestBodyOptions, long_name), ParamNameTooLong)  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_form_limits)  #272 (line in Coconut source)


def test_urlencoded_and_others() -> None:  #281 (line in Coconut source)
    form = _form_request(b"a=1&b=x+y%26", 4, "application/x-www-form-urlencoded; charset=utf-8")  #282 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, form)) == ([(b"a", b"1"), (b"b", b"x y&")], [])  #283 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, _form_request(b"{}", 4, "application/json"))) == ([], [])  #284 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urlencoded_and_others)  #281 (line in Coconut source)


def test_temp_files() -> None:  #287 (line in Coconut source)
    @_coconut_tco  #288 (line in Coconut source)
    def use(state: T.Any) -> IO[(_coconut.typing.Tuple[str, bytes])]:  #288 (line in Coconut source)
        parsed = parseRequestBody(_coconut_partial(tempFileBackEnd, state), _form_request(_FORM, 10))  #289 (line in Coconut source)
        @_coconut_tco  #290 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #290 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #290 (line in Coconut source)
            _coconut_match_check_0 = False  #290 (line in Coconut source)
            if TYPE_CHECKING:  #290 (line in Coconut source)
                _coconut_match_set_name_files = _coconut_sentinel  #290 (line in Coconut source)
                files = _coconut_sentinel  #290 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #290 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #290 (line in Coconut source)
            if _coconut_match_args_len == 1:  #290 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #290 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #290 (line in Coconut source)
                    _coconut_match_set_name_files = _coconut_match_temp_0[1]  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_0 = True  #290 (line in Coconut source)
            if _coconut_match_check_0:  #290 (line in Coconut source)
                files = _coconut_match_set_name_files  #290 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #290 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return parsed `bind` (def ((_, files)) => IO(() => (files[0][1].fileContent, _read(files[0][1].fileContent))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #290 (line in Coconut source)
            if _coconut_match_check_0 is False:  #290 (line in Coconut source)
                raise _coconut_FunctionMatchError('return parsed `bind` (def ((_, files)) => IO(() => (files[0][1].fileContent, _read(files[0][1].fileContent))))', _coconut_match_args)  #290 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: (files[0][1].fileContent, _read(files[0][1].fileContent)))  #290 (line in Coconut source)

        return _coconut_tail_call_of((bind))(parsed, (_coconut_lambda_0))  #290 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, {"T": lambda: T, "IO": lambda: IO, "_coconut": lambda: _coconut, "str": lambda: str, "bytes": lambda: bytes})  #288 (line in Coconut source)


    path, contents = unIO(runResourceT(withInternalState(use)))  #291 (line in Coconut source)
    assert contents == b"contents\r\n", _coconut_assert_msg('contents == b"contents\\r\\n"', 'contents', contents)  #292 (line in Coconut source)
    assert (isinstance)(raised(lambda: _read(path)), FileNotFoundError)  #293 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temp_files)  #287 (line in Coconut source)


def _read(path: str) -> bytes:  #296 (line in Coconut source)
    with open(path, "rb") as f:  #297 (line in Coconut source)
        return f.read()  #298 (line in Coconut source)


# Middleware:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #296 (line in Coconut source)


def test_headers_middleware() -> None:  #303 (line in Coconut source)
    added = addHeaders([("X-Frame-Options", "DENY"),])(app)  #304 (line in Coconut source)
    assert header("x-frame-options", ask(added, "/")) == b"DENY"  #305 (line in Coconut source)
    assert header("x-frame-options", ask(modifyResponse(stripHeader("X-Frame-Options"))(added), "/")) is None  #306 (line in Coconut source)
    head = ask(autohead(app), "/", "HEAD")  #307 (line in Coconut source)
    assert (head.simpleBody, header("Content-Type", head)) == (b"", b"text/plain")  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_headers_middleware)  #303 (line in Coconut source)


def test_overrides() -> None:  #311 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "POST").simpleBody.startswith(b"PUT /show")  #312 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "GET").simpleBody.startswith(b"GET /show")  #313 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #314 (line in Coconut source)
    assert ask(methodOverridePost(app), "/show", "POST", form, b"_method=DELETE&a=b").simpleBody.startswith(b"DELETE")  #315 (line in Coconut source)
    assert ask(methodOverridePost(app), "/echo", "POST", form, b"_method=DELETE&a=b").simpleBody == b"_method=DELETE&a=b"  #316 (line in Coconut source)
    assert b"Accept=text/x" in ask(acceptOverride(app), "/show?_accept=text/x", headers=[("Accept", "a/b"),]).simpleBody  #317 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overrides)  #311 (line in Coconut source)


def test_redirects() -> None:  #320 (line in Coconut source)
    res = ask(forceSSL(app), "/a?b=c", headers=[("Host", "example.com"),])  #321 (line in Coconut source)
    assert (res.simpleStatus.statusCode, header("Location", res)) == (301, b"https://example.com/a?b=c")  #322 (line in Coconut source)
    assert ask(forceSSL(app), "/", headers=[("Host", "example.com"), ("X-Forwarded-Proto", "https")]).simpleBody == b"Hello!"  #323 (line in Coconut source)
    www = redirectWWW("https://example.com/", app)  #324 (line in Coconut source)
    assert header("Location", ask(www, "/", headers=[("Host", "www.example.com"),])) == b"https://example.com/"  #325 (line in Coconut source)
    assert ask(www, "/", headers=[("Host", "example.com"),]).simpleBody == b"Hello!"  #326 (line in Coconut source)
    clean = cleanPath(lambda path: Left(b"/clean") if path == ["dirty",] else Right(path), b"http://a", const(app))  #327 (line in Coconut source)
    assert header("Location", ask(clean, "/dirty?x=y")) == b"http://a/clean?x=y"  #328 (line in Coconut source)
    assert ask(clean, "/").simpleBody == b"Hello!"  #329 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #320 (line in Coconut source)


def test_routing_middleware() -> None:  #332 (line in Coconut source)
    assert ask(healthCheck(app), "/_healthz").simpleBody == b"-"  #333 (line in Coconut source)
    urls = mapUrls((_coconut_op_U3c_U7c_U3e)(mount("api", app), mount("a", mountRoot(app))))  #334 (line in Coconut source)
    assert ask(urls, "/api/show").simpleBody == b"GET /show "  #335 (line in Coconut source)
    assert [ask(urls, path).simpleStatus.statusCode for path in ["/a", "/api/", "/nope", "/"]] == [200, 404, 404, 404]  #336 (line in Coconut source)
    hosts = vhost([(lambda req: req.requestHeaderHost == Just(b"a.com"), app),], lambda _req, respond: respond(responseLBS(status200, [], b"other")))  #337 (line in Coconut source)
    assert [ask(hosts, "/", headers=[("Host", host),]).simpleBody for host in ["a.com", "b.com"]] == [b"Hello!", b"other"]  #338 (line in Coconut source)
    rewritten = rewritePureWithQueries(lambda paths, _headers: (["show", *paths[0][1:]][:1], paths[1]))(app)  #339 (line in Coconut source)
    assert ask(rewritten, "/old?a=b").simpleBody == b"GET /show ?a=b"  #340 (line in Coconut source)
    assert ask(rewriteRoot("show")(app), "/").simpleBody == b"GET /show "  #341 (line in Coconut source)
    selection = (_coconut_op_U3c_U3e)(selectMiddlewareOnRawPathInfo(b"/", addHeaders([("X", "1"),])), selectMiddlewareOn(const(True), addHeaders([("X", "2"),])))  #342 (line in Coconut source)
    assert [header("X", ask(selectMiddleware(selection)(app), path)) for path in ["/", "/show"]] == [b"1", b"2"]  #343 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routing_middleware)  #332 (line in Coconut source)


def test_real_ip() -> None:  #346 (line in Coconut source)
    remote = lambda req, respond: respond(responseLBS(status200, [], req.remoteHost.host.encode()))  #347 (line in Coconut source)
    from_proxy = modifyRequest(lambda req: req._replace(remoteHost=req.remoteHost._replace(host="127.0.0.1")))  #348 (line in Coconut source)
    forwarded = [("X-Forwarded-For", "6.6.6.6, 1.2.3.4, 10.0.0.1"),]  #349 (line in Coconut source)
    assert ask(from_proxy(realIp(remote)), "/", headers=forwarded).simpleBody == b"1.2.3.4"  #350 (line in Coconut source)
    from_elsewhere = modifyRequest(lambda req: req._replace(remoteHost=req.remoteHost._replace(host="9.9.9.9")))  #351 (line in Coconut source)
    assert ask(from_elsewhere(realIp(remote)), "/", headers=forwarded).simpleBody == b"9.9.9.9"  #352 (line in Coconut source)
    local = Local.local(responseLBS(status404, [], b""))  #353 (line in Coconut source)
    assert ask(from_proxy(local(app)), "/").simpleBody == b"Hello!"  #354 (line in Coconut source)
    assert ask(from_elsewhere(local(app)), "/").simpleStatus == status404  #355 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_real_ip)  #346 (line in Coconut source)


def test_basic_auth() -> None:  #358 (line in Coconut source)
    protected = basicAuth(lambda user, password: IO.__pure__((user, password) == (b"ann", b"s:cret")), "Realm")(app)  #359 (line in Coconut source)
    refused = ask(protected, "/")  #360 (line in Coconut source)
    assert (refused.simpleStatus.statusCode, header("WWW-Authenticate", refused)) == (401, b'Basic realm="Realm"')  #361 (line in Coconut source)
    assert ask(protected, "/", headers=[("Authorization", "Basic YW5uOnM6Y3JldA=="),]).simpleBody == b"Hello!"  #362 (line in Coconut source)
    assert ask(protected, "/", headers=[("Authorization", "Basic YW5uOng="),]).simpleStatus.statusCode == 401  #363 (line in Coconut source)
    assert extractBasicAuth(b"basic YW5uOnM6Y3JldA==") == Just((b"ann", b"s:cret"))  #364 (line in Coconut source)
    assert extractBasicAuth(b"Bearer abc") == nothing  #365 (line in Coconut source)
    assert extractBearerAuth(b"Bearer abc") == Just(b"abc")  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_auth)  #358 (line in Coconut source)


def test_gzip(tmp_path: T.Any) -> None:  #369 (line in Coconut source)
    accepts = [("Accept-Encoding", "deflate, gzip"),]  #370 (line in Coconut source)
    zipped = Gzip.gzip(defaultGzipSettings)(app)  #371 (line in Coconut source)
    res = ask(zipped, "/long", headers=accepts)  #372 (line in Coconut source)
    assert (header("Content-Encoding", res), header("Vary", res)) == (b"gzip", b"Accept-Encoding")  #373 (line in Coconut source)
    assert gzip.decompress(res.simpleBody) == b"long " * 1000  #374 (line in Coconut source)
    assert gzip.decompress(ask(zipped, "/stream", headers=accepts).simpleBody) == b"0,1,2,3,4,"  #375 (line in Coconut source)
    untouched = [  #376 (line in Coconut source)
        ask(zipped, "/long"), ask(zipped, "/", headers=accepts), ask(zipped, "/long", headers=[("Accept-Encoding", "gzip;q=0"),])]  #377 (line in Coconut source)
    assert [header("Content-Encoding", res) for res in untouched] == [None,] * 3  #379 (line in Coconut source)
    assert header("Vary", untouched[0]) == b"Accept-Encoding"  #380 (line in Coconut source)
    page = tmp_path / "page.html"  #381 (line in Coconut source)
    page.write_bytes(b"page " * 1000)  #382 (line in Coconut source)
    files = lambda _req, respond: respond(responseFile(status200, [("Content-Type", "text/html"),], str(page)))  #383 (line in Coconut source)
    serve = lambda how: ask(Gzip.gzip(GzipSettings(gzipFiles=how))(files), "/", headers=accepts)  #384 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipIgnore())) is None  #385 (line in Coconut source)
    cache = tmp_path / "cache"  #386 (line in Coconut source)
    results = [serve(GzipCompress()), serve(GzipCacheFolder(str(cache))), serve(GzipCacheFolder(str(cache)))]  #387 (line in Coconut source)
    assert [gzip.decompress(res.simpleBody) for res in results] == [b"page " * 1000,] * 3  #388 (line in Coconut source)
    assert len(list(cache.iterdir())) == 1  #389 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipPreCompressed(GzipIgnore()))) is None  #390 (line in Coconut source)
    (tmp_path / "page.html.gz").write_bytes(gzip.compress(b"made before"))  #391 (line in Coconut source)
    assert gzip.decompress(serve(GzipPreCompressed(GzipIgnore())).simpleBody) == b"made before"  #392 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gzip)  #369 (line in Coconut source)


def test_static(tmp_path: T.Any) -> None:  #395 (line in Coconut source)
    root = tmp_path / "root"  #396 (line in Coconut source)
    root.mkdir()  #397 (line in Coconut source)
    (root / "a.css").write_text("css")  #398 (line in Coconut source)
    (root / "b.exe").write_text("exe")  #399 (line in Coconut source)
    (root / "index.html").write_text("index")  #400 (line in Coconut source)
    (tmp_path / "secret.css").write_text("secret")  #401 (line in Coconut source)
    served = staticPolicy((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(noDots(), ((_coconut_op_U3c_U7c_U3e)(hasSuffix(".css"), only([("", "index.html"),])))), addBase(str(root))))(app)  #402 (line in Coconut source)
    css = ask(served, "/a.css")  #403 (line in Coconut source)
    assert (css.simpleBody, header("Content-Type", css)) == (b"css", b"text/css; charset=utf-8")  #404 (line in Coconut source)
    assert ask(served, "/").simpleBody == b"index"  #405 (line in Coconut source)
    missing = ["/b.exe", "/../secret.css", "/%2e%2e/secret.css", "/..%2fsecret.css", "//etc/a.css", "/a.css%00.css", "/nope.css"]  #406 (line in Coconut source)
    assert [ask(served, path).simpleBody for path in missing] == [b"What?",] * len(missing)  #407 (line in Coconut source)
    assert ask(served, "/a.css", "POST").simpleBody == b"What?"  #408 (line in Coconut source)
    streamed = ask(streamFile(served), "/a.css")  #409 (line in Coconut source)
    assert (streamed.simpleBody, header("Content-Length", streamed)) == (b"css", b"3")  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #395 (line in Coconut source)


def test_cors() -> None:  #413 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/", headers=[("Origin", "http://a"),])) == b"*"  #414 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/")) is None  #415 (line in Coconut source)
    chosen = cors(const(Just(simpleCorsResourcePolicy._replace(  #416 (line in Coconut source)
        corsOrigins=Just(([b"http://a",], True)),  #417 (line in Coconut source)
        corsMethods=[b"PUT",],  #418 (line in Coconut source)
        corsRequestHeaders=["X-Token",],  #419 (line in Coconut source)
        corsExposedHeaders=Just(["X-Total",]),  #420 (line in Coconut source)
        corsMaxAge=Just(60),  #421 (line in Coconut source)
        corsVaryOrigin=True  #422 (line in Coconut source)
        ))))(app)  #423 (line in Coconut source)
    res = ask(chosen, "/", headers=[("Origin", "http://a"),])  #424 (line in Coconut source)
    assert [header(name, res) for name in [  #425 (line in Coconut source)
        "Access-Control-Allow-Origin", "Access-Control-Allow-Credentials", "Vary", "Access-Control-Expose-Headers"  #426 (line in Coconut source)
        ]] == [b"http://a", b"true", b"Origin", b"X-Total"]  #427 (line in Coconut source)
    assert ask(chosen, "/", headers=[("Origin", "http://b"),]).simpleBody == b"Unsupported origin: http://b"  #428 (line in Coconut source)
    preflight = lambda method, asked: ask(chosen, "/", "OPTIONS", [  #429 (line in Coconut source)
        ("Origin", "http://a"), ("Access-Control-Request-Method", method), ("Access-Control-Request-Headers", asked)])  #430 (line in Coconut source)
    ok = preflight("PUT", "x-token, accept")  #432 (line in Coconut source)
    assert (ok.simpleStatus, header("Access-Control-Allow-Methods", ok), header("Access-Control-Max-Age", ok)) == (  #433 (line in Coconut source)
        status200, b"PUT, GET, HEAD, POST", b"60")  #434 (line in Coconut source)
    assert [preflight(*args).simpleStatus.statusCode for args in [("DELETE", "accept"), ("PUT", "x-other")]] == [400, 400]  #436 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cors)  #413 (line in Coconut source)


def test_size_limit() -> None:  #439 (line in Coconut source)
    limited = requestSizeLimitMiddleware(setMaxLengthForRequest(const(IO.__pure__(Just(10))), defaultRequestSizeLimitSettings))(app)  #440 (line in Coconut source)
    assert ask(limited, "/echo", body=b"a" * 10).simpleBody == b"a" * 10  #441 (line in Coconut source)
    over = ask(limited, "/echo", body=b"a" * 11)  #442 (line in Coconut source)
    assert (over.simpleStatus.statusCode, over.simpleBody[:15]) == (413, b"Request body to")  #443 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_size_limit)  #439 (line in Coconut source)


def test_timeout() -> None:  #446 (line in Coconut source)
    slow = lambda _req, respond: (bind)(threadDelay(5 * 10**6), (lambda _: respond(responseLBS(status200, [], b""))))  #447 (line in Coconut source)
    assert ask(Timeout.timeoutAs(responseLBS(status404, [], b"late"), 0)(slow), "/").simpleBody == b"late"  #448 (line in Coconut source)
    assert ask(Timeout.timeout(5)(app), "/").simpleBody == b"Hello!"  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #446 (line in Coconut source)


def _logged(output_format: T.Any, path: str, **kwargs: T.Any) -> str:  #452 (line in Coconut source)
    lines: T.List[str] = []  #453 (line in Coconut source)
    settings = RequestLoggerSettings(output_format, destination=Callback_(lambda line: IO(lambda: ident((), side_effect=lambda _: lines.append(line)))))  #454 (line in Coconut source)
    ask(unIO(mkRequestLogger(settings))(app), path, **kwargs)  #455 (line in Coconut source)
    return "".join(lines)  #456 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #452 (line in Coconut source)


def test_request_logger() -> None:  #459 (line in Coconut source)
    apache = _logged(Apache(FromHeader()), "/?a=b", headers=[("X-Real-IP", "1.2.3.4"), ("Referer", "r"), ("User-Agent", "u")])  #460 (line in Coconut source)
    assert apache.startswith("1.2.3.4 - - [")  #461 (line in Coconut source)
    assert apache.endswith('] "GET / HTTP/1.0" 200 - "r" "u"\n')  #462 (line in Coconut source)
    custom = CustomOutputFormat(lambda _date, req, status, size: "{_coconut_format_0} {_coconut_format_1} {_coconut_format_2}".format(_coconut_format_0=(req.rawPathInfo.decode()), _coconut_format_1=(status.statusCode), _coconut_format_2=(show(size))))  #463 (line in Coconut source)
    assert _logged(custom, "/nope") == "/nope 404 Nothing"  #464 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #465 (line in Coconut source)
    hiding = DetailedSettings(useColors=False, mModifyParams=Just(lambda param: nothing if param[0] == b"password" else Just(param)))  #466 (line in Coconut source)
    detailed = _logged(DetailedWithSettings(hiding), "/echo", method="POST", headers=form, body=b"a=1&password=hunter2")  #467 (line in Coconut source)
    assert detailed.startswith('POST /echo\n  Params: [("a","1")]\n  Accept: \n  Status: 200 OK 0.')  #468 (line in Coconut source)
    assert "hunter2" not in detailed, _coconut_assert_msg('"hunter2" not in detailed', 'detailed', detailed)  #469 (line in Coconut source)


# Events:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_request_logger)  #459 (line in Coconut source)


def test_event_source() -> None:  #474 (line in Coconut source)
    chan = unIO(newChan)  #475 (line in Coconut source)
    events = [  #476 (line in Coconut source)
        ServerEvent_(Just(b"tick"), Just(b"1"), [b"one\ntwo",]), CommentEvent(b"hi"), RetryEvent(500), CloseEvent()]  #477 (line in Coconut source)
# (it gets what's written once it's started)
    unIO(forkIO((bind)(threadDelay(50000), (lambda _: mapM_(_coconut_partial(writeChan, chan), events)))))  #480 (line in Coconut source)
    res = ask(eventSourceAppChan(chan), "/")  #481 (line in Coconut source)
    assert res.simpleBody == b"event:tick\nid:1\ndata:one\ndata:two\n\n:hi\n\nretry:500\n\n", _coconut_assert_msg('res.simpleBody == b"event:tick\\nid:1\\ndata:one\\ndata:two\\n\\n:hi\\n\\nretry:500\\n\\n"', 'res.simpleBody', res.simpleBody)  #482 (line in Coconut source)
    assert header("Content-Type", res) == b"text/event-stream"  #483 (line in Coconut source)


# Warp:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_event_source)  #474 (line in Coconut source)


def _talk(port: int, *sent: bytes) -> bytes:  #488 (line in Coconut source)
    """Everything that the server says until it closes the connection."""  #489 (line in Coconut source)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #490 (line in Coconut source)
        (consume)((map)(sock.sendall, sent))  #491 (line in Coconut source)
        return b"".join(iter(lambda: sock.recv(65536), b""))  #492 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_talk)  #488 (line in Coconut source)


@_coconut_tco  #495 (line in Coconut source)
def _to_warp(*sent: bytes, settings: T.Any=defaultSettings, served: T.Any=app) -> bytes:  #495 (line in Coconut source)
    return _coconut_tail_call_of((unIO))(withApplicationSettings(settings, IO.__pure__(served), lambda port: IO(lambda: _talk(port, *sent))))  #496 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_warp)  #495 (line in Coconut source)


_quiet = setOnException(lambda _req, _exc: IO.__pure__(()), defaultSettings)  #499 (line in Coconut source)


def test_warp_keep_alive() -> None:  #502 (line in Coconut source)
    answers = _to_warp(  #503 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n",  #504 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nContent-Length: 3\r\n\r\nabc",  #505 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nTransfer-Encoding: chunked\r\n\r\n3;x=y\r\ndef\r\n1\r\ng\r\n0\r\nTrailer: 1\r\n\r\n",  #506 (line in Coconut source)
        b"POST /ignore HTTP/1.1\r\nHost: a\r\nContent-Length: 5\r\n\r\nabcde",  #508 (line in Coconut source)
        b"HEAD /long HTTP/1.1\r\nHost: a\r\n\r\n",  #509 (line in Coconut source)
        b"GET /stream HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n",  #510 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n")  #511 (line in Coconut source)
    heads = [piece.split(b"\r\n\r\n")[:2] for piece in answers.split(b"HTTP/1.1 ")[1:]]  #513 (line in Coconut source)
    assert [head.split(b"\r\n")[0] for head, _body in heads] == [b"200 OK",] * 6  #514 (line in Coconut source)
    assert [body for _head, body in heads] == [b"Hello!", b"abc", b"defg", b"ignored", b"", b"2\r\n0,\r\n2\r\n1,\r\n2\r\n2,\r\n2\r\n3,\r\n2\r\n4,\r\n0"]  #515 (line in Coconut source)
    assert b"Content-Length: 5000" in heads[4][0], _coconut_assert_msg('b"Content-Length: 5000" in heads[4][0]', 'heads[4][0]', heads[4][0])  #516 (line in Coconut source)
    assert b"Server: Warp/" in heads[0][0] and b"Date: " in heads[0][0]  #517 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_keep_alive)  #502 (line in Coconut source)


def test_warp_http10() -> None:  #520 (line in Coconut source)
    old = _to_warp(b"GET /stream HTTP/1.0\r\n\r\n")  #521 (line in Coconut source)
    assert old.startswith(b"HTTP/1.0 200 OK\r\n") and old.endswith(b"\r\n\r\n0,1,2,3,4,")  #522 (line in Coconut source)
    kept = _to_warp(b"GET / HTTP/1.0\r\nConnection: keep-alive\r\n\r\n", b"GET / HTTP/1.0\r\n\r\n")  #523 (line in Coconut source)
    assert kept.count(b"Hello!") == 2 and b"Connection: keep-alive" in kept  #524 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_http10)  #520 (line in Coconut source)


@pytest.mark.parametrize("sent, code", [  #527 (line in Coconut source)
    (b"nonsense\r\n\r\n", 400),  #528 (line in Coconut source)
    (b"GET / HTTP/2.0\r\n\r\n", 400),  #529 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nbad header\r\n\r\n", 400),  #530 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nHost : a\r\n\r\n", 400),  #531 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n", 400),  #532 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nContent-Length: 4\r\n\r\nabcd", 400),  #533 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: +3\r\n\r\nabc", 400),  #534 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nA: " + b"a" * 100000 + b"\r\n\r\n", 431)])  #535 (line in Coconut source)
def test_warp_bad_requests(sent: bytes, code: int) -> None:  #537 (line in Coconut source)
    answer = _to_warp(sent, b"GET / HTTP/1.1\r\n\r\n", settings=_quiet)  #538 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 %d " % code)  #539 (line in Coconut source)
    assert answer.count(b"HTTP/1.1 ") == 1  #540 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_bad_requests)  #527 (line in Coconut source)


def test_warp_exceptions() -> None:  #543 (line in Coconut source)
    answer = _to_warp(b"GET /boom HTTP/1.1\r\n\r\n", b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n", settings=_quiet)  #544 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 500 ") and b"Something went wrong" in answer and answer.endswith(b"Hello!")  #545 (line in Coconut source)
    seen: T.List[T.Any] = []  #546 (line in Coconut source)
    settings = (setServerName)(b"",  #547 (line in Coconut source)
        ((_coconut_lambda_partial(setOnExceptionResponse, lambda exc: responseLBS(status404, [], type(exc).__name__.encode()))))(  #548 (line in Coconut source)
        (setOnException)(lambda req, exc: IO(lambda: ident((), side_effect=lambda _: seen.append((req, type(exc))))), defaultSettings)))  #547 (line in Coconut source)
    custom = _to_warp(b"GET /boom HTTP/1.1\r\nConnection: close\r\n\r\n", settings=settings)  #550 (line in Coconut source)
    assert custom.endswith(b"ZeroDivisionError") and b"Server:" not in custom  #551 (line in Coconut source)
    assert [(fmap(((lambda _coconut_obj: _coconut_obj.pathInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("pathInfo")), req), exc) for req, exc in seen] == [(Just(["boom",]), ZeroDivisionError),]  #552 (line in Coconut source)
# (a second response can't be sent)
    assert _to_warp(b"GET /twice HTTP/1.1\r\n\r\n", settings=_quiet).endswith(b"\r\n\r\n1")  #554 (line in Coconut source)
# testWithApplication throws them here
    assert (isinstance)(raised(lambda: unIO(Warp.testWithApplication(  #556 (line in Coconut source)
        IO.__pure__(app), lambda port: (bind)(IO(lambda: _talk(port, b"GET /boom HTTP/1.1\r\n\r\n")), (lambda _: threadDelay(10**6)))))),  #557 (line in Coconut source)
        ZeroDivisionError)  #558 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_exceptions)  #543 (line in Coconut source)


def test_warp_files(tmp_path: T.Any) -> None:  #561 (line in Coconut source)
    path = tmp_path / "file.txt"  #562 (line in Coconut source)
    path.write_bytes(b"0123456789")  #563 (line in Coconut source)
    files = lambda req, respond: respond(  #564 (line in Coconut source)
        responseFile(status200, [], str(path) if req.pathInfo != ["nope",] else "/nope", nothing if req.pathInfo != ["part",] else Just(FilePart(2, 3, 10))))  #565 (line in Coconut source)
    get = lambda extra=b"", target=b"/", method=b"GET": _to_warp(  #567 (line in Coconut source)
        method + b" " + target + b" HTTP/1.1\r\n" + extra + b"Connection: close\r\n\r\n", served=files  #568 (line in Coconut source)
        ).split(b"\r\n\r\n", 1)  #569 (line in Coconut source)
    head, body = get()  #570 (line in Coconut source)
    modified = next((line for line in head.split(b"\r\n") if line.startswith(b"Last-Modified: "))).split(b": ")[1]  #571 (line in Coconut source)
    assert body == b"0123456789" and b"Content-Length: 10" in head and b"Accept-Ranges: bytes" in head  #572 (line in Coconut source)
    def answer(extra: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #573 (line in Coconut source)
        found, contents = get(extra)  #574 (line in Coconut source)
        return (found[9:12], contents)  #575 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None, {"bytes": lambda: bytes, "_coconut": lambda: _coconut})  #573 (line in Coconut source)


    assert [answer(extra) for extra in [  #576 (line in Coconut source)
        b"Range: bytes=2-4\r\n",  #577 (line in Coconut source)
        b"Range: bytes=7-\r\n",  #578 (line in Coconut source)
        b"Range: bytes=-2\r\n",  #579 (line in Coconut source)
        b"Range: bytes=20-\r\n",  #580 (line in Coconut source)
        b"If-Modified-Since: " + modified + b"\r\n",  #581 (line in Coconut source)
        b"If-Unmodified-Since: Sat, 01 Jan 2000 00:00:00 GMT\r\n",  #582 (line in Coconut source)
        b"If-Range: Sat, 01 Jan 2000 00:00:00 GMT\r\nRange: bytes=2-4\r\n",  #583 (line in Coconut source)
        b"If-Range: " + modified + b"\r\nRange: bytes=2-4\r\n"  #584 (line in Coconut source)
        ]] == [  #585 (line in Coconut source)
        (b"206", b"234"), (b"206", b"789"), (b"206", b"89"), (b"416", b""), (b"304", b""), (b"412", b""), (b"200", b"0123456789"), (b"206", b"234")]  #586 (line in Coconut source)
    assert b"Content-Range: bytes 2-4/10" in get(b"Range: bytes=2-4\r\n")[0]  #588 (line in Coconut source)
    part_head, part = get(target=b"/part")  #589 (line in Coconut source)
    assert part == b"234" and b"Content-Range: bytes 2-4/10" in part_head  #590 (line in Coconut source)
    assert get(target=b"/nope")[0].startswith(b"HTTP/1.1 404 ")  #591 (line in Coconut source)
    assert get(method=b"HEAD")[1] == b""  #592 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_files)  #561 (line in Coconut source)


def test_warp_expect_continue() -> None:  #595 (line in Coconut source)
    def talk(port: int) -> T.List[bytes]:  #596 (line in Coconut source)
        with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #597 (line in Coconut source)
            sock.sendall(b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nExpect: 100-continue\r\nConnection: close\r\n\r\n")  #598 (line in Coconut source)
            first = sock.recv(100)  #599 (line in Coconut source)
            sock.sendall(b"abc")  #600 (line in Coconut source)
            return [first, b"".join(iter(lambda: sock.recv(65536), b""))]  #601 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #596 (line in Coconut source)


    first, rest = unIO(withApplication(IO.__pure__(app), lambda port: IO(lambda: talk(port))))  #602 (line in Coconut source)
    assert first == b"HTTP/1.1 100 Continue\r\n\r\n", _coconut_assert_msg('first == b"HTTP/1.1 100 Continue\\r\\n\\r\\n"', 'first', first)  #603 (line in Coconut source)
    assert rest.startswith(b"HTTP/1.1 200 OK") and rest.endswith(b"abc")  #604 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_expect_continue)  #595 (line in Coconut source)


def test_warp_raw_and_timeout() -> None:  #607 (line in Coconut source)
    assert _to_warp(b"GET /raw HTTP/1.1\r\n\r\nhello") == b"got hello"  #608 (line in Coconut source)
# (someone who doesn't finish a request is hung up on)
    started = time.monotonic()  #610 (line in Coconut source)
    assert _to_warp(b"GET / HTTP/1.1\r\n", settings=setTimeout(1, _quiet)) == b""  #611 (line in Coconut source)
    assert 0.5 < time.monotonic() - started < 4  #612 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_raw_and_timeout)  #607 (line in Coconut source)


def test_warp_logger_and_shutdown() -> None:  #615 (line in Coconut source)
    seen: T.List[T.Any] = []  #616 (line in Coconut source)
    stop: T.List[T.Any] = []  #617 (line in Coconut source)
    note = lambda xs, x: IO(lambda: ident((), side_effect=lambda _: xs.append(x)))  #618 (line in Coconut source)
    port, sock = unIO(openFreePort())  #619 (line in Coconut source)
    settings = (setInstallShutdownHandler)(_coconut_partial(note, stop), (setBeforeMainLoop)(note(seen, "ready"), (setLogger)(  #620 (line in Coconut source)
        lambda req, status, size: note(seen, (req.rawPathInfo, status.statusCode, size)), defaultSettings)))  #621 (line in Coconut source)
    server = threading.Thread(target=lambda: unIO(runSettingsSocket(settings, sock, app)))  #623 (line in Coconut source)
    server.start()  #624 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n").endswith(b"Hello!")  #625 (line in Coconut source)
    unIO(stop[0])  #626 (line in Coconut source)
    server.join(5)  #627 (line in Coconut source)
    assert not server.is_alive()  #628 (line in Coconut source)
    assert seen == ["ready", (b"/", 200, nothing)]  #629 (line in Coconut source)
    assert (isinstance)(raised(lambda: _talk(port, b"")), OSError)  #630 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_logger_and_shutdown)  #615 (line in Coconut source)


def test_warp_can_be_killed() -> None:  #633 (line in Coconut source)
    port, sock = unIO(openFreePort())  #634 (line in Coconut source)
    thread = unIO(forkIO(runSettingsSocket(defaultSettings, sock, app)))  #635 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.0\r\n\r\n").endswith(b"Hello!")  #636 (line in Coconut source)
    unIO(killThread(thread))  #637 (line in Coconut source)
    unIO(threadDelay(200000))  #638 (line in Coconut source)
    assert (unIO)(getRequestBodyChunk(defaultRequest)) == b""  #639 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_can_be_killed)  #633 (line in Coconut source)
