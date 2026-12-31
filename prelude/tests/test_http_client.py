#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x909c38eb

# Compiled with Coconut version 3.4.0-post_dev120
# This file was compiled from ../../prelude-source/tests/test_http_client.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for http-client, http-client-tls, and http-conduit, with Warp as the server."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev120', '39', True)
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
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotated, _coconut_lazy_annotated_method, _coconut_lazy_annotated_in, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)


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
import prelude.Network.HTTP.Simple as Simple  #54 (line in Coconut source)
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
        _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #65 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #65 (line in Coconut source)
        _coconut_case_match_check_0 = True  #65 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #65 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #65 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #65 (line in Coconut source)
        return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: respond(responseLBS(status200, [  #65 (line in Coconut source)
            ("X-Method", req.requestMethod),  #66 (line in Coconut source)
            ("X-Length", show(req.requestBodyLength).encode())]  #67 (line in Coconut source)
            , body))))  #68 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #69 (line in Coconut source)
        if not TYPE_CHECKING:  #69 (line in Coconut source)
            _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #69 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #69 (line in Coconut source)
            if TYPE_CHECKING:  #69 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #69 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #69 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "headers"):  #69 (line in Coconut source)
                _coconut_case_match_check_0 = True  #69 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #69 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["headers"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #69 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #69 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"\n".join(  #69 (line in Coconut source)
                (k.original + b": " + v  #70 (line in Coconut source)
                for k, v in req.requestHeaders  #71 (line in Coconut source)
                if k.original != b"Host"))))  #72 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #74 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #74 (line in Coconut source)
            if TYPE_CHECKING:  #74 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #74 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #74 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "query"):  #74 (line in Coconut source)
                _coconut_case_match_check_0 = True  #74 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #74 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["query"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #74 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #74 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], req.rawQueryString))  #74 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #75 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #75 (line in Coconut source)
            if TYPE_CHECKING:  #75 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #75 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #75 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "gzip"):  #75 (line in Coconut source)
                _coconut_case_match_check_0 = True  #75 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #75 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["gzip"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #75 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #75 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #75 (line in Coconut source)
                responseLBS(  #76 (line in Coconut source)
                    status200, [("Content-Encoding", "gzip"),], gzip.compress(b"unzipped")))  #77 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #80 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #80 (line in Coconut source)
            if TYPE_CHECKING:  #80 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #80 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #80 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "stream"):  #80 (line in Coconut source)
                _coconut_case_match_check_0 = True  #80 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #80 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["stream"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #80 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #80 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #80 (line in Coconut source)
                responseStream(  #81 (line in Coconut source)
                    status200, [], lambda write, _: mapM_(lambda n: write(b"%d," % n), range(1000))))  #82 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #85 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #85 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #85 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_sentinel  #85 (line in Coconut source)
                n = _coconut_sentinel  #85 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "redirect"):  #85 (line in Coconut source)
                _coconut_match_set_name_n = _coconut_case_match_to_0[1]  #85 (line in Coconut source)
                _coconut_case_match_check_0 = True  #85 (line in Coconut source)
            if _coconut_case_match_check_0:  #85 (line in Coconut source)
                n = _coconut_match_set_name_n  #85 (line in Coconut source)
            if _coconut_case_match_check_0 and not (int(n) > 0):  #85 (line in Coconut source)
                _coconut_case_match_check_0 = False  #85 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #85 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["redirect", n]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #85 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #85 (line in Coconut source)
            if TYPE_CHECKING:  #85 (line in Coconut source)
                assert int(n) > 0  #85 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status302, [  #85 (line in Coconut source)
                ("Location", f"/redirect/{int(n) - 1}"), ("Set-Cookie", f"seen{n}=1")]  #86 (line in Coconut source)
                , b""))  #87 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #88 (line in Coconut source)
        if TYPE_CHECKING:  #88 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #88 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #88 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2) and (_coconut_case_match_to_0[0] == "redirect"):  #88 (line in Coconut source)
            _coconut_case_match_check_0 = True  #88 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #88 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["redirect", _]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #88 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #88 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #88 (line in Coconut source)
                responseLBS(status200, [], maybe(b"", ident, _cookie(req))))  #89 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #91 (line in Coconut source)
        if not TYPE_CHECKING:  #91 (line in Coconut source)
            _coconut_case_fact_1 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence)) else -1  #91 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #91 (line in Coconut source)
            if TYPE_CHECKING:  #91 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #91 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #91 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "slow"):  #91 (line in Coconut source)
                _coconut_case_match_check_0 = True  #91 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #91 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["slow"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #91 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #91 (line in Coconut source)
            return _coconut_tail_call_of((bind))(threadDelay(10**6),  #91 (line in Coconut source)
                (lambda _: respond(responseLBS(status200, [], b""))))  #92 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #94 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #94 (line in Coconut source)
            if TYPE_CHECKING:  #94 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #94 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #94 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "json"):  #94 (line in Coconut source)
                _coconut_case_match_check_0 = True  #94 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #94 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["json"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #94 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #94 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b'{"name": "Ann", "age": 3}'))  #94 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #95 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #95 (line in Coconut source)
            if TYPE_CHECKING:  #95 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #95 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #95 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "notjson"):  #95 (line in Coconut source)
                _coconut_case_match_check_0 = True  #95 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #95 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["notjson"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #95 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #95 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [], b"{"))  #95 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #96 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_1 == 1:  #96 (line in Coconut source)
            if TYPE_CHECKING:  #96 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #96 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #96 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "error"):  #96 (line in Coconut source)
                _coconut_case_match_check_0 = True  #96 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #96 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["error"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #96 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #96 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status500, [], b"error"))  #96 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"missing"))  #97 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_app)  #63 (line in Coconut source)


@_coconut_tco  #100 (line in Coconut source)
def _cookie(req: T.Any) -> T.Any:  #100 (line in Coconut source)
    return _coconut_tail_call_of(((lambda value: nothing if value is None else Just(value))))((  #103 (line in Coconut source)
        dict(req.requestHeaders))  #101 (line in Coconut source)
        .get(hCookie))  #102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_cookie)  #100 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #107 (line in Coconut source)

@_coconut_tco  #107 (line in Coconut source)
def _serving(func: _coconut.typing.Callable[[str], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #107 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #107 (line in Coconut source)
        withApplication(  #108 (line in Coconut source)
            IO.__pure__(_app), lambda port: IO(lambda: func(f"http://localhost:{port}"))))  #109 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #107 (line in Coconut source)


_manager: Manager = unIO(newManager(defaultManagerSettings))  #114 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #114 (line in Coconut source)


@_coconut_tco  #117 (line in Coconut source)
def _get(url: str, change: _coconut.typing.Callable[[Request], Request]=ident) -> T.Any:  #117 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #117 (line in Coconut source)
        httpLbs(change(parseRequest_(url)), _manager))  #118 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_get)  #117 (line in Coconut source)


def test_requests() -> None:  #122 (line in Coconut source)
    def check(url: str) -> None:  #123 (line in Coconut source)
        assert (  #124 (line in Coconut source)
            _get(  #125 (line in Coconut source)
                url + "/echo", _coconut_partial(urlEncodedBody, [(b"a", b"x y"), (b"b", b"&")])  #126 (line in Coconut source)
            ).responseBody  #127 (line in Coconut source)
            == b"a=x%20y&b=%26")  #128 (line in Coconut source)
        assert (  #130 (line in Coconut source)
            ((dict)(  #132 (line in Coconut source)
            _get("POST " + url + "/echo").responseHeaders))  #131 (line in Coconut source)
            .get(mk(b"X-Method"))  #133 (line in Coconut source)
            == b"POST")  #134 (line in Coconut source)
        assert _get(url + "/gzip").responseBody == b"unzipped"  #136 (line in Coconut source)
        assert _get(url + "/query?a=b%20c").responseBody == b"?a=b%20c"  #137 (line in Coconut source)
        assert (  #138 (line in Coconut source)
            _get(  #139 (line in Coconut source)
                url + "/query", _coconut_partial(setQueryString, [(b"a", Just(b"b c")), (b"d", nothing)])  #140 (line in Coconut source)
            ).responseBody  #141 (line in Coconut source)
            == b"?a=b%20c&d")  #142 (line in Coconut source)
        assert _get(url + "/nope").responseStatus == status404  #144 (line in Coconut source)
        assert _get(url + "/stream").responseBody.count(b",") == 1000  #145 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #123 (line in Coconut source)


    _serving(check)  #147 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_requests)  #122 (line in Coconut source)


def test_redirects() -> None:  #150 (line in Coconut source)
    def check(url: str) -> None:  #151 (line in Coconut source)
        cookies = _get(url + "/redirect/3").responseBody.split(b";")  #152 (line in Coconut source)
        assert sorted(cookies) == [b"seen1=1", b"seen2=1", b"seen3=1"]  #153 (line in Coconut source)
        assert (  #154 (line in Coconut source)
            _get(url + "/redirect/3", ((lambda _coconut_obj: _coconut_obj._replace(redirectCount=0)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", redirectCount=0))).responseStatus  #155 (line in Coconut source)
            == status302)  #156 (line in Coconut source)
        failure: T.Any = raised(  #158 (line in Coconut source)
            lambda: _get(url + "/redirect/3", ((lambda _coconut_obj: _coconut_obj._replace(redirectCount=2)) if TYPE_CHECKING else _coconut.operator.methodcaller("_replace", redirectCount=2))))  #159 (line in Coconut source)
        assert (  #161 (line in Coconut source)
            (isinstance)(failure, HttpExceptionRequest) and  #162 (line in Coconut source)
            (isinstance)(failure.content, TooManyRedirects))  #163 (line in Coconut source)
        history = unIO(responseOpenHistory(parseRequest_(url + "/redirect/2"), _manager))  #165 (line in Coconut source)
        assert [getUri(req).uriPath for req, _res in history.hrRedirects] == [  #166 (line in Coconut source)
            "/redirect/2", "/redirect/1"]  #167 (line in Coconut source)
        assert getUri(history.hrFinalRequest).uriPath == "/redirect/0"  #169 (line in Coconut source)
        assert (  #170 (line in Coconut source)
            b"".join(unIO(brConsume(history.hrFinalResponse.responseBody))).count(  #171 (line in Coconut source)
                b"seen")  #172 (line in Coconut source)
            == 2)  #174 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #151 (line in Coconut source)


    _serving(check)  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_redirects)  #150 (line in Coconut source)


def _content(func: _coconut.typing.Callable[[], T.Any]) -> T.Any:  #180 (line in Coconut source)
    failure: T.Any = raised(func)  #181 (line in Coconut source)
    assert (isinstance)(failure, HttpExceptionRequest)  #182 (line in Coconut source)
    return failure.content  #183 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #180 (line in Coconut source)


def test_failures() -> None:  #186 (line in Coconut source)
    def check(url: str) -> None:  #187 (line in Coconut source)
        assert (  #188 (line in Coconut source)
            (isinstance)(  #194 (line in Coconut source)
            _content(  #189 (line in Coconut source)
                lambda: _get(  #190 (line in Coconut source)
                    url + "/slow", _coconut.operator.methodcaller("_replace", responseTimeout=responseTimeoutMicro(50000)))),  #191 (line in Coconut source)
            ResponseTimeoutException))  #194 (line in Coconut source)
        failure = _content(  #196 (line in Coconut source)
            lambda: unIO((bind)(parseUrlThrow(url + "/nope"), _coconut_complex_partial(httpLbs, {1: _manager}, 2, ()))))  #197 (line in Coconut source)
        assert (isinstance)(failure, StatusCodeException) and b"missing" in failure  #199 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #187 (line in Coconut source)


    _serving(check)  #201 (line in Coconut source)
    assert (isinstance)(_content(lambda: _get("http://localhost:1/")), ConnectionFailure)  #202 (line in Coconut source)
    assert (isinstance)(raised(lambda: parseRequest_("ftp://a")), InvalidUrlException)  #203 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_failures)  #186 (line in Coconut source)


def test_streaming(tmp_path: T.Any) -> None:  #206 (line in Coconut source)
    path = tmp_path / "sent"  #207 (line in Coconut source)
    path.write_bytes(b"0123456789" * 10000)  #208 (line in Coconut source)

    def check(url: str) -> None:  #210 (line in Coconut source)
        pieces = unIO(  #211 (line in Coconut source)
            withResponse(  #212 (line in Coconut source)
                parseRequest_(url + "/stream"),  #213 (line in Coconut source)
                _manager,  #214 (line in Coconut source)
                lambda res: brConsume(res.responseBody)))  #215 (line in Coconut source)
        assert b"".join(pieces).endswith(b"998,999,")  #218 (line in Coconut source)
        first = unIO(  #219 (line in Coconut source)
            withResponse(  #220 (line in Coconut source)
                parseRequest_(url + "/stream"), _manager, lambda res: brRead(res.responseBody)))  #221 (line in Coconut source)
        assert first.startswith(b"0,")  #224 (line in Coconut source)
        sent = _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=unIO(streamFile(str(path)))))  #225 (line in Coconut source)
        assert sent.responseBody == path.read_bytes()  #226 (line in Coconut source)
        both = (_coconut_op_U3c_U3e)(RequestBodyBS(b"a"), RequestBodyBS(b"b"))  #227 (line in Coconut source)
        assert _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=both)).responseBody == b"ab"  #228 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #210 (line in Coconut source)


    _serving(check)  #230 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_streaming)  #206 (line in Coconut source)


def test_multipart(tmp_path: T.Any) -> None:  #233 (line in Coconut source)
    path = tmp_path / 'a"b.txt'  #234 (line in Coconut source)
    path.write_bytes(b"file")  #235 (line in Coconut source)
    parts = [  #236 (line in Coconut source)
        partBS("a", b"1"),  #237 (line in Coconut source)
        addPartHeaders(partFile("f", str(path)), [("X-A", "b"),]),  #238 (line in Coconut source)
        partFileSource("g", str(path)),  #239 (line in Coconut source)
        partFileRequestBody("h", "h.png", RequestBodyBS(b"png"))]  #240 (line in Coconut source)
    expected = b"\r\n".join([  #242 (line in Coconut source)
        b"--XX", b'Content-Disposition: form-data; name="a"', b"", b"1", b"--XX",  #243 (line in Coconut source)
        b'Content-Disposition: form-data; name="f"; filename="a%22b.txt"',  #244 (line in Coconut source)
        b"Content-Type: text/plain",  #245 (line in Coconut source)
        b"X-A: b",  #246 (line in Coconut source)
        b"",  #247 (line in Coconut source)
        b"file",  #248 (line in Coconut source)
        b"--XX",  #249 (line in Coconut source)
        b'Content-Disposition: form-data; name="g"; filename="a%22b.txt"',  #250 (line in Coconut source)
        b"Content-Type: text/plain",  #251 (line in Coconut source)
        b"",  #252 (line in Coconut source)
        b"file",  #253 (line in Coconut source)
        b"--XX",  #254 (line in Coconut source)
        b'Content-Disposition: form-data; name="h"; filename="h.png"',  #255 (line in Coconut source)
        b"Content-Type: image/png",  #256 (line in Coconut source)
        b"",  #257 (line in Coconut source)
        b"png",  #258 (line in Coconut source)
        b"--XX--",  #259 (line in Coconut source)
        b""])  #260 (line in Coconut source)

    def check(url: str) -> None:  #263 (line in Coconut source)
        @_coconut_tco  #264 (line in Coconut source)
        def send(sent: T.Any) -> T.Any:  #264 (line in Coconut source)
            return _coconut_tail_call_of(unIO)(  #264 (line in Coconut source)
                (bind)  #266 (line in Coconut source)
                (  #264 (line in Coconut source)
                formDataBodyWithBoundary(b"XX", sent, parseRequest_(url + "/echo")),  #265 (line in Coconut source)
                _coconut_complex_partial(httpLbs, {1: _manager}, 2, ())))  #266 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(send, None, lambda: {"T": lambda: T})  #264 (line in Coconut source)


        res = send(parts)  #269 (line in Coconut source)
        assert res.responseBody == expected, TYPE_CHECKING or _coconut_assert_msg('res.responseBody == expected', 'res.responseBody', res.responseBody, 'expected', expected)  #270 (line in Coconut source)
        assert dict(res.responseHeaders)[mk(b"X-Length")] == b"KnownLength %d" % len(  #271 (line in Coconut source)
            expected)  #272 (line in Coconut source)
        # (if any part's length isn't known, neither is that of all of it)
        chunked = send([partFileSourceChunked("g", str(path)),])  #275 (line in Coconut source)
        assert (  #276 (line in Coconut source)
            dict(chunked.responseHeaders)[mk(b"X-Length")] == b"ChunkedBody"  #277 (line in Coconut source)
            and b"\r\n\r\nfile\r\n" in chunked.responseBody)  #278 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #263 (line in Coconut source)


    _serving(check)  #281 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_multipart)  #233 (line in Coconut source)


def test_mime() -> None:  #284 (line in Coconut source)
    assert [defaultMimeLookup(name) for name in ["a.html", "a.tar.gz", "a.PNG", "a", "a.b.js"]] == [  #285 (line in Coconut source)
        b"text/html",  #286 (line in Coconut source)
        b"application/x-tgz",  #287 (line in Coconut source)
        b"image/png",  #288 (line in Coconut source)
        b"application/octet-stream",  #289 (line in Coconut source)
        defaultMimeLookup("a.js")]  #290 (line in Coconut source)
    assert fileNameExtensions("foo.tar.gz") == ["tar.gz", "gz"]  #292 (line in Coconut source)


# http-conduit:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_mime)  #284 (line in Coconut source)


class User(_coconut.NamedTuple("User", [("name", 'str'), ("age", 'int')])):  #297 (line in Coconut source)
    __slots__ = ()  #297 (line in Coconut source)
    _coconut_is_data = True  #297 (line in Coconut source)
    __match_args__ = ('name', 'age')  #297 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #297 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #297 (line in Coconut source)
    def __eq__(self, other):  #297 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #297 (line in Coconut source)
    def __hash__(self):  #297 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #297 (line in Coconut source)
    if not TYPE_CHECKING:  #297 (line in Coconut source)
        name: str  #297 (line in Coconut source)
        age: int  #297 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #297 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #297 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #297 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #297 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #297 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (name, age,) = _coconut.data_field_getters(2)  #297 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #297 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('name', 'age'))  #297 (line in Coconut source)


def test_simple() -> None:  #300 (line in Coconut source)
    def check(url: str) -> None:  #301 (line in Coconut source)
        get = lambda path, change=ident: unIO(  #302 (line in Coconut source)
            Simple.httpLBS(change(parseRequest_(url + path))))  #303 (line in Coconut source)
        assert Simple.getResponseStatusCode(get("/nope")) == 404  #305 (line in Coconut source)
        assert (  #306 (line in Coconut source)
            Simple.getResponseBody(  #307 (line in Coconut source)
                unIO(Simple.httpJSON(User, parseRequest_(url + "/json"))))  #308 (line in Coconut source)
            == User("Ann", 3))  #310 (line in Coconut source)
        assert (  #312 (line in Coconut source)
            (isinstance)(  #314 (line in Coconut source)
            raised(lambda: unIO(Simple.httpJSON(int, parseRequest_(url + "/json")))),  #313 (line in Coconut source)
            Simple.JSONConversionException))  #314 (line in Coconut source)
        assert (  #316 (line in Coconut source)
            (isinstance)(  #318 (line in Coconut source)
            raised(lambda: unIO(Simple.httpJSON(int, parseRequest_(url + "/notjson")))),  #317 (line in Coconut source)
            Simple.JSONParseException))  #318 (line in Coconut source)
        assert (  #320 (line in Coconut source)
            get("/echo", _coconut_partial(Simple.setRequestBodyJSON, User("Ann", 3))).responseBody  #321 (line in Coconut source)
            == b'{"name":"Ann","age":3}')  #322 (line in Coconut source)
        shown = get(  #324 (line in Coconut source)
            "/headers",  #325 (line in Coconut source)
            _coconut_base_compose(_coconut_partial(Simple.setRequestHeader, "X-A", ["1", "2"]), (_coconut_partial(Simple.addRequestHeader,  #326 (line in Coconut source)
                "X-B", "é")  #327 (line in Coconut source)
            , 0, False)))  #328 (line in Coconut source)
        assert [line for line in shown.responseBody.split(b"\n") if line.startswith(b"X-")] == [  #330 (line in Coconut source)
            b"X-B: \xc3\xa9", b"X-A: 1", b"X-A: 2"]  #331 (line in Coconut source)
        query = _coconut_base_compose(_coconut_partial(Simple.setRequestQueryString, [(b"a", Just(b"1")),]), (_coconut_partial(Simple.addToRequestQueryString,  #333 (line in Coconut source)
            [(b"b", nothing),]), 0, False))  #334 (line in Coconut source)
        assert get("/query", query).responseBody == b"?b&a=1"  #336 (line in Coconut source)
        assert unIO(Simple.httpNoBody(parseRequest_(url + "/json"))).responseBody == ()  #337 (line in Coconut source)
        sized = _coconut_partial(Simple.setRequestBodySource, 6, yieldMany([b"abc", b"", b"def"]))  #338 (line in Coconut source)
        assert get("/echo", sized).responseBody == b"abcdef"  #339 (line in Coconut source)
        assert (  #340 (line in Coconut source)
            unIO(Simple.httpSink(parseRequest_(url + "/stream"), const(sinkLazy))).count(  #341 (line in Coconut source)
                b",")  #342 (line in Coconut source)
            == 1000)  #344 (line in Coconut source)
        source = Simple.httpSource(parseRequest_(url + "/json"), Simple.getResponseBody)  #346 (line in Coconut source)
        assert (  #347 (line in Coconut source)
            b"".join(unIO(runResourceT(runConduit((fuse)(source, sinkList)))))  #348 (line in Coconut source)
            == b'{"name": "Ann", "age": 3}')  #349 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #301 (line in Coconut source)


    _serving(check)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simple)  #300 (line in Coconut source)


def test_simple_requests() -> None:  #355 (line in Coconut source)
    req = (  #356 (line in Coconut source)
        (Simple.setRequestProxy)(Just(Proxy(b"localhost", 3128)),  #365 (line in Coconut source)
        (Simple.setRequestBearerAuth)(b"token",  #364 (line in Coconut source)
        (Simple.setRequestHeaders)([("A", "1"), ("B", "2")],  #363 (line in Coconut source)
        (Simple.setRequestSecure)(True,  #362 (line in Coconut source)
        (Simple.setRequestPath)("/d",  #361 (line in Coconut source)
        (Simple.setRequestPort)(81,  #360 (line in Coconut source)
        (Simple.setRequestHost)("example.org",  #359 (line in Coconut source)
        (Simple.setRequestMethod)("PUT",  #358 (line in Coconut source)
        parseRequest_("http://example.com/a?b=c"))))))))))  #357 (line in Coconut source)
    assert show(getUri(req)) == "https://example.org:81/d?b=c"  #367 (line in Coconut source)
    assert Simple.getRequestHeader("b", req) == [b"2",]  #368 (line in Coconut source)
    assert Simple.getRequestHeader("Authorization", req) == [b"Bearer token",]  #369 (line in Coconut source)
    assert Simple.getRequestQueryString(req) == [(b"b", Just(b"c")),]  #370 (line in Coconut source)
    assert (req.method, req.proxy) == (b"PUT", Just(Proxy(b"localhost", 3128)))  #371 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_simple_requests)  #355 (line in Coconut source)


def test_conduit() -> None:  #374 (line in Coconut source)
    @do  #375 (line in Coconut source)
    @_coconut_lazy_annotated_in(None, lambda: {"str": lambda: not TYPE_CHECKING and str, "ResourceT": lambda: not TYPE_CHECKING and ResourceT, "IO": lambda: not TYPE_CHECKING and IO, "T": lambda: not TYPE_CHECKING and T})  #376 (line in Coconut source)
    async def download(url: str) -> ResourceT[IO, T.Any]:  #376 (line in Coconut source)
        res = await C.http(parseRequest_(url + "/stream"), _manager)  #377 (line in Coconut source)
        return runConduit((fuse)(res.responseBody, Conduits.foldMap(_coconut_base_compose(len, (Sum, 0, False)))))  #378 (line in Coconut source)


    def check(url: str) -> None:  #380 (line in Coconut source)
        assert unIO(runResourceT(download(url))) == Sum(  #381 (line in Coconut source)
            len("".join([f"{n}," for n in range(1000)])))  #382 (line in Coconut source)
        assert unIO(C.simpleHttp(url + "/json")).startswith(b"{")  #384 (line in Coconut source)
        assert (  #385 (line in Coconut source)
            (isinstance)(  #387 (line in Coconut source)
            _content(lambda: unIO(C.simpleHttp(url + "/error"))),  #386 (line in Coconut source)
            StatusCodeException))  #387 (line in Coconut source)
        chunked = C.requestBodySourceChunked(yieldMany([b"a", b"bc"]))  #389 (line in Coconut source)
        assert _get(url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=chunked)).responseBody == b"abc"  #390 (line in Coconut source)
        # what a source has allocated is freed once it's been sent
        freed = unIO(newIORef(0))  #392 (line in Coconut source)
        source = bracketP(  #393 (line in Coconut source)
            IO.__pure__([b"x", b"y"]), lambda _: modifyIORef(freed, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))), yieldMany)  #394 (line in Coconut source)
        assert (  #396 (line in Coconut source)
            _get(  #397 (line in Coconut source)
                url + "/echo", _coconut.operator.methodcaller("_replace", requestBody=C.requestBodySource(2, source))  #398 (line in Coconut source)
            ).responseBody  #399 (line in Coconut source)
            == b"xy")  #400 (line in Coconut source)
        assert unIO(readIORef(freed)) == 1  #402 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #380 (line in Coconut source)


    _serving(check)  #404 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_conduit)  #374 (line in Coconut source)
