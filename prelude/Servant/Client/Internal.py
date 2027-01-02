#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xaef389dd

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Servant/Client/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Client.Internal: turning a route's arguments into a request, and the
response into a result. What's meant to be used is exported by Servant.Client.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__))))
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
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-2])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.classes import bind  #8 (line in Coconut source)
from prelude.base.classes import fmap  #8 (line in Coconut source)
from prelude.base.classes import mappend  #8 (line in Coconut source)
from prelude.base.do_notation import do  #9 (line in Coconut source)
from prelude.base.instances import defines  #10 (line in Coconut source)
from prelude.base.instances import method  #10 (line in Coconut source)
from prelude.base.instances import noInstance  #10 (line in Coconut source)
from prelude.base.io import IO  #11 (line in Coconut source)
from prelude.base.types import Either  #12 (line in Coconut source)
from prelude.base.types import Just  #12 (line in Coconut source)
from prelude.base.types import Left  #12 (line in Coconut source)
from prelude.base.types import Maybe  #12 (line in Coconut source)
from prelude.base.types import Right  #12 (line in Coconut source)
from prelude.base.types import either  #12 (line in Coconut source)
from prelude.base.types import maybe  #12 (line in Coconut source)
from prelude.base.types import nothing  #12 (line in Coconut source)
from prelude.Control.Concurrent.STM import atomically  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import modifyTVar  #13 (line in Coconut source)
from prelude.Control.Concurrent.STM import readTVarIO  #13 (line in Coconut source)
from prelude.Control.Exception import finally_  #14 (line in Coconut source)
from prelude.Control.Exception import try_  #14 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #15 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #16 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #16 (line in Coconut source)
from prelude.Data.ByteString.Base64 import encode as encodeBase64  #17 (line in Coconut source)
from prelude.Data.Conduit import bracketP  #18 (line in Coconut source)
from prelude.Data.Conduit import fuse  #18 (line in Coconut source)
from prelude.Data.List import lookup  #19 (line in Coconut source)
from prelude.Data.Maybe import fromMaybe  #20 (line in Coconut source)
import prelude.Network.HTTP.Client as _Client  #21 (line in Coconut source)
from prelude.Network.HTTP.Conduit import bodyReaderSource  #22 (line in Coconut source)
from prelude.Network.HTTP.Conduit import requestBodySourceChunked  #22 (line in Coconut source)
from prelude.Network.HTTP.Media import MediaType  #23 (line in Coconut source)
from prelude.Network.HTTP.Media import matches  #23 (line in Coconut source)
from prelude.Network.HTTP.Media import parseAccept  #23 (line in Coconut source)
from prelude.Network.HTTP.Media import renderHeader  #23 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAccept  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hContentType  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import renderStdMethod  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import urlEncode  #31 (line in Coconut source)
import prelude.Servant.API.Internal as _A  #32 (line in Coconut source)
from prelude.Servant.API.ContentTypes import Accept  #33 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  #33 (line in Coconut source)
from prelude.Servant.API.ContentTypes import contentType  #33 (line in Coconut source)
from prelude.Servant.API.Modifiers import isRequired  #34 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import Headers  #35 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeadersOf  #35 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import buildHeadersTo  #35 (line in Coconut source)
from prelude.Servant.API.Stream import toSourceIO  #36 (line in Coconut source)
from prelude.Servant.Internal import BaseUrl  #37 (line in Coconut source)
from prelude.Servant.Internal import ClientEnv  #37 (line in Coconut source)
from prelude.Servant.Internal import ClientM  #37 (line in Coconut source)
from prelude.Servant.Internal import ConnectionError  #37 (line in Coconut source)
from prelude.Servant.Internal import DecodeFailure  #37 (line in Coconut source)
from prelude.Servant.Internal import FailureResponse  #37 (line in Coconut source)
from prelude.Servant.Internal import Https  #37 (line in Coconut source)
from prelude.Servant.Internal import InvalidContentTypeHeader  #37 (line in Coconut source)
from prelude.Servant.Internal import Request  #37 (line in Coconut source)
from prelude.Servant.Internal import Response  #37 (line in Coconut source)
from prelude.Servant.Internal import UnsupportedContentType  #37 (line in Coconut source)
from prelude.Web.HttpApiData import toHeader  #50 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #50 (line in Coconut source)
from prelude.Web.HttpApiData import toUrlPiece  #50 (line in Coconut source)

# Requests:


@_coconut_tco  #55 (line in Coconut source)
def appendToPath(piece: str, req: Request) -> Request:  #55 (line in Coconut source)
    """
    appendToPath :: Builder -> Request -> Request
    -- (given a piece of the path that isn't encoded yet)
    """  #59 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestPath=req.requestPath + b"/" + urlEncode(False, piece.encode()))  #60 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendToPath)  #55 (line in Coconut source)


@_coconut_tco  #63 (line in Coconut source)
def appendToQueryString(name: str, value: Maybe[str], req: Request) -> Request:  #63 (line in Coconut source)
    """
    appendToQueryString :: Text -> Maybe ByteString -> Request -> Request
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #67 (line in Coconut source)
        requestQueryString=(  #68 (line in Coconut source)
            *req.requestQueryString, (name.encode(), fmap(((lambda _coconut_obj: _coconut_obj.encode()) if TYPE_CHECKING else _coconut.operator.methodcaller("encode")), value))))  #69 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(appendToQueryString)  #63 (line in Coconut source)


@_coconut_tco  #74 (line in Coconut source)
def addHeader(name: T.Any, value: T.Any, req: Request) -> Request:  #74 (line in Coconut source)
    """
    addHeader :: ToHttpApiData a => HeaderName -> a -> Request -> Request
    """  #77 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #78 (line in Coconut source)
        requestHeaders=(*req.requestHeaders, (_header_name(name), toHeader(value))))  #79 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(addHeader)  #74 (line in Coconut source)


@_coconut_tco  #83 (line in Coconut source)
def setRequestBody(body: T.Any, media: MediaType, req: Request) -> Request:  #83 (line in Coconut source)
    """
    setRequestBody :: RequestBody -> MediaType -> Request -> Request
    -- the body is bytes, or a conduit of them
    """  #87 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestBody=Just((body, media)))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBody)  #83 (line in Coconut source)


@_coconut_tco  #91 (line in Coconut source)
def basicAuthReq(user: _A.BasicAuthData, req: Request) -> Request:  #91 (line in Coconut source)
    """
    basicAuthReq :: BasicAuthData -> Request -> Request
    """  #94 (line in Coconut source)
    return _coconut_tail_call_of(addHeader)(  #95 (line in Coconut source)
        hAuthorization,  #96 (line in Coconut source)
        b"Basic " + encodeBase64(user.basicAuthUsername + b":" + user.basicAuthPassword),  #97 (line in Coconut source)
        req)  #98 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicAuthReq)  #91 (line in Coconut source)


@_coconut_tco  #102 (line in Coconut source)
def _optional(mods: T.Any, x: T.Any) -> T.List[T.Any]:  #102 (line in Coconut source)
    """The argument for a query parameter or header, if there is one."""  #103 (line in Coconut source)
    if isRequired(mods):  #104 (line in Coconut source)
        return [x,]  #104 (line in Coconut source)
    return _coconut_tail_call_of(maybe)([], lambda value: [value,], x)  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_optional)  #102 (line in Coconut source)


if TYPE_CHECKING:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    def addToRequest(part: T.Any, args: T.Tuple[T.Any, ...], req: Request) -> Request:  #107 (line in Coconut source)
        """
    What a part of a route does to a request, given its argument if it has one.
    For one of your own, define an __addToRequest__(req, *args) method.
    """  #107 (line in Coconut source)

        _coconut_case_fields_0 = _coconut_match_fields(None, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #124 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #130 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, _A.QueryString, '_A.QueryString', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
        _coconut_case_fields_4 = _coconut_match_fields(None, _A.HeaderOf, '_A.HeaderOf', 3)  # type: _coconut_matched_fields  #140 (line in Coconut source)
        _coconut_case_fields_5 = _coconut_match_fields(None, _A.ReqBodyOf, '_A.ReqBodyOf', 3)  # type: _coconut_matched_fields  #142 (line in Coconut source)
        _coconut_case_fields_6 = _coconut_match_fields(None, _A.StreamBody, '_A.StreamBody', 3)  # type: _coconut_matched_fields  #145 (line in Coconut source)
        _coconut_case_part_0 = part  #113 (line in Coconut source)
        if (defines)(_coconut_case_part_0, "__addToRequest__"):  #117 (line in Coconut source)
            return method(_coconut_case_part_0, "__addToRequest__")(req, *args)  #118 (line in Coconut source)
        if _coconut.isinstance(part, str):  #119 (line in Coconut source)
            _coconut_case_name_0 = _coconut_sentinel  #119 (line in Coconut source)
            return appendToPath(_coconut_case_name_0, req)  #119 (line in Coconut source)
        _coconut_case_item_0 = part  #120 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(_A.CaptureOf, _coconut.typing.cast(_A.CaptureOf, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #120 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #120 (line in Coconut source)
        _coconut_case_item_1 = args  #120 (line in Coconut source)
        if _coconut.bool():  #120 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_0, _coconut_case_instance_0)  #120 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_1, _coconut.abc.Sequence)  #120 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_1) == 1  #120 (line in Coconut source)
            _coconut_case_x_0 = _coconut_case_item_1[0]  # pyright: ignore[reportGeneralTypeIssues]  #120 (line in Coconut source)
            return appendToPath(toUrlPiece(_coconut_case_x_0), req)  #120 (line in Coconut source)
        _coconut_case_item_2 = part  #121 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(_A.CaptureAll, _coconut.typing.cast(_A.CaptureAll, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #121 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #121 (line in Coconut source)
        _coconut_case_item_3 = args  #121 (line in Coconut source)
        if _coconut.bool():  #121 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_2, _coconut_case_instance_1)  #121 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_3, _coconut.abc.Sequence)  #121 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_3) == 1  #121 (line in Coconut source)
            _coconut_case_xs_0 = _coconut_case_item_3[0]  # pyright: ignore[reportGeneralTypeIssues]  #121 (line in Coconut source)
            return reduce(  #121 (line in Coconut source)
                lambda req, x: appendToPath(toUrlPiece(x), req), _coconut_case_xs_0, req)  #122 (line in Coconut source)
        _coconut_case_item_4 = part  #124 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #124 (line in Coconut source)
        _coconut_case_item_5 = args  #124 (line in Coconut source)
        if _coconut.bool():  #124 (line in Coconut source)
            _coconut_case_mods_0 = _coconut_case_name_1 = _coconut_sentinel  #124 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_4, _A.QueryParamOf)  #124 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_5, _coconut.abc.Sequence)  #124 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_5) == 1  #124 (line in Coconut source)
            _coconut_case_x_1 = _coconut_case_item_5[0]  # pyright: ignore[reportGeneralTypeIssues]  #124 (line in Coconut source)
            return reduce(  #125 (line in Coconut source)
                lambda req, x: appendToQueryString(_coconut_case_name_1, Just(toQueryParam(x)), req),  #126 (line in Coconut source)
                _optional(_coconut_case_mods_0, _coconut_case_x_1),  #127 (line in Coconut source)
                req)  #128 (line in Coconut source)
        _coconut_case_item_6 = part  #130 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #130 (line in Coconut source)
        _coconut_case_item_7 = args  #130 (line in Coconut source)
        if _coconut.bool():  #130 (line in Coconut source)
            _coconut_case_name_2 = _coconut_sentinel  #130 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_6, _A.QueryParams)  #130 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_7, _coconut.abc.Sequence)  #130 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_7) == 1  #130 (line in Coconut source)
            _coconut_case_xs_1 = _coconut_case_item_7[0]  # pyright: ignore[reportGeneralTypeIssues]  #130 (line in Coconut source)
            return reduce(  #131 (line in Coconut source)
                lambda req, x: appendToQueryString(_coconut_case_name_2, Just(toQueryParam(x)), req), _coconut_case_xs_1, req)  #132 (line in Coconut source)
        _coconut_case_item_8 = part  #134 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #134 (line in Coconut source)
        _coconut_case_item_9 = args  #134 (line in Coconut source)
        if _coconut.bool():  #134 (line in Coconut source)
            _coconut_case_name_3 = _coconut_sentinel  #134 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_8, _A.QueryFlag)  #134 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_9, _coconut.abc.Sequence)  #134 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_9) == 1  #134 (line in Coconut source)
            _coconut_case_x_2 = _coconut_case_item_9[0]  # pyright: ignore[reportGeneralTypeIssues]  #134 (line in Coconut source)
            return (appendToQueryString(_coconut_case_name_3, nothing, req) if _coconut_case_x_2 else req)  #135 (line in Coconut source)
        _coconut_case_item_10 = part  #137 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(_A.QueryString, _coconut.typing.cast(_A.QueryString, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #137 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #137 (line in Coconut source)
        _coconut_case_item_11 = args  #137 (line in Coconut source)
        if _coconut.bool():  #137 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_10, _coconut_case_instance_2)  #137 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_11, _coconut.abc.Sequence)  #137 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_11) == 1  #137 (line in Coconut source)
            query = _coconut_case_item_11[0]  # pyright: ignore[reportGeneralTypeIssues]  #137 (line in Coconut source)
            return req._replace(  #137 (line in Coconut source)
                requestQueryString=(*req.requestQueryString, *query))  #138 (line in Coconut source)
        _coconut_case_item_12 = part  #140 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #140 (line in Coconut source)
        _coconut_case_item_13 = args  #140 (line in Coconut source)
        if _coconut.bool():  #140 (line in Coconut source)
            _coconut_case_mods_1 = _coconut_case_name_4 = _coconut_sentinel  #140 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_12, _A.HeaderOf)  #140 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_13, _coconut.abc.Sequence)  #140 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_13) == 1  #140 (line in Coconut source)
            _coconut_case_x_3 = _coconut_case_item_13[0]  # pyright: ignore[reportGeneralTypeIssues]  #140 (line in Coconut source)
            return reduce(lambda req, x: addHeader(_coconut_case_name_4, x, req), _optional(_coconut_case_mods_1, _coconut_case_x_3), req)  #141 (line in Coconut source)
        _coconut_case_item_14 = part  #142 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #142 (line in Coconut source)
        _coconut_case_item_15 = args  #142 (line in Coconut source)
        if _coconut.bool():  #142 (line in Coconut source)
            ctypes = _coconut_sentinel  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_14, _A.ReqBodyOf)  #142 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_15, _coconut.abc.Sequence)  #142 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_15) == 1  #142 (line in Coconut source)
            _coconut_case_x_4 = _coconut_case_item_15[0]  # pyright: ignore[reportGeneralTypeIssues]  #142 (line in Coconut source)
            return setRequestBody(  #142 (line in Coconut source)
                ctypes[0].mimeRender(_coconut_case_x_4), contentType(ctypes[0]), req)  #143 (line in Coconut source)
        _coconut_case_item_16 = part  #145 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #145 (line in Coconut source)
        _coconut_case_item_17 = args  #145 (line in Coconut source)
        if _coconut.bool():  #145 (line in Coconut source)
            framing = ctype = _coconut_sentinel  #145 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_16, _A.StreamBody)  #145 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_17, _coconut.abc.Sequence)  #145 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_17) == 1  #145 (line in Coconut source)
            _coconut_case_xs_2 = _coconut_case_item_17[0]  # pyright: ignore[reportGeneralTypeIssues]  #145 (line in Coconut source)
            return setRequestBody(  #146 (line in Coconut source)
                fuse(toSourceIO(_coconut_case_xs_2), framing.framingRender(ctype.mimeRender)),  #147 (line in Coconut source)
                contentType(ctype),  #148 (line in Coconut source)
                req)  #149 (line in Coconut source)
        _coconut_case_item_18 = part  #151 (line in Coconut source)
        _coconut_case_instance_3 = _coconut.instance_of(_A.BasicAuth, _coconut.typing.cast(_A.BasicAuth, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #151 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #151 (line in Coconut source)
        _coconut_case_item_19 = args  #151 (line in Coconut source)
        if _coconut.bool():  #151 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_18, _coconut_case_instance_3)  #151 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_19, _coconut.abc.Sequence)  #151 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_19) == 1  #151 (line in Coconut source)
            user = _coconut_case_item_19[0]  # pyright: ignore[reportGeneralTypeIssues]  #151 (line in Coconut source)
            return basicAuthReq(user, req)  #151 (line in Coconut source)
        _coconut_case_item_20 = part  #152 (line in Coconut source)
        _coconut_case_instance_4 = _coconut.instance_of(_A.AuthProtect, _coconut.typing.cast(_A.AuthProtect, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #152 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #152 (line in Coconut source)
        _coconut_case_item_21 = args  #152 (line in Coconut source)
        if _coconut.bool():  #152 (line in Coconut source)
            assert _coconut.is_instance(_coconut_case_item_20, _coconut_case_instance_4)  #152 (line in Coconut source)
            assert _coconut.isinstance(_coconut_case_item_21, _coconut.abc.Sequence)  #152 (line in Coconut source)
            assert _coconut.len(_coconut_case_item_21) == 1  #152 (line in Coconut source)
            auth = _coconut_case_item_21[0]  # pyright: ignore[reportGeneralTypeIssues]  #152 (line in Coconut source)
            return auth.authenticate(  #152 (line in Coconut source)
                auth.authClientData, req)  #153 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((args,)))  #155 (line in Coconut source)
        if _coconut.isinstance(args, _coconut.abc.Sequence) and _coconut.len(args) == 0:  #155 (line in Coconut source)
            return req  #155 (line in Coconut source)
        _coconut_case_part_1 = _coconut_sentinel  #156 (line in Coconut source)
        return noInstance("HasClient", _coconut_case_part_1)  #156 (line in Coconut source)


else:  #107 (line in Coconut source)
    @_coconut_tco  #107 (line in Coconut source)
    @_coconut_match_params('0 part, args, req', {"part": 'T.Any', "args": 'T.Tuple[T.Any, ...]', "req": 'Request', "return": 'Request'})  #107 (line in Coconut source)
    def addToRequest(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #107 (line in Coconut source)
        """
    What a part of a route does to a request, given its argument if it has one.
    For one of your own, define an __addToRequest__(req, *args) method.
    """  #107 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #107 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #107 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #107 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #107 (line in Coconut source)
        if not _coconut_match_check_0:  #113 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #113 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len <= 3) and ((_coconut_match_args_len > 0) != ("part" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("args" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #113 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("part")  #113 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("args")  #113 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #113 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_temp_0  #113 (line in Coconut source)
                _coconut_match_set_name_args = _coconut_match_temp_1  #113 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_2  #113 (line in Coconut source)
                if not _coconut_match_kwargs:  #113 (line in Coconut source)
                    _coconut_match_check_0 = True  #113 (line in Coconut source)
            if _coconut_match_check_0:  #113 (line in Coconut source)
                part = _coconut_match_set_name_part  #113 (line in Coconut source)
                args = _coconut_match_set_name_args  #113 (line in Coconut source)
                req = _coconut_match_set_name_req  #113 (line in Coconut source)
                if (defines)(part, "__addToRequest__"):  #117 (line in Coconut source)

                    return _coconut_tail_call_of(method(part, "__addToRequest__"))(req, *args)  #118 (line in Coconut source)
                else:  #117 (line in Coconut source)
                    _coconut_match_check_0 = False  #113 (line in Coconut source)

        if not _coconut_match_check_0:  #119 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #119 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("name" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #119 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_args[0], str):  #119 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_args[0]  #119 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #119 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_3  #119 (line in Coconut source)
                    if not _coconut_match_kwargs:  #119 (line in Coconut source)
                        _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                name = _coconut_match_set_name_name  #119 (line in Coconut source)
                req = _coconut_match_set_name_req  #119 (line in Coconut source)

                return _coconut_tail_call_of(appendToPath)(name, req)  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #120 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #120 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureOf):  #120 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_args[1]  #120 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #120 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list) or _coconut.isinstance(_coconut_match_temp_4, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_4, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_4) == 1):  #120 (line in Coconut source)
                        _coconut_match_set_name_x = _coconut_match_temp_4[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_5  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                x = _coconut_match_set_name_x  #120 (line in Coconut source)
                req = _coconut_match_set_name_req  #120 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_4, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_4, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_4, _coconut.str_like_types)):  #120 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_ `isinstance` _A.CaptureOf, (x,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #120 (line in Coconut source)

                return _coconut_tail_call_of(appendToPath)(toUrlPiece(x), req)  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #121 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #121 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.CaptureAll):  #121 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_args[1]  #121 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #121 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list) or _coconut.isinstance(_coconut_match_temp_6, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_6, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_6) == 1):  #121 (line in Coconut source)
                        _coconut_match_set_name_xs = _coconut_match_temp_6[0]  #121 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_7  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #121 (line in Coconut source)
                req = _coconut_match_set_name_req  #121 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_6, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_6, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_6, _coconut.str_like_types)):  #121 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_ `isinstance` _A.CaptureAll, (xs,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #121 (line in Coconut source)

                return reduce(  #121 (line in Coconut source)
                    lambda req, x: appendToPath(toUrlPiece(x), req), xs, req)  #122 (line in Coconut source)

        if not _coconut_match_check_0:  #124 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #124 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #124 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0]  #124 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1]  #124 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #124 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_8, _A.QueryParamOf)) and ((_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list) or _coconut.isinstance(_coconut_match_temp_9, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_9, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_9) == 1):  #124 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_fields(_coconut_match_temp_8, _A.QueryParamOf, '_A.QueryParamOf', 3)  # type: _coconut_matched_fields  #124 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_9[0]  #124 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_10  #124 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #124 (line in Coconut source)
                        _coconut_match_set_name_mods = _coconut_match_temp_11[0]  #124 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_11[1]  #124 (line in Coconut source)
                        if not _coconut_match_kwargs:  #124 (line in Coconut source)
                            _coconut_match_check_0 = True  #124 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_11 is None:  #124 (line in Coconut source)
                        _coconut_match_check_0 = None  #124 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_8, _A.QueryParamOf, '_A.QueryParamOf', 3, ())  #124 (line in Coconut source)
            if _coconut_match_check_0:  #124 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #124 (line in Coconut source)
                name = _coconut_match_set_name_name  #124 (line in Coconut source)
                x = _coconut_match_set_name_x  #124 (line in Coconut source)
                req = _coconut_match_set_name_req  #124 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_9, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_9, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_9, _coconut.str_like_types)):  #124 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.QueryParamOf(mods, name, _), (x,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #124 (line in Coconut source)

                return reduce(  #125 (line in Coconut source)
                    lambda req, x: appendToQueryString(name, Just(toQueryParam(x)), req),  #126 (line in Coconut source)
                    _optional(mods, x),  #127 (line in Coconut source)
                    req)  #128 (line in Coconut source)

        if not _coconut_match_check_0:  #130 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #130 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #130 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0]  #130 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1]  #130 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #130 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_12, _A.QueryParams)) and ((_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list) or _coconut.isinstance(_coconut_match_temp_13, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_13, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_13) == 1):  #130 (line in Coconut source)
                    _coconut_match_temp_15 = _coconut_match_fields(_coconut_match_temp_12, _A.QueryParams, '_A.QueryParams', 2)  # type: _coconut_matched_fields  #130 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_13[0]  #130 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_14  #130 (line in Coconut source)
                    if _coconut_match_temp_15 is not None:  #130 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_15[0]  #130 (line in Coconut source)
                        if not _coconut_match_kwargs:  #130 (line in Coconut source)
                            _coconut_match_check_0 = True  #130 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_15 is None:  #130 (line in Coconut source)
                        _coconut_match_check_0 = None  #130 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_12, _A.QueryParams, '_A.QueryParams', 2, ())  #130 (line in Coconut source)
            if _coconut_match_check_0:  #130 (line in Coconut source)
                name = _coconut_match_set_name_name  #130 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #130 (line in Coconut source)
                req = _coconut_match_set_name_req  #130 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_13, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_13, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_13, _coconut.str_like_types)):  #130 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.QueryParams(name, _), (xs,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #130 (line in Coconut source)

                return reduce(  #131 (line in Coconut source)
                    lambda req, x: appendToQueryString(name, Just(toQueryParam(x)), req), xs, req)  #132 (line in Coconut source)

        if not _coconut_match_check_0:  #134 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #134 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #134 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0]  #134 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1]  #134 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #134 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_16, _A.QueryFlag)) and ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 1):  #134 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_16, _A.QueryFlag, '_A.QueryFlag', 1)  # type: _coconut_matched_fields  #134 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_17[0]  #134 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_18  #134 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #134 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_19[0]  #134 (line in Coconut source)
                        if not _coconut_match_kwargs:  #134 (line in Coconut source)
                            _coconut_match_check_0 = True  #134 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_19 is None:  #134 (line in Coconut source)
                        _coconut_match_check_0 = None  #134 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_16, _A.QueryFlag, '_A.QueryFlag', 1, ())  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)
                name = _coconut_match_set_name_name  #134 (line in Coconut source)
                x = _coconut_match_set_name_x  #134 (line in Coconut source)
                req = _coconut_match_set_name_req  #134 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #134 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.QueryFlag(name), (x,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #134 (line in Coconut source)

                if x:  #135 (line in Coconut source)
                    return _coconut_tail_call_of(appendToQueryString)(name, nothing, req)  #135 (line in Coconut source)
                return req  #135 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #137 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #137 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1]  #137 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #137 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_20, _A.QueryString)) and ((_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list) or _coconut.isinstance(_coconut_match_temp_21, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_21, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_21) == 1):  #137 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_fields(_coconut_match_temp_20, _A.QueryString, '_A.QueryString', 0)  # type: _coconut_matched_fields  #137 (line in Coconut source)
                    _coconut_match_set_name_query = _coconut_match_temp_21[0]  #137 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_22  #137 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #137 (line in Coconut source)
                        if not _coconut_match_kwargs:  #137 (line in Coconut source)
                            _coconut_match_check_0 = True  #137 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_23 is None:  #137 (line in Coconut source)
                        _coconut_match_check_0 = None  #137 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_20, _A.QueryString, '_A.QueryString', 0, ())  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                query = _coconut_match_set_name_query  #137 (line in Coconut source)
                req = _coconut_match_set_name_req  #137 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_21, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_21, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_21, _coconut.str_like_types)):  #137 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.QueryString(), (query,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #137 (line in Coconut source)

                return _coconut_tail_call_of(req._replace)(  #137 (line in Coconut source)
                    requestQueryString=(*req.requestQueryString, *query))  #138 (line in Coconut source)

        if not _coconut_match_check_0:  #140 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #140 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #140 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #140 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[1]  #140 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #140 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_24, _A.HeaderOf)) and ((_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list) or _coconut.isinstance(_coconut_match_temp_25, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_25, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_25) == 1):  #140 (line in Coconut source)
                    _coconut_match_temp_27 = _coconut_match_fields(_coconut_match_temp_24, _A.HeaderOf, '_A.HeaderOf', 3)  # type: _coconut_matched_fields  #140 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_25[0]  #140 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_26  #140 (line in Coconut source)
                    if _coconut_match_temp_27 is not None:  #140 (line in Coconut source)
                        _coconut_match_set_name_mods = _coconut_match_temp_27[0]  #140 (line in Coconut source)
                        _coconut_match_set_name_name = _coconut_match_temp_27[1]  #140 (line in Coconut source)
                        if not _coconut_match_kwargs:  #140 (line in Coconut source)
                            _coconut_match_check_0 = True  #140 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_27 is None:  #140 (line in Coconut source)
                        _coconut_match_check_0 = None  #140 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_24, _A.HeaderOf, '_A.HeaderOf', 3, ())  #140 (line in Coconut source)
            if _coconut_match_check_0:  #140 (line in Coconut source)
                mods = _coconut_match_set_name_mods  #140 (line in Coconut source)
                name = _coconut_match_set_name_name  #140 (line in Coconut source)
                x = _coconut_match_set_name_x  #140 (line in Coconut source)
                req = _coconut_match_set_name_req  #140 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_25, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_25, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_25, _coconut.str_like_types)):  #140 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.HeaderOf(mods, name, _), (x,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #140 (line in Coconut source)

                return reduce(lambda req, x: addHeader(name, x, req), _optional(mods, x), req)  #141 (line in Coconut source)

        if not _coconut_match_check_0:  #142 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #142 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #142 (line in Coconut source)
                _coconut_match_temp_28 = _coconut_match_args[0]  #142 (line in Coconut source)
                _coconut_match_temp_29 = _coconut_match_args[1]  #142 (line in Coconut source)
                _coconut_match_temp_30 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #142 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_28, _A.ReqBodyOf)) and ((_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list) or _coconut.isinstance(_coconut_match_temp_29, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_29, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_29) == 1):  #142 (line in Coconut source)
                    _coconut_match_temp_31 = _coconut_match_fields(_coconut_match_temp_28, _A.ReqBodyOf, '_A.ReqBodyOf', 3)  # type: _coconut_matched_fields  #142 (line in Coconut source)
                    _coconut_match_set_name_x = _coconut_match_temp_29[0]  #142 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_30  #142 (line in Coconut source)
                    if _coconut_match_temp_31 is not None:  #142 (line in Coconut source)
                        _coconut_match_set_name_ctypes = _coconut_match_temp_31[1]  #142 (line in Coconut source)
                        if not _coconut_match_kwargs:  #142 (line in Coconut source)
                            _coconut_match_check_0 = True  #142 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_31 is None:  #142 (line in Coconut source)
                        _coconut_match_check_0 = None  #142 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_28, _A.ReqBodyOf, '_A.ReqBodyOf', 3, ())  #142 (line in Coconut source)
            if _coconut_match_check_0:  #142 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #142 (line in Coconut source)
                x = _coconut_match_set_name_x  #142 (line in Coconut source)
                req = _coconut_match_set_name_req  #142 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_29, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_29, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_29, _coconut.str_like_types)):  #142 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.ReqBodyOf(_, ctypes, _), (x,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #142 (line in Coconut source)

                return _coconut_tail_call_of(setRequestBody)(  #142 (line in Coconut source)
                    ctypes[0].mimeRender(x), contentType(ctypes[0]), req)  #143 (line in Coconut source)

        if not _coconut_match_check_0:  #145 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #145 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #145 (line in Coconut source)
                _coconut_match_temp_32 = _coconut_match_args[0]  #145 (line in Coconut source)
                _coconut_match_temp_33 = _coconut_match_args[1]  #145 (line in Coconut source)
                _coconut_match_temp_34 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #145 (line in Coconut source)
                if (_coconut_isinstance(_coconut_match_temp_32, _A.StreamBody)) and ((_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list) or _coconut.isinstance(_coconut_match_temp_33, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_33, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_33) == 1):  #145 (line in Coconut source)
                    _coconut_match_temp_35 = _coconut_match_fields(_coconut_match_temp_32, _A.StreamBody, '_A.StreamBody', 3)  # type: _coconut_matched_fields  #145 (line in Coconut source)
                    _coconut_match_set_name_xs = _coconut_match_temp_33[0]  #145 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_34  #145 (line in Coconut source)
                    if _coconut_match_temp_35 is not None:  #145 (line in Coconut source)
                        _coconut_match_set_name_framing = _coconut_match_temp_35[0]  #145 (line in Coconut source)
                        _coconut_match_set_name_ctype = _coconut_match_temp_35[1]  #145 (line in Coconut source)
                        if not _coconut_match_kwargs:  #145 (line in Coconut source)
                            _coconut_match_check_0 = True  #145 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_35 is None:  #145 (line in Coconut source)
                        _coconut_match_check_0 = None  #145 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_32, _A.StreamBody, '_A.StreamBody', 3, ())  #145 (line in Coconut source)
            if _coconut_match_check_0:  #145 (line in Coconut source)
                framing = _coconut_match_set_name_framing  #145 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #145 (line in Coconut source)
                xs = _coconut_match_set_name_xs  #145 (line in Coconut source)
                req = _coconut_match_set_name_req  #145 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_33, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_33, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_33, _coconut.str_like_types)):  #145 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_A.StreamBody(framing, ctype, _), (xs,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #145 (line in Coconut source)

                return _coconut_tail_call_of(setRequestBody)(  #146 (line in Coconut source)
                    fuse(toSourceIO(xs), framing.framingRender(ctype.mimeRender)),  #147 (line in Coconut source)
                    contentType(ctype),  #148 (line in Coconut source)
                    req)  #149 (line in Coconut source)

        if not _coconut_match_check_0:  #151 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #151 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #151 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.BasicAuth):  #151 (line in Coconut source)
                    _coconut_match_temp_36 = _coconut_match_args[1]  #151 (line in Coconut source)
                    _coconut_match_temp_37 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #151 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list) or _coconut.isinstance(_coconut_match_temp_36, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_36, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_36) == 1):  #151 (line in Coconut source)
                        _coconut_match_set_name_user = _coconut_match_temp_36[0]  #151 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_37  #151 (line in Coconut source)
                        if not _coconut_match_kwargs:  #151 (line in Coconut source)
                            _coconut_match_check_0 = True  #151 (line in Coconut source)
            if _coconut_match_check_0:  #151 (line in Coconut source)
                user = _coconut_match_set_name_user  #151 (line in Coconut source)
                req = _coconut_match_set_name_req  #151 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_36, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_36, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_36, _coconut.str_like_types)):  #151 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_ `isinstance` _A.BasicAuth, (user,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #151 (line in Coconut source)

                return _coconut_tail_call_of(basicAuthReq)(user, req)  #151 (line in Coconut source)

        if not _coconut_match_check_0:  #152 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #152 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #152 (line in Coconut source)
                if (isinstance)(_coconut_match_args[0], _A.AuthProtect):  #152 (line in Coconut source)
                    _coconut_match_temp_38 = _coconut_match_args[1]  #152 (line in Coconut source)
                    _coconut_match_temp_39 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #152 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list) or _coconut.isinstance(_coconut_match_temp_38, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_38, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_38) == 1):  #152 (line in Coconut source)
                        _coconut_match_set_name_auth = _coconut_match_temp_38[0]  #152 (line in Coconut source)
                        _coconut_match_set_name_req = _coconut_match_temp_39  #152 (line in Coconut source)
                        if not _coconut_match_kwargs:  #152 (line in Coconut source)
                            _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)
                auth = _coconut_match_set_name_auth  #152 (line in Coconut source)
                req = _coconut_match_set_name_req  #152 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_38, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_38, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_38, _coconut.str_like_types)):  #152 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_ `isinstance` _A.AuthProtect, (auth,), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #152 (line in Coconut source)

                return _coconut_tail_call_of(auth.authenticate)(  #152 (line in Coconut source)
                    auth.authClientData, req)  #153 (line in Coconut source)

        if not _coconut_match_check_0:  #155 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #155 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("req" in _coconut_match_kwargs)):  #155 (line in Coconut source)
                _coconut_match_temp_40 = _coconut_match_args[1]  #155 (line in Coconut source)
                _coconut_match_temp_41 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("req")  #155 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list) or _coconut.isinstance(_coconut_match_temp_40, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_40, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_40) == 0):  #155 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_41  #155 (line in Coconut source)
                    if not _coconut_match_kwargs:  #155 (line in Coconut source)
                        _coconut_match_check_0 = True  #155 (line in Coconut source)
            if _coconut_match_check_0:  #155 (line in Coconut source)
                req = _coconut_match_set_name_req  #155 (line in Coconut source)
                if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_40, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_40, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_40, _coconut.str_like_types)):  #155 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(_, (), req)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #155 (line in Coconut source)

                return req  #155 (line in Coconut source)

        if not _coconut_match_check_0:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("part" not in _coconut_match_kwargs):  #156 (line in Coconut source)
                _coconut_match_set_name_part = _coconut_match_args[0]  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_0 = True  #156 (line in Coconut source)
            if _coconut_match_check_0:  #156 (line in Coconut source)
                part = _coconut_match_set_name_part  #156 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasClient", part)  #156 (line in Coconut source)



        if not _coconut_match_check_0:  #107 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def addToRequest', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_0 is None and _coconut_match_left_out_0)  #107 (line in Coconut source)




def _query_item(name: bytes, value: Maybe[bytes]) -> bytes:  #159 (line in Coconut source)
    return urlEncode(True, name) + maybe(b"", lambda x: b"=" + urlEncode(True, x), value)  #160 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_item)  #159 (line in Coconut source)


@_coconut_tco  #163 (line in Coconut source)
def defaultMakeClientRequest(base: BaseUrl, req: Request) -> IO[_Client.Request]:  #163 (line in Coconut source)
    """
    defaultMakeClientRequest :: BaseUrl -> Request -> IO Client.Request
    -- the request of http-client's that a request is
    """  #167 (line in Coconut source)
    _coconut_where_items_0 = [_query_item(name, value) for name, value in req.requestQueryString]  #181 (line in Coconut source)
    _coconut_where_accept_0 = (  #182 (line in Coconut source)
        [(hAccept, renderHeader(req.requestAccept)),] if req.requestAccept else [])  #183 (line in Coconut source)
    if TYPE_CHECKING:  #185 (line in Coconut source)
        _coconut_lambda_0 = (lambda _coconut_lambda_arg_0: ([([(hContentType, renderHeader(media)),]) for [_coconut_wildcard, media] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0]))  #187 (line in Coconut source)
    else:  #185 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #185 (line in Coconut source)
        def _coconut_lambda_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #185 (line in Coconut source)
            if TYPE_CHECKING:  #185 (line in Coconut source)
                _coconut_match_set_name_media = _coconut.unmatched  #185 (line in Coconut source)
                media = _coconut.unmatched  #187 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #187 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #185 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, media))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            _coconut_match_temp_42 = _coconut_match_args[0]  #185 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list) or _coconut.isinstance(_coconut_match_temp_42, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_42, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_42) == 2)):  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, media))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            _coconut_match_set_name_media = _coconut_match_temp_42[1]  #185 (line in Coconut source)
            if _coconut_match_kwargs:  #185 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((_, media))', _coconut_match_args, _coconut_match_kwargs)  #185 (line in Coconut source)
            media = _coconut_match_set_name_media  #185 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_42, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_42, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_42, _coconut.str_like_types)):  #185 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((_, media))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #185 (line in Coconut source)
            return [(hContentType, renderHeader(media)),]  #187 (line in Coconut source)

    _coconut_where_content_0 = maybe([],  #185 (line in Coconut source)
        (((lambda _coconut_lambda_arg_0: ([([(hContentType, renderHeader(media)),]) for [_coconut_wildcard, media] in ((_coconut_lambda_arg_0,) if _coconut.isinstance(_coconut_lambda_arg_0, _coconut.abc.Iterable) else ())][0])) if TYPE_CHECKING else _coconut_lambda_0)),  #187 (line in Coconut source)
        req.requestBody)  #188 (line in Coconut source)
    _coconut_where_headers_0 = [  #190 (line in Coconut source)
        *_coconut_where_accept_0, *_coconut_where_content_0, *(  #192 (line in Coconut source)
            (name, x)  #194 (line in Coconut source)
            for name, x in req.requestHeaders  #195 (line in Coconut source)
            if name not in (hAccept, hContentType))]  #196 (line in Coconut source)


    return _coconut_tail_call_of(IO.__pure__)(_Client.defaultRequest._replace(  #168 (line in Coconut source)
        method=req.requestMethod,  #169 (line in Coconut source)
        secure=base.baseUrlScheme == Https(),  #170 (line in Coconut source)
        host=base.baseUrlHost.encode(),  #171 (line in Coconut source)
        port=base.baseUrlPort,  #172 (line in Coconut source)
        path=base.baseUrlPath.encode() + req.requestPath or b"/",  #173 (line in Coconut source)
        queryString=b"?" + b"&".join(_coconut_where_items_0) if _coconut_where_items_0 else b"",  #174 (line in Coconut source)
        requestHeaders=_coconut_where_headers_0,  #175 (line in Coconut source)
        requestBody=maybe(  #176 (line in Coconut source)
            _Client.RequestBodyBS(b""), _coconut_base_compose(_coconut.operator.itemgetter((0)), (_request_body, 0, False)), req.requestBody),  #177 (line in Coconut source)
        requestVersion=req.requestHttpVersion))  #179 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultMakeClientRequest)  #163 (line in Coconut source)


if TYPE_CHECKING:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    def _request_body(body: T.Any) -> _Client.RequestBody:  #201 (line in Coconut source)

        if _coconut.isinstance(body, bytes):  #203 (line in Coconut source)
            _coconut_case_body_0 = body  #203 (line in Coconut source)
            return _Client.RequestBodyBS(_coconut_case_body_0)  #203 (line in Coconut source)
        return requestBodySourceChunked(body)  #204 (line in Coconut source)


# Responses:


else:  #201 (line in Coconut source)
    @_coconut_tco  #201 (line in Coconut source)
    @_coconut_match_params('0 body', {"body": 'T.Any', "return": '_Client.RequestBody'})  #201 (line in Coconut source)
    def _request_body(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #201 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #201 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #201 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #201 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #201 (line in Coconut source)
        if not _coconut_match_check_1:  #203 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #203 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("body" in _coconut_match_kwargs)):  #203 (line in Coconut source)
                _coconut_match_temp_43 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("body")  #203 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_43, bytes):  #203 (line in Coconut source)
                    _coconut_match_set_name_body = _coconut_match_temp_43  #203 (line in Coconut source)
                    if not _coconut_match_kwargs:  #203 (line in Coconut source)
                        _coconut_match_check_1 = True  #203 (line in Coconut source)
            if _coconut_match_check_1:  #203 (line in Coconut source)
                body = _coconut_match_set_name_body  #203 (line in Coconut source)

                return _coconut_tail_call_of(_Client.RequestBodyBS)(body)  #203 (line in Coconut source)

        if not _coconut_match_check_1:  #204 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #204 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("body" in _coconut_match_kwargs)):  #204 (line in Coconut source)
                _coconut_match_temp_44 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("body")  #204 (line in Coconut source)
                _coconut_match_set_name_body = _coconut_match_temp_44  #204 (line in Coconut source)
                if not _coconut_match_kwargs:  #204 (line in Coconut source)
                    _coconut_match_check_1 = True  #204 (line in Coconut source)
            if _coconut_match_check_1:  #204 (line in Coconut source)
                body = _coconut_match_set_name_body  #204 (line in Coconut source)

                return _coconut_tail_call_of(requestBodySourceChunked)(body)  #204 (line in Coconut source)






        if _coconut_match_check_1 is False:  #201 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _request_body', _coconut_match_args, _coconut_match_kwargs)  #201 (line in Coconut source)




@_coconut_tco  #210 (line in Coconut source)
def performRequest(open_: T.Any, env: ClientEnv, req: Request) -> IO[T.Any]:  #210 (line in Coconut source)
    """The response that env's server gives, by a function like responseOpenHistory."""  #211 (line in Coconut source)
    return _coconut_tail_call_of((bind))((env.makeClientRequest or defaultMakeClientRequest)(env.baseUrl, req),  #212 (line in Coconut source)
        (lambda request: maybe(  #213 (line in Coconut source)
            fmap(((lambda _coconut_obj: _coconut_obj.hrFinalResponse) if TYPE_CHECKING else _coconut.operator.attrgetter("hrFinalResponse")), open_(request, env.manager)),  #214 (line in Coconut source)
            _coconut_partial(_with_cookies, open_, env, request),  #215 (line in Coconut source)
            env.cookieJar)))  #216 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(performRequest)  #210 (line in Coconut source)


@do  #221 (line in Coconut source)
@_coconut_lazy_annotated  #222 (line in Coconut source)
async def _with_cookies(  #222 (line in Coconut source)
    open_: T.Any,  #223 (line in Coconut source)
    env: ClientEnv,  #224 (line in Coconut source)
    req: _Client.Request,  #225 (line in Coconut source)
    jar: T.Any  #226 (line in Coconut source)
    ) -> IO[T.Any]:  #227 (line in Coconut source)
    """Sends the cookies in a TVar's jar, and keeps the ones that come back."""  #228 (line in Coconut source)
    before = await readTVarIO(jar)  #229 (line in Coconut source)
    res = (  #230 (line in Coconut source)
        await open_(req._replace(cookieJar=Just(before)), env.manager)  #231 (line in Coconut source)
        ).hrFinalResponse  #232 (line in Coconut source)
    # (another request might have changed it in the meantime)
    await atomically(modifyTVar(jar, lambda now: (  #234 (line in Coconut source)
        res.responseCookieJar if now == before else (mappend)(now, res.responseCookieJar))))  #235 (line in Coconut source)
    return IO.__pure__(res)  #237 (line in Coconut source)



@_coconut_tco  #240 (line in Coconut source)
def _whole(req: _Client.Request, manager: T.Any) -> IO[T.Any]:  #240 (line in Coconut source)
    """responseOpenHistory, with all of the body read."""  #241 (line in Coconut source)
    return _coconut_tail_call_of(_Client.withResponseHistory)(req, manager, lambda got: fmap(  #242 (line in Coconut source)
        lambda pieces: got._replace(  #243 (line in Coconut source)
            hrFinalResponse=got.hrFinalResponse._replace(responseBody=b"".join(pieces))),  #244 (line in Coconut source)
        _Client.brConsume(got.hrFinalResponse.responseBody)))  #246 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_whole)  #240 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def _received(res: T.Any) -> Response[T.Any]:  #250 (line in Coconut source)
    return _coconut_tail_call_of(Response)(  #251 (line in Coconut source)
        res.responseStatus, res.responseHeaders, res.responseVersion, res.responseBody)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_received)  #250 (line in Coconut source)


def _is_accepted(statuses: _coconut.typing.Optional[T.Container[int]], code: int) -> bool:  #256 (line in Coconut source)
    return (200 <= code < 300 if statuses is None else code in statuses)  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_accepted)  #256 (line in Coconut source)


@_coconut_tco  #261 (line in Coconut source)
def _clientM(  #261 (line in Coconut source)
    run: _coconut.typing.Callable[[ClientEnv], IO[Either[T.Any, T.Any]]]  #262 (line in Coconut source)
    ) -> ClientM[T.Any]:  #263 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: ExceptT(run(env)))  #263 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_clientM)  #261 (line in Coconut source)


@_coconut_tco  #266 (line in Coconut source)
def runRequestAcceptStatus(  #266 (line in Coconut source)
    statuses: _coconut.typing.Optional[T.Container[int]],  #267 (line in Coconut source)
    req: Request  #268 (line in Coconut source)
    ) -> ClientM[Response[bytes]]:  #269 (line in Coconut source)
    """
    runRequestAcceptStatus :: RunClient m => Maybe [Status] -> Request -> m Response
    -- throws a FailureResponse for any other status (or for None, any that
    --  isn't a 2xx), and a ConnectionError if there isn't a response
    """  #274 (line in Coconut source)
    return _coconut_tail_call_of(ReaderT)(lambda env: runReaderT(env.middleware(_coconut_partial(_send, statuses))(req), env))  #275 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runRequestAcceptStatus)  #266 (line in Coconut source)


@_coconut_tco  #278 (line in Coconut source)
def _send(statuses: T.Any, req: Request) -> ClientM[Response[bytes]]:  #278 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(lambda env: fmap(_coconut_partial(either, _coconut_base_compose(ConnectionError, (Left, 0, False)), _coconut_partial(_check_status, statuses, req)), try_(  #279 (line in Coconut source)
        fmap(_received, performRequest(_whole, env, req)), _Client.HttpException)))  #280 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_send)  #278 (line in Coconut source)


@_coconut_tco  #284 (line in Coconut source)
def _check_status(  #284 (line in Coconut source)
    statuses: T.Any,  #285 (line in Coconut source)
    req: Request,  #286 (line in Coconut source)
    res: Response[bytes]  #287 (line in Coconut source)
    ) -> Either[T.Any, Response[bytes]]:  #288 (line in Coconut source)
    if _is_accepted(statuses, res.responseStatusCode.statusCode):  #291 (line in Coconut source)
        return _coconut_tail_call_of(Right)(res)  #290 (line in Coconut source)
    return _coconut_tail_call_of(Left)(FailureResponse(req, res))  #292 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_status)  #284 (line in Coconut source)


@_coconut_tco  #296 (line in Coconut source)
def _opened(req: Request, statuses: T.Any) -> ClientM[Response[T.Any]]:  #296 (line in Coconut source)
    """A response whose body is still to be read (by way of a BodyReader, with what closes it)."""  #297 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(lambda env: fmap(_coconut_partial(either, _coconut_base_compose(ConnectionError, (Left, 0, False)), ident), try_(  #298 (line in Coconut source)
        (bind)(performRequest(_Client.responseOpenHistory, env, req), _coconut_partial(_check_opened,  #299 (line in Coconut source)
            statuses, req)),  #300 (line in Coconut source)
        _Client.HttpException)))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #296 (line in Coconut source)


@_coconut_tco  #306 (line in Coconut source)
def _check_opened(  #306 (line in Coconut source)
    statuses: T.Any,  #307 (line in Coconut source)
    req: Request,  #308 (line in Coconut source)
    res: T.Any  #309 (line in Coconut source)
    ) -> IO[Either[T.Any, T.Any]]:  #310 (line in Coconut source)
    if _is_accepted(statuses, res.responseStatus.statusCode):  #311 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)(Right(res))  #311 (line in Coconut source)
    return _coconut_tail_call_of(((finally_)(_Client.brConsume(res.responseBody), _Client.responseClose(res))  #312 (line in Coconut source)
        ).__fmap__)(lambda pieces: Left(FailureResponse(req, _received(res._replace(responseBody=b"".join(pieces))))))  #313 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_opened)  #306 (line in Coconut source)


@_coconut_tco  #316 (line in Coconut source)
def _fail(err: T.Any) -> ClientM[T.Any]:  #316 (line in Coconut source)
    return _coconut_tail_call_of(_clientM)(const(IO.__pure__(Left(err))))  #316 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_fail)  #316 (line in Coconut source)


@_coconut_tco  #319 (line in Coconut source)
def _content_type(res: Response[T.Any]) -> Maybe[MediaType]:  #319 (line in Coconut source)
    return _coconut_tail_call_of(parseAccept)(  #320 (line in Coconut source)
        MediaType,  #321 (line in Coconut source)
        fromMaybe(  #322 (line in Coconut source)
            b"application/octet-stream", lookup(hContentType, res.responseHeaders)))  #323 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content_type)  #319 (line in Coconut source)


@_coconut_tco  #328 (line in Coconut source)
def decodedAs(  #328 (line in Coconut source)
    res: Response[bytes],  #329 (line in Coconut source)
    ctype: T.Type[Accept],  #330 (line in Coconut source)
    tp: T.Any  #331 (line in Coconut source)
    ) -> Either[T.Any, T.Any]:  #332 (line in Coconut source)
    """
    decodedAs :: (MimeUnrender ct a, RunClient m) => Response -> Proxy ct -> m a
    -- what's in a response, or the ClientError if it isn't that
    """  #336 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #337 (line in Coconut source)
        Left(InvalidContentTypeHeader(res)),  #338 (line in Coconut source)
        _coconut_partial(_decoded, res, ctype, tp),  #339 (line in Coconut source)
        _content_type(res))  #340 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decodedAs)  #328 (line in Coconut source)


@_coconut_tco  #344 (line in Coconut source)
def _decoded(  #344 (line in Coconut source)
    res: Response[bytes],  #345 (line in Coconut source)
    ctype: T.Type[Accept],  #346 (line in Coconut source)
    tp: T.Any,  #347 (line in Coconut source)
    media: MediaType  #348 (line in Coconut source)
    ) -> Either[T.Any, T.Any]:  #349 (line in Coconut source)
    if any(((matches)(media, accepted) for accepted in ctype.contentTypes())):  #356 (line in Coconut source)
        return _coconut_tail_call_of(either)(  #351 (line in Coconut source)
                lambda message: Left(DecodeFailure(message, res)),  #352 (line in Coconut source)
                Right,  #353 (line in Coconut source)
                ctype.mimeUnrender(tp, res.responseBody))  #354 (line in Coconut source)
    return _coconut_tail_call_of(Left)(  #356 (line in Coconut source)
            UnsupportedContentType(media, res))  #357 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #344 (line in Coconut source)


if TYPE_CHECKING:  #362 (line in Coconut source)
    @_coconut_tco  #362 (line in Coconut source)
    def resultOf(tp: T.Any, ctypes: T.Any, res: Response[bytes]) -> Either[T.Any, T.Any]:  #362 (line in Coconut source)
        """
    What's in a response, for an API that has this type for it: headers with
    something else, nothing, or something in the first of the content types.
    """  #362 (line in Coconut source)

        _coconut_case_fields_7 = _coconut_match_fields(None, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #368 (line in Coconut source)
        if _coconut.isinstance(tp, HeadersOf):  #368 (line in Coconut source)
            headers = _coconut.data_fields_tuple(_coconut.fields_of(HeadersOf)(tp))[0]  #368 (line in Coconut source)
            _coconut_case_tp_0 = _coconut.data_fields_tuple(_coconut.fields_of(HeadersOf)(tp))[1]  #368 (line in Coconut source)
            return fmap(  #369 (line in Coconut source)
                _coconut_complex_partial(Headers, {1: buildHeadersTo(headers, res.responseHeaders)}, 2, ()),  #370 (line in Coconut source)
                resultOf(_coconut_case_tp_0, ctypes, res))  #371 (line in Coconut source)
        _coconut_case_tp_1 = tp  #373 (line in Coconut source)
        if _coconut_case_tp_1 is NoContent:  #373 (line in Coconut source)
            return Right(NoContent())  #373 (line in Coconut source)
        _coconut.must_not_be_text(_coconut.matched_text((ctypes,)))  #374 (line in Coconut source)
        if _coconut.isinstance(ctypes, _coconut.abc.Sequence) and not _coconut.isinstance(ctypes, (_coconut.str, _coconut.bytes)) and _coconut.len(ctypes) >= 1:  #374 (line in Coconut source)
            ctype = ctypes[0]  # pyright: ignore[reportGeneralTypeIssues]  #374 (line in Coconut source)
            return decodedAs(res, ctype, tp)  #374 (line in Coconut source)


        raise _coconut.NotImplementedError  #362 (line in Coconut source)
else:  #362 (line in Coconut source)
    @_coconut_tco  #362 (line in Coconut source)
    @_coconut_match_params('0 tp, ctypes, res', {"tp": 'T.Any', "ctypes": 'T.Any', "res": 'Response[bytes]', "return": 'Either[T.Any, T.Any]'})  #362 (line in Coconut source)
    def resultOf(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #362 (line in Coconut source)
        """
    What's in a response, for an API that has this type for it: headers with
    something else, nothing, or something in the first of the content types.
    """  #362 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #362 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #362 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #362 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #362 (line in Coconut source)
        if not _coconut_match_check_2:  #368 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #368 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 1) != ("ctypes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #368 (line in Coconut source)
                _coconut_match_temp_45 = _coconut_match_args[0]  #368 (line in Coconut source)
                _coconut_match_temp_46 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("ctypes")  #368 (line in Coconut source)
                _coconut_match_temp_47 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #368 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_45, HeadersOf if TYPE_CHECKING or _coconut_type(HeadersOf) is _coconut_type else _coconut_checkable(HeadersOf)):  #368 (line in Coconut source)
                    _coconut_match_temp_48 = _coconut_match_fields(_coconut_match_temp_45, HeadersOf, 'HeadersOf', 2)  # type: _coconut_matched_fields  #368 (line in Coconut source)
                    _coconut_match_set_name_ctypes = _coconut_match_temp_46  #368 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_47  #368 (line in Coconut source)
                    if _coconut_match_temp_48 is not None:  #368 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_48[0]  #368 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_48[1]  #368 (line in Coconut source)
                        if not _coconut_match_kwargs:  #368 (line in Coconut source)
                            _coconut_match_check_2 = True  #368 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_48 is None:  #368 (line in Coconut source)
                        _coconut_match_check_2 = None  #368 (line in Coconut source)
                        _coconut_match_left_out_1 = (_coconut_match_temp_45, HeadersOf, 'HeadersOf', 2, ())  #368 (line in Coconut source)
            if _coconut_match_check_2:  #368 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #368 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #368 (line in Coconut source)
                ctypes = _coconut_match_set_name_ctypes  #368 (line in Coconut source)
                res = _coconut_match_set_name_res  #368 (line in Coconut source)

                return _coconut_tail_call_of(fmap)(_coconut_complex_partial(  #369 (line in Coconut source)
                    Headers, {1: buildHeadersTo(headers, res.responseHeaders)}, 2, ()),  #370 (line in Coconut source)
                    resultOf(tp, ctypes, res))  #371 (line in Coconut source)

        if not _coconut_match_check_2:  #373 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #373 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (_coconut_match_args_len == 3) and ("tp" not in _coconut_match_kwargs):  #373 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #373 (line in Coconut source)
                if not _coconut_match_kwargs:  #373 (line in Coconut source)
                    _coconut_match_check_2 = True  #373 (line in Coconut source)
            if _coconut_match_check_2:  #373 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #373 (line in Coconut source)
                if tp is NoContent:  #373 (line in Coconut source)

                    return _coconut_tail_call_of(Right)(NoContent())  #373 (line in Coconut source)
                else:  #373 (line in Coconut source)
                    _coconut_match_check_2 = False  #373 (line in Coconut source)

        if not _coconut_match_check_2:  #374 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #374 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ("tp" not in _coconut_match_kwargs) and ((_coconut_match_args_len > 2) != ("res" in _coconut_match_kwargs)):  #374 (line in Coconut source)
                _coconut_match_set_name_tp = _coconut_match_args[0]  #374 (line in Coconut source)
                _coconut_match_temp_49 = _coconut_match_args[1]  #374 (line in Coconut source)
                _coconut_match_temp_50 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("res")  #374 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list) or _coconut.isinstance(_coconut_match_temp_49, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_49, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_49) >= 1):  #374 (line in Coconut source)
                    _coconut_match_set_name_ctype = _coconut_match_temp_49[0]  #374 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_50  #374 (line in Coconut source)
                    if not _coconut_match_kwargs:  #374 (line in Coconut source)
                        _coconut_match_check_2 = True  #374 (line in Coconut source)
            if _coconut_match_check_2:  #374 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #374 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #374 (line in Coconut source)
                res = _coconut_match_set_name_res  #374 (line in Coconut source)
                if _coconut_match_check_2 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_49, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_49, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_49, _coconut.str_like_types)):  #374 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case(tp, [ctype] + _, res)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #374 (line in Coconut source)

                return _coconut_tail_call_of(decodedAs)(res, ctype, tp)  #374 (line in Coconut source)



        if not _coconut_match_check_2:  #362 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def resultOf', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_1)  #362 (line in Coconut source)




@_coconut_tco  #377 (line in Coconut source)
def _asking(end: T.Any, req: Request) -> Request:  #377 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(  #378 (line in Coconut source)
        requestMethod=renderStdMethod(end.method),  #379 (line in Coconut source)
        requestAccept=(contentType(end.contentTypes[0]),))  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_asking)  #377 (line in Coconut source)


@_coconut_tco  #384 (line in Coconut source)
def _then(m: ClientM[T.Any], use: _coconut.typing.Callable[[T.Any], Either[T.Any, T.Any]]) -> ClientM[T.Any]:  #384 (line in Coconut source)
    return _coconut_tail_call_of((bind))(m, (lambda res: _clientM(const(IO.__pure__(use(res))))))  #385 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_then)  #384 (line in Coconut source)


if TYPE_CHECKING:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    def runEndpoint(end: T.Any, req: Request) -> T.Any:  #388 (line in Coconut source)
        """
    What a client does at the end of a route, with the request that has been put
    together along it. For one of your own, define a __runEndpoint__(req) method.
    """  #388 (line in Coconut source)

        _coconut_case_fields_8 = _coconut_match_fields(None, _A.NoContentVerb, '_A.NoContentVerb', 1)  # type: _coconut_matched_fields  #404 (line in Coconut source)
        _coconut_case_fields_9 = _coconut_match_fields(None, _A.StreamOf, '_A.StreamOf', 5)  # type: _coconut_matched_fields  #418 (line in Coconut source)
        _coconut_case_fields_10 = _coconut_match_fields(None, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #431 (line in Coconut source)
        _coconut_case_fields_11 = _coconut_match_fields(None, _A.EmptyAPI, '_A.EmptyAPI', 0)  # type: _coconut_matched_fields  #434 (line in Coconut source)
        _coconut_case_end_0 = end  #394 (line in Coconut source)
        if (defines)(_coconut_case_end_0, "__runEndpoint__"):  #397 (line in Coconut source)
            return method(_coconut_case_end_0, "__runEndpoint__")(req)  #398 (line in Coconut source)
        _coconut_case_instance_5 = _coconut.instance_of(_A.Verb, _coconut.typing.cast(_A.Verb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #399 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_5):  #399 (line in Coconut source)
            _coconut_case_end_1 = _coconut_sentinel  #399 (line in Coconut source)
            return _then(  #400 (line in Coconut source)
                runRequestAcceptStatus([_coconut_case_end_1.status,], _asking(_coconut_case_end_1, req)),  #401 (line in Coconut source)
                _coconut_partial(resultOf, _coconut_case_end_1.result, _coconut_case_end_1.contentTypes))  #402 (line in Coconut source)
        if _coconut.isinstance(end, _A.NoContentVerb):  #404 (line in Coconut source)
            _coconut_case_verb_0 = _coconut_sentinel  #404 (line in Coconut source)
            return _then(  #405 (line in Coconut source)
                runRequestAcceptStatus(  #406 (line in Coconut source)
                    [204,], req._replace(requestMethod=renderStdMethod(_coconut_case_verb_0))),  #407 (line in Coconut source)
                const(Right(NoContent())))  #409 (line in Coconut source)
        _coconut_case_instance_6 = _coconut.instance_of(_A.UVerb, _coconut.typing.cast(_A.UVerb, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #411 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_6):  #411 (line in Coconut source)
            _coconut_case_end_2 = _coconut_sentinel  #411 (line in Coconut source)
            return _then(runRequestAcceptStatus(_coconut_case_end_2.results.keys(), _asking(_coconut_case_end_2, req)), lambda res: fmap(  #412 (line in Coconut source)
                _coconut_partial(_A.WithStatus, res.responseStatusCode.statusCode),  #413 (line in Coconut source)
                resultOf(  #414 (line in Coconut source)
                    _coconut_case_end_2.results[res.responseStatusCode.statusCode], _coconut_case_end_2.contentTypes, res)))  #415 (line in Coconut source)
        if _coconut.isinstance(end, _A.StreamOf):  #418 (line in Coconut source)
            _coconut_case_verb_1 = status = framing = ctype = tp = _coconut_sentinel  #418 (line in Coconut source)
            asking = req._replace(  #419 (line in Coconut source)
                requestMethod=renderStdMethod(_coconut_case_verb_1), requestAccept=(contentType(ctype),))  #420 (line in Coconut source)
            read = lambda res: fuse(  #422 (line in Coconut source)
                bracketP(  #423 (line in Coconut source)
                    IO.__pure__(res),  #424 (line in Coconut source)
                    _Client.responseClose,  #425 (line in Coconut source)
                    _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.responseBody) if TYPE_CHECKING else _coconut.operator.attrgetter("responseBody")), (bodyReaderSource, 0, False))),  #426 (line in Coconut source)
                framing.framingUnrender(_coconut_partial(ctype.mimeUnrender, tp)))  #428 (line in Coconut source)
            return fmap(read, _opened(asking, [status,]))  #430 (line in Coconut source)
        _coconut_case_instance_7 = _coconut.instance_of(_A.Raw, _coconut.typing.cast(_A.Raw, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #431 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_7):  #431 (line in Coconut source)
            return lambda verb: runRequestAcceptStatus(  #431 (line in Coconut source)
                None, req._replace(requestMethod=verb))  #432 (line in Coconut source)
        _coconut_case_instance_8 = _coconut.instance_of(_A.EmptyAPI, _coconut.typing.cast(_A.EmptyAPI, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #434 (line in Coconut source)
        if _coconut.is_instance(end, _coconut_case_instance_8):  #434 (line in Coconut source)
            return EmptyClient()  #434 (line in Coconut source)
        _coconut_case_end_3 = _coconut_sentinel  #435 (line in Coconut source)
        return noInstance("HasClient", _coconut_case_end_3)  #435 (line in Coconut source)


else:  #388 (line in Coconut source)
    @_coconut_tco  #388 (line in Coconut source)
    @_coconut_match_params('0 end, req', {"end": 'T.Any', "req": 'Request', "return": 'T.Any'})  #388 (line in Coconut source)
    def runEndpoint(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #388 (line in Coconut source)
        """
    What a client does at the end of a route, with the request that has been put
    together along it. For one of your own, define a __runEndpoint__(req) method.
    """  #388 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #388 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #388 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #388 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #388 (line in Coconut source)
        if not _coconut_match_check_3:  #394 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #394 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #394 (line in Coconut source)
                _coconut_match_temp_51 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #394 (line in Coconut source)
                _coconut_match_temp_52 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #394 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_temp_51  #394 (line in Coconut source)
                _coconut_match_set_name_req = _coconut_match_temp_52  #394 (line in Coconut source)
                if not _coconut_match_kwargs:  #394 (line in Coconut source)
                    _coconut_match_check_3 = True  #394 (line in Coconut source)
            if _coconut_match_check_3:  #394 (line in Coconut source)
                end = _coconut_match_set_name_end  #394 (line in Coconut source)
                req = _coconut_match_set_name_req  #394 (line in Coconut source)
                if (defines)(end, "__runEndpoint__"):  #397 (line in Coconut source)

                    return _coconut_tail_call_of(method(end, "__runEndpoint__"))(req)  #398 (line in Coconut source)
                else:  #397 (line in Coconut source)
                    _coconut_match_check_3 = False  #394 (line in Coconut source)

        if not _coconut_match_check_3:  #399 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #399 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #399 (line in Coconut source)
                _coconut_match_temp_53 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #399 (line in Coconut source)
                _coconut_match_temp_54 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #399 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_53, _A.Verb):  #399 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_53  #399 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_54  #399 (line in Coconut source)
                    if not _coconut_match_kwargs:  #399 (line in Coconut source)
                        _coconut_match_check_3 = True  #399 (line in Coconut source)
            if _coconut_match_check_3:  #399 (line in Coconut source)
                end = _coconut_match_set_name_end  #399 (line in Coconut source)
                req = _coconut_match_set_name_req  #399 (line in Coconut source)

                return _coconut_tail_call_of(_then)(  #400 (line in Coconut source)
                    runRequestAcceptStatus([end.status,], _asking(end, req)),  #401 (line in Coconut source)
                    _coconut_partial(resultOf, end.result, end.contentTypes))  #402 (line in Coconut source)

        if not _coconut_match_check_3:  #404 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #404 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #404 (line in Coconut source)
                _coconut_match_temp_55 = _coconut_match_args[0]  #404 (line in Coconut source)
                _coconut_match_temp_56 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #404 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_55, _A.NoContentVerb):  #404 (line in Coconut source)
                    _coconut_match_temp_57 = _coconut_match_fields(_coconut_match_temp_55, _A.NoContentVerb, '_A.NoContentVerb', 1)  # type: _coconut_matched_fields  #404 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_56  #404 (line in Coconut source)
                    if _coconut_match_temp_57 is not None:  #404 (line in Coconut source)
                        _coconut_match_set_name_verb = _coconut_match_temp_57[0]  #404 (line in Coconut source)
                        if not _coconut_match_kwargs:  #404 (line in Coconut source)
                            _coconut_match_check_3 = True  #404 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_57 is None:  #404 (line in Coconut source)
                        _coconut_match_check_3 = None  #404 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_55, _A.NoContentVerb, '_A.NoContentVerb', 1, ())  #404 (line in Coconut source)
            if _coconut_match_check_3:  #404 (line in Coconut source)
                verb = _coconut_match_set_name_verb  #404 (line in Coconut source)
                req = _coconut_match_set_name_req  #404 (line in Coconut source)

                return _coconut_tail_call_of(_then)(  #405 (line in Coconut source)
                    runRequestAcceptStatus(  #406 (line in Coconut source)
                        [204,], req._replace(requestMethod=renderStdMethod(verb))),  #407 (line in Coconut source)
                    const(Right(NoContent())))  #409 (line in Coconut source)

        if not _coconut_match_check_3:  #411 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #411 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("end" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #411 (line in Coconut source)
                _coconut_match_temp_58 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("end")  #411 (line in Coconut source)
                _coconut_match_temp_59 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #411 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_58, _A.UVerb):  #411 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_58  #411 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_59  #411 (line in Coconut source)
                    if not _coconut_match_kwargs:  #411 (line in Coconut source)
                        _coconut_match_check_3 = True  #411 (line in Coconut source)
            if _coconut_match_check_3:  #411 (line in Coconut source)
                end = _coconut_match_set_name_end  #411 (line in Coconut source)
                req = _coconut_match_set_name_req  #411 (line in Coconut source)

                return _coconut_tail_call_of(_then)(runRequestAcceptStatus(end.results.keys(), _asking(end, req)), lambda res: fmap(  #412 (line in Coconut source)
                    _coconut_partial(_A.WithStatus, res.responseStatusCode.statusCode),  #413 (line in Coconut source)
                    resultOf(  #414 (line in Coconut source)
                        end.results[res.responseStatusCode.statusCode], end.contentTypes, res)))  #415 (line in Coconut source)

        if not _coconut_match_check_3:  #418 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #418 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #418 (line in Coconut source)
                _coconut_match_temp_60 = _coconut_match_args[0]  #418 (line in Coconut source)
                _coconut_match_temp_61 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #418 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_60, _A.StreamOf):  #418 (line in Coconut source)
                    _coconut_match_temp_62 = _coconut_match_fields(_coconut_match_temp_60, _A.StreamOf, '_A.StreamOf', 5)  # type: _coconut_matched_fields  #418 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_61  #418 (line in Coconut source)
                    if _coconut_match_temp_62 is not None:  #418 (line in Coconut source)
                        _coconut_match_set_name_verb = _coconut_match_temp_62[0]  #418 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_62[1]  #418 (line in Coconut source)
                        _coconut_match_set_name_framing = _coconut_match_temp_62[2]  #418 (line in Coconut source)
                        _coconut_match_set_name_ctype = _coconut_match_temp_62[3]  #418 (line in Coconut source)
                        _coconut_match_set_name_tp = _coconut_match_temp_62[4]  #418 (line in Coconut source)
                        if not _coconut_match_kwargs:  #418 (line in Coconut source)
                            _coconut_match_check_3 = True  #418 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_62 is None:  #418 (line in Coconut source)
                        _coconut_match_check_3 = None  #418 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_60, _A.StreamOf, '_A.StreamOf', 5, ())  #418 (line in Coconut source)
            if _coconut_match_check_3:  #418 (line in Coconut source)
                verb = _coconut_match_set_name_verb  #418 (line in Coconut source)
                status = _coconut_match_set_name_status  #418 (line in Coconut source)
                framing = _coconut_match_set_name_framing  #418 (line in Coconut source)
                ctype = _coconut_match_set_name_ctype  #418 (line in Coconut source)
                tp = _coconut_match_set_name_tp  #418 (line in Coconut source)
                req = _coconut_match_set_name_req  #418 (line in Coconut source)

                asking = req._replace(  #419 (line in Coconut source)
                    requestMethod=renderStdMethod(verb), requestAccept=(contentType(ctype),))  #420 (line in Coconut source)
                read = lambda res: fuse(  #422 (line in Coconut source)
                    bracketP(  #423 (line in Coconut source)
                        IO.__pure__(res),  #424 (line in Coconut source)
                        _Client.responseClose,  #425 (line in Coconut source)
                        _coconut_base_compose(((lambda _coconut_obj: _coconut_obj.responseBody) if TYPE_CHECKING else _coconut.operator.attrgetter("responseBody")), (bodyReaderSource, 0, False))),  #426 (line in Coconut source)
                    framing.framingUnrender(_coconut_partial(ctype.mimeUnrender, tp)))  #428 (line in Coconut source)
                return _coconut_tail_call_of(fmap)(read, _opened(asking, [status,]))  #430 (line in Coconut source)

        if not _coconut_match_check_3:  #431 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #431 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("req" in _coconut_match_kwargs)):  #431 (line in Coconut source)
                _coconut_match_temp_63 = _coconut_match_args[0]  #431 (line in Coconut source)
                _coconut_match_temp_64 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("req")  #431 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_63, _A.Raw):  #431 (line in Coconut source)
                    _coconut_match_temp_65 = _coconut_match_fields(_coconut_match_temp_63, _A.Raw, '_A.Raw', 0)  # type: _coconut_matched_fields  #431 (line in Coconut source)
                    _coconut_match_set_name_req = _coconut_match_temp_64  #431 (line in Coconut source)
                    if _coconut_match_temp_65 is not None:  #431 (line in Coconut source)
                        if not _coconut_match_kwargs:  #431 (line in Coconut source)
                            _coconut_match_check_3 = True  #431 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_65 is None:  #431 (line in Coconut source)
                        _coconut_match_check_3 = None  #431 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_63, _A.Raw, '_A.Raw', 0, ())  #431 (line in Coconut source)
            if _coconut_match_check_3:  #431 (line in Coconut source)
                req = _coconut_match_set_name_req  #431 (line in Coconut source)

                return lambda verb: runRequestAcceptStatus(  #431 (line in Coconut source)
                    None, req._replace(requestMethod=verb))  #432 (line in Coconut source)

        if not _coconut_match_check_3:  #434 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #434 (line in Coconut source)
            if _coconut_match_args_len == 2:  #434 (line in Coconut source)
                _coconut_match_temp_66 = _coconut_match_args[0]  #434 (line in Coconut source)
                if _coconut_isinstance(_coconut_match_temp_66, _A.EmptyAPI):  #434 (line in Coconut source)
                    _coconut_match_temp_67 = _coconut_match_fields(_coconut_match_temp_66, _A.EmptyAPI, '_A.EmptyAPI', 0)  # type: _coconut_matched_fields  #434 (line in Coconut source)
                    if _coconut_match_temp_67 is not None:  #434 (line in Coconut source)
                        if not _coconut_match_kwargs:  #434 (line in Coconut source)
                            _coconut_match_check_3 = True  #434 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_67 is None:  #434 (line in Coconut source)
                        _coconut_match_check_3 = None  #434 (line in Coconut source)
                        _coconut_match_left_out_2 = (_coconut_match_temp_66, _A.EmptyAPI, '_A.EmptyAPI', 0, ())  #434 (line in Coconut source)
            if _coconut_match_check_3:  #434 (line in Coconut source)

                return EmptyClient()  #434 (line in Coconut source)

        if not _coconut_match_check_3:  #435 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #435 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("end" not in _coconut_match_kwargs):  #435 (line in Coconut source)
                _coconut_match_set_name_end = _coconut_match_args[0]  #435 (line in Coconut source)
                if not _coconut_match_kwargs:  #435 (line in Coconut source)
                    _coconut_match_check_3 = True  #435 (line in Coconut source)
            if _coconut_match_check_3:  #435 (line in Coconut source)
                end = _coconut_match_set_name_end  #435 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("HasClient", end)  #435 (line in Coconut source)



        if not _coconut_match_check_3:  #388 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def runEndpoint', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_3 is None and _coconut_match_left_out_2)  #388 (line in Coconut source)




class EmptyClient(_coconut.collections.namedtuple("EmptyClient", ())):  #438 (line in Coconut source)
    """
    data EmptyClient = EmptyClient
    """  #441 (line in Coconut source)


    __slots__ = ()  #438 (line in Coconut source)
    _coconut_is_data = True  #438 (line in Coconut source)
    __match_args__ = ()  #438 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #438 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #438 (line in Coconut source)
    def __eq__(self, other):  #438 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #438 (line in Coconut source)
    def __hash__(self):  #438 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #438 (line in Coconut source)
    if not TYPE_CHECKING:  #438 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #438 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #438 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #438 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #438 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #438 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #438 (line in Coconut source)

__all__ = [  #444 (line in Coconut source)
    "appendToPath",  #445 (line in Coconut source)
    "appendToQueryString",  #446 (line in Coconut source)
    "addHeader",  #447 (line in Coconut source)
    "setRequestBody",  #448 (line in Coconut source)
    "basicAuthReq",  #449 (line in Coconut source)
    "addToRequest",  #450 (line in Coconut source)
    "defaultMakeClientRequest",  #451 (line in Coconut source)
    "performRequest",  #452 (line in Coconut source)
    "runRequestAcceptStatus",  #453 (line in Coconut source)
    "decodedAs",  #454 (line in Coconut source)
    "resultOf",  #455 (line in Coconut source)
    "runEndpoint",  #456 (line in Coconut source)
    "EmptyClient"]  #457 (line in Coconut source)
