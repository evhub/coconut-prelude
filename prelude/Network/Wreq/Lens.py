#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xc0daacc3

# Compiled with Coconut version 3.4.0-post_dev75
# This file was compiled from ../../../prelude-source/Network/Wreq/Lens.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wreq.Lens: lenses for Network.Wreq's options, and for what's in its
responses.

    opts = defaults |> header("Accept") .~ ["application/json"] |> param("q") .~ ["haskell"]

    r ^. responseStatus .. statusCode               # 200
    r ^? responseHeader("Content-Type")             # Just(b"text/html")
    r ^? responseLink(b"rel", b"next") .. linkURL   # the next page
    r ^? responseBody .. key("name") .. _String     # with Data.Aeson.Lens

(The operators are Control.Lens's.)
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



if TYPE_CHECKING:  #15 (line in Coconut source)
    import typing as T  #15 (line in Coconut source)
else:  #15 (line in Coconut source)
    try:  #15 (line in Coconut source)
        T = _coconut.typing  #15 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #15 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #15 (line in Coconut source)

from prelude.base.types import Right  #17 (line in Coconut source)
from prelude.Control.Lens.Fold import filtered  #18 (line in Coconut source)
from prelude.Control.Lens.Fold import folding  #18 (line in Coconut source)
from prelude.Control.Lens.Iso import iso  #19 (line in Coconut source)
from prelude.Control.Lens.Lens import field  #20 (line in Coconut source)
from prelude.Control.Lens.Lens import lens  #20 (line in Coconut source)
from prelude.Control.Lens.Prism import _Just  #21 (line in Coconut source)
from prelude.Control.Lens.Traversal import traversed  #22 (line in Coconut source)
from prelude.Control.Lens.Tuple import _2  #23 (line in Coconut source)
from prelude.Control.Lens.Type import Fold  #24 (line in Coconut source)
from prelude.Control.Lens.Type import Iso  #24 (line in Coconut source)
from prelude.Control.Lens.Type import Lens  #24 (line in Coconut source)
from prelude.Control.Lens.Type import Traversal  #24 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import Parser  #25 (line in Coconut source)
from prelude.Data.Attoparsec.ByteString import parseOnly  #25 (line in Coconut source)
from prelude.Data.Attoparsec.Combinator import endOfInput  #26 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #27 (line in Coconut source)
from prelude.Network.HTTP.Client import Cookie  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import Proxy  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Network.HTTP.Client import Response  # NOQA (re-exported)  #28 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import createCookieJar  #29 (line in Coconut source)
from prelude.Network.HTTP.Client.Cookies import destroyCookieJar  #29 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import Part  # NOQA (re-exported)  #30 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _header_name  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_bytes  #31 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  # NOQA (re-exported)  #32 (line in Coconut source)
from prelude.Network.Wreq.Internal.Link import links  #33 (line in Coconut source)
from prelude.Network.Wreq.Types import Link  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.Wreq.Types import Options  # NOQA (re-exported)  #34 (line in Coconut source)
from prelude.Network.Wreq.Types import ResponseChecker  # NOQA (re-exported)  #34 (line in Coconut source)


def assoc(key: T.Any) -> Traversal:  #37 (line in Coconut source)
    """
    assoc :: Eq k => k -> Traversal' [(k, a)] a
    -- everything with a key in an association list
    """  #41 (line in Coconut source)
    return _coconut_forward_compose(_2, filtered(lambda pair: pair[0] == key), traversed)  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(assoc)  #37 (line in Coconut source)


@_coconut_tco  #45 (line in Coconut source)
def assoc2(key: T.Any) -> Lens:  #45 (line in Coconut source)
    """
    assoc2 :: Eq k => k -> Lens' [(k, a)] [a]
    -- all of the values of a key at once, which can also be none
    """  #49 (line in Coconut source)
    return _coconut_tail_call_of(lens)(  #50 (line in Coconut source)
        lambda pairs: [x for k, x in pairs if k == key],  #51 (line in Coconut source)
        lambda pairs, xs: [  #52 (line in Coconut source)
            *((key, x) for x in xs), *((k, x) for k, x in pairs if k != key)])  #53 (line in Coconut source)


# Options:

#: manager :: Lens' Options (Either ManagerSettings Manager)
#: -- what makes connections; one that's shared keeps them open
if not TYPE_CHECKING: _coconut_lazy_annotate_def(assoc2)  #45 (line in Coconut source)


manager: Lens = field("manager")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
#: proxy :: Lens' Options (Maybe Proxy)
proxy: Lens = field("proxy")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
#: auth :: Lens' Options (Maybe Auth)
auth: Lens = field("auth")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
#: headers :: Lens' Options [Header]
headers: Lens = field("headers")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
#: params :: Lens' Options [(Text, Text)]
params: Lens = field("params")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
#: redirects :: Lens' Options Int
#: -- how many redirects to follow
redirects: Lens = field("redirects")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
#: cookies :: Lens' Options (Maybe CookieJar)
cookies: Lens = field("cookies")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
#: checkResponse :: Lens' Options (Maybe ResponseChecker)
#: -- instead of throwing for any response that isn't a success
checkResponse: Lens = field("checkResponse")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)


def header(name: _coconut.typing.Union[CI[bytes], bytes, str]) -> Lens:  #81 (line in Coconut source)
    """
    header :: HeaderName -> Lens' Options [ByteString]
    -- the values of one header, which can be given as strs
    """  #85 (line in Coconut source)
    return (  #86 (line in Coconut source)
        _coconut_forward_compose(lens(ident, lambda _, values: [_to_bytes(value) for value in values]),  #89 (line in Coconut source)
        assoc2(_header_name(name)), headers))  #88 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #81 (line in Coconut source)


def param(name: str) -> Lens:  #93 (line in Coconut source)
    """
    param :: Text -> Lens' Options [Text]
    -- the values of one parameter of the query
    """  #97 (line in Coconut source)
    return _coconut_forward_compose(assoc2(name), params)  #98 (line in Coconut source)


#: _CookieJar :: Iso' CookieJar [Cookie]
if not TYPE_CHECKING: _coconut_lazy_annotate_def(param)  #93 (line in Coconut source)


_CookieJar: Iso = iso(destroyCookieJar, createCookieJar)  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)


def cookie(name: bytes) -> Traversal:  #105 (line in Coconut source)
    """
    cookie :: ByteString -> Traversal' Options Cookie
    """  #108 (line in Coconut source)
    return _coconut_forward_compose(filtered(lambda c: c.cookie_name == name), traversed, _CookieJar, _Just, cookies)  #109 (line in Coconut source)


# Cookies:

#: cookieName :: Lens' Cookie ByteString
if not TYPE_CHECKING: _coconut_lazy_annotate_def(cookie)  #105 (line in Coconut source)


cookieName: Lens = field("cookie_name")  #115 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
#: cookieValue :: Lens' Cookie ByteString
cookieValue: Lens = field("cookie_value")  #117 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #117 (line in Coconut source)
#: cookieExpiryTime :: Lens' Cookie UTCTime
cookieExpiryTime: Lens = field("cookie_expiry_time")  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #119 (line in Coconut source)
#: cookieDomain :: Lens' Cookie ByteString
cookieDomain: Lens = field("cookie_domain")  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
#: cookiePath :: Lens' Cookie ByteString
cookiePath: Lens = field("cookie_path")  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #123 (line in Coconut source)
#: cookieCreationTime :: Lens' Cookie UTCTime
cookieCreationTime: Lens = field("cookie_creation_time")  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
#: cookieLastAccessTime :: Lens' Cookie UTCTime
cookieLastAccessTime: Lens = field("cookie_last_access_time")  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
#: cookiePersistent :: Lens' Cookie Bool
cookiePersistent: Lens = field("cookie_persistent")  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
#: cookieHostOnly :: Lens' Cookie Bool
cookieHostOnly: Lens = field("cookie_host_only")  #131 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)
#: cookieSecureOnly :: Lens' Cookie Bool
cookieSecureOnly: Lens = field("cookie_secure_only")  #133 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #133 (line in Coconut source)
#: cookieHttpOnly :: Lens' Cookie Bool
cookieHttpOnly: Lens = field("cookie_http_only")  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)


# Proxies:

#: proxyHost :: Lens' Proxy ByteString
proxyHost: Lens = field("proxyHost")  #141 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #141 (line in Coconut source)
#: proxyPort :: Lens' Proxy Int
proxyPort: Lens = field("proxyPort")  #143 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #143 (line in Coconut source)


# Responses:

#: responseStatus :: Lens' (Response body) Status
responseStatus: Lens = field("responseStatus")  #149 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #149 (line in Coconut source)
#: responseVersion :: Lens' (Response body) HttpVersion
responseVersion: Lens = field("responseVersion")  #151 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #151 (line in Coconut source)
#: responseHeaders :: Lens' (Response body) ResponseHeaders
responseHeaders: Lens = field("responseHeaders")  #153 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #153 (line in Coconut source)
#: responseBody :: Lens (Response body0) (Response body1) body0 body1
responseBody: Lens = field("responseBody")  #155 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #155 (line in Coconut source)
#: responseCookieJar :: Lens' (Response body) CookieJar
responseCookieJar: Lens = field("responseCookieJar")  #157 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #157 (line in Coconut source)


def responseHeader(name: _coconut.typing.Union[CI[bytes], bytes, str]) -> Traversal:  #160 (line in Coconut source)
    """
    responseHeader :: HeaderName -> Traversal' (Response body) ByteString
    """  #163 (line in Coconut source)
    return _coconut_forward_compose(assoc(_header_name(name)), responseHeaders)  #164 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseHeader)  #160 (line in Coconut source)


def responseCookie(name: bytes) -> Fold:  #167 (line in Coconut source)
    """
    responseCookie :: ByteString -> Fold (Response body) Cookie
    """  #170 (line in Coconut source)
    return (  #171 (line in Coconut source)
        _coconut_forward_compose(filtered(lambda c: c.cookie_name == name),  #174 (line in Coconut source)
        folding(destroyCookieJar), responseCookieJar))  #173 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseCookie)  #167 (line in Coconut source)


def responseLink(name: bytes, value: bytes) -> Fold:  #178 (line in Coconut source)
    """
    responseLink :: ByteString -> ByteString -> Fold (Response body) Link
    -- the links with a parameter that has this value, such as rel and next
    """  #182 (line in Coconut source)
    return (  #183 (line in Coconut source)
        _coconut_forward_compose(filtered(lambda link: (name, value) in link.linkParams),  #186 (line in Coconut source)
        folding(links),  #185 (line in Coconut source)
        responseHeader("Link")))  #184 (line in Coconut source)


#: statusCode :: Lens' Status Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseLink)  #178 (line in Coconut source)


statusCode: Lens = field("statusCode")  #191 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #191 (line in Coconut source)
#: statusMessage :: Lens' Status ByteString
statusMessage: Lens = field("statusMessage")  #193 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #193 (line in Coconut source)

#: hrFinalRequest :: Lens' (HistoriedResponse body) Request
hrFinalRequest: Lens = field("hrFinalRequest")  #196 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #196 (line in Coconut source)
#: hrFinalResponse :: Lens' (HistoriedResponse body) (Response body)
hrFinalResponse: Lens = field("hrFinalResponse")  #198 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #198 (line in Coconut source)
#: hrRedirects :: Lens' (HistoriedResponse body) [(Request, Response ByteString)]
hrRedirects: Lens = field("hrRedirects")  #200 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #200 (line in Coconut source)

#: linkURL :: Lens' Link ByteString
linkURL: Lens = field("linkURL")  #203 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #203 (line in Coconut source)
#: linkParams :: Lens' Link [(ByteString, ByteString)]
linkParams: Lens = field("linkParams")  #205 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #205 (line in Coconut source)


# Parts of a form:

#: partName :: Lens' Part Text
partName: Lens = field("partName")  #211 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #211 (line in Coconut source)
#: partFileName :: Lens' Part (Maybe String)
partFileName: Lens = field("partFilename")  #213 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #213 (line in Coconut source)
#: partContentType :: Lens' Part (Maybe MimeType)
partContentType: Lens = field("partContentType")  #215 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #215 (line in Coconut source)
#: partGetBody :: Lens' Part (IO RequestBody)
partGetBody: Lens = field("partGetBody")  #217 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #217 (line in Coconut source)


# Parsing:


@_coconut_tco  #223 (line in Coconut source)
def atto(p: Parser[T.Any]) -> Fold:  #223 (line in Coconut source)
    """
    atto :: Parser a -> Fold ByteString a
    -- what one of Attoparsec's parsers gives, if it succeeds
    """  #227 (line in Coconut source)
    return _coconut_tail_call_of(folding)(lambda s: (map)(((lambda _coconut_obj: _coconut_obj.x) if TYPE_CHECKING else _coconut.operator.attrgetter("x")), [x for x in (parseOnly(p, s),) if (isinstance)(x, Right)]))  #228 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atto)  #223 (line in Coconut source)


@_coconut_tco  #231 (line in Coconut source)
def atto_(p: Parser[T.Any]) -> Fold:  #231 (line in Coconut source)
    """
    atto_ :: Parser a -> Fold ByteString a
    -- atto, but only if the parser gets to the end
    """  #235 (line in Coconut source)
    return _coconut_tail_call_of(atto)(p.__bind__(lambda x: endOfInput.__fmap__(const(x))))  #236 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(atto_)  #231 (line in Coconut source)


__all__ = [  #239 (line in Coconut source)
    "Cookie",  #240 (line in Coconut source)
    "Proxy",  #241 (line in Coconut source)
    "Response",  #242 (line in Coconut source)
    "Part",  #243 (line in Coconut source)
    "Status",  #244 (line in Coconut source)
    "Link",  #245 (line in Coconut source)
    "Options",  #246 (line in Coconut source)
    "ResponseChecker",  #247 (line in Coconut source)
    "assoc",  #248 (line in Coconut source)
    "assoc2",  #249 (line in Coconut source)
    "manager",  #250 (line in Coconut source)
    "proxy",  #251 (line in Coconut source)
    "auth",  #252 (line in Coconut source)
    "headers",  #253 (line in Coconut source)
    "params",  #254 (line in Coconut source)
    "redirects",  #255 (line in Coconut source)
    "cookies",  #256 (line in Coconut source)
    "checkResponse",  #257 (line in Coconut source)
    "header",  #258 (line in Coconut source)
    "param",  #259 (line in Coconut source)
    "cookie",  #260 (line in Coconut source)
    "cookieName",  #261 (line in Coconut source)
    "cookieValue",  #262 (line in Coconut source)
    "cookieExpiryTime",  #263 (line in Coconut source)
    "cookieDomain",  #264 (line in Coconut source)
    "cookiePath",  #265 (line in Coconut source)
    "cookieCreationTime",  #266 (line in Coconut source)
    "cookieLastAccessTime",  #267 (line in Coconut source)
    "cookiePersistent",  #268 (line in Coconut source)
    "cookieHostOnly",  #269 (line in Coconut source)
    "cookieSecureOnly",  #270 (line in Coconut source)
    "cookieHttpOnly",  #271 (line in Coconut source)
    "proxyHost",  #272 (line in Coconut source)
    "proxyPort",  #273 (line in Coconut source)
    "responseStatus",  #274 (line in Coconut source)
    "responseVersion",  #275 (line in Coconut source)
    "responseHeaders",  #276 (line in Coconut source)
    "responseBody",  #277 (line in Coconut source)
    "responseCookieJar",  #278 (line in Coconut source)
    "responseHeader",  #279 (line in Coconut source)
    "responseCookie",  #280 (line in Coconut source)
    "responseLink",  #281 (line in Coconut source)
    "statusCode",  #282 (line in Coconut source)
    "statusMessage",  #283 (line in Coconut source)
    "hrFinalRequest",  #284 (line in Coconut source)
    "hrFinalResponse",  #285 (line in Coconut source)
    "hrRedirects",  #286 (line in Coconut source)
    "linkURL",  #287 (line in Coconut source)
    "linkParams",  #288 (line in Coconut source)
    "partName",  #289 (line in Coconut source)
    "partFileName",  #290 (line in Coconut source)
    "partContentType",  #291 (line in Coconut source)
    "partGetBody",  #292 (line in Coconut source)
    "atto",  #293 (line in Coconut source)
    "atto_"]  #294 (line in Coconut source)
