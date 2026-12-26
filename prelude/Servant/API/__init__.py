#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xb3487980

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
from __coconut__ import *  # pyright: ignore[reportAssignmentType]
from __coconut__ import _coconut_tail_call_of, _coconut_tco, _coconut_async_yield_from, _coconut_async_gen_return, _coconut_returning_async_gen, _coconut_except_star, _namedtuple_of, _coconut, _coconut_Expected, _coconut_MatchError, _coconut_SupportsAdd, _coconut_SupportsMinus, _coconut_SupportsMul, _coconut_SupportsPow, _coconut_SupportsTruediv, _coconut_SupportsFloordiv, _coconut_SupportsMod, _coconut_SupportsAnd, _coconut_SupportsXor, _coconut_SupportsOr, _coconut_SupportsLshift, _coconut_SupportsRshift, _coconut_SupportsMatmul, _coconut_SupportsInv, _coconut_SupportsLt, _coconut_SupportsLe, _coconut_SupportsGt, _coconut_SupportsGe, _coconut_StdlibProtocol, _coconut_iter_getitem, _coconut_base_compose, _coconut_forward_compose, _coconut_back_compose, _coconut_forward_star_compose, _coconut_back_star_compose, _coconut_forward_dubstar_compose, _coconut_back_dubstar_compose, _coconut_pipe, _coconut_star_pipe, _coconut_dubstar_pipe, _coconut_back_pipe, _coconut_back_star_pipe, _coconut_back_dubstar_pipe, _coconut_none_pipe, _coconut_none_star_pipe, _coconut_none_dubstar_pipe, _coconut_bool_and, _coconut_bool_or, _coconut_none_coalesce, _coconut_minus, _coconut_map, _coconut_partial, _coconut_lambda_partial, _coconut_builtin_partial, _coconut_left_section, _coconut_complex_partial, _coconut_get_function_match_error, _coconut_pattern_calls, _coconut_base_pattern_func, _coconut_addpattern, _coconut_sentinel, _coconut_assert, _coconut_raise, _coconut_mark_as_match, _coconut_mark_new_as_match, _coconut_match_params, _coconut_new_match_params, _coconut_gen_return, _coconut_returning_gen, _coconut_reiterable, _coconut_self_match_types, _coconut_self_match, _coconut_iterable_types, _coconut_match_take, _coconut_match_rest, _coconut_match_iterators, _coconut_pattern_iterators, _coconut_caught, _coconut_except_if, _coconut_is_data_type, _coconut_match_fields, _coconut_match_data_fields, _coconut_matched_fields, _coconut_tuple_getitem, _coconut_tuple_len, _coconut_fields_eq, _coconut_fields_hash, _coconut_all_fields, _coconut_dict_merge, _coconut_exec, _coconut_comma_op, _coconut_chain_op, _coconut_data_reduce, _coconut_arr_concat_op, _coconut_mk_anon_namedtuple, _coconut_mk_dict, _coconut_matmul, _coconut_py_str, _coconut_flatten, _coconut_multiset, _coconut_frozendict, _coconut_back_none_pipe, _coconut_back_none_star_pipe, _coconut_back_none_dubstar_pipe, _coconut_forward_none_compose, _coconut_back_none_compose, _coconut_forward_none_star_compose, _coconut_back_none_star_compose, _coconut_forward_none_dubstar_compose, _coconut_back_none_dubstar_compose, _coconut_call_or_coefficient, _coconut_in, _coconut_not_in, _coconut_attritemgetter, _coconut_if_op, _coconut_CoconutWarning, _coconut_lazy_module, _coconut_lazy_get, _coconut_type, _coconut_assert_msg, _coconut_eager_thunk, _coconut_update, _coconut_updater, _coconut_update_target, _coconut_match_signature, _coconut_implicit_lambda, _coconut_lazy_annotate_def, _coconut_lazy_annotate_namespace, _coconut_type_alias, _coconut_star_import, _coconut_header_vars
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



from prelude.Servant.API.Internal import Api  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Endpoint  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Several  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Under  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Combinator  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import CaptureOf  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Capture  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Capture_  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import CaptureAll  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryParamOf  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryParam  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryParam_  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryParams  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryFlag  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import QueryString  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import HeaderOf  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Header  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Header_  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Host  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import ReqBodyOf  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import ReqBody  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import ReqBody_  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import RemoteHost  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import IsSecure  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import HttpVersion  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Vault  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import WithResource  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Summary  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Description  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import OperationId  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Fragment  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import WithNamedContext  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import BasicAuthData  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import BasicAuth  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import AuthProtect  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Verb  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import VerbOf  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Get  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Post  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Put  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Delete  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Patch  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostCreated  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PutCreated  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetAccepted  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostAccepted  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import DeleteAccepted  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PatchAccepted  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PutAccepted  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetNonAuthoritative  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostNonAuthoritative  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import DeleteNonAuthoritative  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PatchNonAuthoritative  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PutNonAuthoritative  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetResetContent  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostResetContent  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetPartialContent  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import NoContentVerb  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import GetNoContent  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PostNoContent  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import DeleteNoContent  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PatchNoContent  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import PutNoContent  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import WithStatus  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import UVerb  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Raw  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import EmptyAPI  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import NamedRoutes  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import StreamOf  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import Route  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.Internal import routesOf  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Servant.API.ContentTypes import Accept  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import JSON  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import PlainText  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import FormUrlEncoded  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import OctetStream  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import NoContent  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import contentType  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import allMime  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import canHandleAcceptH  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import handleAcceptH  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import canHandleCTypeH  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import handleCTypeH  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.ContentTypes import ContentTypes  # NOQA (re-exported)  #103 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifier  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Required  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Optional  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Lenient  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Strict  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import isRequired  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import isLenient  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import unfoldRequestArgument  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.Modifiers import Modifiers  # NOQA (re-exported)  #118 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import ResponseHeader  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import Headers  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeadersOf  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import WithHeaders  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import addHeader  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import noHeader  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import buildHeadersTo  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import lookupResponseHeader  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import HeaderValue  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import MissingHeader  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.ResponseHeaders import UndecodableHeader  # NOQA (re-exported)  #129 (line in Coconut source)
from prelude.Servant.API.Stream import Stream  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Servant.API.Stream import StreamBody  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Servant.API.Stream import StreamGet  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Servant.API.Stream import StreamPost  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Servant.API.Stream import Framing  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Servant.API.Stream import NoFraming  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Servant.API.Stream import NewlineFraming  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Servant.API.Stream import NetstringFraming  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Servant.API.Stream import toSourceIO  # NOQA (re-exported)  #142 (line in Coconut source)
from prelude.Network.HTTP.Types.Method import StdMethod  # NOQA (re-exported)  #153 (line in Coconut source)
from prelude.Servant.Links import Link  # NOQA (re-exported)  #154 (line in Coconut source)
from prelude.Servant.Links import allLinks  # NOQA (re-exported)  #154 (line in Coconut source)
from prelude.Servant.Links import linkURI  # NOQA (re-exported)  #154 (line in Coconut source)
from prelude.Servant.Links import safeLink  # NOQA (re-exported)  #154 (line in Coconut source)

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
