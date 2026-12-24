#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4cd207a4

# Compiled with Coconut version 3.4.0-post_dev44
# This file was compiled from ../../prelude-source/tests/test_wai.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for wai, wai-extra, warp, and the middleware."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev44', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias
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
from prelude.Control.Concurrent import forkIO  #29 (line in Coconut source)
from prelude.Control.Concurrent import killThread  #29 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #29 (line in Coconut source)
from prelude.Control.Concurrent.Chan import newChan  #30 (line in Coconut source)
from prelude.Control.Concurrent.Chan import writeChan  #30 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #31 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import withInternalState  #31 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #32 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #33 (line in Coconut source)
import prelude.Data.Vault.Strict as Vault  #34 (line in Coconut source)
from prelude.Data.Vault.Strict import newKey  #35 (line in Coconut source)
from prelude.Network.HTTP import Client  #36 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import mkManagerSettings  #37 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import newTlsManager  #37 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import status201  #38 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #38 (line in Coconut source)
from prelude.Network.Wai import ChunkedBody  #39 (line in Coconut source)
from prelude.Network.Wai import FilePart  #39 (line in Coconut source)
from prelude.Network.Wai import Request  #39 (line in Coconut source)
from prelude.Network.Wai import Response  #39 (line in Coconut source)
from prelude.Network.Wai import ResponseReceived  #39 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #39 (line in Coconut source)
from prelude.Network.Wai import defaultRequest  #39 (line in Coconut source)
from prelude.Network.Wai import getRequestBodyChunk  #39 (line in Coconut source)
from prelude.Network.Wai import ifRequest  #39 (line in Coconut source)
from prelude.Network.Wai import mapResponseHeaders  #39 (line in Coconut source)
from prelude.Network.Wai import mapResponseStatus  #39 (line in Coconut source)
from prelude.Network.Wai import modifyRequest  #39 (line in Coconut source)
from prelude.Network.Wai import modifyResponse  #39 (line in Coconut source)
from prelude.Network.Wai import responseBuilder  #39 (line in Coconut source)
from prelude.Network.Wai import responseFile  #39 (line in Coconut source)
from prelude.Network.Wai import responseHeaders  #39 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #39 (line in Coconut source)
from prelude.Network.Wai import responseRaw  #39 (line in Coconut source)
from prelude.Network.Wai import responseStatus  #39 (line in Coconut source)
from prelude.Network.Wai import responseStream  #39 (line in Coconut source)
from prelude.Network.Wai import setRequestBodyChunks  #39 (line in Coconut source)
from prelude.Network.Wai.EventSource import CloseEvent  #62 (line in Coconut source)
from prelude.Network.Wai.EventSource import CommentEvent  #62 (line in Coconut source)
from prelude.Network.Wai.EventSource import RetryEvent  #62 (line in Coconut source)
from prelude.Network.Wai.EventSource import ServerEvent_  #62 (line in Coconut source)
from prelude.Network.Wai.EventSource import eventSourceAppChan  #62 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import defaultSettings  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import openFreePort  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import runSettingsSocket  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setBeforeMainLoop  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setInstallShutdownHandler  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setLogger  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setOnException  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setOnExceptionResponse  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setServerName  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import setTimeout  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplication  #69 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplicationSettings  #69 (line in Coconut source)
from prelude.Network.Wai.Handler import Warp  #83 (line in Coconut source)
from prelude.Network.Wai.Handler.WebSockets import websocketsOr  #84 (line in Coconut source)
from prelude.Network.WebSockets import acceptRequest  #85 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #85 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #85 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #85 (line in Coconut source)
from prelude import Wuss  #91 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import runTLSSocket  #92 (line in Coconut source)
from prelude.Network.Wai.Handler.WarpTLS import tlsSettings  #92 (line in Coconut source)
from prelude.Network.Wai.Header import contentLength  #93 (line in Coconut source)
from prelude.Network.Wai.Header import parseQValueList  #93 (line in Coconut source)
from prelude.Network.Wai.Header import replaceHeader  #93 (line in Coconut source)
from prelude.Network.Wai.Middleware.AcceptOverride import acceptOverride  #94 (line in Coconut source)
from prelude.Network.Wai.Middleware.AddHeaders import addHeaders  #95 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import ApprootMiddlewareNotSetup  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import envFallbackNamed  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import fromRequest  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import getApproot  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Approot import hardcoded  #96 (line in Coconut source)
from prelude.Network.Wai.Middleware.Autohead import autohead  #99 (line in Coconut source)
from prelude.Network.Wai.Middleware.CleanPath import cleanPath  #100 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import combineHeaders  #101 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import defaultCombineSettings  #101 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import regular  #101 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import removeHeader  #101 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setHeader  #101 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setRequestHeaders  #101 (line in Coconut source)
from prelude.Network.Wai.Middleware.CombineHeaders import setResponseHeaders  #101 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import cors  #110 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import simpleCors  #110 (line in Coconut source)
from prelude.Network.Wai.Middleware.Cors import simpleCorsResourcePolicy  #110 (line in Coconut source)
from prelude.Network.Wai.Middleware.ForceSSL import forceSSL  #115 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCacheFolder  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipCompress  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipIgnore  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipPreCompressed  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import GzipSettings  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware.Gzip import defaultGzipSettings  #116 (line in Coconut source)
from prelude.Network.Wai.Middleware import Gzip  #124 (line in Coconut source)
from prelude.Network.Wai.Middleware.HealthCheckEndpoint import healthCheck  #125 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import basicAuth  #126 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBasicAuth  #126 (line in Coconut source)
from prelude.Network.Wai.Middleware.HttpAuth import extractBearerAuth  #126 (line in Coconut source)
from prelude.Network.Wai.Middleware.Jsonp import jsonp  #131 (line in Coconut source)
from prelude.Network.Wai.Middleware import Local  #132 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverride import methodOverride  #133 (line in Coconut source)
from prelude.Network.Wai.Middleware.MethodOverridePost import methodOverridePost  #134 (line in Coconut source)
from prelude.Network.Wai.Middleware.RealIp import realIp  #135 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Apache  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import Callback_  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormat  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormatWithDetails  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import CustomOutputFormatWithDetailsAndHeaders  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import DetailedSettings  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import DetailedWithSettings  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import FromHeader  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import RequestLoggerSettings  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger import mkRequestLogger  #136 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger.JSON import formatAsJSON  #148 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestLogger.JSON import formatAsJSONWithHeaders  #148 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import defaultRequestSizeLimitSettings  #152 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import requestSizeLimitMiddleware  #152 (line in Coconut source)
from prelude.Network.Wai.Middleware.RequestSizeLimit import setMaxLengthForRequest  #152 (line in Coconut source)
from prelude.Network.Wai.Middleware.Rewrite import rewritePureWithQueries  #157 (line in Coconut source)
from prelude.Network.Wai.Middleware.Rewrite import rewriteRoot  #157 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddleware  #158 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddlewareOn  #158 (line in Coconut source)
from prelude.Network.Wai.Middleware.Select import selectMiddlewareOnRawPathInfo  #158 (line in Coconut source)
from prelude.Network.Wai.Middleware import Static  #163 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import addBase  #164 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import hasSuffix  #164 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import noDots  #164 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import only  #164 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import staticPolicy  #164 (line in Coconut source)
from prelude.Network.Wai.Middleware.Static import _coconut_op_U3e_U2d_U3e  #171 (line in Coconut source)
from prelude.Network.Wai.Middleware.StreamFile import streamFile  #172 (line in Coconut source)
from prelude.Network.Wai.Middleware.StripHeaders import stripHeader  #173 (line in Coconut source)
from prelude.Network.Wai.Middleware import Timeout  #174 (line in Coconut source)
from prelude.Network.Wai.Middleware.ValidateHeaders import defaultValidateHeadersSettings  #175 (line in Coconut source)
from prelude.Network.Wai.Middleware.ValidateHeaders import validateHeadersMiddleware  #175 (line in Coconut source)
from prelude.Network.Wai.Middleware.Vhost import redirectWWW  #179 (line in Coconut source)
from prelude.Network.Wai.Middleware.Vhost import vhost  #179 (line in Coconut source)
from prelude.Network.Wai.Parse import FileInfo  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileNumberExceeded  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxFileSizeExceeded  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import MaxParamSizeExceeded  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import ParamNameTooLong  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import defaultParseRequestBodyOptions  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import lbsBackEnd  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import parseContentType  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import parseHttpAccept  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBody  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import parseRequestBodyEx  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestFileSize  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestNumFiles  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import setMaxRequestParmsSize  #180 (line in Coconut source)
from prelude.Network.Wai.Parse import tempFileBackEnd  #180 (line in Coconut source)
from prelude.Network.Wai.Test import SRequest  #197 (line in Coconut source)
from prelude.Network.Wai.Test import SResponse  #197 (line in Coconut source)
from prelude.Network.Wai.Test import Session  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertBody  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertBodyContains  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertClientCookieExists  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertClientCookieValue  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertContentType  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertHeader  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertNoHeader  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertStatus  #197 (line in Coconut source)
from prelude.Network.Wai.Test import deleteClientCookie  #197 (line in Coconut source)
from prelude.Network.Wai.Test import assertNoClientCookieExists  #197 (line in Coconut source)
from prelude.Network.Wai.Test import request  #197 (line in Coconut source)
from prelude.Network.Wai.Test import runSession  #197 (line in Coconut source)
from prelude.Network.Wai.Test import setPath  #197 (line in Coconut source)
from prelude.Network.Wai.Test import srequest  #197 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mapUrls  #216 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mount  #216 (line in Coconut source)
from prelude.Network.Wai.UrlMap import mountRoot  #216 (line in Coconut source)
from prelude.base.do_notation import do  #217 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U7c_U3e  #218 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #218 (line in Coconut source)
from prelude.tests.helpers import raised  #219 (line in Coconut source)


if TYPE_CHECKING:  #222 (line in Coconut source)
    _Respond = _coconut.TypeAliasType("_Respond", '_coconut.typing.Callable[[Response], IO[ResponseReceived]]')  # type: _coconut.typing.TypeAlias  #222 (line in Coconut source)
else:  #222 (line in Coconut source)
    _Respond = _coconut_type_alias('_Respond', '_coconut.typing.Callable[[Response], IO[ResponseReceived]]', _coconut.globals())  #222 (line in Coconut source)



@_coconut_tco  #225 (line in Coconut source)
def app(req: Request, respond: _Respond) -> IO[ResponseReceived]:  #225 (line in Coconut source)
    _coconut_case_match_to_0 = req.pathInfo  #226 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #227 (line in Coconut source)
    if TYPE_CHECKING:  #227 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #227 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #227 (line in Coconut source)
        _coconut_case_match_check_0 = True  #227 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #227 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case [] = respond(responseLBS(status200, [("Content-Type", "text/plain")], b"Hello!"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #227 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #227 (line in Coconut source)
        return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", "text/plain"),], b"Hello!"))  #227 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #228 (line in Coconut source)
        if not TYPE_CHECKING:  #228 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #228 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #228 (line in Coconut source)
            if TYPE_CHECKING:  #228 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #228 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #228 (line in Coconut source)
                _coconut_case_match_check_0 = True  #228 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #228 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"] = consumeRequestBodyStrict(req) `bind` (body => respond(responseLBS(status200, [], body)))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #228 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #228 (line in Coconut source)
            return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: respond(responseLBS(status200, [], body))))  #228 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #229 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #229 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "show"):  #229 (line in Coconut source)
                _coconut_case_match_check_0 = True  #229 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #229 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["show"] = respond(responseLBS(status200, [], b" ".join([\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #229 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #229 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b" ".join([  #229 (line in Coconut source)
                req.requestMethod, req.rawPathInfo, req.rawQueryString, *(b"%b=%b" % (k.original, v) for k, v in req.requestHeaders)])))  #230 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #232 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #232 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "long"):  #232 (line in Coconut source)
                _coconut_case_match_check_0 = True  #232 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #232 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["long"] = respond(responseLBS(status200, [("Content-Type", "text/html")], b"long " * 1000))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #232 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #232 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Type", "text/html"),], b"long " * 1000))  #232 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #233 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #233 (line in Coconut source)
                _coconut_case_match_check_0 = True  #233 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #233 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"] = respond(responseStream(status200, [("Content-Type", "text/plain")], (write, flush) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #233 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseStream(status200, [("Content-Type", "text/plain"),], lambda write, flush: (  #233 (line in Coconut source)
                mapM_(lambda n: (bind)(write(b"%d," % n), (lambda _: flush)), range(5)))))  #234 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #236 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #236 (line in Coconut source)
            if TYPE_CHECKING:  #236 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #236 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "cookie"):  #236 (line in Coconut source)
                _coconut_case_match_check_0 = True  #236 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #236 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["cookie"] = respond(responseLBS(status200, [("Set-Cookie", "a=1; Path=/")], b""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #236 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #236 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Set-Cookie", "a=1; Path=/"),], b""))  #236 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #237 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #237 (line in Coconut source)
            if TYPE_CHECKING:  #237 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #237 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "ignore"):  #237 (line in Coconut source)
                _coconut_case_match_check_0 = True  #237 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #237 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["ignore"] = respond(responseLBS(status200, [], b"ignored"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #237 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #237 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"ignored"))  #237 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #238 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #238 (line in Coconut source)
            if TYPE_CHECKING:  #238 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #238 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "twice"):  #238 (line in Coconut source)
                _coconut_case_match_check_0 = True  #238 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #238 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["twice"] = respond(responseLBS(status200, [], b"1")) `bind` ((_) => respond(responseLBS(status200, [], b"2")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #238 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #238 (line in Coconut source)
            return _coconut_tail_call_of((bind))(respond(responseLBS(status200, [], b"1")), (lambda _: respond(responseLBS(status200, [], b"2"))))  #238 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #239 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #239 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "raw"):  #239 (line in Coconut source)
                _coconut_case_match_check_0 = True  #239 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #239 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["raw"] = respond(responseRaw((receive, send) => (\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #239 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseRaw(lambda receive, send:  #239 (line in Coconut source)
                ((bind)(receive, (lambda data: send(b"got " + data))))  #240 (line in Coconut source)
                , responseLBS(status404, [], b"")))  #241 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  # type: ignore  #242 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  # type: ignore  #242 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #242 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  # type: ignore  #242 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "boom"):  # type: ignore  #242 (line in Coconut source)
                _coconut_case_match_check_0 = True  # type: ignore  #242 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  # type: ignore  #242 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["boom"] = IO(() => 1 / 0)  # type: ignore\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #242 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  # type: ignore  #242 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: 1 / 0)  # type: ignore  #242 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"What?"))  #243 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #225 (line in Coconut source)


@_coconut_tco  #246 (line in Coconut source)
def ask(  #246 (line in Coconut source)
    tried: T.Any,  #247 (line in Coconut source)
    path: str,  #248 (line in Coconut source)
    method: str="GET",  #249 (line in Coconut source)
    headers: T.Any=(),  #250 (line in Coconut source)
    body: bytes=b""  #251 (line in Coconut source)
    ) -> SResponse:  #252 (line in Coconut source)
    _coconut_where_bare_0 = defaultRequest._replace(requestMethod=method.encode(), requestHeaders=[  #259 (line in Coconut source)
        (_CI(name), value.encode()) for name, value in headers])  #260 (line in Coconut source)
    _coconut_where_sent_0 = SRequest(setPath(_coconut_where_bare_0, path), body)  #262 (line in Coconut source)


    return _coconut_tail_call_of((unIO))(  #253 (line in Coconut source)
        (runSession)(  #256 (line in Coconut source)
        (srequest)(_coconut_where_sent_0)  #255 (line in Coconut source)
        , tried))  #256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #246 (line in Coconut source)


@_coconut_tco  #265 (line in Coconut source)
def _CI(name: str) -> T.Any:  #265 (line in Coconut source)
    return _coconut_tail_call_of(mk)(name.encode())  #265 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_CI)  #265 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def header(name: str, res: SResponse) -> _coconut.typing.Optional[bytes]:  #268 (line in Coconut source)
    return _coconut_tail_call_of(dict(res.simpleHeaders).get)(_CI(name))  #268 (line in Coconut source)


# Wai itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #268 (line in Coconut source)


def test_responses() -> None:  #274 (line in Coconut source)
    res = responseLBS(status200, [("X-A", "b"),], b"body")  #275 (line in Coconut source)
    assert responseStatus(res) == status200  #276 (line in Coconut source)
    assert responseHeaders(mapResponseHeaders(lambda hs: [*hs, (_CI("X-C"), b"d")], res)) == [  #277 (line in Coconut source)
        (_CI("X-A"), b"b"), (_CI("X-C"), b"d")]  #278 (line in Coconut source)
    assert (  #280 (line in Coconut source)
        responseStatus(  #281 (line in Coconut source)
            mapResponseStatus(  #282 (line in Coconut source)
                const(status404), responseRaw(lambda _, _send: IO.__pure__(()), res)))  #283 (line in Coconut source)
        == status404)  #286 (line in Coconut source)
    assert (  #288 (line in Coconut source)
        ask(  #289 (line in Coconut source)
            lambda _req, respond: respond(  #290 (line in Coconut source)
                responseBuilder(status201, [], (_coconut_op_U3c_U3e)(byteString(b"a"), byteString(b"b")))),  #291 (line in Coconut source)
            "/"  #293 (line in Coconut source)
        ).simpleBody  #294 (line in Coconut source)
        == b"ab")  #295 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses)  #274 (line in Coconut source)


def test_show_request() -> None:  #299 (line in Coconut source)
    shown = show(setPath(defaultRequest, "/a%20b/c?d=e&f"))  #300 (line in Coconut source)
    assert 'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"' in shown, _coconut_assert_msg('\'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"\' in shown', 'shown', shown)  #301 (line in Coconut source)
    assert 'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]' in shown, _coconut_assert_msg('\'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]\' in shown', 'shown', shown)  #302 (line in Coconut source)
    assert "requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown, _coconut_assert_msg('"requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown', 'shown', shown)  #305 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_request)  #299 (line in Coconut source)


def test_basic_middleware() -> None:  #311 (line in Coconut source)
    shout = modifyResponse(_coconut_partial(mapResponseStatus, const(status201)))  #312 (line in Coconut source)
    assert ask(shout(app), "/").simpleStatus == status201  #313 (line in Coconut source)
    assert (  #314 (line in Coconut source)
        ask(ifRequest(lambda req: req.pathInfo == ["x",], shout)(app), "/").simpleStatus  #315 (line in Coconut source)
        == status200)  #316 (line in Coconut source)
    assert (  #318 (line in Coconut source)
        ask(modifyRequest(_coconut_complex_partial(setPath, {1: "/echo"}, 2, ()))(app), "/", body=b"abc").simpleBody  #319 (line in Coconut source)
        == b"abc")  #320 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_middleware)  #311 (line in Coconut source)


@do  #324 (line in Coconut source)
async def _session() -> Session[Unit]:  #325 (line in Coconut source)
    res = await request(setPath(defaultRequest, "/"))  #326 (line in Coconut source)
    await assertStatus(200, res)  #327 (line in Coconut source)
    await assertContentType("text/plain", res)  #328 (line in Coconut source)
    await assertBody(b"Hello!", res)  #329 (line in Coconut source)
    await assertBodyContains(b"ell", res)  #330 (line in Coconut source)
    await assertNoHeader("X-A", res)  #331 (line in Coconut source)
    await assertNoClientCookieExists("no cookie", b"a")  #332 (line in Coconut source)
    cookie = await request(setPath(defaultRequest, "/cookie"))  #333 (line in Coconut source)
    await assertHeader("Set-Cookie", b"a=1; Path=/", cookie)  #334 (line in Coconut source)
    await assertClientCookieExists("cookie", b"a")  #335 (line in Coconut source)
    await assertClientCookieValue("value", b"a", b"1")  #336 (line in Coconut source)
    shown = await request(setPath(defaultRequest, "/show"))  #337 (line in Coconut source)
    await assertBody(b"GET /show  Cookie=a=1", shown)  #338 (line in Coconut source)
    await deleteClientCookie(b"a")  #339 (line in Coconut source)
    again = await request(setPath(defaultRequest, "/show"))  #340 (line in Coconut source)
    return assertBody(b"GET /show ", again)  #341 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_session)  #324 (line in Coconut source)


def test_session() -> None:  #344 (line in Coconut source)
    assert unIO(runSession(_session(), app)) == ()  #345 (line in Coconut source)
    failing = (bind)(request(setPath(defaultRequest, "/")), _coconut_partial(assertStatus, 404))  #346 (line in Coconut source)
    failure = raised(lambda: unIO(runSession(failing, app)))  #347 (line in Coconut source)
    assert "Expected status code 404, but received 200" in str(failure)  #348 (line in Coconut source)


# Headers and forms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_session)  #344 (line in Coconut source)


def test_header() -> None:  #354 (line in Coconut source)
    assert contentLength([(_CI("content-length"), b"12"),]) == Just(12)  #355 (line in Coconut source)
    assert contentLength([(_CI("Content-Length"), b"-1"),]) == nothing  #356 (line in Coconut source)
    assert replaceHeader("A", b"2", [(_CI("a"), b"1"), (_CI("b"), b"1")]) == [  #357 (line in Coconut source)
        (_CI("A"), b"2"), (_CI("b"), b"1")]  #358 (line in Coconut source)
    assert parseQValueList(b"gzip, br;q=0.5, x;q=0, y;q=1.000, z;q=2") == [  #360 (line in Coconut source)
        (b"gzip", Just(1000)),  #361 (line in Coconut source)
        (b"br", Just(500)),  #362 (line in Coconut source)
        (b"x", Just(0)),  #363 (line in Coconut source)
        (b"y", Just(1000)),  #364 (line in Coconut source)
        (b"z", nothing)]  #365 (line in Coconut source)
    assert parseContentType(b'text/html; charset="utf-8"; x=y') == (  #367 (line in Coconut source)
        b"text/html", [(b"charset", b"utf-8"), (b"x", b"y")])  #368 (line in Coconut source)
    assert parseHttpAccept(b"text/*;q=0.5, */*;q=0.5, text/html, text/plain;q=0.5") == [  #370 (line in Coconut source)
        b"text/html", b"text/plain", b"text/*", b"*/*"]  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header)  #354 (line in Coconut source)


_FORM = b"\r\n".join([  #375 (line in Coconut source)
    b"ignored",  #376 (line in Coconut source)
    b"--XX",  #377 (line in Coconut source)
    b'Content-Disposition: form-data; name="a"',  #378 (line in Coconut source)
    b"",  #379 (line in Coconut source)
    b"1\r\n2--X",  #380 (line in Coconut source)
    b"--XX",  #381 (line in Coconut source)
    b'Content-Disposition: form-data; name="f"; filename="f.txt"',  #382 (line in Coconut source)
    b"Content-Type: text/plain",  #383 (line in Coconut source)
    b"",  #384 (line in Coconut source)
    b"contents\r\n",  #385 (line in Coconut source)
    b"--XX",  #386 (line in Coconut source)
    b'content-disposition: form-data; name="g"; filename=""',  #387 (line in Coconut source)
    b"",  #388 (line in Coconut source)
    b"",  #389 (line in Coconut source)
    b"--XX--",  #390 (line in Coconut source)
    b"ignored"])  #391 (line in Coconut source)


@_coconut_tco  #395 (line in Coconut source)
def _form_request(  #395 (line in Coconut source)
    body: bytes,  #396 (line in Coconut source)
    size: int,  #397 (line in Coconut source)
    content_type: str="multipart/form-data; boundary=XX"  #398 (line in Coconut source)
    ) -> Request:  #399 (line in Coconut source)
    _coconut_where_pieces_0 = iter([body[i:i + size] for i in range(0, len(body), size)])  #405 (line in Coconut source)


    return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(_coconut_where_pieces_0, b"")), defaultRequest._replace(  #400 (line in Coconut source)
        requestMethod=b"POST",  #401 (line in Coconut source)
        requestHeaders=[(_CI("Content-Type"), content_type.encode()),],  #402 (line in Coconut source)
        requestBodyLength=ChunkedBody()))  #403 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_request)  #395 (line in Coconut source)


@pytest.mark.parametrize("size", [1, 2, 3, 7, 50, 1000])  #408 (line in Coconut source)
def test_multipart(size: int) -> None:  #409 (line in Coconut source)
    fields, files = unIO(parseRequestBody(lbsBackEnd, _form_request(_FORM, size)))  #410 (line in Coconut source)
    assert fields == [(b"a", b"1\r\n2--X"),]  #411 (line in Coconut source)
    assert files == [  #412 (line in Coconut source)
        (b"f", FileInfo(b"f.txt", b"text/plain", b"contents\r\n")),  #413 (line in Coconut source)
        (b"g", FileInfo(b"", b"application/octet-stream", b""))]  #414 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multipart)  #408 (line in Coconut source)


def test_form_limits() -> None:  #418 (line in Coconut source)
    parse = lambda options, body=_FORM: raised(  #419 (line in Coconut source)
        lambda: unIO(parseRequestBodyEx(options, lbsBackEnd, _form_request(body, 10))))  #420 (line in Coconut source)
    assert (  #422 (line in Coconut source)
        (isinstance)(  #424 (line in Coconut source)
        parse(setMaxRequestParmsSize(3, defaultParseRequestBodyOptions)),  #423 (line in Coconut source)
        MaxParamSizeExceeded))  #424 (line in Coconut source)
    assert (  #426 (line in Coconut source)
        (isinstance)(  #428 (line in Coconut source)
        parse(setMaxRequestNumFiles(1, defaultParseRequestBodyOptions)),  #427 (line in Coconut source)
        MaxFileNumberExceeded))  #428 (line in Coconut source)
    assert (  #430 (line in Coconut source)
        (isinstance)(  #432 (line in Coconut source)
        parse(setMaxRequestFileSize(5, defaultParseRequestBodyOptions)),  #431 (line in Coconut source)
        MaxFileSizeExceeded))  #432 (line in Coconut source)
    long_name = _FORM.replace(b'name="a"', b'name="' + b"a" * 33 + b'"')  #434 (line in Coconut source)
    assert (isinstance)(parse(defaultParseRequestBodyOptions, long_name), ParamNameTooLong)  #435 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_form_limits)  #418 (line in Coconut source)


def test_urlencoded_and_others() -> None:  #438 (line in Coconut source)
    form = _form_request(  #439 (line in Coconut source)
        b"a=1&b=x+y%26", 4, "application/x-www-form-urlencoded; charset=utf-8")  #440 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, form)) == (  #442 (line in Coconut source)
        [(b"a", b"1"), (b"b", b"x y&")], [])  #443 (line in Coconut source)
    assert (  #445 (line in Coconut source)
        unIO(parseRequestBody(lbsBackEnd, _form_request(b"{}", 4, "application/json")))  #446 (line in Coconut source)
        == ([], []))  #447 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urlencoded_and_others)  #438 (line in Coconut source)


def test_temp_files() -> None:  #451 (line in Coconut source)
    @_coconut_tco  #452 (line in Coconut source)
    def use(state: T.Any) -> IO[(_coconut.typing.Tuple[str, bytes])]:  #452 (line in Coconut source)
        parsed = parseRequestBody(_coconut_partial(tempFileBackEnd, state), _form_request(_FORM, 10))  #453 (line in Coconut source)
        @_coconut_tco  #454 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #454 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #454 (line in Coconut source)
            if TYPE_CHECKING:  #454 (line in Coconut source)
                _coconut_match_set_name_files = _coconut_sentinel  #454 (line in Coconut source)
                files = _coconut_sentinel  #454 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #455 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #454 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #454 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, files))', _coconut_match_args, _coconut_match_kwargs)  #454 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #454 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #454 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, files))', _coconut_match_args, _coconut_match_kwargs)  #454 (line in Coconut source)
            _coconut_match_set_name_files = _coconut_match_temp_0[1]  #454 (line in Coconut source)
            if _coconut_match_kwargs:  #454 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, files))', _coconut_match_args, _coconut_match_kwargs)  #454 (line in Coconut source)
            files = _coconut_match_set_name_files  #454 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #454 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, files))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #454 (line in Coconut source)
            return _coconut_tail_call_of(IO)(  #455 (line in Coconut source)
                    lambda: (files[0][1].fileContent, _read(files[0][1].fileContent)))  #456 (line in Coconut source)

        return _coconut_tail_call_of((bind))(parsed, (_coconut_lambda_0))  #454 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, lambda: {"T": lambda: T, "IO": lambda: IO, "_coconut": lambda: _coconut, "str": lambda: str, "bytes": lambda: bytes})  #452 (line in Coconut source)


    path, contents = unIO(runResourceT(withInternalState(use)))  #460 (line in Coconut source)
    assert contents == b"contents\r\n", _coconut_assert_msg('contents == b"contents\\r\\n"', 'contents', contents)  #461 (line in Coconut source)
    assert (isinstance)(raised(lambda: _read(path)), FileNotFoundError)  #462 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temp_files)  #451 (line in Coconut source)


def _read(path: str) -> bytes:  #465 (line in Coconut source)
    with open(path, "rb") as f:  #466 (line in Coconut source)
        return f.read()  #467 (line in Coconut source)


# Middleware:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #465 (line in Coconut source)


def test_headers_middleware() -> None:  #473 (line in Coconut source)
    added = addHeaders([("X-Frame-Options", "DENY"),])(app)  #474 (line in Coconut source)
    assert header("x-frame-options", ask(added, "/")) == b"DENY"  #475 (line in Coconut source)
    assert (  #476 (line in Coconut source)
        header(  #477 (line in Coconut source)
            "x-frame-options",  #478 (line in Coconut source)
            ask(modifyResponse(stripHeader("X-Frame-Options"))(added), "/"))  #479 (line in Coconut source)
        is None)  #481 (line in Coconut source)
    head = ask(autohead(app), "/", "HEAD")  #483 (line in Coconut source)
    assert (head.simpleBody, header("Content-Type", head)) == (b"", b"text/plain")  #484 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_headers_middleware)  #473 (line in Coconut source)


def test_overrides() -> None:  #487 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "POST").simpleBody.startswith(  #488 (line in Coconut source)
        b"PUT /show")  #489 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "GET").simpleBody.startswith(  #491 (line in Coconut source)
        b"GET /show")  #492 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #494 (line in Coconut source)
    assert ask(  #495 (line in Coconut source)
        methodOverridePost(app), "/show", "POST", form, b"_method=DELETE&a=b"  #496 (line in Coconut source)
        ).simpleBody.startswith(b"DELETE")  #497 (line in Coconut source)
    assert (  #498 (line in Coconut source)
        ask(  #499 (line in Coconut source)
            methodOverridePost(app), "/echo", "POST", form, b"_method=DELETE&a=b"  #500 (line in Coconut source)
        ).simpleBody  #501 (line in Coconut source)
        == b"_method=DELETE&a=b")  #502 (line in Coconut source)
    assert (  #504 (line in Coconut source)
        b"Accept=text/x"  #505 (line in Coconut source)
        in ask(  #506 (line in Coconut source)
            acceptOverride(app), "/show?_accept=text/x", headers=[("Accept", "a/b"),]  #507 (line in Coconut source)
        ).simpleBody)  #508 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overrides)  #487 (line in Coconut source)


def test_redirects() -> None:  #512 (line in Coconut source)
    res = ask(forceSSL(app), "/a?b=c", headers=[("Host", "example.com"),])  #513 (line in Coconut source)
    assert (res.simpleStatus.statusCode, header("Location", res)) == (  #514 (line in Coconut source)
        301, b"https://example.com/a?b=c")  #515 (line in Coconut source)
    assert (  #517 (line in Coconut source)
        ask(  #518 (line in Coconut source)
            forceSSL(app),  #519 (line in Coconut source)
            "/",  #520 (line in Coconut source)
            headers=[("Host", "example.com"), ("X-Forwarded-Proto", "https")]  #521 (line in Coconut source)
        ).simpleBody  #522 (line in Coconut source)
        == b"Hello!")  #523 (line in Coconut source)
    www = redirectWWW("https://example.com/", app)  #525 (line in Coconut source)
    assert (  #526 (line in Coconut source)
        header("Location", ask(www, "/", headers=[("Host", "www.example.com"),]))  #527 (line in Coconut source)
        == b"https://example.com/")  #528 (line in Coconut source)
    assert ask(www, "/", headers=[("Host", "example.com"),]).simpleBody == b"Hello!"  #530 (line in Coconut source)
    clean = cleanPath(  #531 (line in Coconut source)
        lambda path: Left(b"/clean") if path == ["dirty",] else Right(path),  #532 (line in Coconut source)
        b"http://a",  #533 (line in Coconut source)
        const(app))  #534 (line in Coconut source)
    assert header("Location", ask(clean, "/dirty?x=y")) == b"http://a/clean?x=y"  #536 (line in Coconut source)
    assert ask(clean, "/").simpleBody == b"Hello!"  #537 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #512 (line in Coconut source)


def test_routing_middleware() -> None:  #540 (line in Coconut source)
    assert ask(healthCheck(app), "/_healthz").simpleBody == b"-"  #541 (line in Coconut source)
    urls = mapUrls((_coconut_op_U3c_U7c_U3e)(mount("api", app), mount("a", mountRoot(app))))  #542 (line in Coconut source)
    assert ask(urls, "/api/show").simpleBody == b"GET /show "  #543 (line in Coconut source)
    assert ([  #544 (line in Coconut source)
            ask(urls, path).simpleStatus.statusCode  #546 (line in Coconut source)
            for path in ["/a", "/api/", "/nope", "/"]]  #547 (line in Coconut source)
        == [200, 404, 404, 404])  #549 (line in Coconut source)
    hosts = vhost(  #551 (line in Coconut source)
        [(lambda req: req.requestHeaderHost == Just(b"a.com"), app),],  #552 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [], b"other")))  #553 (line in Coconut source)
    assert [ask(hosts, "/", headers=[("Host", host),]).simpleBody for host in ["a.com", "b.com"]] == [  #555 (line in Coconut source)
        b"Hello!", b"other"]  #556 (line in Coconut source)
    rewritten = rewritePureWithQueries(  #558 (line in Coconut source)
        lambda paths, _headers: (["show", *paths[0][1:]][:1], paths[1])  #559 (line in Coconut source)
        )(app)  #560 (line in Coconut source)
    assert ask(rewritten, "/old?a=b").simpleBody == b"GET /show ?a=b"  #561 (line in Coconut source)
    assert ask(rewriteRoot("show")(app), "/").simpleBody == b"GET /show "  #562 (line in Coconut source)
    selection = (_coconut_op_U3c_U3e)(selectMiddlewareOnRawPathInfo(b"/", addHeaders([("X", "1"),])), selectMiddlewareOn(  #563 (line in Coconut source)
        const(True), addHeaders([("X", "2"),])))  #564 (line in Coconut source)
    assert ([  #566 (line in Coconut source)
            header("X", ask(selectMiddleware(selection)(app), path))  #568 (line in Coconut source)
            for path in ["/", "/show"]]  #569 (line in Coconut source)
        == [b"1", b"2"])  #571 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routing_middleware)  #540 (line in Coconut source)


def test_real_ip() -> None:  #575 (line in Coconut source)
    remote = lambda req, respond: respond(  #576 (line in Coconut source)
        responseLBS(status200, [], req.remoteHost.host.encode()))  #577 (line in Coconut source)
    from_proxy = modifyRequest(  #579 (line in Coconut source)
        lambda req: req._replace(remoteHost=req.remoteHost._replace(host="127.0.0.1")))  #580 (line in Coconut source)
    forwarded = [("X-Forwarded-For", "6.6.6.6, 1.2.3.4, 10.0.0.1"),]  #582 (line in Coconut source)
    assert (  #583 (line in Coconut source)
        ask(from_proxy(realIp(remote)), "/", headers=forwarded).simpleBody == b"1.2.3.4")  #584 (line in Coconut source)
    from_elsewhere = modifyRequest(  #586 (line in Coconut source)
        lambda req: req._replace(remoteHost=req.remoteHost._replace(host="9.9.9.9")))  #587 (line in Coconut source)
    assert (  #589 (line in Coconut source)
        ask(from_elsewhere(realIp(remote)), "/", headers=forwarded).simpleBody  #590 (line in Coconut source)
        == b"9.9.9.9")  #591 (line in Coconut source)
    local = Local.local(responseLBS(status404, [], b""))  #593 (line in Coconut source)
    assert ask(from_proxy(local(app)), "/").simpleBody == b"Hello!"  #594 (line in Coconut source)
    assert ask(from_elsewhere(local(app)), "/").simpleStatus == status404  #595 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_real_ip)  #575 (line in Coconut source)


def test_basic_auth() -> None:  #598 (line in Coconut source)
    protected = basicAuth(  #599 (line in Coconut source)
        lambda user, password: IO.__pure__((user, password) == (b"ann", b"s:cret")), "Realm"  #600 (line in Coconut source)
        )(app)  #601 (line in Coconut source)
    refused = ask(protected, "/")  #602 (line in Coconut source)
    assert (refused.simpleStatus.statusCode, header("WWW-Authenticate", refused)) == (  #603 (line in Coconut source)
        401, b'Basic realm="Realm"')  #604 (line in Coconut source)
    assert (  #606 (line in Coconut source)
        ask(  #607 (line in Coconut source)
            protected, "/", headers=[("Authorization", "Basic YW5uOnM6Y3JldA=="),]  #608 (line in Coconut source)
        ).simpleBody  #609 (line in Coconut source)
        == b"Hello!")  #610 (line in Coconut source)
    assert (  #612 (line in Coconut source)
        ask(  #613 (line in Coconut source)
            protected, "/", headers=[("Authorization", "Basic YW5uOng="),]  #614 (line in Coconut source)
        ).simpleStatus.statusCode  #615 (line in Coconut source)
        == 401)  #616 (line in Coconut source)
    assert extractBasicAuth(b"basic YW5uOnM6Y3JldA==") == Just((b"ann", b"s:cret"))  #618 (line in Coconut source)
    assert extractBasicAuth(b"Bearer abc") == nothing  #619 (line in Coconut source)
    assert extractBearerAuth(b"Bearer abc") == Just(b"abc")  #620 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_auth)  #598 (line in Coconut source)


def test_gzip(tmp_path: T.Any) -> None:  #623 (line in Coconut source)
    accepts = [("Accept-Encoding", "deflate, gzip"),]  #624 (line in Coconut source)
    zipped = Gzip.gzip(defaultGzipSettings)(app)  #625 (line in Coconut source)
    res = ask(zipped, "/long", headers=accepts)  #626 (line in Coconut source)
    assert (header("Content-Encoding", res), header("Vary", res)) == (  #627 (line in Coconut source)
        b"gzip", b"Accept-Encoding")  #628 (line in Coconut source)
    assert gzip.decompress(res.simpleBody) == b"long " * 1000  #630 (line in Coconut source)
    assert (  #631 (line in Coconut source)
        gzip.decompress(ask(zipped, "/stream", headers=accepts).simpleBody)  #632 (line in Coconut source)
        == b"0,1,2,3,4,")  #633 (line in Coconut source)
    untouched = [  #635 (line in Coconut source)
        ask(zipped, "/long"),  #636 (line in Coconut source)
        ask(zipped, "/", headers=accepts),  #637 (line in Coconut source)
        ask(zipped, "/long", headers=[("Accept-Encoding", "gzip;q=0"),])]  #638 (line in Coconut source)
    assert [header("Content-Encoding", res) for res in untouched] == [None,] * 3  #640 (line in Coconut source)
    assert header("Vary", untouched[0]) == b"Accept-Encoding"  #641 (line in Coconut source)
    page = tmp_path / "page.html"  #642 (line in Coconut source)
    page.write_bytes(b"page " * 1000)  #643 (line in Coconut source)
    files = lambda _req, respond: respond(  #644 (line in Coconut source)
        responseFile(status200, [("Content-Type", "text/html"),], str(page)))  #645 (line in Coconut source)
    serve = lambda how: ask(  #647 (line in Coconut source)
        Gzip.gzip(GzipSettings(gzipFiles=how))(files), "/", headers=accepts)  #648 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipIgnore())) is None  #650 (line in Coconut source)
    cache = tmp_path / "cache"  #651 (line in Coconut source)
    results = [  #652 (line in Coconut source)
        serve(GzipCompress()),  #653 (line in Coconut source)
        serve(GzipCacheFolder(str(cache))),  #654 (line in Coconut source)
        serve(GzipCacheFolder(str(cache)))]  #655 (line in Coconut source)
    assert [gzip.decompress(res.simpleBody) for res in results] == [b"page " * 1000,] * 3  #657 (line in Coconut source)
    assert len(list(cache.iterdir())) == 1  #658 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipPreCompressed(GzipIgnore()))) is None  #659 (line in Coconut source)
    (tmp_path / "page.html.gz").write_bytes(gzip.compress(b"made before"))  #660 (line in Coconut source)
    assert (  #661 (line in Coconut source)
        gzip.decompress(serve(GzipPreCompressed(GzipIgnore())).simpleBody)  #662 (line in Coconut source)
        == b"made before")  #663 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gzip)  #623 (line in Coconut source)


def test_static(tmp_path: T.Any) -> None:  #667 (line in Coconut source)
    root = tmp_path / "root"  #668 (line in Coconut source)
    root.mkdir()  #669 (line in Coconut source)
    (root / "a.css").write_text("css")  #670 (line in Coconut source)
    (root / "b.exe").write_text("exe")  #671 (line in Coconut source)
    (root / "index.html").write_text("index")  #672 (line in Coconut source)
    (tmp_path / "secret.css").write_text("secret")  #673 (line in Coconut source)
    served = staticPolicy((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(  #674 (line in Coconut source)
        noDots(), ((_coconut_op_U3c_U7c_U3e)(  #675 (line in Coconut source)
        hasSuffix(".css"), only([("", "index.html"),])))),  #676 (line in Coconut source)
        addBase(str(root)))  #677 (line in Coconut source)
        )(app)  #678 (line in Coconut source)
    css = ask(served, "/a.css")  #679 (line in Coconut source)
    assert (css.simpleBody, header("Content-Type", css)) == (  #680 (line in Coconut source)
        b"css", b"text/css; charset=utf-8")  #681 (line in Coconut source)
    assert ask(served, "/").simpleBody == b"index"  #683 (line in Coconut source)
    missing = [  #684 (line in Coconut source)
        "/b.exe",  #685 (line in Coconut source)
        "/../secret.css",  #686 (line in Coconut source)
        "/%2e%2e/secret.css",  #687 (line in Coconut source)
        "/..%2fsecret.css",  #688 (line in Coconut source)
        "//etc/a.css",  #689 (line in Coconut source)
        "/a.css%00.css",  #690 (line in Coconut source)
        "/nope.css"]  #691 (line in Coconut source)
    assert [ask(served, path).simpleBody for path in missing] == [b"What?",] * len(  #693 (line in Coconut source)
        missing)  #694 (line in Coconut source)
    assert ask(served, "/a.css", "POST").simpleBody == b"What?"  #696 (line in Coconut source)
    streamed = ask(streamFile(served), "/a.css")  #697 (line in Coconut source)
    assert (streamed.simpleBody, header("Content-Length", streamed)) == (b"css", b"3")  #698 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #667 (line in Coconut source)


def test_cors() -> None:  #701 (line in Coconut source)
    assert (  #702 (line in Coconut source)
        header(  #703 (line in Coconut source)
            "Access-Control-Allow-Origin",  #704 (line in Coconut source)
            ask(simpleCors(app), "/", headers=[("Origin", "http://a"),]))  #705 (line in Coconut source)
        == b"*")  #707 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/")) is None  #709 (line in Coconut source)
    chosen = cors(const(Just(simpleCorsResourcePolicy._replace(  #710 (line in Coconut source)
        corsOrigins=Just(([b"http://a",], True)),  #711 (line in Coconut source)
        corsMethods=[b"PUT",],  #712 (line in Coconut source)
        corsRequestHeaders=["X-Token",],  #713 (line in Coconut source)
        corsExposedHeaders=Just(["X-Total",]),  #714 (line in Coconut source)
        corsMaxAge=Just(60),  #715 (line in Coconut source)
        corsVaryOrigin=True  #716 (line in Coconut source)
        ))))(app)  #717 (line in Coconut source)
    res = ask(chosen, "/", headers=[("Origin", "http://a"),])  #718 (line in Coconut source)
    assert [header(name, res) for name in [  #719 (line in Coconut source)
        "Access-Control-Allow-Origin",  #720 (line in Coconut source)
        "Access-Control-Allow-Credentials",  #721 (line in Coconut source)
        "Vary",  #722 (line in Coconut source)
        "Access-Control-Expose-Headers"  #723 (line in Coconut source)
        ]] == [b"http://a", b"true", b"Origin", b"X-Total"]  #724 (line in Coconut source)
    assert (  #725 (line in Coconut source)
        ask(chosen, "/", headers=[("Origin", "http://b"),]).simpleBody  #726 (line in Coconut source)
        == b"Unsupported origin: http://b")  #727 (line in Coconut source)
    preflight = lambda method, asked: ask(chosen, "/", "OPTIONS", [  #729 (line in Coconut source)
        ("Origin", "http://a"),  #730 (line in Coconut source)
        ("Access-Control-Request-Method", method),  #731 (line in Coconut source)
        ("Access-Control-Request-Headers", asked)])  #732 (line in Coconut source)
    ok = preflight("PUT", "x-token, accept")  #734 (line in Coconut source)
    assert (ok.simpleStatus, header("Access-Control-Allow-Methods", ok), header("Access-Control-Max-Age", ok)) == (  #735 (line in Coconut source)
        status200, b"PUT, GET, HEAD, POST", b"60")  #736 (line in Coconut source)
    assert [preflight(*args).simpleStatus.statusCode for args in [("DELETE", "accept"), ("PUT", "x-other")]] == [  #738 (line in Coconut source)
        400, 400]  #739 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cors)  #701 (line in Coconut source)


def test_size_limit() -> None:  #743 (line in Coconut source)
    limited = requestSizeLimitMiddleware(  #744 (line in Coconut source)
        setMaxLengthForRequest(  #745 (line in Coconut source)
            const(IO.__pure__(Just(10))), defaultRequestSizeLimitSettings)  #746 (line in Coconut source)
        )(app)  #748 (line in Coconut source)
    assert ask(limited, "/echo", body=b"a" * 10).simpleBody == b"a" * 10  #749 (line in Coconut source)
    over = ask(limited, "/echo", body=b"a" * 11)  #750 (line in Coconut source)
    assert (over.simpleStatus.statusCode, over.simpleBody[:15]) == (  #751 (line in Coconut source)
        413, b"Request body to")  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_size_limit)  #743 (line in Coconut source)


def test_timeout() -> None:  #756 (line in Coconut source)
    slow = lambda _req, respond: (bind)(threadDelay(5 * 10**6),  #757 (line in Coconut source)
        (lambda _: respond(responseLBS(status200, [], b""))))  #758 (line in Coconut source)
    assert (  #760 (line in Coconut source)
        ask(  #761 (line in Coconut source)
            Timeout.timeoutAs(responseLBS(status404, [], b"late"), 0)(slow), "/"  #762 (line in Coconut source)
        ).simpleBody  #763 (line in Coconut source)
        == b"late")  #764 (line in Coconut source)
    assert ask(Timeout.timeout(5)(app), "/").simpleBody == b"Hello!"  #766 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #756 (line in Coconut source)


def _logged(output_format: T.Any, path: str, **kwargs: T.Any) -> str:  #769 (line in Coconut source)
    lines: T.List[str] = []  #770 (line in Coconut source)
    settings = RequestLoggerSettings(  #771 (line in Coconut source)
        output_format,  #772 (line in Coconut source)
        destination=Callback_(  #773 (line in Coconut source)
            lambda line: IO(lambda: ident((), side_effect=lambda _: lines.append(line)))))  #774 (line in Coconut source)
    ask(unIO(mkRequestLogger(settings))(app), path, **kwargs)  #777 (line in Coconut source)
    return "".join(lines)  #778 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #769 (line in Coconut source)


def test_request_logger() -> None:  #781 (line in Coconut source)
    apache = _logged(  #782 (line in Coconut source)
        Apache(FromHeader()),  #783 (line in Coconut source)
        "/?a=b",  #784 (line in Coconut source)
        headers=[("X-Real-IP", "1.2.3.4"), ("Referer", "r"), ("User-Agent", "u")])  #785 (line in Coconut source)
    assert apache.startswith("1.2.3.4 - - [")  #787 (line in Coconut source)
    assert apache.endswith('] "GET / HTTP/1.0" 200 - "r" "u"\n')  #788 (line in Coconut source)
    custom = CustomOutputFormat(  #789 (line in Coconut source)
        lambda _date, req, status, size: f"{req.rawPathInfo.decode()} {status.statusCode} {show(size)}")  #790 (line in Coconut source)
    assert _logged(custom, "/nope") == "/nope 404 Nothing"  #792 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #793 (line in Coconut source)
    hiding = DetailedSettings(  #794 (line in Coconut source)
        useColors=False,  #795 (line in Coconut source)
        mModifyParams=Just(lambda param: nothing if param[0] == b"password" else Just(param)))  #796 (line in Coconut source)
    detailed = _logged(  #798 (line in Coconut source)
        DetailedWithSettings(hiding),  #799 (line in Coconut source)
        "/echo",  #800 (line in Coconut source)
        method="POST",  #801 (line in Coconut source)
        headers=form,  #802 (line in Coconut source)
        body=b"a=1&password=hunter2")  #803 (line in Coconut source)
    assert detailed.startswith(  #805 (line in Coconut source)
        'POST /echo\n  Params: [("a","1")]\n  Accept: \n  Status: 200 OK 0.')  #806 (line in Coconut source)
    assert "hunter2" not in detailed, _coconut_assert_msg('"hunter2" not in detailed', 'detailed', detailed)  #808 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_request_logger)  #781 (line in Coconut source)


def test_static_caching(tmp_path: T.Any) -> None:  #811 (line in Coconut source)
    path = tmp_path / "a.css"  #812 (line in Coconut source)
    path.write_text("css")  #813 (line in Coconut source)
    caching = Static.Options(unIO(Static.initCaching(Static.PublicStaticCaching())))  #814 (line in Coconut source)
    served = Static.staticPolicyWithOptions(caching, addBase(str(tmp_path)))(app)  #815 (line in Coconut source)
    first = ask(served, "/a.css")  #816 (line in Coconut source)
    tag, modified = [  #817 (line in Coconut source)
        ((b"" if (__coconut_none_coalesce_0__ := header(name, first)) is None else __coconut_none_coalesce_0__)).decode() for name in ["ETag", "Last-Modified"]]  #818 (line in Coconut source)
    assert (first.simpleBody, header("Cache-Control", first)) == (  #820 (line in Coconut source)
        b"css", b"no-transform,public,max-age=300,s-maxage=900")  #821 (line in Coconut source)
    codes = (lambda: [ask(served, "/a.css", headers=[given,]).simpleStatus.statusCode for given in [  #823 (line in Coconut source)
        ("If-None-Match", tag),  #824 (line in Coconut source)
        ("If-None-Match", f'"other", W/{tag}'),  #825 (line in Coconut source)
        ("If-None-Match", '"other"'),  #826 (line in Coconut source)
        ("If-Modified-Since", modified)]])  #827 (line in Coconut source)
    assert codes() == [304, 304, 200, 304]  #829 (line in Coconut source)
    path.write_text("changed")  #830 (line in Coconut source)
    assert codes()[:3] == [200, 200, 200]  #831 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static_caching)  #811 (line in Coconut source)


def test_approot() -> None:  #834 (line in Coconut source)
    show_root = lambda req, respond: respond(responseLBS(status200, [], getApproot(req)))  #835 (line in Coconut source)
    host = [("Host", "example.com"),]  #836 (line in Coconut source)
    assert (  #837 (line in Coconut source)
        ask(hardcoded(b"https://a")(show_root), "/", headers=host).simpleBody  #838 (line in Coconut source)
        == b"https://a")  #839 (line in Coconut source)
    assert (  #841 (line in Coconut source)
        ask(fromRequest(show_root), "/", headers=host).simpleBody  #842 (line in Coconut source)
        == b"http://example.com")  #843 (line in Coconut source)
    assert (  #845 (line in Coconut source)
        ask(  #846 (line in Coconut source)
            unIO(envFallbackNamed("NOT_SET_APPROOT"))(show_root), "/", headers=host  #847 (line in Coconut source)
        ).simpleBody  #848 (line in Coconut source)
        == b"http://example.com")  #849 (line in Coconut source)
    assert (isinstance)(raised(lambda: ask(show_root, "/")), ApprootMiddlewareNotSetup)  #851 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_approot)  #834 (line in Coconut source)


def test_combine_headers() -> None:  #854 (line in Coconut source)
    several = [  #855 (line in Coconut source)
        ("Accept", "a/b, "),  #856 (line in Coconut source)
        ("X-A", "1"),  #857 (line in Coconut source)
        ("Vary", "Origin"),  #858 (line in Coconut source)
        ("Accept", "c/d"),  #859 (line in Coconut source)
        ("X-A", "2"),  #860 (line in Coconut source)
        ("Vary", "*")]  #861 (line in Coconut source)
    combined = ask(combineHeaders(defaultCombineSettings)(app), "/show", headers=several)  #863 (line in Coconut source)
    assert combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2", _coconut_assert_msg('combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2"', 'combined.simpleBody', combined.simpleBody)  #864 (line in Coconut source)
    settings = (  #865 (line in Coconut source)
        (_coconut_partial(setResponseHeaders, True)))(  #866 (line in Coconut source)
        (setRequestHeaders)(False, (setHeader)("X-A", regular, (removeHeader)("Vary", defaultCombineSettings))))  #865 (line in Coconut source)
    answer = lambda _req, respond: respond(responseLBS(status200, several, b""))  #868 (line in Coconut source)
    assert ask(combineHeaders(settings)(answer), "/").simpleHeaders == [  #869 (line in Coconut source)
        (_CI("Accept"), b"a/b, c/d"),  #870 (line in Coconut source)
        (_CI("Vary"), b"Origin"),  #871 (line in Coconut source)
        (_CI("Vary"), b"*"),  #872 (line in Coconut source)
        (_CI("X-A"), b"1, 2")]  #873 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combine_headers)  #854 (line in Coconut source)


def test_jsonp() -> None:  #877 (line in Coconut source)
    answer = lambda _req, respond: respond(  #878 (line in Coconut source)
        responseLBS(  #879 (line in Coconut source)
            status200,  #880 (line in Coconut source)
            [("Content-Type", "application/json"), ("Content-Length", "2")],  #881 (line in Coconut source)
            b"{}"))  #882 (line in Coconut source)
    accepts = [("Accept", "text/javascript"),]  #885 (line in Coconut source)
    called = ask(jsonp(answer), "/?callback=a.f", headers=accepts)  #886 (line in Coconut source)
    assert (called.simpleBody, called.simpleHeaders) == (  #887 (line in Coconut source)
        b"a.f({})", [(_CI("Content-Type"), b"text/javascript"),])  #888 (line in Coconut source)
    unchanged = [  #890 (line in Coconut source)
        ask(jsonp(answer), "/?callback=f"),  #891 (line in Coconut source)
        ask(jsonp(answer), "/?callback=alert(1)//", headers=accepts)]  #892 (line in Coconut source)
    assert [res.simpleBody for res in unchanged] == [b"{}",] * 2  #894 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jsonp)  #877 (line in Coconut source)


def test_validate_headers() -> None:  #897 (line in Coconut source)
    check = lambda name, value: ask(validateHeadersMiddleware(defaultValidateHeadersSettings)(  #898 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [(name, value),], b"fine")))  #899 (line in Coconut source)
        , "/").simpleBody  #900 (line in Coconut source)
    assert check("X-A", "a\tb \xe9") == b"fine"  #901 (line in Coconut source)
    reasons = [  #902 (line in Coconut source)
        check(*header).split(b"\n")[1]  #903 (line in Coconut source)
        for header in [("X A", "b"), ("X-A", "b\n"), ("X-A", "b "), ("X(A", "b")]]  #904 (line in Coconut source)
    assert reasons == [  #906 (line in Coconut source)
        b"In header 'X A' with value 'b': Name contains invalid octet 0x20",  #907 (line in Coconut source)
        b"In header 'X-A' with value 'b",  #908 (line in Coconut source)
        b"In header 'X-A' with value 'b ': Value contains trailing whitespace.",  #909 (line in Coconut source)
        b"In header 'X(A' with value 'b': Name contains invalid octet '(' (0x28)"]  #910 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validate_headers)  #897 (line in Coconut source)


def test_json_logger() -> None:  #914 (line in Coconut source)
    line = _logged(  #915 (line in Coconut source)
        CustomOutputFormatWithDetailsAndHeaders(formatAsJSONWithHeaders),  #916 (line in Coconut source)
        "/nope?a=b&c",  #917 (line in Coconut source)
        headers=[("Cookie", "secret"),])  #918 (line in Coconut source)
    logged = json.loads(line)  #920 (line in Coconut source)
    assert logged["response"] == {  #921 (line in Coconut source)
        "status": 404, "size": None, "body": "What?", "headers": []}  #922 (line in Coconut source)
    sent = logged["request"]  #924 (line in Coconut source)
    assert [sent[key] for key in ["method", "path", "queryString", "size", "httpVersion", "headers"]] == [  #925 (line in Coconut source)
        "GET", "/nope", [["a", "b"], ["c", None]], 0, "1.0", [["Cookie", "-RDCT-"],]]  #926 (line in Coconut source)
    assert (  #928 (line in Coconut source)
        json.loads(_logged(CustomOutputFormatWithDetails(formatAsJSON), "/long"))[  #929 (line in Coconut source)
            "response"  #930 (line in Coconut source)
        ]["body"]  #931 (line in Coconut source)
        is None)  #932 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_logger)  #914 (line in Coconut source)


def test_vault() -> None:  #936 (line in Coconut source)
    key, other = unIO(newKey()), unIO(newKey())  #937 (line in Coconut source)
    vault = Vault.insert(key, 1, Vault.empty)  #938 (line in Coconut source)
    assert [Vault.lookup(k, vault) for k in [key, other]] == [Just(1), nothing]  #939 (line in Coconut source)
    assert Vault.lookup(key, Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, vault)) == Just(2)  #940 (line in Coconut source)
    assert (  #941 (line in Coconut source)
        Vault.delete(key, vault) == Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, Vault.empty) == Vault.empty)  #942 (line in Coconut source)
    assert (  #944 (line in Coconut source)
        Vault.lookup(key, Vault.union_(vault, Vault.insert(key, 3, Vault.empty)))  #945 (line in Coconut source)
        == Just(1))  #946 (line in Coconut source)
    locker = Vault.lock(key, "x")  #948 (line in Coconut source)
    assert (Vault.unlock(key, locker), Vault.unlock(other, locker)) == (  #949 (line in Coconut source)
        Just("x"), nothing)  #950 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vault)  #936 (line in Coconut source)


def test_event_source() -> None:  #957 (line in Coconut source)
    chan = unIO(newChan)  #958 (line in Coconut source)
    events = [  #959 (line in Coconut source)
        ServerEvent_(Just(b"tick"), Just(b"1"), [b"one\ntwo",]),  #960 (line in Coconut source)
        CommentEvent(b"hi"),  #961 (line in Coconut source)
        RetryEvent(500),  #962 (line in Coconut source)
        CloseEvent()]  #963 (line in Coconut source)
# (it gets what's written once it's started)
    unIO(forkIO((bind)(threadDelay(50000), (lambda _: mapM_(_coconut_partial(writeChan, chan), events)))))  #966 (line in Coconut source)
    res = ask(eventSourceAppChan(chan), "/")  #967 (line in Coconut source)
    assert res.simpleBody == b"event:tick\nid:1\ndata:one\ndata:two\n\n:hi\n\nretry:500\n\n", _coconut_assert_msg('res.simpleBody == b"event:tick\\nid:1\\ndata:one\\ndata:two\\n\\n:hi\\n\\nretry:500\\n\\n"', 'res.simpleBody', res.simpleBody)  #968 (line in Coconut source)
    assert header("Content-Type", res) == b"text/event-stream"  #971 (line in Coconut source)


# Warp:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_event_source)  #957 (line in Coconut source)


def _talk(port: int, *sent: bytes) -> bytes:  #977 (line in Coconut source)
    """Everything that the server says until it closes the connection."""  #978 (line in Coconut source)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #979 (line in Coconut source)
        (  #980 (line in Coconut source)
            (consume)(  #983 (line in Coconut source)
            (map)(sock.sendall, sent)))  #982 (line in Coconut source)
        return b"".join(iter(lambda: sock.recv(65536), b""))  #985 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_talk)  #977 (line in Coconut source)


@_coconut_tco  #988 (line in Coconut source)
def _to_warp(  #988 (line in Coconut source)
    *sent: bytes,  #989 (line in Coconut source)
    settings: T.Any=defaultSettings,  #990 (line in Coconut source)
    served: T.Any=app  #991 (line in Coconut source)
    ) -> bytes:  #992 (line in Coconut source)
    return _coconut_tail_call_of((unIO))(  #993 (line in Coconut source)
        withApplicationSettings(  #994 (line in Coconut source)
            settings, IO.__pure__(served), lambda port: IO(lambda: _talk(port, *sent))))  #995 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_warp)  #988 (line in Coconut source)


_quiet = setOnException(lambda _req, _exc: IO.__pure__(()), defaultSettings)  #1001 (line in Coconut source)


def test_warp_keep_alive() -> None:  #1004 (line in Coconut source)
    answers = _to_warp(  #1005 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n",  #1006 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nContent-Length: 3\r\n\r\nabc",  #1007 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nTransfer-Encoding: chunked\r\n\r\n3;x=y\r\ndef\r\n1\r\ng\r\n0\r\nTrailer: 1\r\n\r\n",  #1008 (line in Coconut source)
        b"POST /ignore HTTP/1.1\r\nHost: a\r\nContent-Length: 5\r\n\r\nabcde",  #1010 (line in Coconut source)
        b"HEAD /long HTTP/1.1\r\nHost: a\r\n\r\n",  #1011 (line in Coconut source)
        b"GET /stream HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n",  #1012 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n")  #1013 (line in Coconut source)
    heads = [piece.split(b"\r\n\r\n")[:2] for piece in answers.split(b"HTTP/1.1 ")[1:]]  #1015 (line in Coconut source)
    assert [head.split(b"\r\n")[0] for head, _body in heads] == [b"200 OK",] * 6  #1016 (line in Coconut source)
    assert [body for _head, body in heads] == [  #1017 (line in Coconut source)
        b"Hello!",  #1018 (line in Coconut source)
        b"abc",  #1019 (line in Coconut source)
        b"defg",  #1020 (line in Coconut source)
        b"ignored",  #1021 (line in Coconut source)
        b"",  #1022 (line in Coconut source)
        b"2\r\n0,\r\n2\r\n1,\r\n2\r\n2,\r\n2\r\n3,\r\n2\r\n4,\r\n0"]  #1023 (line in Coconut source)
    assert b"Content-Length: 5000" in heads[4][0], _coconut_assert_msg('b"Content-Length: 5000" in heads[4][0]', 'heads[4][0]', heads[4][0])  #1025 (line in Coconut source)
    assert b"Server: Warp/" in heads[0][0] and b"Date: " in heads[0][0]  #1026 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_keep_alive)  #1004 (line in Coconut source)


def test_warp_http10() -> None:  #1029 (line in Coconut source)
    old = _to_warp(b"GET /stream HTTP/1.0\r\n\r\n")  #1030 (line in Coconut source)
    assert old.startswith(b"HTTP/1.0 200 OK\r\n") and old.endswith(b"\r\n\r\n0,1,2,3,4,")  #1031 (line in Coconut source)
    kept = _to_warp(  #1032 (line in Coconut source)
        b"GET / HTTP/1.0\r\nConnection: keep-alive\r\n\r\n", b"GET / HTTP/1.0\r\n\r\n")  #1033 (line in Coconut source)
    assert kept.count(b"Hello!") == 2 and b"Connection: keep-alive" in kept  #1035 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_http10)  #1029 (line in Coconut source)


@pytest.mark.parametrize("sent, code", [  #1038 (line in Coconut source)
    (b"nonsense\r\n\r\n", 400),  #1039 (line in Coconut source)
    (b"GET / HTTP/2.0\r\n\r\n", 400),  #1040 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nbad header\r\n\r\n", 400),  #1041 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nHost : a\r\n\r\n", 400), (  #1042 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n",  #1044 (line in Coconut source)
        400),  #1045 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nContent-Length: 4\r\n\r\nabcd", 400),  #1047 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: +3\r\n\r\nabc", 400),  #1048 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nA: " + b"a" * 100000 + b"\r\n\r\n", 431)])  #1049 (line in Coconut source)
def test_warp_bad_requests(sent: bytes, code: int) -> None:  #1051 (line in Coconut source)
    answer = _to_warp(sent, b"GET / HTTP/1.1\r\n\r\n", settings=_quiet)  #1052 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 %d " % code)  #1053 (line in Coconut source)
    assert answer.count(b"HTTP/1.1 ") == 1  #1054 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_bad_requests)  #1038 (line in Coconut source)


def test_warp_exceptions() -> None:  #1057 (line in Coconut source)
    answer = _to_warp(  #1058 (line in Coconut source)
        b"GET /boom HTTP/1.1\r\n\r\n",  #1059 (line in Coconut source)
        b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n",  #1060 (line in Coconut source)
        settings=_quiet)  #1061 (line in Coconut source)
    assert (  #1063 (line in Coconut source)
        answer.startswith(b"HTTP/1.1 500 ")  #1064 (line in Coconut source)
        and b"Something went wrong" in answer  #1065 (line in Coconut source)
        and answer.endswith(b"Hello!"))  #1066 (line in Coconut source)
    seen: T.List[T.Any] = []  #1068 (line in Coconut source)
    settings = (setServerName)(b"",  #1069 (line in Coconut source)
        ((_coconut_lambda_partial(setOnExceptionResponse,  #1070 (line in Coconut source)
            lambda exc: responseLBS(status404, [], type(exc).__name__.encode()))))(  #1071 (line in Coconut source)
        (setOnException)(lambda req, exc: IO(lambda: ident((), side_effect=lambda _: seen.append((req, type(exc))))), defaultSettings)))  #1069 (line in Coconut source)
    custom = _to_warp(  #1074 (line in Coconut source)
        b"GET /boom HTTP/1.1\r\nConnection: close\r\n\r\n", settings=settings)  #1075 (line in Coconut source)
    assert custom.endswith(b"ZeroDivisionError") and b"Server:" not in custom  #1077 (line in Coconut source)
    assert [(fmap(((lambda _coconut_obj: _coconut_obj.pathInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("pathInfo")), req), exc) for req, exc in seen] == [  #1078 (line in Coconut source)
        (Just(["boom",]), ZeroDivisionError),]  #1079 (line in Coconut source)
# (a second response can't be sent)
    assert _to_warp(b"GET /twice HTTP/1.1\r\n\r\n", settings=_quiet).endswith(  #1082 (line in Coconut source)
        b"\r\n\r\n1")  #1083 (line in Coconut source)
# testWithApplication throws them here
    assert (isinstance)(raised(lambda: unIO(Warp.testWithApplication(  #1086 (line in Coconut source)
        IO.__pure__(app),  #1087 (line in Coconut source)
        lambda port: (bind)(IO(lambda: _talk(port, b"GET /boom HTTP/1.1\r\n\r\n")),  #1088 (line in Coconut source)
            (lambda _: threadDelay(10**6)))))),  #1089 (line in Coconut source)
        ZeroDivisionError)  #1091 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_exceptions)  #1057 (line in Coconut source)


def test_warp_files(tmp_path: T.Any) -> None:  #1094 (line in Coconut source)
    path = tmp_path / "file.txt"  #1095 (line in Coconut source)
    path.write_bytes(b"0123456789")  #1096 (line in Coconut source)
    files = lambda req, respond: respond(  #1097 (line in Coconut source)
        responseFile(  #1098 (line in Coconut source)
            status200, [],  #1099 (line in Coconut source)
            str(path) if req.pathInfo != ["nope",] else "/nope",  #1101 (line in Coconut source)
            nothing if req.pathInfo != ["part",] else Just(FilePart(2, 3, 10))))  #1102 (line in Coconut source)
    get = lambda extra=b"", target=b"/", method=b"GET": _to_warp(  #1105 (line in Coconut source)
        method + b" " + target + b" HTTP/1.1\r\n" + extra + b"Connection: close\r\n\r\n",  #1106 (line in Coconut source)
        served=files  #1107 (line in Coconut source)
        ).split(b"\r\n\r\n", 1)  #1108 (line in Coconut source)
    head, body = get()  #1109 (line in Coconut source)
    modified = next(  #1110 (line in Coconut source)
        (line for line in head.split(b"\r\n") if line.startswith(b"Last-Modified: "))  #1111 (line in Coconut source)
        ).split(b": ")[1]  #1112 (line in Coconut source)
    assert (  #1113 (line in Coconut source)
        body == b"0123456789"  #1114 (line in Coconut source)
        and b"Content-Length: 10" in head  #1115 (line in Coconut source)
        and b"Accept-Ranges: bytes" in head)  #1116 (line in Coconut source)

    def answer(extra: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #1119 (line in Coconut source)
        found, contents = get(extra)  #1120 (line in Coconut source)
        return (found[9:12], contents)  #1121 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None, lambda: {"bytes": lambda: bytes, "_coconut": lambda: _coconut})  #1119 (line in Coconut source)


    assert [answer(extra) for extra in [  #1123 (line in Coconut source)
        b"Range: bytes=2-4\r\n",  #1124 (line in Coconut source)
        b"Range: bytes=7-\r\n",  #1125 (line in Coconut source)
        b"Range: bytes=-2\r\n",  #1126 (line in Coconut source)
        b"Range: bytes=20-\r\n",  #1127 (line in Coconut source)
        b"If-Modified-Since: " + modified + b"\r\n",  #1128 (line in Coconut source)
        b"If-Unmodified-Since: Sat, 01 Jan 2000 00:00:00 GMT\r\n",  #1129 (line in Coconut source)
        b"If-Range: Sat, 01 Jan 2000 00:00:00 GMT\r\nRange: bytes=2-4\r\n",  #1130 (line in Coconut source)
        b"If-Range: " + modified + b"\r\nRange: bytes=2-4\r\n"  #1131 (line in Coconut source)
        ]] == [  #1132 (line in Coconut source)
        (b"206", b"234"),  #1133 (line in Coconut source)
        (b"206", b"789"),  #1134 (line in Coconut source)
        (b"206", b"89"),  #1135 (line in Coconut source)
        (b"416", b""),  #1136 (line in Coconut source)
        (b"304", b""),  #1137 (line in Coconut source)
        (b"412", b""),  #1138 (line in Coconut source)
        (b"200", b"0123456789"),  #1139 (line in Coconut source)
        (b"206", b"234")]  #1140 (line in Coconut source)
    assert b"Content-Range: bytes 2-4/10" in get(b"Range: bytes=2-4\r\n")[0]  #1142 (line in Coconut source)
    part_head, part = get(target=b"/part")  #1143 (line in Coconut source)
    assert part == b"234" and b"Content-Range: bytes 2-4/10" in part_head  #1144 (line in Coconut source)
    assert get(target=b"/nope")[0].startswith(b"HTTP/1.1 404 ")  #1145 (line in Coconut source)
    assert get(method=b"HEAD")[1] == b""  #1146 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_files)  #1094 (line in Coconut source)


def test_warp_expect_continue() -> None:  #1149 (line in Coconut source)
    def talk(port: int) -> T.List[bytes]:  #1150 (line in Coconut source)
        with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #1151 (line in Coconut source)
            sock.sendall(  #1152 (line in Coconut source)
                b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nExpect: 100-continue\r\nConnection: close\r\n\r\n")  #1153 (line in Coconut source)
            first = sock.recv(100)  #1155 (line in Coconut source)
            sock.sendall(b"abc")  #1156 (line in Coconut source)
            return [first, b"".join(iter(lambda: sock.recv(65536), b""))]  #1157 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #1150 (line in Coconut source)


    first, rest = unIO(withApplication(IO.__pure__(app), lambda port: IO(lambda: talk(port))))  #1159 (line in Coconut source)
    assert first == b"HTTP/1.1 100 Continue\r\n\r\n", _coconut_assert_msg('first == b"HTTP/1.1 100 Continue\\r\\n\\r\\n"', 'first', first)  #1160 (line in Coconut source)
    assert rest.startswith(b"HTTP/1.1 200 OK") and rest.endswith(b"abc")  #1161 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_expect_continue)  #1149 (line in Coconut source)


def test_warp_raw_and_timeout() -> None:  #1164 (line in Coconut source)
    assert _to_warp(b"GET /raw HTTP/1.1\r\n\r\nhello") == b"got hello"  #1165 (line in Coconut source)
# (someone who doesn't finish a request is hung up on)
    started = time.monotonic()  #1167 (line in Coconut source)
    assert _to_warp(b"GET / HTTP/1.1\r\n", settings=setTimeout(1, _quiet)) == b""  #1168 (line in Coconut source)
    assert 0.5 < time.monotonic() - started < 4  #1169 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_raw_and_timeout)  #1164 (line in Coconut source)


def test_warp_logger_and_shutdown() -> None:  #1172 (line in Coconut source)
    seen: T.List[T.Any] = []  #1173 (line in Coconut source)
    stop: T.List[T.Any] = []  #1174 (line in Coconut source)
    note = lambda xs, x: IO(lambda: ident((), side_effect=lambda _: xs.append(x)))  #1175 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1176 (line in Coconut source)
    settings = (setInstallShutdownHandler)(_coconut_partial(note, stop), (setBeforeMainLoop)(note(seen, "ready"), (setLogger)(  #1177 (line in Coconut source)
        lambda req, status, size: note(seen, (req.rawPathInfo, status.statusCode, size)), defaultSettings)))  #1178 (line in Coconut source)
    server = threading.Thread(target=lambda: unIO(runSettingsSocket(settings, sock, app)))  #1180 (line in Coconut source)
    server.start()  #1181 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n").endswith(  #1182 (line in Coconut source)
        b"Hello!")  #1183 (line in Coconut source)
    unIO(stop[0])  #1185 (line in Coconut source)
    server.join(5)  #1186 (line in Coconut source)
    assert not server.is_alive()  #1187 (line in Coconut source)
    assert seen == ["ready", (b"/", 200, nothing)]  #1188 (line in Coconut source)
    assert (isinstance)(raised(lambda: _talk(port, b"")), OSError)  #1189 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_logger_and_shutdown)  #1172 (line in Coconut source)


def test_warp_tls(tmp_path: T.Any) -> None:  #1192 (line in Coconut source)
    cert, key = str(tmp_path / "cert.pem"), str(tmp_path / "key.pem")  #1193 (line in Coconut source)
    made = subprocess.run([  #1194 (line in Coconut source)
        "openssl",  #1195 (line in Coconut source)
        "req",  #1196 (line in Coconut source)
        "-x509",  #1197 (line in Coconut source)
        "-newkey",  #1198 (line in Coconut source)
        "rsa:2048",  #1199 (line in Coconut source)
        "-nodes",  #1200 (line in Coconut source)
        "-keyout",  #1201 (line in Coconut source)
        key,  #1202 (line in Coconut source)
        "-out",  #1203 (line in Coconut source)
        cert,  #1204 (line in Coconut source)
        "-days",  #1205 (line in Coconut source)
        "2",  #1206 (line in Coconut source)
        "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost"],  #1207 (line in Coconut source)
        capture_output=True) if shutil.which("openssl") else None  #1208 (line in Coconut source)
    if made is None or made.returncode != 0:  #1209 (line in Coconut source)
        pytest.skip("there's no openssl to make a certificate with")  #1210 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1211 (line in Coconut source)
    server = unIO(forkIO(runTLSSocket(tlsSettings(cert, key), _quiet, sock, websocketsOr(  #1212 (line in Coconut source)
        defaultConnectionOptions,  #1213 (line in Coconut source)
        lambda pending: (bind)(acceptRequest(pending)  #1214 (line in Coconut source)
            , (lambda connection: (bind)(receiveData(str, connection), _coconut_partial(sendTextData, connection)))),  #1215 (line in Coconut source)
        lambda req, respond: respond(  #1217 (line in Coconut source)
            responseLBS(status200, [], show(req.isSecure).encode()))))))  #1218 (line in Coconut source)
    url = Client.parseRequest_(f"https://localhost:{port}/")  #1221 (line in Coconut source)
    trusting = unIO(  #1222 (line in Coconut source)
        Client.newManager(  #1223 (line in Coconut source)
            mkManagerSettings(lambda: ssl.create_default_context(cafile=cert))))  #1224 (line in Coconut source)
    assert (  #1227 (line in Coconut source)
        [unIO(Client.httpLbs(url, trusting)).responseBody for _ in range(3)]  #1228 (line in Coconut source)
        == [b"True",] * 3)  #1229 (line in Coconut source)
# (a certificate that isn't trusted is refused, and so is one for another host)
    unverified: T.Any = raised(lambda: unIO(Client.httpLbs(url, unIO(newTlsManager))))  #1232 (line in Coconut source)
    assert (isinstance)(unverified.content, Client.InternalException)  #1233 (line in Coconut source)
    elsewhere: T.Any = raised(  #1234 (line in Coconut source)
        lambda: unIO(Client.httpLbs(url._replace(host=b"127.0.0.1"), trusting)))  #1235 (line in Coconut source)
    assert (isinstance)(elsewhere.content, Client.InternalException)  #1237 (line in Coconut source)
# a WebSocket over TLS
    trusted = Wuss.Config(lambda: ssl.create_default_context(cafile=cert))  #1239 (line in Coconut source)
    page = Wuss.runSecureClientWithConfig("localhost", port, "/", trusted, defaultConnectionOptions, [], lambda connection:  #1240 (line in Coconut source)
        ((seqM)(sendTextData(connection, "x" * 100000), receiveData(str, connection))))  #1241 (line in Coconut source)
    assert unIO(page) == "x" * 100000  #1243 (line in Coconut source)
# and what isn't TLS doesn't stop the server
    assert b"HTTP" not in _talk(port, b"GET / HTTP/1.0\r\n\r\n")  #1245 (line in Coconut source)
    assert unIO(Client.httpLbs(url, trusting)).responseBody == b"True"  #1246 (line in Coconut source)
    unIO(killThread(server))  #1247 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_tls)  #1192 (line in Coconut source)


def test_warp_can_be_killed() -> None:  #1250 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1251 (line in Coconut source)
    thread = unIO(forkIO(runSettingsSocket(defaultSettings, sock, app)))  #1252 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.0\r\n\r\n").endswith(b"Hello!")  #1253 (line in Coconut source)
    unIO(killThread(thread))  #1254 (line in Coconut source)
    unIO(threadDelay(200000))  #1255 (line in Coconut source)
    assert (unIO)(getRequestBodyChunk(defaultRequest)) == b""  #1256 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_can_be_killed)  #1250 (line in Coconut source)
