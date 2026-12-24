#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x733a1b90

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/tests/test_wai.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for wai, wai-extra, warp, and the middleware."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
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
    _coconut_where_bare_0 = defaultRequest._replace(requestMethod=method.encode(), requestHeaders=[  #254 (line in Coconut source)
        (_CI(name), value.encode()) for name, value in headers])  #255 (line in Coconut source)
    _coconut_where_sent_0 = SRequest(setPath(_coconut_where_bare_0, path), body)  #257 (line in Coconut source)


    return _coconut_tail_call_of((unIO))((runSession)((srequest)(_coconut_where_sent_0), tried))  #253 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #246 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def _CI(name: str) -> T.Any:  #260 (line in Coconut source)
    return _coconut_tail_call_of(mk)(name.encode())  #260 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_CI)  #260 (line in Coconut source)


@_coconut_tco  #263 (line in Coconut source)
def header(name: str, res: SResponse) -> _coconut.typing.Optional[bytes]:  #263 (line in Coconut source)
    return _coconut_tail_call_of(dict(res.simpleHeaders).get)(_CI(name))  #263 (line in Coconut source)


# Wai itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #263 (line in Coconut source)


def test_responses() -> None:  #269 (line in Coconut source)
    res = responseLBS(status200, [("X-A", "b"),], b"body")  #270 (line in Coconut source)
    assert responseStatus(res) == status200  #271 (line in Coconut source)
    assert responseHeaders(mapResponseHeaders(lambda hs: [*hs, (_CI("X-C"), b"d")], res)) == [  #272 (line in Coconut source)
        (_CI("X-A"), b"b"), (_CI("X-C"), b"d")]  #273 (line in Coconut source)
    assert (  #275 (line in Coconut source)
        responseStatus(  #276 (line in Coconut source)
            mapResponseStatus(  #277 (line in Coconut source)
                const(status404), responseRaw(lambda _, _send: IO.__pure__(()), res)))  #278 (line in Coconut source)
        == status404)  #281 (line in Coconut source)
    assert (  #283 (line in Coconut source)
        ask(  #284 (line in Coconut source)
            lambda _req, respond: respond(  #285 (line in Coconut source)
                responseBuilder(status201, [], (_coconut_op_U3c_U3e)(byteString(b"a"), byteString(b"b")))),  #286 (line in Coconut source)
            "/"  #288 (line in Coconut source)
        ).simpleBody  #289 (line in Coconut source)
        == b"ab")  #290 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses)  #269 (line in Coconut source)


def test_show_request() -> None:  #294 (line in Coconut source)
    shown = show(setPath(defaultRequest, "/a%20b/c?d=e&f"))  #295 (line in Coconut source)
    assert 'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"' in shown, _coconut_assert_msg('\'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"\' in shown', 'shown', shown)  #296 (line in Coconut source)
    assert 'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]' in shown, _coconut_assert_msg('\'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]\' in shown', 'shown', shown)  #297 (line in Coconut source)
    assert "requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown, _coconut_assert_msg('"requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown', 'shown', shown)  #300 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_request)  #294 (line in Coconut source)


def test_basic_middleware() -> None:  #306 (line in Coconut source)
    shout = modifyResponse(_coconut_partial(mapResponseStatus, const(status201)))  #307 (line in Coconut source)
    assert ask(shout(app), "/").simpleStatus == status201  #308 (line in Coconut source)
    assert (  #309 (line in Coconut source)
        ask(ifRequest(lambda req: req.pathInfo == ["x",], shout)(app), "/").simpleStatus  #310 (line in Coconut source)
        == status200)  #311 (line in Coconut source)
    assert (  #313 (line in Coconut source)
        ask(modifyRequest(_coconut_complex_partial(setPath, {1: "/echo"}, 2, ()))(app), "/", body=b"abc").simpleBody  #314 (line in Coconut source)
        == b"abc")  #315 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_middleware)  #306 (line in Coconut source)


@do  #319 (line in Coconut source)
async def _session() -> Session[Unit]:  #320 (line in Coconut source)
    res = await request(setPath(defaultRequest, "/"))  #321 (line in Coconut source)
    await assertStatus(200, res)  #322 (line in Coconut source)
    await assertContentType("text/plain", res)  #323 (line in Coconut source)
    await assertBody(b"Hello!", res)  #324 (line in Coconut source)
    await assertBodyContains(b"ell", res)  #325 (line in Coconut source)
    await assertNoHeader("X-A", res)  #326 (line in Coconut source)
    await assertNoClientCookieExists("no cookie", b"a")  #327 (line in Coconut source)
    cookie = await request(setPath(defaultRequest, "/cookie"))  #328 (line in Coconut source)
    await assertHeader("Set-Cookie", b"a=1; Path=/", cookie)  #329 (line in Coconut source)
    await assertClientCookieExists("cookie", b"a")  #330 (line in Coconut source)
    await assertClientCookieValue("value", b"a", b"1")  #331 (line in Coconut source)
    shown = await request(setPath(defaultRequest, "/show"))  #332 (line in Coconut source)
    await assertBody(b"GET /show  Cookie=a=1", shown)  #333 (line in Coconut source)
    await deleteClientCookie(b"a")  #334 (line in Coconut source)
    again = await request(setPath(defaultRequest, "/show"))  #335 (line in Coconut source)
    return assertBody(b"GET /show ", again)  #336 (line in Coconut source)



if not TYPE_CHECKING: _coconut_lazy_annotate_def(_session)  #319 (line in Coconut source)


def test_session() -> None:  #339 (line in Coconut source)
    assert unIO(runSession(_session(), app)) == ()  #340 (line in Coconut source)
    failing = (bind)(request(setPath(defaultRequest, "/")), _coconut_partial(assertStatus, 404))  #341 (line in Coconut source)
    failure = raised(lambda: unIO(runSession(failing, app)))  #342 (line in Coconut source)
    assert "Expected status code 404, but received 200" in str(failure)  #343 (line in Coconut source)


# Headers and forms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_session)  #339 (line in Coconut source)


def test_header() -> None:  #349 (line in Coconut source)
    assert contentLength([(_CI("content-length"), b"12"),]) == Just(12)  #350 (line in Coconut source)
    assert contentLength([(_CI("Content-Length"), b"-1"),]) == nothing  #351 (line in Coconut source)
    assert replaceHeader("A", b"2", [(_CI("a"), b"1"), (_CI("b"), b"1")]) == [  #352 (line in Coconut source)
        (_CI("A"), b"2"), (_CI("b"), b"1")]  #353 (line in Coconut source)
    assert parseQValueList(b"gzip, br;q=0.5, x;q=0, y;q=1.000, z;q=2") == [  #355 (line in Coconut source)
        (b"gzip", Just(1000)),  #356 (line in Coconut source)
        (b"br", Just(500)),  #357 (line in Coconut source)
        (b"x", Just(0)),  #358 (line in Coconut source)
        (b"y", Just(1000)),  #359 (line in Coconut source)
        (b"z", nothing)]  #360 (line in Coconut source)
    assert parseContentType(b'text/html; charset="utf-8"; x=y') == (  #362 (line in Coconut source)
        b"text/html", [(b"charset", b"utf-8"), (b"x", b"y")])  #363 (line in Coconut source)
    assert parseHttpAccept(b"text/*;q=0.5, */*;q=0.5, text/html, text/plain;q=0.5") == [  #365 (line in Coconut source)
        b"text/html", b"text/plain", b"text/*", b"*/*"]  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header)  #349 (line in Coconut source)


_FORM = b"\r\n".join([  #370 (line in Coconut source)
    b"ignored",  #371 (line in Coconut source)
    b"--XX",  #372 (line in Coconut source)
    b'Content-Disposition: form-data; name="a"',  #373 (line in Coconut source)
    b"",  #374 (line in Coconut source)
    b"1\r\n2--X",  #375 (line in Coconut source)
    b"--XX",  #376 (line in Coconut source)
    b'Content-Disposition: form-data; name="f"; filename="f.txt"',  #377 (line in Coconut source)
    b"Content-Type: text/plain",  #378 (line in Coconut source)
    b"",  #379 (line in Coconut source)
    b"contents\r\n",  #380 (line in Coconut source)
    b"--XX",  #381 (line in Coconut source)
    b'content-disposition: form-data; name="g"; filename=""',  #382 (line in Coconut source)
    b"",  #383 (line in Coconut source)
    b"",  #384 (line in Coconut source)
    b"--XX--",  #385 (line in Coconut source)
    b"ignored"])  #386 (line in Coconut source)


@_coconut_tco  #390 (line in Coconut source)
def _form_request(  #390 (line in Coconut source)
    body: bytes,  #391 (line in Coconut source)
    size: int,  #392 (line in Coconut source)
    content_type: str="multipart/form-data; boundary=XX"  #393 (line in Coconut source)
    ) -> Request:  #394 (line in Coconut source)
    _coconut_where_pieces_0 = iter([body[i:i + size] for i in range(0, len(body), size)])  #398 (line in Coconut source)


    return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(_coconut_where_pieces_0, b"")), defaultRequest._replace(  #395 (line in Coconut source)
        requestMethod=b"POST", requestHeaders=[(_CI("Content-Type"), content_type.encode()),], requestBodyLength=ChunkedBody()))  #396 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_request)  #390 (line in Coconut source)


@pytest.mark.parametrize("size", [1, 2, 3, 7, 50, 1000])  #401 (line in Coconut source)
def test_multipart(size: int) -> None:  #402 (line in Coconut source)
    fields, files = unIO(parseRequestBody(lbsBackEnd, _form_request(_FORM, size)))  #403 (line in Coconut source)
    assert fields == [(b"a", b"1\r\n2--X"),]  #404 (line in Coconut source)
    assert files == [  #405 (line in Coconut source)
        (b"f", FileInfo(b"f.txt", b"text/plain", b"contents\r\n")),  #406 (line in Coconut source)
        (b"g", FileInfo(b"", b"application/octet-stream", b""))]  #407 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multipart)  #401 (line in Coconut source)


def test_form_limits() -> None:  #411 (line in Coconut source)
    parse = lambda options, body=_FORM: raised(  #412 (line in Coconut source)
        lambda: unIO(parseRequestBodyEx(options, lbsBackEnd, _form_request(body, 10))))  #413 (line in Coconut source)
    assert (  #415 (line in Coconut source)
        (isinstance)(  #417 (line in Coconut source)
        parse(setMaxRequestParmsSize(3, defaultParseRequestBodyOptions)),  #416 (line in Coconut source)
        MaxParamSizeExceeded))  #417 (line in Coconut source)
    assert (  #419 (line in Coconut source)
        (isinstance)(  #421 (line in Coconut source)
        parse(setMaxRequestNumFiles(1, defaultParseRequestBodyOptions)),  #420 (line in Coconut source)
        MaxFileNumberExceeded))  #421 (line in Coconut source)
    assert (  #423 (line in Coconut source)
        (isinstance)(  #425 (line in Coconut source)
        parse(setMaxRequestFileSize(5, defaultParseRequestBodyOptions)),  #424 (line in Coconut source)
        MaxFileSizeExceeded))  #425 (line in Coconut source)
    long_name = _FORM.replace(b'name="a"', b'name="' + b"a" * 33 + b'"')  #427 (line in Coconut source)
    assert (isinstance)(parse(defaultParseRequestBodyOptions, long_name), ParamNameTooLong)  #428 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_form_limits)  #411 (line in Coconut source)


def test_urlencoded_and_others() -> None:  #431 (line in Coconut source)
    form = _form_request(  #432 (line in Coconut source)
        b"a=1&b=x+y%26", 4, "application/x-www-form-urlencoded; charset=utf-8")  #433 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, form)) == (  #435 (line in Coconut source)
        [(b"a", b"1"), (b"b", b"x y&")], [])  #436 (line in Coconut source)
    assert (  #438 (line in Coconut source)
        unIO(parseRequestBody(lbsBackEnd, _form_request(b"{}", 4, "application/json")))  #439 (line in Coconut source)
        == ([], []))  #440 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urlencoded_and_others)  #431 (line in Coconut source)


def test_temp_files() -> None:  #444 (line in Coconut source)
    @_coconut_tco  #445 (line in Coconut source)
    def use(state: T.Any) -> IO[(_coconut.typing.Tuple[str, bytes])]:  #445 (line in Coconut source)
        parsed = parseRequestBody(_coconut_partial(tempFileBackEnd, state), _form_request(_FORM, 10))  #446 (line in Coconut source)
        @_coconut_tco  #447 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #447 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #447 (line in Coconut source)
            _coconut_match_check_0 = False  #447 (line in Coconut source)
            if TYPE_CHECKING:  #447 (line in Coconut source)
                _coconut_match_set_name_files = _coconut_sentinel  #447 (line in Coconut source)
                files = _coconut_sentinel  #447 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #447 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #447 (line in Coconut source)
            if _coconut_match_args_len == 1:  #447 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #447 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #447 (line in Coconut source)
                    _coconut_match_set_name_files = _coconut_match_temp_0[1]  #447 (line in Coconut source)
                    if not _coconut_match_kwargs:  #447 (line in Coconut source)
                        _coconut_match_check_0 = True  #447 (line in Coconut source)
            if _coconut_match_check_0:  #447 (line in Coconut source)
                files = _coconut_match_set_name_files  #447 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #447 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'return parsed `bind` (def ((_, files)) => IO(() => (files[0][1].fileContent, _read(files[0][1].fileContent))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #447 (line in Coconut source)
            if _coconut_match_check_0 is False:  #447 (line in Coconut source)
                raise _coconut_FunctionMatchError('return parsed `bind` (def ((_, files)) => IO(() => (files[0][1].fileContent, _read(files[0][1].fileContent))))', _coconut_match_args, _coconut_match_kwargs)  #447 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: (files[0][1].fileContent, _read(files[0][1].fileContent)))  #447 (line in Coconut source)

        return _coconut_tail_call_of((bind))(parsed, (_coconut_lambda_0))  #447 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, lambda: {"T": lambda: T, "IO": lambda: IO, "_coconut": lambda: _coconut, "str": lambda: str, "bytes": lambda: bytes})  #445 (line in Coconut source)


    path, contents = unIO(runResourceT(withInternalState(use)))  #449 (line in Coconut source)
    assert contents == b"contents\r\n", _coconut_assert_msg('contents == b"contents\\r\\n"', 'contents', contents)  #450 (line in Coconut source)
    assert (isinstance)(raised(lambda: _read(path)), FileNotFoundError)  #451 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temp_files)  #444 (line in Coconut source)


def _read(path: str) -> bytes:  #454 (line in Coconut source)
    with open(path, "rb") as f:  #455 (line in Coconut source)
        return f.read()  #456 (line in Coconut source)


# Middleware:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #454 (line in Coconut source)


def test_headers_middleware() -> None:  #462 (line in Coconut source)
    added = addHeaders([("X-Frame-Options", "DENY"),])(app)  #463 (line in Coconut source)
    assert header("x-frame-options", ask(added, "/")) == b"DENY"  #464 (line in Coconut source)
    assert (  #465 (line in Coconut source)
        header(  #466 (line in Coconut source)
            "x-frame-options",  #467 (line in Coconut source)
            ask(modifyResponse(stripHeader("X-Frame-Options"))(added), "/"))  #468 (line in Coconut source)
        is None)  #470 (line in Coconut source)
    head = ask(autohead(app), "/", "HEAD")  #472 (line in Coconut source)
    assert (head.simpleBody, header("Content-Type", head)) == (b"", b"text/plain")  #473 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_headers_middleware)  #462 (line in Coconut source)


def test_overrides() -> None:  #476 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "POST").simpleBody.startswith(  #477 (line in Coconut source)
        b"PUT /show")  #478 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "GET").simpleBody.startswith(  #480 (line in Coconut source)
        b"GET /show")  #481 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #483 (line in Coconut source)
    assert ask(  #484 (line in Coconut source)
        methodOverridePost(app), "/show", "POST", form, b"_method=DELETE&a=b"  #485 (line in Coconut source)
        ).simpleBody.startswith(b"DELETE")  #486 (line in Coconut source)
    assert (  #487 (line in Coconut source)
        ask(  #488 (line in Coconut source)
            methodOverridePost(app), "/echo", "POST", form, b"_method=DELETE&a=b"  #489 (line in Coconut source)
        ).simpleBody  #490 (line in Coconut source)
        == b"_method=DELETE&a=b")  #491 (line in Coconut source)
    assert (  #493 (line in Coconut source)
        b"Accept=text/x"  #494 (line in Coconut source)
        in ask(  #495 (line in Coconut source)
            acceptOverride(app), "/show?_accept=text/x", headers=[("Accept", "a/b"),]  #496 (line in Coconut source)
        ).simpleBody)  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overrides)  #476 (line in Coconut source)


def test_redirects() -> None:  #501 (line in Coconut source)
    res = ask(forceSSL(app), "/a?b=c", headers=[("Host", "example.com"),])  #502 (line in Coconut source)
    assert (res.simpleStatus.statusCode, header("Location", res)) == (  #503 (line in Coconut source)
        301, b"https://example.com/a?b=c")  #504 (line in Coconut source)
    assert (  #506 (line in Coconut source)
        ask(  #507 (line in Coconut source)
            forceSSL(app),  #508 (line in Coconut source)
            "/",  #509 (line in Coconut source)
            headers=[("Host", "example.com"), ("X-Forwarded-Proto", "https")]  #510 (line in Coconut source)
        ).simpleBody  #511 (line in Coconut source)
        == b"Hello!")  #512 (line in Coconut source)
    www = redirectWWW("https://example.com/", app)  #514 (line in Coconut source)
    assert (  #515 (line in Coconut source)
        header("Location", ask(www, "/", headers=[("Host", "www.example.com"),]))  #516 (line in Coconut source)
        == b"https://example.com/")  #517 (line in Coconut source)
    assert ask(www, "/", headers=[("Host", "example.com"),]).simpleBody == b"Hello!"  #519 (line in Coconut source)
    clean = cleanPath(  #520 (line in Coconut source)
        lambda path: Left(b"/clean") if path == ["dirty",] else Right(path),  #521 (line in Coconut source)
        b"http://a",  #522 (line in Coconut source)
        const(app))  #523 (line in Coconut source)
    assert header("Location", ask(clean, "/dirty?x=y")) == b"http://a/clean?x=y"  #525 (line in Coconut source)
    assert ask(clean, "/").simpleBody == b"Hello!"  #526 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #501 (line in Coconut source)


def test_routing_middleware() -> None:  #529 (line in Coconut source)
    assert ask(healthCheck(app), "/_healthz").simpleBody == b"-"  #530 (line in Coconut source)
    urls = mapUrls((_coconut_op_U3c_U7c_U3e)(mount("api", app), mount("a", mountRoot(app))))  #531 (line in Coconut source)
    assert ask(urls, "/api/show").simpleBody == b"GET /show "  #532 (line in Coconut source)
    assert ([  #533 (line in Coconut source)
            ask(urls, path).simpleStatus.statusCode  #535 (line in Coconut source)
            for path in ["/a", "/api/", "/nope", "/"]]  #536 (line in Coconut source)
        == [200, 404, 404, 404])  #538 (line in Coconut source)
    hosts = vhost(  #540 (line in Coconut source)
        [(lambda req: req.requestHeaderHost == Just(b"a.com"), app),],  #541 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [], b"other")))  #542 (line in Coconut source)
    assert [ask(hosts, "/", headers=[("Host", host),]).simpleBody for host in ["a.com", "b.com"]] == [  #544 (line in Coconut source)
        b"Hello!", b"other"]  #545 (line in Coconut source)
    rewritten = rewritePureWithQueries(  #547 (line in Coconut source)
        lambda paths, _headers: (["show", *paths[0][1:]][:1], paths[1])  #548 (line in Coconut source)
        )(app)  #549 (line in Coconut source)
    assert ask(rewritten, "/old?a=b").simpleBody == b"GET /show ?a=b"  #550 (line in Coconut source)
    assert ask(rewriteRoot("show")(app), "/").simpleBody == b"GET /show "  #551 (line in Coconut source)
    selection = (_coconut_op_U3c_U3e)(selectMiddlewareOnRawPathInfo(b"/", addHeaders([("X", "1"),])), selectMiddlewareOn(  #552 (line in Coconut source)
        const(True), addHeaders([("X", "2"),])))  #553 (line in Coconut source)
    assert ([  #555 (line in Coconut source)
            header("X", ask(selectMiddleware(selection)(app), path))  #557 (line in Coconut source)
            for path in ["/", "/show"]]  #558 (line in Coconut source)
        == [b"1", b"2"])  #560 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routing_middleware)  #529 (line in Coconut source)


def test_real_ip() -> None:  #564 (line in Coconut source)
    remote = lambda req, respond: respond(  #565 (line in Coconut source)
        responseLBS(status200, [], req.remoteHost.host.encode()))  #566 (line in Coconut source)
    from_proxy = modifyRequest(  #568 (line in Coconut source)
        lambda req: req._replace(remoteHost=req.remoteHost._replace(host="127.0.0.1")))  #569 (line in Coconut source)
    forwarded = [("X-Forwarded-For", "6.6.6.6, 1.2.3.4, 10.0.0.1"),]  #571 (line in Coconut source)
    assert (  #572 (line in Coconut source)
        ask(from_proxy(realIp(remote)), "/", headers=forwarded).simpleBody == b"1.2.3.4")  #573 (line in Coconut source)
    from_elsewhere = modifyRequest(  #575 (line in Coconut source)
        lambda req: req._replace(remoteHost=req.remoteHost._replace(host="9.9.9.9")))  #576 (line in Coconut source)
    assert (  #578 (line in Coconut source)
        ask(from_elsewhere(realIp(remote)), "/", headers=forwarded).simpleBody  #579 (line in Coconut source)
        == b"9.9.9.9")  #580 (line in Coconut source)
    local = Local.local(responseLBS(status404, [], b""))  #582 (line in Coconut source)
    assert ask(from_proxy(local(app)), "/").simpleBody == b"Hello!"  #583 (line in Coconut source)
    assert ask(from_elsewhere(local(app)), "/").simpleStatus == status404  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_real_ip)  #564 (line in Coconut source)


def test_basic_auth() -> None:  #587 (line in Coconut source)
    protected = basicAuth(  #588 (line in Coconut source)
        lambda user, password: IO.__pure__((user, password) == (b"ann", b"s:cret")), "Realm"  #589 (line in Coconut source)
        )(app)  #590 (line in Coconut source)
    refused = ask(protected, "/")  #591 (line in Coconut source)
    assert (refused.simpleStatus.statusCode, header("WWW-Authenticate", refused)) == (  #592 (line in Coconut source)
        401, b'Basic realm="Realm"')  #593 (line in Coconut source)
    assert (  #595 (line in Coconut source)
        ask(  #596 (line in Coconut source)
            protected, "/", headers=[("Authorization", "Basic YW5uOnM6Y3JldA=="),]  #597 (line in Coconut source)
        ).simpleBody  #598 (line in Coconut source)
        == b"Hello!")  #599 (line in Coconut source)
    assert (  #601 (line in Coconut source)
        ask(  #602 (line in Coconut source)
            protected, "/", headers=[("Authorization", "Basic YW5uOng="),]  #603 (line in Coconut source)
        ).simpleStatus.statusCode  #604 (line in Coconut source)
        == 401)  #605 (line in Coconut source)
    assert extractBasicAuth(b"basic YW5uOnM6Y3JldA==") == Just((b"ann", b"s:cret"))  #607 (line in Coconut source)
    assert extractBasicAuth(b"Bearer abc") == nothing  #608 (line in Coconut source)
    assert extractBearerAuth(b"Bearer abc") == Just(b"abc")  #609 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_auth)  #587 (line in Coconut source)


def test_gzip(tmp_path: T.Any) -> None:  #612 (line in Coconut source)
    accepts = [("Accept-Encoding", "deflate, gzip"),]  #613 (line in Coconut source)
    zipped = Gzip.gzip(defaultGzipSettings)(app)  #614 (line in Coconut source)
    res = ask(zipped, "/long", headers=accepts)  #615 (line in Coconut source)
    assert (header("Content-Encoding", res), header("Vary", res)) == (  #616 (line in Coconut source)
        b"gzip", b"Accept-Encoding")  #617 (line in Coconut source)
    assert gzip.decompress(res.simpleBody) == b"long " * 1000  #619 (line in Coconut source)
    assert (  #620 (line in Coconut source)
        gzip.decompress(ask(zipped, "/stream", headers=accepts).simpleBody)  #621 (line in Coconut source)
        == b"0,1,2,3,4,")  #622 (line in Coconut source)
    untouched = [  #624 (line in Coconut source)
        ask(zipped, "/long"),  #625 (line in Coconut source)
        ask(zipped, "/", headers=accepts),  #626 (line in Coconut source)
        ask(zipped, "/long", headers=[("Accept-Encoding", "gzip;q=0"),])]  #627 (line in Coconut source)
    assert [header("Content-Encoding", res) for res in untouched] == [None,] * 3  #629 (line in Coconut source)
    assert header("Vary", untouched[0]) == b"Accept-Encoding"  #630 (line in Coconut source)
    page = tmp_path / "page.html"  #631 (line in Coconut source)
    page.write_bytes(b"page " * 1000)  #632 (line in Coconut source)
    files = lambda _req, respond: respond(  #633 (line in Coconut source)
        responseFile(status200, [("Content-Type", "text/html"),], str(page)))  #634 (line in Coconut source)
    serve = lambda how: ask(  #636 (line in Coconut source)
        Gzip.gzip(GzipSettings(gzipFiles=how))(files), "/", headers=accepts)  #637 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipIgnore())) is None  #639 (line in Coconut source)
    cache = tmp_path / "cache"  #640 (line in Coconut source)
    results = [  #641 (line in Coconut source)
        serve(GzipCompress()),  #642 (line in Coconut source)
        serve(GzipCacheFolder(str(cache))),  #643 (line in Coconut source)
        serve(GzipCacheFolder(str(cache)))]  #644 (line in Coconut source)
    assert [gzip.decompress(res.simpleBody) for res in results] == [b"page " * 1000,] * 3  #646 (line in Coconut source)
    assert len(list(cache.iterdir())) == 1  #647 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipPreCompressed(GzipIgnore()))) is None  #648 (line in Coconut source)
    (tmp_path / "page.html.gz").write_bytes(gzip.compress(b"made before"))  #649 (line in Coconut source)
    assert (  #650 (line in Coconut source)
        gzip.decompress(serve(GzipPreCompressed(GzipIgnore())).simpleBody)  #651 (line in Coconut source)
        == b"made before")  #652 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gzip)  #612 (line in Coconut source)


def test_static(tmp_path: T.Any) -> None:  #656 (line in Coconut source)
    root = tmp_path / "root"  #657 (line in Coconut source)
    root.mkdir()  #658 (line in Coconut source)
    (root / "a.css").write_text("css")  #659 (line in Coconut source)
    (root / "b.exe").write_text("exe")  #660 (line in Coconut source)
    (root / "index.html").write_text("index")  #661 (line in Coconut source)
    (tmp_path / "secret.css").write_text("secret")  #662 (line in Coconut source)
    served = staticPolicy((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(  #663 (line in Coconut source)
        noDots(), ((_coconut_op_U3c_U7c_U3e)(  #664 (line in Coconut source)
        hasSuffix(".css"), only([("", "index.html"),])))),  #665 (line in Coconut source)
        addBase(str(root)))  #666 (line in Coconut source)
        )(app)  #667 (line in Coconut source)
    css = ask(served, "/a.css")  #668 (line in Coconut source)
    assert (css.simpleBody, header("Content-Type", css)) == (  #669 (line in Coconut source)
        b"css", b"text/css; charset=utf-8")  #670 (line in Coconut source)
    assert ask(served, "/").simpleBody == b"index"  #672 (line in Coconut source)
    missing = [  #673 (line in Coconut source)
        "/b.exe",  #674 (line in Coconut source)
        "/../secret.css",  #675 (line in Coconut source)
        "/%2e%2e/secret.css",  #676 (line in Coconut source)
        "/..%2fsecret.css",  #677 (line in Coconut source)
        "//etc/a.css",  #678 (line in Coconut source)
        "/a.css%00.css",  #679 (line in Coconut source)
        "/nope.css"]  #680 (line in Coconut source)
    assert [ask(served, path).simpleBody for path in missing] == [b"What?",] * len(  #682 (line in Coconut source)
        missing)  #683 (line in Coconut source)
    assert ask(served, "/a.css", "POST").simpleBody == b"What?"  #685 (line in Coconut source)
    streamed = ask(streamFile(served), "/a.css")  #686 (line in Coconut source)
    assert (streamed.simpleBody, header("Content-Length", streamed)) == (b"css", b"3")  #687 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #656 (line in Coconut source)


def test_cors() -> None:  #690 (line in Coconut source)
    assert (  #691 (line in Coconut source)
        header(  #692 (line in Coconut source)
            "Access-Control-Allow-Origin",  #693 (line in Coconut source)
            ask(simpleCors(app), "/", headers=[("Origin", "http://a"),]))  #694 (line in Coconut source)
        == b"*")  #696 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/")) is None  #698 (line in Coconut source)
    chosen = cors(const(Just(simpleCorsResourcePolicy._replace(  #699 (line in Coconut source)
        corsOrigins=Just(([b"http://a",], True)),  #700 (line in Coconut source)
        corsMethods=[b"PUT",],  #701 (line in Coconut source)
        corsRequestHeaders=["X-Token",],  #702 (line in Coconut source)
        corsExposedHeaders=Just(["X-Total",]),  #703 (line in Coconut source)
        corsMaxAge=Just(60),  #704 (line in Coconut source)
        corsVaryOrigin=True  #705 (line in Coconut source)
        ))))(app)  #706 (line in Coconut source)
    res = ask(chosen, "/", headers=[("Origin", "http://a"),])  #707 (line in Coconut source)
    assert [header(name, res) for name in [  #708 (line in Coconut source)
        "Access-Control-Allow-Origin",  #709 (line in Coconut source)
        "Access-Control-Allow-Credentials",  #710 (line in Coconut source)
        "Vary",  #711 (line in Coconut source)
        "Access-Control-Expose-Headers"  #712 (line in Coconut source)
        ]] == [b"http://a", b"true", b"Origin", b"X-Total"]  #713 (line in Coconut source)
    assert (  #714 (line in Coconut source)
        ask(chosen, "/", headers=[("Origin", "http://b"),]).simpleBody  #715 (line in Coconut source)
        == b"Unsupported origin: http://b")  #716 (line in Coconut source)
    preflight = lambda method, asked: ask(chosen, "/", "OPTIONS", [  #718 (line in Coconut source)
        ("Origin", "http://a"),  #719 (line in Coconut source)
        ("Access-Control-Request-Method", method),  #720 (line in Coconut source)
        ("Access-Control-Request-Headers", asked)])  #721 (line in Coconut source)
    ok = preflight("PUT", "x-token, accept")  #723 (line in Coconut source)
    assert (ok.simpleStatus, header("Access-Control-Allow-Methods", ok), header("Access-Control-Max-Age", ok)) == (  #724 (line in Coconut source)
        status200, b"PUT, GET, HEAD, POST", b"60")  #725 (line in Coconut source)
    assert [preflight(*args).simpleStatus.statusCode for args in [("DELETE", "accept"), ("PUT", "x-other")]] == [  #727 (line in Coconut source)
        400, 400]  #728 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cors)  #690 (line in Coconut source)


def test_size_limit() -> None:  #732 (line in Coconut source)
    limited = requestSizeLimitMiddleware(  #733 (line in Coconut source)
        setMaxLengthForRequest(  #734 (line in Coconut source)
            const(IO.__pure__(Just(10))), defaultRequestSizeLimitSettings)  #735 (line in Coconut source)
        )(app)  #737 (line in Coconut source)
    assert ask(limited, "/echo", body=b"a" * 10).simpleBody == b"a" * 10  #738 (line in Coconut source)
    over = ask(limited, "/echo", body=b"a" * 11)  #739 (line in Coconut source)
    assert (over.simpleStatus.statusCode, over.simpleBody[:15]) == (  #740 (line in Coconut source)
        413, b"Request body to")  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_size_limit)  #732 (line in Coconut source)


def test_timeout() -> None:  #745 (line in Coconut source)
    slow = lambda _req, respond: (bind)(threadDelay(5 * 10**6),  #746 (line in Coconut source)
        (lambda _: respond(responseLBS(status200, [], b""))))  #747 (line in Coconut source)
    assert (  #749 (line in Coconut source)
        ask(  #750 (line in Coconut source)
            Timeout.timeoutAs(responseLBS(status404, [], b"late"), 0)(slow), "/"  #751 (line in Coconut source)
        ).simpleBody  #752 (line in Coconut source)
        == b"late")  #753 (line in Coconut source)
    assert ask(Timeout.timeout(5)(app), "/").simpleBody == b"Hello!"  #755 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #745 (line in Coconut source)


def _logged(output_format: T.Any, path: str, **kwargs: T.Any) -> str:  #758 (line in Coconut source)
    lines: T.List[str] = []  #759 (line in Coconut source)
    settings = RequestLoggerSettings(  #760 (line in Coconut source)
        output_format,  #761 (line in Coconut source)
        destination=Callback_(  #762 (line in Coconut source)
            lambda line: IO(lambda: ident((), side_effect=lambda _: lines.append(line)))))  #763 (line in Coconut source)
    ask(unIO(mkRequestLogger(settings))(app), path, **kwargs)  #766 (line in Coconut source)
    return "".join(lines)  #767 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #758 (line in Coconut source)


def test_request_logger() -> None:  #770 (line in Coconut source)
    apache = _logged(  #771 (line in Coconut source)
        Apache(FromHeader()),  #772 (line in Coconut source)
        "/?a=b",  #773 (line in Coconut source)
        headers=[("X-Real-IP", "1.2.3.4"), ("Referer", "r"), ("User-Agent", "u")])  #774 (line in Coconut source)
    assert apache.startswith("1.2.3.4 - - [")  #776 (line in Coconut source)
    assert apache.endswith('] "GET / HTTP/1.0" 200 - "r" "u"\n')  #777 (line in Coconut source)
    custom = CustomOutputFormat(  #778 (line in Coconut source)
        lambda _date, req, status, size: f"{req.rawPathInfo.decode()} {status.statusCode} {show(size)}")  #779 (line in Coconut source)
    assert _logged(custom, "/nope") == "/nope 404 Nothing"  #781 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #782 (line in Coconut source)
    hiding = DetailedSettings(  #783 (line in Coconut source)
        useColors=False,  #784 (line in Coconut source)
        mModifyParams=Just(lambda param: nothing if param[0] == b"password" else Just(param)))  #785 (line in Coconut source)
    detailed = _logged(  #787 (line in Coconut source)
        DetailedWithSettings(hiding),  #788 (line in Coconut source)
        "/echo",  #789 (line in Coconut source)
        method="POST",  #790 (line in Coconut source)
        headers=form,  #791 (line in Coconut source)
        body=b"a=1&password=hunter2")  #792 (line in Coconut source)
    assert detailed.startswith(  #794 (line in Coconut source)
        'POST /echo\n  Params: [("a","1")]\n  Accept: \n  Status: 200 OK 0.')  #795 (line in Coconut source)
    assert "hunter2" not in detailed, _coconut_assert_msg('"hunter2" not in detailed', 'detailed', detailed)  #797 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_request_logger)  #770 (line in Coconut source)


def test_static_caching(tmp_path: T.Any) -> None:  #800 (line in Coconut source)
    path = tmp_path / "a.css"  #801 (line in Coconut source)
    path.write_text("css")  #802 (line in Coconut source)
    caching = Static.Options(unIO(Static.initCaching(Static.PublicStaticCaching())))  #803 (line in Coconut source)
    served = Static.staticPolicyWithOptions(caching, addBase(str(tmp_path)))(app)  #804 (line in Coconut source)
    first = ask(served, "/a.css")  #805 (line in Coconut source)
    tag, modified = [  #806 (line in Coconut source)
        ((b"" if (__coconut_none_coalesce_0__ := header(name, first)) is None else __coconut_none_coalesce_0__)).decode() for name in ["ETag", "Last-Modified"]]  #807 (line in Coconut source)
    assert (first.simpleBody, header("Cache-Control", first)) == (  #809 (line in Coconut source)
        b"css", b"no-transform,public,max-age=300,s-maxage=900")  #810 (line in Coconut source)
    codes = (lambda: [ask(served, "/a.css", headers=[given,]).simpleStatus.statusCode for given in [  #812 (line in Coconut source)
        ("If-None-Match", tag),  #813 (line in Coconut source)
        ("If-None-Match", f'"other", W/{tag}'),  #814 (line in Coconut source)
        ("If-None-Match", '"other"'),  #815 (line in Coconut source)
        ("If-Modified-Since", modified)]])  #816 (line in Coconut source)
    assert codes() == [304, 304, 200, 304]  #818 (line in Coconut source)
    path.write_text("changed")  #819 (line in Coconut source)
    assert codes()[:3] == [200, 200, 200]  #820 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static_caching)  #800 (line in Coconut source)


def test_approot() -> None:  #823 (line in Coconut source)
    show_root = lambda req, respond: respond(responseLBS(status200, [], getApproot(req)))  #824 (line in Coconut source)
    host = [("Host", "example.com"),]  #825 (line in Coconut source)
    assert (  #826 (line in Coconut source)
        ask(hardcoded(b"https://a")(show_root), "/", headers=host).simpleBody  #827 (line in Coconut source)
        == b"https://a")  #828 (line in Coconut source)
    assert (  #830 (line in Coconut source)
        ask(fromRequest(show_root), "/", headers=host).simpleBody  #831 (line in Coconut source)
        == b"http://example.com")  #832 (line in Coconut source)
    assert (  #834 (line in Coconut source)
        ask(  #835 (line in Coconut source)
            unIO(envFallbackNamed("NOT_SET_APPROOT"))(show_root), "/", headers=host  #836 (line in Coconut source)
        ).simpleBody  #837 (line in Coconut source)
        == b"http://example.com")  #838 (line in Coconut source)
    assert (isinstance)(raised(lambda: ask(show_root, "/")), ApprootMiddlewareNotSetup)  #840 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_approot)  #823 (line in Coconut source)


def test_combine_headers() -> None:  #843 (line in Coconut source)
    several = [  #844 (line in Coconut source)
        ("Accept", "a/b, "),  #845 (line in Coconut source)
        ("X-A", "1"),  #846 (line in Coconut source)
        ("Vary", "Origin"),  #847 (line in Coconut source)
        ("Accept", "c/d"),  #848 (line in Coconut source)
        ("X-A", "2"),  #849 (line in Coconut source)
        ("Vary", "*")]  #850 (line in Coconut source)
    combined = ask(combineHeaders(defaultCombineSettings)(app), "/show", headers=several)  #852 (line in Coconut source)
    assert combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2", _coconut_assert_msg('combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2"', 'combined.simpleBody', combined.simpleBody)  #853 (line in Coconut source)
    settings = (  #854 (line in Coconut source)
        (_coconut_partial(setResponseHeaders, True)))(  #855 (line in Coconut source)
        (setRequestHeaders)(False, (setHeader)("X-A", regular, (removeHeader)("Vary", defaultCombineSettings))))  #854 (line in Coconut source)
    answer = lambda _req, respond: respond(responseLBS(status200, several, b""))  #857 (line in Coconut source)
    assert ask(combineHeaders(settings)(answer), "/").simpleHeaders == [  #858 (line in Coconut source)
        (_CI("Accept"), b"a/b, c/d"),  #859 (line in Coconut source)
        (_CI("Vary"), b"Origin"),  #860 (line in Coconut source)
        (_CI("Vary"), b"*"),  #861 (line in Coconut source)
        (_CI("X-A"), b"1, 2")]  #862 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combine_headers)  #843 (line in Coconut source)


def test_jsonp() -> None:  #866 (line in Coconut source)
    answer = lambda _req, respond: respond(  #867 (line in Coconut source)
        responseLBS(  #868 (line in Coconut source)
            status200,  #869 (line in Coconut source)
            [("Content-Type", "application/json"), ("Content-Length", "2")],  #870 (line in Coconut source)
            b"{}"))  #871 (line in Coconut source)
    accepts = [("Accept", "text/javascript"),]  #874 (line in Coconut source)
    called = ask(jsonp(answer), "/?callback=a.f", headers=accepts)  #875 (line in Coconut source)
    assert (called.simpleBody, called.simpleHeaders) == (  #876 (line in Coconut source)
        b"a.f({})", [(_CI("Content-Type"), b"text/javascript"),])  #877 (line in Coconut source)
    unchanged = [  #879 (line in Coconut source)
        ask(jsonp(answer), "/?callback=f"),  #880 (line in Coconut source)
        ask(jsonp(answer), "/?callback=alert(1)//", headers=accepts)]  #881 (line in Coconut source)
    assert [res.simpleBody for res in unchanged] == [b"{}",] * 2  #883 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jsonp)  #866 (line in Coconut source)


def test_validate_headers() -> None:  #886 (line in Coconut source)
    check = lambda name, value: ask(validateHeadersMiddleware(defaultValidateHeadersSettings)(  #887 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [(name, value),], b"fine")))  #888 (line in Coconut source)
        , "/").simpleBody  #889 (line in Coconut source)
    assert check("X-A", "a\tb \xe9") == b"fine"  #890 (line in Coconut source)
    reasons = [  #891 (line in Coconut source)
        check(*header).split(b"\n")[1]  #892 (line in Coconut source)
        for header in [("X A", "b"), ("X-A", "b\n"), ("X-A", "b "), ("X(A", "b")]]  #893 (line in Coconut source)
    assert reasons == [  #895 (line in Coconut source)
        b"In header 'X A' with value 'b': Name contains invalid octet 0x20",  #896 (line in Coconut source)
        b"In header 'X-A' with value 'b",  #897 (line in Coconut source)
        b"In header 'X-A' with value 'b ': Value contains trailing whitespace.",  #898 (line in Coconut source)
        b"In header 'X(A' with value 'b': Name contains invalid octet '(' (0x28)"]  #899 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validate_headers)  #886 (line in Coconut source)


def test_json_logger() -> None:  #903 (line in Coconut source)
    line = _logged(  #904 (line in Coconut source)
        CustomOutputFormatWithDetailsAndHeaders(formatAsJSONWithHeaders),  #905 (line in Coconut source)
        "/nope?a=b&c",  #906 (line in Coconut source)
        headers=[("Cookie", "secret"),])  #907 (line in Coconut source)
    logged = json.loads(line)  #909 (line in Coconut source)
    assert logged["response"] == {  #910 (line in Coconut source)
        "status": 404, "size": None, "body": "What?", "headers": []}  #911 (line in Coconut source)
    sent = logged["request"]  #913 (line in Coconut source)
    assert [sent[key] for key in ["method", "path", "queryString", "size", "httpVersion", "headers"]] == [  #914 (line in Coconut source)
        "GET", "/nope", [["a", "b"], ["c", None]], 0, "1.0", [["Cookie", "-RDCT-"],]]  #915 (line in Coconut source)
    assert (  #917 (line in Coconut source)
        json.loads(_logged(CustomOutputFormatWithDetails(formatAsJSON), "/long"))[  #918 (line in Coconut source)
            "response"  #919 (line in Coconut source)
        ]["body"]  #920 (line in Coconut source)
        is None)  #921 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_logger)  #903 (line in Coconut source)


def test_vault() -> None:  #925 (line in Coconut source)
    key, other = unIO(newKey()), unIO(newKey())  #926 (line in Coconut source)
    vault = Vault.insert(key, 1, Vault.empty)  #927 (line in Coconut source)
    assert [Vault.lookup(k, vault) for k in [key, other]] == [Just(1), nothing]  #928 (line in Coconut source)
    assert Vault.lookup(key, Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, vault)) == Just(2)  #929 (line in Coconut source)
    assert (  #930 (line in Coconut source)
        Vault.delete(key, vault) == Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, Vault.empty) == Vault.empty)  #931 (line in Coconut source)
    assert (  #933 (line in Coconut source)
        Vault.lookup(key, Vault.union_(vault, Vault.insert(key, 3, Vault.empty)))  #934 (line in Coconut source)
        == Just(1))  #935 (line in Coconut source)
    locker = Vault.lock(key, "x")  #937 (line in Coconut source)
    assert (Vault.unlock(key, locker), Vault.unlock(other, locker)) == (  #938 (line in Coconut source)
        Just("x"), nothing)  #939 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vault)  #925 (line in Coconut source)


def test_event_source() -> None:  #946 (line in Coconut source)
    chan = unIO(newChan)  #947 (line in Coconut source)
    events = [  #948 (line in Coconut source)
        ServerEvent_(Just(b"tick"), Just(b"1"), [b"one\ntwo",]),  #949 (line in Coconut source)
        CommentEvent(b"hi"),  #950 (line in Coconut source)
        RetryEvent(500),  #951 (line in Coconut source)
        CloseEvent()]  #952 (line in Coconut source)
# (it gets what's written once it's started)
    unIO(forkIO((bind)(threadDelay(50000), (lambda _: mapM_(_coconut_partial(writeChan, chan), events)))))  #955 (line in Coconut source)
    res = ask(eventSourceAppChan(chan), "/")  #956 (line in Coconut source)
    assert res.simpleBody == b"event:tick\nid:1\ndata:one\ndata:two\n\n:hi\n\nretry:500\n\n", _coconut_assert_msg('res.simpleBody == b"event:tick\\nid:1\\ndata:one\\ndata:two\\n\\n:hi\\n\\nretry:500\\n\\n"', 'res.simpleBody', res.simpleBody)  #957 (line in Coconut source)
    assert header("Content-Type", res) == b"text/event-stream"  #960 (line in Coconut source)


# Warp:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_event_source)  #946 (line in Coconut source)


def _talk(port: int, *sent: bytes) -> bytes:  #966 (line in Coconut source)
    """Everything that the server says until it closes the connection."""  #967 (line in Coconut source)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #968 (line in Coconut source)
        (  #969 (line in Coconut source)
            (consume)(  #972 (line in Coconut source)
            (map)(sock.sendall, sent)))  #971 (line in Coconut source)
        return b"".join(iter(lambda: sock.recv(65536), b""))  #974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_talk)  #966 (line in Coconut source)


@_coconut_tco  #977 (line in Coconut source)
def _to_warp(  #977 (line in Coconut source)
    *sent: bytes,  #978 (line in Coconut source)
    settings: T.Any=defaultSettings,  #979 (line in Coconut source)
    served: T.Any=app  #980 (line in Coconut source)
    ) -> bytes:  #981 (line in Coconut source)
    return _coconut_tail_call_of((unIO))(  #982 (line in Coconut source)
        withApplicationSettings(  #983 (line in Coconut source)
            settings, IO.__pure__(served), lambda port: IO(lambda: _talk(port, *sent))))  #984 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_warp)  #977 (line in Coconut source)


_quiet = setOnException(lambda _req, _exc: IO.__pure__(()), defaultSettings)  #990 (line in Coconut source)


def test_warp_keep_alive() -> None:  #993 (line in Coconut source)
    answers = _to_warp(  #994 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n",  #995 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nContent-Length: 3\r\n\r\nabc",  #996 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nTransfer-Encoding: chunked\r\n\r\n3;x=y\r\ndef\r\n1\r\ng\r\n0\r\nTrailer: 1\r\n\r\n",  #997 (line in Coconut source)
        b"POST /ignore HTTP/1.1\r\nHost: a\r\nContent-Length: 5\r\n\r\nabcde",  #999 (line in Coconut source)
        b"HEAD /long HTTP/1.1\r\nHost: a\r\n\r\n",  #1000 (line in Coconut source)
        b"GET /stream HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n",  #1001 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n")  #1002 (line in Coconut source)
    heads = [piece.split(b"\r\n\r\n")[:2] for piece in answers.split(b"HTTP/1.1 ")[1:]]  #1004 (line in Coconut source)
    assert [head.split(b"\r\n")[0] for head, _body in heads] == [b"200 OK",] * 6  #1005 (line in Coconut source)
    assert [body for _head, body in heads] == [  #1006 (line in Coconut source)
        b"Hello!",  #1007 (line in Coconut source)
        b"abc",  #1008 (line in Coconut source)
        b"defg",  #1009 (line in Coconut source)
        b"ignored",  #1010 (line in Coconut source)
        b"",  #1011 (line in Coconut source)
        b"2\r\n0,\r\n2\r\n1,\r\n2\r\n2,\r\n2\r\n3,\r\n2\r\n4,\r\n0"]  #1012 (line in Coconut source)
    assert b"Content-Length: 5000" in heads[4][0], _coconut_assert_msg('b"Content-Length: 5000" in heads[4][0]', 'heads[4][0]', heads[4][0])  #1014 (line in Coconut source)
    assert b"Server: Warp/" in heads[0][0] and b"Date: " in heads[0][0]  #1015 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_keep_alive)  #993 (line in Coconut source)


def test_warp_http10() -> None:  #1018 (line in Coconut source)
    old = _to_warp(b"GET /stream HTTP/1.0\r\n\r\n")  #1019 (line in Coconut source)
    assert old.startswith(b"HTTP/1.0 200 OK\r\n") and old.endswith(b"\r\n\r\n0,1,2,3,4,")  #1020 (line in Coconut source)
    kept = _to_warp(  #1021 (line in Coconut source)
        b"GET / HTTP/1.0\r\nConnection: keep-alive\r\n\r\n", b"GET / HTTP/1.0\r\n\r\n")  #1022 (line in Coconut source)
    assert kept.count(b"Hello!") == 2 and b"Connection: keep-alive" in kept  #1024 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_http10)  #1018 (line in Coconut source)


@pytest.mark.parametrize("sent, code", [  #1027 (line in Coconut source)
    (b"nonsense\r\n\r\n", 400),  #1028 (line in Coconut source)
    (b"GET / HTTP/2.0\r\n\r\n", 400),  #1029 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nbad header\r\n\r\n", 400),  #1030 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nHost : a\r\n\r\n", 400), (  #1031 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n",  #1033 (line in Coconut source)
        400),  #1034 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nContent-Length: 4\r\n\r\nabcd", 400),  #1036 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: +3\r\n\r\nabc", 400),  #1037 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nA: " + b"a" * 100000 + b"\r\n\r\n", 431)])  #1038 (line in Coconut source)
def test_warp_bad_requests(sent: bytes, code: int) -> None:  #1040 (line in Coconut source)
    answer = _to_warp(sent, b"GET / HTTP/1.1\r\n\r\n", settings=_quiet)  #1041 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 %d " % code)  #1042 (line in Coconut source)
    assert answer.count(b"HTTP/1.1 ") == 1  #1043 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_bad_requests)  #1027 (line in Coconut source)


def test_warp_exceptions() -> None:  #1046 (line in Coconut source)
    answer = _to_warp(  #1047 (line in Coconut source)
        b"GET /boom HTTP/1.1\r\n\r\n",  #1048 (line in Coconut source)
        b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n",  #1049 (line in Coconut source)
        settings=_quiet)  #1050 (line in Coconut source)
    assert (  #1052 (line in Coconut source)
        answer.startswith(b"HTTP/1.1 500 ")  #1053 (line in Coconut source)
        and b"Something went wrong" in answer  #1054 (line in Coconut source)
        and answer.endswith(b"Hello!"))  #1055 (line in Coconut source)
    seen: T.List[T.Any] = []  #1057 (line in Coconut source)
    settings = (setServerName)(b"",  #1058 (line in Coconut source)
        ((_coconut_lambda_partial(setOnExceptionResponse,  #1059 (line in Coconut source)
            lambda exc: responseLBS(status404, [], type(exc).__name__.encode()))))(  #1060 (line in Coconut source)
        (setOnException)(lambda req, exc: IO(lambda: ident((), side_effect=lambda _: seen.append((req, type(exc))))), defaultSettings)))  #1058 (line in Coconut source)
    custom = _to_warp(  #1063 (line in Coconut source)
        b"GET /boom HTTP/1.1\r\nConnection: close\r\n\r\n", settings=settings)  #1064 (line in Coconut source)
    assert custom.endswith(b"ZeroDivisionError") and b"Server:" not in custom  #1066 (line in Coconut source)
    assert [(fmap(((lambda _coconut_obj: _coconut_obj.pathInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("pathInfo")), req), exc) for req, exc in seen] == [  #1067 (line in Coconut source)
        (Just(["boom",]), ZeroDivisionError),]  #1068 (line in Coconut source)
# (a second response can't be sent)
    assert _to_warp(b"GET /twice HTTP/1.1\r\n\r\n", settings=_quiet).endswith(  #1071 (line in Coconut source)
        b"\r\n\r\n1")  #1072 (line in Coconut source)
# testWithApplication throws them here
    assert (isinstance)(raised(lambda: unIO(Warp.testWithApplication(  #1075 (line in Coconut source)
        IO.__pure__(app),  #1076 (line in Coconut source)
        lambda port: (bind)(IO(lambda: _talk(port, b"GET /boom HTTP/1.1\r\n\r\n")),  #1077 (line in Coconut source)
            (lambda _: threadDelay(10**6)))))),  #1078 (line in Coconut source)
        ZeroDivisionError)  #1080 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_exceptions)  #1046 (line in Coconut source)


def test_warp_files(tmp_path: T.Any) -> None:  #1083 (line in Coconut source)
    path = tmp_path / "file.txt"  #1084 (line in Coconut source)
    path.write_bytes(b"0123456789")  #1085 (line in Coconut source)
    files = lambda req, respond: respond(  #1086 (line in Coconut source)
        responseFile(  #1087 (line in Coconut source)
            status200, [],  #1088 (line in Coconut source)
            str(path) if req.pathInfo != ["nope",] else "/nope",  #1090 (line in Coconut source)
            nothing if req.pathInfo != ["part",] else Just(FilePart(2, 3, 10))))  #1091 (line in Coconut source)
    get = lambda extra=b"", target=b"/", method=b"GET": _to_warp(  #1094 (line in Coconut source)
        method + b" " + target + b" HTTP/1.1\r\n" + extra + b"Connection: close\r\n\r\n",  #1095 (line in Coconut source)
        served=files  #1096 (line in Coconut source)
        ).split(b"\r\n\r\n", 1)  #1097 (line in Coconut source)
    head, body = get()  #1098 (line in Coconut source)
    modified = next(  #1099 (line in Coconut source)
        (line for line in head.split(b"\r\n") if line.startswith(b"Last-Modified: "))  #1100 (line in Coconut source)
        ).split(b": ")[1]  #1101 (line in Coconut source)
    assert (  #1102 (line in Coconut source)
        body == b"0123456789"  #1103 (line in Coconut source)
        and b"Content-Length: 10" in head  #1104 (line in Coconut source)
        and b"Accept-Ranges: bytes" in head)  #1105 (line in Coconut source)

    def answer(extra: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #1108 (line in Coconut source)
        found, contents = get(extra)  #1109 (line in Coconut source)
        return (found[9:12], contents)  #1110 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None, lambda: {"bytes": lambda: bytes, "_coconut": lambda: _coconut})  #1108 (line in Coconut source)


    assert [answer(extra) for extra in [  #1112 (line in Coconut source)
        b"Range: bytes=2-4\r\n",  #1113 (line in Coconut source)
        b"Range: bytes=7-\r\n",  #1114 (line in Coconut source)
        b"Range: bytes=-2\r\n",  #1115 (line in Coconut source)
        b"Range: bytes=20-\r\n",  #1116 (line in Coconut source)
        b"If-Modified-Since: " + modified + b"\r\n",  #1117 (line in Coconut source)
        b"If-Unmodified-Since: Sat, 01 Jan 2000 00:00:00 GMT\r\n",  #1118 (line in Coconut source)
        b"If-Range: Sat, 01 Jan 2000 00:00:00 GMT\r\nRange: bytes=2-4\r\n",  #1119 (line in Coconut source)
        b"If-Range: " + modified + b"\r\nRange: bytes=2-4\r\n"  #1120 (line in Coconut source)
        ]] == [  #1121 (line in Coconut source)
        (b"206", b"234"),  #1122 (line in Coconut source)
        (b"206", b"789"),  #1123 (line in Coconut source)
        (b"206", b"89"),  #1124 (line in Coconut source)
        (b"416", b""),  #1125 (line in Coconut source)
        (b"304", b""),  #1126 (line in Coconut source)
        (b"412", b""),  #1127 (line in Coconut source)
        (b"200", b"0123456789"),  #1128 (line in Coconut source)
        (b"206", b"234")]  #1129 (line in Coconut source)
    assert b"Content-Range: bytes 2-4/10" in get(b"Range: bytes=2-4\r\n")[0]  #1131 (line in Coconut source)
    part_head, part = get(target=b"/part")  #1132 (line in Coconut source)
    assert part == b"234" and b"Content-Range: bytes 2-4/10" in part_head  #1133 (line in Coconut source)
    assert get(target=b"/nope")[0].startswith(b"HTTP/1.1 404 ")  #1134 (line in Coconut source)
    assert get(method=b"HEAD")[1] == b""  #1135 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_files)  #1083 (line in Coconut source)


def test_warp_expect_continue() -> None:  #1138 (line in Coconut source)
    def talk(port: int) -> T.List[bytes]:  #1139 (line in Coconut source)
        with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #1140 (line in Coconut source)
            sock.sendall(  #1141 (line in Coconut source)
                b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nExpect: 100-continue\r\nConnection: close\r\n\r\n")  #1142 (line in Coconut source)
            first = sock.recv(100)  #1144 (line in Coconut source)
            sock.sendall(b"abc")  #1145 (line in Coconut source)
            return [first, b"".join(iter(lambda: sock.recv(65536), b""))]  #1146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #1139 (line in Coconut source)


    first, rest = unIO(withApplication(IO.__pure__(app), lambda port: IO(lambda: talk(port))))  #1148 (line in Coconut source)
    assert first == b"HTTP/1.1 100 Continue\r\n\r\n", _coconut_assert_msg('first == b"HTTP/1.1 100 Continue\\r\\n\\r\\n"', 'first', first)  #1149 (line in Coconut source)
    assert rest.startswith(b"HTTP/1.1 200 OK") and rest.endswith(b"abc")  #1150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_expect_continue)  #1138 (line in Coconut source)


def test_warp_raw_and_timeout() -> None:  #1153 (line in Coconut source)
    assert _to_warp(b"GET /raw HTTP/1.1\r\n\r\nhello") == b"got hello"  #1154 (line in Coconut source)
# (someone who doesn't finish a request is hung up on)
    started = time.monotonic()  #1156 (line in Coconut source)
    assert _to_warp(b"GET / HTTP/1.1\r\n", settings=setTimeout(1, _quiet)) == b""  #1157 (line in Coconut source)
    assert 0.5 < time.monotonic() - started < 4  #1158 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_raw_and_timeout)  #1153 (line in Coconut source)


def test_warp_logger_and_shutdown() -> None:  #1161 (line in Coconut source)
    seen: T.List[T.Any] = []  #1162 (line in Coconut source)
    stop: T.List[T.Any] = []  #1163 (line in Coconut source)
    note = lambda xs, x: IO(lambda: ident((), side_effect=lambda _: xs.append(x)))  #1164 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1165 (line in Coconut source)
    settings = (setInstallShutdownHandler)(_coconut_partial(note, stop), (setBeforeMainLoop)(note(seen, "ready"), (setLogger)(  #1166 (line in Coconut source)
        lambda req, status, size: note(seen, (req.rawPathInfo, status.statusCode, size)), defaultSettings)))  #1167 (line in Coconut source)
    server = threading.Thread(target=lambda: unIO(runSettingsSocket(settings, sock, app)))  #1169 (line in Coconut source)
    server.start()  #1170 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n").endswith(  #1171 (line in Coconut source)
        b"Hello!")  #1172 (line in Coconut source)
    unIO(stop[0])  #1174 (line in Coconut source)
    server.join(5)  #1175 (line in Coconut source)
    assert not server.is_alive()  #1176 (line in Coconut source)
    assert seen == ["ready", (b"/", 200, nothing)]  #1177 (line in Coconut source)
    assert (isinstance)(raised(lambda: _talk(port, b"")), OSError)  #1178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_logger_and_shutdown)  #1161 (line in Coconut source)


def test_warp_tls(tmp_path: T.Any) -> None:  #1181 (line in Coconut source)
    cert, key = str(tmp_path / "cert.pem"), str(tmp_path / "key.pem")  #1182 (line in Coconut source)
    made = subprocess.run([  #1183 (line in Coconut source)
        "openssl",  #1184 (line in Coconut source)
        "req",  #1185 (line in Coconut source)
        "-x509",  #1186 (line in Coconut source)
        "-newkey",  #1187 (line in Coconut source)
        "rsa:2048",  #1188 (line in Coconut source)
        "-nodes",  #1189 (line in Coconut source)
        "-keyout",  #1190 (line in Coconut source)
        key,  #1191 (line in Coconut source)
        "-out",  #1192 (line in Coconut source)
        cert,  #1193 (line in Coconut source)
        "-days",  #1194 (line in Coconut source)
        "2",  #1195 (line in Coconut source)
        "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost"],  #1196 (line in Coconut source)
        capture_output=True) if shutil.which("openssl") else None  #1197 (line in Coconut source)
    if made is None or made.returncode != 0:  #1198 (line in Coconut source)
        pytest.skip("there's no openssl to make a certificate with")  #1199 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1200 (line in Coconut source)
    server = unIO(forkIO(runTLSSocket(tlsSettings(cert, key), _quiet, sock, websocketsOr(  #1201 (line in Coconut source)
        defaultConnectionOptions,  #1202 (line in Coconut source)
        lambda pending: (bind)(acceptRequest(pending)  #1203 (line in Coconut source)
            , (lambda connection: (bind)(receiveData(str, connection), _coconut_partial(sendTextData, connection)))),  #1204 (line in Coconut source)
        lambda req, respond: respond(  #1206 (line in Coconut source)
            responseLBS(status200, [], show(req.isSecure).encode()))))))  #1207 (line in Coconut source)
    url = Client.parseRequest_(f"https://localhost:{port}/")  #1210 (line in Coconut source)
    trusting = unIO(  #1211 (line in Coconut source)
        Client.newManager(  #1212 (line in Coconut source)
            mkManagerSettings(lambda: ssl.create_default_context(cafile=cert))))  #1213 (line in Coconut source)
    assert (  #1216 (line in Coconut source)
        [unIO(Client.httpLbs(url, trusting)).responseBody for _ in range(3)]  #1217 (line in Coconut source)
        == [b"True",] * 3)  #1218 (line in Coconut source)
# (a certificate that isn't trusted is refused, and so is one for another host)
    unverified: T.Any = raised(lambda: unIO(Client.httpLbs(url, unIO(newTlsManager))))  #1221 (line in Coconut source)
    assert (isinstance)(unverified.content, Client.InternalException)  #1222 (line in Coconut source)
    elsewhere: T.Any = raised(  #1223 (line in Coconut source)
        lambda: unIO(Client.httpLbs(url._replace(host=b"127.0.0.1"), trusting)))  #1224 (line in Coconut source)
    assert (isinstance)(elsewhere.content, Client.InternalException)  #1226 (line in Coconut source)
# a WebSocket over TLS
    trusted = Wuss.Config(lambda: ssl.create_default_context(cafile=cert))  #1228 (line in Coconut source)
    page = Wuss.runSecureClientWithConfig("localhost", port, "/", trusted, defaultConnectionOptions, [], lambda connection:  #1229 (line in Coconut source)
        ((seqM)(sendTextData(connection, "x" * 100000), receiveData(str, connection))))  #1230 (line in Coconut source)
    assert unIO(page) == "x" * 100000  #1232 (line in Coconut source)
# and what isn't TLS doesn't stop the server
    assert b"HTTP" not in _talk(port, b"GET / HTTP/1.0\r\n\r\n")  #1234 (line in Coconut source)
    assert unIO(Client.httpLbs(url, trusting)).responseBody == b"True"  #1235 (line in Coconut source)
    unIO(killThread(server))  #1236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_tls)  #1181 (line in Coconut source)


def test_warp_can_be_killed() -> None:  #1239 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1240 (line in Coconut source)
    thread = unIO(forkIO(runSettingsSocket(defaultSettings, sock, app)))  #1241 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.0\r\n\r\n").endswith(b"Hello!")  #1242 (line in Coconut source)
    unIO(killThread(thread))  #1243 (line in Coconut source)
    unIO(threadDelay(200000))  #1244 (line in Coconut source)
    assert (unIO)(getRequestBodyChunk(defaultRequest)) == b""  #1245 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_can_be_killed)  #1239 (line in Coconut source)
