#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9ceaf075

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_wai.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for wai, wai-extra, warp, and the middleware."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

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
import prelude.Network.HTTP.Client as Client  #36 (line in Coconut source)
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
import prelude.Network.Wai.Handler.Warp as Warp  #83 (line in Coconut source)
from prelude.Network.Wai.Handler.WebSockets import websocketsOr  #84 (line in Coconut source)
from prelude.Network.WebSockets import acceptRequest  #85 (line in Coconut source)
from prelude.Network.WebSockets import defaultConnectionOptions  #85 (line in Coconut source)
from prelude.Network.WebSockets import receiveData  #85 (line in Coconut source)
from prelude.Network.WebSockets import sendTextData  #85 (line in Coconut source)
import prelude.Wuss as Wuss  #91 (line in Coconut source)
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
    if not TYPE_CHECKING:  #227 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #227 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 0:  #227 (line in Coconut source)
        if TYPE_CHECKING:  #227 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #227 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #227 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 0):  #227 (line in Coconut source)
            _coconut_case_match_check_0 = True  #227 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #227 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case []\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #227 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #227 (line in Coconut source)
        return _coconut_tail_call_of(respond)(  #227 (line in Coconut source)
            responseLBS(status200, [("Content-Type", "text/plain"),], b"Hello!"))  #228 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #230 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #230 (line in Coconut source)
            if TYPE_CHECKING:  #230 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #230 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #230 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #230 (line in Coconut source)
                _coconut_case_match_check_0 = True  #230 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #230 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #230 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #230 (line in Coconut source)
            return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req),  #230 (line in Coconut source)
                (lambda body: respond(responseLBS(status200, [], body))))  #231 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #233 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #233 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #233 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "show"):  #233 (line in Coconut source)
                _coconut_case_match_check_0 = True  #233 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #233 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["show"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #233 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #233 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b" ".join([  #233 (line in Coconut source)
                req.requestMethod,  #234 (line in Coconut source)
                req.rawPathInfo,  #235 (line in Coconut source)
                req.rawQueryString,  #236 (line in Coconut source)
                *(b"%b=%b" % (k.original, v) for k, v in req.requestHeaders)])))  #237 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #239 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #239 (line in Coconut source)
            if TYPE_CHECKING:  #239 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #239 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #239 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "long"):  #239 (line in Coconut source)
                _coconut_case_match_check_0 = True  #239 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #239 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["long"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #239 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #239 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #239 (line in Coconut source)
                responseLBS(status200, [("Content-Type", "text/html"),], b"long " * 1000))  #240 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #242 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #242 (line in Coconut source)
            if TYPE_CHECKING:  #242 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #242 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #242 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #242 (line in Coconut source)
                _coconut_case_match_check_0 = True  #242 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #242 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #242 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #242 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseStream(status200, [("Content-Type", "text/plain"),], lambda write, flush: (  #242 (line in Coconut source)
                mapM_(lambda n: (bind)(write(b"%d," % n), (lambda _: flush)), range(5)))))  #243 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #245 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #245 (line in Coconut source)
            if TYPE_CHECKING:  #245 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #245 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #245 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "cookie"):  #245 (line in Coconut source)
                _coconut_case_match_check_0 = True  #245 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #245 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["cookie"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #245 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #245 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #245 (line in Coconut source)
                responseLBS(status200, [("Set-Cookie", "a=1; Path=/"),], b""))  #246 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #248 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #248 (line in Coconut source)
            if TYPE_CHECKING:  #248 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #248 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #248 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "ignore"):  #248 (line in Coconut source)
                _coconut_case_match_check_0 = True  #248 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #248 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["ignore"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #248 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #248 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"ignored"))  #248 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #249 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #249 (line in Coconut source)
            if TYPE_CHECKING:  #249 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #249 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #249 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "twice"):  #249 (line in Coconut source)
                _coconut_case_match_check_0 = True  #249 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #249 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["twice"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #249 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #249 (line in Coconut source)
            return _coconut_tail_call_of((bind))(respond(responseLBS(status200, [], b"1")),  #249 (line in Coconut source)
                (lambda _: respond(responseLBS(status200, [], b"2"))))  #250 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #252 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #252 (line in Coconut source)
            if TYPE_CHECKING:  #252 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #252 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #252 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "raw"):  #252 (line in Coconut source)
                _coconut_case_match_check_0 = True  #252 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #252 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["raw"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #252 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #252 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseRaw(lambda receive, send:  #252 (line in Coconut source)
                ((bind)(receive, (lambda data: send(b"got " + data))))  #253 (line in Coconut source)
                , responseLBS(status404, [], b"")))  #254 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  # type: ignore  #255 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  # type: ignore  #255 (line in Coconut source)
            if TYPE_CHECKING:  # type: ignore  #255 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  # type: ignore  #255 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  # type: ignore  #255 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "boom"):  # type: ignore  #255 (line in Coconut source)
                _coconut_case_match_check_0 = True  # type: ignore  #255 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  # type: ignore  #255 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["boom"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  # type: ignore  #255 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  # type: ignore  #255 (line in Coconut source)
            return _coconut_tail_call_of(IO)(lambda: 1 / 0)  # type: ignore  #255 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"What?"))  #256 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(app)  #225 (line in Coconut source)


@_coconut_tco  #259 (line in Coconut source)
def ask(  #259 (line in Coconut source)
    tried: T.Any,  #260 (line in Coconut source)
    path: str,  #261 (line in Coconut source)
    method: str="GET",  #262 (line in Coconut source)
    headers: T.Any=(),  #263 (line in Coconut source)
    body: bytes=b""  #264 (line in Coconut source)
    ) -> SResponse:  #265 (line in Coconut source)
    _coconut_where_bare_0 = defaultRequest._replace(requestMethod=method.encode(), requestHeaders=[  #272 (line in Coconut source)
        (_CI(name), value.encode()) for name, value in headers])  #273 (line in Coconut source)
    _coconut_where_sent_0 = SRequest(setPath(_coconut_where_bare_0, path), body)  #275 (line in Coconut source)


    return _coconut_tail_call_of((unIO))(  #266 (line in Coconut source)
        (runSession)(  #269 (line in Coconut source)
        (srequest)(_coconut_where_sent_0)  #268 (line in Coconut source)
        , tried))  #269 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(ask)  #259 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _CI(name: str) -> T.Any:  #278 (line in Coconut source)
    return _coconut_tail_call_of(mk)(name.encode())  #278 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_CI)  #278 (line in Coconut source)


@_coconut_tco  #281 (line in Coconut source)
def header(name: str, res: SResponse) -> _coconut.typing.Optional[bytes]:  #281 (line in Coconut source)
    return _coconut_tail_call_of(dict(res.simpleHeaders).get)(_CI(name))  #281 (line in Coconut source)


# Wai itself:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #281 (line in Coconut source)


def test_responses() -> None:  #287 (line in Coconut source)
    res = responseLBS(status200, [("X-A", "b"),], b"body")  #288 (line in Coconut source)
    assert responseStatus(res) == status200  #289 (line in Coconut source)
    assert responseHeaders(mapResponseHeaders(lambda hs: [*hs, (_CI("X-C"), b"d")], res)) == [  #290 (line in Coconut source)
        (_CI("X-A"), b"b"), (_CI("X-C"), b"d")]  #291 (line in Coconut source)
    assert (  #293 (line in Coconut source)
        responseStatus(  #294 (line in Coconut source)
            mapResponseStatus(  #295 (line in Coconut source)
                const(status404), responseRaw(lambda _, _send: IO.__pure__(()), res)))  #296 (line in Coconut source)
        == status404)  #299 (line in Coconut source)
    assert (  #301 (line in Coconut source)
        ask(  #302 (line in Coconut source)
            lambda _req, respond: respond(  #303 (line in Coconut source)
                responseBuilder(status201, [], (_coconut_op_U3c_U3e)(byteString(b"a"), byteString(b"b")))),  #304 (line in Coconut source)
            "/"  #306 (line in Coconut source)
        ).simpleBody  #307 (line in Coconut source)
        == b"ab")  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_responses)  #287 (line in Coconut source)


def test_show_request() -> None:  #312 (line in Coconut source)
    shown = show(setPath(defaultRequest, "/a%20b/c?d=e&f"))  #313 (line in Coconut source)
    assert 'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"' in shown, TYPE_CHECKING or _coconut_assert_msg('\'rawPathInfo = "/a%20b/c", rawQueryString = "?d=e&f"\' in shown', 'shown', shown)  #314 (line in Coconut source)
    assert 'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]' in shown, TYPE_CHECKING or _coconut_assert_msg('\'pathInfo = ["a b","c"], queryString = [("d",Just "e"),("f",Nothing)]\' in shown', 'shown', shown)  #315 (line in Coconut source)
    assert "requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown, TYPE_CHECKING or _coconut_assert_msg('"requestBody = <IO ByteString>, vault = <Vault>, requestBodyLength = KnownLength 0}" in shown', 'shown', shown)  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_show_request)  #312 (line in Coconut source)


def test_basic_middleware() -> None:  #324 (line in Coconut source)
    shout = modifyResponse(_coconut_partial(mapResponseStatus, const(status201)))  #325 (line in Coconut source)
    assert ask(shout(app), "/").simpleStatus == status201  #326 (line in Coconut source)
    assert (  #327 (line in Coconut source)
        ask(ifRequest(lambda req: req.pathInfo == ["x",], shout)(app), "/").simpleStatus  #328 (line in Coconut source)
        == status200)  #329 (line in Coconut source)
    assert (  #331 (line in Coconut source)
        ask(modifyRequest(_coconut_complex_partial(setPath, {1: "/echo"}, 2, ()))(app), "/", body=b"abc").simpleBody  #332 (line in Coconut source)
        == b"abc")  #333 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_middleware)  #324 (line in Coconut source)


@do  #337 (line in Coconut source)
@_coconut_lazy_annotated  #338 (line in Coconut source)
async def _session() -> Session[Unit]:  #338 (line in Coconut source)
    res = await request(setPath(defaultRequest, "/"))  #339 (line in Coconut source)
    await assertStatus(200, res)  #340 (line in Coconut source)
    await assertContentType("text/plain", res)  #341 (line in Coconut source)
    await assertBody(b"Hello!", res)  #342 (line in Coconut source)
    await assertBodyContains(b"ell", res)  #343 (line in Coconut source)
    await assertNoHeader("X-A", res)  #344 (line in Coconut source)
    await assertNoClientCookieExists("no cookie", b"a")  #345 (line in Coconut source)
    cookie = await request(setPath(defaultRequest, "/cookie"))  #346 (line in Coconut source)
    await assertHeader("Set-Cookie", b"a=1; Path=/", cookie)  #347 (line in Coconut source)
    await assertClientCookieExists("cookie", b"a")  #348 (line in Coconut source)
    await assertClientCookieValue("value", b"a", b"1")  #349 (line in Coconut source)
    shown = await request(setPath(defaultRequest, "/show"))  #350 (line in Coconut source)
    await assertBody(b"GET /show  Cookie=a=1", shown)  #351 (line in Coconut source)
    await deleteClientCookie(b"a")  #352 (line in Coconut source)
    again = await request(setPath(defaultRequest, "/show"))  #353 (line in Coconut source)
    return assertBody(b"GET /show ", again)  #354 (line in Coconut source)



def test_session() -> None:  #357 (line in Coconut source)
    assert unIO(runSession(_session(), app)) == ()  #358 (line in Coconut source)
    failing = (bind)(request(setPath(defaultRequest, "/")), _coconut_partial(assertStatus, 404))  #359 (line in Coconut source)
    failure = raised(lambda: unIO(runSession(failing, app)))  #360 (line in Coconut source)
    assert "Expected status code 404, but received 200" in str(failure)  #361 (line in Coconut source)


# Headers and forms:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_session)  #357 (line in Coconut source)


def test_header() -> None:  #367 (line in Coconut source)
    assert contentLength([(_CI("content-length"), b"12"),]) == Just(12)  #368 (line in Coconut source)
    assert contentLength([(_CI("Content-Length"), b"-1"),]) == nothing  #369 (line in Coconut source)
    assert replaceHeader("A", b"2", [(_CI("a"), b"1"), (_CI("b"), b"1")]) == [  #370 (line in Coconut source)
        (_CI("A"), b"2"), (_CI("b"), b"1")]  #371 (line in Coconut source)
    assert parseQValueList(b"gzip, br;q=0.5, x;q=0, y;q=1.000, z;q=2") == [  #373 (line in Coconut source)
        (b"gzip", Just(1000)),  #374 (line in Coconut source)
        (b"br", Just(500)),  #375 (line in Coconut source)
        (b"x", Just(0)),  #376 (line in Coconut source)
        (b"y", Just(1000)),  #377 (line in Coconut source)
        (b"z", nothing)]  #378 (line in Coconut source)
    assert parseContentType(b'text/html; charset="utf-8"; x=y') == (  #380 (line in Coconut source)
        b"text/html", [(b"charset", b"utf-8"), (b"x", b"y")])  #381 (line in Coconut source)
    assert parseHttpAccept(b"text/*;q=0.5, */*;q=0.5, text/html, text/plain;q=0.5") == [  #383 (line in Coconut source)
        b"text/html", b"text/plain", b"text/*", b"*/*"]  #384 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_header)  #367 (line in Coconut source)


_FORM = b"\r\n".join([  #388 (line in Coconut source)
    b"ignored",  #389 (line in Coconut source)
    b"--XX",  #390 (line in Coconut source)
    b'Content-Disposition: form-data; name="a"',  #391 (line in Coconut source)
    b"",  #392 (line in Coconut source)
    b"1\r\n2--X",  #393 (line in Coconut source)
    b"--XX",  #394 (line in Coconut source)
    b'Content-Disposition: form-data; name="f"; filename="f.txt"',  #395 (line in Coconut source)
    b"Content-Type: text/plain",  #396 (line in Coconut source)
    b"",  #397 (line in Coconut source)
    b"contents\r\n",  #398 (line in Coconut source)
    b"--XX",  #399 (line in Coconut source)
    b'content-disposition: form-data; name="g"; filename=""',  #400 (line in Coconut source)
    b"",  #401 (line in Coconut source)
    b"",  #402 (line in Coconut source)
    b"--XX--",  #403 (line in Coconut source)
    b"ignored"])  #404 (line in Coconut source)


@_coconut_tco  #408 (line in Coconut source)
def _form_request(  #408 (line in Coconut source)
    body: bytes,  #409 (line in Coconut source)
    size: int,  #410 (line in Coconut source)
    content_type: str="multipart/form-data; boundary=XX"  #411 (line in Coconut source)
    ) -> Request:  #412 (line in Coconut source)
    _coconut_where_pieces_0 = iter([body[i:i + size] for i in range(0, len(body), size)])  #418 (line in Coconut source)


    return _coconut_tail_call_of(setRequestBodyChunks)(IO(lambda: next(_coconut_where_pieces_0, b"")), defaultRequest._replace(  #413 (line in Coconut source)
        requestMethod=b"POST",  #414 (line in Coconut source)
        requestHeaders=[(_CI("Content-Type"), content_type.encode()),],  #415 (line in Coconut source)
        requestBodyLength=ChunkedBody()))  #416 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_form_request)  #408 (line in Coconut source)


@pytest.mark.parametrize("size", [1, 2, 3, 7, 50, 1000])  #421 (line in Coconut source)
@_coconut_lazy_annotated  #422 (line in Coconut source)
def test_multipart(size: int) -> None:  #422 (line in Coconut source)
    fields, files = unIO(parseRequestBody(lbsBackEnd, _form_request(_FORM, size)))  #423 (line in Coconut source)
    assert fields == [(b"a", b"1\r\n2--X"),]  #424 (line in Coconut source)
    assert files == [  #425 (line in Coconut source)
        (b"f", FileInfo(b"f.txt", b"text/plain", b"contents\r\n")),  #426 (line in Coconut source)
        (b"g", FileInfo(b"", b"application/octet-stream", b""))]  #427 (line in Coconut source)



def test_form_limits() -> None:  #431 (line in Coconut source)
    parse = lambda options, body=_FORM: raised(  #432 (line in Coconut source)
        lambda: unIO(parseRequestBodyEx(options, lbsBackEnd, _form_request(body, 10))))  #433 (line in Coconut source)
    assert (  #435 (line in Coconut source)
        (isinstance)(  #437 (line in Coconut source)
        parse(setMaxRequestParmsSize(3, defaultParseRequestBodyOptions)),  #436 (line in Coconut source)
        MaxParamSizeExceeded))  #437 (line in Coconut source)
    assert (  #439 (line in Coconut source)
        (isinstance)(  #441 (line in Coconut source)
        parse(setMaxRequestNumFiles(1, defaultParseRequestBodyOptions)),  #440 (line in Coconut source)
        MaxFileNumberExceeded))  #441 (line in Coconut source)
    assert (  #443 (line in Coconut source)
        (isinstance)(  #445 (line in Coconut source)
        parse(setMaxRequestFileSize(5, defaultParseRequestBodyOptions)),  #444 (line in Coconut source)
        MaxFileSizeExceeded))  #445 (line in Coconut source)
    long_name = _FORM.replace(b'name="a"', b'name="' + b"a" * 33 + b'"')  #447 (line in Coconut source)
    assert (isinstance)(parse(defaultParseRequestBodyOptions, long_name), ParamNameTooLong)  #448 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_form_limits)  #431 (line in Coconut source)


def test_urlencoded_and_others() -> None:  #451 (line in Coconut source)
    form = _form_request(  #452 (line in Coconut source)
        b"a=1&b=x+y%26", 4, "application/x-www-form-urlencoded; charset=utf-8")  #453 (line in Coconut source)
    assert unIO(parseRequestBody(lbsBackEnd, form)) == (  #455 (line in Coconut source)
        [(b"a", b"1"), (b"b", b"x y&")], [])  #456 (line in Coconut source)
    assert (  #458 (line in Coconut source)
        unIO(parseRequestBody(lbsBackEnd, _form_request(b"{}", 4, "application/json")))  #459 (line in Coconut source)
        == ([], []))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_urlencoded_and_others)  #451 (line in Coconut source)


def test_temp_files() -> None:  #464 (line in Coconut source)
    @_coconut_tco  #465 (line in Coconut source)
    def use(state: T.Any) -> IO[(_coconut.typing.Tuple[str, bytes])]:  #465 (line in Coconut source)
        parsed = parseRequestBody(_coconut_partial(tempFileBackEnd, state), _form_request(_FORM, 10))  #466 (line in Coconut source)
        @_coconut_tco  #467 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #467 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #467 (line in Coconut source)
            if TYPE_CHECKING:  #467 (line in Coconut source)
                _coconut_match_set_name_files = _coconut.unmatched  #467 (line in Coconut source)
                files = _coconut.unmatched  #467 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #468 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #467 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #467 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, files))', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #467 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #467 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, files))', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)
            _coconut_match_set_name_files = _coconut_match_temp_0[1]  #467 (line in Coconut source)
            if _coconut_match_kwargs:  #467 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, files))', _coconut_match_args, _coconut_match_kwargs)  #467 (line in Coconut source)
            files = _coconut_match_set_name_files  #467 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #467 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, files))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #467 (line in Coconut source)
            return _coconut_tail_call_of(IO)(  #468 (line in Coconut source)
                    lambda: (files[0][1].fileContent, _read(files[0][1].fileContent)))  #469 (line in Coconut source)

        return _coconut_tail_call_of((bind))(parsed, (_coconut_lambda_0))  #467 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(use, None, lambda: {"T": lambda: T, "IO": lambda: IO, "_coconut": lambda: _coconut, "str": lambda: str, "bytes": lambda: bytes})  #465 (line in Coconut source)


    path, contents = unIO(runResourceT(withInternalState(use)))  #473 (line in Coconut source)
    assert contents == b"contents\r\n", TYPE_CHECKING or _coconut_assert_msg('contents == b"contents\\r\\n"', 'contents', contents)  #474 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: _read(path)), FileNotFoundError)  #475 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_temp_files)  #464 (line in Coconut source)


def _read(path: str) -> bytes:  #478 (line in Coconut source)
    with open(path, "rb") as f:  #479 (line in Coconut source)
        return f.read()  #480 (line in Coconut source)


# Middleware:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read)  #478 (line in Coconut source)


def test_headers_middleware() -> None:  #486 (line in Coconut source)
    added = addHeaders([("X-Frame-Options", "DENY"),])(app)  #487 (line in Coconut source)
    assert header("x-frame-options", ask(added, "/")) == b"DENY"  #488 (line in Coconut source)
    assert (  #489 (line in Coconut source)
        header(  #490 (line in Coconut source)
            "x-frame-options",  #491 (line in Coconut source)
            ask(modifyResponse(stripHeader("X-Frame-Options"))(added), "/"))  #492 (line in Coconut source)
        is None)  #494 (line in Coconut source)
    head = ask(autohead(app), "/", "HEAD")  #496 (line in Coconut source)
    assert (head.simpleBody, header("Content-Type", head)) == (b"", b"text/plain")  #497 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_headers_middleware)  #486 (line in Coconut source)


def test_overrides() -> None:  #500 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "POST").simpleBody.startswith(  #501 (line in Coconut source)
        b"PUT /show")  #502 (line in Coconut source)
    assert ask(methodOverride(app), "/show?_method=PUT", "GET").simpleBody.startswith(  #504 (line in Coconut source)
        b"GET /show")  #505 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #507 (line in Coconut source)
    assert ask(  #508 (line in Coconut source)
        methodOverridePost(app), "/show", "POST", form, b"_method=DELETE&a=b"  #509 (line in Coconut source)
        ).simpleBody.startswith(b"DELETE")  #510 (line in Coconut source)
    assert (  #511 (line in Coconut source)
        ask(  #512 (line in Coconut source)
            methodOverridePost(app), "/echo", "POST", form, b"_method=DELETE&a=b"  #513 (line in Coconut source)
        ).simpleBody  #514 (line in Coconut source)
        == b"_method=DELETE&a=b")  #515 (line in Coconut source)
    assert (  #517 (line in Coconut source)
        b"Accept=text/x"  #518 (line in Coconut source)
        in ask(  #519 (line in Coconut source)
            acceptOverride(app), "/show?_accept=text/x", headers=[("Accept", "a/b"),]  #520 (line in Coconut source)
        ).simpleBody)  #521 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_overrides)  #500 (line in Coconut source)


def test_redirects() -> None:  #525 (line in Coconut source)
    res = ask(forceSSL(app), "/a?b=c", headers=[("Host", "example.com"),])  #526 (line in Coconut source)
    assert (res.simpleStatus.statusCode, header("Location", res)) == (  #527 (line in Coconut source)
        301, b"https://example.com/a?b=c")  #528 (line in Coconut source)
    assert (  #530 (line in Coconut source)
        ask(  #531 (line in Coconut source)
            forceSSL(app),  #532 (line in Coconut source)
            "/",  #533 (line in Coconut source)
            headers=[("Host", "example.com"), ("X-Forwarded-Proto", "https")]  #534 (line in Coconut source)
        ).simpleBody  #535 (line in Coconut source)
        == b"Hello!")  #536 (line in Coconut source)
    www = redirectWWW("https://example.com/", app)  #538 (line in Coconut source)
    assert (  #539 (line in Coconut source)
        header("Location", ask(www, "/", headers=[("Host", "www.example.com"),]))  #540 (line in Coconut source)
        == b"https://example.com/")  #541 (line in Coconut source)
    assert ask(www, "/", headers=[("Host", "example.com"),]).simpleBody == b"Hello!"  #543 (line in Coconut source)
    clean = cleanPath(  #544 (line in Coconut source)
        lambda path: Left(b"/clean") if path == ["dirty",] else Right(path),  #545 (line in Coconut source)
        b"http://a",  #546 (line in Coconut source)
        const(app))  #547 (line in Coconut source)
    assert header("Location", ask(clean, "/dirty?x=y")) == b"http://a/clean?x=y"  #549 (line in Coconut source)
    assert ask(clean, "/").simpleBody == b"Hello!"  #550 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #525 (line in Coconut source)


def test_routing_middleware() -> None:  #553 (line in Coconut source)
    assert ask(healthCheck(app), "/_healthz").simpleBody == b"-"  #554 (line in Coconut source)
    urls = mapUrls((_coconut_op_U3c_U7c_U3e)(mount("api", app), mount("a", mountRoot(app))))  #555 (line in Coconut source)
    assert ask(urls, "/api/show").simpleBody == b"GET /show "  #556 (line in Coconut source)
    assert ([  #557 (line in Coconut source)
            ask(urls, path).simpleStatus.statusCode  #559 (line in Coconut source)
            for path in ["/a", "/api/", "/nope", "/"]]  #560 (line in Coconut source)
        == [200, 404, 404, 404])  #562 (line in Coconut source)
    hosts = vhost(  #564 (line in Coconut source)
        [(lambda req: req.requestHeaderHost == Just(b"a.com"), app),],  #565 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [], b"other")))  #566 (line in Coconut source)
    assert [ask(hosts, "/", headers=[("Host", host),]).simpleBody for host in ["a.com", "b.com"]] == [  #568 (line in Coconut source)
        b"Hello!", b"other"]  #569 (line in Coconut source)
    rewritten = rewritePureWithQueries(  #571 (line in Coconut source)
        lambda paths, _headers: (["show", *paths[0][1:]][:1], paths[1])  #572 (line in Coconut source)
        )(app)  #573 (line in Coconut source)
    assert ask(rewritten, "/old?a=b").simpleBody == b"GET /show ?a=b"  #574 (line in Coconut source)
    assert ask(rewriteRoot("show")(app), "/").simpleBody == b"GET /show "  #575 (line in Coconut source)
    selection = (_coconut_op_U3c_U3e)(selectMiddlewareOnRawPathInfo(b"/", addHeaders([("X", "1"),])), selectMiddlewareOn(  #576 (line in Coconut source)
        const(True), addHeaders([("X", "2"),])))  #577 (line in Coconut source)
    assert ([  #579 (line in Coconut source)
            header("X", ask(selectMiddleware(selection)(app), path))  #581 (line in Coconut source)
            for path in ["/", "/show"]]  #582 (line in Coconut source)
        == [b"1", b"2"])  #584 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_routing_middleware)  #553 (line in Coconut source)


def test_real_ip() -> None:  #588 (line in Coconut source)
    remote = lambda req, respond: respond(  #589 (line in Coconut source)
        responseLBS(status200, [], req.remoteHost.host.encode()))  #590 (line in Coconut source)
    from_proxy = modifyRequest(  #592 (line in Coconut source)
        lambda req: req._replace(remoteHost=req.remoteHost._replace(host="127.0.0.1")))  #593 (line in Coconut source)
    forwarded = [("X-Forwarded-For", "6.6.6.6, 1.2.3.4, 10.0.0.1"),]  #595 (line in Coconut source)
    assert (  #596 (line in Coconut source)
        ask(from_proxy(realIp(remote)), "/", headers=forwarded).simpleBody == b"1.2.3.4")  #597 (line in Coconut source)
    from_elsewhere = modifyRequest(  #599 (line in Coconut source)
        lambda req: req._replace(remoteHost=req.remoteHost._replace(host="9.9.9.9")))  #600 (line in Coconut source)
    assert (  #602 (line in Coconut source)
        ask(from_elsewhere(realIp(remote)), "/", headers=forwarded).simpleBody  #603 (line in Coconut source)
        == b"9.9.9.9")  #604 (line in Coconut source)
    local = Local.local(responseLBS(status404, [], b""))  #606 (line in Coconut source)
    assert ask(from_proxy(local(app)), "/").simpleBody == b"Hello!"  #607 (line in Coconut source)
    assert ask(from_elsewhere(local(app)), "/").simpleStatus == status404  #608 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_real_ip)  #588 (line in Coconut source)


def test_basic_auth() -> None:  #611 (line in Coconut source)
    protected = basicAuth(  #612 (line in Coconut source)
        lambda user, password: IO.__pure__((user, password) == (b"ann", b"s:cret")), "Realm"  #613 (line in Coconut source)
        )(app)  #614 (line in Coconut source)
    refused = ask(protected, "/")  #615 (line in Coconut source)
    assert (refused.simpleStatus.statusCode, header("WWW-Authenticate", refused)) == (  #616 (line in Coconut source)
        401, b'Basic realm="Realm"')  #617 (line in Coconut source)
    assert (  #619 (line in Coconut source)
        ask(  #620 (line in Coconut source)
            protected, "/", headers=[("Authorization", "Basic YW5uOnM6Y3JldA=="),]  #621 (line in Coconut source)
        ).simpleBody  #622 (line in Coconut source)
        == b"Hello!")  #623 (line in Coconut source)
    assert (  #625 (line in Coconut source)
        ask(  #626 (line in Coconut source)
            protected, "/", headers=[("Authorization", "Basic YW5uOng="),]  #627 (line in Coconut source)
        ).simpleStatus.statusCode  #628 (line in Coconut source)
        == 401)  #629 (line in Coconut source)
    assert extractBasicAuth(b"basic YW5uOnM6Y3JldA==") == Just((b"ann", b"s:cret"))  #631 (line in Coconut source)
    assert extractBasicAuth(b"Bearer abc") == nothing  #632 (line in Coconut source)
    assert extractBearerAuth(b"Bearer abc") == Just(b"abc")  #633 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_basic_auth)  #611 (line in Coconut source)


def test_gzip(tmp_path: T.Any) -> None:  #636 (line in Coconut source)
    accepts = [("Accept-Encoding", "deflate, gzip"),]  #637 (line in Coconut source)
    zipped = Gzip.gzip(defaultGzipSettings)(app)  #638 (line in Coconut source)
    res = ask(zipped, "/long", headers=accepts)  #639 (line in Coconut source)
    assert (header("Content-Encoding", res), header("Vary", res)) == (  #640 (line in Coconut source)
        b"gzip", b"Accept-Encoding")  #641 (line in Coconut source)
    assert gzip.decompress(res.simpleBody) == b"long " * 1000  #643 (line in Coconut source)
    assert (  #644 (line in Coconut source)
        gzip.decompress(ask(zipped, "/stream", headers=accepts).simpleBody)  #645 (line in Coconut source)
        == b"0,1,2,3,4,")  #646 (line in Coconut source)
    untouched = [  #648 (line in Coconut source)
        ask(zipped, "/long"),  #649 (line in Coconut source)
        ask(zipped, "/", headers=accepts),  #650 (line in Coconut source)
        ask(zipped, "/long", headers=[("Accept-Encoding", "gzip;q=0"),])]  #651 (line in Coconut source)
    assert [header("Content-Encoding", res) for res in untouched] == [None,] * 3  #653 (line in Coconut source)
    assert header("Vary", untouched[0]) == b"Accept-Encoding"  #654 (line in Coconut source)
    page = tmp_path / "page.html"  #655 (line in Coconut source)
    page.write_bytes(b"page " * 1000)  #656 (line in Coconut source)
    files = lambda _req, respond: respond(  #657 (line in Coconut source)
        responseFile(status200, [("Content-Type", "text/html"),], str(page)))  #658 (line in Coconut source)
    serve = lambda how: ask(  #660 (line in Coconut source)
        Gzip.gzip(GzipSettings(gzipFiles=how))(files), "/", headers=accepts)  #661 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipIgnore())) is None  #663 (line in Coconut source)
    cache = tmp_path / "cache"  #664 (line in Coconut source)
    results = [  #665 (line in Coconut source)
        serve(GzipCompress()),  #666 (line in Coconut source)
        serve(GzipCacheFolder(str(cache))),  #667 (line in Coconut source)
        serve(GzipCacheFolder(str(cache)))]  #668 (line in Coconut source)
    assert [gzip.decompress(res.simpleBody) for res in results] == [b"page " * 1000,] * 3  #670 (line in Coconut source)
    assert len(list(cache.iterdir())) == 1  #671 (line in Coconut source)
    assert header("Content-Encoding", serve(GzipPreCompressed(GzipIgnore()))) is None  #672 (line in Coconut source)
    (tmp_path / "page.html.gz").write_bytes(gzip.compress(b"made before"))  #673 (line in Coconut source)
    assert (  #674 (line in Coconut source)
        gzip.decompress(serve(GzipPreCompressed(GzipIgnore())).simpleBody)  #675 (line in Coconut source)
        == b"made before")  #676 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_gzip)  #636 (line in Coconut source)


def test_static(tmp_path: T.Any) -> None:  #680 (line in Coconut source)
    root = tmp_path / "root"  #681 (line in Coconut source)
    root.mkdir()  #682 (line in Coconut source)
    (root / "a.css").write_text("css")  #683 (line in Coconut source)
    (root / "b.exe").write_text("exe")  #684 (line in Coconut source)
    (root / "index.html").write_text("index")  #685 (line in Coconut source)
    (tmp_path / "secret.css").write_text("secret")  #686 (line in Coconut source)
    served = staticPolicy((_coconut_op_U3e_U2d_U3e)((_coconut_op_U3e_U2d_U3e)(  #687 (line in Coconut source)
        noDots(), ((_coconut_op_U3c_U7c_U3e)(  #688 (line in Coconut source)
        hasSuffix(".css"), only([("", "index.html"),])))),  #689 (line in Coconut source)
        addBase(str(root)))  #690 (line in Coconut source)
        )(app)  #691 (line in Coconut source)
    css = ask(served, "/a.css")  #692 (line in Coconut source)
    assert (css.simpleBody, header("Content-Type", css)) == (  #693 (line in Coconut source)
        b"css", b"text/css; charset=utf-8")  #694 (line in Coconut source)
    assert ask(served, "/").simpleBody == b"index"  #696 (line in Coconut source)
    missing = [  #697 (line in Coconut source)
        "/b.exe",  #698 (line in Coconut source)
        "/../secret.css",  #699 (line in Coconut source)
        "/%2e%2e/secret.css",  #700 (line in Coconut source)
        "/..%2fsecret.css",  #701 (line in Coconut source)
        "//etc/a.css",  #702 (line in Coconut source)
        "/a.css%00.css",  #703 (line in Coconut source)
        "/nope.css"]  #704 (line in Coconut source)
    assert [ask(served, path).simpleBody for path in missing] == [b"What?",] * len(  #706 (line in Coconut source)
        missing)  #707 (line in Coconut source)
    assert ask(served, "/a.css", "POST").simpleBody == b"What?"  #709 (line in Coconut source)
    streamed = ask(streamFile(served), "/a.css")  #710 (line in Coconut source)
    assert (streamed.simpleBody, header("Content-Length", streamed)) == (b"css", b"3")  #711 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static)  #680 (line in Coconut source)


def test_cors() -> None:  #714 (line in Coconut source)
    assert (  #715 (line in Coconut source)
        header(  #716 (line in Coconut source)
            "Access-Control-Allow-Origin",  #717 (line in Coconut source)
            ask(simpleCors(app), "/", headers=[("Origin", "http://a"),]))  #718 (line in Coconut source)
        == b"*")  #720 (line in Coconut source)
    assert header("Access-Control-Allow-Origin", ask(simpleCors(app), "/")) is None  #722 (line in Coconut source)
    chosen = cors(const(Just(simpleCorsResourcePolicy._replace(  #723 (line in Coconut source)
        corsOrigins=Just(([b"http://a",], True)),  #724 (line in Coconut source)
        corsMethods=[b"PUT",],  #725 (line in Coconut source)
        corsRequestHeaders=["X-Token",],  #726 (line in Coconut source)
        corsExposedHeaders=Just(["X-Total",]),  #727 (line in Coconut source)
        corsMaxAge=Just(60),  #728 (line in Coconut source)
        corsVaryOrigin=True  #729 (line in Coconut source)
        ))))(app)  #730 (line in Coconut source)
    res = ask(chosen, "/", headers=[("Origin", "http://a"),])  #731 (line in Coconut source)
    assert [header(name, res) for name in [  #732 (line in Coconut source)
        "Access-Control-Allow-Origin",  #733 (line in Coconut source)
        "Access-Control-Allow-Credentials",  #734 (line in Coconut source)
        "Vary",  #735 (line in Coconut source)
        "Access-Control-Expose-Headers"  #736 (line in Coconut source)
        ]] == [b"http://a", b"true", b"Origin", b"X-Total"]  #737 (line in Coconut source)
    assert (  #738 (line in Coconut source)
        ask(chosen, "/", headers=[("Origin", "http://b"),]).simpleBody  #739 (line in Coconut source)
        == b"Unsupported origin: http://b")  #740 (line in Coconut source)
    preflight = lambda method, asked: ask(chosen, "/", "OPTIONS", [  #742 (line in Coconut source)
        ("Origin", "http://a"),  #743 (line in Coconut source)
        ("Access-Control-Request-Method", method),  #744 (line in Coconut source)
        ("Access-Control-Request-Headers", asked)])  #745 (line in Coconut source)
    ok = preflight("PUT", "x-token, accept")  #747 (line in Coconut source)
    assert (ok.simpleStatus, header("Access-Control-Allow-Methods", ok), header("Access-Control-Max-Age", ok)) == (  #748 (line in Coconut source)
        status200, b"PUT, GET, HEAD, POST", b"60")  #749 (line in Coconut source)
    assert [preflight(*args).simpleStatus.statusCode for args in [("DELETE", "accept"), ("PUT", "x-other")]] == [  #751 (line in Coconut source)
        400, 400]  #752 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cors)  #714 (line in Coconut source)


def test_size_limit() -> None:  #756 (line in Coconut source)
    limited = requestSizeLimitMiddleware(  #757 (line in Coconut source)
        setMaxLengthForRequest(  #758 (line in Coconut source)
            const(IO.__pure__(Just(10))), defaultRequestSizeLimitSettings)  #759 (line in Coconut source)
        )(app)  #761 (line in Coconut source)
    assert ask(limited, "/echo", body=b"a" * 10).simpleBody == b"a" * 10  #762 (line in Coconut source)
    over = ask(limited, "/echo", body=b"a" * 11)  #763 (line in Coconut source)
    assert (over.simpleStatus.statusCode, over.simpleBody[:15]) == (  #764 (line in Coconut source)
        413, b"Request body to")  #765 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_size_limit)  #756 (line in Coconut source)


def test_timeout() -> None:  #769 (line in Coconut source)
    slow = lambda _req, respond: (bind)(threadDelay(5 * 10**6),  #770 (line in Coconut source)
        (lambda _: respond(responseLBS(status200, [], b""))))  #771 (line in Coconut source)
    assert (  #773 (line in Coconut source)
        ask(  #774 (line in Coconut source)
            Timeout.timeoutAs(responseLBS(status404, [], b"late"), 0)(slow), "/"  #775 (line in Coconut source)
        ).simpleBody  #776 (line in Coconut source)
        == b"late")  #777 (line in Coconut source)
    assert ask(Timeout.timeout(5)(app), "/").simpleBody == b"Hello!"  #779 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_timeout)  #769 (line in Coconut source)


def _logged(output_format: T.Any, path: str, **kwargs: T.Any) -> str:  #782 (line in Coconut source)
    lines: T.List[str] = []  #783 (line in Coconut source)
    settings = RequestLoggerSettings(  #784 (line in Coconut source)
        output_format,  #785 (line in Coconut source)
        destination=Callback_(  #786 (line in Coconut source)
            lambda line: IO(  #787 (line in Coconut source)
                lambda: ident((), side_effect=lambda _: lines.append(line)))))  #788 (line in Coconut source)
    ask(unIO(mkRequestLogger(settings))(app), path, **kwargs)  #792 (line in Coconut source)
    return "".join(lines)  #793 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_logged)  #782 (line in Coconut source)


def test_request_logger() -> None:  #796 (line in Coconut source)
    apache = _logged(  #797 (line in Coconut source)
        Apache(FromHeader()),  #798 (line in Coconut source)
        "/?a=b",  #799 (line in Coconut source)
        headers=[("X-Real-IP", "1.2.3.4"), ("Referer", "r"), ("User-Agent", "u")])  #800 (line in Coconut source)
    assert apache.startswith("1.2.3.4 - - [")  #802 (line in Coconut source)
    assert apache.endswith('] "GET / HTTP/1.0" 200 - "r" "u"\n')  #803 (line in Coconut source)
    custom = CustomOutputFormat(  #804 (line in Coconut source)
        lambda _date, req, status, size: f"{req.rawPathInfo.decode()} {status.statusCode} {show(size)}")  #805 (line in Coconut source)
    assert _logged(custom, "/nope") == "/nope 404 Nothing"  #807 (line in Coconut source)
    form = [("Content-Type", "application/x-www-form-urlencoded"),]  #808 (line in Coconut source)
    hiding = DetailedSettings(  #809 (line in Coconut source)
        useColors=False,  #810 (line in Coconut source)
        mModifyParams=Just(lambda param: nothing if param[0] == b"password" else Just(param)))  #811 (line in Coconut source)
    detailed = _logged(  #813 (line in Coconut source)
        DetailedWithSettings(hiding),  #814 (line in Coconut source)
        "/echo",  #815 (line in Coconut source)
        method="POST",  #816 (line in Coconut source)
        headers=form,  #817 (line in Coconut source)
        body=b"a=1&password=hunter2")  #818 (line in Coconut source)
    assert detailed.startswith(  #820 (line in Coconut source)
        'POST /echo\n  Params: [("a","1")]\n  Accept: \n  Status: 200 OK 0.')  #821 (line in Coconut source)
    assert "hunter2" not in detailed, TYPE_CHECKING or _coconut_assert_msg('"hunter2" not in detailed', 'detailed', detailed)  #823 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_request_logger)  #796 (line in Coconut source)


def test_static_caching(tmp_path: T.Any) -> None:  #826 (line in Coconut source)
    path = tmp_path / "a.css"  #827 (line in Coconut source)
    path.write_text("css")  #828 (line in Coconut source)
    caching = Static.Options(unIO(Static.initCaching(Static.PublicStaticCaching())))  #829 (line in Coconut source)
    served = Static.staticPolicyWithOptions(caching, addBase(str(tmp_path)))(app)  #830 (line in Coconut source)
    first = ask(served, "/a.css")  #831 (line in Coconut source)
    tag, modified = [  #832 (line in Coconut source)
        ((b"" if (__coconut_none_coalesce_0__ := header(name, first)) is None else __coconut_none_coalesce_0__)).decode() for name in ["ETag", "Last-Modified"]]  #833 (line in Coconut source)
    assert (first.simpleBody, header("Cache-Control", first)) == (  #835 (line in Coconut source)
        b"css", b"no-transform,public,max-age=300,s-maxage=900")  #836 (line in Coconut source)
    codes = (lambda: [ask(served, "/a.css", headers=[given,]).simpleStatus.statusCode for given in [  #838 (line in Coconut source)
        ("If-None-Match", tag),  #839 (line in Coconut source)
        ("If-None-Match", f'"other", W/{tag}'),  #840 (line in Coconut source)
        ("If-None-Match", '"other"'),  #841 (line in Coconut source)
        ("If-Modified-Since", modified)]])  #842 (line in Coconut source)
    assert codes() == [304, 304, 200, 304]  #844 (line in Coconut source)
    path.write_text("changed")  #845 (line in Coconut source)
    assert codes()[:3] == [200, 200, 200]  #846 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_static_caching)  #826 (line in Coconut source)


def test_approot() -> None:  #849 (line in Coconut source)
    show_root = lambda req, respond: respond(responseLBS(status200, [], getApproot(req)))  #850 (line in Coconut source)
    host = [("Host", "example.com"),]  #851 (line in Coconut source)
    assert (  #852 (line in Coconut source)
        ask(hardcoded(b"https://a")(show_root), "/", headers=host).simpleBody  #853 (line in Coconut source)
        == b"https://a")  #854 (line in Coconut source)
    assert (  #856 (line in Coconut source)
        ask(fromRequest(show_root), "/", headers=host).simpleBody  #857 (line in Coconut source)
        == b"http://example.com")  #858 (line in Coconut source)
    assert (  #860 (line in Coconut source)
        ask(  #861 (line in Coconut source)
            unIO(envFallbackNamed("NOT_SET_APPROOT"))(show_root), "/", headers=host  #862 (line in Coconut source)
        ).simpleBody  #863 (line in Coconut source)
        == b"http://example.com")  #864 (line in Coconut source)
    assert (isinstance)(raised(lambda: ask(show_root, "/")), ApprootMiddlewareNotSetup)  #866 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_approot)  #849 (line in Coconut source)


def test_combine_headers() -> None:  #869 (line in Coconut source)
    several = [  #870 (line in Coconut source)
        ("Accept", "a/b, "),  #871 (line in Coconut source)
        ("X-A", "1"),  #872 (line in Coconut source)
        ("Vary", "Origin"),  #873 (line in Coconut source)
        ("Accept", "c/d"),  #874 (line in Coconut source)
        ("X-A", "2"),  #875 (line in Coconut source)
        ("Vary", "*")]  #876 (line in Coconut source)
    combined = ask(combineHeaders(defaultCombineSettings)(app), "/show", headers=several)  #878 (line in Coconut source)
    assert combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2", TYPE_CHECKING or _coconut_assert_msg('combined.simpleBody == b"GET /show  Accept=a/b, c/d Vary=* X-A=1 X-A=2"', 'combined.simpleBody', combined.simpleBody)  #879 (line in Coconut source)
    settings = setResponseHeaders(True, (setRequestHeaders)(False, (setHeader)("X-A", regular, (removeHeader)("Vary", defaultCombineSettings))))  #880 (line in Coconut source)
    answer = lambda _req, respond: respond(responseLBS(status200, several, b""))  #883 (line in Coconut source)
    assert ask(combineHeaders(settings)(answer), "/").simpleHeaders == [  #884 (line in Coconut source)
        (_CI("Accept"), b"a/b, c/d"),  #885 (line in Coconut source)
        (_CI("Vary"), b"Origin"),  #886 (line in Coconut source)
        (_CI("Vary"), b"*"),  #887 (line in Coconut source)
        (_CI("X-A"), b"1, 2")]  #888 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_combine_headers)  #869 (line in Coconut source)


def test_jsonp() -> None:  #892 (line in Coconut source)
    answer = lambda _req, respond: respond(  #893 (line in Coconut source)
        responseLBS(  #894 (line in Coconut source)
            status200,  #895 (line in Coconut source)
            [("Content-Type", "application/json"), ("Content-Length", "2")],  #896 (line in Coconut source)
            b"{}"))  #897 (line in Coconut source)
    accepts = [("Accept", "text/javascript"),]  #900 (line in Coconut source)
    called = ask(jsonp(answer), "/?callback=a.f", headers=accepts)  #901 (line in Coconut source)
    assert (called.simpleBody, called.simpleHeaders) == (  #902 (line in Coconut source)
        b"a.f({})", [(_CI("Content-Type"), b"text/javascript"),])  #903 (line in Coconut source)
    unchanged = [  #905 (line in Coconut source)
        ask(jsonp(answer), "/?callback=f"),  #906 (line in Coconut source)
        ask(jsonp(answer), "/?callback=alert(1)//", headers=accepts)]  #907 (line in Coconut source)
    assert [res.simpleBody for res in unchanged] == [b"{}",] * 2  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_jsonp)  #892 (line in Coconut source)


def test_validate_headers() -> None:  #912 (line in Coconut source)
    check = lambda name, value: ask(validateHeadersMiddleware(defaultValidateHeadersSettings)(  #913 (line in Coconut source)
        lambda _req, respond: respond(responseLBS(status200, [(name, value),], b"fine")))  #914 (line in Coconut source)
        , "/").simpleBody  #915 (line in Coconut source)
    assert check("X-A", "a\tb \xe9") == b"fine"  #916 (line in Coconut source)
    reasons = [  #917 (line in Coconut source)
        check(*header).split(b"\n")[1]  #918 (line in Coconut source)
        for header in [("X A", "b"), ("X-A", "b\n"), ("X-A", "b "), ("X(A", "b")]]  #919 (line in Coconut source)
    assert reasons == [  #921 (line in Coconut source)
        b"In header 'X A' with value 'b': Name contains invalid octet 0x20",  #922 (line in Coconut source)
        b"In header 'X-A' with value 'b",  #923 (line in Coconut source)
        b"In header 'X-A' with value 'b ': Value contains trailing whitespace.",  #924 (line in Coconut source)
        b"In header 'X(A' with value 'b': Name contains invalid octet '(' (0x28)"]  #925 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_validate_headers)  #912 (line in Coconut source)


def test_json_logger() -> None:  #929 (line in Coconut source)
    line = _logged(  #930 (line in Coconut source)
        CustomOutputFormatWithDetailsAndHeaders(formatAsJSONWithHeaders),  #931 (line in Coconut source)
        "/nope?a=b&c",  #932 (line in Coconut source)
        headers=[("Cookie", "secret"),])  #933 (line in Coconut source)
    logged = json.loads(line)  #935 (line in Coconut source)
    assert logged["response"] == {  #936 (line in Coconut source)
        "status": 404, "size": None, "body": "What?", "headers": []}  #937 (line in Coconut source)
    sent = logged["request"]  #939 (line in Coconut source)
    assert [sent[key] for key in ["method", "path", "queryString", "size", "httpVersion", "headers"]] == [  #940 (line in Coconut source)
        "GET", "/nope", [["a", "b"], ["c", None]], 0, "1.0", [["Cookie", "-RDCT-"],]]  #941 (line in Coconut source)
    assert (  #943 (line in Coconut source)
        json.loads(_logged(CustomOutputFormatWithDetails(formatAsJSON), "/long"))[  #944 (line in Coconut source)
            "response"  #945 (line in Coconut source)
        ]["body"]  #946 (line in Coconut source)
        is None)  #947 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json_logger)  #929 (line in Coconut source)


def test_vault() -> None:  #951 (line in Coconut source)
    key, other = unIO(newKey()), unIO(newKey())  #952 (line in Coconut source)
    vault = Vault.insert(key, 1, Vault.empty)  #953 (line in Coconut source)
    assert [Vault.lookup(k, vault) for k in [key, other]] == [Just(1), nothing]  #954 (line in Coconut source)
    assert Vault.lookup(key, Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, vault)) == Just(2)  #955 (line in Coconut source)
    assert (  #956 (line in Coconut source)
        Vault.delete(key, vault) == Vault.adjust((_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ())), key, Vault.empty) == Vault.empty)  #957 (line in Coconut source)
    assert (  #959 (line in Coconut source)
        Vault.lookup(key, Vault.union_(vault, Vault.insert(key, 3, Vault.empty)))  #960 (line in Coconut source)
        == Just(1))  #961 (line in Coconut source)
    locker = Vault.lock(key, "x")  #963 (line in Coconut source)
    assert (Vault.unlock(key, locker), Vault.unlock(other, locker)) == (  #964 (line in Coconut source)
        Just("x"), nothing)  #965 (line in Coconut source)


# Events:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_vault)  #951 (line in Coconut source)


def test_event_source() -> None:  #972 (line in Coconut source)
    chan = unIO(newChan)  #973 (line in Coconut source)
    events = [  #974 (line in Coconut source)
        ServerEvent_(Just(b"tick"), Just(b"1"), [b"one\ntwo",]),  #975 (line in Coconut source)
        CommentEvent(b"hi"),  #976 (line in Coconut source)
        RetryEvent(500),  #977 (line in Coconut source)
        CloseEvent()]  #978 (line in Coconut source)
    # (it gets what's written once it's started)
    unIO(forkIO((bind)(threadDelay(50000), (lambda _: mapM_(_coconut_partial(writeChan, chan), events)))))  #981 (line in Coconut source)
    res = ask(eventSourceAppChan(chan), "/")  #982 (line in Coconut source)
    assert res.simpleBody == b"event:tick\nid:1\ndata:one\ndata:two\n\n:hi\n\nretry:500\n\n", TYPE_CHECKING or _coconut_assert_msg('res.simpleBody == b"event:tick\\nid:1\\ndata:one\\ndata:two\\n\\n:hi\\n\\nretry:500\\n\\n"', 'res.simpleBody', res.simpleBody)  #983 (line in Coconut source)
    assert header("Content-Type", res) == b"text/event-stream"  #986 (line in Coconut source)


# Warp:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_event_source)  #972 (line in Coconut source)


def _talk(port: int, *sent: bytes) -> bytes:  #992 (line in Coconut source)
    """Everything that the server says until it closes the connection."""  #993 (line in Coconut source)
    with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #994 (line in Coconut source)
        (  #995 (line in Coconut source)
            (consume)(  #998 (line in Coconut source)
            (map)(sock.sendall, sent)))  #997 (line in Coconut source)
        return b"".join(iter(lambda: sock.recv(65536), b""))  #1000 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_talk)  #992 (line in Coconut source)


@_coconut_tco  #1003 (line in Coconut source)
def _to_warp(  #1003 (line in Coconut source)
    *sent: bytes,  #1004 (line in Coconut source)
    settings: T.Any=defaultSettings,  #1005 (line in Coconut source)
    served: T.Any=app  #1006 (line in Coconut source)
    ) -> bytes:  #1007 (line in Coconut source)
    return _coconut_tail_call_of((unIO))(  #1008 (line in Coconut source)
        withApplicationSettings(  #1009 (line in Coconut source)
            settings, IO.__pure__(served), lambda port: IO(lambda: _talk(port, *sent))))  #1010 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_warp)  #1003 (line in Coconut source)


_quiet = setOnException(lambda _req, _exc: IO.__pure__(()), defaultSettings)  #1016 (line in Coconut source)


def test_warp_keep_alive() -> None:  #1019 (line in Coconut source)
    answers = _to_warp(  #1020 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n",  #1021 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nContent-Length: 3\r\n\r\nabc",  #1022 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nHost: a\r\nTransfer-Encoding: chunked\r\n\r\n3;x=y\r\ndef\r\n1\r\ng\r\n0\r\nTrailer: 1\r\n\r\n",  #1023 (line in Coconut source)
        # (what isn't read is skipped over)
        b"POST /ignore HTTP/1.1\r\nHost: a\r\nContent-Length: 5\r\n\r\nabcde",  #1025 (line in Coconut source)
        b"HEAD /long HTTP/1.1\r\nHost: a\r\n\r\n",  #1026 (line in Coconut source)
        b"GET /stream HTTP/1.1\r\nHost: a\r\nConnection: close\r\n\r\n",  #1027 (line in Coconut source)
        b"GET / HTTP/1.1\r\nHost: a\r\n\r\n")  #1028 (line in Coconut source)
    heads = [piece.split(b"\r\n\r\n")[:2] for piece in answers.split(b"HTTP/1.1 ")[1:]]  #1030 (line in Coconut source)
    assert [head.split(b"\r\n")[0] for head, _body in heads] == [b"200 OK",] * 6  #1031 (line in Coconut source)
    assert [body for _head, body in heads] == [  #1032 (line in Coconut source)
        b"Hello!",  #1033 (line in Coconut source)
        b"abc",  #1034 (line in Coconut source)
        b"defg",  #1035 (line in Coconut source)
        b"ignored",  #1036 (line in Coconut source)
        b"",  #1037 (line in Coconut source)
        b"2\r\n0,\r\n2\r\n1,\r\n2\r\n2,\r\n2\r\n3,\r\n2\r\n4,\r\n0"]  #1038 (line in Coconut source)
    assert b"Content-Length: 5000" in heads[4][0], TYPE_CHECKING or _coconut_assert_msg('b"Content-Length: 5000" in heads[4][0]', 'heads[4][0]', heads[4][0])  #1040 (line in Coconut source)
    assert b"Server: Warp/" in heads[0][0] and b"Date: " in heads[0][0]  #1041 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_keep_alive)  #1019 (line in Coconut source)


def test_warp_http10() -> None:  #1044 (line in Coconut source)
    old = _to_warp(b"GET /stream HTTP/1.0\r\n\r\n")  #1045 (line in Coconut source)
    assert old.startswith(b"HTTP/1.0 200 OK\r\n") and old.endswith(b"\r\n\r\n0,1,2,3,4,")  #1046 (line in Coconut source)
    kept = _to_warp(  #1047 (line in Coconut source)
        b"GET / HTTP/1.0\r\nConnection: keep-alive\r\n\r\n", b"GET / HTTP/1.0\r\n\r\n")  #1048 (line in Coconut source)
    assert kept.count(b"Hello!") == 2 and b"Connection: keep-alive" in kept  #1050 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_http10)  #1044 (line in Coconut source)


@pytest.mark.parametrize("sent, code", [  #1053 (line in Coconut source)
    (b"nonsense\r\n\r\n", 400),  #1054 (line in Coconut source)
    (b"GET / HTTP/2.0\r\n\r\n", 400),  #1055 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nbad header\r\n\r\n", 400),  #1056 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nHost : a\r\n\r\n", 400), (  #1057 (line in Coconut source)
        b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nTransfer-Encoding: chunked\r\n\r\n0\r\n\r\n",  #1059 (line in Coconut source)
        400),  #1060 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nContent-Length: 4\r\n\r\nabcd", 400),  #1062 (line in Coconut source)
    (b"POST /echo HTTP/1.1\r\nContent-Length: +3\r\n\r\nabc", 400),  #1063 (line in Coconut source)
    (b"GET / HTTP/1.1\r\nA: " + b"a" * 100000 + b"\r\n\r\n", 431)],  #1064 (line in Coconut source)
    ids=[  #1065 (line in Coconut source)
    "nonsense", "version", "header", "space", "chunked", "lengths", "sign", "long"])  #1066 (line in Coconut source)
@_coconut_lazy_annotated  #1068 (line in Coconut source)
def test_warp_bad_requests(sent: bytes, code: int) -> None:  #1068 (line in Coconut source)
    answer = _to_warp(sent, b"GET / HTTP/1.1\r\n\r\n", settings=_quiet)  #1069 (line in Coconut source)
    assert answer.startswith(b"HTTP/1.1 %d " % code)  #1070 (line in Coconut source)
    assert answer.count(b"HTTP/1.1 ") == 1  #1071 (line in Coconut source)



def test_warp_exceptions() -> None:  #1074 (line in Coconut source)
    answer = _to_warp(  #1075 (line in Coconut source)
        b"GET /boom HTTP/1.1\r\n\r\n",  #1076 (line in Coconut source)
        b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n",  #1077 (line in Coconut source)
        settings=_quiet)  #1078 (line in Coconut source)
    assert (  #1080 (line in Coconut source)
        answer.startswith(b"HTTP/1.1 500 ")  #1081 (line in Coconut source)
        and b"Something went wrong" in answer  #1082 (line in Coconut source)
        and answer.endswith(b"Hello!"))  #1083 (line in Coconut source)
    seen: T.List[T.Any] = []  #1085 (line in Coconut source)
    settings = (setServerName)(b"",  #1086 (line in Coconut source)
        setOnExceptionResponse(  #1087 (line in Coconut source)
            lambda exc: responseLBS(status404, [], type(exc).__name__.encode()),  #1088 (line in Coconut source)
        (setOnException)(lambda req, exc: IO(lambda: ident((), side_effect=lambda _: seen.append((req, type(exc))))), defaultSettings)))  #1086 (line in Coconut source)
    custom = _to_warp(  #1091 (line in Coconut source)
        b"GET /boom HTTP/1.1\r\nConnection: close\r\n\r\n", settings=settings)  #1092 (line in Coconut source)
    assert custom.endswith(b"ZeroDivisionError") and b"Server:" not in custom  #1094 (line in Coconut source)
    assert [(fmap(((lambda _coconut_obj: _coconut_obj.pathInfo) if TYPE_CHECKING else _coconut.operator.attrgetter("pathInfo")), req), exc) for req, exc in seen] == [  #1095 (line in Coconut source)
        (Just(["boom",]), ZeroDivisionError),]  #1096 (line in Coconut source)
    # (a second response can't be sent)
    assert _to_warp(b"GET /twice HTTP/1.1\r\n\r\n", settings=_quiet).endswith(  #1099 (line in Coconut source)
        b"\r\n\r\n1")  #1100 (line in Coconut source)
    # testWithApplication throws them here
    assert (_coconut.isinstance)(raised(lambda: unIO(Warp.testWithApplication(  #1103 (line in Coconut source)
        IO.__pure__(app),  #1104 (line in Coconut source)
        lambda port: (bind)(IO(lambda: _talk(port, b"GET /boom HTTP/1.1\r\n\r\n")),  #1105 (line in Coconut source)
            (lambda _: threadDelay(10**6)))))),  #1106 (line in Coconut source)
        ZeroDivisionError)  #1108 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_exceptions)  #1074 (line in Coconut source)


def test_warp_files(tmp_path: T.Any) -> None:  #1111 (line in Coconut source)
    path = tmp_path / "file.txt"  #1112 (line in Coconut source)
    path.write_bytes(b"0123456789")  #1113 (line in Coconut source)
    files = lambda req, respond: respond(  #1114 (line in Coconut source)
        responseFile(  #1115 (line in Coconut source)
            status200, [],  #1116 (line in Coconut source)
            str(path) if req.pathInfo != ["nope",] else "/nope",  #1118 (line in Coconut source)
            nothing if req.pathInfo != ["part",] else Just(FilePart(2, 3, 10))))  #1119 (line in Coconut source)
    get = lambda extra=b"", target=b"/", method=b"GET": _to_warp(  #1122 (line in Coconut source)
        method + b" " + target + b" HTTP/1.1\r\n" + extra + b"Connection: close\r\n\r\n",  #1123 (line in Coconut source)
        served=files  #1124 (line in Coconut source)
        ).split(b"\r\n\r\n", 1)  #1125 (line in Coconut source)
    head, body = get()  #1126 (line in Coconut source)
    modified = next(  #1127 (line in Coconut source)
        (line for line in head.split(b"\r\n") if line.startswith(b"Last-Modified: "))  #1128 (line in Coconut source)
        ).split(b": ")[1]  #1129 (line in Coconut source)
    assert (  #1130 (line in Coconut source)
        body == b"0123456789"  #1131 (line in Coconut source)
        and b"Content-Length: 10" in head  #1132 (line in Coconut source)
        and b"Accept-Ranges: bytes" in head)  #1133 (line in Coconut source)

    def answer(extra: bytes) -> (_coconut.typing.Tuple[bytes, bytes]):  #1136 (line in Coconut source)
        found, contents = get(extra)  #1137 (line in Coconut source)
        return (found[9:12], contents)  #1138 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(answer, None, lambda: {"bytes": lambda: bytes, "_coconut": lambda: _coconut})  #1136 (line in Coconut source)


    assert [answer(extra) for extra in [  #1140 (line in Coconut source)
        b"Range: bytes=2-4\r\n",  #1141 (line in Coconut source)
        b"Range: bytes=7-\r\n",  #1142 (line in Coconut source)
        b"Range: bytes=-2\r\n",  #1143 (line in Coconut source)
        b"Range: bytes=20-\r\n",  #1144 (line in Coconut source)
        b"If-Modified-Since: " + modified + b"\r\n",  #1145 (line in Coconut source)
        b"If-Unmodified-Since: Sat, 01 Jan 2000 00:00:00 GMT\r\n",  #1146 (line in Coconut source)
        b"If-Range: Sat, 01 Jan 2000 00:00:00 GMT\r\nRange: bytes=2-4\r\n",  #1147 (line in Coconut source)
        b"If-Range: " + modified + b"\r\nRange: bytes=2-4\r\n"  #1148 (line in Coconut source)
        ]] == [  #1149 (line in Coconut source)
        (b"206", b"234"),  #1150 (line in Coconut source)
        (b"206", b"789"),  #1151 (line in Coconut source)
        (b"206", b"89"),  #1152 (line in Coconut source)
        (b"416", b""),  #1153 (line in Coconut source)
        (b"304", b""),  #1154 (line in Coconut source)
        (b"412", b""),  #1155 (line in Coconut source)
        (b"200", b"0123456789"),  #1156 (line in Coconut source)
        (b"206", b"234")]  #1157 (line in Coconut source)
    assert b"Content-Range: bytes 2-4/10" in get(b"Range: bytes=2-4\r\n")[0]  #1159 (line in Coconut source)
    part_head, part = get(target=b"/part")  #1160 (line in Coconut source)
    assert part == b"234" and b"Content-Range: bytes 2-4/10" in part_head  #1161 (line in Coconut source)
    assert get(target=b"/nope")[0].startswith(b"HTTP/1.1 404 ")  #1162 (line in Coconut source)
    assert get(method=b"HEAD")[1] == b""  #1163 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_files)  #1111 (line in Coconut source)


def test_warp_expect_continue() -> None:  #1166 (line in Coconut source)
    def talk(port: int) -> T.List[bytes]:  #1167 (line in Coconut source)
        with socket.create_connection(("127.0.0.1", port), timeout=5) as sock:  #1168 (line in Coconut source)
            sock.sendall(  #1169 (line in Coconut source)
                b"POST /echo HTTP/1.1\r\nContent-Length: 3\r\nExpect: 100-continue\r\nConnection: close\r\n\r\n")  #1170 (line in Coconut source)
            first = sock.recv(100)  #1172 (line in Coconut source)
            sock.sendall(b"abc")  #1173 (line in Coconut source)
            return [first, b"".join(iter(lambda: sock.recv(65536), b""))]  #1174 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(talk, None, lambda: {"int": lambda: int, "T": lambda: T, "bytes": lambda: bytes})  #1167 (line in Coconut source)


    first, rest = unIO(withApplication(IO.__pure__(app), lambda port: IO(lambda: talk(port))))  #1176 (line in Coconut source)
    assert first == b"HTTP/1.1 100 Continue\r\n\r\n", TYPE_CHECKING or _coconut_assert_msg('first == b"HTTP/1.1 100 Continue\\r\\n\\r\\n"', 'first', first)  #1177 (line in Coconut source)
    assert rest.startswith(b"HTTP/1.1 200 OK") and rest.endswith(b"abc")  #1178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_expect_continue)  #1166 (line in Coconut source)


def test_warp_raw_and_timeout() -> None:  #1181 (line in Coconut source)
    assert _to_warp(b"GET /raw HTTP/1.1\r\n\r\nhello") == b"got hello"  #1182 (line in Coconut source)
    # (someone who doesn't finish a request is hung up on)
    started = time.monotonic()  #1184 (line in Coconut source)
    assert _to_warp(b"GET / HTTP/1.1\r\n", settings=setTimeout(1, _quiet)) == b""  #1185 (line in Coconut source)
    assert 0.5 < time.monotonic() - started < 4  #1186 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_raw_and_timeout)  #1181 (line in Coconut source)


def test_warp_logger_and_shutdown() -> None:  #1189 (line in Coconut source)
    seen: T.List[T.Any] = []  #1190 (line in Coconut source)
    stop: T.List[T.Any] = []  #1191 (line in Coconut source)
    note = lambda xs, x: IO(  #1192 (line in Coconut source)
        lambda: ident((), side_effect=lambda _: xs.append(x)))  #1193 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1195 (line in Coconut source)
    settings = (setInstallShutdownHandler)(_coconut_partial(note, stop), (setBeforeMainLoop)(note(seen, "ready"), (setLogger)(  #1196 (line in Coconut source)
        lambda req, status, size: note(seen, (req.rawPathInfo, status.statusCode, size)), defaultSettings)))  #1197 (line in Coconut source)
    server = threading.Thread(target=lambda: unIO(runSettingsSocket(settings, sock, app)))  #1199 (line in Coconut source)
    server.start()  #1200 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.1\r\nConnection: close\r\n\r\n").endswith(  #1201 (line in Coconut source)
        b"Hello!")  #1202 (line in Coconut source)
    unIO(stop[0])  #1204 (line in Coconut source)
    server.join(5)  #1205 (line in Coconut source)
    assert not server.is_alive()  #1206 (line in Coconut source)
    assert seen == ["ready", (b"/", 200, nothing)]  #1207 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: _talk(port, b"")), OSError)  #1208 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_logger_and_shutdown)  #1189 (line in Coconut source)


def test_warp_tls(tmp_path: T.Any) -> None:  #1211 (line in Coconut source)
    cert, key = str(tmp_path / "cert.pem"), str(tmp_path / "key.pem")  #1212 (line in Coconut source)
    made = subprocess.run([  #1213 (line in Coconut source)
        "openssl",  #1214 (line in Coconut source)
        "req",  #1215 (line in Coconut source)
        "-x509",  #1216 (line in Coconut source)
        "-newkey",  #1217 (line in Coconut source)
        "rsa:2048",  #1218 (line in Coconut source)
        "-nodes",  #1219 (line in Coconut source)
        "-keyout",  #1220 (line in Coconut source)
        key,  #1221 (line in Coconut source)
        "-out",  #1222 (line in Coconut source)
        cert,  #1223 (line in Coconut source)
        "-days",  #1224 (line in Coconut source)
        "2",  #1225 (line in Coconut source)
        "-subj", "/CN=localhost", "-addext", "subjectAltName=DNS:localhost"],  #1226 (line in Coconut source)
        capture_output=True) if shutil.which("openssl") else None  #1227 (line in Coconut source)
    if made is None or made.returncode != 0:  #1228 (line in Coconut source)
        pytest.skip("there's no openssl to make a certificate with")  #1229 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1230 (line in Coconut source)
    server = unIO(forkIO(runTLSSocket(tlsSettings(cert, key), _quiet, sock, websocketsOr(  #1231 (line in Coconut source)
        defaultConnectionOptions,  #1232 (line in Coconut source)
        lambda pending: (bind)(acceptRequest(pending)  #1233 (line in Coconut source)
            , (lambda connection: (bind)(receiveData(str, connection), _coconut_partial(sendTextData, connection)))),  #1234 (line in Coconut source)
        lambda req, respond: respond(  #1236 (line in Coconut source)
            responseLBS(status200, [], show(req.isSecure).encode()))))))  #1237 (line in Coconut source)
    url = Client.parseRequest_(f"https://localhost:{port}/")  #1240 (line in Coconut source)
    trusting = unIO(  #1241 (line in Coconut source)
        Client.newManager(  #1242 (line in Coconut source)
            mkManagerSettings(lambda: ssl.create_default_context(cafile=cert))))  #1243 (line in Coconut source)
    assert (  #1246 (line in Coconut source)
        [unIO(Client.httpLbs(url, trusting)).responseBody for _ in range(3)]  #1247 (line in Coconut source)
        == [b"True",] * 3)  #1248 (line in Coconut source)
    # (a certificate that isn't trusted is refused, and so is one for another host)
    unverified: T.Any = raised(lambda: unIO(Client.httpLbs(url, unIO(newTlsManager))))  #1251 (line in Coconut source)
    assert (isinstance)(unverified.content, Client.InternalException)  #1252 (line in Coconut source)
    elsewhere: T.Any = raised(  #1253 (line in Coconut source)
        lambda: unIO(Client.httpLbs(url._replace(host=b"127.0.0.1"), trusting)))  #1254 (line in Coconut source)
    assert (isinstance)(elsewhere.content, Client.InternalException)  #1256 (line in Coconut source)
    # a WebSocket over TLS
    trusted = Wuss.Config(lambda: ssl.create_default_context(cafile=cert))  #1258 (line in Coconut source)
    page = Wuss.runSecureClientWithConfig("localhost", port, "/", trusted, defaultConnectionOptions, [], lambda connection:  #1259 (line in Coconut source)
        ((seqM)(sendTextData(connection, "x" * 100000), receiveData(str, connection))))  #1260 (line in Coconut source)
    assert unIO(page) == "x" * 100000  #1262 (line in Coconut source)
    # and what isn't TLS doesn't stop the server
    # (the server doesn't read what isn't TLS to its end, so that it can be a reset)
    said: T.List[bytes] = []  #1265 (line in Coconut source)
    refused = raised(lambda: said.append(_talk(port, b"GET / HTTP/1.0\r\n\r\n")))  #1266 (line in Coconut source)
    assert b"HTTP" not in b"".join(said)  #1267 (line in Coconut source)
    assert refused is None or (_coconut.isinstance)(refused, ConnectionResetError)  #1268 (line in Coconut source)
    assert unIO(Client.httpLbs(url, trusting)).responseBody == b"True"  #1269 (line in Coconut source)
    unIO(killThread(server))  #1270 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_tls)  #1211 (line in Coconut source)


def test_warp_can_be_killed() -> None:  #1273 (line in Coconut source)
    port, sock = unIO(openFreePort())  #1274 (line in Coconut source)
    thread = unIO(forkIO(runSettingsSocket(defaultSettings, sock, app)))  #1275 (line in Coconut source)
    assert _talk(port, b"GET / HTTP/1.0\r\n\r\n").endswith(b"Hello!")  #1276 (line in Coconut source)
    unIO(killThread(thread))  #1277 (line in Coconut source)
    unIO(threadDelay(200000))  #1278 (line in Coconut source)
    assert (unIO)(getRequestBodyChunk(defaultRequest)) == b""  #1279 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_warp_can_be_killed)  #1273 (line in Coconut source)
