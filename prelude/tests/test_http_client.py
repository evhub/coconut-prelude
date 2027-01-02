#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xa44b6e0d

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../prelude-source/tests/test_http_client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for http-client, http-client-tls, and http-conduit, with Warp as the server."""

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
from __coconut__ import *  # pyright: ignore[reportAssignmentType, reportWildcardImportFromLibrary]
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
import os  #4 (line in Coconut source)
if TYPE_CHECKING:  #5 (line in Coconut source)
    import typing as T  #5 (line in Coconut source)
else:  #5 (line in Coconut source)
    try:  #5 (line in Coconut source)
        T = _coconut.typing  #5 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #5 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #5 (line in Coconut source)


from prelude import Just  #8 (line in Coconut source)
from prelude import IO  #8 (line in Coconut source)
from prelude import bind  #8 (line in Coconut source)
from prelude import mapM_  #8 (line in Coconut source)
from prelude import maybe  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.operators import _coconut_op_U3c_U3e  #10 (line in Coconut source)
from prelude.Control.Concurrent import threadDelay  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import ResourceT  #12 (line in Coconut source)
from prelude.Control.Monad.Trans.Resource import runResourceT  #12 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #13 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #14 (line in Coconut source)
from prelude.Data.Conduit import fuse  #14 (line in Coconut source)
from prelude.Data.Conduit import runConduit  #14 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkList  #15 (line in Coconut source)
from prelude.Data.Conduit.Combinators import sinkLazy  #15 (line in Coconut source)
from prelude.Data.Conduit.Combinators import yieldMany  #15 (line in Coconut source)
import prelude.Data.Conduit.Combinators as Conduits  #16 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #17 (line in Coconut source)
from prelude.Data.IORef import newIORef  #17 (line in Coconut source)
from prelude.Data.IORef import readIORef  #17 (line in Coconut source)
from prelude.Data.Monoid import Sum  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import ConnectionFailure  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import HttpExceptionRequest  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import InvalidUrlException  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import Manager  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import ResponseTimeoutException  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import StatusCodeException  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import TooManyRedirects  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import brConsume  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import brRead  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import getUri  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest_  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import parseUrlThrow  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import responseOpenHistory  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import responseTimeoutMicro  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import setQueryString  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import streamFile  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import urlEncodedBody  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import withResponse  #19 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import addPartHeaders  #45 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import formDataBodyWithBoundary  #45 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partBS  #45 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFile  #45 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFileRequestBody  #45 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFileSource  #45 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import partFileSourceChunked  #45 (line in Coconut source)
import prelude.Network.HTTP.Conduit as C  #54 (line in Coconut source)
import prelude.Network.HTTP.Simple as Simple  #55 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #56 (line in Coconut source)
from prelude.Network.HTTP.Types import status302  #56 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #56 (line in Coconut source)
from prelude.Network.HTTP.Types import status500  #56 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCookie  #57 (line in Coconut source)
from prelude.Network.Mime import defaultMimeLookup  #58 (line in Coconut source)
from prelude.Network.Mime import fileNameExtensions  #58 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #59 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #59 (line in Coconut source)
from prelude.Network.Wai import responseStream  #59 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplication  #60 (line in Coconut source)
from prelude.tests.helpers import raised  #61 (line in Coconut source)


@_coconut_tco  #64 (line in Coconut source)
def _app(req: T.Any, respond: T.Any) -> T.Any:  #64 (line in Coconut source)
    _coconut_case_match_to_0 = req.pathInfo  #65 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #66 (line in Coconut source)
    if not TYPE_CHECKING:  #66 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #66 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #66 (line in Coconut source)
        if TYPE_CHECKING:  #66 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #66 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #66 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #66 (line in Coconut source)
            _coconut_case_match_check_0 = True  #66 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #66 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #66 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #66 (line in Coconut source)
        return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: respond(responseLBS(status200, [  #66 (line in Coconut source)
            ("X-Method", req.requestMethod),  #67 (line in Coconut source)
            ("X-Length", show(req.requestBodyLength).encode())]  #68 (line in Coconut source)
            , body))))  #69 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #70 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #70 (line in Coconut source)
            if TYPE_CHECKING:  #70 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #70 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #70 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "headers"):  #70 (line in Coconut source)
                _coconut_case_match_check_0 = True  #70 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #70 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["headers"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #70 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #70 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"\n".join(  #70 (line in Coconut source)
                (k.original + b": " + v  #71 (line in Coconut source)
                for k, v in req.requestHeaders  #72 (line in Coconut source)
                if k.original != b"Host"))))  #73 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #75 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "query"):  #75 (line in Coconut source)
                _coconut_case_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["query"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], req.rawQueryString))  #75 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #76 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #76 (line in Coconut source)
            if TYPE_CHECKING:  #76 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #76 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #76 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "gzip"):  #76 (line in Coconut source)
                _coconut_case_match_check_0 = True  #76 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #76 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["gzip"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #76 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #76 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #76 (line in Coconut source)
                responseLBS(  #77 (line in Coconut source)
                    status200, [("Content-Encoding", "gzip"),], gzip.compress(b"unzipped")))  #78 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #81 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #81 (line in Coconut source)
            if TYPE_CHECKING:  #81 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #81 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #81 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #81 (line in Coconut source)
                _coconut_case_match_check_0 = True  #81 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #81 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #81 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #81 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #81 (line in Coconut source)
                responseStream(  #82 (line in Coconut source)
                    status200, [], lambda write, _: mapM_(lambda n: write(b"%d," % n), range(1000))))  #83 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #86 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #86 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #86 (line in Coconut source)
                _coconut_match_set_name_n = _coconut.unmatched  #86 (line in Coconut source)
                n = _coconut.unmatched  #86 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "redirect"):  #86 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_0[1]  #86 (line in Coconut source)
                _coconut_case_match_check_0 = True  #86 (line in Coconut source)
            if _coconut_case_match_check_0:  #86 (line in Coconut source)
                n = _coconut_match_set_name_n  #86 (line in Coconut source)
            if _coconut_case_match_check_0 and not (int(n) > 0):  #86 (line in Coconut source)
                _coconut_case_match_check_0 = False  #86 (line in Coconut source)
                if not TYPE_CHECKING:  #86 (line in Coconut source)
                    _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #86 (line in Coconut source)

            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #86 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["redirect", n]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #86 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #86 (line in Coconut source)
            if TYPE_CHECKING:  #86 (line in Coconut source)
                assert int(n) > 0  #86 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status302, [  #86 (line in Coconut source)
                ("Location", f"/redirect/{int(n) - 1}"), ("Set-Cookie", f"seen{n}=1")]  #87 (line in Coconut source)
                , b""))  #88 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #89 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #89 (line in Coconut source)
            if TYPE_CHECKING:  #89 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #89 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #89 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "redirect"):  #89 (line in Coconut source)
                _coconut_case_match_check_0 = True  #89 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #89 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["redirect", _]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #89 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #89 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #89 (line in Coconut source)
                responseLBS(status200, [], maybe(b"", ident, _cookie(req))))  #90 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #92 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #92 (line in Coconut source)
            if TYPE_CHECKING:  #92 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #92 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #92 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "slow"):  #92 (line in Coconut source)
                _coconut_case_match_check_0 = True  #92 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #92 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["slow"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #92 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #92 (line in Coconut source)
            return _coconut_tail_call_of((bind))(threadDelay(10**6),  #92 (line in Coconut source)
                (lambda _: respond(responseLBS(status200, [], b""))))  #93 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #95 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #95 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #95 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "json"):  #95 (line in Coconut source)
                _coconut_case_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #95 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["json"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b'{"name": "Ann", "age": 3}'))  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #96 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "notjson"):  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #96 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["notjson"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"{"))  #96 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #97 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #97 (line in Coconut source)
            if TYPE_CHECKING:  #97 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #97 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #97 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "error"):  #97 (line in Coconut source)
                _coconut_case_match_check_0 = True  #97 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #97 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["error"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #97 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #97 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status500, [], b"error"))  #97 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"missing"))  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_app)  #64 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def _cookie(req: T.Any) -> T.Any:  #101 (line in Coconut source)
    return _coconut_tail_call_of(((lambda value: nothing if value is None else Just(value))))((  #104 (line in Coconut source)
        dict(req.requestHeaders))  #102 (line in Coconut source)
        .get(hCookie))  #103 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cookie)  #101 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #108 (line in Coconut source)

@_coconut_tco  #108 (line in Coconut source)
def _serving(func: _coconut.typing.Callable[[str], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #108 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #108 (line in Coconut source)
        withApplication(  #109 (line in Coconut source)
            IO.__pure__(_app), lambda port: IO(lambda: func(f"http://localhost:{port}"))))  #110 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #108 (line in Coconut source)


_manager: Manager = unIO(newManager(defaultManagerSettings))  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)


@_coconut_tco  #118 (line in Coconut source)
def _get(url: str, change: _coconut.typing.Callable[[Request], Request]=ident) -> T.Any:  #118 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #118 (line in Coconut source)
        httpLbs(change(parseRequest_(url)), _manager))  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #118 (line in Coconut source)


def test_requests() -> None:  #123 (line in Coconut source)
    def check(url: str) -> None:  #124 (line in Coconut source)
        assert (  #125 (line in Coconut source)
            _get(  #126 (line in Coconut source)
                url + "/echo", _coconut_partial(urlEncodedBody, [(b"a", b"x y"), (b"b", b"&")])  #127 (line in Coconut source)
            ).responseBody  #128 (line in Coconut source)
            == b"a=x%20y&b=%26")  #129 (line in Coconut source)
        assert (  #131 (line in Coconut source)
            ((dict)(  #133 (line in Coconut source)
            _get("POST " + url + "/echo").responseHeaders))  #132 (line in Coconut source)
            .get(mk(b"X-Method"))  #134 (line in Coconut source)
            == b"POST")  #135 (line in Coconut source)
        assert _get(url + "/gzip").responseBody == b"unzipped"  #137 (line in Coconut source)
        assert _get(url + "/query?a=b%20c").responseBody == b"?a=b%20c"  #138 (line in Coconut source)
        assert (  #139 (line in Coconut source)
            _get(  #140 (line in Coconut source)
                url + "/query", _coconut_partial(setQueryString, [(b"a", Just(b"b c")), (b"d", nothing)])  #141 (line in Coconut source)
            ).responseBody  #142 (line in Coconut source)
            == b"?a=b%20c&d")  #143 (line in Coconut source)
        assert _get(url + "/nope").responseStatus == status404  #145 (line in Coconut source)
        assert _get(url + "/stream").responseBody.count(b",") == 1000  #146 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #124 (line in Coconut source)


    _serving(check)  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_requests)  #123 (line in Coconut source)


def test_redirects() -> None:  #151 (line in Coconut source)
    def check(url: str) -> None:  #152 (line in Coconut source)
        cookies = _get(url + "/redirect/3").responseBody.split(b";")  #153 (line in Coconut source)
        assert sorted(cookies) == [b"seen1=1", b"seen2=1", b"seen3=1"]  #154 (line in Coconut source)
        assert (  #155 (line in Coconut source)
            _get(url + "/redirect/3", ((lambda _coconut_obj: _coconut_obj._replace(redirectCount=0)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", redirectCount=0))).responseStatus  #156 (line in Coconut source)
            == status302)  #157 (line in Coconut source)
        failure: T.Any = raised(  #159 (line in Coconut source)
            lambda: _get(url + "/redirect/3", ((lambda _coconut_obj: _coconut_obj._replace(redirectCount=2)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", redirectCount=2))))  #160 (line in Coconut source)
        assert (  #162 (line in Coconut source)
            (isinstance)(failure, HttpExceptionRequest) and  #163 (line in Coconut source)
            (isinstance)(failure.content, TooManyRedirects))  #164 (line in Coconut source)
        history = unIO(responseOpenHistory(parseRequest_(url + "/redirect/2"), _manager))  #166 (line in Coconut source)
        assert [getUri(req).uriPath for req, _res in history.hrRedirects] == [  #167 (line in Coconut source)
            "/redirect/2", "/redirect/1"]  #168 (line in Coconut source)
        assert getUri(history.hrFinalRequest).uriPath == "/redirect/0"  #170 (line in Coconut source)
        assert (  #171 (line in Coconut source)
            b"".join(unIO(brConsume(history.hrFinalResponse.responseBody))).count(  #172 (line in Coconut source)
                b"seen")  #173 (line in Coconut source)
            == 2)  #175 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #152 (line in Coconut source)


    _serving(check)  #178 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #151 (line in Coconut source)


def _content(func: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #181 (line in Coconut source)
    failure: T.Any = raised(func)  #182 (line in Coconut source)
    assert (isinstance)(failure, HttpExceptionRequest)  #183 (line in Coconut source)
    return failure.content  #184 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #181 (line in Coconut source)


def test_failures() -> None:  #187 (line in Coconut source)
    def check(url: str) -> None:  #188 (line in Coconut source)
        assert (  #189 (line in Coconut source)
            (isinstance)(  #195 (line in Coconut source)
            _content(  #190 (line in Coconut source)
                lambda: _get(  #191 (line in Coconut source)
                    url + "/slow", _coconut.operator.methodcaller("_replace", responseTimeout=responseTimeoutMicro(50000)))),  #192 (line in Coconut source)
            ResponseTimeoutException))  #195 (line in Coconut source)
        failure = _content(  #197 (line in Coconut source)
            lambda: unIO((bind)(parseUrlThrow(url + "/nope"), _coconut_complex_partial(httpLbs, {1: _manager}, 2, ()))))  #198 (line in Coconut source)
        assert (isinstance)(failure, StatusCodeException) and b"missing" in failure  #200 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #188 (line in Coconut source)


    _serving(check)  #202 (line in Coconut source)
    assert (isinstance)(_content(lambda: _get("http://localhost:1/")), ConnectionFailure)  #203 (line in Coconut source)
    assert (isinstance)(raised(lambda: parseRequest_("ftp://a")), InvalidUrlException)  #204 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #187 (line in Coconut source)


def test_streaming(tmp_path: T.Any) -> None:  #207 (line in Coconut source)
    path = tmp_path / "sent"  #208 (line in Coconut source)
    path.write_bytes(b"0123456789" * 10000)  #209 (line in Coconut source)

    def check(url: str) -> None:  #211 (line in Coconut source)
        pieces = unIO(  #212 (line in Coconut source)
            withResponse(  #213 (line in Coconut source)
                parseRequest_(url + "/stream"),  #214 (line in Coconut source)
                _manager,  #215 (line in Coconut source)
                lambda res: brConsume(res.responseBody)))  #216 (line in Coconut source)
        assert b"".join(pieces).endswith(b"998,999,")  #219 (line in Coconut source)
        first = unIO(  #220 (line in Coconut source)
            withResponse(  #221 (line in Coconut source)
                parseRequest_(url + "/stream"), _manager, lambda res: brRead(res.responseBody)))  #222 (line in Coconut source)
        assert first.startswith(b"0,")  #225 (line in Coconut source)
        sent = _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=unIO(streamFile(str(path)))))  #226 (line in Coconut source)
        assert sent.responseBody == path.read_bytes()  #227 (line in Coconut source)
        both = (_coconut_op_U3c_U3e)(RequestBodyBS(b"a"), RequestBodyBS(b"b"))  #228 (line in Coconut source)
        assert _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=both)).responseBody == b"ab"  #229 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #211 (line in Coconut source)


    _serving(check)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streaming)  #207 (line in Coconut source)


def test_multipart(tmp_path: T.Any) -> None:  #234 (line in Coconut source)
    # (Windows doesn't allow a name like that)
    name = "a b.txt" if os.name == "nt" else 'a"b.txt'  #236 (line in Coconut source)
    quoted = name.replace('"', "%22").encode()  #237 (line in Coconut source)
    path = tmp_path / name  #238 (line in Coconut source)
    path.write_bytes(b"file")  #239 (line in Coconut source)
    parts = [  #240 (line in Coconut source)
        partBS("a", b"1"),  #241 (line in Coconut source)
        addPartHeaders(partFile("f", str(path)), [("X-A", "b"),]),  #242 (line in Coconut source)
        partFileSource("g", str(path)),  #243 (line in Coconut source)
        partFileRequestBody("h", "h.png", RequestBodyBS(b"png"))]  #244 (line in Coconut source)
    expected = b"\r\n".join([  #246 (line in Coconut source)
        b"--XX", b'Content-Disposition: form-data; name="a"', b"", b"1", b"--XX",  #247 (line in Coconut source)
        b'Content-Disposition: form-data; name="f"; filename="%s"' % quoted,  #248 (line in Coconut source)
        b"Content-Type: text/plain",  #249 (line in Coconut source)
        b"X-A: b",  #250 (line in Coconut source)
        b"",  #251 (line in Coconut source)
        b"file",  #252 (line in Coconut source)
        b"--XX",  #253 (line in Coconut source)
        b'Content-Disposition: form-data; name="g"; filename="%s"' % quoted,  #254 (line in Coconut source)
        b"Content-Type: text/plain",  #255 (line in Coconut source)
        b"",  #256 (line in Coconut source)
        b"file",  #257 (line in Coconut source)
        b"--XX",  #258 (line in Coconut source)
        b'Content-Disposition: form-data; name="h"; filename="h.png"',  #259 (line in Coconut source)
        b"Content-Type: image/png",  #260 (line in Coconut source)
        b"",  #261 (line in Coconut source)
        b"png",  #262 (line in Coconut source)
        b"--XX--",  #263 (line in Coconut source)
        b""])  #264 (line in Coconut source)

    def check(url: str) -> None:  #267 (line in Coconut source)
        @_coconut_tco  #268 (line in Coconut source)
        def send(sent: T.Any) -> T.Any:  #268 (line in Coconut source)
            return _coconut_tail_call_of(unIO)(  #268 (line in Coconut source)
                (bind)  #270 (line in Coconut source)
                (  #268 (line in Coconut source)
                formDataBodyWithBoundary(b"XX", sent, parseRequest_(url + "/echo")),  #269 (line in Coconut source)
                _coconut_complex_partial(httpLbs, {1: _manager}, 2, ())))  #270 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(send, None, lambda: {"T": lambda: T})  #268 (line in Coconut source)


        res = send(parts)  #273 (line in Coconut source)
        assert res.responseBody == expected, TYPE_CHECKING or _coconut_assert_msg('res.responseBody == expected', 'res.responseBody', res.responseBody, 'expected', expected)  #274 (line in Coconut source)
        assert dict(res.responseHeaders)[mk(b"X-Length")] == b"KnownLength %d" % len(  #275 (line in Coconut source)
            expected)  #276 (line in Coconut source)
        # (if any part's length isn't known, neither is that of all of it)
        chunked = send([partFileSourceChunked("g", str(path)),])  #279 (line in Coconut source)
        assert (  #280 (line in Coconut source)
            dict(chunked.responseHeaders)[mk(b"X-Length")] == b"ChunkedBody"  #281 (line in Coconut source)
            and b"\r\n\r\nfile\r\n" in chunked.responseBody)  #282 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #267 (line in Coconut source)


    _serving(check)  #285 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multipart)  #234 (line in Coconut source)


def test_mime() -> None:  #288 (line in Coconut source)
    assert [defaultMimeLookup(name) for name in ["a.html", "a.tar.gz", "a.PNG", "a", "a.b.js"]] == [  #289 (line in Coconut source)
        b"text/html",  #290 (line in Coconut source)
        b"application/x-tgz",  #291 (line in Coconut source)
        b"image/png",  #292 (line in Coconut source)
        b"application/octet-stream",  #293 (line in Coconut source)
        defaultMimeLookup("a.js")]  #294 (line in Coconut source)
    assert fileNameExtensions("foo.tar.gz") == ["tar.gz", "gz"]  #296 (line in Coconut source)


# http-conduit:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mime)  #288 (line in Coconut source)


class User(_coconut.NamedTuple("User", [("name", 'str'), ("age", 'int')])):  #301 (line in Coconut source)
    __slots__ = ()  #301 (line in Coconut source)
    _coconut_is_data = True  #301 (line in Coconut source)
    __match_args__ = ('name', 'age')  #301 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #301 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #301 (line in Coconut source)
    def __eq__(self, other):  #301 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #301 (line in Coconut source)
    def __hash__(self):  #301 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #301 (line in Coconut source)
    if not TYPE_CHECKING:  #301 (line in Coconut source)
        name: str  #301 (line in Coconut source)
        age: int  #301 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #301 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #301 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #301 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #301 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #301 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #301 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #301 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #301 (line in Coconut source)


def test_simple() -> None:  #304 (line in Coconut source)
    def check(url: str) -> None:  #305 (line in Coconut source)
        get = lambda path, change=ident: unIO(  #306 (line in Coconut source)
            Simple.httpLBS(change(parseRequest_(url + path))))  #307 (line in Coconut source)
        assert Simple.getResponseStatusCode(get("/nope")) == 404  #309 (line in Coconut source)
        assert (  #310 (line in Coconut source)
            Simple.getResponseBody(  #311 (line in Coconut source)
                unIO(Simple.httpJSON(User, parseRequest_(url + "/json"))))  #312 (line in Coconut source)
            == User("Ann", 3))  #314 (line in Coconut source)
        assert (  #316 (line in Coconut source)
            (isinstance)(  #318 (line in Coconut source)
            raised(lambda: unIO(Simple.httpJSON(int, parseRequest_(url + "/json")))),  #317 (line in Coconut source)
            Simple.JSONConversionException))  #318 (line in Coconut source)
        assert (  #320 (line in Coconut source)
            (isinstance)(  #322 (line in Coconut source)
            raised(lambda: unIO(Simple.httpJSON(int, parseRequest_(url + "/notjson")))),  #321 (line in Coconut source)
            Simple.JSONParseException))  #322 (line in Coconut source)
        assert (  #324 (line in Coconut source)
            get("/echo", _coconut_partial(Simple.setRequestBodyJSON, User("Ann", 3))).responseBody  #325 (line in Coconut source)
            == b'{"name":"Ann","age":3}')  #326 (line in Coconut source)
        shown = get(  #328 (line in Coconut source)
            "/headers",  #329 (line in Coconut source)
            _coconut_base_compose(_coconut_partial(Simple.setRequestHeader, "X-A", ["1", "2"]), (_coconut_partial(Simple.addRequestHeader,  #330 (line in Coconut source)
                "X-B", "é")  #331 (line in Coconut source)
            , 0, False)))  #332 (line in Coconut source)
        assert [line for line in shown.responseBody.split(b"\n") if line.startswith(b"X-")] == [  #334 (line in Coconut source)
            b"X-B: \xc3\xa9", b"X-A: 1", b"X-A: 2"]  #335 (line in Coconut source)
        query = _coconut_base_compose(_coconut_partial(Simple.setRequestQueryString, [(b"a", Just(b"1")),]), (_coconut_partial(Simple.addToRequestQueryString,  #337 (line in Coconut source)
            [(b"b", nothing),]), 0, False))  #338 (line in Coconut source)
        assert get("/query", query).responseBody == b"?b&a=1"  #340 (line in Coconut source)
        assert unIO(Simple.httpNoBody(parseRequest_(url + "/json"))).responseBody == ()  #341 (line in Coconut source)
        sized = _coconut_partial(Simple.setRequestBodySource, 6, yieldMany([b"abc", b"", b"def"]))  #342 (line in Coconut source)
        assert get("/echo", sized).responseBody == b"abcdef"  #343 (line in Coconut source)
        assert (  #344 (line in Coconut source)
            unIO(Simple.httpSink(parseRequest_(url + "/stream"), const(sinkLazy))).count(  #345 (line in Coconut source)
                b",")  #346 (line in Coconut source)
            == 1000)  #348 (line in Coconut source)
        source = Simple.httpSource(parseRequest_(url + "/json"), Simple.getResponseBody)  #350 (line in Coconut source)
        assert (  #351 (line in Coconut source)
            b"".join(unIO(runResourceT(runConduit((fuse)(source, sinkList)))))  #352 (line in Coconut source)
            == b'{"name": "Ann", "age": 3}')  #353 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #305 (line in Coconut source)


    _serving(check)  #356 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simple)  #304 (line in Coconut source)


def test_simple_requests() -> None:  #359 (line in Coconut source)
    req = (  #360 (line in Coconut source)
        (Simple.setRequestProxy)(Just(Proxy(b"localhost", 3128)),  #369 (line in Coconut source)
        (Simple.setRequestBearerAuth)(b"token",  #368 (line in Coconut source)
        (Simple.setRequestHeaders)([("A", "1"), ("B", "2")],  #367 (line in Coconut source)
        (Simple.setRequestSecure)(True,  #366 (line in Coconut source)
        (Simple.setRequestPath)("/d",  #365 (line in Coconut source)
        (Simple.setRequestPort)(81,  #364 (line in Coconut source)
        (Simple.setRequestHost)("example.org",  #363 (line in Coconut source)
        (Simple.setRequestMethod)("PUT",  #362 (line in Coconut source)
        parseRequest_("http://example.com/a?b=c"))))))))))  #361 (line in Coconut source)
    assert show(getUri(req)) == "https://example.org:81/d?b=c"  #371 (line in Coconut source)
    assert Simple.getRequestHeader("b", req) == [b"2",]  #372 (line in Coconut source)
    assert Simple.getRequestHeader("Authorization", req) == [b"Bearer token",]  #373 (line in Coconut source)
    assert Simple.getRequestQueryString(req) == [(b"b", Just(b"c")),]  #374 (line in Coconut source)
    assert (req.method, req.proxy) == (b"PUT", Just(Proxy(b"localhost", 3128)))  #375 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simple_requests)  #359 (line in Coconut source)


def test_conduit() -> None:  #378 (line in Coconut source)
    @do  #379 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "ResourceT": lambda: not TYPE_CHECKING and ResourceT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #380 (line in Coconut source)
    async def download(url: str) -> ResourceT[IO, T.Any]:  #380 (line in Coconut source)
        res = await C.http(parseRequest_(url + "/stream"), _manager)  #381 (line in Coconut source)
        return runConduit((fuse)(res.responseBody, Conduits.foldMap(_coconut_base_compose(len, (Sum, 0, False)))))  #382 (line in Coconut source)


    def check(url: str) -> None:  #384 (line in Coconut source)
        assert unIO(runResourceT(download(url))) == Sum(  #385 (line in Coconut source)
            len("".join([f"{n}," for n in range(1000)])))  #386 (line in Coconut source)
        assert unIO(C.simpleHttp(url + "/json")).startswith(b"{")  #388 (line in Coconut source)
        assert (  #389 (line in Coconut source)
            (isinstance)(  #391 (line in Coconut source)
            _content(lambda: unIO(C.simpleHttp(url + "/error"))),  #390 (line in Coconut source)
            StatusCodeException))  #391 (line in Coconut source)
        chunked = C.requestBodySourceChunked(yieldMany([b"a", b"bc"]))  #393 (line in Coconut source)
        assert _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=chunked)).responseBody == b"abc"  #394 (line in Coconut source)
        # what a source has allocated is freed once it's been sent
        freed = unIO(newIORef(0))  #396 (line in Coconut source)
        source = bracketP(  #397 (line in Coconut source)
            IO.__pure__([b"x", b"y"]), lambda _: modifyIORef(freed, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), yieldMany)  #398 (line in Coconut source)
        assert (  #400 (line in Coconut source)
            _get(  #401 (line in Coconut source)
                url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=C.requestBodySource(2, source))  #402 (line in Coconut source)
            ).responseBody  #403 (line in Coconut source)
            == b"xy")  #404 (line in Coconut source)
        assert unIO(readIORef(freed)) == 1  #406 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #384 (line in Coconut source)


    _serving(check)  #408 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conduit)  #378 (line in Coconut source)
