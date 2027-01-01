#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x4190b7a8

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../prelude-source/tests/test_wreq.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""Tests for wreq and authenticate-oauth, with Warp as the server."""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



import datetime  #3 (line in Coconut source)
if TYPE_CHECKING:  #4 (line in Coconut source)
    import typing as T  #4 (line in Coconut source)
else:  #4 (line in Coconut source)
    try:  #4 (line in Coconut source)
        T = _coconut.typing  #4 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #4 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #4 (line in Coconut source)

import pytest  #6 (line in Coconut source)

from prelude import IO  #8 (line in Coconut source)
from prelude import Just  #8 (line in Coconut source)
from prelude import Left  #8 (line in Coconut source)
from prelude import Nothing  #8 (line in Coconut source)
from prelude import Right  #8 (line in Coconut source)
from prelude import bind  #8 (line in Coconut source)
from prelude import maybe  #8 (line in Coconut source)
from prelude import nothing  #8 (line in Coconut source)
from prelude import show  #8 (line in Coconut source)
from prelude import unIO  #8 (line in Coconut source)
from prelude.Control.Lens import over  #9 (line in Coconut source)
from prelude.Control.Lens import view  #9 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U2e_U7e  #10 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U2e  #10 (line in Coconut source)
from prelude.Control.Lens import _coconut_op_U5e_U3f  #10 (line in Coconut source)
from prelude.Control.Monad.Except import runExceptT  #11 (line in Coconut source)
from prelude.Data.Aeson import toJSON  #12 (line in Coconut source)
from prelude.Data.Aeson.Lens import _String  #13 (line in Coconut source)
from prelude.Data.Aeson.Lens import key  #13 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString.Char8 import decimal  #14 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #15 (line in Coconut source)
from prelude.Data.IORef import modifyIORef  #16 (line in Coconut source)
from prelude.Data.IORef import newIORef  #16 (line in Coconut source)
from prelude.Data.IORef import readIORef  #16 (line in Coconut source)
from prelude.Data.Time.Calendar import fromGregorian  #17 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #18 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #18 (line in Coconut source)
from prelude.Network.HTTP.Client import HttpExceptionRequest  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import Request  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import RequestBodyBS  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import defaultManagerSettings  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import httpLbs  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import newManager  #19 (line in Coconut source)
from prelude.Network.HTTP.Client import parseRequest_  #19 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import destroyCookieJar  #28 (line in Coconut source)
from prelude.Network.HTTP.Types import status200  #29 (line in Coconut source)
from prelude.Network.HTTP.Types import status302  #29 (line in Coconut source)
from prelude.Network.HTTP.Types import status404  #29 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import parseSimpleQuery  #30 (line in Coconut source)
from prelude.Network.Wai import consumeRequestBodyStrict  #31 (line in Coconut source)
from prelude.Network.Wai import responseLBS  #31 (line in Coconut source)
from prelude.Network.Wai.Handler.Warp import withApplication  #32 (line in Coconut source)
from prelude.Network.Wreq import AWSv4  #33 (line in Coconut source)
from prelude.Network.Wreq import FormParam  #33 (line in Coconut source)
from prelude.Network.Wreq import JSONError  #33 (line in Coconut source)
from prelude.Network.Wreq import Link  #33 (line in Coconut source)
from prelude.Network.Wreq import Raw  #33 (line in Coconut source)
from prelude.Network.Wreq import asJSON  #33 (line in Coconut source)
from prelude.Network.Wreq import asValue  #33 (line in Coconut source)
from prelude.Network.Wreq import atto  #33 (line in Coconut source)
from prelude.Network.Wreq import atto_  #33 (line in Coconut source)
from prelude.Network.Wreq import auth  #33 (line in Coconut source)
from prelude.Network.Wreq import awsAuth  #33 (line in Coconut source)
from prelude.Network.Wreq import basicAuth  #33 (line in Coconut source)
from prelude.Network.Wreq import checkResponse  #33 (line in Coconut source)
from prelude.Network.Wreq import cookieValue  #33 (line in Coconut source)
from prelude.Network.Wreq import customHistoriedMethod  #33 (line in Coconut source)
from prelude.Network.Wreq import defaults  #33 (line in Coconut source)
from prelude.Network.Wreq import customMethod  #33 (line in Coconut source)
from prelude.Network.Wreq import customPayloadMethod  #33 (line in Coconut source)
from prelude.Network.Wreq import delete  #33 (line in Coconut source)
from prelude.Network.Wreq import foldGet  #33 (line in Coconut source)
from prelude.Network.Wreq import get  #33 (line in Coconut source)
from prelude.Network.Wreq import getWith  #33 (line in Coconut source)
from prelude.Network.Wreq import head_  #33 (line in Coconut source)
from prelude.Network.Wreq import header  #33 (line in Coconut source)
from prelude.Network.Wreq import hrFinalRequest  #33 (line in Coconut source)
from prelude.Network.Wreq import hrFinalResponse  #33 (line in Coconut source)
from prelude.Network.Wreq import hrRedirects  #33 (line in Coconut source)
from prelude.Network.Wreq import linkParams  #33 (line in Coconut source)
from prelude.Network.Wreq import linkURL  #33 (line in Coconut source)
from prelude.Network.Wreq import oauth1Auth  #33 (line in Coconut source)
from prelude.Network.Wreq import oauth2Bearer  #33 (line in Coconut source)
from prelude.Network.Wreq import oauth2Token  #33 (line in Coconut source)
from prelude.Network.Wreq import options  #33 (line in Coconut source)
from prelude.Network.Wreq import param  #33 (line in Coconut source)
from prelude.Network.Wreq import params  #33 (line in Coconut source)
from prelude.Network.Wreq import partFileName  #33 (line in Coconut source)
from prelude.Network.Wreq import partName  #33 (line in Coconut source)
from prelude.Network.Wreq import partString  #33 (line in Coconut source)
from prelude.Network.Wreq import partText  #33 (line in Coconut source)
from prelude.Network.Wreq import patch  #33 (line in Coconut source)
from prelude.Network.Wreq import post  #33 (line in Coconut source)
from prelude.Network.Wreq import postWith  #33 (line in Coconut source)
from prelude.Network.Wreq import put  #33 (line in Coconut source)
from prelude.Network.Wreq import responseBody  #33 (line in Coconut source)
from prelude.Network.Wreq import responseCookie  #33 (line in Coconut source)
from prelude.Network.Wreq import responseHeader  #33 (line in Coconut source)
from prelude.Network.Wreq import responseLink  #33 (line in Coconut source)
from prelude.Network.Wreq import responseStatus  #33 (line in Coconut source)
from prelude.Network.Wreq import statusCode  #33 (line in Coconut source)
from prelude.Network.Wreq import statusMessage  #33 (line in Coconut source)
from prelude.Network.Wreq import withManager  #33 (line in Coconut source)
from prelude.Network.Wreq.Cache import Extension  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import MaxAge  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import NoCache  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import NoStore  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import Private  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import Public  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import cacheStore  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import parseDate  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import shouldCache  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import validateEntry  #86 (line in Coconut source)
from prelude.Network.Wreq.Cache import _cache_control  #86 (line in Coconut source)
import prelude.Network.Wreq.Internal.AWS as AWS  #99 (line in Coconut source)
from prelude.Network.Wreq.Internal.Link import links  #100 (line in Coconut source)
from prelude.Network.Wreq.Types import Req  #101 (line in Coconut source)
from prelude.Network.Wreq.Types import renderFormValue  #101 (line in Coconut source)
import prelude.Network.Wreq.Session as S  #102 (line in Coconut source)
import prelude.Web.Authenticate.OAuth as OAuth  #103 (line in Coconut source)
from prelude.tests.helpers import raised  #104 (line in Coconut source)


# A server that says what it was sent:


@_coconut_tco  #110 (line in Coconut source)
def _echo(  #110 (line in Coconut source)
    req: T.Any,  #111 (line in Coconut source)
    respond: T.Any  #112 (line in Coconut source)
    ) -> T.Any:  #113 (line in Coconut source)
    return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body: (  #113 (line in Coconut source)
        respond(responseLBS(status200, [("Content-Type", "application/json; charset=utf-8"),], show_json({  #114 (line in Coconut source)
            "method": req.requestMethod.decode(),  #115 (line in Coconut source)
            "query": req.rawQueryString.decode(),  #116 (line in Coconut source)
            "headers": {  #117 (line in Coconut source)
                name.original.decode(): value.decode("latin-1")  #118 (line in Coconut source)
                for name, value in req.requestHeaders},  #119 (line in Coconut source)
            "body": body.decode("latin-1")}))))))  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_echo)  #110 (line in Coconut source)


@_coconut_tco  #126 (line in Coconut source)
def show_json(x: T.Any) -> bytes:  #126 (line in Coconut source)
    from prelude.Data.Aeson import encode  #127 (line in Coconut source)
    return _coconut_tail_call_of(encode)(x)  #128 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(show_json)  #126 (line in Coconut source)


def _app(  #131 (line in Coconut source)
    counter: T.Any  #132 (line in Coconut source)
    ) -> T.Any:  #133 (line in Coconut source)
    return lambda req, respond: (bind)(modifyIORef(counter, (_coconut_complex_partial(_coconut.operator.add, {1: 1}, 2, ()))),  #133 (line in Coconut source)
        (lambda _: _answer(counter, req, respond)))  #134 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_app)  #131 (line in Coconut source)


@_coconut_tco  #138 (line in Coconut source)
def _answer(counter: T.Any, req: T.Any, respond: T.Any) -> T.Any:  #138 (line in Coconut source)
    _coconut_case_match_to_0 = req.pathInfo  #139 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #140 (line in Coconut source)
    if not TYPE_CHECKING:  #140 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #140 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #140 (line in Coconut source)
        if TYPE_CHECKING:  #140 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #140 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #140 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "echo"):  #140 (line in Coconut source)
            _coconut_case_match_check_0 = True  #140 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #140 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["echo"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #140 (line in Coconut source)
        return _coconut_tail_call_of(_echo)(req, respond)  #140 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #141 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #141 (line in Coconut source)
            if TYPE_CHECKING:  #141 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #141 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #141 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "count"):  #141 (line in Coconut source)
                _coconut_case_match_check_0 = True  #141 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #141 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["count"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #141 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #141 (line in Coconut source)
            return _coconut_tail_call_of((bind))(readIORef(counter), (lambda n: respond(responseLBS(  #141 (line in Coconut source)
                status200, [("Cache-Control", "private, max-age=60"),], show(n).encode()))))  #142 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #144 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #144 (line in Coconut source)
            if TYPE_CHECKING:  #144 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #144 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #144 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "fresh"):  #144 (line in Coconut source)
                _coconut_case_match_check_0 = True  #144 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #144 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["fresh"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #144 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #144 (line in Coconut source)
            return _coconut_tail_call_of((bind))(readIORef(counter),  #144 (line in Coconut source)
                (lambda n: respond(responseLBS(status200, [], show(n).encode()))))  #145 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #147 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #147 (line in Coconut source)
            if TYPE_CHECKING:  #147 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #147 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #147 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "login"):  #147 (line in Coconut source)
                _coconut_case_match_check_0 = True  #147 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #147 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["login"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #147 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #147 (line in Coconut source)
            return _coconut_tail_call_of(respond)(  #147 (line in Coconut source)
                responseLBS(status200, [("Set-Cookie", "user=ann; Path=/"),], b"hello"))  #148 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #150 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #150 (line in Coconut source)
            if TYPE_CHECKING:  #150 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #150 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #150 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "redirect"):  #150 (line in Coconut source)
                _coconut_case_match_check_0 = True  #150 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #150 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["redirect"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #150 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #150 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status302, [("Location", "/echo"),], b""))  #150 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #151 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #151 (line in Coconut source)
            if TYPE_CHECKING:  #151 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #151 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #151 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "pages"):  #151 (line in Coconut source)
                _coconut_case_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #151 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["pages"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #151 (line in Coconut source)
            return _coconut_tail_call_of(respond)(responseLBS(status200, [("Link", (  #151 (line in Coconut source)
                '</pages?page=2>; rel="next"; title="a \\"b\\"", </pages?page=9>; rel=last'))  #152 (line in Coconut source)
                ,], b"12 pages"))  #153 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #154 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #154 (line in Coconut source)
            if TYPE_CHECKING:  #154 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #154 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #154 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "request_token"):  #154 (line in Coconut source)
                _coconut_case_match_check_0 = True  #154 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #154 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["request_token"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #154 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #154 (line in Coconut source)
            return _coconut_tail_call_of(_signed)(  #154 (line in Coconut source)
                req,  #155 (line in Coconut source)
                OAuth.emptyCredential,  #156 (line in Coconut source)
                respond,  #157 (line in Coconut source)
                b"oauth_token=temp&oauth_token_secret=ts")  #158 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #160 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #160 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #160 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "access_token"):  #160 (line in Coconut source)
                _coconut_case_match_check_0 = True  #160 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #160 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["access_token"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
            return _coconut_tail_call_of(_signed)(  #160 (line in Coconut source)
                req,  #161 (line in Coconut source)
                OAuth.newCredential(b"temp", b"ts"),  #162 (line in Coconut source)
                respond,  #163 (line in Coconut source)
                b"oauth_token=tok&oauth_token_secret=sec&user=ann")  #164 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #166 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 1:  #166 (line in Coconut source)
            if TYPE_CHECKING:  #166 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #166 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #166 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 1) and (_coconut_case_match_to_0[0] == "me"):  #166 (line in Coconut source)
                _coconut_case_match_check_0 = True  #166 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #166 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case ["me"]\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #166 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #166 (line in Coconut source)
            return _coconut_tail_call_of(_signed)(req, OAuth.newCredential(b"tok", b"sec"), respond, b"ann")  #166 (line in Coconut source)
    return _coconut_tail_call_of(respond)(responseLBS(status404, [], b"missing"))  #167 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_answer)  #138 (line in Coconut source)


_oauth_app = OAuth.newOAuth._replace(  #170 (line in Coconut source)
    oauthConsumerKey=b"key", oauthConsumerSecret=b"secret&")  #171 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def _signed(req: T.Any, cred: OAuth.Credential, respond: T.Any, answer: bytes) -> T.Any:  #175 (line in Coconut source)
    """The answer, if the request has the right signature."""  #176 (line in Coconut source)
    _coconut_where_host_0, _coconut_where__colon_0, _coconut_where_port_0 = dict(req.requestHeaders)[mk(b"Host")].partition(b":")  #184 (line in Coconut source)

    @_coconut_tco  #186 (line in Coconut source)
    def _coconut_where_as_sent_0(body: bytes) -> Request:  #186 (line in Coconut source)
        return _coconut_tail_call_of(parseRequest_("http://localhost")._replace)(  #186 (line in Coconut source)
            method=req.requestMethod,  #187 (line in Coconut source)
            host=_coconut_where_host_0,  #188 (line in Coconut source)
            port=int(_coconut_where_port_0),  #189 (line in Coconut source)
            path=req.rawPathInfo,  #190 (line in Coconut source)
            queryString=req.rawQueryString,  #191 (line in Coconut source)
            requestHeaders=req.requestHeaders,  #192 (line in Coconut source)
            requestBody=RequestBodyBS(body))  #193 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_as_sent_0, None, lambda: {"bytes": lambda: bytes, "Request": lambda: Request})  #186 (line in Coconut source)


    return _coconut_tail_call_of((bind))(consumeRequestBodyStrict(req), (lambda body:  #177 (line in Coconut source)
        ((bind)(runExceptT(OAuth.checkOAuth(_oauth_app, cred, _coconut_where_as_sent_0(body))), (lambda result: (  #178 (line in Coconut source)
            respond(responseLBS(status200, [], answer) if (isinstance)(result, Right) else (  #179 (line in Coconut source)
                responseLBS(status404, [], str(result).encode())))))))))  #180 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_signed)  #175 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #197 (line in Coconut source)

@_coconut_tco  #197 (line in Coconut source)
def _serving(func: _coconut.typing.Callable[[str], _coconut_typevar_A_0]) -> _coconut_typevar_A_0:  #197 (line in Coconut source)
    return _coconut_tail_call_of(unIO)(  #197 (line in Coconut source)
        withApplication(  #198 (line in Coconut source)
            IO.__pure__(_app(unIO(newIORef(0)))),  #199 (line in Coconut source)
            lambda port: IO(lambda: func(f"http://localhost:{port}"))))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_serving)  #197 (line in Coconut source)


@_coconut_tco  #205 (line in Coconut source)
def _sent(action: IO[T.Any]) -> T.Any:  #205 (line in Coconut source)
    """What the server says it got."""  #206 (line in Coconut source)
    return _coconut_tail_call_of((_coconut_op_U5e_U2e))(unIO((bind)(asValue(unIO(action)), IO.__pure__)), responseBody)  #207 (line in Coconut source)


# Requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sent)  #205 (line in Coconut source)


def test_methods() -> None:  #213 (line in Coconut source)
    def check(url: str) -> None:  #214 (line in Coconut source)
        methods = [get, options, delete, head_]  #215 (line in Coconut source)
        assert (  #216 (line in Coconut source)
            [(_coconut_op_U5e_U2e)(unIO(m(url + "/echo")), _coconut_forward_compose(statusCode, responseStatus)) for m in methods]  #217 (line in Coconut source)
            == [200,] * 4)  #218 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(_sent(get(url + "/echo")), _coconut_forward_compose(_String, key("method"))) == Just("GET")  #220 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(_sent(delete(url + "/echo")), _coconut_forward_compose(_String, key("method"))) == Just("DELETE")  #221 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(unIO(options(url + "/echo")), responseBody) == ()  #222 (line in Coconut source)
        sent = [_sent(m(url + "/echo", b"abc")) for m in (post, put, patch)]  #223 (line in Coconut source)
        assert [(_coconut_op_U5e_U3f)(x, _coconut_forward_compose(_String, key("method"))) for x in sent] == [  #224 (line in Coconut source)
            Just("POST"), Just("PUT"), Just("PATCH")]  #225 (line in Coconut source)
        assert {(_coconut_op_U5e_U2e)(x, _coconut_forward_compose(_String, key("body"))) for x in sent} == {"abc"}  #227 (line in Coconut source)
        assert ((_coconut_op_U5e_U2e)(  #228 (line in Coconut source)
            _sent(customMethod("LIST", url + "/echo")), _coconut_forward_compose(_String, key("method")))  #229 (line in Coconut source)
            == "LIST")  #230 (line in Coconut source)
        assert ((_coconut_op_U5e_U2e)(  #232 (line in Coconut source)
            _sent(customPayloadMethod("LIST", url + "/echo", b"x")),  #233 (line in Coconut source)
            _coconut_forward_compose(_String, key("body")))  #234 (line in Coconut source)
            == "x")  #235 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #214 (line in Coconut source)


    _serving(check)  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_methods)  #213 (line in Coconut source)


@pytest.mark.parametrize("payload, content_type, body", [  #241 (line in Coconut source)
    (b"bytes", "application/octet-stream", "bytes"),  #242 (line in Coconut source)
    (("a", 1), "application/x-www-form-urlencoded", "a=1"), (  #243 (line in Coconut source)
        [("a", 1), (b"b", "x y"), ("c", 1.5)],  #245 (line in Coconut source)
        "application/x-www-form-urlencoded",  #246 (line in Coconut source)
        "a=1&b=x%20y&c=1.5"),  #247 (line in Coconut source)
    ({"a": Just("1"), "b": nothing}, "application/x-www-form-urlencoded", "a=1&b="),  #249 (line in Coconut source)
    ([FormParam("a", 1), ("b", ())], "application/x-www-form-urlencoded", "a=1&b="),  #250 (line in Coconut source)
    ([], "application/x-www-form-urlencoded", ""),  #251 (line in Coconut source)
    (toJSON({"a": [1, 2]}), "application/json", '{"a":[1,2]}'),  #252 (line in Coconut source)
    (Raw(b"text/plain", RequestBodyBS(b"hi")), "text/plain", "hi")])  #253 (line in Coconut source)
@_coconut_lazy_annotated  #255 (line in Coconut source)
def test_payloads(payload: T.Any, content_type: str, body: str) -> None:  #255 (line in Coconut source)
    def check(url: str) -> None:  #256 (line in Coconut source)
        sent = [_sent(m(url + "/echo", payload)) for m in (post, put, patch)]  #257 (line in Coconut source)
        assert (  #258 (line in Coconut source)
            [(_coconut_op_U5e_U2e)(x, _coconut_forward_compose(_String, key("Content-Type"), key("headers"))) for x in sent]  #259 (line in Coconut source)
            == [content_type,] * 3)  #260 (line in Coconut source)
        assert [(_coconut_op_U5e_U2e)(x, _coconut_forward_compose(_String, key("body"))) for x in sent] == [body,] * 3  #262 (line in Coconut source)
        assert [(_coconut_op_U5e_U2e)(x, _coconut_forward_compose(_String, key("method"))) for x in sent] == ["POST", "PUT", "PATCH"]  #263 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #256 (line in Coconut source)


    _serving(check)  #265 (line in Coconut source)



def test_parts() -> None:  #268 (line in Coconut source)
    def check(url: str) -> None:  #269 (line in Coconut source)
        sent = _sent(  #270 (line in Coconut source)
            post(  #271 (line in Coconut source)
                url + "/echo", [  #272 (line in Coconut source)
                    partText("title", "héllo"), ((_coconut_op_U2e_U7e)(  #274 (line in Coconut source)
                    partFileName, Just("f.txt")))(partText("x", "y"))]))  #275 (line in Coconut source)
        body = (_coconut_op_U5e_U2e)(sent, _coconut_forward_compose(_String, key("body")))  #279 (line in Coconut source)
        assert ((_coconut_op_U5e_U2e)(sent, _coconut_forward_compose(_String, key("Content-Type"), key("headers")))).startswith(  #280 (line in Coconut source)
            "multipart/form-data; boundary=")  #281 (line in Coconut source)
        assert 'name="title"' in body and 'filename="f.txt"' in body  #283 (line in Coconut source)
        assert (  #284 (line in Coconut source)
            "multipart"  #285 (line in Coconut source)
            in (_coconut_op_U5e_U2e)(_sent(put(url + "/echo", partString("a", "b"))),  #286 (line in Coconut source)
            _coconut_forward_compose(_String,  #288 (line in Coconut source)
            key(  #286 (line in Coconut source)
                "Content-Type"),  #287 (line in Coconut source)
            key("headers"))))  #286 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #269 (line in Coconut source)


    _serving(check)  #291 (line in Coconut source)
    assert view(partName, partText("a", "b")) == "a"  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_parts)  #268 (line in Coconut source)


def test_unsendable() -> None:  #295 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: unIO(post("http://localhost:1", "text"))), TypeError)  #296 (line in Coconut source)
    assert (_coconut.isinstance)(raised(lambda: renderFormValue([1,])), TypeError)  #297 (line in Coconut source)
    assert [renderFormValue(x) for x in ("é", b"b", 1, None, Just(Just(2)))] == [  #298 (line in Coconut source)
        "é".encode(), b"b", b"1", b"", b"2"]  #299 (line in Coconut source)
    assert show(FormParam("a", 1)) == '"a" := "1"'  #301 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_unsendable)  #295 (line in Coconut source)


def test_options() -> None:  #304 (line in Coconut source)
    opts = (((_coconut_op_U2e_U7e)(  #305 (line in Coconut source)
        header("X-Many"), [b"1",]))(((_coconut_op_U2e_U7e)(  #310 (line in Coconut source)
        header("Accept"), ["text/plain",]))(((_coconut_op_U2e_U7e)(  #309 (line in Coconut source)
        param("page"), ["2",]))(((_coconut_op_U2e_U7e)(  #308 (line in Coconut source)
        param("q"), ["a b", "c"]))(defaults)))))  #307 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(opts, param("q")) == ["a b", "c"] and (_coconut_op_U5e_U2e)(opts, param("none")) == []  #312 (line in Coconut source)
    assert (_coconut_op_U5e_U2e)(opts, header(b"accept")) == [b"text/plain",]  #313 (line in Coconut source)
    assert (view)(params, ((_coconut_op_U2e_U7e)(param("q"), []))(opts)) == [("page", "2"),]  #314 (line in Coconut source)

    def check(url: str) -> None:  #316 (line in Coconut source)
        sent = _sent(getWith(opts, url + "/echo?z=1"))  #317 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(sent, _coconut_forward_compose(_String, key("query"))) == "?z=1&page=2&q=a%20b&q=c"  #318 (line in Coconut source)
        assert ((_coconut_op_U5e_U2e)(  #319 (line in Coconut source)
            _sent(getWith(opts, url + "/echo")), _coconut_forward_compose(_String, key("query")))  #320 (line in Coconut source)
            == "?page=2&q=a%20b&q=c")  #321 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(_sent(get(url + "/echo?z=1")), _coconut_forward_compose(_String, key("query"))) == "?z=1"  #323 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(sent, _coconut_forward_compose(_String, key("Accept"), key("headers"))) == "text/plain"  #324 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(sent, _coconut_forward_compose(_String, key("User-Agent"), key("headers"))) == Just(  #325 (line in Coconut source)
            "haskell wreq")  #326 (line in Coconut source)

        @_coconut_tco  #329 (line in Coconut source)
        def authorization(how: T.Any) -> str:  #329 (line in Coconut source)
            return _coconut_tail_call_of((_coconut_op_U5e_U2e))(_sent(getWith(((_coconut_op_U2e_U7e)(auth, Just(how)))(defaults), url + "/echo")),  #330 (line in Coconut source)
                _coconut_forward_compose(_String, key("Authorization"), key("headers")))  #331 (line in Coconut source)

        if not TYPE_CHECKING: _coconut_lazy_annotate_def(authorization, None, lambda: {"T": lambda: T, "str": lambda: str})  #329 (line in Coconut source)


        assert authorization(basicAuth(b"user", b"pass")) == "Basic dXNlcjpwYXNz"  #334 (line in Coconut source)
        assert authorization(oauth2Bearer(b"abc")) == "Bearer abc"  #335 (line in Coconut source)
        assert authorization(oauth2Token(b"abc")) == "token abc"  #336 (line in Coconut source)
        assert authorization(awsAuth(AWSv4(), b"id", b"secret")).startswith(  #337 (line in Coconut source)
            "AWS4-HMAC-SHA256 Credential=id/")  #338 (line in Coconut source)
        assert ((_coconut_op_U5e_U2e)(  #340 (line in Coconut source)
            unIO(withManager(lambda shared: getWith(shared, url + "/echo"))),  #341 (line in Coconut source)
            _coconut_forward_compose(statusCode, responseStatus))  #342 (line in Coconut source)
            == 200)  #343 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #316 (line in Coconut source)


    _serving(check)  #346 (line in Coconut source)
    assert "headers = " in show(defaults)  #347 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_options)  #304 (line in Coconut source)


def test_status() -> None:  #350 (line in Coconut source)
    def check(url: str) -> None:  #351 (line in Coconut source)
        failure: T.Any = raised(lambda: unIO(get(url + "/none")))  #352 (line in Coconut source)
        assert (isinstance)(failure, HttpExceptionRequest)  #353 (line in Coconut source)
        assert ((_coconut_op_U5e_U2e)(  #354 (line in Coconut source)
            T.cast(T.Any, failure).content.response, _coconut_forward_compose(statusCode, responseStatus))  #355 (line in Coconut source)
            == 404)  #356 (line in Coconut source)
        lenient = ((_coconut_op_U2e_U7e)(checkResponse, Just(lambda _req, _res: IO.__pure__(()))))(defaults)  #358 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(unIO(getWith(lenient, url + "/none")), responseBody) == b"missing"  #359 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(unIO(get(url + "/redirect")), _coconut_forward_compose(statusMessage, responseStatus)) == b"OK"  #360 (line in Coconut source)
        assert (  #361 (line in Coconut source)
            (isinstance)(  #363 (line in Coconut source)
            raised(lambda: unIO(head_(url + "/redirect"))),  #362 (line in Coconut source)
            HttpExceptionRequest))  #363 (line in Coconut source)
        history = unIO(customHistoriedMethod("GET", url + "/redirect"))  #365 (line in Coconut source)
        assert (  #366 (line in Coconut source)
            len((_coconut_op_U5e_U2e)(history, hrRedirects)) == 1  #367 (line in Coconut source)
            and (_coconut_op_U5e_U2e)(history, _coconut_forward_compose(statusCode, responseStatus, hrFinalResponse)) == 200)  #368 (line in Coconut source)
        assert ((_coconut_op_U5e_U2e)(history, hrFinalRequest)).path == b"/echo"  #370 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #351 (line in Coconut source)


    _serving(check)  #372 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_status)  #350 (line in Coconut source)


def test_foldGet() -> None:  #375 (line in Coconut source)
    def check(url: str) -> None:  #376 (line in Coconut source)
        assert (  #377 (line in Coconut source)
            unIO(foldGet(lambda n, piece: IO.__pure__(n + len(piece)), 0, url + "/pages"))  #378 (line in Coconut source)
            == len(b"12 pages"))  #379 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #376 (line in Coconut source)


    _serving(check)  #382 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_foldGet)  #375 (line in Coconut source)


def test_json() -> None:  #388 (line in Coconut source)
    class Echo(_coconut.NamedTuple("Echo", [("method", 'str'), ("body", 'str')])):  #389 (line in Coconut source)
        __slots__ = ()  #389 (line in Coconut source)
        _coconut_is_data = True  #389 (line in Coconut source)
        __match_args__ = ('method', 'body')  #389 (line in Coconut source)
        def __add__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
        def __mul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
        def __rmul__(self, other): return _coconut.NotImplemented  #389 (line in Coconut source)
        __ne__ = _coconut.object.__ne__  #389 (line in Coconut source)
        def __eq__(self, other):  #389 (line in Coconut source)
            return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #389 (line in Coconut source)
        def __hash__(self):  #389 (line in Coconut source)
            return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #389 (line in Coconut source)
        if not TYPE_CHECKING:  #389 (line in Coconut source)
            method: str  #389 (line in Coconut source)
            body: str  #389 (line in Coconut source)
            _make = _coconut.classmethod(_coconut.data_fields_make)  #389 (line in Coconut source)
            _replace = _coconut.data_fields_replace  #389 (line in Coconut source)
            _asdict = _coconut.data_fields_asdict  #389 (line in Coconut source)
            __repr__ = _coconut.data_fields_repr  #389 (line in Coconut source)
            __replace__ = _coconut.data_copy_replace  #389 (line in Coconut source)
            if _coconut.namedtuple_fields_use_overrides: (method, body,) = _coconut.data_field_getters(2)  #389 (line in Coconut source)
            __reduce__ = _coconut_data_reduce  #389 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), {"str": lambda: str}, data_fields=('method', 'body'))  #389 (line in Coconut source)

    def check(url: str) -> None:  #391 (line in Coconut source)
        res = unIO(post(url + "/echo", b"hi"))  #392 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(unIO((bind)(asJSON(Echo, res), IO.__pure__)), responseBody) == Echo(  #393 (line in Coconut source)
            "POST", "hi")  #394 (line in Coconut source)
        assert (bind)(asJSON(Echo, res), (lambda x: Just(x.responseBody.body))) == Just("hi")  #396 (line in Coconut source)
        assert (  #397 (line in Coconut source)
            (isinstance)(  #399 (line in Coconut source)
            raised(lambda: unIO((bind)(asJSON(int, res), IO.__pure__))),  #398 (line in Coconut source)
            JSONError))  #399 (line in Coconut source)
        assert (  #401 (line in Coconut source)
            (isinstance)(  #403 (line in Coconut source)
            raised(lambda: unIO((bind)(asValue(unIO(get(url + "/pages"))), IO.__pure__))),  #402 (line in Coconut source)
            JSONError))  #403 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(res, responseHeader("content-type")) == Just(  #405 (line in Coconut source)
            b"application/json; charset=utf-8")  #406 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(res, _coconut_forward_compose(_String, key("body"), responseBody)) == Just("hi")  #408 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #391 (line in Coconut source)


    _serving(check)  #410 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_json)  #388 (line in Coconut source)


def test_links() -> None:  #413 (line in Coconut source)
    def check(url: str) -> None:  #414 (line in Coconut source)
        res = unIO(get(url + "/pages"))  #415 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(res, _coconut_forward_compose(linkURL, responseLink(b"rel", b"next"))) == Just(b"/pages?page=2")  #416 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(res, _coconut_forward_compose(linkURL, responseLink(b"rel", b"last"))) == Just(b"/pages?page=9")  #417 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(res, responseLink(b"rel", b"prev")) == nothing  #418 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(res, _coconut_forward_compose(linkParams, responseLink(b"rel", b"next"))) == [  #419 (line in Coconut source)
            (b"rel", b"next"), (b"title", b'a "b"')]  #420 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(res, _coconut_forward_compose(atto(decimal), responseBody)) == Just(12)  #422 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(res, _coconut_forward_compose(atto_(decimal), responseBody)) == nothing  #423 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #414 (line in Coconut source)


    _serving(check)  #425 (line in Coconut source)
    assert links(b"nonsense") == [] and links(b"<a>") == [Link(b"a", []),]  #426 (line in Coconut source)
    assert links(br'<a>; t="x\y"') == [Link(b"a", [(b"t", br"x\y"),]),]  #427 (line in Coconut source)


# Sessions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_links)  #413 (line in Coconut source)


def test_sessions() -> None:  #433 (line in Coconut source)
    def check(url: str) -> None:  #434 (line in Coconut source)
        sesh = unIO(S.newSession)  #435 (line in Coconut source)
        assert ((_coconut_op_U5e_U3f)(  #436 (line in Coconut source)
            unIO(S.get(sesh, url + "/login")), _coconut_forward_compose(cookieValue, responseCookie(b"user")))  #437 (line in Coconut source)
            == Just(b"ann"))  #438 (line in Coconut source)
        with_cookie = _sent(S.get(sesh, url + "/echo"))  #440 (line in Coconut source)
        assert (_coconut_op_U5e_U3f)(with_cookie, _coconut_forward_compose(_String, key("Cookie"), key("headers"))) == Just(  #441 (line in Coconut source)
            "user=ann")  #442 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(_sent(S.post(sesh, url + "/echo", b"x")), _coconut_forward_compose(_String, key("body"))) == "x"  #444 (line in Coconut source)
        jar = unIO(S.getSessionCookieJar(sesh))  #445 (line in Coconut source)
        assert [_coconut_obj.cookie_name for _coconut_obj in maybe([], destroyCookieJar, jar)] == [  #446 (line in Coconut source)
            b"user",]  #447 (line in Coconut source)
        api = unIO(S.newAPISession)  #449 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(unIO(S.get(api, url + "/login")), responseBody) == b"hello"  #450 (line in Coconut source)
        assert ((_coconut_op_U5e_U3f)(  #451 (line in Coconut source)
            _sent(S.get(api, url + "/echo")), _coconut_forward_compose(key("Cookie"), key("headers")))  #452 (line in Coconut source)
            == nothing)  #453 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(unIO(S.withSession(lambda s: S.head_(s, url + "/echo"))), responseBody) == ()  #455 (line in Coconut source)
        history = unIO(  #456 (line in Coconut source)
            S.customHistoriedMethodWith("GET", defaults, sesh, url + "/redirect"))  #457 (line in Coconut source)
        assert len((_coconut_op_U5e_U2e)(history, hrRedirects)) == 1  #459 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #434 (line in Coconut source)


    _serving(check)  #461 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_sessions)  #433 (line in Coconut source)


def test_cache() -> None:  #464 (line in Coconut source)
    def check(url: str) -> None:  #465 (line in Coconut source)
        cache = unIO(cacheStore(2))  #466 (line in Coconut source)
        sesh = (over)(  #467 (line in Coconut source)
            S.seshRun, lambda run: lambda s, act: run(s, cache(act)),  #468 (line in Coconut source)
            unIO(S.newSession))  #467 (line in Coconut source)
        assert (  #470 (line in Coconut source)
            len({(_coconut_op_U5e_U2e)(unIO(S.get(sesh, url + "/count")), responseBody) for _ in range(3)})  #471 (line in Coconut source)
            == 1)  #472 (line in Coconut source)
        assert (  #474 (line in Coconut source)
            len({(_coconut_op_U5e_U2e)(unIO(S.get(sesh, url + "/fresh")), responseBody) for _ in range(3)})  #475 (line in Coconut source)
            == 3)  #476 (line in Coconut source)
        # (a HEAD's response isn't the answer to a GET)
        assert (_coconut_op_U5e_U2e)(unIO(S.head_(sesh, url + "/count?x")), responseBody) == ()  #479 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(unIO(S.get(sesh, url + "/count?x")), responseBody) != ()  #480 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #465 (line in Coconut source)


    _serving(check)  #482 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cache)  #464 (line in Coconut source)


_now = UTCTime(fromGregorian(2024, 1, 2), secondsToDiffTime(0))  #485 (line in Coconut source)


@pytest.mark.parametrize("given, expires", [  #488 (line in Coconut source)
    ([], nothing),  #489 (line in Coconut source)
    ([("Cache-Control", b"max-age=10"),], Just(10)),  #490 (line in Coconut source)
    ([("Cache-Control", b"public, MAX-AGE = 10 , max-age=5"),], Just(5)),  #491 (line in Coconut source)
    ([("Cache-Control", b"max-age=0"),], nothing),  #492 (line in Coconut source)
    ([("Cache-Control", b"no-store, max-age=10"),], nothing),  #493 (line in Coconut source)
    ([("Cache-Control", b"no-cache, max-age=10"),], nothing),  #494 (line in Coconut source)
    ([("Expires", b"Tue, 02 Jan 2024 00:01:00 GMT"),], Just(60)),  #495 (line in Coconut source)
    ([("Expires", b"Mon, 01 Jan 2024 00:01:00 GMT"),], nothing),  #496 (line in Coconut source)
    ([("Expires", b"0"),], nothing), ([  #497 (line in Coconut source)
            ("Expires", b"Tue, 02 Jan 2024 00:01:00 GMT"),  #500 (line in Coconut source)
            ("Cache-Control", b"max-age=10")],  #501 (line in Coconut source)
        Just(10)),  #503 (line in Coconut source)
    ([("Cache-Control", b"max-age=10"), ("Vary", b"Accept")], nothing),  #505 (line in Coconut source)
    ([("Cache-Control", b"max-age=10"), ("Vary", b"Accept-Encoding")], Just(10))])  #506 (line in Coconut source)
@_coconut_lazy_annotated  #508 (line in Coconut source)
def test_shouldCache(given: T.Any, expires: T.Any) -> None:  #508 (line in Coconut source)
    req = Req(Left(defaultManagerSettings), parseRequest_("http://a"))  #509 (line in Coconut source)
    res = _response()._replace(  #510 (line in Coconut source)
        responseHeaders=[(mk(name.encode()), value) for name, value in given])  #511 (line in Coconut source)
    entry = shouldCache(_now, req, res)  #513 (line in Coconut source)
    assert (fmap)(((lambda _coconut_obj: _coconut_obj.entryExpires) if TYPE_CHECKING else _coconut.operator.attrgetter("entryExpires")), entry) == ((fmap)(  #514 (line in Coconut source)
        lambda n: Just(addUTCTime(n, _now)), expires))  #515 (line in Coconut source)
    assert (  #517 (line in Coconut source)
        shouldCache(_now, req._replace(reqRequest=parseRequest_("POST http://a")), res)  #518 (line in Coconut source)
        == nothing)  #519 (line in Coconut source)
    _coconut_case_match_to_1 = entry  #521 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #522 (line in Coconut source)
    if TYPE_CHECKING:  #522 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #522 (line in Coconut source)
        _coconut_match_set_name_kept = _coconut.unmatched  #522 (line in Coconut source)
        kept = _coconut.unmatched  #522 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #522 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #522 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #522 (line in Coconut source)
            _coconut_match_set_name_kept = _coconut_match_temp_0[0]  #522 (line in Coconut source)
            _coconut_case_match_check_1 = True  #522 (line in Coconut source)
    if _coconut_case_match_check_1:  #522 (line in Coconut source)
        kept = _coconut_match_set_name_kept  #522 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #522 (line in Coconut source)
        assert validateEntry(_now, kept) == Just(res)  #523 (line in Coconut source)
        assert validateEntry(addUTCTime(3600, _now), kept) == nothing  #524 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #525 (line in Coconut source)
        if TYPE_CHECKING:  #525 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #525 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #525 (line in Coconut source)
            _coconut_match_temp_1 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #525 (line in Coconut source)
            if _coconut_match_temp_1 is not None:  #525 (line in Coconut source)
                _coconut_case_match_check_1 = True  #525 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #525 (line in Coconut source)
            pass  #526 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #521 (line in Coconut source)
        if TYPE_CHECKING:  #521 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #521 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #521 (line in Coconut source)
                _coconut.match_already_handled()  #521 (line in Coconut source)
            else:  #521 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #521 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #521 (line in Coconut source)


@_coconut_tco  #529 (line in Coconut source)
def _response() -> T.Any:  #529 (line in Coconut source)
    return _coconut_tail_call_of(_serving)(lambda url: unIO(get(url + "/fresh")))  #529 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_response)  #529 (line in Coconut source)


def test_cache_control() -> None:  #532 (line in Coconut source)
    assert _cache_control(b'public, private="Set-Cookie, X-A",no-cache, no-store, max-age=5, future=x, s-maxage=q') == [  #533 (line in Coconut source)
        Public(),  #534 (line in Coconut source)
        Private([mk(b"set-cookie"), mk(b"x-a")]),  #535 (line in Coconut source)
        NoCache([]),  #536 (line in Coconut source)
        NoStore(),  #537 (line in Coconut source)
        MaxAge(5),  #538 (line in Coconut source)
        Extension(),  #539 (line in Coconut source)
        Extension()]  #540 (line in Coconut source)
    assert _cache_control(b"") == [] and _cache_control(b"a b") == []  #542 (line in Coconut source)
    assert (  #543 (line in Coconut source)
        parseDate(b"Tuesday, 02-Jan-24 00:00:00 GMT")  #544 (line in Coconut source)
        == parseDate(b"Tue Jan  2 00:00:00 2024")  #545 (line in Coconut source)
        == Just(_now))  #546 (line in Coconut source)


# Signatures:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_cache_control)  #532 (line in Coconut source)


def test_aws() -> None:  #553 (line in Coconut source)
    # (from AWS's documentation of Signature Version 4)
    now = datetime.datetime(2015, 8, 30, 12, 36, 0, tzinfo=datetime.timezone.utc)  #555 (line in Coconut source)
    req = parseRequest_("https://iam.amazonaws.com/?Action=ListUsers&Version=2010-05-08")._replace(  #556 (line in Coconut source)
        requestHeaders=[  #557 (line in Coconut source)
            (mk(b"Content-Type"), b"application/x-www-form-urlencoded; charset=utf-8"),])  #558 (line in Coconut source)
    signed = AWS._sign(  #561 (line in Coconut source)
        now, b"AKIDEXAMPLE", b"wJalrXUtnFEMI/K7MDENG+bPxRfiCYEXAMPLEKEY", nothing, req)  #562 (line in Coconut source)
    assert dict(signed.requestHeaders)[mk(b"Authorization")] == (  #564 (line in Coconut source)
        b"AWS4-HMAC-SHA256 Credential=AKIDEXAMPLE/20150830/us-east-1/iam/aws4_request, "  #565 (line in Coconut source)
        + b"SignedHeaders=content-type;host;x-amz-date, "  #566 (line in Coconut source)
        + b"Signature=5d672d79c15b13162d9279b0855cfba6789a8edb4c82c400e06b5924a6f2b5d7")  #567 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_aws)  #553 (line in Coconut source)


@pytest.mark.parametrize("host, expected", [  #571 (line in Coconut source)
    (b"dynamodb.us-west-2.amazonaws.com", (b"dynamodb", b"us-west-2")),  #572 (line in Coconut source)
    (b"iam.amazonaws.com", (b"iam", b"us-east-1")),  #573 (line in Coconut source)
    (b"sts.amazonaws.com", (b"sts", b"us-east-1")),  #574 (line in Coconut source)
    (b"s3.amazonaws.com", (b"s3", b"us-east-1")),  #575 (line in Coconut source)
    (b"s3-eu-west-1.amazonaws.com", (b"s3", b"eu-west-1")),  #576 (line in Coconut source)
    (b"bucket.s3.amazonaws.com", (b"s3", b"us-east-1")),  #577 (line in Coconut source)
    (b"bucket.eu.s3-eu-west-1.amazonaws.com", (b"s3", b"eu-west-1")),  #578 (line in Coconut source)
    (b"bucket.s3.eu-west-1.amazonaws.com", (b"s3", b"eu-west-1")),  #579 (line in Coconut source)
    (b"abc.execute-api.us-west-2.amazonaws.com", (b"execute-api", b"us-west-2")),  #580 (line in Coconut source)
    (b"search.us-west-2.es.amazonaws.com", (b"es", b"us-west-2"))])  #581 (line in Coconut source)
@_coconut_lazy_annotated  #583 (line in Coconut source)
def test_aws_regions(host: bytes, expected: T.Any) -> None:  #583 (line in Coconut source)
    assert AWS._service_and_region(host) == expected  #584 (line in Coconut source)



def test_oauth_signature() -> None:  #587 (line in Coconut source)
    # (from Twitter's documentation, "Creating a signature")
    app = OAuth.newOAuth._replace(  #589 (line in Coconut source)
        oauthConsumerKey=b"xvz1evFS4wEEPTGEFPHBog",  #590 (line in Coconut source)
        oauthConsumerSecret=b"kAcSOqF21Fu85e7zjz7ZN2U4ZRhfV3WpwPAoE3Z7kBw")  #591 (line in Coconut source)
    cred = OAuth.newCredential(  #593 (line in Coconut source)
        b"370773112-GmHxMAgYyLbNEtIKZeRNFsMKPR9EyMZeS9weJAEb",  #594 (line in Coconut source)
        b"LswwdoUaIvS8ltyTt5jkRh4J50vUPVVHtR2YPi5kE")  #595 (line in Coconut source)
    token = OAuth.inserts([  #597 (line in Coconut source)
        (b"oauth_nonce", b"kYjzVBB8Y0ZFabxSWbWovY3uYSQ2pTgmZeNu2VS4cg"),  #598 (line in Coconut source)
        (b"oauth_timestamp", b"1318622958")],  #599 (line in Coconut source)
        OAuth._with_app(app, cred))  #600 (line in Coconut source)
    req = parseRequest_("POST https://api.twitter.com/1.1/statuses/update.json?include_entities=true")._replace(  #601 (line in Coconut source)
        requestHeaders=[(mk(b"Content-Type"), b"application/x-www-form-urlencoded"),],  #602 (line in Coconut source)
        requestBody=RequestBodyBS(  #603 (line in Coconut source)
            b"status=Hello%20Ladies%20%2b%20Gentlemen%2c%20a%20signed%20OAuth%20request%21"))  #604 (line in Coconut source)
    assert unIO(OAuth.genSign(app, token, req)) == b"hCtSmYh+iHYCEqBWrE7C7hYmtUk="  #607 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oauth_signature)  #587 (line in Coconut source)


@_coconut_tco  #613 (line in Coconut source)
def _coconut_lambda_0(req: T.Any):  #615 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodedForm)(req)  #615 (line in Coconut source)
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0)  #613 (line in Coconut source)



@pytest.mark.parametrize(  #610 (line in Coconut source)
    "how", [OAuth.HMACSHA1(), OAuth.HMACSHA256(), OAuth.HMACSHA512(), OAuth.PLAINTEXT()])  #611 (line in Coconut source)
@pytest.mark.parametrize("change", [  #613 (line in Coconut source)
    ident,  #614 (line in Coconut source)
    (_coconut_lambda_0),  #615 (line in Coconut source)
    _coconut.operator.methodcaller("_replace", method=b"POST", requestBody=RequestBodyBS(b"some, body"))])  #616 (line in Coconut source)
@_coconut_lazy_annotated  #618 (line in Coconut source)
def test_checkOAuth(how: T.Any, change: T.Any) -> None:  #618 (line in Coconut source)
    app = _oauth_app._replace(oauthSignatureMethod=how)  #619 (line in Coconut source)
    cred = OAuth.newCredential(b"tok&", b"sec+")  #620 (line in Coconut source)
    req = change(parseRequest_("http://example.com:81/a%20b?x=1+2&y=%26"))  #621 (line in Coconut source)
    signed = unIO(OAuth.signOAuth(app, cred, req))  #622 (line in Coconut source)

    @_coconut_tco  #624 (line in Coconut source)
    def check(app_: T.Any, cred_: T.Any, req_: T.Any) -> T.Any:  #624 (line in Coconut source)
        return _coconut_tail_call_of(unIO)(  #624 (line in Coconut source)
            runExceptT(OAuth.checkOAuth(app_, cred_, req_)))  #625 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"T": lambda: T})  #624 (line in Coconut source)


    bad_signature = Left(OAuth.OAuthException("Failed test of oauth_signature"))  #628 (line in Coconut source)
    assert check(app, cred, signed) == Right(signed)  #629 (line in Coconut source)
    assert check(app, cred, req) == Left(  #630 (line in Coconut source)
        OAuth.OAuthException("oauth_signature parameter not found"))  #631 (line in Coconut source)
    assert (  #633 (line in Coconut source)
        check(app._replace(oauthConsumerSecret=b"other"), cred, signed) == bad_signature)  #634 (line in Coconut source)
    assert check(app, OAuth.newCredential(b"tok&", b"other"), signed) == bad_signature  #636 (line in Coconut source)
    if how != OAuth.PLAINTEXT():  #637 (line in Coconut source)
        assert check(app, cred, signed._replace(queryString=b"?x=2")) == bad_signature  #638 (line in Coconut source)



@_coconut_tco  #641 (line in Coconut source)
def urlEncodedForm(req: T.Any) -> T.Any:  #641 (line in Coconut source)
    from prelude.Network.HTTP.Client import urlEncodedBody  #642 (line in Coconut source)
    return _coconut_tail_call_of(urlEncodedBody)([(b"a", b"b c"), (b"d", b"+")], req)  #643 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlEncodedForm)  #641 (line in Coconut source)


def test_oauth_body_hash() -> None:  #646 (line in Coconut source)
    req = parseRequest_("POST http://example.com")._replace(  #647 (line in Coconut source)
        requestBody=RequestBodyBS(b"one"))  #648 (line in Coconut source)
    cred = OAuth.newCredential(b"tok", b"sec")  #650 (line in Coconut source)
    signed = unIO(OAuth.signOAuth(_oauth_app, cred, req))  #651 (line in Coconut source)
    changed = signed._replace(requestBody=RequestBodyBS(b"two"))  #652 (line in Coconut source)
    assert unIO(runExceptT(OAuth.checkOAuth(_oauth_app, cred, changed))) == (  #653 (line in Coconut source)
        Left(OAuth.OAuthException("Failed test of oauth_body_hash")))  #654 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oauth_body_hash)  #646 (line in Coconut source)


def test_oauth_dance() -> None:  #658 (line in Coconut source)
    def check(url: str) -> None:  #659 (line in Coconut source)
        shared = unIO(newManager(defaultManagerSettings))  #660 (line in Coconut source)
        app = _oauth_app._replace(  #661 (line in Coconut source)
            oauthRequestUri=url + "/request_token",  #662 (line in Coconut source)
            oauthAccessTokenUri=url + "/access_token",  #663 (line in Coconut source)
            oauthAuthorizeUri=url + "/authorize",  #664 (line in Coconut source)
            oauthCallback=Just(b"http://me/done"),  #665 (line in Coconut source)
            oauthRealm=Just(b"here"))  #666 (line in Coconut source)
        temporary = unIO(OAuth.getTemporaryCredential(app, shared))  #668 (line in Coconut source)
        assert temporary == OAuth.newCredential(b"temp", b"ts")  #669 (line in Coconut source)
        assert parseSimpleQuery(OAuth.authorizeUrl(app, temporary).partition("?")[2].encode()) == [  #670 (line in Coconut source)
            (b"oauth_callback", b"http://me/done"),  #671 (line in Coconut source)
            (b"oauth_token", b"temp"),  #672 (line in Coconut source)
            (b"oauth_consumer_key", b"key")]  #673 (line in Coconut source)
        verified = OAuth.injectVerifier(b"1234", temporary)  #675 (line in Coconut source)
        cred = unIO(OAuth.getAccessToken(app, verified, shared))  #676 (line in Coconut source)
        assert dict(cred.unCredential) == {  #677 (line in Coconut source)
            b"oauth_token": b"tok", b"oauth_token_secret": b"sec", b"user": b"ann"}  #678 (line in Coconut source)
        request = OAuth.defaultAccessTokenRequest(app, verified, shared)  #680 (line in Coconut source)
        in_form = request._replace(accessTokenAddAuth=OAuth.addAuthBody)  #681 (line in Coconut source)
        assert unIO(OAuth.getAccessTokenWith(in_form)) == Right(cred)  #682 (line in Coconut source)
        wrong = app._replace(oauthConsumerSecret=b"wrong")  #683 (line in Coconut source)
        assert (  #684 (line in Coconut source)
            (isinstance)(  #686 (line in Coconut source)
            raised(lambda: unIO(OAuth.getAccessToken(wrong, verified, shared))),  #685 (line in Coconut source)
            OAuth.OAuthException))  #686 (line in Coconut source)
        req = unIO(OAuth.signOAuth(app, cred, parseRequest_(url + "/me?a=1")))  #688 (line in Coconut source)
        assert unIO(httpLbs(req, shared)).responseBody == b"ann"  #689 (line in Coconut source)
        # (and wreq's own)
        known = ((_coconut_op_U2e_U7e)(auth, Just(oauth1Auth(b"key", b"secret&", b"tok", b"sec"))))(defaults)  #691 (line in Coconut source)
        assert (_coconut_op_U5e_U2e)(unIO(postWith(known, url + "/me", {"a": "b"})), responseBody) == b"ann"  #692 (line in Coconut source)

    if not TYPE_CHECKING: _coconut_lazy_annotate_def(check, None, lambda: {"str": lambda: str})  #659 (line in Coconut source)


    _serving(check)  #694 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(test_oauth_dance)  #658 (line in Coconut source)
