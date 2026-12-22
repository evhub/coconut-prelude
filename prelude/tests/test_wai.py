#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x6ff7c21d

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
import json  #4 (line in Coconut source)
import shutil  #5 (line in Coconut source)
import socket  #6 (line in Coconut source)
import ssl  #7 (line in Coconut source)
import subprocess  #8 (line in Coconut source)
import threading  #9 (line in Coconut source)
import time  #10 (line in Coconut source)
if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #11 (line in Coconut source)

import pytest  #13 (line in Coconut source)

from prelude import fmap  #15 (line in Coconut source)
from prelude import Just  #15 (line in Coconut source)
from prelude import Left  #15 (line in Coconut source)
from prelude import Right  #15 (line in Coconut source)
from prelude import IO  #15 (line in Coconut source)
from prelude import Unit  #15 (line in Coconut source)
from prelude import bind  #15 (line in Coconut source)
from prelude import mapM_  #15 (line in Coconut source)
from prelude import nothing  #15 (line in Coconut source)
from prelude import show  #15 (line in Coconut source)
from prelude import unIO  #15 (line in Coconut source)
from prelude.Control.Concurrent import forkIO  #16 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #16 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #16 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #17 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #17 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #18 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import withInternalState  #18 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #19 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #20 (line in Coconut source)
import prelude.Data.Vault.Strict as Vault  #21 (line in Coconut source)
from prelude.Data.Vault.Strict import newKey  #22 (line in Coconut source)
from prelude.Network.HTTP import Client  #23 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import mkManagerSettings  #24 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import newTlsManager  #24 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #25 (line in Coconut source)
from prelude.Network.HTTP.Types import status201  #25 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #25 (line in Coconut source)
from prelude.Network.Wai import ChunkedBody  #26 (line in Coconut source)
from prelude.Network.Wai import FilePart  #26 (line in Coconut source)
from prelude.Network.Wai import Request  #26 (line in Coconut source)
from prelude.Network.Wai import Response  #26 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #26 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #26 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #26 (line in Coconut source)
from prelude.Network.Wai import getRequestBodyChunk  #26 (line in Coconut source)
from prelude.Network.Wai import ifRequest  #26 (line in Coconut source)
from prelude.Network.Wai import mapResponseHeaders  #26 (line in Coconut source)
from prelude.Network.Wai import mapResponseStatus  #26 (line in Coconut source)
from prelude.Network.Wai import modifyRequest  #26 (line in Coconut source)
from prelude.Network.Wai import modifyResponse  #26 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #26 (line in Coconut source)
from prelude.Network.Wai import responseFile  #26 (line in Coconut source)
from prelude.Network.Wai import responseHeaders  #26 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #26 (line in Coconut source)
from prelude.Network.Wai import responseRaw  #26 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #26 (line in Coconut source)
from prelude.Network.Wai import responseStream  #26 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #26 (line in Coconut source)
from prelude.Network.Wai.EventSource import CloseEvent  #49 (line in Coconut source)
from prelude.Network.Wai.EventSource import CommentEvent  #49 (line in Coconut source)
from prelude.Network.Wai.EventSource import RetryEvent  #49 (line in Coconut source)
from prelude.Network.Wai.EventSource import ServerEvent_  #49 (line in Coconut source)
from prelude.Network.Wai.EventSource import eventSourceAppChan  #49 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettingsSocket  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setBeforeMainLoop  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setInstallShutdownHandler  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setLogger  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setOnException  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setOnExceptionResponse  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setServerName  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setTimeout  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplication  #50 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplicationSettings  #50 (line in Coconut source)
from prelude.Network.Wai.Handler import Warp  #64 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import runTLSSocket  #65 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import tlsSettings  #65 (line in Coconut source)
from prelude.Network.Wai.Header import contentLength  #66 (line in Coconut source)
from prelude.Network.Wai.Header import parseQValueList  #66 (line in Coconut source)
from prelude.Network.Wai.Header import replaceHeader  #66 (line in Coconut source)
from prelude.Network.Wai.Middleware.AcceptOverride import acceptOverride  #67 (line in Coconut source)
from prelude.Network.Wai.Middleware.AddHeaders import addHeaders  #68 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import ApprootMiddlewareNotSetup  #69 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import envFallbackNamed  #69 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import fromRequest  #69 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import getApproot  #69 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import hardcoded  #69 (line in Coconut source)
from prelude.Network.Wai.Middleware.Autohead import autohead  #72 (line in Coconut source)
from prelude.Network.Wai.Middleware.CleanPath import cleanPath  #73 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import combineHeaders  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import defaultCombineSettings  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import regular  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import removeHeader  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setHeader  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setRequestHeaders  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setResponseHeaders  #74 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import cors  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import simpleCors  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import simpleCorsResourcePolicy  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.ForceSSL import forceSSL  #78 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCacheFolder  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCompress  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipIgnore  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipPreCompressed  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipSettings  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import defaultGzipSettings  #79 (line in Coconut source)
from prelude.Network.Wai.Middleware import Gzip  #87 (line in Coconut source)
from prelude.Network.Wai.Middleware.HealthCheckEndpoint import healthCheck  #88 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import basicAuth  #89 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBasicAuth  #89 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBearerAuth  #89 (line in Coconut source)
from prelude.Network.Wai.Middleware.Jsonp import jsonp  #90 (line in Coconut source)
from prelude.Network.Wai.Middleware import Local  #91 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverride import methodOverride  #92 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverridePost import methodOverridePost  #93 (line in Coconut source)
from prelude.Network.Wai.Middleware.RealIp import realIp  #94 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Apache  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Callback_  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormat  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormatWithDetails  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormatWithDetailsAndHeaders  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import DetailedSettings  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import DetailedWithSettings  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import FromHeader  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import RequestLoggerSettings  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import mkRequestLogger  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger.JSON import formatAsJSON  #107 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger.JSON import formatAsJSONWithHeaders  #107 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import defaultRequestSizeLimitSettings  #108 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import requestSizeLimitMiddleware  #108 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import setMaxLengthForRequest  #108 (line in Coconut source)
from prelude.Network.Wai.Middleware.Rewrite import rewritePureWithQueries  #113 (line in Coconut source)
from prelude.Network.Wai.Middleware.Rewrite import rewriteRoot  #113 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddleware  #114 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddlewareOn  #114 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddlewareOnRawPathInfo  #114 (line in Coconut source)
from prelude.Network.Wai.Middleware import Static  #115 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import addBase  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import hasSuffix  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import noDots  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import only  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import staticPolicy  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import _coconut_op_U3e_U2d_U3e  #117 (line in Coconut source)
from prelude.Network.Wai.Middleware.StreamFile import streamFile  #118 (line in Coconut source)
from prelude.Network.Wai.Middleware.StripHeaders import stripHeader  #119 (line in Coconut source)
from prelude.Network.Wai.Middleware import Timeout  #120 (line in Coconut source)
from prelude.Network.Wai.Middleware.ValidateHeaders import defaultValidateHeadersSettings  #121 (line in Coconut source)
from prelude.Network.Wai.Middleware.ValidateHeaders import validateHeadersMiddleware  #121 (line in Coconut source)
from prelude.Network.Wai.Middleware.Vhost import redirectWWW  #122 (line in Coconut source)
from prelude.Network.Wai.Middleware.Vhost import vhost  #122 (line in Coconut source)
from prelude.Network.Wai.Parse import FileInfo  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileNumberExceeded  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileSizeExceeded  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxParamSizeExceeded  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import ParamNameTooLong  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import parseContentType  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import parseHttpAccept  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBody  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBodyEx  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestFileSize  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestNumFiles  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestParmsSize  #123 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEnd  #123 (line in Coconut source)
from prelude.Network.Wai.Test import SRequest  #140 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #140 (line in Coconut source)
from prelude.Network.Wai.Test import Session  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertBody  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertBodyContains  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertClientCookieExists  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertClientCookieValue  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertContentType  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertHeader  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertNoHeader  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertStatus  #140 (line in Coconut source)
from prelude.Network.Wai.Test import deleteClientCookie  #140 (line in Coconut source)
from prelude.Network.Wai.Test import assertNoClientCookieExists  #140 (line in Coconut source)
from prelude.Network.Wai.Test import request  #140 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #140 (line in Coconut source)
from prelude.Network.Wai.Test import setPath  #140 (line in Coconut source)
from prelude.Network.Wai.Test import srequest  #140 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mapUrls  #159 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mount  #159 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mountRoot  #159 (line in Coconut source)
from prelude.base.do_notation import do  #160 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #161 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #161 (line in Coconut source)
from prelude.tests.helpers import raised  #162 (line in Coconut source)


if TYPE_CHECKING:  #165 (line in Coconut source)
    _Respond: _coconut.typing.TypeAlias = '_coconut.typing.Callable[[Response], IO[ResponseReceived]]'  #165 (line in Coconut source)
else:  #165 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #165 (line in Coconut source)



@_coconut_tco  #168 (line in Coconut source)
def app(req: Request, respond: _Respond) -> IO[ResponseReceived]:  #168 (line in Coconut source)
    _coconut_case_match_to_0 = req.pathInfo  #169 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #170 (line in Coconut source)
    if TYPE_CHECKING:  #170 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #170 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #170 (line in Coconut source)
        _coconut_case_match_check_0 = True  #170 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #170 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = respond(responseLBS(status200, [("Content-Type", "text/plain")], b"Hello!"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #170 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #170 (line in Coconut source)
        return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", "text/plain"),], b"Hello!"))  #170 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #171 (line in Coconut source)
        if not TYPE_CHECKING:  #171 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #171 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #171 (line in Coconut source)
            if TYPE_CHECKING:  #171 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #171 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #171 (line in Coconut source)
                _coconut_case_match_check_0 = True  #171 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #171 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"] = consumeRequestBodyStrict(req) `bind` (body => respond(responseLBS(status200, [], body)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #171 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #171 (line in Coconut source)
            return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: respond(responseLBS(status200, [], body))))  #171 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #172 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #172 (line in Coconut source)
            if TYPE_CHECKING:  #172 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #172 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "show"):  #172 (line in Coconut source)
                _coconut_case_match_check_0 = True  #172 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #172 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["show"] = respond(responseLBS(status200, [], b" ".join([\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #172 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #172 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b" ".join([  #172 (line in Coconut source)
                req.requestMethod, req.rawPathInfo, req.rawQueryString, *(b"%b=%b" % (k.original, v) for k, v in req.requestHeaders)])))  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #175 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #175 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "long"):  #175 (line in Coconut source)
                _coconut_case_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #175 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["long"] = respond(responseLBS(status200, [("Content-Type", "text/html")], b"long " * 1000))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", "text/html"),], b"long " * 1000))  #175 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #176 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #176 (line in Coconut source)
            if TYPE_CHECKING:  #176 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #176 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #176 (line in Coconut source)
                _coconut_case_match_check_0 = True  #176 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #176 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"] = respond(responseStream(status200, [("Content-Type", "text/plain")], (write, flush) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #176 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #176 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseStream(status200, [("Content-Type", "text/plain"),], lambda write, flush: (  #176 (line in Coconut source)
                mapM_(lambda n: (bind)(write(b"%d," % n), (lambda _: flush)), range(5)))))  #177 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #179 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "cookie"):  #179 (line in Coconut source)
                _coconut_case_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #179 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["cookie"] = respond(responseLBS(status200, [("Set-Cookie", "a=1; Path=/")], b""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #179 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Set-Cookie", "a=1; Path=/"),], b""))  #179 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #180 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #180 (line in Coconut source)
            if TYPE_CHECKING:  #180 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #180 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "ignore"):  #180 (line in Coconut source)
                _coconut_case_match_check_0 = True  #180 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #180 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["ignore"] = respond(responseLBS(status200, [], b"ignored"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #180 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #180 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"ignored"))  #180 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #181 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #181 (line in Coconut source)
            if TYPE_CHECKING:  #181 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #181 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "twice"):  #181 (line in Coconut source)
                _coconut_case_match_check_0 = True  #181 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #181 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["twice"] = respond(responseLBS(status200, [], b"1")) `bind` ((_) => respond(responseLBS(status200, [], b"2")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #181 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #181 (line in Coconut source)
            return _coconut_tail_call_of((bind))(respond(responseLBS(status200, [], b"1")), (lambda _: respond(responseLBS(status200, [], b"2"))))  #181 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #182 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "raw"):  #182 (line in Coconut source)
                _coconut_case_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #182 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["raw"] = respond(responseRaw((receive, send) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #182 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseRaw(lambda receive, send:  #182 (line in Coconut source)
                ((bind)(receive, (lambda data: send(b"got " + data))))  #183 (line in Coconut source)
                , responseLBS(status404, [], b"")))  #184 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  # type: ignore  #185 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  # type: ignore  #185 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #185 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  # type: ignore  #185 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "boom"):  # type: ignore  #185 (line in Coconut source)
                _coconut_case_match_check_0 = True  # type: ignore  #185 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  # type: ignore  #185 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["boom"] = IO(() => 1 / 0)  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #185 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  # type: ignore  #185 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: 1 / 0)  # type: ignore  #185 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"What?"))  #186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #168 (line in Coconut source)


@_coconut_tco  #189 (line in Coconut source)
def ask(tried: T.Any, path: str, method: str="GET", headers: T.Any=(), body: bytes=b"") -> SResponse:  #189 (line in Coconut source)
    _coconut_where_bare_0 = defaultRequest._replace(requestMethod=method.encode(), requestHeaders=[  #191 (line in Coconut source)
        (_CI(name), value.encode()) for name, value in headers])  #192 (line in Coconut source)
    _coconut_where_sent_0 = SRequest(setPath(_coconut_where_bare_0, path), body)  #194 (line in Coconut source)


    return _coconut_tail_call_of((unIO))((runSession)((srequest)(_coconut_where_sent_0), tried))  #190 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #189 (line in Coconut source)


@_coconut_tco  #197 (line in Coconut source)
def _CI(name: str) -> T.Any:  #197 (line in Coconut source)
    return _coconut_tail_call_of(mk)(name.encode())  #197 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_CI)  #197 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def header(name: str, res: SResponse) -> _coconut.typing.Optional[bytes]:  #200 (line in Coconut source)
    return _coconut_tail_call_of(dict(res.simpleHeaders).get)(_CI(name))  #200 (line in Coconut source)


# Wai itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #200 (line in Coconut source)


def test_responses() -> None:  #206 (line in Coconut source)
    res = responseLBS(status200, [("X-A", "b"),], b"body")  #207 (line in Coconut source)
    assert responseStatus(res) == status200  #208 (line in Coconut source)
    assert responseHeaders(mapResponseHeaders(lambda hs: [*hs, (_CI("X-C"), b"d")], res)) == [  #209 (line in Coconut source)
        (_CI("X-A"), b"b"), (_CI("X-C"), b"d")]  #210 (line in Coconut source)
    assert (  #212 (line in Coconut source)
        responseStatus(mapResponseStatus(const(status404), responseRaw(lambda _, _send: IO.__pure__(()), res)))  #213 (line in Coconut source)
        == status404)  #214 (line in Coconut source)
    assert (  #216 (line in Coconut source)
        ask(  #217 (line in Coconut source)
            lambda _req, respond: respond(responseBuilder(status201, [], (_coconut_op_U3c_U3e)(byteString(b"a"), byteString(b"b")))), "/"  #218 (line in Coconut source)
        ).simpleBody  #219 (line in Coconut source)
        == b"ab")  #220 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses)  #206 (line in Coconut source)


def test_show_request() -> None:  #224 (line in Coconut source)
    shown = show(setPath(defaultRequest, "/a%20b/c?d=e&f"))  #225 (line in Coconut source)
    assert 'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"' in shown, _coconut_assert_msg('\'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"\' in shown', 'shown', shown)  #226 (line in Coconut source)
    assert 'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]' in shown, _coconut_assert_msg('\'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]\' in shown', 'shown', shown)  #227 (line in Coconut source)
    assert "requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown, _coconut_assert_msg('"requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown', 'shown', shown)  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_request)  #224 (line in Coconut source)


def test_basic_middleware() -> None:  #231 (line in Coconut source)
    shout = modifyResponse(_coconut_partial(mapResponseStatus, const(status201)))  #232 (line in Coconut source)
    assert ask(shout(app), "/").simpleStatus == status201  #233 (line in Coconut source)
    assert ask(ifRequest(lambda req: req.pathInfo == ["x",], shout)(app), "/").simpleStatus == status200  #234 (line in Coconut source)
    assert ask(modifyRequest(_coconut_complex_partial(setPath, {1: "/echo"}, 2, ()))(app), "/", body=b"abc").simpleBody == b"abc"  #235 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_middleware)  #231 (line in Coconut source)


@do  #238 (line in Coconut source)
async def _session() -> Session[Unit]:  #239 (line in Coconut source)
    res = await request(setPath(defaultRequest, "/"))  #240 (line in Coconut source)
    await assertStatus(200, res)  #241 (line in Coconut source)
    await assertContentType("text/plain", res)  #242 (line in Coconut source)
    await assertBody(b"Hello!", res)  #243 (line in Coconut source)
    await assertBodyContains(b"ell", res)  #244 (line in Coconut source)
    await assertNoHeader("X-A", res)  #245 (line in Coconut source)
    await assertNoClientCookieExists("no cookie", b"a")  #246 (line in Coconut source)
    cookie = await request(setPath(defaultRequest, "/cookie"))  #247 (line in Coconut source)
    await assertHeader("Set-Cookie", b"a=1; Path=/", cookie)  #248 (line in Coconut source)
    await assertClientCookieExists("cookie", b"a")  #249 (line in Coconut source)
    await assertClientCookieValue("value", b"a", b"1")  #250 (line in Coconut source)
    shown = await request(setPath(defaultRequest, "/show"))  #251 (line in Coconut source)
    await assertBody(b"GET /show  Cookie=a=1", shown)  #252 (line in Coconut source)
    await deleteClientCookie(b"a")  #253 (line in Coconut source)
    again = await request(setPath(defaultRequest, "/show"))  #254 (line in Coconut source)
    return assertBody(b"GET /show ", again)  #255 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_session)  #238 (line in Coconut source)


def test_session() -> None:  #258 (line in Coconut source)
    assert unIO(runSession(_session(), app)) == ()  #259 (line in Coconut source)
    failing = (bind)(request(setPath(defaultRequest, "/")), _coconut_partial(assertStatus, 404))  #260 (line in Coconut source)
    failure = raised(lambda: unIO(runSession(failing, app)))  #261 (line in Coconut source)
    assert "Expected status code 404, but received 200" in str(failure)  #262 (line in Coconut source)


# Headers and forms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_session)  #258 (line in Coconut source)


def test_header() -> None:  #268 (line in Coconut source)
    assert contentLength([(_CI("content-length"), b"12"),]) == Just(12)  #269 (line in Coconut source)
    assert contentLength([(_CI("Content-Length"), b"-1"),]) == nothing  #270 (line in Coconut source)
    assert replaceHeader("A", b"2", [(_CI("a"), b"1"), (_CI("b"), b"1")]) == [(_CI("A"), b"2"), (_CI("b"), b"1")]  #271 (line in Coconut source)
    assert parseQValueList(b"gzip, br;q=0.5, x;q=0, y;q=1.000, z;q=2") == [  #272 (line in Coconut source)
        (b"gzip", Just(1000)), (b"br", Just(500)), (b"x", Just(0)), (b"y", Just(1000)), (b"z", nothing)]  #273 (line in Coconut source)
    assert parseContentType(b'text/html; charset="utf-8"; x=y') == (  #275 (line in Coconut source)
        b"text/html", [(b"charset", b"utf-8"), (b"x", b"y")])  #276 (line in Coconut source)
    assert parseHttpAccept(b"text/*;q=0.5, */*;q=0.5, text/html, text/plain;q=0.5") == [  #278 (line in Coconut source)
        b"text/html", b"text/plain", b"text/*", b"*/*"]  #279 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header)  #268 (line in Coconut source)


_FORM = b"\r\n".join([  #283 (line in Coconut source)
    b"ignored", b"--XX", b'Content-Disposition: form-data; name="a"', b"", b"1\r\n2--X", b"--XX",  #284 (line in Coconut source)
    b'Content-Disposition: form-data; name="f"; filename="f.txt"',  #285 (line in Coconut source)
    b"Content-Type: text/plain",  #286 (line in Coconut source)
    b"",  #287 (line in Coconut source)
    b"contents\r\n",  #288 (line in Coconut source)
    b"--XX",  #289 (line in Coconut source)
    b'content-disposition: form-data; name="g"; filename=""', b"", b"", b"--XX--", b"ignored"])  #290 (line in Coconut source)


@_coconut_tco  #294 (line in Coconut source)
def _form_request(body: bytes, size: int, content_type: str="multipart/form-data; boundary=XX") -> Request:  #294 (line in Coconut source)
    _coconut_where_pieces_0 = iter([body[i:i + size] for i in range(0, len(body), size)])  #298 (line in Coconut source)


    return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(_coconut_where_pieces_0, b"")), defaultRequest._replace(  #295 (line in Coconut source)
        requestMethod=b"POST", requestHeaders=[(_CI("Content-Type"), content_type.encode()),], requestBodyLength=ChunkedBody()))  #296 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_request)  #294 (line in Coconut source)


@pytest.mark.parametrize("size", [1, 2, 3, 7, 50, 1000])  #301 (line in Coconut source)
def test_multipart(size: int) -> None:  #302 (line in Coconut source)
    fields, files = unIO(parseRequestBody(lbsBackEnd, _form_request(_FORM, size)))  #303 (line in Coconut source)
    assert fields == [(b"a", b"1\r\n2--X"),]  #304 (line in Coconut source)
    assert files == [  #305 (line in Coconut source)
        (b"f", FileInfo(b"f.txt", b"text/plain", b"contents\r\n")),  #306 (line in Coconut source)
        (b"g", FileInfo(b"", b"application/octet-stream", b""))]  #307 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multipart)  #301 (line in Coconut source)


def test_form_limits() -> None:  #311 (line in Coconut source)
    parse = lambda options, body=_FORM: raised(  #312 (line in Coconut source)
        lambda: unIO(parseRequestBodyEx(options, lbsBackEnd, _form_request(body, 10))))  #313 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestParmsSize(3, defaultParseRequestBodyOptions)), MaxParamSizeExceeded)  #315 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestNumFiles(1, defaultParseRequestBodyOptions)), MaxFileNumberExceeded)  #316 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestFileSize(5, defaultParseRequestBodyOptions)), MaxFileSizeExceeded)  #317 (line in Coconut source)
    long_name = _FORM.replace(b'name="a"', b'name="' + b"a" * 33 + b'"')  #318 (line in Coconut source)
    assert (isinstance)(parse(defaultParseRequestBodyOptions, long_name), ParamNameTooLong)  #319 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_form_limits)  #311 (line in Coconut source)


def test_urlencoded_and_others() -> None:  #322 (line in Coconut source)
    form = _form_request(b"a=1&b=x+y%26", 4, "application/x-www-form-urlencoded; charset=utf-8")  #323 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, form)) == ([(b"a", b"1"), (b"b", b"x y&")], [])  #324 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, _form_request(b"{}", 4, "application/json"))) == ([], [])  #325 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urlencoded_and_others)  #322 (line in Coconut source)


def test_temp_files() -> None:  #328 (line in Coconut source)
    @_coconut_tco  #329 (line in Coconut source)
    def use(state: T.Any) -> IO[(_coconut.typing.Tuple[str, bytes])]:  #329 (line in Coconut source)
        parsed = parseRequestBody(_coconut_partial(tempFileBackEnd, state), _form_request(_FORM, 10))  #330 (line in Coconut source)
        @_coconut_tco  #331 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #331 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #331 (line in Coconut source)
            _coconut_match_check_0 = False  #331 (line in Coconut source)
            if TYPE_CHECKING:  #331 (line in Coconut source)
                _coconut_match_set_name_files = _coconut_sentinel  #331 (line in Coconut source)
                files = _coconut_sentinel  #331 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #331 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #331 (line in Coconut source)
            if _coconut_match_args_len == 1:  #331 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #331 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #331 (line in Coconut source)
                    _coconut_match_set_name_files = _coconut_match_temp_0[1]  #331 (line in Coconut source)
                    if not _coconut_match_kwargs:  #331 (line in Coconut source)
                        _coconut_match_check_0 = True  #331 (line in Coconut source)
            if _coconut_match_check_0:  #331 (line in Coconut source)
                files = _coconut_match_set_name_files  #331 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #331 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return parsed `bind` (def ((_, files)) => IO(() => (files[0][1].fileContent, _read(files[0][1].fileContent))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #331 (line in Coconut source)
            if _coconut_match_check_0 is False:  #331 (line in Coconut source)
                raise _coconut_FunctionMatchError('return parsed `bind` (def ((_, files)) => IO(() => (files[0][1].fileContent, _read(files[0][1].fileContent))))', _coconut_match_args)  #331 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: (files[0][1].fileContent, _read(files[0][1].fileContent)))  #331 (line in Coconut source)

        return _coconut_tail_call_of((bind))(parsed, (_coconut_lambda_0))  #331 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, {"T": lambda: T, "IO": lambda: IO, "_coconut": lambda: _coconut, "str": lambda: str, "bytes": lambda: bytes})  #329 (line in Coconut source)


    path, contents = unIO(runResourceT(withInternalState(use)))  #333 (line in Coconut source)
    assert contents == b"contents\r\n", _coconut_assert_msg('contents == b"contents\\r\\n"', 'contents', contents)  #334 (line in Coconut source)
    assert (isinstance)(raised(lambda: _read(path)), FileNotFoundError)  #335 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temp_files)  #328 (line in Coconut source)


def _read(path: str) -> bytes:  #338 (line in Coconut source)
    with open(path, "rb") as f:  #339 (line in Coconut source)
        return f.read()  #340 (line in Coconut source)


# Middleware:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #338 (line in Coconut source)


def test_headers_middleware() -> None:  #346 (line in Coconut source)
    added = addHeaders([("X-Frame-Options", "DENY"),])(app)  #347 (line in Coconut source)
    assert header("x-frame-options", ask(added, "/")) == b"DENY"  #348 (line in Coconut source)
    assert header("x-frame-options", ask(modifyResponse(stripHeader("X-Frame-Options"))(added), "/")) is None  #349 (line in Coconut source)
    head = ask(autohead(app), "/", "HEAD")  #350 (line in Coconut source)
    assert (head.simpleBody, header("Content-Type", head)) == (b"", b"text/plain")  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_headers_middleware)  #346 (line in Coconut source)


def test_overrides() -> None:  #354 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "POST").simpleBody.startswith(b"PUT /show")  #355 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "GET").simpleBody.startswith(b"GET /show")  #356 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #357 (line in Coconut source)
    assert ask(methodOverridePost(app), "/show", "POST", form, b"_method=DELETE&a=b").simpleBody.startswith(b"DELETE")  #358 (line in Coconut source)
    assert (  #359 (line in Coconut source)
        ask(methodOverridePost(app), "/echo", "POST", form, b"_method=DELETE&a=b").simpleBody == b"_method=DELETE&a=b")  #360 (line in Coconut source)
    assert b"Accept=text/x" in ask(acceptOverride(app), "/show?_accept=text/x", headers=[("Accept", "a/b"),]).simpleBody  #362 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overrides)  #354 (line in Coconut source)


def test_redirects() -> None:  #365 (line in Coconut source)
    res = ask(forceSSL(app), "/a?b=c", headers=[("Host", "example.com"),])  #366 (line in Coconut source)
    assert (res.simpleStatus.statusCode, header("Location", res)) == (301, b"https://example.com/a?b=c")  #367 (line in Coconut source)
    assert (  #368 (line in Coconut source)
        ask(forceSSL(app), "/", headers=[("Host", "example.com"), ("X-Forwarded-Proto", "https")]).simpleBody  #369 (line in Coconut source)
        == b"Hello!")  #370 (line in Coconut source)
    www = redirectWWW("https://example.com/", app)  #372 (line in Coconut source)
    assert header("Location", ask(www, "/", headers=[("Host", "www.example.com"),])) == b"https://example.com/"  #373 (line in Coconut source)
    assert ask(www, "/", headers=[("Host", "example.com"),]).simpleBody == b"Hello!"  #374 (line in Coconut source)
    clean = cleanPath(lambda path: Left(b"/clean") if path == ["dirty",] else Right(path), b"http://a", const(app))  #375 (line in Coconut source)
    assert header("Location", ask(clean, "/dirty?x=y")) == b"http://a/clean?x=y"  #376 (line in Coconut source)
    assert ask(clean, "/").simpleBody == b"Hello!"  #377 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #365 (line in Coconut source)


def test_routing_middleware() -> None:  #380 (line in Coconut source)
    assert ask(healthCheck(app), "/_healthz").simpleBody == b"-"  #381 (line in Coconut source)
    urls = mapUrls((_coconut_op_U3c_U7c_U3e)(mount("api", app), mount("a", mountRoot(app))))  #382 (line in Coconut source)
    assert ask(urls, "/api/show").simpleBody == b"GET /show "  #383 (line in Coconut source)
    assert [ask(urls, path).simpleStatus.statusCode for path in ["/a", "/api/", "/nope", "/"]] == [200, 404, 404, 404]  #384 (line in Coconut source)
    hosts = vhost(  #385 (line in Coconut source)
        [(lambda req: req.requestHeaderHost == Just(b"a.com"), app),],  #386 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [], b"other")))  #387 (line in Coconut source)
    assert [ask(hosts, "/", headers=[("Host", host),]).simpleBody for host in ["a.com", "b.com"]] == [  #389 (line in Coconut source)
        b"Hello!", b"other"]  #390 (line in Coconut source)
    rewritten = rewritePureWithQueries(lambda paths, _headers: (["show", *paths[0][1:]][:1], paths[1]))(app)  #392 (line in Coconut source)
    assert ask(rewritten, "/old?a=b").simpleBody == b"GET /show ?a=b"  #393 (line in Coconut source)
    assert ask(rewriteRoot("show")(app), "/").simpleBody == b"GET /show "  #394 (line in Coconut source)
    selection = (_coconut_op_U3c_U3e)(selectMiddlewareOnRawPathInfo(b"/", addHeaders([("X", "1"),])), selectMiddlewareOn(  #395 (line in Coconut source)
        const(True), addHeaders([("X", "2"),])))  #396 (line in Coconut source)
    assert [header("X", ask(selectMiddleware(selection)(app), path)) for path in ["/", "/show"]] == [b"1", b"2"]  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routing_middleware)  #380 (line in Coconut source)


def test_real_ip() -> None:  #401 (line in Coconut source)
    remote = lambda req, respond: respond(responseLBS(status200, [], req.remoteHost.host.encode()))  #402 (line in Coconut source)
    from_proxy = modifyRequest(lambda req: req._replace(remoteHost=req.remoteHost._replace(host="127.0.0.1")))  #403 (line in Coconut source)
    forwarded = [("X-Forwarded-For", "6.6.6.6, 1.2.3.4, 10.0.0.1"),]  #404 (line in Coconut source)
    assert ask(from_proxy(realIp(remote)), "/", headers=forwarded).simpleBody == b"1.2.3.4"  #405 (line in Coconut source)
    from_elsewhere = modifyRequest(lambda req: req._replace(remoteHost=req.remoteHost._replace(host="9.9.9.9")))  #406 (line in Coconut source)
    assert ask(from_elsewhere(realIp(remote)), "/", headers=forwarded).simpleBody == b"9.9.9.9"  #407 (line in Coconut source)
    local = Local.local(responseLBS(status404, [], b""))  #408 (line in Coconut source)
    assert ask(from_proxy(local(app)), "/").simpleBody == b"Hello!"  #409 (line in Coconut source)
    assert ask(from_elsewhere(local(app)), "/").simpleStatus == status404  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_real_ip)  #401 (line in Coconut source)


def test_basic_auth() -> None:  #413 (line in Coconut source)
    protected = basicAuth(lambda user, password: IO.__pure__((user, password) == (b"ann", b"s:cret")), "Realm")(app)  #414 (line in Coconut source)
    refused = ask(protected, "/")  #415 (line in Coconut source)
    assert (refused.simpleStatus.statusCode, header("WWW-Authenticate", refused)) == (401, b'Basic realm="Realm"')  #416 (line in Coconut source)
    assert ask(protected, "/", headers=[("Authorization", "Basic YW5uOnM6Y3JldA=="),]).simpleBody == b"Hello!"  #417 (line in Coconut source)
    assert ask(protected, "/", headers=[("Authorization", "Basic YW5uOng="),]).simpleStatus.statusCode == 401  #418 (line in Coconut source)
    assert extractBasicAuth(b"basic YW5uOnM6Y3JldA==") == Just((b"ann", b"s:cret"))  #419 (line in Coconut source)
    assert extractBasicAuth(b"Bearer abc") == nothing  #420 (line in Coconut source)
    assert extractBearerAuth(b"Bearer abc") == Just(b"abc")  #421 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_auth)  #413 (line in Coconut source)


def test_gzip(tmp_path: T.Any) -> None:  #424 (line in Coconut source)
    accepts = [("Accept-Encoding", "deflate, gzip"),]  #425 (line in Coconut source)
    zipped = Gzip.gzip(defaultGzipSettings)(app)  #426 (line in Coconut source)
    res = ask(zipped, "/long", headers=accepts)  #427 (line in Coconut source)
    assert (header("Content-Encoding", res), header("Vary", res)) == (b"gzip", b"Accept-Encoding")  #428 (line in Coconut source)
    assert gzip.decompress(res.simpleBody) == b"long " * 1000  #429 (line in Coconut source)
    assert gzip.decompress(ask(zipped, "/stream", headers=accepts).simpleBody) == b"0,1,2,3,4,"  #430 (line in Coconut source)
    untouched = [  #431 (line in Coconut source)
        ask(zipped, "/long"),  #432 (line in Coconut source)
        ask(zipped, "/", headers=accepts),  #433 (line in Coconut source)
        ask(zipped, "/long", headers=[("Accept-Encoding", "gzip;q=0"),])]  #434 (line in Coconut source)
    assert [header("Content-Encoding", res) for res in untouched] == [None,] * 3  #436 (line in Coconut source)
    assert header("Vary", untouched[0]) == b"Accept-Encoding"  #437 (line in Coconut source)
    page = tmp_path / "page.html"  #438 (line in Coconut source)
    page.write_bytes(b"page " * 1000)  #439 (line in Coconut source)
    files = lambda _req, respond: respond(responseFile(status200, [("Content-Type", "text/html"),], str(page)))  #440 (line in Coconut source)
    serve = lambda how: ask(Gzip.gzip(GzipSettings(gzipFiles=how))(files), "/", headers=accepts)  #441 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipIgnore())) is None  #442 (line in Coconut source)
    cache = tmp_path / "cache"  #443 (line in Coconut source)
    results = [serve(GzipCompress()), serve(GzipCacheFolder(str(cache))), serve(GzipCacheFolder(str(cache)))]  #444 (line in Coconut source)
    assert [gzip.decompress(res.simpleBody) for res in results] == [b"page " * 1000,] * 3  #445 (line in Coconut source)
    assert len(list(cache.iterdir())) == 1  #446 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipPreCompressed(GzipIgnore()))) is None  #447 (line in Coconut source)
    (tmp_path / "page.html.gz").write_bytes(gzip.compress(b"made before"))  #448 (line in Coconut source)
    assert gzip.decompress(serve(GzipPreCompressed(GzipIgnore())).simpleBody) == b"made before"  #449 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gzip)  #424 (line in Coconut source)


def test_static(tmp_path: T.Any) -> None:  #452 (line in Coconut source)
    root = tmp_path / "root"  #453 (line in Coconut source)
    root.mkdir()  #454 (line in Coconut source)
    (root / "a.css").write_text("css")  #455 (line in Coconut source)
    (root / "b.exe").write_text("exe")  #456 (line in Coconut source)
    (root / "index.html").write_text("index")  #457 (line in Coconut source)
    (tmp_path / "secret.css").write_text("secret")  #458 (line in Coconut source)
    served = staticPolicy((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(noDots(), ((_coconut_op_U3c_U7c_U3e)(hasSuffix(".css"), only([("", "index.html"),])))), addBase(str(root))))(app)  #459 (line in Coconut source)
    css = ask(served, "/a.css")  #460 (line in Coconut source)
    assert (css.simpleBody, header("Content-Type", css)) == (b"css", b"text/css; charset=utf-8")  #461 (line in Coconut source)
    assert ask(served, "/").simpleBody == b"index"  #462 (line in Coconut source)
    missing = [  #463 (line in Coconut source)
        "/b.exe",  #464 (line in Coconut source)
        "/../secret.css",  #465 (line in Coconut source)
        "/%2e%2e/secret.css",  #466 (line in Coconut source)
        "/..%2fsecret.css",  #467 (line in Coconut source)
        "//etc/a.css",  #468 (line in Coconut source)
        "/a.css%00.css",  #469 (line in Coconut source)
        "/nope.css"]  #470 (line in Coconut source)
    assert [ask(served, path).simpleBody for path in missing] == [b"What?",] * len(missing)  #472 (line in Coconut source)
    assert ask(served, "/a.css", "POST").simpleBody == b"What?"  #473 (line in Coconut source)
    streamed = ask(streamFile(served), "/a.css")  #474 (line in Coconut source)
    assert (streamed.simpleBody, header("Content-Length", streamed)) == (b"css", b"3")  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #452 (line in Coconut source)


def test_cors() -> None:  #478 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/", headers=[("Origin", "http://a"),])) == b"*"  #479 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/")) is None  #480 (line in Coconut source)
    chosen = cors(const(Just(simpleCorsResourcePolicy._replace(  #481 (line in Coconut source)
        corsOrigins=Just(([b"http://a",], True)),  #482 (line in Coconut source)
        corsMethods=[b"PUT",],  #483 (line in Coconut source)
        corsRequestHeaders=["X-Token",],  #484 (line in Coconut source)
        corsExposedHeaders=Just(["X-Total",]),  #485 (line in Coconut source)
        corsMaxAge=Just(60),  #486 (line in Coconut source)
        corsVaryOrigin=True  #487 (line in Coconut source)
        ))))(app)  #488 (line in Coconut source)
    res = ask(chosen, "/", headers=[("Origin", "http://a"),])  #489 (line in Coconut source)
    assert [header(name, res) for name in [  #490 (line in Coconut source)
        "Access-Control-Allow-Origin", "Access-Control-Allow-Credentials", "Vary", "Access-Control-Expose-Headers"  #491 (line in Coconut source)
        ]] == [b"http://a", b"true", b"Origin", b"X-Total"]  #492 (line in Coconut source)
    assert ask(chosen, "/", headers=[("Origin", "http://b"),]).simpleBody == b"Unsupported origin: http://b"  #493 (line in Coconut source)
    preflight = lambda method, asked: ask(chosen, "/", "OPTIONS", [  #494 (line in Coconut source)
        ("Origin", "http://a"), ("Access-Control-Request-Method", method), ("Access-Control-Request-Headers", asked)])  #495 (line in Coconut source)
    ok = preflight("PUT", "x-token, accept")  #497 (line in Coconut source)
    assert (ok.simpleStatus, header("Access-Control-Allow-Methods", ok), header("Access-Control-Max-Age", ok)) == (  #498 (line in Coconut source)
        status200, b"PUT, GET, HEAD, POST", b"60")  #499 (line in Coconut source)
    assert [preflight(*args).simpleStatus.statusCode for args in [("DELETE", "accept"), ("PUT", "x-other")]] == [  #501 (line in Coconut source)
        400, 400]  #502 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cors)  #478 (line in Coconut source)


def test_size_limit() -> None:  #506 (line in Coconut source)
    limited = requestSizeLimitMiddleware(  #507 (line in Coconut source)
        setMaxLengthForRequest(const(IO.__pure__(Just(10))), defaultRequestSizeLimitSettings)  #508 (line in Coconut source)
        )(app)  #509 (line in Coconut source)
    assert ask(limited, "/echo", body=b"a" * 10).simpleBody == b"a" * 10  #510 (line in Coconut source)
    over = ask(limited, "/echo", body=b"a" * 11)  #511 (line in Coconut source)
    assert (over.simpleStatus.statusCode, over.simpleBody[:15]) == (413, b"Request body to")  #512 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_size_limit)  #506 (line in Coconut source)


def test_timeout() -> None:  #515 (line in Coconut source)
    slow = lambda _req, respond: (bind)(threadDelay(5 * 10**6), (lambda _: respond(responseLBS(status200, [], b""))))  #516 (line in Coconut source)
    assert ask(Timeout.timeoutAs(responseLBS(status404, [], b"late"), 0)(slow), "/").simpleBody == b"late"  #517 (line in Coconut source)
    assert ask(Timeout.timeout(5)(app), "/").simpleBody == b"Hello!"  #518 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #515 (line in Coconut source)


def _logged(output_format: T.Any, path: str, **kwargs: T.Any) -> str:  #521 (line in Coconut source)
    lines: T.List[str] = []  #522 (line in Coconut source)
    settings = RequestLoggerSettings(  #523 (line in Coconut source)
        output_format, destination=Callback_(lambda line: IO(lambda: ident((), side_effect=lambda _: lines.append(line)))))  #524 (line in Coconut source)
    ask(unIO(mkRequestLogger(settings))(app), path, **kwargs)  #526 (line in Coconut source)
    return "".join(lines)  #527 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #521 (line in Coconut source)


def test_request_logger() -> None:  #530 (line in Coconut source)
    apache = _logged(  #531 (line in Coconut source)
        Apache(FromHeader()), "/?a=b", headers=[("X-Real-IP", "1.2.3.4"), ("Referer", "r"), ("User-Agent", "u")])  #532 (line in Coconut source)
    assert apache.startswith("1.2.3.4 - - [")  #534 (line in Coconut source)
    assert apache.endswith('] "GET / HTTP/1.0" 200 - "r" "u"\n')  #535 (line in Coconut source)
    custom = CustomOutputFormat(  #536 (line in Coconut source)
        lambda _date, req, status, size: "{_coconut_format_0} {_coconut_format_1} {_coconut_format_2}".format(_coconut_format_0=(req.rawPathInfo.decode()), _coconut_format_1=(status.statusCode), _coconut_format_2=(show(size))))  #537 (line in Coconut source)
    assert _logged(custom, "/nope") == "/nope 404 Nothing"  #539 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #540 (line in Coconut source)
    hiding = DetailedSettings(  #541 (line in Coconut source)
        useColors=False, mModifyParams=Just(lambda param: nothing if param[0] == b"password" else Just(param)))  #542 (line in Coconut source)
    detailed = _logged(  #544 (line in Coconut source)
        DetailedWithSettings(hiding), "/echo", method="POST", headers=form, body=b"a=1&password=hunter2")  #545 (line in Coconut source)
    assert detailed.startswith('POST /echo\n  Params: [("a","1")]\n  Accept: \n  Status: 200 OK 0.')  #547 (line in Coconut source)
    assert "hunter2" not in detailed, _coconut_assert_msg('"hunter2" not in detailed', 'detailed', detailed)  #548 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_request_logger)  #530 (line in Coconut source)


def test_static_caching(tmp_path: T.Any) -> None:  #551 (line in Coconut source)
    path = tmp_path / "a.css"  #552 (line in Coconut source)
    path.write_text("css")  #553 (line in Coconut source)
    caching = Static.Options(unIO(Static.initCaching(Static.PublicStaticCaching())))  #554 (line in Coconut source)
    served = Static.staticPolicyWithOptions(caching, addBase(str(tmp_path)))(app)  #555 (line in Coconut source)
    first = ask(served, "/a.css")  #556 (line in Coconut source)
    tag, modified = [((b"" if (__coconut_none_coalesce_0__ := header(name, first)) is None else __coconut_none_coalesce_0__)).decode() for name in ["ETag", "Last-Modified"]]  #557 (line in Coconut source)
    assert (first.simpleBody, header("Cache-Control", first)) == (  #558 (line in Coconut source)
        b"css", b"no-transform,public,max-age=300,s-maxage=900")  #559 (line in Coconut source)
    codes = (lambda: [ask(served, "/a.css", headers=[given,]).simpleStatus.statusCode for given in [  #561 (line in Coconut source)
        ("If-None-Match", tag),  #562 (line in Coconut source)
        ("If-None-Match", '"other", W/{_coconut_format_0}'.format(_coconut_format_0=(tag))),  #563 (line in Coconut source)
        ("If-None-Match", '"other"'),  #564 (line in Coconut source)
        ("If-Modified-Since", modified)]])  #565 (line in Coconut source)
    assert codes() == [304, 304, 200, 304]  #567 (line in Coconut source)
    path.write_text("changed")  #568 (line in Coconut source)
    assert codes()[:3] == [200, 200, 200]  #569 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static_caching)  #551 (line in Coconut source)


def test_approot() -> None:  #572 (line in Coconut source)
    show_root = lambda req, respond: respond(responseLBS(status200, [], getApproot(req)))  #573 (line in Coconut source)
    host = [("Host", "example.com"),]  #574 (line in Coconut source)
    assert ask(hardcoded(b"https://a")(show_root), "/", headers=host).simpleBody == b"https://a"  #575 (line in Coconut source)
    assert ask(fromRequest(show_root), "/", headers=host).simpleBody == b"http://example.com"  #576 (line in Coconut source)
    assert (  #577 (line in Coconut source)
        ask(unIO(envFallbackNamed("NOT_SET_APPROOT"))(show_root), "/", headers=host).simpleBody  #578 (line in Coconut source)
        == b"http://example.com")  #579 (line in Coconut source)
    assert (isinstance)(raised(lambda: ask(show_root, "/")), ApprootMiddlewareNotSetup)  #581 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_approot)  #572 (line in Coconut source)


def test_combine_headers() -> None:  #584 (line in Coconut source)
    several = [("Accept", "a/b, "), ("X-A", "1"), ("Vary", "Origin"), ("Accept", "c/d"), ("X-A", "2"), ("Vary", "*")]  #585 (line in Coconut source)
    combined = ask(combineHeaders(defaultCombineSettings)(app), "/show", headers=several)  #586 (line in Coconut source)
    assert combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2", _coconut_assert_msg('combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2"', 'combined.simpleBody', combined.simpleBody)  #587 (line in Coconut source)
    settings = (  #588 (line in Coconut source)
        (_coconut_partial(setResponseHeaders, True)))(  #589 (line in Coconut source)
        (setRequestHeaders)(False, (setHeader)("X-A", regular, (removeHeader)("Vary", defaultCombineSettings))))  #588 (line in Coconut source)
    answer = lambda _req, respond: respond(responseLBS(status200, several, b""))  #591 (line in Coconut source)
    assert ask(combineHeaders(settings)(answer), "/").simpleHeaders == [  #592 (line in Coconut source)
        (_CI("Accept"), b"a/b, c/d"), (_CI("Vary"), b"Origin"), (_CI("Vary"), b"*"), (_CI("X-A"), b"1, 2")]  #593 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combine_headers)  #584 (line in Coconut source)


def test_jsonp() -> None:  #597 (line in Coconut source)
    answer = lambda _req, respond: respond(  #598 (line in Coconut source)
        responseLBS(status200, [("Content-Type", "application/json"), ("Content-Length", "2")], b"{}"))  #599 (line in Coconut source)
    accepts = [("Accept", "text/javascript"),]  #601 (line in Coconut source)
    called = ask(jsonp(answer), "/?callback=a.f", headers=accepts)  #602 (line in Coconut source)
    assert (called.simpleBody, called.simpleHeaders) == (b"a.f({})", [(_CI("Content-Type"), b"text/javascript"),])  #603 (line in Coconut source)
    unchanged = [ask(jsonp(answer), "/?callback=f"), ask(jsonp(answer), "/?callback=alert(1)//", headers=accepts)]  #604 (line in Coconut source)
    assert [res.simpleBody for res in unchanged] == [b"{}",] * 2  #605 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jsonp)  #597 (line in Coconut source)


def test_validate_headers() -> None:  #608 (line in Coconut source)
    check = lambda name, value: ask(validateHeadersMiddleware(defaultValidateHeadersSettings)(  #609 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [(name, value),], b"fine")))  #610 (line in Coconut source)
        , "/").simpleBody  #611 (line in Coconut source)
    assert check("X-A", "a\tb \xe9") == b"fine"  #612 (line in Coconut source)
    reasons = [  #613 (line in Coconut source)
        check(*header).split(b"\n")[1] for header in [("X A", "b"), ("X-A", "b\n"), ("X-A", "b "), ("X(A", "b")]]  #614 (line in Coconut source)
    assert reasons == [  #616 (line in Coconut source)
        b"In header 'X A' with value 'b': Name contains invalid octet 0x20",  #617 (line in Coconut source)
        b"In header 'X-A' with value 'b",  #618 (line in Coconut source)
        b"In header 'X-A' with value 'b ': Value contains trailing whitespace.",  #619 (line in Coconut source)
        b"In header 'X(A' with value 'b': Name contains invalid octet '(' (0x28)"]  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validate_headers)  #608 (line in Coconut source)


def test_json_logger() -> None:  #624 (line in Coconut source)
    line = _logged(  #625 (line in Coconut source)
        CustomOutputFormatWithDetailsAndHeaders(formatAsJSONWithHeaders), "/nope?a=b&c", headers=[("Cookie", "secret"),])  #626 (line in Coconut source)
    logged = json.loads(line)  #628 (line in Coconut source)
    assert logged["response"] == {"status": 404, "size": None, "body": "What?", "headers": []}  #629 (line in Coconut source)
    sent = logged["request"]  #630 (line in Coconut source)
    assert [sent[key] for key in ["method", "path", "queryString", "size", "httpVersion", "headers"]] == [  #631 (line in Coconut source)
        "GET", "/nope", [["a", "b"], ["c", None]], 0, "1.0", [["Cookie", "-RDCT-"],]]  #632 (line in Coconut source)
    assert json.loads(_logged(CustomOutputFormatWithDetails(formatAsJSON), "/long"))["response"]["body"] is None  #634 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_logger)  #624 (line in Coconut source)


def test_vault() -> None:  #637 (line in Coconut source)
    key, other = unIO(newKey()), unIO(newKey())  #638 (line in Coconut source)
    vault = Vault.insert(key, 1, Vault.empty)  #639 (line in Coconut source)
    assert [Vault.lookup(k, vault) for k in [key, other]] == [Just(1), nothing]  #640 (line in Coconut source)
    assert Vault.lookup(key, Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, vault)) == Just(2)  #641 (line in Coconut source)
    assert Vault.delete(key, vault) == Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, Vault.empty) == Vault.empty  #642 (line in Coconut source)
    assert Vault.lookup(key, Vault.union_(vault, Vault.insert(key, 3, Vault.empty))) == Just(1)  #643 (line in Coconut source)
    locker = Vault.lock(key, "x")  #644 (line in Coconut source)
    assert (Vault.unlock(key, locker), Vault.unlock(other, locker)) == (Just("x"), nothing)  #645 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vault)  #637 (line in Coconut source)


def test_event_source() -> None:  #651 (line in Coconut source)
    chan = unIO(newChan)  #652 (line in Coconut source)
    events = [  #653 (line in Coconut source)
        ServerEvent_(Just(b"tick"), Just(b"1"), [b"one\ntwo",]), CommentEvent(b"hi"), RetryEvent(500), CloseEvent()]  #654 (line in Coconut source)
# (it gets what's written once it's started)
    unIO(forkIO((bind)(threadDelay(50000), (lambda _: mapM_(_coconut_partial(writeChan, chan), events)))))  #657 (line in Coconut source)
    res = ask(eventSourceAppChan(chan), "/")  #658 (line in Coconut source)
    assert res.simpleBody == b"event:tick\nid:1\ndata:one\ndata:two\n\n:hi\n\nretry:500\n\n", _coconut_assert_msg('res.simpleBody == b"event:tick\\nid:1\\ndata:one\\ndata:two\\n\\n:hi\\n\\nretry:500\\n\\n"', 'res.simpleBody', res.simpleBody)  #659 (line in Coconut source)
    assert header("Content-Type", res) == b"text/event-stream"  #660 (line in Coconut source)


# Warp:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_event_source)  #651 (line in Coconut source)


def _talk(port: int, *sent: bytes) -> bytes:  #666 (line in Coconut source)
    """Everything that the server says until it closes the connection."""  #667 (line in Coconut source)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #668 (line in Coconut source)
        (  #669 (line in Coconut source)
            (consume)(  #672 (line in Coconut source)
            (map)(sock.sendall, sent)))  #671 (line in Coconut source)
        return b"".join(iter(lambda: sock.recv(65536), b""))  #674 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_talk)  #666 (line in Coconut source)


@_coconut_tco  #677 (line in Coconut source)
def _to_warp(*sent: bytes, settings: T.Any=defaultSettings, served: T.Any=app) -> bytes:  #677 (line in Coconut source)
    return _coconut_tail_call_of((unIO))(withApplicationSettings(settings, IO.__pure__(served), lambda port: IO(lambda: _talk(port, *sent))))  #678 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_warp)  #677 (line in Coconut source)


_quiet = setOnException(lambda _req, _exc: IO.__pure__(()), defaultSettings)  #681 (line in Coconut source)


def test_warp_keep_alive() -> None:  #684 (line in Coconut source)
    answers = _to_warp(  #685 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n",  #686 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nContent-Length: 3\r\n\r\nabc",  #687 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nTransfer-Encoding: chunked\r\n\r\n3;x=y\r\ndef\r\n1\r\ng\r\n0\r\nTrailer: 1\r\n\r\n",  #688 (line in Coconut source)
        b"POST /ignore HTTP/1.1\r\nHost: a\r\nContent-Length: 5\r\n\r\nabcde",  #690 (line in Coconut source)
        b"HEAD /long HTTP/1.1\r\nHost: a\r\n\r\n",  #691 (line in Coconut source)
        b"GET /stream HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n",  #692 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n")  #693 (line in Coconut source)
    heads = [piece.split(b"\r\n\r\n")[:2] for piece in answers.split(b"HTTP/1.1 ")[1:]]  #695 (line in Coconut source)
    assert [head.split(b"\r\n")[0] for head, _body in heads] == [b"200 OK",] * 6  #696 (line in Coconut source)
    assert [body for _head, body in heads] == [  #697 (line in Coconut source)
        b"Hello!", b"abc", b"defg", b"ignored", b"", b"2\r\n0,\r\n2\r\n1,\r\n2\r\n2,\r\n2\r\n3,\r\n2\r\n4,\r\n0"]  #698 (line in Coconut source)
    assert b"Content-Length: 5000" in heads[4][0], _coconut_assert_msg('b"Content-Length: 5000" in heads[4][0]', 'heads[4][0]', heads[4][0])  #700 (line in Coconut source)
    assert b"Server: Warp/" in heads[0][0] and b"Date: " in heads[0][0]  #701 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_keep_alive)  #684 (line in Coconut source)


def test_warp_http10() -> None:  #704 (line in Coconut source)
    old = _to_warp(b"GET /stream HTTP/1.0\r\n\r\n")  #705 (line in Coconut source)
    assert old.startswith(b"HTTP/1.0 200 OK\r\n") and old.endswith(b"\r\n\r\n0,1,2,3,4,")  #706 (line in Coconut source)
    kept = _to_warp(b"GET / HTTP/1.0\r\nConnection: keep-alive\r\n\r\n", b"GET / HTTP/1.0\r\n\r\n")  #707 (line in Coconut source)
    assert kept.count(b"Hello!") == 2 and b"Connection: keep-alive" in kept  #708 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_http10)  #704 (line in Coconut source)


@pytest.mark.parametrize("sent, code", [  #711 (line in Coconut source)
    (b"nonsense\r\n\r\n", 400),  #712 (line in Coconut source)
    (b"GET / HTTP/2.0\r\n\r\n", 400),  #713 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nbad header\r\n\r\n", 400),  #714 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nHost : a\r\n\r\n", 400),  #715 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n", 400),  #716 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nContent-Length: 4\r\n\r\nabcd", 400),  #717 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: +3\r\n\r\nabc", 400),  #718 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nA: " + b"a" * 100000 + b"\r\n\r\n", 431)])  #719 (line in Coconut source)
def test_warp_bad_requests(sent: bytes, code: int) -> None:  #721 (line in Coconut source)
    answer = _to_warp(sent, b"GET / HTTP/1.1\r\n\r\n", settings=_quiet)  #722 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 %d " % code)  #723 (line in Coconut source)
    assert answer.count(b"HTTP/1.1 ") == 1  #724 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_bad_requests)  #711 (line in Coconut source)


def test_warp_exceptions() -> None:  #727 (line in Coconut source)
    answer = _to_warp(b"GET /boom HTTP/1.1\r\n\r\n", b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n", settings=_quiet)  #728 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 500 ") and b"Something went wrong" in answer and answer.endswith(b"Hello!")  #729 (line in Coconut source)
    seen: T.List[T.Any] = []  #730 (line in Coconut source)
    settings = (setServerName)(b"",  #731 (line in Coconut source)
        ((_coconut_lambda_partial(setOnExceptionResponse, lambda exc: responseLBS(status404, [], type(exc).__name__.encode()))))(  #732 (line in Coconut source)
        (setOnException)(lambda req, exc: IO(lambda: ident((), side_effect=lambda _: seen.append((req, type(exc))))), defaultSettings)))  #731 (line in Coconut source)
    custom = _to_warp(b"GET /boom HTTP/1.1\r\nConnection: close\r\n\r\n", settings=settings)  #734 (line in Coconut source)
    assert custom.endswith(b"ZeroDivisionError") and b"Server:" not in custom  #735 (line in Coconut source)
    assert [(fmap(((lambda _coconut_obj: _coconut_obj.pathInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("pathInfo")), req), exc) for req, exc in seen] == [(Just(["boom",]), ZeroDivisionError),]  #736 (line in Coconut source)
# (a second response can't be sent)
    assert _to_warp(b"GET /twice HTTP/1.1\r\n\r\n", settings=_quiet).endswith(b"\r\n\r\n1")  #738 (line in Coconut source)
# testWithApplication throws them here
    assert (isinstance)(raised(lambda: unIO(Warp.testWithApplication(  #740 (line in Coconut source)
        IO.__pure__(app),  #741 (line in Coconut source)
        lambda port: (bind)(IO(lambda: _talk(port, b"GET /boom HTTP/1.1\r\n\r\n")), (lambda _: threadDelay(10**6)))))),  #742 (line in Coconut source)
        ZeroDivisionError)  #743 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_exceptions)  #727 (line in Coconut source)


def test_warp_files(tmp_path: T.Any) -> None:  #746 (line in Coconut source)
    path = tmp_path / "file.txt"  #747 (line in Coconut source)
    path.write_bytes(b"0123456789")  #748 (line in Coconut source)
    files = lambda req, respond: respond(  #749 (line in Coconut source)
        responseFile(  #750 (line in Coconut source)
            status200, [],  #751 (line in Coconut source)
            str(path) if req.pathInfo != ["nope",] else "/nope",  #753 (line in Coconut source)
            nothing if req.pathInfo != ["part",] else Just(FilePart(2, 3, 10))))  #754 (line in Coconut source)
    get = lambda extra=b"", target=b"/", method=b"GET": _to_warp(  #757 (line in Coconut source)
        method + b" " + target + b" HTTP/1.1\r\n" + extra + b"Connection: close\r\n\r\n", served=files  #758 (line in Coconut source)
        ).split(b"\r\n\r\n", 1)  #759 (line in Coconut source)
    head, body = get()  #760 (line in Coconut source)
    modified = next((line for line in head.split(b"\r\n") if line.startswith(b"Last-Modified: "))).split(b": ")[1]  #761 (line in Coconut source)
    assert body == b"0123456789" and b"Content-Length: 10" in head and b"Accept-Ranges: bytes" in head  #762 (line in Coconut source)

    def answer(extra: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #764 (line in Coconut source)
        found, contents = get(extra)  #765 (line in Coconut source)
        return (found[9:12], contents)  #766 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None, {"bytes": lambda: bytes, "_coconut": lambda: _coconut})  #764 (line in Coconut source)


    assert [answer(extra) for extra in [  #768 (line in Coconut source)
        b"Range: bytes=2-4\r\n",  #769 (line in Coconut source)
        b"Range: bytes=7-\r\n",  #770 (line in Coconut source)
        b"Range: bytes=-2\r\n",  #771 (line in Coconut source)
        b"Range: bytes=20-\r\n",  #772 (line in Coconut source)
        b"If-Modified-Since: " + modified + b"\r\n",  #773 (line in Coconut source)
        b"If-Unmodified-Since: Sat, 01 Jan 2000 00:00:00 GMT\r\n",  #774 (line in Coconut source)
        b"If-Range: Sat, 01 Jan 2000 00:00:00 GMT\r\nRange: bytes=2-4\r\n",  #775 (line in Coconut source)
        b"If-Range: " + modified + b"\r\nRange: bytes=2-4\r\n"  #776 (line in Coconut source)
        ]] == [  #777 (line in Coconut source)
        (b"206", b"234"),  #778 (line in Coconut source)
        (b"206", b"789"),  #779 (line in Coconut source)
        (b"206", b"89"),  #780 (line in Coconut source)
        (b"416", b""),  #781 (line in Coconut source)
        (b"304", b""),  #782 (line in Coconut source)
        (b"412", b""),  #783 (line in Coconut source)
        (b"200", b"0123456789"),  #784 (line in Coconut source)
        (b"206", b"234")]  #785 (line in Coconut source)
    assert b"Content-Range: bytes 2-4/10" in get(b"Range: bytes=2-4\r\n")[0]  #787 (line in Coconut source)
    part_head, part = get(target=b"/part")  #788 (line in Coconut source)
    assert part == b"234" and b"Content-Range: bytes 2-4/10" in part_head  #789 (line in Coconut source)
    assert get(target=b"/nope")[0].startswith(b"HTTP/1.1 404 ")  #790 (line in Coconut source)
    assert get(method=b"HEAD")[1] == b""  #791 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_files)  #746 (line in Coconut source)


def test_warp_expect_continue() -> None:  #794 (line in Coconut source)
    def talk(port: int) -> T.List[bytes]:  #795 (line in Coconut source)
        with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #796 (line in Coconut source)
            sock.sendall(  #797 (line in Coconut source)
                b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nExpect: 100-continue\r\nConnection: close\r\n\r\n")  #798 (line in Coconut source)
            first = sock.recv(100)  #800 (line in Coconut source)
            sock.sendall(b"abc")  #801 (line in Coconut source)
            return [first, b"".join(iter(lambda: sock.recv(65536), b""))]  #802 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #795 (line in Coconut source)


    first, rest = unIO(withApplication(IO.__pure__(app), lambda port: IO(lambda: talk(port))))  #804 (line in Coconut source)
    assert first == b"HTTP/1.1 100 Continue\r\n\r\n", _coconut_assert_msg('first == b"HTTP/1.1 100 Continue\\r\\n\\r\\n"', 'first', first)  #805 (line in Coconut source)
    assert rest.startswith(b"HTTP/1.1 200 OK") and rest.endswith(b"abc")  #806 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_expect_continue)  #794 (line in Coconut source)


def test_warp_raw_and_timeout() -> None:  #809 (line in Coconut source)
    assert _to_warp(b"GET /raw HTTP/1.1\r\n\r\nhello") == b"got hello"  #810 (line in Coconut source)
# (someone who doesn't finish a request is hung up on)
    started = time.monotonic()  #812 (line in Coconut source)
    assert _to_warp(b"GET / HTTP/1.1\r\n", settings=setTimeout(1, _quiet)) == b""  #813 (line in Coconut source)
    assert 0.5 < time.monotonic() - started < 4  #814 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_raw_and_timeout)  #809 (line in Coconut source)


def test_warp_logger_and_shutdown() -> None:  #817 (line in Coconut source)
    seen: T.List[T.Any] = []  #818 (line in Coconut source)
    stop: T.List[T.Any] = []  #819 (line in Coconut source)
    note = lambda xs, x: IO(lambda: ident((), side_effect=lambda _: xs.append(x)))  #820 (line in Coconut source)
    port, sock = unIO(openFreePort())  #821 (line in Coconut source)
    settings = (setInstallShutdownHandler)(_coconut_partial(note, stop), (setBeforeMainLoop)(note(seen, "ready"), (setLogger)(  #822 (line in Coconut source)
        lambda req, status, size: note(seen, (req.rawPathInfo, status.statusCode, size)), defaultSettings)))  #823 (line in Coconut source)
    server = threading.Thread(target=lambda: unIO(runSettingsSocket(settings, sock, app)))  #825 (line in Coconut source)
    server.start()  #826 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n").endswith(b"Hello!")  #827 (line in Coconut source)
    unIO(stop[0])  #828 (line in Coconut source)
    server.join(5)  #829 (line in Coconut source)
    assert not server.is_alive()  #830 (line in Coconut source)
    assert seen == ["ready", (b"/", 200, nothing)]  #831 (line in Coconut source)
    assert (isinstance)(raised(lambda: _talk(port, b"")), OSError)  #832 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_logger_and_shutdown)  #817 (line in Coconut source)


def test_warp_tls(tmp_path: T.Any) -> None:  #835 (line in Coconut source)
    cert, key = str(tmp_path / "cert.pem"), str(tmp_path / "key.pem")  #836 (line in Coconut source)
    made = subprocess.run([  #837 (line in Coconut source)
        "openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", key, "-out", cert, "-days", "2",  #838 (line in Coconut source)
        "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost"],  #839 (line in Coconut source)
        capture_output=True) if shutil.which("openssl") else None  #840 (line in Coconut source)
    if made is None or made.returncode != 0:  #841 (line in Coconut source)
        pytest.skip("there's no openssl to make a certificate with")  #842 (line in Coconut source)
    port, sock = unIO(openFreePort())  #843 (line in Coconut source)
    server = unIO(forkIO(runTLSSocket(tlsSettings(cert, key), _quiet, sock, lambda req, respond: (  #844 (line in Coconut source)
        respond(responseLBS(status200, [], show(req.isSecure).encode()))))))  #845 (line in Coconut source)
    url = Client.parseRequest_("https://localhost:{_coconut_format_0}/".format(_coconut_format_0=(port)))  #847 (line in Coconut source)
    trusting = unIO(Client.newManager(mkManagerSettings(lambda: ssl.create_default_context(cafile=cert))))  #848 (line in Coconut source)
    assert [unIO(Client.httpLbs(url, trusting)).responseBody for _ in range(3)] == [b"True",] * 3  #849 (line in Coconut source)
# (a certificate that isn't trusted is refused, and so is one for another host)
    unverified: T.Any = raised(lambda: unIO(Client.httpLbs(url, unIO(newTlsManager))))  #851 (line in Coconut source)
    assert (isinstance)(unverified.content, Client.InternalException)  #852 (line in Coconut source)
    elsewhere: T.Any = raised(lambda: unIO(Client.httpLbs(url._replace(host=b"127.0.0.1"), trusting)))  #853 (line in Coconut source)
    assert (isinstance)(elsewhere.content, Client.InternalException)  #854 (line in Coconut source)
# and what isn't TLS doesn't stop the server
    assert b"HTTP" not in _talk(port, b"GET / HTTP/1.0\r\n\r\n")  #856 (line in Coconut source)
    assert unIO(Client.httpLbs(url, trusting)).responseBody == b"True"  #857 (line in Coconut source)
    unIO(killThread(server))  #858 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_tls)  #835 (line in Coconut source)


def test_warp_can_be_killed() -> None:  #861 (line in Coconut source)
    port, sock = unIO(openFreePort())  #862 (line in Coconut source)
    thread = unIO(forkIO(runSettingsSocket(defaultSettings, sock, app)))  #863 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.0\r\n\r\n").endswith(b"Hello!")  #864 (line in Coconut source)
    unIO(killThread(thread))  #865 (line in Coconut source)
    unIO(threadDelay(200000))  #866 (line in Coconut source)
    assert (unIO)(getRequestBodyChunk(defaultRequest)) == b""  #867 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_can_be_killed)  #861 (line in Coconut source)
