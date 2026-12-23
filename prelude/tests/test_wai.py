#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb4c7b9c9

# Compiled with Coconut version 3.4.0-post_dev36
# This file was compiled from ../../prelude-source/tests/test_wai.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for wai, wai-extra, warp, and the middleware."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev36', '39', True)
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
from prelude import seqM  #15 (line in Coconut source)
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
from prelude.Network.Wai.Handler.WebSockets import websocketsOr  #65 (line in Coconut source)
from prelude.Network.WebSockets import acceptRequest  #66 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #66 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #66 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #66 (line in Coconut source)
from prelude import Wuss  #67 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import runTLSSocket  #68 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import tlsSettings  #68 (line in Coconut source)
from prelude.Network.Wai.Header import contentLength  #69 (line in Coconut source)
from prelude.Network.Wai.Header import parseQValueList  #69 (line in Coconut source)
from prelude.Network.Wai.Header import replaceHeader  #69 (line in Coconut source)
from prelude.Network.Wai.Middleware.AcceptOverride import acceptOverride  #70 (line in Coconut source)
from prelude.Network.Wai.Middleware.AddHeaders import addHeaders  #71 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import ApprootMiddlewareNotSetup  #72 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import envFallbackNamed  #72 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import fromRequest  #72 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import getApproot  #72 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import hardcoded  #72 (line in Coconut source)
from prelude.Network.Wai.Middleware.Autohead import autohead  #75 (line in Coconut source)
from prelude.Network.Wai.Middleware.CleanPath import cleanPath  #76 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import combineHeaders  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import defaultCombineSettings  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import regular  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import removeHeader  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setHeader  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setRequestHeaders  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setResponseHeaders  #77 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import cors  #80 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import simpleCors  #80 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import simpleCorsResourcePolicy  #80 (line in Coconut source)
from prelude.Network.Wai.Middleware.ForceSSL import forceSSL  #81 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCacheFolder  #82 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCompress  #82 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipIgnore  #82 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipPreCompressed  #82 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipSettings  #82 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import defaultGzipSettings  #82 (line in Coconut source)
from prelude.Network.Wai.Middleware import Gzip  #90 (line in Coconut source)
from prelude.Network.Wai.Middleware.HealthCheckEndpoint import healthCheck  #91 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import basicAuth  #92 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBasicAuth  #92 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBearerAuth  #92 (line in Coconut source)
from prelude.Network.Wai.Middleware.Jsonp import jsonp  #93 (line in Coconut source)
from prelude.Network.Wai.Middleware import Local  #94 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverride import methodOverride  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverridePost import methodOverridePost  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.RealIp import realIp  #97 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Apache  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Callback_  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormat  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormatWithDetails  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormatWithDetailsAndHeaders  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import DetailedSettings  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import DetailedWithSettings  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import FromHeader  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import RequestLoggerSettings  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import mkRequestLogger  #98 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger.JSON import formatAsJSON  #110 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger.JSON import formatAsJSONWithHeaders  #110 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import defaultRequestSizeLimitSettings  #111 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import requestSizeLimitMiddleware  #111 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import setMaxLengthForRequest  #111 (line in Coconut source)
from prelude.Network.Wai.Middleware.Rewrite import rewritePureWithQueries  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Rewrite import rewriteRoot  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddleware  #117 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddlewareOn  #117 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddlewareOnRawPathInfo  #117 (line in Coconut source)
from prelude.Network.Wai.Middleware import Static  #118 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import addBase  #119 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import hasSuffix  #119 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import noDots  #119 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import only  #119 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import staticPolicy  #119 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import _coconut_op_U3e_U2d_U3e  #120 (line in Coconut source)
from prelude.Network.Wai.Middleware.StreamFile import streamFile  #121 (line in Coconut source)
from prelude.Network.Wai.Middleware.StripHeaders import stripHeader  #122 (line in Coconut source)
from prelude.Network.Wai.Middleware import Timeout  #123 (line in Coconut source)
from prelude.Network.Wai.Middleware.ValidateHeaders import defaultValidateHeadersSettings  #124 (line in Coconut source)
from prelude.Network.Wai.Middleware.ValidateHeaders import validateHeadersMiddleware  #124 (line in Coconut source)
from prelude.Network.Wai.Middleware.Vhost import redirectWWW  #125 (line in Coconut source)
from prelude.Network.Wai.Middleware.Vhost import vhost  #125 (line in Coconut source)
from prelude.Network.Wai.Parse import FileInfo  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileNumberExceeded  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileSizeExceeded  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxParamSizeExceeded  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import ParamNameTooLong  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import parseContentType  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import parseHttpAccept  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBody  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBodyEx  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestFileSize  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestNumFiles  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestParmsSize  #126 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEnd  #126 (line in Coconut source)
from prelude.Network.Wai.Test import SRequest  #143 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #143 (line in Coconut source)
from prelude.Network.Wai.Test import Session  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertBody  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertBodyContains  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertClientCookieExists  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertClientCookieValue  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertContentType  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertHeader  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertNoHeader  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertStatus  #143 (line in Coconut source)
from prelude.Network.Wai.Test import deleteClientCookie  #143 (line in Coconut source)
from prelude.Network.Wai.Test import assertNoClientCookieExists  #143 (line in Coconut source)
from prelude.Network.Wai.Test import request  #143 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #143 (line in Coconut source)
from prelude.Network.Wai.Test import setPath  #143 (line in Coconut source)
from prelude.Network.Wai.Test import srequest  #143 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mapUrls  #162 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mount  #162 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mountRoot  #162 (line in Coconut source)
from prelude.base.do_notation import do  #163 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #164 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #164 (line in Coconut source)
from prelude.tests.helpers import raised  #165 (line in Coconut source)


if TYPE_CHECKING:  #168 (line in Coconut source)
    _Respond = _coconut.TypeAliasType("_Respond", '_coconut.typing.Callable[[Response], IO[ResponseReceived]]')  # type: _coconut.typing.TypeAlias  #168 (line in Coconut source)
else:  #168 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #168 (line in Coconut source)



@_coconut_tco  #171 (line in Coconut source)
def app(req: Request, respond: _Respond) -> IO[ResponseReceived]:  #171 (line in Coconut source)
    _coconut_case_match_to_0 = req.pathInfo  #172 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #173 (line in Coconut source)
    if TYPE_CHECKING:  #173 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #173 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #173 (line in Coconut source)
        _coconut_case_match_check_0 = True  #173 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #173 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = respond(responseLBS(status200, [("Content-Type", "text/plain")], b"Hello!"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #173 (line in Coconut source)
        return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", "text/plain"),], b"Hello!"))  #173 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #174 (line in Coconut source)
        if not TYPE_CHECKING:  #174 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #174 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #174 (line in Coconut source)
            if TYPE_CHECKING:  #174 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #174 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #174 (line in Coconut source)
                _coconut_case_match_check_0 = True  #174 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #174 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"] = consumeRequestBodyStrict(req) `bind` (body => respond(responseLBS(status200, [], body)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #174 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #174 (line in Coconut source)
            return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: respond(responseLBS(status200, [], body))))  #174 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #175 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #175 (line in Coconut source)
            if TYPE_CHECKING:  #175 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #175 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "show"):  #175 (line in Coconut source)
                _coconut_case_match_check_0 = True  #175 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #175 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["show"] = respond(responseLBS(status200, [], b" ".join([\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #175 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #175 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b" ".join([  #175 (line in Coconut source)
                req.requestMethod, req.rawPathInfo, req.rawQueryString, *(b"%b=%b" % (k.original, v) for k, v in req.requestHeaders)])))  #176 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #178 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #178 (line in Coconut source)
            if TYPE_CHECKING:  #178 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #178 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "long"):  #178 (line in Coconut source)
                _coconut_case_match_check_0 = True  #178 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #178 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["long"] = respond(responseLBS(status200, [("Content-Type", "text/html")], b"long " * 1000))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #178 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #178 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", "text/html"),], b"long " * 1000))  #178 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #179 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #179 (line in Coconut source)
            if TYPE_CHECKING:  #179 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #179 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #179 (line in Coconut source)
                _coconut_case_match_check_0 = True  #179 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #179 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"] = respond(responseStream(status200, [("Content-Type", "text/plain")], (write, flush) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #179 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #179 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseStream(status200, [("Content-Type", "text/plain"),], lambda write, flush: (  #179 (line in Coconut source)
                mapM_(lambda n: (bind)(write(b"%d," % n), (lambda _: flush)), range(5)))))  #180 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #182 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #182 (line in Coconut source)
            if TYPE_CHECKING:  #182 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #182 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "cookie"):  #182 (line in Coconut source)
                _coconut_case_match_check_0 = True  #182 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #182 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["cookie"] = respond(responseLBS(status200, [("Set-Cookie", "a=1; Path=/")], b""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #182 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #182 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Set-Cookie", "a=1; Path=/"),], b""))  #182 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #183 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #183 (line in Coconut source)
            if TYPE_CHECKING:  #183 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #183 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "ignore"):  #183 (line in Coconut source)
                _coconut_case_match_check_0 = True  #183 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #183 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["ignore"] = respond(responseLBS(status200, [], b"ignored"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #183 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #183 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"ignored"))  #183 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #184 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #184 (line in Coconut source)
            if TYPE_CHECKING:  #184 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #184 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "twice"):  #184 (line in Coconut source)
                _coconut_case_match_check_0 = True  #184 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #184 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["twice"] = respond(responseLBS(status200, [], b"1")) `bind` ((_) => respond(responseLBS(status200, [], b"2")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #184 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #184 (line in Coconut source)
            return _coconut_tail_call_of((bind))(respond(responseLBS(status200, [], b"1")), (lambda _: respond(responseLBS(status200, [], b"2"))))  #184 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #185 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #185 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "raw"):  #185 (line in Coconut source)
                _coconut_case_match_check_0 = True  #185 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #185 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["raw"] = respond(responseRaw((receive, send) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #185 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseRaw(lambda receive, send:  #185 (line in Coconut source)
                ((bind)(receive, (lambda data: send(b"got " + data))))  #186 (line in Coconut source)
                , responseLBS(status404, [], b"")))  #187 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  # type: ignore  #188 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  # type: ignore  #188 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #188 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  # type: ignore  #188 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "boom"):  # type: ignore  #188 (line in Coconut source)
                _coconut_case_match_check_0 = True  # type: ignore  #188 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  # type: ignore  #188 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["boom"] = IO(() => 1 / 0)  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #188 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  # type: ignore  #188 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: 1 / 0)  # type: ignore  #188 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"What?"))  #189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #171 (line in Coconut source)


@_coconut_tco  #192 (line in Coconut source)
def ask(tried: T.Any, path: str, method: str="GET", headers: T.Any=(), body: bytes=b"") -> SResponse:  #192 (line in Coconut source)
    _coconut_where_bare_0 = defaultRequest._replace(requestMethod=method.encode(), requestHeaders=[  #194 (line in Coconut source)
        (_CI(name), value.encode()) for name, value in headers])  #195 (line in Coconut source)
    _coconut_where_sent_0 = SRequest(setPath(_coconut_where_bare_0, path), body)  #197 (line in Coconut source)


    return _coconut_tail_call_of((unIO))((runSession)((srequest)(_coconut_where_sent_0), tried))  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #192 (line in Coconut source)


@_coconut_tco  #200 (line in Coconut source)
def _CI(name: str) -> T.Any:  #200 (line in Coconut source)
    return _coconut_tail_call_of(mk)(name.encode())  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_CI)  #200 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def header(name: str, res: SResponse) -> _coconut.typing.Optional[bytes]:  #203 (line in Coconut source)
    return _coconut_tail_call_of(dict(res.simpleHeaders).get)(_CI(name))  #203 (line in Coconut source)


# Wai itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #203 (line in Coconut source)


def test_responses() -> None:  #209 (line in Coconut source)
    res = responseLBS(status200, [("X-A", "b"),], b"body")  #210 (line in Coconut source)
    assert responseStatus(res) == status200  #211 (line in Coconut source)
    assert responseHeaders(mapResponseHeaders(lambda hs: [*hs, (_CI("X-C"), b"d")], res)) == [  #212 (line in Coconut source)
        (_CI("X-A"), b"b"), (_CI("X-C"), b"d")]  #213 (line in Coconut source)
    assert (  #215 (line in Coconut source)
        responseStatus(mapResponseStatus(const(status404), responseRaw(lambda _, _send: IO.__pure__(()), res)))  #216 (line in Coconut source)
        == status404)  #217 (line in Coconut source)
    assert (  #219 (line in Coconut source)
        ask(  #220 (line in Coconut source)
            lambda _req, respond: respond(responseBuilder(status201, [], (_coconut_op_U3c_U3e)(byteString(b"a"), byteString(b"b")))), "/"  #221 (line in Coconut source)
        ).simpleBody  #222 (line in Coconut source)
        == b"ab")  #223 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses)  #209 (line in Coconut source)


def test_show_request() -> None:  #227 (line in Coconut source)
    shown = show(setPath(defaultRequest, "/a%20b/c?d=e&f"))  #228 (line in Coconut source)
    assert 'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"' in shown, _coconut_assert_msg('\'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"\' in shown', 'shown', shown)  #229 (line in Coconut source)
    assert 'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]' in shown, _coconut_assert_msg('\'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]\' in shown', 'shown', shown)  #230 (line in Coconut source)
    assert "requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown, _coconut_assert_msg('"requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown', 'shown', shown)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_request)  #227 (line in Coconut source)


def test_basic_middleware() -> None:  #234 (line in Coconut source)
    shout = modifyResponse(_coconut_partial(mapResponseStatus, const(status201)))  #235 (line in Coconut source)
    assert ask(shout(app), "/").simpleStatus == status201  #236 (line in Coconut source)
    assert ask(ifRequest(lambda req: req.pathInfo == ["x",], shout)(app), "/").simpleStatus == status200  #237 (line in Coconut source)
    assert ask(modifyRequest(_coconut_complex_partial(setPath, {1: "/echo"}, 2, ()))(app), "/", body=b"abc").simpleBody == b"abc"  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_middleware)  #234 (line in Coconut source)


@do  #241 (line in Coconut source)
async def _session() -> Session[Unit]:  #242 (line in Coconut source)
    res = await request(setPath(defaultRequest, "/"))  #243 (line in Coconut source)
    await assertStatus(200, res)  #244 (line in Coconut source)
    await assertContentType("text/plain", res)  #245 (line in Coconut source)
    await assertBody(b"Hello!", res)  #246 (line in Coconut source)
    await assertBodyContains(b"ell", res)  #247 (line in Coconut source)
    await assertNoHeader("X-A", res)  #248 (line in Coconut source)
    await assertNoClientCookieExists("no cookie", b"a")  #249 (line in Coconut source)
    cookie = await request(setPath(defaultRequest, "/cookie"))  #250 (line in Coconut source)
    await assertHeader("Set-Cookie", b"a=1; Path=/", cookie)  #251 (line in Coconut source)
    await assertClientCookieExists("cookie", b"a")  #252 (line in Coconut source)
    await assertClientCookieValue("value", b"a", b"1")  #253 (line in Coconut source)
    shown = await request(setPath(defaultRequest, "/show"))  #254 (line in Coconut source)
    await assertBody(b"GET /show  Cookie=a=1", shown)  #255 (line in Coconut source)
    await deleteClientCookie(b"a")  #256 (line in Coconut source)
    again = await request(setPath(defaultRequest, "/show"))  #257 (line in Coconut source)
    return assertBody(b"GET /show ", again)  #258 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_session)  #241 (line in Coconut source)


def test_session() -> None:  #261 (line in Coconut source)
    assert unIO(runSession(_session(), app)) == ()  #262 (line in Coconut source)
    failing = (bind)(request(setPath(defaultRequest, "/")), _coconut_partial(assertStatus, 404))  #263 (line in Coconut source)
    failure = raised(lambda: unIO(runSession(failing, app)))  #264 (line in Coconut source)
    assert "Expected status code 404, but received 200" in str(failure)  #265 (line in Coconut source)


# Headers and forms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_session)  #261 (line in Coconut source)


def test_header() -> None:  #271 (line in Coconut source)
    assert contentLength([(_CI("content-length"), b"12"),]) == Just(12)  #272 (line in Coconut source)
    assert contentLength([(_CI("Content-Length"), b"-1"),]) == nothing  #273 (line in Coconut source)
    assert replaceHeader("A", b"2", [(_CI("a"), b"1"), (_CI("b"), b"1")]) == [(_CI("A"), b"2"), (_CI("b"), b"1")]  #274 (line in Coconut source)
    assert parseQValueList(b"gzip, br;q=0.5, x;q=0, y;q=1.000, z;q=2") == [  #275 (line in Coconut source)
        (b"gzip", Just(1000)), (b"br", Just(500)), (b"x", Just(0)), (b"y", Just(1000)), (b"z", nothing)]  #276 (line in Coconut source)
    assert parseContentType(b'text/html; charset="utf-8"; x=y') == (  #278 (line in Coconut source)
        b"text/html", [(b"charset", b"utf-8"), (b"x", b"y")])  #279 (line in Coconut source)
    assert parseHttpAccept(b"text/*;q=0.5, */*;q=0.5, text/html, text/plain;q=0.5") == [  #281 (line in Coconut source)
        b"text/html", b"text/plain", b"text/*", b"*/*"]  #282 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header)  #271 (line in Coconut source)


_FORM = b"\r\n".join([  #286 (line in Coconut source)
    b"ignored", b"--XX", b'Content-Disposition: form-data; name="a"', b"", b"1\r\n2--X", b"--XX",  #287 (line in Coconut source)
    b'Content-Disposition: form-data; name="f"; filename="f.txt"',  #288 (line in Coconut source)
    b"Content-Type: text/plain",  #289 (line in Coconut source)
    b"",  #290 (line in Coconut source)
    b"contents\r\n",  #291 (line in Coconut source)
    b"--XX",  #292 (line in Coconut source)
    b'content-disposition: form-data; name="g"; filename=""', b"", b"", b"--XX--", b"ignored"])  #293 (line in Coconut source)


@_coconut_tco  #297 (line in Coconut source)
def _form_request(body: bytes, size: int, content_type: str="multipart/form-data; boundary=XX") -> Request:  #297 (line in Coconut source)
    _coconut_where_pieces_0 = iter([body[i:i + size] for i in range(0, len(body), size)])  #301 (line in Coconut source)


    return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(_coconut_where_pieces_0, b"")), defaultRequest._replace(  #298 (line in Coconut source)
        requestMethod=b"POST", requestHeaders=[(_CI("Content-Type"), content_type.encode()),], requestBodyLength=ChunkedBody()))  #299 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_request)  #297 (line in Coconut source)


@pytest.mark.parametrize("size", [1, 2, 3, 7, 50, 1000])  #304 (line in Coconut source)
def test_multipart(size: int) -> None:  #305 (line in Coconut source)
    fields, files = unIO(parseRequestBody(lbsBackEnd, _form_request(_FORM, size)))  #306 (line in Coconut source)
    assert fields == [(b"a", b"1\r\n2--X"),]  #307 (line in Coconut source)
    assert files == [  #308 (line in Coconut source)
        (b"f", FileInfo(b"f.txt", b"text/plain", b"contents\r\n")),  #309 (line in Coconut source)
        (b"g", FileInfo(b"", b"application/octet-stream", b""))]  #310 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multipart)  #304 (line in Coconut source)


def test_form_limits() -> None:  #314 (line in Coconut source)
    parse = lambda options, body=_FORM: raised(  #315 (line in Coconut source)
        lambda: unIO(parseRequestBodyEx(options, lbsBackEnd, _form_request(body, 10))))  #316 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestParmsSize(3, defaultParseRequestBodyOptions)), MaxParamSizeExceeded)  #318 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestNumFiles(1, defaultParseRequestBodyOptions)), MaxFileNumberExceeded)  #319 (line in Coconut source)
    assert (isinstance)(parse(setMaxRequestFileSize(5, defaultParseRequestBodyOptions)), MaxFileSizeExceeded)  #320 (line in Coconut source)
    long_name = _FORM.replace(b'name="a"', b'name="' + b"a" * 33 + b'"')  #321 (line in Coconut source)
    assert (isinstance)(parse(defaultParseRequestBodyOptions, long_name), ParamNameTooLong)  #322 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_form_limits)  #314 (line in Coconut source)


def test_urlencoded_and_others() -> None:  #325 (line in Coconut source)
    form = _form_request(b"a=1&b=x+y%26", 4, "application/x-www-form-urlencoded; charset=utf-8")  #326 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, form)) == ([(b"a", b"1"), (b"b", b"x y&")], [])  #327 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, _form_request(b"{}", 4, "application/json"))) == ([], [])  #328 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urlencoded_and_others)  #325 (line in Coconut source)


def test_temp_files() -> None:  #331 (line in Coconut source)
    @_coconut_tco  #332 (line in Coconut source)
    def use(state: T.Any) -> IO[(_coconut.typing.Tuple[str, bytes])]:  #332 (line in Coconut source)
        parsed = parseRequestBody(_coconut_partial(tempFileBackEnd, state), _form_request(_FORM, 10))  #333 (line in Coconut source)
        @_coconut_tco  #334 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #334 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #334 (line in Coconut source)
            _coconut_match_check_0 = False  #334 (line in Coconut source)
            if TYPE_CHECKING:  #334 (line in Coconut source)
                _coconut_match_set_name_files = _coconut_sentinel  #334 (line in Coconut source)
                files = _coconut_sentinel  #334 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #334 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #334 (line in Coconut source)
            if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #334 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #334 (line in Coconut source)
                    _coconut_match_set_name_files = _coconut_match_temp_0[1]  #334 (line in Coconut source)
                    if not _coconut_match_kwargs:  #334 (line in Coconut source)
                        _coconut_match_check_0 = True  #334 (line in Coconut source)
            if _coconut_match_check_0:  #334 (line in Coconut source)
                files = _coconut_match_set_name_files  #334 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #334 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return parsed `bind` (def ((_, files)) => IO(() => (files[0][1].fileContent, _read(files[0][1].fileContent))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #334 (line in Coconut source)
            if _coconut_match_check_0 is False:  #334 (line in Coconut source)
                raise _coconut_FunctionMatchError('return parsed `bind` (def ((_, files)) => IO(() => (files[0][1].fileContent, _read(files[0][1].fileContent))))', _coconut_match_args, _coconut_match_kwargs)  #334 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: (files[0][1].fileContent, _read(files[0][1].fileContent)))  #334 (line in Coconut source)

        return _coconut_tail_call_of((bind))(parsed, (_coconut_lambda_0))  #334 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, lambda: {"T": lambda: T, "IO": lambda: IO, "_coconut": lambda: _coconut, "str": lambda: str, "bytes": lambda: bytes})  #332 (line in Coconut source)


    path, contents = unIO(runResourceT(withInternalState(use)))  #336 (line in Coconut source)
    assert contents == b"contents\r\n", _coconut_assert_msg('contents == b"contents\\r\\n"', 'contents', contents)  #337 (line in Coconut source)
    assert (isinstance)(raised(lambda: _read(path)), FileNotFoundError)  #338 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temp_files)  #331 (line in Coconut source)


def _read(path: str) -> bytes:  #341 (line in Coconut source)
    with open(path, "rb") as f:  #342 (line in Coconut source)
        return f.read()  #343 (line in Coconut source)


# Middleware:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #341 (line in Coconut source)


def test_headers_middleware() -> None:  #349 (line in Coconut source)
    added = addHeaders([("X-Frame-Options", "DENY"),])(app)  #350 (line in Coconut source)
    assert header("x-frame-options", ask(added, "/")) == b"DENY"  #351 (line in Coconut source)
    assert header("x-frame-options", ask(modifyResponse(stripHeader("X-Frame-Options"))(added), "/")) is None  #352 (line in Coconut source)
    head = ask(autohead(app), "/", "HEAD")  #353 (line in Coconut source)
    assert (head.simpleBody, header("Content-Type", head)) == (b"", b"text/plain")  #354 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_headers_middleware)  #349 (line in Coconut source)


def test_overrides() -> None:  #357 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "POST").simpleBody.startswith(b"PUT /show")  #358 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "GET").simpleBody.startswith(b"GET /show")  #359 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #360 (line in Coconut source)
    assert ask(methodOverridePost(app), "/show", "POST", form, b"_method=DELETE&a=b").simpleBody.startswith(b"DELETE")  #361 (line in Coconut source)
    assert (  #362 (line in Coconut source)
        ask(methodOverridePost(app), "/echo", "POST", form, b"_method=DELETE&a=b").simpleBody == b"_method=DELETE&a=b")  #363 (line in Coconut source)
    assert b"Accept=text/x" in ask(acceptOverride(app), "/show?_accept=text/x", headers=[("Accept", "a/b"),]).simpleBody  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overrides)  #357 (line in Coconut source)


def test_redirects() -> None:  #368 (line in Coconut source)
    res = ask(forceSSL(app), "/a?b=c", headers=[("Host", "example.com"),])  #369 (line in Coconut source)
    assert (res.simpleStatus.statusCode, header("Location", res)) == (301, b"https://example.com/a?b=c")  #370 (line in Coconut source)
    assert (  #371 (line in Coconut source)
        ask(forceSSL(app), "/", headers=[("Host", "example.com"), ("X-Forwarded-Proto", "https")]).simpleBody  #372 (line in Coconut source)
        == b"Hello!")  #373 (line in Coconut source)
    www = redirectWWW("https://example.com/", app)  #375 (line in Coconut source)
    assert header("Location", ask(www, "/", headers=[("Host", "www.example.com"),])) == b"https://example.com/"  #376 (line in Coconut source)
    assert ask(www, "/", headers=[("Host", "example.com"),]).simpleBody == b"Hello!"  #377 (line in Coconut source)
    clean = cleanPath(lambda path: Left(b"/clean") if path == ["dirty",] else Right(path), b"http://a", const(app))  #378 (line in Coconut source)
    assert header("Location", ask(clean, "/dirty?x=y")) == b"http://a/clean?x=y"  #379 (line in Coconut source)
    assert ask(clean, "/").simpleBody == b"Hello!"  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #368 (line in Coconut source)


def test_routing_middleware() -> None:  #383 (line in Coconut source)
    assert ask(healthCheck(app), "/_healthz").simpleBody == b"-"  #384 (line in Coconut source)
    urls = mapUrls((_coconut_op_U3c_U7c_U3e)(mount("api", app), mount("a", mountRoot(app))))  #385 (line in Coconut source)
    assert ask(urls, "/api/show").simpleBody == b"GET /show "  #386 (line in Coconut source)
    assert [ask(urls, path).simpleStatus.statusCode for path in ["/a", "/api/", "/nope", "/"]] == [200, 404, 404, 404]  #387 (line in Coconut source)
    hosts = vhost(  #388 (line in Coconut source)
        [(lambda req: req.requestHeaderHost == Just(b"a.com"), app),],  #389 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [], b"other")))  #390 (line in Coconut source)
    assert [ask(hosts, "/", headers=[("Host", host),]).simpleBody for host in ["a.com", "b.com"]] == [  #392 (line in Coconut source)
        b"Hello!", b"other"]  #393 (line in Coconut source)
    rewritten = rewritePureWithQueries(lambda paths, _headers: (["show", *paths[0][1:]][:1], paths[1]))(app)  #395 (line in Coconut source)
    assert ask(rewritten, "/old?a=b").simpleBody == b"GET /show ?a=b"  #396 (line in Coconut source)
    assert ask(rewriteRoot("show")(app), "/").simpleBody == b"GET /show "  #397 (line in Coconut source)
    selection = (_coconut_op_U3c_U3e)(selectMiddlewareOnRawPathInfo(b"/", addHeaders([("X", "1"),])), selectMiddlewareOn(  #398 (line in Coconut source)
        const(True), addHeaders([("X", "2"),])))  #399 (line in Coconut source)
    assert [header("X", ask(selectMiddleware(selection)(app), path)) for path in ["/", "/show"]] == [b"1", b"2"]  #401 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routing_middleware)  #383 (line in Coconut source)


def test_real_ip() -> None:  #404 (line in Coconut source)
    remote = lambda req, respond: respond(responseLBS(status200, [], req.remoteHost.host.encode()))  #405 (line in Coconut source)
    from_proxy = modifyRequest(lambda req: req._replace(remoteHost=req.remoteHost._replace(host="127.0.0.1")))  #406 (line in Coconut source)
    forwarded = [("X-Forwarded-For", "6.6.6.6, 1.2.3.4, 10.0.0.1"),]  #407 (line in Coconut source)
    assert ask(from_proxy(realIp(remote)), "/", headers=forwarded).simpleBody == b"1.2.3.4"  #408 (line in Coconut source)
    from_elsewhere = modifyRequest(lambda req: req._replace(remoteHost=req.remoteHost._replace(host="9.9.9.9")))  #409 (line in Coconut source)
    assert ask(from_elsewhere(realIp(remote)), "/", headers=forwarded).simpleBody == b"9.9.9.9"  #410 (line in Coconut source)
    local = Local.local(responseLBS(status404, [], b""))  #411 (line in Coconut source)
    assert ask(from_proxy(local(app)), "/").simpleBody == b"Hello!"  #412 (line in Coconut source)
    assert ask(from_elsewhere(local(app)), "/").simpleStatus == status404  #413 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_real_ip)  #404 (line in Coconut source)


def test_basic_auth() -> None:  #416 (line in Coconut source)
    protected = basicAuth(lambda user, password: IO.__pure__((user, password) == (b"ann", b"s:cret")), "Realm")(app)  #417 (line in Coconut source)
    refused = ask(protected, "/")  #418 (line in Coconut source)
    assert (refused.simpleStatus.statusCode, header("WWW-Authenticate", refused)) == (401, b'Basic realm="Realm"')  #419 (line in Coconut source)
    assert ask(protected, "/", headers=[("Authorization", "Basic YW5uOnM6Y3JldA=="),]).simpleBody == b"Hello!"  #420 (line in Coconut source)
    assert ask(protected, "/", headers=[("Authorization", "Basic YW5uOng="),]).simpleStatus.statusCode == 401  #421 (line in Coconut source)
    assert extractBasicAuth(b"basic YW5uOnM6Y3JldA==") == Just((b"ann", b"s:cret"))  #422 (line in Coconut source)
    assert extractBasicAuth(b"Bearer abc") == nothing  #423 (line in Coconut source)
    assert extractBearerAuth(b"Bearer abc") == Just(b"abc")  #424 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_auth)  #416 (line in Coconut source)


def test_gzip(tmp_path: T.Any) -> None:  #427 (line in Coconut source)
    accepts = [("Accept-Encoding", "deflate, gzip"),]  #428 (line in Coconut source)
    zipped = Gzip.gzip(defaultGzipSettings)(app)  #429 (line in Coconut source)
    res = ask(zipped, "/long", headers=accepts)  #430 (line in Coconut source)
    assert (header("Content-Encoding", res), header("Vary", res)) == (b"gzip", b"Accept-Encoding")  #431 (line in Coconut source)
    assert gzip.decompress(res.simpleBody) == b"long " * 1000  #432 (line in Coconut source)
    assert gzip.decompress(ask(zipped, "/stream", headers=accepts).simpleBody) == b"0,1,2,3,4,"  #433 (line in Coconut source)
    untouched = [  #434 (line in Coconut source)
        ask(zipped, "/long"),  #435 (line in Coconut source)
        ask(zipped, "/", headers=accepts),  #436 (line in Coconut source)
        ask(zipped, "/long", headers=[("Accept-Encoding", "gzip;q=0"),])]  #437 (line in Coconut source)
    assert [header("Content-Encoding", res) for res in untouched] == [None,] * 3  #439 (line in Coconut source)
    assert header("Vary", untouched[0]) == b"Accept-Encoding"  #440 (line in Coconut source)
    page = tmp_path / "page.html"  #441 (line in Coconut source)
    page.write_bytes(b"page " * 1000)  #442 (line in Coconut source)
    files = lambda _req, respond: respond(responseFile(status200, [("Content-Type", "text/html"),], str(page)))  #443 (line in Coconut source)
    serve = lambda how: ask(Gzip.gzip(GzipSettings(gzipFiles=how))(files), "/", headers=accepts)  #444 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipIgnore())) is None  #445 (line in Coconut source)
    cache = tmp_path / "cache"  #446 (line in Coconut source)
    results = [serve(GzipCompress()), serve(GzipCacheFolder(str(cache))), serve(GzipCacheFolder(str(cache)))]  #447 (line in Coconut source)
    assert [gzip.decompress(res.simpleBody) for res in results] == [b"page " * 1000,] * 3  #448 (line in Coconut source)
    assert len(list(cache.iterdir())) == 1  #449 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipPreCompressed(GzipIgnore()))) is None  #450 (line in Coconut source)
    (tmp_path / "page.html.gz").write_bytes(gzip.compress(b"made before"))  #451 (line in Coconut source)
    assert gzip.decompress(serve(GzipPreCompressed(GzipIgnore())).simpleBody) == b"made before"  #452 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gzip)  #427 (line in Coconut source)


def test_static(tmp_path: T.Any) -> None:  #455 (line in Coconut source)
    root = tmp_path / "root"  #456 (line in Coconut source)
    root.mkdir()  #457 (line in Coconut source)
    (root / "a.css").write_text("css")  #458 (line in Coconut source)
    (root / "b.exe").write_text("exe")  #459 (line in Coconut source)
    (root / "index.html").write_text("index")  #460 (line in Coconut source)
    (tmp_path / "secret.css").write_text("secret")  #461 (line in Coconut source)
    served = staticPolicy((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(noDots(), ((_coconut_op_U3c_U7c_U3e)(hasSuffix(".css"), only([("", "index.html"),])))), addBase(str(root))))(app)  #462 (line in Coconut source)
    css = ask(served, "/a.css")  #463 (line in Coconut source)
    assert (css.simpleBody, header("Content-Type", css)) == (b"css", b"text/css; charset=utf-8")  #464 (line in Coconut source)
    assert ask(served, "/").simpleBody == b"index"  #465 (line in Coconut source)
    missing = [  #466 (line in Coconut source)
        "/b.exe",  #467 (line in Coconut source)
        "/../secret.css",  #468 (line in Coconut source)
        "/%2e%2e/secret.css",  #469 (line in Coconut source)
        "/..%2fsecret.css",  #470 (line in Coconut source)
        "//etc/a.css",  #471 (line in Coconut source)
        "/a.css%00.css",  #472 (line in Coconut source)
        "/nope.css"]  #473 (line in Coconut source)
    assert [ask(served, path).simpleBody for path in missing] == [b"What?",] * len(missing)  #475 (line in Coconut source)
    assert ask(served, "/a.css", "POST").simpleBody == b"What?"  #476 (line in Coconut source)
    streamed = ask(streamFile(served), "/a.css")  #477 (line in Coconut source)
    assert (streamed.simpleBody, header("Content-Length", streamed)) == (b"css", b"3")  #478 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #455 (line in Coconut source)


def test_cors() -> None:  #481 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/", headers=[("Origin", "http://a"),])) == b"*"  #482 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/")) is None  #483 (line in Coconut source)
    chosen = cors(const(Just(simpleCorsResourcePolicy._replace(  #484 (line in Coconut source)
        corsOrigins=Just(([b"http://a",], True)),  #485 (line in Coconut source)
        corsMethods=[b"PUT",],  #486 (line in Coconut source)
        corsRequestHeaders=["X-Token",],  #487 (line in Coconut source)
        corsExposedHeaders=Just(["X-Total",]),  #488 (line in Coconut source)
        corsMaxAge=Just(60),  #489 (line in Coconut source)
        corsVaryOrigin=True  #490 (line in Coconut source)
        ))))(app)  #491 (line in Coconut source)
    res = ask(chosen, "/", headers=[("Origin", "http://a"),])  #492 (line in Coconut source)
    assert [header(name, res) for name in [  #493 (line in Coconut source)
        "Access-Control-Allow-Origin", "Access-Control-Allow-Credentials", "Vary", "Access-Control-Expose-Headers"  #494 (line in Coconut source)
        ]] == [b"http://a", b"true", b"Origin", b"X-Total"]  #495 (line in Coconut source)
    assert ask(chosen, "/", headers=[("Origin", "http://b"),]).simpleBody == b"Unsupported origin: http://b"  #496 (line in Coconut source)
    preflight = lambda method, asked: ask(chosen, "/", "OPTIONS", [  #497 (line in Coconut source)
        ("Origin", "http://a"), ("Access-Control-Request-Method", method), ("Access-Control-Request-Headers", asked)])  #498 (line in Coconut source)
    ok = preflight("PUT", "x-token, accept")  #500 (line in Coconut source)
    assert (ok.simpleStatus, header("Access-Control-Allow-Methods", ok), header("Access-Control-Max-Age", ok)) == (  #501 (line in Coconut source)
        status200, b"PUT, GET, HEAD, POST", b"60")  #502 (line in Coconut source)
    assert [preflight(*args).simpleStatus.statusCode for args in [("DELETE", "accept"), ("PUT", "x-other")]] == [  #504 (line in Coconut source)
        400, 400]  #505 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cors)  #481 (line in Coconut source)


def test_size_limit() -> None:  #509 (line in Coconut source)
    limited = requestSizeLimitMiddleware(  #510 (line in Coconut source)
        setMaxLengthForRequest(const(IO.__pure__(Just(10))), defaultRequestSizeLimitSettings)  #511 (line in Coconut source)
        )(app)  #512 (line in Coconut source)
    assert ask(limited, "/echo", body=b"a" * 10).simpleBody == b"a" * 10  #513 (line in Coconut source)
    over = ask(limited, "/echo", body=b"a" * 11)  #514 (line in Coconut source)
    assert (over.simpleStatus.statusCode, over.simpleBody[:15]) == (413, b"Request body to")  #515 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_size_limit)  #509 (line in Coconut source)


def test_timeout() -> None:  #518 (line in Coconut source)
    slow = lambda _req, respond: (bind)(threadDelay(5 * 10**6), (lambda _: respond(responseLBS(status200, [], b""))))  #519 (line in Coconut source)
    assert ask(Timeout.timeoutAs(responseLBS(status404, [], b"late"), 0)(slow), "/").simpleBody == b"late"  #520 (line in Coconut source)
    assert ask(Timeout.timeout(5)(app), "/").simpleBody == b"Hello!"  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #518 (line in Coconut source)


def _logged(output_format: T.Any, path: str, **kwargs: T.Any) -> str:  #524 (line in Coconut source)
    lines: T.List[str] = []  #525 (line in Coconut source)
    settings = RequestLoggerSettings(  #526 (line in Coconut source)
        output_format, destination=Callback_(lambda line: IO(lambda: ident((), side_effect=lambda _: lines.append(line)))))  #527 (line in Coconut source)
    ask(unIO(mkRequestLogger(settings))(app), path, **kwargs)  #529 (line in Coconut source)
    return "".join(lines)  #530 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #524 (line in Coconut source)


def test_request_logger() -> None:  #533 (line in Coconut source)
    apache = _logged(  #534 (line in Coconut source)
        Apache(FromHeader()), "/?a=b", headers=[("X-Real-IP", "1.2.3.4"), ("Referer", "r"), ("User-Agent", "u")])  #535 (line in Coconut source)
    assert apache.startswith("1.2.3.4 - - [")  #537 (line in Coconut source)
    assert apache.endswith('] "GET / HTTP/1.0" 200 - "r" "u"\n')  #538 (line in Coconut source)
    custom = CustomOutputFormat(  #539 (line in Coconut source)
        lambda _date, req, status, size: f"{req.rawPathInfo.decode()} {status.statusCode} {show(size)}")  #540 (line in Coconut source)
    assert _logged(custom, "/nope") == "/nope 404 Nothing"  #542 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #543 (line in Coconut source)
    hiding = DetailedSettings(  #544 (line in Coconut source)
        useColors=False, mModifyParams=Just(lambda param: nothing if param[0] == b"password" else Just(param)))  #545 (line in Coconut source)
    detailed = _logged(  #547 (line in Coconut source)
        DetailedWithSettings(hiding), "/echo", method="POST", headers=form, body=b"a=1&password=hunter2")  #548 (line in Coconut source)
    assert detailed.startswith('POST /echo\n  Params: [("a","1")]\n  Accept: \n  Status: 200 OK 0.')  #550 (line in Coconut source)
    assert "hunter2" not in detailed, _coconut_assert_msg('"hunter2" not in detailed', 'detailed', detailed)  #551 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_request_logger)  #533 (line in Coconut source)


def test_static_caching(tmp_path: T.Any) -> None:  #554 (line in Coconut source)
    path = tmp_path / "a.css"  #555 (line in Coconut source)
    path.write_text("css")  #556 (line in Coconut source)
    caching = Static.Options(unIO(Static.initCaching(Static.PublicStaticCaching())))  #557 (line in Coconut source)
    served = Static.staticPolicyWithOptions(caching, addBase(str(tmp_path)))(app)  #558 (line in Coconut source)
    first = ask(served, "/a.css")  #559 (line in Coconut source)
    tag, modified = [((b"" if (__coconut_none_coalesce_0__ := header(name, first)) is None else __coconut_none_coalesce_0__)).decode() for name in ["ETag", "Last-Modified"]]  #560 (line in Coconut source)
    assert (first.simpleBody, header("Cache-Control", first)) == (  #561 (line in Coconut source)
        b"css", b"no-transform,public,max-age=300,s-maxage=900")  #562 (line in Coconut source)
    codes = (lambda: [ask(served, "/a.css", headers=[given,]).simpleStatus.statusCode for given in [  #564 (line in Coconut source)
        ("If-None-Match", tag),  #565 (line in Coconut source)
        ("If-None-Match", f'"other", W/{tag}'),  #566 (line in Coconut source)
        ("If-None-Match", '"other"'),  #567 (line in Coconut source)
        ("If-Modified-Since", modified)]])  #568 (line in Coconut source)
    assert codes() == [304, 304, 200, 304]  #570 (line in Coconut source)
    path.write_text("changed")  #571 (line in Coconut source)
    assert codes()[:3] == [200, 200, 200]  #572 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static_caching)  #554 (line in Coconut source)


def test_approot() -> None:  #575 (line in Coconut source)
    show_root = lambda req, respond: respond(responseLBS(status200, [], getApproot(req)))  #576 (line in Coconut source)
    host = [("Host", "example.com"),]  #577 (line in Coconut source)
    assert ask(hardcoded(b"https://a")(show_root), "/", headers=host).simpleBody == b"https://a"  #578 (line in Coconut source)
    assert ask(fromRequest(show_root), "/", headers=host).simpleBody == b"http://example.com"  #579 (line in Coconut source)
    assert (  #580 (line in Coconut source)
        ask(unIO(envFallbackNamed("NOT_SET_APPROOT"))(show_root), "/", headers=host).simpleBody  #581 (line in Coconut source)
        == b"http://example.com")  #582 (line in Coconut source)
    assert (isinstance)(raised(lambda: ask(show_root, "/")), ApprootMiddlewareNotSetup)  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_approot)  #575 (line in Coconut source)


def test_combine_headers() -> None:  #587 (line in Coconut source)
    several = [("Accept", "a/b, "), ("X-A", "1"), ("Vary", "Origin"), ("Accept", "c/d"), ("X-A", "2"), ("Vary", "*")]  #588 (line in Coconut source)
    combined = ask(combineHeaders(defaultCombineSettings)(app), "/show", headers=several)  #589 (line in Coconut source)
    assert combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2", _coconut_assert_msg('combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2"', 'combined.simpleBody', combined.simpleBody)  #590 (line in Coconut source)
    settings = (  #591 (line in Coconut source)
        (_coconut_partial(setResponseHeaders, True)))(  #592 (line in Coconut source)
        (setRequestHeaders)(False, (setHeader)("X-A", regular, (removeHeader)("Vary", defaultCombineSettings))))  #591 (line in Coconut source)
    answer = lambda _req, respond: respond(responseLBS(status200, several, b""))  #594 (line in Coconut source)
    assert ask(combineHeaders(settings)(answer), "/").simpleHeaders == [  #595 (line in Coconut source)
        (_CI("Accept"), b"a/b, c/d"), (_CI("Vary"), b"Origin"), (_CI("Vary"), b"*"), (_CI("X-A"), b"1, 2")]  #596 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combine_headers)  #587 (line in Coconut source)


def test_jsonp() -> None:  #600 (line in Coconut source)
    answer = lambda _req, respond: respond(  #601 (line in Coconut source)
        responseLBS(status200, [("Content-Type", "application/json"), ("Content-Length", "2")], b"{}"))  #602 (line in Coconut source)
    accepts = [("Accept", "text/javascript"),]  #604 (line in Coconut source)
    called = ask(jsonp(answer), "/?callback=a.f", headers=accepts)  #605 (line in Coconut source)
    assert (called.simpleBody, called.simpleHeaders) == (b"a.f({})", [(_CI("Content-Type"), b"text/javascript"),])  #606 (line in Coconut source)
    unchanged = [ask(jsonp(answer), "/?callback=f"), ask(jsonp(answer), "/?callback=alert(1)//", headers=accepts)]  #607 (line in Coconut source)
    assert [res.simpleBody for res in unchanged] == [b"{}",] * 2  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jsonp)  #600 (line in Coconut source)


def test_validate_headers() -> None:  #611 (line in Coconut source)
    check = lambda name, value: ask(validateHeadersMiddleware(defaultValidateHeadersSettings)(  #612 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [(name, value),], b"fine")))  #613 (line in Coconut source)
        , "/").simpleBody  #614 (line in Coconut source)
    assert check("X-A", "a\tb \xe9") == b"fine"  #615 (line in Coconut source)
    reasons = [  #616 (line in Coconut source)
        check(*header).split(b"\n")[1] for header in [("X A", "b"), ("X-A", "b\n"), ("X-A", "b "), ("X(A", "b")]]  #617 (line in Coconut source)
    assert reasons == [  #619 (line in Coconut source)
        b"In header 'X A' with value 'b': Name contains invalid octet 0x20",  #620 (line in Coconut source)
        b"In header 'X-A' with value 'b",  #621 (line in Coconut source)
        b"In header 'X-A' with value 'b ': Value contains trailing whitespace.",  #622 (line in Coconut source)
        b"In header 'X(A' with value 'b': Name contains invalid octet '(' (0x28)"]  #623 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validate_headers)  #611 (line in Coconut source)


def test_json_logger() -> None:  #627 (line in Coconut source)
    line = _logged(  #628 (line in Coconut source)
        CustomOutputFormatWithDetailsAndHeaders(formatAsJSONWithHeaders), "/nope?a=b&c", headers=[("Cookie", "secret"),])  #629 (line in Coconut source)
    logged = json.loads(line)  #631 (line in Coconut source)
    assert logged["response"] == {"status": 404, "size": None, "body": "What?", "headers": []}  #632 (line in Coconut source)
    sent = logged["request"]  #633 (line in Coconut source)
    assert [sent[key] for key in ["method", "path", "queryString", "size", "httpVersion", "headers"]] == [  #634 (line in Coconut source)
        "GET", "/nope", [["a", "b"], ["c", None]], 0, "1.0", [["Cookie", "-RDCT-"],]]  #635 (line in Coconut source)
    assert json.loads(_logged(CustomOutputFormatWithDetails(formatAsJSON), "/long"))["response"]["body"] is None  #637 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_logger)  #627 (line in Coconut source)


def test_vault() -> None:  #640 (line in Coconut source)
    key, other = unIO(newKey()), unIO(newKey())  #641 (line in Coconut source)
    vault = Vault.insert(key, 1, Vault.empty)  #642 (line in Coconut source)
    assert [Vault.lookup(k, vault) for k in [key, other]] == [Just(1), nothing]  #643 (line in Coconut source)
    assert Vault.lookup(key, Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, vault)) == Just(2)  #644 (line in Coconut source)
    assert Vault.delete(key, vault) == Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, Vault.empty) == Vault.empty  #645 (line in Coconut source)
    assert Vault.lookup(key, Vault.union_(vault, Vault.insert(key, 3, Vault.empty))) == Just(1)  #646 (line in Coconut source)
    locker = Vault.lock(key, "x")  #647 (line in Coconut source)
    assert (Vault.unlock(key, locker), Vault.unlock(other, locker)) == (Just("x"), nothing)  #648 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vault)  #640 (line in Coconut source)


def test_event_source() -> None:  #654 (line in Coconut source)
    chan = unIO(newChan)  #655 (line in Coconut source)
    events = [  #656 (line in Coconut source)
        ServerEvent_(Just(b"tick"), Just(b"1"), [b"one\ntwo",]), CommentEvent(b"hi"), RetryEvent(500), CloseEvent()]  #657 (line in Coconut source)
# (it gets what's written once it's started)
    unIO(forkIO((bind)(threadDelay(50000), (lambda _: mapM_(_coconut_partial(writeChan, chan), events)))))  #660 (line in Coconut source)
    res = ask(eventSourceAppChan(chan), "/")  #661 (line in Coconut source)
    assert res.simpleBody == b"event:tick\nid:1\ndata:one\ndata:two\n\n:hi\n\nretry:500\n\n", _coconut_assert_msg('res.simpleBody == b"event:tick\\nid:1\\ndata:one\\ndata:two\\n\\n:hi\\n\\nretry:500\\n\\n"', 'res.simpleBody', res.simpleBody)  #662 (line in Coconut source)
    assert header("Content-Type", res) == b"text/event-stream"  #663 (line in Coconut source)


# Warp:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_event_source)  #654 (line in Coconut source)


def _talk(port: int, *sent: bytes) -> bytes:  #669 (line in Coconut source)
    """Everything that the server says until it closes the connection."""  #670 (line in Coconut source)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #671 (line in Coconut source)
        (  #672 (line in Coconut source)
            (consume)(  #675 (line in Coconut source)
            (map)(sock.sendall, sent)))  #674 (line in Coconut source)
        return b"".join(iter(lambda: sock.recv(65536), b""))  #677 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_talk)  #669 (line in Coconut source)


@_coconut_tco  #680 (line in Coconut source)
def _to_warp(*sent: bytes, settings: T.Any=defaultSettings, served: T.Any=app) -> bytes:  #680 (line in Coconut source)
    return _coconut_tail_call_of((unIO))(withApplicationSettings(settings, IO.__pure__(served), lambda port: IO(lambda: _talk(port, *sent))))  #681 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_warp)  #680 (line in Coconut source)


_quiet = setOnException(lambda _req, _exc: IO.__pure__(()), defaultSettings)  #684 (line in Coconut source)


def test_warp_keep_alive() -> None:  #687 (line in Coconut source)
    answers = _to_warp(  #688 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n",  #689 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nContent-Length: 3\r\n\r\nabc",  #690 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nTransfer-Encoding: chunked\r\n\r\n3;x=y\r\ndef\r\n1\r\ng\r\n0\r\nTrailer: 1\r\n\r\n",  #691 (line in Coconut source)
        b"POST /ignore HTTP/1.1\r\nHost: a\r\nContent-Length: 5\r\n\r\nabcde",  #693 (line in Coconut source)
        b"HEAD /long HTTP/1.1\r\nHost: a\r\n\r\n",  #694 (line in Coconut source)
        b"GET /stream HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n",  #695 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n")  #696 (line in Coconut source)
    heads = [piece.split(b"\r\n\r\n")[:2] for piece in answers.split(b"HTTP/1.1 ")[1:]]  #698 (line in Coconut source)
    assert [head.split(b"\r\n")[0] for head, _body in heads] == [b"200 OK",] * 6  #699 (line in Coconut source)
    assert [body for _head, body in heads] == [  #700 (line in Coconut source)
        b"Hello!", b"abc", b"defg", b"ignored", b"", b"2\r\n0,\r\n2\r\n1,\r\n2\r\n2,\r\n2\r\n3,\r\n2\r\n4,\r\n0"]  #701 (line in Coconut source)
    assert b"Content-Length: 5000" in heads[4][0], _coconut_assert_msg('b"Content-Length: 5000" in heads[4][0]', 'heads[4][0]', heads[4][0])  #703 (line in Coconut source)
    assert b"Server: Warp/" in heads[0][0] and b"Date: " in heads[0][0]  #704 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_keep_alive)  #687 (line in Coconut source)


def test_warp_http10() -> None:  #707 (line in Coconut source)
    old = _to_warp(b"GET /stream HTTP/1.0\r\n\r\n")  #708 (line in Coconut source)
    assert old.startswith(b"HTTP/1.0 200 OK\r\n") and old.endswith(b"\r\n\r\n0,1,2,3,4,")  #709 (line in Coconut source)
    kept = _to_warp(b"GET / HTTP/1.0\r\nConnection: keep-alive\r\n\r\n", b"GET / HTTP/1.0\r\n\r\n")  #710 (line in Coconut source)
    assert kept.count(b"Hello!") == 2 and b"Connection: keep-alive" in kept  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_http10)  #707 (line in Coconut source)


@pytest.mark.parametrize("sent, code", [  #714 (line in Coconut source)
    (b"nonsense\r\n\r\n", 400),  #715 (line in Coconut source)
    (b"GET / HTTP/2.0\r\n\r\n", 400),  #716 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nbad header\r\n\r\n", 400),  #717 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nHost : a\r\n\r\n", 400),  #718 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n", 400),  #719 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nContent-Length: 4\r\n\r\nabcd", 400),  #720 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: +3\r\n\r\nabc", 400),  #721 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nA: " + b"a" * 100000 + b"\r\n\r\n", 431)])  #722 (line in Coconut source)
def test_warp_bad_requests(sent: bytes, code: int) -> None:  #724 (line in Coconut source)
    answer = _to_warp(sent, b"GET / HTTP/1.1\r\n\r\n", settings=_quiet)  #725 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 %d " % code)  #726 (line in Coconut source)
    assert answer.count(b"HTTP/1.1 ") == 1  #727 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_bad_requests)  #714 (line in Coconut source)


def test_warp_exceptions() -> None:  #730 (line in Coconut source)
    answer = _to_warp(b"GET /boom HTTP/1.1\r\n\r\n", b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n", settings=_quiet)  #731 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 500 ") and b"Something went wrong" in answer and answer.endswith(b"Hello!")  #732 (line in Coconut source)
    seen: T.List[T.Any] = []  #733 (line in Coconut source)
    settings = (setServerName)(b"",  #734 (line in Coconut source)
        ((_coconut_lambda_partial(setOnExceptionResponse, lambda exc: responseLBS(status404, [], type(exc).__name__.encode()))))(  #735 (line in Coconut source)
        (setOnException)(lambda req, exc: IO(lambda: ident((), side_effect=lambda _: seen.append((req, type(exc))))), defaultSettings)))  #734 (line in Coconut source)
    custom = _to_warp(b"GET /boom HTTP/1.1\r\nConnection: close\r\n\r\n", settings=settings)  #737 (line in Coconut source)
    assert custom.endswith(b"ZeroDivisionError") and b"Server:" not in custom  #738 (line in Coconut source)
    assert [(fmap(((lambda _coconut_obj: _coconut_obj.pathInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("pathInfo")), req), exc) for req, exc in seen] == [(Just(["boom",]), ZeroDivisionError),]  #739 (line in Coconut source)
# (a second response can't be sent)
    assert _to_warp(b"GET /twice HTTP/1.1\r\n\r\n", settings=_quiet).endswith(b"\r\n\r\n1")  #741 (line in Coconut source)
# testWithApplication throws them here
    assert (isinstance)(raised(lambda: unIO(Warp.testWithApplication(  #743 (line in Coconut source)
        IO.__pure__(app),  #744 (line in Coconut source)
        lambda port: (bind)(IO(lambda: _talk(port, b"GET /boom HTTP/1.1\r\n\r\n")), (lambda _: threadDelay(10**6)))))),  #745 (line in Coconut source)
        ZeroDivisionError)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_exceptions)  #730 (line in Coconut source)


def test_warp_files(tmp_path: T.Any) -> None:  #749 (line in Coconut source)
    path = tmp_path / "file.txt"  #750 (line in Coconut source)
    path.write_bytes(b"0123456789")  #751 (line in Coconut source)
    files = lambda req, respond: respond(  #752 (line in Coconut source)
        responseFile(  #753 (line in Coconut source)
            status200, [],  #754 (line in Coconut source)
            str(path) if req.pathInfo != ["nope",] else "/nope",  #756 (line in Coconut source)
            nothing if req.pathInfo != ["part",] else Just(FilePart(2, 3, 10))))  #757 (line in Coconut source)
    get = lambda extra=b"", target=b"/", method=b"GET": _to_warp(  #760 (line in Coconut source)
        method + b" " + target + b" HTTP/1.1\r\n" + extra + b"Connection: close\r\n\r\n", served=files  #761 (line in Coconut source)
        ).split(b"\r\n\r\n", 1)  #762 (line in Coconut source)
    head, body = get()  #763 (line in Coconut source)
    modified = next((line for line in head.split(b"\r\n") if line.startswith(b"Last-Modified: "))).split(b": ")[1]  #764 (line in Coconut source)
    assert body == b"0123456789" and b"Content-Length: 10" in head and b"Accept-Ranges: bytes" in head  #765 (line in Coconut source)

    def answer(extra: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #767 (line in Coconut source)
        found, contents = get(extra)  #768 (line in Coconut source)
        return (found[9:12], contents)  #769 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None, lambda: {"bytes": lambda: bytes, "_coconut": lambda: _coconut})  #767 (line in Coconut source)


    assert [answer(extra) for extra in [  #771 (line in Coconut source)
        b"Range: bytes=2-4\r\n",  #772 (line in Coconut source)
        b"Range: bytes=7-\r\n",  #773 (line in Coconut source)
        b"Range: bytes=-2\r\n",  #774 (line in Coconut source)
        b"Range: bytes=20-\r\n",  #775 (line in Coconut source)
        b"If-Modified-Since: " + modified + b"\r\n",  #776 (line in Coconut source)
        b"If-Unmodified-Since: Sat, 01 Jan 2000 00:00:00 GMT\r\n",  #777 (line in Coconut source)
        b"If-Range: Sat, 01 Jan 2000 00:00:00 GMT\r\nRange: bytes=2-4\r\n",  #778 (line in Coconut source)
        b"If-Range: " + modified + b"\r\nRange: bytes=2-4\r\n"  #779 (line in Coconut source)
        ]] == [  #780 (line in Coconut source)
        (b"206", b"234"),  #781 (line in Coconut source)
        (b"206", b"789"),  #782 (line in Coconut source)
        (b"206", b"89"),  #783 (line in Coconut source)
        (b"416", b""),  #784 (line in Coconut source)
        (b"304", b""),  #785 (line in Coconut source)
        (b"412", b""),  #786 (line in Coconut source)
        (b"200", b"0123456789"),  #787 (line in Coconut source)
        (b"206", b"234")]  #788 (line in Coconut source)
    assert b"Content-Range: bytes 2-4/10" in get(b"Range: bytes=2-4\r\n")[0]  #790 (line in Coconut source)
    part_head, part = get(target=b"/part")  #791 (line in Coconut source)
    assert part == b"234" and b"Content-Range: bytes 2-4/10" in part_head  #792 (line in Coconut source)
    assert get(target=b"/nope")[0].startswith(b"HTTP/1.1 404 ")  #793 (line in Coconut source)
    assert get(method=b"HEAD")[1] == b""  #794 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_files)  #749 (line in Coconut source)


def test_warp_expect_continue() -> None:  #797 (line in Coconut source)
    def talk(port: int) -> T.List[bytes]:  #798 (line in Coconut source)
        with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #799 (line in Coconut source)
            sock.sendall(  #800 (line in Coconut source)
                b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nExpect: 100-continue\r\nConnection: close\r\n\r\n")  #801 (line in Coconut source)
            first = sock.recv(100)  #803 (line in Coconut source)
            sock.sendall(b"abc")  #804 (line in Coconut source)
            return [first, b"".join(iter(lambda: sock.recv(65536), b""))]  #805 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #798 (line in Coconut source)


    first, rest = unIO(withApplication(IO.__pure__(app), lambda port: IO(lambda: talk(port))))  #807 (line in Coconut source)
    assert first == b"HTTP/1.1 100 Continue\r\n\r\n", _coconut_assert_msg('first == b"HTTP/1.1 100 Continue\\r\\n\\r\\n"', 'first', first)  #808 (line in Coconut source)
    assert rest.startswith(b"HTTP/1.1 200 OK") and rest.endswith(b"abc")  #809 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_expect_continue)  #797 (line in Coconut source)


def test_warp_raw_and_timeout() -> None:  #812 (line in Coconut source)
    assert _to_warp(b"GET /raw HTTP/1.1\r\n\r\nhello") == b"got hello"  #813 (line in Coconut source)
# (someone who doesn't finish a request is hung up on)
    started = time.monotonic()  #815 (line in Coconut source)
    assert _to_warp(b"GET / HTTP/1.1\r\n", settings=setTimeout(1, _quiet)) == b""  #816 (line in Coconut source)
    assert 0.5 < time.monotonic() - started < 4  #817 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_raw_and_timeout)  #812 (line in Coconut source)


def test_warp_logger_and_shutdown() -> None:  #820 (line in Coconut source)
    seen: T.List[T.Any] = []  #821 (line in Coconut source)
    stop: T.List[T.Any] = []  #822 (line in Coconut source)
    note = lambda xs, x: IO(lambda: ident((), side_effect=lambda _: xs.append(x)))  #823 (line in Coconut source)
    port, sock = unIO(openFreePort())  #824 (line in Coconut source)
    settings = (setInstallShutdownHandler)(_coconut_partial(note, stop), (setBeforeMainLoop)(note(seen, "ready"), (setLogger)(  #825 (line in Coconut source)
        lambda req, status, size: note(seen, (req.rawPathInfo, status.statusCode, size)), defaultSettings)))  #826 (line in Coconut source)
    server = threading.Thread(target=lambda: unIO(runSettingsSocket(settings, sock, app)))  #828 (line in Coconut source)
    server.start()  #829 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n").endswith(b"Hello!")  #830 (line in Coconut source)
    unIO(stop[0])  #831 (line in Coconut source)
    server.join(5)  #832 (line in Coconut source)
    assert not server.is_alive()  #833 (line in Coconut source)
    assert seen == ["ready", (b"/", 200, nothing)]  #834 (line in Coconut source)
    assert (isinstance)(raised(lambda: _talk(port, b"")), OSError)  #835 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_logger_and_shutdown)  #820 (line in Coconut source)


def test_warp_tls(tmp_path: T.Any) -> None:  #838 (line in Coconut source)
    cert, key = str(tmp_path / "cert.pem"), str(tmp_path / "key.pem")  #839 (line in Coconut source)
    made = subprocess.run([  #840 (line in Coconut source)
        "openssl", "req", "-x509", "-newkey", "rsa:2048", "-nodes", "-keyout", key, "-out", cert, "-days", "2",  #841 (line in Coconut source)
        "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost"],  #842 (line in Coconut source)
        capture_output=True) if shutil.which("openssl") else None  #843 (line in Coconut source)
    if made is None or made.returncode != 0:  #844 (line in Coconut source)
        pytest.skip("there's no openssl to make a certificate with")  #845 (line in Coconut source)
    port, sock = unIO(openFreePort())  #846 (line in Coconut source)
    server = unIO(forkIO(runTLSSocket(tlsSettings(cert, key), _quiet, sock, websocketsOr(  #847 (line in Coconut source)
        defaultConnectionOptions,  #848 (line in Coconut source)
        lambda pending: (bind)(acceptRequest(pending)  #849 (line in Coconut source)
            , (lambda connection: (bind)(receiveData(str, connection), _coconut_partial(sendTextData, connection)))),  #850 (line in Coconut source)
        lambda req, respond: respond(responseLBS(status200, [], show(req.isSecure).encode()))))))  #852 (line in Coconut source)
    url = Client.parseRequest_(f"https://localhost:{port}/")  #854 (line in Coconut source)
    trusting = unIO(Client.newManager(mkManagerSettings(lambda: ssl.create_default_context(cafile=cert))))  #855 (line in Coconut source)
    assert [unIO(Client.httpLbs(url, trusting)).responseBody for _ in range(3)] == [b"True",] * 3  #856 (line in Coconut source)
# (a certificate that isn't trusted is refused, and so is one for another host)
    unverified: T.Any = raised(lambda: unIO(Client.httpLbs(url, unIO(newTlsManager))))  #858 (line in Coconut source)
    assert (isinstance)(unverified.content, Client.InternalException)  #859 (line in Coconut source)
    elsewhere: T.Any = raised(lambda: unIO(Client.httpLbs(url._replace(host=b"127.0.0.1"), trusting)))  #860 (line in Coconut source)
    assert (isinstance)(elsewhere.content, Client.InternalException)  #861 (line in Coconut source)
# a WebSocket over TLS
    trusted = Wuss.Config(lambda: ssl.create_default_context(cafile=cert))  #863 (line in Coconut source)
    page = Wuss.runSecureClientWithConfig("localhost", port, "/", trusted, defaultConnectionOptions, [], lambda connection:  #864 (line in Coconut source)
        ((seqM)(sendTextData(connection, "x" * 100000), receiveData(str, connection))))  #865 (line in Coconut source)
    assert unIO(page) == "x" * 100000  #867 (line in Coconut source)
# and what isn't TLS doesn't stop the server
    assert b"HTTP" not in _talk(port, b"GET / HTTP/1.0\r\n\r\n")  #869 (line in Coconut source)
    assert unIO(Client.httpLbs(url, trusting)).responseBody == b"True"  #870 (line in Coconut source)
    unIO(killThread(server))  #871 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_tls)  #838 (line in Coconut source)


def test_warp_can_be_killed() -> None:  #874 (line in Coconut source)
    port, sock = unIO(openFreePort())  #875 (line in Coconut source)
    thread = unIO(forkIO(runSettingsSocket(defaultSettings, sock, app)))  #876 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.0\r\n\r\n").endswith(b"Hello!")  #877 (line in Coconut source)
    unIO(killThread(thread))  #878 (line in Coconut source)
    unIO(threadDelay(200000))  #879 (line in Coconut source)
    assert (unIO)(getRequestBodyChunk(defaultRequest)) == b""  #880 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_can_be_killed)  #874 (line in Coconut source)
