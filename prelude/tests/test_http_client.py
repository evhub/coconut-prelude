#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x41330a10

# Compiled with Coconut version 3.4.0-post_dev20
# This file was compiled from ../../prelude-source/tests/test_http_client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for http-client, http-client-tls, and http-conduit, with Warp as the server."""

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
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #4 (line in Coconut source)


from prelude import Just  #7 (line in Coconut source)
from prelude import IO  #7 (line in Coconut source)
from prelude import bind  #7 (line in Coconut source)
from prelude import mapM_  #7 (line in Coconut source)
from prelude import maybe  #7 (line in Coconut source)
from prelude import nothing  #7 (line in Coconut source)
from prelude import show  #7 (line in Coconut source)
from prelude import unIO  #7 (line in Coconut source)
from prelude.base.do_notation import do  #8 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #9 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import ResourceT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #11 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #12 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #13 (line in Coconut source)
from prelude.Data.Conduit import fuse  #13 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #13 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #14 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkLazy  #14 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #14 (line in Coconut source)
import prelude.Data.Conduit.Combinators as Conduits  #15 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #16 (line in Coconut source)
from prelude.Data.IORef import newIORef  #16 (line in Coconut source)
from prelude.Data.IORef import readIORef  #16 (line in Coconut source)
from prelude.Data.Monoid import Sum  #17 (line in Coconut source)
from prelude.Network.HTTP.Client import ConnectionFailure  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import HttpExceptionRequest  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import InvalidUrlException  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import ResponseTimeoutException  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import StatusCodeException  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import TooManyRedirects  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import brConsume  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import brRead  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import getUri  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest_  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrlThrow  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import responseOpenHistory  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import responseTimeoutMicro  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import setQueryString  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import streamFile  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import urlEncodedBody  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import withResponse  #18 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import addPartHeaders  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import formDataBodyWithBoundary  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partBS  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFile  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFileRequestBody  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFileSource  #44 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFileSourceChunked  #44 (line in Coconut source)
import prelude.Network.HTTP.Conduit as C  #53 (line in Coconut source)
from prelude.Network.HTTP import Simple  #54 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #55 (line in Coconut source)
from prelude.Network.HTTP.Types import status302  #55 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #55 (line in Coconut source)
from prelude.Network.HTTP.Types import status500  #55 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCookie  #56 (line in Coconut source)
from prelude.Network.Mime import defaultMimeLookup  #57 (line in Coconut source)
from prelude.Network.Mime import fileNameExtensions  #57 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #58 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #58 (line in Coconut source)
from prelude.Network.Wai import responseStream  #58 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplication  #59 (line in Coconut source)
from prelude.tests.helpers import raised  #60 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def _app(req: T.Any, respond: T.Any) -> T.Any:  #63 (line in Coconut source)
    _coconut_case_match_to_0 = req.pathInfo  #64 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #65 (line in Coconut source)
    if TYPE_CHECKING:  #65 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #65 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #65 (line in Coconut source)
        _coconut_case_match_check_0 = True  #65 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #65 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"] = consumeRequestBodyStrict(req) `bind` (body => respond(responseLBS(status200, [\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
        return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: respond(responseLBS(status200, [  #65 (line in Coconut source)
            ("X-Method", req.requestMethod), ("X-Length", show(req.requestBodyLength).encode())]  #66 (line in Coconut source)
            , body))))  #67 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #68 (line in Coconut source)
        if not TYPE_CHECKING:  #68 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #68 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #68 (line in Coconut source)
            if TYPE_CHECKING:  #68 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #68 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "headers"):  #68 (line in Coconut source)
                _coconut_case_match_check_0 = True  #68 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #68 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["headers"] = respond(responseLBS(status200, [], b"\\n".join(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #68 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #68 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"\n".join(  #68 (line in Coconut source)
                (k.original + b": " + v for k, v in req.requestHeaders if k.original != b"Host"))))  #69 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #71 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #71 (line in Coconut source)
            if TYPE_CHECKING:  #71 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #71 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "query"):  #71 (line in Coconut source)
                _coconut_case_match_check_0 = True  #71 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #71 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["query"] = respond(responseLBS(status200, [], req.rawQueryString))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #71 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #71 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], req.rawQueryString))  #71 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #72 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #72 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "gzip"):  #72 (line in Coconut source)
                _coconut_case_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #72 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["gzip"] = respond(responseLBS(status200, [("Content-Encoding", "gzip")], gzip.compress(b"unzipped")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #72 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Content-Encoding", "gzip"),], gzip.compress(b"unzipped")))  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #73 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #73 (line in Coconut source)
            if TYPE_CHECKING:  #73 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #73 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #73 (line in Coconut source)
                _coconut_case_match_check_0 = True  #73 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #73 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"] = respond(responseStream(status200, [], (write, _) => mapM_(n => write(b"%d," % n), range(1000))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #73 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #73 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseStream(status200, [], lambda write, _: mapM_(lambda n: write(b"%d," % n), range(1000))))  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #74 (line in Coconut source)
                n = _coconut_sentinel  #74 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "redirect"):  #74 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_0[1]  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_case_match_check_0:  #74 (line in Coconut source)
                n = _coconut_match_set_name_n  #74 (line in Coconut source)
            if _coconut_case_match_check_0 and not (int(n) > 0):  #74 (line in Coconut source)
                _coconut_case_match_check_0 = False  #74 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #74 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["redirect", n] if int(n) > 0 = respond(responseLBS(status302, [\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                assert int(n) > 0  #74 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status302, [  #74 (line in Coconut source)
                ("Location", "/redirect/{_coconut_format_0}".format(_coconut_format_0=(int(n) - 1))), ("Set-Cookie", "seen{_coconut_format_0}=1".format(_coconut_format_0=(n)))]  #75 (line in Coconut source)
                , b""))  #76 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #77 (line in Coconut source)
        if TYPE_CHECKING:  #77 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #77 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "redirect"):  #77 (line in Coconut source)
            _coconut_case_match_check_0 = True  #77 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #77 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["redirect", _] = respond(responseLBS(status200, [], maybe(b"", ident, _cookie(req))))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #77 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], maybe(b"", ident, _cookie(req))))  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #78 (line in Coconut source)
        if not TYPE_CHECKING:  #78 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #78 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #78 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "slow"):  #78 (line in Coconut source)
                _coconut_case_match_check_0 = True  #78 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #78 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["slow"] = threadDelay(10**6) `bind` (_ => respond(responseLBS(status200, [], b"")))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #78 (line in Coconut source)
            return _coconut_tail_call_of((bind))(threadDelay(10**6), (lambda _: respond(responseLBS(status200, [], b""))))  #78 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #79 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #79 (line in Coconut source)
            if TYPE_CHECKING:  #79 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #79 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "json"):  #79 (line in Coconut source)
                _coconut_case_match_check_0 = True  #79 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #79 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["json"] = respond(responseLBS(status200, [], b\'{"name": "Ann", "age": 3}\'))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #79 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #79 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b'{"name": "Ann", "age": 3}'))  #79 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "notjson"):  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #80 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["notjson"] = respond(responseLBS(status200, [], b"{"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"{"))  #80 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "error"):  #81 (line in Coconut source)
                _coconut_case_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #81 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["error"] = respond(responseLBS(status500, [], b"error"))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status500, [], b"error"))  #81 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"missing"))  #82 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_app)  #63 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def _cookie(req: T.Any) -> T.Any:  #85 (line in Coconut source)
    return _coconut_tail_call_of(((lambda value: nothing if value is None else Just(value))))((dict(req.requestHeaders)).get(hCookie))  #85 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cookie)  #85 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #88 (line in Coconut source)

@_coconut_tco  #88 (line in Coconut source)
def _serving(func: _coconut.typing.Callable[[str], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #88 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(withApplication(IO.__pure__(_app), lambda port: IO(lambda: func("http://localhost:{_coconut_format_0}".format(_coconut_format_0=(port))))))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #88 (line in Coconut source)


_manager: Manager = unIO(newManager(defaultManagerSettings))  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)


@_coconut_tco  #94 (line in Coconut source)
def _get(url: str, change: _coconut.typing.Callable[[Request], Request]=ident) -> T.Any:  #94 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(httpLbs(change(parseRequest_(url)), _manager))  #94 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #94 (line in Coconut source)


def test_requests() -> None:  #97 (line in Coconut source)
    def check(url: str) -> None:  #98 (line in Coconut source)
        assert _get(url + "/echo", _coconut_partial(urlEncodedBody, [(b"a", b"x y"), (b"b", b"&")])).responseBody == b"a=x%20y&b=%26"  #99 (line in Coconut source)
        assert ((dict)(_get("POST " + url + "/echo").responseHeaders)).get(mk(b"X-Method")) == b"POST"  #100 (line in Coconut source)
        assert _get(url + "/gzip").responseBody == b"unzipped"  #101 (line in Coconut source)
        assert _get(url + "/query?a=b%20c").responseBody == b"?a=b%20c"  #102 (line in Coconut source)
        assert _get(url + "/query", _coconut_partial(setQueryString, [(b"a", Just(b"b c")), (b"d", nothing)])).responseBody == b"?a=b%20c&d"  #103 (line in Coconut source)
        assert _get(url + "/nope").responseStatus == status404  #104 (line in Coconut source)
        assert _get(url + "/stream").responseBody.count(b",") == 1000  #105 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, {"str": lambda: str})  #98 (line in Coconut source)


    _serving(check)  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_requests)  #97 (line in Coconut source)


def test_redirects() -> None:  #109 (line in Coconut source)
    def check(url: str) -> None:  #110 (line in Coconut source)
        cookies = _get(url + "/redirect/3").responseBody.split(b";")  #111 (line in Coconut source)
        assert sorted(cookies) == [b"seen1=1", b"seen2=1", b"seen3=1"]  #112 (line in Coconut source)
        assert _get(url + "/redirect/3", ((lambda _coconut_obj: _coconut_obj._replace(redirectCount=0)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", redirectCount=0))).responseStatus == status302  #113 (line in Coconut source)
        failure: T.Any = raised(lambda: _get(url + "/redirect/3", ((lambda _coconut_obj: _coconut_obj._replace(redirectCount=2)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", redirectCount=2))))  #114 (line in Coconut source)
        assert (isinstance)(failure, HttpExceptionRequest) and (isinstance)(failure.content, TooManyRedirects)  #115 (line in Coconut source)
        history = unIO(responseOpenHistory(parseRequest_(url + "/redirect/2"), _manager))  #116 (line in Coconut source)
        assert [getUri(req).uriPath for req, _res in history.hrRedirects] == ["/redirect/2", "/redirect/1"]  #117 (line in Coconut source)
        assert getUri(history.hrFinalRequest).uriPath == "/redirect/0"  #118 (line in Coconut source)
        assert b"".join(unIO(brConsume(history.hrFinalResponse.responseBody))).count(b"seen") == 2  #119 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, {"str": lambda: str})  #110 (line in Coconut source)


    _serving(check)  #120 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #109 (line in Coconut source)


def _content(func: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #123 (line in Coconut source)
    failure: T.Any = raised(func)  #124 (line in Coconut source)
    assert (isinstance)(failure, HttpExceptionRequest)  #125 (line in Coconut source)
    return failure.content  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #123 (line in Coconut source)


def test_failures() -> None:  #129 (line in Coconut source)
    def check(url: str) -> None:  #130 (line in Coconut source)
        assert (isinstance)(_content(lambda: _get(url + "/slow", _coconut.operator.methodcaller("_replace", responseTimeout=responseTimeoutMicro(50000)))), ResponseTimeoutException)  #131 (line in Coconut source)
        failure = _content(lambda: unIO((bind)(parseUrlThrow(url + "/nope"), _coconut_complex_partial(httpLbs, {1: _manager}, 2, ()))))  #132 (line in Coconut source)
        assert (isinstance)(failure, StatusCodeException) and b"missing" in failure  #133 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, {"str": lambda: str})  #130 (line in Coconut source)


    _serving(check)  #134 (line in Coconut source)
    assert (isinstance)(_content(lambda: _get("http://localhost:1/")), ConnectionFailure)  #135 (line in Coconut source)
    assert (isinstance)(raised(lambda: parseRequest_("ftp://a")), InvalidUrlException)  #136 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #129 (line in Coconut source)


def test_streaming(tmp_path: T.Any) -> None:  #139 (line in Coconut source)
    path = tmp_path / "sent"  #140 (line in Coconut source)
    path.write_bytes(b"0123456789" * 10000)  #141 (line in Coconut source)
    def check(url: str) -> None:  #142 (line in Coconut source)
        pieces = unIO(withResponse(parseRequest_(url + "/stream"), _manager, lambda res: brConsume(res.responseBody)))  #143 (line in Coconut source)
        assert b"".join(pieces).endswith(b"998,999,")  #144 (line in Coconut source)
        first = unIO(withResponse(parseRequest_(url + "/stream"), _manager, lambda res: brRead(res.responseBody)))  #145 (line in Coconut source)
        assert first.startswith(b"0,")  #146 (line in Coconut source)
        sent = _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=unIO(streamFile(str(path)))))  #147 (line in Coconut source)
        assert sent.responseBody == path.read_bytes()  #148 (line in Coconut source)
        both = (_coconut_op_U3c_U3e)(RequestBodyBS(b"a"), RequestBodyBS(b"b"))  #149 (line in Coconut source)
        assert _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=both)).responseBody == b"ab"  #150 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, {"str": lambda: str})  #142 (line in Coconut source)


    _serving(check)  #151 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streaming)  #139 (line in Coconut source)


def test_multipart(tmp_path: T.Any) -> None:  #154 (line in Coconut source)
    path = tmp_path / 'a"b.txt'  #155 (line in Coconut source)
    path.write_bytes(b"file")  #156 (line in Coconut source)
    parts = [  #157 (line in Coconut source)
        partBS("a", b"1"),  #158 (line in Coconut source)
        addPartHeaders(partFile("f", str(path)), [("X-A", "b"),]),  #159 (line in Coconut source)
        partFileSource("g", str(path)),  #160 (line in Coconut source)
        partFileRequestBody("h", "h.png", RequestBodyBS(b"png"))]  #161 (line in Coconut source)
    expected = b"\r\n".join([  #163 (line in Coconut source)
        b"--XX", b'Content-Disposition: form-data; name="a"', b"", b"1", b"--XX",  #164 (line in Coconut source)
        b'Content-Disposition: form-data; name="f"; filename="a%22b.txt"', b"Content-Type: text/plain", b"X-A: b", b"", b"file", b"--XX",  #165 (line in Coconut source)
        b'Content-Disposition: form-data; name="g"; filename="a%22b.txt"', b"Content-Type: text/plain", b"", b"file", b"--XX",  #166 (line in Coconut source)
        b'Content-Disposition: form-data; name="h"; filename="h.png"', b"Content-Type: image/png", b"", b"png", b"--XX--", b""])  #167 (line in Coconut source)
    def check(url: str) -> None:  #169 (line in Coconut source)
        @_coconut_tco  #170 (line in Coconut source)
        def send(sent: T.Any) -> T.Any:  #170 (line in Coconut source)
            return _coconut_tail_call_of(unIO)((bind)(formDataBodyWithBoundary(b"XX", sent, parseRequest_(url + "/echo")), _coconut_complex_partial(httpLbs, {1: _manager}, 2, ())))  #170 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(send, None, {"T": lambda: T})  #170 (line in Coconut source)


        res = send(parts)  #171 (line in Coconut source)
        assert res.responseBody == expected, _coconut_assert_msg('res.responseBody == expected', 'res.responseBody', res.responseBody, 'expected', expected)  #172 (line in Coconut source)
        assert dict(res.responseHeaders)[mk(b"X-Length")] == b"KnownLength %d" % len(expected)  #173 (line in Coconut source)
# (if any part's length isn't known, neither is that of all of it)
        chunked = send([partFileSourceChunked("g", str(path)),])  #175 (line in Coconut source)
        assert dict(chunked.responseHeaders)[mk(b"X-Length")] == b"ChunkedBody" and b"\r\n\r\nfile\r\n" in chunked.responseBody  #176 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, {"str": lambda: str})  #169 (line in Coconut source)


    _serving(check)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multipart)  #154 (line in Coconut source)


def test_mime() -> None:  #180 (line in Coconut source)
    assert [defaultMimeLookup(name) for name in ["a.html", "a.tar.gz", "a.PNG", "a", "a.b.js"]] == [  #181 (line in Coconut source)
        b"text/html", b"application/x-tgz", b"image/png", b"application/octet-stream", defaultMimeLookup("a.js")]  #182 (line in Coconut source)
    assert fileNameExtensions("foo.tar.gz") == ["tar.gz", "gz"]  #184 (line in Coconut source)


# http-conduit:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mime)  #180 (line in Coconut source)


class User(_coconut.typing.NamedTuple("User", [("name", 'str'), ("age", 'int')])):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ('name', 'age')  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        name: str  #189 (line in Coconut source)
        age: int  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #189 (line in Coconut source)


def test_simple() -> None:  #192 (line in Coconut source)
    def check(url: str) -> None:  #193 (line in Coconut source)
        get = lambda path, change=ident: unIO(Simple.httpLBS(change(parseRequest_(url + path))))  #194 (line in Coconut source)
        assert Simple.getResponseStatusCode(get("/nope")) == 404  #195 (line in Coconut source)
        assert Simple.getResponseBody(unIO(Simple.httpJSON(User, parseRequest_(url + "/json")))) == User("Ann", 3)  #196 (line in Coconut source)
        assert (isinstance)(raised(lambda: unIO(Simple.httpJSON(int, parseRequest_(url + "/json")))), Simple.JSONConversionException)  #197 (line in Coconut source)
        assert (isinstance)(raised(lambda: unIO(Simple.httpJSON(int, parseRequest_(url + "/notjson")))), Simple.JSONParseException)  #198 (line in Coconut source)
        assert get("/echo", _coconut_partial(Simple.setRequestBodyJSON, User("Ann", 3))).responseBody == b'{"name":"Ann","age":3}'  #199 (line in Coconut source)
        shown = get("/headers", _coconut_base_compose(_coconut_partial(Simple.setRequestHeader, "X-A", ["1", "2"]), (_coconut_partial(Simple.addRequestHeader, "X-B", "é"), 0, False)))  #200 (line in Coconut source)
        assert [line for line in shown.responseBody.split(b"\n") if line.startswith(b"X-")] == [b"X-B: \xc3\xa9", b"X-A: 1", b"X-A: 2"]  #201 (line in Coconut source)
        query = _coconut_base_compose(_coconut_partial(Simple.setRequestQueryString, [(b"a", Just(b"1")),]), (_coconut_partial(Simple.addToRequestQueryString, [(b"b", nothing),]), 0, False))  #202 (line in Coconut source)
        assert get("/query", query).responseBody == b"?b&a=1"  #203 (line in Coconut source)
        assert unIO(Simple.httpNoBody(parseRequest_(url + "/json"))).responseBody == ()  #204 (line in Coconut source)
        sized = _coconut_partial(Simple.setRequestBodySource, 6, yieldMany([b"abc", b"", b"def"]))  #205 (line in Coconut source)
        assert get("/echo", sized).responseBody == b"abcdef"  #206 (line in Coconut source)
        assert unIO(Simple.httpSink(parseRequest_(url + "/stream"), const(sinkLazy))).count(b",") == 1000  #207 (line in Coconut source)
        source = Simple.httpSource(parseRequest_(url + "/json"), Simple.getResponseBody)  #208 (line in Coconut source)
        assert b"".join(unIO(runResourceT(runConduit((fuse)(source, sinkList))))) == b'{"name": "Ann", "age": 3}'  #209 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, {"str": lambda: str})  #193 (line in Coconut source)


    _serving(check)  #210 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simple)  #192 (line in Coconut source)


def test_simple_requests() -> None:  #213 (line in Coconut source)
    req = (  #214 (line in Coconut source)
        (Simple.setRequestProxy)(Just(Proxy(b"localhost", 3128)),  #223 (line in Coconut source)
        (Simple.setRequestBearerAuth)(b"token",  #222 (line in Coconut source)
        (Simple.setRequestHeaders)([("A", "1"), ("B", "2")],  #221 (line in Coconut source)
        (Simple.setRequestSecure)(True,  #220 (line in Coconut source)
        (Simple.setRequestPath)("/d",  #219 (line in Coconut source)
        (Simple.setRequestPort)(81,  #218 (line in Coconut source)
        (Simple.setRequestHost)("example.org",  #217 (line in Coconut source)
        (Simple.setRequestMethod)("PUT",  #216 (line in Coconut source)
        parseRequest_("http://example.com/a?b=c"))))))))))  #215 (line in Coconut source)
    assert show(getUri(req)) == "https://example.org:81/d?b=c"  #225 (line in Coconut source)
    assert Simple.getRequestHeader("b", req) == [b"2",]  #226 (line in Coconut source)
    assert Simple.getRequestHeader("Authorization", req) == [b"Bearer token",]  #227 (line in Coconut source)
    assert Simple.getRequestQueryString(req) == [(b"b", Just(b"c")),]  #228 (line in Coconut source)
    assert (req.method, req.proxy) == (b"PUT", Just(Proxy(b"localhost", 3128)))  #229 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simple_requests)  #213 (line in Coconut source)


def test_conduit() -> None:  #232 (line in Coconut source)
    @do  #233 (line in Coconut source)
    async def download(url: str) -> ResourceT[IO, T.Any]:  #234 (line in Coconut source)
        res = await C.http(parseRequest_(url + "/stream"), _manager)  #235 (line in Coconut source)
        return runConduit((fuse)(res.responseBody, Conduits.foldMap(_coconut_base_compose(len, (Sum, 0, False)))))  #236 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(download, None, {"str": lambda: str, "ResourceT": lambda: ResourceT, "IO": lambda: IO, "T": lambda: T})  #233 (line in Coconut source)


    def check(url: str) -> None:  #237 (line in Coconut source)
        assert unIO(runResourceT(download(url))) == Sum(len("".join(("{_coconut_format_0},".format(_coconut_format_0=(n)) for n in range(1000)))))  #238 (line in Coconut source)
        assert unIO(C.simpleHttp(url + "/json")).startswith(b"{")  #239 (line in Coconut source)
        assert (isinstance)(_content(lambda: unIO(C.simpleHttp(url + "/error"))), StatusCodeException)  #240 (line in Coconut source)
        chunked = C.requestBodySourceChunked(yieldMany([b"a", b"bc"]))  #241 (line in Coconut source)
        assert _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=chunked)).responseBody == b"abc"  #242 (line in Coconut source)
# what a source has allocated is freed once it's been sent
        freed = unIO(newIORef(0))  #244 (line in Coconut source)
        source = bracketP(IO.__pure__([b"x", b"y"]), lambda _: modifyIORef(freed, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), yieldMany)  #245 (line in Coconut source)
        assert _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=C.requestBodySource(2, source))).responseBody == b"xy"  #246 (line in Coconut source)
        assert unIO(readIORef(freed)) == 1  #247 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, {"str": lambda: str})  #237 (line in Coconut source)


    _serving(check)  #248 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conduit)  #232 (line in Coconut source)
