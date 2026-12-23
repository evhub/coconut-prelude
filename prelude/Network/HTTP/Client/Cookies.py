#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x40af00d7

# Compiled with Coconut version 3.4.0-post_dev35
# This file was compiled from ../../../../prelude-source/Network/HTTP/Client/Cookies.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Client.Cookies: keeping the cookies that servers set, and sending
them back, as RFC 6265 says to. Network.HTTP.Client does this by itself for a
request whose cookieJar isn't nothing.

Here, a "public suffix" (a domain that a cookie can't be for, since it's
shared, such as com or co.uk) is recognized by its form, without the list of
them that browsers and Haskell's http-client have. So this knows about co.uk,
but not github.io.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
import os as _coconut_os
_coconut_header_info = ('3.4.0-post_dev35', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))))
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



import ipaddress as _ipaddress  #12 (line in Coconut source)
import re  #13 (line in Coconut source)

from prelude.base.classes import fmap  #15 (line in Coconut source)
from prelude.base.types import Just  #16 (line in Coconut source)
from prelude.base.types import Maybe  #16 (line in Coconut source)
from prelude.base.types import Nothing  #16 (line in Coconut source)
from prelude.base.types import Ordering  #16 (line in Coconut source)
from prelude.base.types import gt  #16 (line in Coconut source)
from prelude.base.types import lt  #16 (line in Coconut source)
from prelude.base.types import maybe  #16 (line in Coconut source)
from prelude.base.types import nothing  #16 (line in Coconut source)
from prelude.Data.CaseInsensitive import foldCase  #17 (line in Coconut source)
from prelude.Data.Maybe import isJust  #18 (line in Coconut source)
from prelude.Data.Time.Calendar import addDays  #19 (line in Coconut source)
from prelude.Data.Time.Clock import DiffTime  #20 (line in Coconut source)
from prelude.Data.Time.Clock import UTCTime  #20 (line in Coconut source)
from prelude.Data.Time.Clock import addUTCTime  #20 (line in Coconut source)
from prelude.Data.Time.Clock import secondsToDiffTime  #20 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Cookie  #21 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import CookieJar  #21 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Request  #21 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import Response  #21 (line in Coconut source)
from prelude.Network.HTTP.Client.Types import equivCookie  #21 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hCookie  #22 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hSetCookie  #22 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #23 (line in Coconut source)
from prelude.Web.Cookie import parseSetCookie  #23 (line in Coconut source)
from prelude.Web.Cookie import renderCookiesBS  #23 (line in Coconut source)


# Jars:


@_coconut_tco  #29 (line in Coconut source)
def createCookieJar(cookies: _coconut.typing.Sequence[Cookie]) -> CookieJar:  #29 (line in Coconut source)
    """
    createCookieJar :: [Cookie] -> CookieJar
    """  #32 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)(cookies)  #33 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createCookieJar)  #29 (line in Coconut source)


def destroyCookieJar(jar: CookieJar) -> _coconut.typing.Sequence[Cookie]:  #36 (line in Coconut source)
    """
    destroyCookieJar :: CookieJar -> [Cookie]
    """  #39 (line in Coconut source)
    return jar.expose  #40 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyCookieJar)  #36 (line in Coconut source)


def compareCookies(x: Cookie, y: Cookie) -> Ordering:  #43 (line in Coconut source)
    """
    compareCookies :: Cookie -> Cookie -> Ordering
    -- the order to send them in: longer paths first, and then older cookies
    """  #47 (line in Coconut source)
    return lt if _sending_order(x) <= _sending_order(y) else gt  #48 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareCookies)  #43 (line in Coconut source)


def _sending_order(cookie: Cookie) -> (_coconut.typing.Tuple[int, UTCTime]):  #51 (line in Coconut source)
    return (-len(cookie.cookie_path), cookie.cookie_creation_time)  #51 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sending_order)  #51 (line in Coconut source)


@_coconut_tco  #54 (line in Coconut source)
def insertIntoCookieJar(cookie: Cookie, jar: CookieJar) -> CookieJar:  #54 (line in Coconut source)
    """
    insertIntoCookieJar :: Cookie -> CookieJar -> CookieJar
    -- without looking for one that it replaces
    """  #58 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)([cookie, *jar.expose])  #59 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertIntoCookieJar)  #54 (line in Coconut source)


def removeExistingCookieFromCookieJar(cookie: Cookie, jar: CookieJar) -> (_coconut.typing.Tuple[Maybe[Cookie], CookieJar]):  #62 (line in Coconut source)
    """
    removeExistingCookieFromCookieJar :: Cookie -> CookieJar -> (Maybe Cookie, CookieJar)
    -- the one that's equivCookie, if there is one, and the rest
    """  #66 (line in Coconut source)
    _coconut_where_found_0 = [other for other in jar.expose if (equivCookie)(other, cookie)]  #68 (line in Coconut source)


    return (Just(_coconut_where_found_0[0]) if _coconut_where_found_0 else nothing, CookieJar([other for other in jar.expose if not (equivCookie)(other, cookie)]))  #67 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeExistingCookieFromCookieJar)  #62 (line in Coconut source)


@_coconut_tco  #71 (line in Coconut source)
def evictExpiredCookies(jar: CookieJar, now: UTCTime) -> CookieJar:  #71 (line in Coconut source)
    """
    evictExpiredCookies :: CookieJar -> UTCTime -> CookieJar
    """  #74 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)([cookie for cookie in jar.expose if cookie.cookie_expiry_time >= now])  #75 (line in Coconut source)


# What cookies are for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evictExpiredCookies)  #71 (line in Coconut source)


def isIpAddress(host: bytes) -> bool:  #81 (line in Coconut source)
    """
    isIpAddress :: ByteString -> Bool
    -- an IPv4 one
    """  #85 (line in Coconut source)
    _coconut_where_parts_0 = host.split(b".")  #87 (line in Coconut source)


    return len(_coconut_where_parts_0) == 4 and all((part.isdigit() and int(part) < 256 for part in _coconut_where_parts_0))  #86 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIpAddress)  #81 (line in Coconut source)


def domainMatches(host: bytes, domain: bytes) -> bool:  #90 (line in Coconut source)
    """
    domainMatches :: ByteString -> ByteString -> Bool
    -- whether host is the cookie's domain, or in it
    """  #94 (line in Coconut source)
    _coconut_where_folded_host_0, _coconut_where_folded_domain_0 = foldCase(host), foldCase(domain)  #98 (line in Coconut source)


    return _coconut_where_folded_host_0 == _coconut_where_folded_domain_0 or (  #95 (line in Coconut source)
        _coconut_where_folded_host_0.endswith(b"." + _coconut_where_folded_domain_0) and not isIpAddress(host))  #96 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(domainMatches)  #90 (line in Coconut source)


@_coconut_tco  #101 (line in Coconut source)
def pathMatches(path: bytes, cookie_path: bytes) -> bool:  #101 (line in Coconut source)
    """
    pathMatches :: ByteString -> ByteString -> Bool
    -- whether path is the cookie's, or below it
    """  #105 (line in Coconut source)
    _coconut_where_whole_0 = path if path.startswith(b"/") else b"/" + path  #107 (line in Coconut source)


    if TYPE_CHECKING:  #106 (line in Coconut source)
        return _coconut_where_whole_0 == cookie_path or _coconut_where_whole_0.startswith(cookie_path if cookie_path.endswith(b"/") else cookie_path + b"/")  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_tail_operand_0 = _coconut_where_whole_0 == cookie_path  #106 (line in Coconut source)
        if _coconut_tail_operand_0:  #106 (line in Coconut source)
            return _coconut_tail_operand_0  #106 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_whole_0.startswith)(cookie_path if cookie_path.endswith(b"/") else cookie_path + b"/")  #106 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathMatches)  #101 (line in Coconut source)


def defaultPath(req: Request) -> bytes:  #110 (line in Coconut source)
    """
    defaultPath :: Request -> ByteString
    -- of a cookie that doesn't say: the request's path, up to its last /
    """  #114 (line in Coconut source)
    return (req.path.rpartition(b"/")[0] if req.path.startswith(b"/") else b"") or b"/"  #115 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultPath)  #110 (line in Coconut source)


_SHARED = re.compile(br"(?:ac|co|com|edu|gob|gov|gouv|mil|net|nom|or|org)\.[a-z]{2}")  #118 (line in Coconut source)


def isPublicSuffix(domain: bytes) -> bool:  #121 (line in Coconut source)
    """
    isPublicSuffix :: ByteString -> Bool
    -- a guess: see above
    """  #125 (line in Coconut source)
    return b"." not in domain or bool(_SHARED.fullmatch(foldCase(domain)))  #126 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPublicSuffix)  #121 (line in Coconut source)


if TYPE_CHECKING:  #129 (line in Coconut source)
    def isPotentiallyTrustworthyOrigin(secure: bool, host: bytes) -> bool:  #129 (line in Coconut source)
        """
    isPotentiallyTrustworthyOrigin :: Bool -> ByteString -> Bool
    -- whether secure cookies can be sent there: given whether it's by HTTPS,
    --  and otherwise only to this computer
    """  #129 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #129 (line in Coconut source)
else:  #129 (line in Coconut source)
    @_coconut_match_params('1 secure, host', {"secure": 'bool', "host": 'bytes', "return": 'bool'})  #129 (line in Coconut source)
    def isPotentiallyTrustworthyOrigin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #129 (line in Coconut source)
        """
    isPotentiallyTrustworthyOrigin :: Bool -> ByteString -> Bool
    -- whether secure cookies can be sent there: given whether it's by HTTPS,
    --  and otherwise only to this computer
    """  #129 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #129 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #129 (line in Coconut source)

        if TYPE_CHECKING:  #129 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #129 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #129 (line in Coconut source)
        if not _coconut_match_check_0:  #136 (line in Coconut source)
            if _coconut_match_args_len == 2:  #136 (line in Coconut source)
                if _coconut_match_args[0] is True:  #136 (line in Coconut source)
                    if not _coconut_match_kwargs:  #136 (line in Coconut source)
                        _coconut_match_check_0 = True  #136 (line in Coconut source)
            if _coconut_match_check_0:  #136 (line in Coconut source)

                return True  #136 (line in Coconut source)

        if not _coconut_match_check_0:  #137 (line in Coconut source)
            if TYPE_CHECKING:  #137 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #137 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #137 (line in Coconut source)
                host = _coconut_sentinel  #137 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("host" in _coconut_match_kwargs)):  #137 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("host")  #137 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_0  #137 (line in Coconut source)
                if not _coconut_match_kwargs:  #137 (line in Coconut source)
                    _coconut_match_check_0 = True  #137 (line in Coconut source)
            if _coconut_match_check_0:  #137 (line in Coconut source)
                host = _coconut_match_set_name_host  #137 (line in Coconut source)

                return _is_loopback(host.strip(b"[]").decode("latin-1")) or bool(  #137 (line in Coconut source)
                    re.fullmatch(br"(?:.*\.)?localhost\.?", host))  #138 (line in Coconut source)



        if _coconut_match_check_0 is False:  #129 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isPotentiallyTrustworthyOrigin:', _coconut_match_args, _coconut_match_kwargs)  #129 (line in Coconut source)




def _is_loopback(host: str) -> bool:  #142 (line in Coconut source)
    try:  #143 (line in Coconut source)
        return _ipaddress.ip_address(host).is_loopback  #144 (line in Coconut source)
    except ValueError:  #145 (line in Coconut source)
        return False  #146 (line in Coconut source)


# Sending:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_loopback)  #142 (line in Coconut source)


def _is_for(req: Request, is_http_api: bool, cookie: Cookie) -> bool:  #151 (line in Coconut source)
    return ((foldCase(req.host) == foldCase(cookie.cookie_domain) if cookie.cookie_host_only  #153 (line in Coconut source)
            else domainMatches(req.host, cookie.cookie_domain)  #154 (line in Coconut source)
        ) and pathMatches(req.path, cookie.cookie_path)  #155 (line in Coconut source)
        and (not cookie.cookie_secure_only or isPotentiallyTrustworthyOrigin(req.secure, req.host))  #156 (line in Coconut source)
        and (not cookie.cookie_http_only or is_http_api))  #157 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_for)  #151 (line in Coconut source)


def computeCookieString(req: Request, jar: CookieJar, now: UTCTime, is_http_api: bool) -> (_coconut.typing.Tuple[bytes, CookieJar]):  #161 (line in Coconut source)
    """
    computeCookieString :: Request -> CookieJar -> UTCTime -> Bool -> (ByteString, CookieJar)
    -- the Cookie header to send, and the jar, with when they were last used
    """  #165 (line in Coconut source)
    _coconut_where_sent_0 = sorted((cookie for cookie in jar.expose if _is_for(req, is_http_api, cookie)), key=_sending_order)  #167 (line in Coconut source)
    _coconut_where_used_0 = [  #168 (line in Coconut source)
        cookie._replace(cookie_last_access_time=now) if _is_for(req, is_http_api, cookie) else cookie  #169 (line in Coconut source)
        for cookie in jar.expose]  #170 (line in Coconut source)


    return (renderCookiesBS([(cookie.cookie_name, cookie.cookie_value) for cookie in _coconut_where_sent_0]), CookieJar(_coconut_where_used_0))  #166 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeCookieString)  #161 (line in Coconut source)


def insertCookiesIntoRequest(req: Request, jar: CookieJar, now: UTCTime) -> (_coconut.typing.Tuple[Request, CookieJar]):  #174 (line in Coconut source)
    """
    insertCookiesIntoRequest :: Request -> CookieJar -> UTCTime -> (Request, CookieJar)
    """  #177 (line in Coconut source)
    _coconut_where_header_0, _coconut_where_used_1 = computeCookieString(req, jar, now, True)  #179 (line in Coconut source)
    _coconut_where_others_0 = [(name, value) for name, value in req.requestHeaders if name != hCookie]  #180 (line in Coconut source)


# Receiving:


    return (req._replace(requestHeaders=[(hCookie, _coconut_where_header_0), *_coconut_where_others_0]) if _coconut_where_header_0 else req, _coconut_where_used_1)  #178 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertCookiesIntoRequest)  #174 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #186 (line in Coconut source)

def updateCookieJar(res: Response[_coconut_typevar_B_0], req: Request, now: UTCTime, jar: CookieJar) -> (_coconut.typing.Tuple[CookieJar, Response[_coconut_typevar_B_0]]):  #186 (line in Coconut source)
    """
    updateCookieJar :: Response a -> Request -> UTCTime -> CookieJar -> (CookieJar, Response a)
    -- with the cookies that the response sets, whose headers are taken out
    """  #190 (line in Coconut source)
    _coconut_where_set_cookies_0 = [parseSetCookie(value) for name, value in res.responseHeaders if name == hSetCookie]  #192 (line in Coconut source)
    _coconut_where_others_1 = [(name, value) for name, value in res.responseHeaders if name != hSetCookie]  #193 (line in Coconut source)

    @_coconut_tco  #195 (line in Coconut source)
    def _coconut_where_receive_0(so_far: CookieJar, set_cookie: SetCookie) -> CookieJar:  #195 (line in Coconut source)
        return _coconut_tail_call_of(receiveSetCookie)(set_cookie, req, now, True, so_far)  #196 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_receive_0, None, lambda: {"CookieJar": lambda: CookieJar, "SetCookie": lambda: SetCookie})  #195 (line in Coconut source)


    return (reduce(_coconut_where_receive_0, _coconut_where_set_cookies_0, jar), res._replace(responseHeaders=_coconut_where_others_1))  #191 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateCookieJar)  #186 (line in Coconut source)


@_coconut_tco  #199 (line in Coconut source)
def receiveSetCookie(  #199 (line in Coconut source)
    set_cookie: SetCookie, req: Request, now: UTCTime, is_http_api: bool, jar: CookieJar  #200 (line in Coconut source)
    ) -> CookieJar:  #201 (line in Coconut source)
    """
    receiveSetCookie :: SetCookie -> Request -> UTCTime -> Bool -> CookieJar -> CookieJar
    -- the same jar if the cookie isn't one that the server can set
    """  #205 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(jar, _coconut_complex_partial(insertCheckedCookie, {1: jar, 2: is_http_api}, 3, ()), generateCookie(set_cookie, req, now, is_http_api))  #206 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveSetCookie)  #199 (line in Coconut source)


@_coconut_tco  #209 (line in Coconut source)
def insertCheckedCookie(cookie: Cookie, jar: CookieJar, is_http_api: bool) -> CookieJar:  #209 (line in Coconut source)
    """
    insertCheckedCookie :: Cookie -> CookieJar -> Bool -> CookieJar
    -- in place of any that it's equivCookie to
    """  #213 (line in Coconut source)
    _coconut_case_match_to_0 = removeExistingCookieFromCookieJar(cookie, jar)  #214 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #215 (line in Coconut source)
    if TYPE_CHECKING:  #215 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #215 (line in Coconut source)
        _coconut_match_set_name_old = _coconut_sentinel  #215 (line in Coconut source)
        old = _coconut_sentinel  #215 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #215 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #215 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_1, Just):  #215 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #215 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #215 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_2[0]  #215 (line in Coconut source)
                _coconut_case_match_check_0 = True  #215 (line in Coconut source)
    if _coconut_case_match_check_0:  #215 (line in Coconut source)
        old = _coconut_match_set_name_old  #215 (line in Coconut source)
    if _coconut_case_match_check_0 and not (old.cookie_http_only and not is_http_api):  #215 (line in Coconut source)
        _coconut_case_match_check_0 = False  #215 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #215 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(old), _) if old.cookie_http_only and not is_http_api = jar\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #215 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #215 (line in Coconut source)
        if TYPE_CHECKING:  #215 (line in Coconut source)
            assert old.cookie_http_only and not is_http_api  #215 (line in Coconut source)
        return jar  #215 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #216 (line in Coconut source)
        if TYPE_CHECKING:  #216 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #216 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_sentinel  #216 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #216 (line in Coconut source)
            old = _coconut_sentinel  #216 (line in Coconut source)
            rest = _coconut_sentinel  #216 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #216 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_0[0]  #216 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #216 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_3, Just):  #216 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  # type: _coconut_matched_fields  #216 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #216 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_temp_4[0]  #216 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #216 (line in Coconut source)
        if _coconut_case_match_check_0:  #216 (line in Coconut source)
            old = _coconut_match_set_name_old  #216 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #216 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #216 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(old), rest) = insertIntoCookieJar(cookie._replace(cookie_creation_time=old.cookie_creation_time), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #216 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #216 (line in Coconut source)
            return _coconut_tail_call_of(insertIntoCookieJar)(cookie._replace(cookie_creation_time=old.cookie_creation_time), rest)  #216 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #217 (line in Coconut source)
        if TYPE_CHECKING:  #217 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #217 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #217 (line in Coconut source)
            rest = _coconut_sentinel  #217 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #217 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_0[0]  #217 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #217 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_5, Nothing):  #217 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #217 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #217 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #217 (line in Coconut source)
        if _coconut_case_match_check_0:  #217 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #217 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #217 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), rest) = insertIntoCookieJar(cookie, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #217 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #217 (line in Coconut source)
            return _coconut_tail_call_of(insertIntoCookieJar)(cookie, rest)  #217 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #214 (line in Coconut source)
        if TYPE_CHECKING:  #214 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #214 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #214 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #214 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #214 (line in Coconut source)
                    _coconut.match_already_handled()  #214 (line in Coconut source)
                else:  #214 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #214 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #214 (line in Coconut source)
            else:  #214 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #214 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #214 (line in Coconut source)

    raise _coconut_MatchError('match removeExistingCookieFromCookieJar(cookie, jar):', _coconut_case_match_to_0)  #214 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertCheckedCookie)  #209 (line in Coconut source)


if TYPE_CHECKING:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    def _cookie_domain(host: bytes, domain: bytes) -> Maybe[(_coconut.typing.Tuple[bytes, bool])]:  #220 (line in Coconut source)
        """The domain of a cookie, and whether it's only for that host, given the Domain it was set with."""  #220 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #220 (line in Coconut source)
else:  #220 (line in Coconut source)
    @_coconut_tco  #220 (line in Coconut source)
    @_coconut_match_params('0 host, domain', {"host": 'bytes', "domain": 'bytes', "return": 'Maybe[(_coconut.typing.Tuple[bytes, bool])]'})  #221 (line in Coconut source)
    def _cookie_domain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #220 (line in Coconut source)
        """The domain of a cookie, and whether it's only for that host, given the Domain it was set with."""  #220 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #220 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #220 (line in Coconut source)
        while True:  #220 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #220 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #220 (line in Coconut source)

            if TYPE_CHECKING:  #220 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #220 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #220 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #220 (line in Coconut source)
            if not _coconut_match_check_1:  #223 (line in Coconut source)
                if TYPE_CHECKING:  #223 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_sentinel  #223 (line in Coconut source)
                    host = _coconut_sentinel  #223 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("host" not in _coconut_match_kwargs):  #223 (line in Coconut source)
                    if _coconut_match_args[1] == b"":  #223 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_args[0]  #223 (line in Coconut source)
                        if not _coconut_match_kwargs:  #223 (line in Coconut source)
                            _coconut_match_check_1 = True  #223 (line in Coconut source)
                if _coconut_match_check_1:  #223 (line in Coconut source)
                    host = _coconut_match_set_name_host  #223 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((host, True))  #223 (line in Coconut source)

            if not _coconut_match_check_1:  #224 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #224 (line in Coconut source)
                if TYPE_CHECKING:  #224 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #224 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_sentinel  #224 (line in Coconut source)
                    domain = _coconut_sentinel  #224 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #224 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #224 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_7  #224 (line in Coconut source)
                    if not _coconut_match_kwargs:  #224 (line in Coconut source)
                        _coconut_match_check_1 = True  #224 (line in Coconut source)
                if _coconut_match_check_1:  #224 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #224 (line in Coconut source)
                    if domain.endswith(b"."):  #224 (line in Coconut source)

                        return nothing  #224 (line in Coconut source)
                    else:  #224 (line in Coconut source)
                        _coconut_match_check_1 = False  #224 (line in Coconut source)

            if not _coconut_match_check_1:  #225 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #225 (line in Coconut source)
                if TYPE_CHECKING:  #225 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #225 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_sentinel  #225 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_sentinel  #225 (line in Coconut source)
                    host = _coconut_sentinel  #225 (line in Coconut source)
                    domain = _coconut_sentinel  #225 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #225 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #225 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #225 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_8  #225 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_9  #225 (line in Coconut source)
                    if not _coconut_match_kwargs:  #225 (line in Coconut source)
                        _coconut_match_check_1 = True  #225 (line in Coconut source)
                if _coconut_match_check_1:  #225 (line in Coconut source)
                    host = _coconut_match_set_name_host  #225 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #225 (line in Coconut source)
                    if domain.startswith(b"."):  #225 (line in Coconut source)

                        try:  #225 (line in Coconut source)
                            _coconut_tre_check_0 = _cookie_domain is _coconut_recursive_func_0  #225 (line in Coconut source)
                        except _coconut.NameError:  #225 (line in Coconut source)
                            _coconut_tre_check_0 = False  #225 (line in Coconut source)
                        if _coconut_tre_check_0:  #225 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(host, domain[1:])  #225 (line in Coconut source)
                            continue  #225 (line in Coconut source)
                        else:  #225 (line in Coconut source)
                            return _coconut_tail_call_of(_cookie_domain)(host, domain[1:])  #225 (line in Coconut source)

                    else:  #225 (line in Coconut source)
                        _coconut_match_check_1 = False  #225 (line in Coconut source)

            if not _coconut_match_check_1:  #226 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
                if TYPE_CHECKING:  #226 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #226 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_sentinel  #226 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_sentinel  #226 (line in Coconut source)
                    host = _coconut_sentinel  #226 (line in Coconut source)
                    domain = _coconut_sentinel  #226 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #226 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #226 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_10  #226 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_11  #226 (line in Coconut source)
                    if not _coconut_match_kwargs:  #226 (line in Coconut source)
                        _coconut_match_check_1 = True  #226 (line in Coconut source)
                if _coconut_match_check_1:  #226 (line in Coconut source)
                    host = _coconut_match_set_name_host  #226 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #226 (line in Coconut source)
                    if isPublicSuffix(domain):  #226 (line in Coconut source)

                        if domain == host:  #226 (line in Coconut source)
                            return _coconut_tail_call_of(Just)((host, True))  #226 (line in Coconut source)
                        return nothing  #226 (line in Coconut source)
                    else:  #226 (line in Coconut source)
                        _coconut_match_check_1 = False  #226 (line in Coconut source)

            if not _coconut_match_check_1:  #227 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
                if TYPE_CHECKING:  #227 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #227 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_sentinel  #227 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_sentinel  #227 (line in Coconut source)
                    host = _coconut_sentinel  #227 (line in Coconut source)
                    domain = _coconut_sentinel  #227 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #227 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #227 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #227 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_12  #227 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_13  #227 (line in Coconut source)
                    if not _coconut_match_kwargs:  #227 (line in Coconut source)
                        _coconut_match_check_1 = True  #227 (line in Coconut source)
                if _coconut_match_check_1:  #227 (line in Coconut source)
                    host = _coconut_match_set_name_host  #227 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #227 (line in Coconut source)

                    if domainMatches(host, domain):  #227 (line in Coconut source)
                        return _coconut_tail_call_of(Just)((domain, False))  #227 (line in Coconut source)
                    return nothing  #227 (line in Coconut source)



            if _coconut_match_check_1 is False:  #220 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _cookie_domain:', _coconut_match_args, _coconut_match_kwargs)  #220 (line in Coconut source)
            return None  #220 (line in Coconut source)

    _coconut_recursive_func_0 = _cookie_domain  #220 (line in Coconut source)



if TYPE_CHECKING:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    def _expiry(expires: Maybe[UTCTime], max_age: Maybe[DiffTime], now: UTCTime) -> UTCTime:  #230 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #230 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(expires: Maybe[UTCTime], max_age: Maybe[DiffTime], now: UTCTime) -> None:  #230 (line in Coconut source)
        if _coconut.isinstance(max_age, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #230 (line in Coconut source)
            pass  #230 (line in Coconut source)
        elif _coconut.isinstance(max_age, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #230 (line in Coconut source)
            _coconut.match_unhandled(max_age)  #230 (line in Coconut source)
            if _coconut.isinstance(expires, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(expires, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #230 (line in Coconut source)
                pass  #230 (line in Coconut source)
            else:  #230 (line in Coconut source)
                _coconut.match_must_be_total(expires)  #230 (line in Coconut source)
        else:  #230 (line in Coconut source)
            _coconut.match_must_be_total(max_age)  #230 (line in Coconut source)

else:  #230 (line in Coconut source)
    @_coconut_tco  #230 (line in Coconut source)
    @_coconut_match_params('2 expires, max_age, now', {"expires": 'Maybe[UTCTime]', "max_age": 'Maybe[DiffTime]', "now": 'UTCTime', "return": 'UTCTime'})  #231 (line in Coconut source)
    def _expiry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #230 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #230 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #230 (line in Coconut source)

        if TYPE_CHECKING:  #230 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #230 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #230 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #230 (line in Coconut source)
        if not _coconut_match_check_2:  #232 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #232 (line in Coconut source)
            if TYPE_CHECKING:  #232 (line in Coconut source)
                _coconut_match_set_name_age = _coconut_sentinel  #232 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #232 (line in Coconut source)
                age = _coconut_sentinel  #232 (line in Coconut source)
                now = _coconut_sentinel  #232 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #232 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #232 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #232 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Just):  #232 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  # type: _coconut_matched_fields  #232 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_15  #232 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #232 (line in Coconut source)
                        _coconut_match_set_name_age = _coconut_match_temp_16[0]  #232 (line in Coconut source)
                        if not _coconut_match_kwargs:  #232 (line in Coconut source)
                            _coconut_match_check_2 = True  #232 (line in Coconut source)
            if _coconut_match_check_2:  #232 (line in Coconut source)
                age = _coconut_match_set_name_age  #232 (line in Coconut source)
                now = _coconut_match_set_name_now  #232 (line in Coconut source)

                return _coconut_tail_call_of(addUTCTime)(age.seconds(), now)  #232 (line in Coconut source)

        if not _coconut_match_check_2:  #233 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #233 (line in Coconut source)
            if TYPE_CHECKING:  #233 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #233 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #233 (line in Coconut source)
                t = _coconut_sentinel  #233 (line in Coconut source)
            if _coconut_match_args_len == 3:  #233 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #233 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #233 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_17, Just)) and (_coconut.isinstance(_coconut_match_temp_18, Nothing)):  #233 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #233 (line in Coconut source)
                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #233 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_19[0]  #233 (line in Coconut source)
                        if not _coconut_match_kwargs:  #233 (line in Coconut source)
                            _coconut_match_check_2 = True  #233 (line in Coconut source)
            if _coconut_match_check_2:  #233 (line in Coconut source)
                t = _coconut_match_set_name_t  #233 (line in Coconut source)
# (a thousand years from now)
                return t  #233 (line in Coconut source)


        if not _coconut_match_check_2:  #235 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #235 (line in Coconut source)
            if TYPE_CHECKING:  #235 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #235 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #235 (line in Coconut source)
                now = _coconut_sentinel  #235 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #235 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #235 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #235 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #235 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, Nothing)) and (_coconut.isinstance(_coconut_match_temp_22, Nothing)):  #235 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #235 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_23  #235 (line in Coconut source)
                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #235 (line in Coconut source)
                        if not _coconut_match_kwargs:  #235 (line in Coconut source)
                            _coconut_match_check_2 = True  #235 (line in Coconut source)
            if _coconut_match_check_2:  #235 (line in Coconut source)
                now = _coconut_match_set_name_now  #235 (line in Coconut source)

                return _coconut_tail_call_of(UTCTime)(addDays(365000, now.utctDay), secondsToDiffTime(0))  #235 (line in Coconut source)



        if _coconut_match_check_2 is False:  #230 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expiry:', _coconut_match_args, _coconut_match_kwargs)  #230 (line in Coconut source)




@_coconut_tco  #238 (line in Coconut source)
def generateCookie(set_cookie: SetCookie, req: Request, now: UTCTime, is_http_api: bool) -> Maybe[Cookie]:  #238 (line in Coconut source)
    """
    generateCookie :: SetCookie -> Request -> UTCTime -> Bool -> Maybe Cookie
    """  #241 (line in Coconut source)
    _coconut_where_domain_0 = _cookie_domain(req.host, maybe(b"", ident, set_cookie.setCookieDomain))  #243 (line in Coconut source)
    @_coconut_tco  #244 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0', {}, closure={"Cookie": lambda: Cookie})  #244 (line in Coconut source)
    def _coconut_where_make_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any) -> Cookie:  # pyright: ignore[reportRedeclaration]  #244 (line in Coconut source)
        _coconut_match_check_3 = False  #244 (line in Coconut source)
        if TYPE_CHECKING:  #244 (line in Coconut source)
            _coconut_match_set_name_cookie_domain = _coconut_sentinel  #244 (line in Coconut source)
            _coconut_match_set_name_host_only = _coconut_sentinel  #244 (line in Coconut source)
            cookie_domain = _coconut_sentinel  #244 (line in Coconut source)
            host_only = _coconut_sentinel  #244 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #244 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #244 (line in Coconut source)
        if _coconut_match_args_len == 1:  #244 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_args[0]  #244 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #244 (line in Coconut source)
                _coconut_match_set_name_cookie_domain = _coconut_match_temp_26[0]  #244 (line in Coconut source)
                _coconut_match_set_name_host_only = _coconut_match_temp_26[1]  #244 (line in Coconut source)
                if not _coconut_match_kwargs:  #244 (line in Coconut source)
                    _coconut_match_check_3 = True  #244 (line in Coconut source)
        if _coconut_match_check_3:  #244 (line in Coconut source)
            cookie_domain = _coconut_match_set_name_cookie_domain  #244 (line in Coconut source)
            host_only = _coconut_match_set_name_host_only  #244 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #244 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def make((cookie_domain, host_only)) -> Cookie = Cookie(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #244 (line in Coconut source)
        if _coconut_match_check_3 is False:  #244 (line in Coconut source)
            raise _coconut_FunctionMatchError('def make((cookie_domain, host_only)) -> Cookie = Cookie(', _coconut_match_args, _coconut_match_kwargs)  #244 (line in Coconut source)

        return _coconut_tail_call_of(Cookie)(  #244 (line in Coconut source)
            cookie_name=set_cookie.setCookieName,  #245 (line in Coconut source)
            cookie_value=set_cookie.setCookieValue,  #246 (line in Coconut source)
            cookie_expiry_time=_expiry(set_cookie.setCookieExpires, set_cookie.setCookieMaxAge, now),  #247 (line in Coconut source)
            cookie_domain=cookie_domain,  #248 (line in Coconut source)
            cookie_path=maybe(defaultPath(req), ident, set_cookie.setCookiePath),  #249 (line in Coconut source)
            cookie_creation_time=now,  #250 (line in Coconut source)
            cookie_last_access_time=now,  #251 (line in Coconut source)
            cookie_persistent=isJust(set_cookie.setCookieExpires) or isJust(set_cookie.setCookieMaxAge),  #252 (line in Coconut source)
            cookie_host_only=host_only,  #253 (line in Coconut source)
            cookie_secure_only=set_cookie.setCookieSecure,  #254 (line in Coconut source)
            cookie_http_only=set_cookie.setCookieHttpOnly)  #255 (line in Coconut source)


    if TYPE_CHECKING:  #244 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_make_0)  # type: ignore  #244 (line in Coconut source)
        def _coconut_where_make_0(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #244 (line in Coconut source)


    if set_cookie.setCookieHttpOnly and not is_http_api:  #242 (line in Coconut source)
        return nothing  #242 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_where_make_0, _coconut_where_domain_0)  #242 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateCookie)  #238 (line in Coconut source)


__all__ = [  #259 (line in Coconut source)
    "createCookieJar",  #260 (line in Coconut source)
    "destroyCookieJar",  #261 (line in Coconut source)
    "compareCookies",  #262 (line in Coconut source)
    "insertIntoCookieJar",  #263 (line in Coconut source)
    "removeExistingCookieFromCookieJar",  #264 (line in Coconut source)
    "evictExpiredCookies",  #265 (line in Coconut source)
    "isIpAddress",  #266 (line in Coconut source)
    "domainMatches",  #267 (line in Coconut source)
    "pathMatches",  #268 (line in Coconut source)
    "defaultPath",  #269 (line in Coconut source)
    "isPublicSuffix",  #270 (line in Coconut source)
    "isPotentiallyTrustworthyOrigin",  #271 (line in Coconut source)
    "computeCookieString",  #272 (line in Coconut source)
    "insertCookiesIntoRequest",  #273 (line in Coconut source)
    "updateCookieJar",  #274 (line in Coconut source)
    "receiveSetCookie",  #275 (line in Coconut source)
    "insertCheckedCookie",  #276 (line in Coconut source)
    "generateCookie"]  #277 (line in Coconut source)
