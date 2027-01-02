#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x24b40c3c

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Servant/API/__init__.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.API (the servant package): an API, as a value that has everything
there is to know about it in its type.

    type Users = User[]

    api = (
        "users" / QueryParam("sortby", SortBy) / Get([JSON], Users)
        | "users" / Capture("id", int) / Get([JSON], User)
        | "users" / ReqBody([JSON], User) / PostCreated([JSON], User)
        | "users" / Capture("id", int) / BasicAuth("admin", Admin) / DeleteNoContent
    )

Haskell's :> is / here, and its :<|> is |, neither of which needs parentheses
with the other. A str is part of the path, and one with a slash is several (since
Python can't divide a str by another: "api/v1" / Get(...)), and the rest are the
combinators below. Haskell's variants of them with an apostrophe have an
underscore, and lists of types for the modifiers.

From one of these come a server that has to have the right handlers
(Servant.Server), functions that ask it for things (Servant.Client), and links to
its routes (Servant.Links). For an API that's too big for a tuple, there's
NamedRoutes.

There are two things for writing combinators of your own: a class with
Combinator[S, C] as its base, for the types of a server's and a client's
arguments, is a part of a route, and one with Endpoint[A] is the end of one.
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



from prelude.Servant.API.Internal import Api  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Endpoint  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Several  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Under  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Combinator  #30 (line in Coconut source)
from prelude.Servant.API.Internal import CaptureOf  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Capture  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Capture_  #30 (line in Coconut source)
from prelude.Servant.API.Internal import CaptureAll  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryParamOf  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryParam  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryParam_  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryParams  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryFlag  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryString  #30 (line in Coconut source)
from prelude.Servant.API.Internal import HeaderOf  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Header  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Header_  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Host  #30 (line in Coconut source)
from prelude.Servant.API.Internal import ReqBodyOf  #30 (line in Coconut source)
from prelude.Servant.API.Internal import ReqBody  #30 (line in Coconut source)
from prelude.Servant.API.Internal import ReqBody_  #30 (line in Coconut source)
from prelude.Servant.API.Internal import RemoteHost  #30 (line in Coconut source)
from prelude.Servant.API.Internal import IsSecure  #30 (line in Coconut source)
from prelude.Servant.API.Internal import HttpVersion  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Vault  #30 (line in Coconut source)
from prelude.Servant.API.Internal import WithResource  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Summary  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Description  #30 (line in Coconut source)
from prelude.Servant.API.Internal import OperationId  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Fragment  #30 (line in Coconut source)
from prelude.Servant.API.Internal import WithNamedContext  #30 (line in Coconut source)
from prelude.Servant.API.Internal import BasicAuthData  #30 (line in Coconut source)
from prelude.Servant.API.Internal import BasicAuth  #30 (line in Coconut source)
from prelude.Servant.API.Internal import AuthProtect  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Verb  #30 (line in Coconut source)
from prelude.Servant.API.Internal import VerbOf  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Get  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Post  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Put  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Delete  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Patch  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostCreated  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PutCreated  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetAccepted  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostAccepted  #30 (line in Coconut source)
from prelude.Servant.API.Internal import DeleteAccepted  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PatchAccepted  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PutAccepted  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetNonAuthoritative  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostNonAuthoritative  #30 (line in Coconut source)
from prelude.Servant.API.Internal import DeleteNonAuthoritative  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PatchNonAuthoritative  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PutNonAuthoritative  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetResetContent  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostResetContent  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetPartialContent  #30 (line in Coconut source)
from prelude.Servant.API.Internal import NoContentVerb  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetNoContent  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostNoContent  #30 (line in Coconut source)
from prelude.Servant.API.Internal import DeleteNoContent  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PatchNoContent  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PutNoContent  #30 (line in Coconut source)
from prelude.Servant.API.Internal import WithStatus  #30 (line in Coconut source)
from prelude.Servant.API.Internal import UVerb  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Raw  #30 (line in Coconut source)
from prelude.Servant.API.Internal import EmptyAPI  #30 (line in Coconut source)
from prelude.Servant.API.Internal import NamedRoutes  #30 (line in Coconut source)
from prelude.Servant.API.Internal import StreamOf  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Route  #30 (line in Coconut source)
from prelude.Servant.API.Internal import routesOf  #30 (line in Coconut source)
from prelude.Servant.API.ContentTypes import Accept  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import JSON  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import PlainText  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import FormUrlEncoded  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import OctetStream  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import contentType  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import allMime  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import canHandleAcceptH  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import handleAcceptH  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import canHandleCTypeH  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import handleCTypeH  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import ContentTypes  #103 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifier  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Required  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Optional  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Lenient  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Strict  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import isRequired  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import isLenient  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import unfoldRequestArgument  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifiers  #118 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import ResponseHeader  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import Headers  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeadersOf  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import WithHeaders  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import addHeader  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import noHeader  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import buildHeadersTo  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import lookupResponseHeader  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeaderValue  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import MissingHeader  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import UndecodableHeader  #129 (line in Coconut source)
from prelude.Servant.API.Stream import Stream  #142 (line in Coconut source)
from prelude.Servant.API.Stream import StreamBody  #142 (line in Coconut source)
from prelude.Servant.API.Stream import StreamGet  #142 (line in Coconut source)
from prelude.Servant.API.Stream import StreamPost  #142 (line in Coconut source)
from prelude.Servant.API.Stream import Framing  #142 (line in Coconut source)
from prelude.Servant.API.Stream import NoFraming  #142 (line in Coconut source)
from prelude.Servant.API.Stream import NewlineFraming  #142 (line in Coconut source)
from prelude.Servant.API.Stream import NetstringFraming  #142 (line in Coconut source)
from prelude.Servant.API.Stream import toSourceIO  #142 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import StdMethod  #153 (line in Coconut source)
from prelude.Servant.Links import Link  #154 (line in Coconut source)
from prelude.Servant.Links import allLinks  #154 (line in Coconut source)
from prelude.Servant.Links import linkURI  #154 (line in Coconut source)
from prelude.Servant.Links import safeLink  #154 (line in Coconut source)

__all__ = [  #156 (line in Coconut source)
    "Api",  #157 (line in Coconut source)
    "Endpoint",  #158 (line in Coconut source)
    "Several",  #159 (line in Coconut source)
    "Under",  #160 (line in Coconut source)
    "Combinator",  #161 (line in Coconut source)
    "CaptureOf",  #162 (line in Coconut source)
    "Capture",  #163 (line in Coconut source)
    "Capture_",  #164 (line in Coconut source)
    "CaptureAll",  #165 (line in Coconut source)
    "QueryParamOf",  #166 (line in Coconut source)
    "QueryParam",  #167 (line in Coconut source)
    "QueryParam_",  #168 (line in Coconut source)
    "QueryParams",  #169 (line in Coconut source)
    "QueryFlag",  #170 (line in Coconut source)
    "QueryString",  #171 (line in Coconut source)
    "HeaderOf",  #172 (line in Coconut source)
    "Header",  #173 (line in Coconut source)
    "Header_",  #174 (line in Coconut source)
    "Host",  #175 (line in Coconut source)
    "ReqBodyOf",  #176 (line in Coconut source)
    "ReqBody",  #177 (line in Coconut source)
    "ReqBody_",  #178 (line in Coconut source)
    "RemoteHost",  #179 (line in Coconut source)
    "IsSecure",  #180 (line in Coconut source)
    "HttpVersion",  #181 (line in Coconut source)
    "Vault",  #182 (line in Coconut source)
    "WithResource",  #183 (line in Coconut source)
    "Summary",  #184 (line in Coconut source)
    "Description",  #185 (line in Coconut source)
    "OperationId",  #186 (line in Coconut source)
    "Fragment",  #187 (line in Coconut source)
    "WithNamedContext",  #188 (line in Coconut source)
    "BasicAuthData",  #189 (line in Coconut source)
    "BasicAuth",  #190 (line in Coconut source)
    "AuthProtect",  #191 (line in Coconut source)
    "Verb",  #192 (line in Coconut source)
    "VerbOf",  #193 (line in Coconut source)
    "Get",  #194 (line in Coconut source)
    "Post",  #195 (line in Coconut source)
    "Put",  #196 (line in Coconut source)
    "Delete",  #197 (line in Coconut source)
    "Patch",  #198 (line in Coconut source)
    "PostCreated",  #199 (line in Coconut source)
    "PutCreated",  #200 (line in Coconut source)
    "GetAccepted",  #201 (line in Coconut source)
    "PostAccepted",  #202 (line in Coconut source)
    "DeleteAccepted",  #203 (line in Coconut source)
    "PatchAccepted",  #204 (line in Coconut source)
    "PutAccepted",  #205 (line in Coconut source)
    "GetNonAuthoritative",  #206 (line in Coconut source)
    "PostNonAuthoritative",  #207 (line in Coconut source)
    "DeleteNonAuthoritative",  #208 (line in Coconut source)
    "PatchNonAuthoritative",  #209 (line in Coconut source)
    "PutNonAuthoritative",  #210 (line in Coconut source)
    "GetResetContent",  #211 (line in Coconut source)
    "PostResetContent",  #212 (line in Coconut source)
    "GetPartialContent",  #213 (line in Coconut source)
    "NoContentVerb",  #214 (line in Coconut source)
    "GetNoContent",  #215 (line in Coconut source)
    "PostNoContent",  #216 (line in Coconut source)
    "DeleteNoContent",  #217 (line in Coconut source)
    "PatchNoContent",  #218 (line in Coconut source)
    "PutNoContent",  #219 (line in Coconut source)
    "WithStatus",  #220 (line in Coconut source)
    "UVerb",  #221 (line in Coconut source)
    "Raw",  #222 (line in Coconut source)
    "EmptyAPI",  #223 (line in Coconut source)
    "NamedRoutes",  #224 (line in Coconut source)
    "StreamOf",  #225 (line in Coconut source)
    "Stream",  #226 (line in Coconut source)
    "StreamGet",  #227 (line in Coconut source)
    "StreamPost",  #228 (line in Coconut source)
    "StreamBody",  #229 (line in Coconut source)
    "Route",  #230 (line in Coconut source)
    "routesOf",  #231 (line in Coconut source)
    "Accept",  #232 (line in Coconut source)
    "JSON",  #233 (line in Coconut source)
    "PlainText",  #234 (line in Coconut source)
    "FormUrlEncoded",  #235 (line in Coconut source)
    "OctetStream",  #236 (line in Coconut source)
    "NoContent",  #237 (line in Coconut source)
    "contentType",  #238 (line in Coconut source)
    "allMime",  #239 (line in Coconut source)
    "canHandleAcceptH",  #240 (line in Coconut source)
    "handleAcceptH",  #241 (line in Coconut source)
    "canHandleCTypeH",  #242 (line in Coconut source)
    "handleCTypeH",  #243 (line in Coconut source)
    "ContentTypes",  #244 (line in Coconut source)
    "Modifier",  #245 (line in Coconut source)
    "Required",  #246 (line in Coconut source)
    "Optional",  #247 (line in Coconut source)
    "Lenient",  #248 (line in Coconut source)
    "Strict",  #249 (line in Coconut source)
    "isRequired",  #250 (line in Coconut source)
    "isLenient",  #251 (line in Coconut source)
    "unfoldRequestArgument",  #252 (line in Coconut source)
    "Modifiers",  #253 (line in Coconut source)
    "ResponseHeader",  #254 (line in Coconut source)
    "Headers",  #255 (line in Coconut source)
    "HeadersOf",  #256 (line in Coconut source)
    "WithHeaders",  #257 (line in Coconut source)
    "addHeader",  #258 (line in Coconut source)
    "noHeader",  #259 (line in Coconut source)
    "buildHeadersTo",  #260 (line in Coconut source)
    "lookupResponseHeader",  #261 (line in Coconut source)
    "HeaderValue",  #262 (line in Coconut source)
    "MissingHeader",  #263 (line in Coconut source)
    "UndecodableHeader",  #264 (line in Coconut source)
    "Framing",  #265 (line in Coconut source)
    "NoFraming",  #266 (line in Coconut source)
    "NewlineFraming",  #267 (line in Coconut source)
    "NetstringFraming",  #268 (line in Coconut source)
    "toSourceIO",  #269 (line in Coconut source)
    "StdMethod",  #270 (line in Coconut source)
    "Link",  #271 (line in Coconut source)
    "allLinks",  #272 (line in Coconut source)
    "linkURI",  #273 (line in Coconut source)
    "safeLink"]  #274 (line in Coconut source)
