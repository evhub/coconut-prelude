#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x96c94dd4

# Compiled with Coconut version 3.4.0-post_dev20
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
_coconut_header_info = ('3.4.0-post_dev20', '39', True)
_coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
_coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.abspath(__file__))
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

@_coconut_tco  #28 (line in Coconut source)
def createCookieJar(cookies: _coconut.typing.Sequence[Cookie]) -> CookieJar:  #28 (line in Coconut source)
    """
    createCookieJar :: [Cookie] -> CookieJar
    """  #31 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)(cookies)  #32 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createCookieJar)  #28 (line in Coconut source)


def destroyCookieJar(jar: CookieJar) -> _coconut.typing.Sequence[Cookie]:  #35 (line in Coconut source)
    """
    destroyCookieJar :: CookieJar -> [Cookie]
    """  #38 (line in Coconut source)
    return jar.expose  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyCookieJar)  #35 (line in Coconut source)


def compareCookies(x: Cookie, y: Cookie) -> Ordering:  #42 (line in Coconut source)
    """
    compareCookies :: Cookie -> Cookie -> Ordering
    -- the order to send them in: longer paths first, and then older cookies
    """  #46 (line in Coconut source)
    return lt if _sending_order(x) <= _sending_order(y) else gt  #47 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareCookies)  #42 (line in Coconut source)


def _sending_order(cookie: Cookie) -> (_coconut.typing.Tuple[int, UTCTime]):  #50 (line in Coconut source)
    return (-len(cookie.cookie_path), cookie.cookie_creation_time)  #50 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sending_order)  #50 (line in Coconut source)


@_coconut_tco  #53 (line in Coconut source)
def insertIntoCookieJar(cookie: Cookie, jar: CookieJar) -> CookieJar:  #53 (line in Coconut source)
    """
    insertIntoCookieJar :: Cookie -> CookieJar -> CookieJar
    -- without looking for one that it replaces
    """  #57 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)([cookie, *jar.expose])  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertIntoCookieJar)  #53 (line in Coconut source)


def removeExistingCookieFromCookieJar(cookie: Cookie, jar: CookieJar) -> (_coconut.typing.Tuple[Maybe[Cookie], CookieJar]):  #61 (line in Coconut source)
    """
    removeExistingCookieFromCookieJar :: Cookie -> CookieJar -> (Maybe Cookie, CookieJar)
    -- the one that's equivCookie, if there is one, and the rest
    """  #65 (line in Coconut source)
    _coconut_where_found_0 = [other for other in jar.expose if (equivCookie)(other, cookie)]  #67 (line in Coconut source)


    return (Just(_coconut_where_found_0[0]) if _coconut_where_found_0 else nothing, CookieJar([other for other in jar.expose if not (equivCookie)(other, cookie)]))  #66 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeExistingCookieFromCookieJar)  #61 (line in Coconut source)


@_coconut_tco  #70 (line in Coconut source)
def evictExpiredCookies(jar: CookieJar, now: UTCTime) -> CookieJar:  #70 (line in Coconut source)
    """
    evictExpiredCookies :: CookieJar -> UTCTime -> CookieJar
    """  #73 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)([cookie for cookie in jar.expose if cookie.cookie_expiry_time >= now])  #74 (line in Coconut source)


# What cookies are for:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(evictExpiredCookies)  #70 (line in Coconut source)


def isIpAddress(host: bytes) -> bool:  #79 (line in Coconut source)
    """
    isIpAddress :: ByteString -> Bool
    -- an IPv4 one
    """  #83 (line in Coconut source)
    _coconut_where_parts_0 = host.split(b".")  #85 (line in Coconut source)


    return len(_coconut_where_parts_0) == 4 and all((part.isdigit() and int(part) < 256 for part in _coconut_where_parts_0))  #84 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIpAddress)  #79 (line in Coconut source)


def domainMatches(host: bytes, domain: bytes) -> bool:  #88 (line in Coconut source)
    """
    domainMatches :: ByteString -> ByteString -> Bool
    -- whether host is the cookie's domain, or in it
    """  #92 (line in Coconut source)
    _coconut_where_folded_host_0, _coconut_where_folded_domain_0 = foldCase(host), foldCase(domain)  #96 (line in Coconut source)


    return _coconut_where_folded_host_0 == _coconut_where_folded_domain_0 or (  #93 (line in Coconut source)
        _coconut_where_folded_host_0.endswith(b"." + _coconut_where_folded_domain_0) and not isIpAddress(host))  #94 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(domainMatches)  #88 (line in Coconut source)


@_coconut_tco  #99 (line in Coconut source)
def pathMatches(path: bytes, cookie_path: bytes) -> bool:  #99 (line in Coconut source)
    """
    pathMatches :: ByteString -> ByteString -> Bool
    -- whether path is the cookie's, or below it
    """  #103 (line in Coconut source)
    _coconut_where_whole_0 = path if path.startswith(b"/") else b"/" + path  #105 (line in Coconut source)


    if TYPE_CHECKING:  #104 (line in Coconut source)
        return _coconut_where_whole_0 == cookie_path or _coconut_where_whole_0.startswith(cookie_path if cookie_path.endswith(b"/") else cookie_path + b"/")  #104 (line in Coconut source)
    else:  #104 (line in Coconut source)
        _coconut_tail_operand_0 = _coconut_where_whole_0 == cookie_path  #104 (line in Coconut source)
        if _coconut_tail_operand_0:  #104 (line in Coconut source)
            return _coconut_tail_operand_0  #104 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_whole_0.startswith)(cookie_path if cookie_path.endswith(b"/") else cookie_path + b"/")  #104 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathMatches)  #99 (line in Coconut source)


def defaultPath(req: Request) -> bytes:  #108 (line in Coconut source)
    """
    defaultPath :: Request -> ByteString
    -- of a cookie that doesn't say: the request's path, up to its last /
    """  #112 (line in Coconut source)
    return (req.path.rpartition(b"/")[0] if req.path.startswith(b"/") else b"") or b"/"  #113 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultPath)  #108 (line in Coconut source)


_SHARED = re.compile(br"(?:ac|co|com|edu|gob|gov|gouv|mil|net|nom|or|org)\.[a-z]{2}")  #116 (line in Coconut source)


def isPublicSuffix(domain: bytes) -> bool:  #119 (line in Coconut source)
    """
    isPublicSuffix :: ByteString -> Bool
    -- a guess: see above
    """  #123 (line in Coconut source)
    return b"." not in domain or bool(_SHARED.fullmatch(foldCase(domain)))  #124 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPublicSuffix)  #119 (line in Coconut source)


if TYPE_CHECKING:  #127 (line in Coconut source)
    def isPotentiallyTrustworthyOrigin(secure: bool, host: bytes) -> bool:  #127 (line in Coconut source)
        """
    isPotentiallyTrustworthyOrigin :: Bool -> ByteString -> Bool
    -- whether secure cookies can be sent there: given whether it's by HTTPS,
    --  and otherwise only to this computer
    """  #127 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    @_coconut_match_params('1 secure, host', {"secure": 'bool', "host": 'bytes', "return": 'bool'})  #127 (line in Coconut source)
    def isPotentiallyTrustworthyOrigin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #127 (line in Coconut source)
        """
    isPotentiallyTrustworthyOrigin :: Bool -> ByteString -> Bool
    -- whether secure cookies can be sent there: given whether it's by HTTPS,
    --  and otherwise only to this computer
    """  #127 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #127 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #127 (line in Coconut source)

        if TYPE_CHECKING:  #127 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #127 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #127 (line in Coconut source)
        if not _coconut_match_check_0:  #134 (line in Coconut source)
            if _coconut_match_args_len == 2:  #134 (line in Coconut source)
                if _coconut_match_args[0] is True:  #134 (line in Coconut source)
                    if not _coconut_match_kwargs:  #134 (line in Coconut source)
                        _coconut_match_check_0 = True  #134 (line in Coconut source)
            if _coconut_match_check_0:  #134 (line in Coconut source)

                return True  #134 (line in Coconut source)

        if not _coconut_match_check_0:  #135 (line in Coconut source)
            if TYPE_CHECKING:  #135 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #135 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_sentinel  #135 (line in Coconut source)
                host = _coconut_sentinel  #135 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("host" in _coconut_match_kwargs)):  #135 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("host")  #135 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_0  #135 (line in Coconut source)
                if not _coconut_match_kwargs:  #135 (line in Coconut source)
                    _coconut_match_check_0 = True  #135 (line in Coconut source)
            if _coconut_match_check_0:  #135 (line in Coconut source)
                host = _coconut_match_set_name_host  #135 (line in Coconut source)

                return _is_loopback(host.strip(b"[]").decode("latin-1")) or bool(  #135 (line in Coconut source)
                    re.fullmatch(br"(?:.*\.)?localhost\.?", host))  #136 (line in Coconut source)



        if _coconut_match_check_0 is False:  #127 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isPotentiallyTrustworthyOrigin:', _coconut_match_args)  #127 (line in Coconut source)




def _is_loopback(host: str) -> bool:  #140 (line in Coconut source)
    try:  #141 (line in Coconut source)
        return _ipaddress.ip_address(host).is_loopback  #142 (line in Coconut source)
    except ValueError:  #143 (line in Coconut source)
        return False  #144 (line in Coconut source)


# Sending:

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_loopback)  #140 (line in Coconut source)


def _is_for(req: Request, is_http_api: bool, cookie: Cookie) -> bool:  #149 (line in Coconut source)
    return ((foldCase(req.host) == foldCase(cookie.cookie_domain) if cookie.cookie_host_only  #151 (line in Coconut source)
            else domainMatches(req.host, cookie.cookie_domain)  #152 (line in Coconut source)
        ) and pathMatches(req.path, cookie.cookie_path)  #153 (line in Coconut source)
        and (not cookie.cookie_secure_only or isPotentiallyTrustworthyOrigin(req.secure, req.host))  #154 (line in Coconut source)
        and (not cookie.cookie_http_only or is_http_api))  #155 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_for)  #149 (line in Coconut source)


def computeCookieString(req: Request, jar: CookieJar, now: UTCTime, is_http_api: bool) -> (_coconut.typing.Tuple[bytes, CookieJar]):  #159 (line in Coconut source)
    """
    computeCookieString :: Request -> CookieJar -> UTCTime -> Bool -> (ByteString, CookieJar)
    -- the Cookie header to send, and the jar, with when they were last used
    """  #163 (line in Coconut source)
    _coconut_where_sent_0 = sorted((cookie for cookie in jar.expose if _is_for(req, is_http_api, cookie)), key=_sending_order)  #165 (line in Coconut source)
    _coconut_where_used_0 = [  #166 (line in Coconut source)
        cookie._replace(cookie_last_access_time=now) if _is_for(req, is_http_api, cookie) else cookie  #167 (line in Coconut source)
        for cookie in jar.expose]  #168 (line in Coconut source)


    return (renderCookiesBS([(cookie.cookie_name, cookie.cookie_value) for cookie in _coconut_where_sent_0]), CookieJar(_coconut_where_used_0))  #164 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeCookieString)  #159 (line in Coconut source)


def insertCookiesIntoRequest(req: Request, jar: CookieJar, now: UTCTime) -> (_coconut.typing.Tuple[Request, CookieJar]):  #172 (line in Coconut source)
    """
    insertCookiesIntoRequest :: Request -> CookieJar -> UTCTime -> (Request, CookieJar)
    """  #175 (line in Coconut source)
    _coconut_where_header_0, _coconut_where_used_1 = computeCookieString(req, jar, now, True)  #177 (line in Coconut source)
    _coconut_where_others_0 = [(name, value) for name, value in req.requestHeaders if name != hCookie]  #178 (line in Coconut source)


# Receiving:

    return (req._replace(requestHeaders=[(hCookie, _coconut_where_header_0), *_coconut_where_others_0]) if _coconut_where_header_0 else req, _coconut_where_used_1)  #176 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertCookiesIntoRequest)  #172 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #183 (line in Coconut source)

def updateCookieJar(res: Response[_coconut_typevar_B_0], req: Request, now: UTCTime, jar: CookieJar) -> (_coconut.typing.Tuple[CookieJar, Response[_coconut_typevar_B_0]]):  #183 (line in Coconut source)
    """
    updateCookieJar :: Response a -> Request -> UTCTime -> CookieJar -> (CookieJar, Response a)
    -- with the cookies that the response sets, whose headers are taken out
    """  #187 (line in Coconut source)
    _coconut_where_set_cookies_0 = [parseSetCookie(value) for name, value in res.responseHeaders if name == hSetCookie]  #189 (line in Coconut source)
    _coconut_where_others_1 = [(name, value) for name, value in res.responseHeaders if name != hSetCookie]  #190 (line in Coconut source)
    @_coconut_tco  #191 (line in Coconut source)
    def _coconut_where_receive_0(so_far: CookieJar, set_cookie: SetCookie) -> CookieJar:  #191 (line in Coconut source)
        return _coconut_tail_call_of(receiveSetCookie)(set_cookie, req, now, True, so_far)  #192 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_receive_0, None, {"CookieJar": lambda: CookieJar, "SetCookie": lambda: SetCookie})  #191 (line in Coconut source)


    return (reduce(_coconut_where_receive_0, _coconut_where_set_cookies_0, jar), res._replace(responseHeaders=_coconut_where_others_1))  #188 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateCookieJar)  #183 (line in Coconut source)


@_coconut_tco  #195 (line in Coconut source)
def receiveSetCookie(set_cookie: SetCookie, req: Request, now: UTCTime, is_http_api: bool, jar: CookieJar) -> CookieJar:  #195 (line in Coconut source)
    """
    receiveSetCookie :: SetCookie -> Request -> UTCTime -> Bool -> CookieJar -> CookieJar
    -- the same jar if the cookie isn't one that the server can set
    """  #199 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(jar, _coconut_complex_partial(insertCheckedCookie, {1: jar, 2: is_http_api}, 3, ()), generateCookie(set_cookie, req, now, is_http_api))  #200 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveSetCookie)  #195 (line in Coconut source)


@_coconut_tco  #203 (line in Coconut source)
def insertCheckedCookie(cookie: Cookie, jar: CookieJar, is_http_api: bool) -> CookieJar:  #203 (line in Coconut source)
    """
    insertCheckedCookie :: Cookie -> CookieJar -> Bool -> CookieJar
    -- in place of any that it's equivCookie to
    """  #207 (line in Coconut source)
    _coconut_case_match_to_0 = removeExistingCookieFromCookieJar(cookie, jar)  #208 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #209 (line in Coconut source)
    if TYPE_CHECKING:  #209 (line in Coconut source)
        _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #209 (line in Coconut source)
        _coconut_match_set_name_old = _coconut_sentinel  #209 (line in Coconut source)
        old = _coconut_sentinel  #209 (line in Coconut source)
    if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #209 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_case_match_to_0[0]  #209 (line in Coconut source)
        if _coconut.isinstance(_coconut_match_temp_1, Just):  #209 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_match_fields(_coconut_match_temp_1, Just, 'Just', 1)  #209 (line in Coconut source)
            if _coconut_match_temp_2 is not None:  #209 (line in Coconut source)
                _coconut_match_set_name_old = _coconut_match_temp_2[0]  #209 (line in Coconut source)
                _coconut_case_match_check_0 = True  #209 (line in Coconut source)
    if _coconut_case_match_check_0:  #209 (line in Coconut source)
        old = _coconut_match_set_name_old  #209 (line in Coconut source)
    if _coconut_case_match_check_0 and not (old.cookie_http_only and not is_http_api):  #209 (line in Coconut source)
        _coconut_case_match_check_0 = False  #209 (line in Coconut source)
    if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #209 (line in Coconut source)
        _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(old), _) if old.cookie_http_only and not is_http_api = jar\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #209 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #209 (line in Coconut source)
        if TYPE_CHECKING:  #209 (line in Coconut source)
            assert old.cookie_http_only and not is_http_api  #209 (line in Coconut source)
        return jar  #209 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #210 (line in Coconut source)
        if TYPE_CHECKING:  #210 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #210 (line in Coconut source)
            _coconut_match_set_name_old = _coconut_sentinel  #210 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #210 (line in Coconut source)
            old = _coconut_sentinel  #210 (line in Coconut source)
            rest = _coconut_sentinel  #210 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #210 (line in Coconut source)
            _coconut_match_temp_3 = _coconut_case_match_to_0[0]  #210 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #210 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_3, Just):  #210 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1)  #210 (line in Coconut source)
                if _coconut_match_temp_4 is not None:  #210 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_temp_4[0]  #210 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #210 (line in Coconut source)
        if _coconut_case_match_check_0:  #210 (line in Coconut source)
            old = _coconut_match_set_name_old  #210 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #210 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #210 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(old), rest) = insertIntoCookieJar(cookie._replace(cookie_creation_time=old.cookie_creation_time), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #210 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #210 (line in Coconut source)
            return _coconut_tail_call_of(insertIntoCookieJar)(cookie._replace(cookie_creation_time=old.cookie_creation_time), rest)  #210 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #211 (line in Coconut source)
        if TYPE_CHECKING:  #211 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #211 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_sentinel  #211 (line in Coconut source)
            rest = _coconut_sentinel  #211 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #211 (line in Coconut source)
            _coconut_match_temp_5 = _coconut_case_match_to_0[0]  #211 (line in Coconut source)
            _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #211 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_5, Nothing):  #211 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  #211 (line in Coconut source)
                if _coconut_match_temp_6 is not None:  #211 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #211 (line in Coconut source)
        if _coconut_case_match_check_0:  #211 (line in Coconut source)
            rest = _coconut_match_set_name_rest  #211 (line in Coconut source)
        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #211 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), rest) = insertIntoCookieJar(cookie, rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #211 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #211 (line in Coconut source)
            return _coconut_tail_call_of(insertIntoCookieJar)(cookie, rest)  #211 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #208 (line in Coconut source)
        if TYPE_CHECKING:  #208 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #208 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #208 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #208 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, Just) or _coconut.isinstance(_coconut_exhaustiveness_field_0, Nothing):  #208 (line in Coconut source)
                    _coconut.match_already_handled()  #208 (line in Coconut source)
                else:  #208 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #208 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #208 (line in Coconut source)
            else:  #208 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #208 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #208 (line in Coconut source)

    raise _coconut_MatchError('match removeExistingCookieFromCookieJar(cookie, jar):', _coconut_case_match_to_0)  #208 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertCheckedCookie)  #203 (line in Coconut source)


if TYPE_CHECKING:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    def _cookie_domain(host: bytes, domain: bytes) -> Maybe[(_coconut.typing.Tuple[bytes, bool])]:  #214 (line in Coconut source)
        """The domain of a cookie, and whether it's only for that host, given the Domain it was set with."""  #214 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #214 (line in Coconut source)
else:  #214 (line in Coconut source)
    @_coconut_tco  #214 (line in Coconut source)
    @_coconut_match_params('0 host, domain', {"host": 'bytes', "domain": 'bytes', "return": 'Maybe[(_coconut.typing.Tuple[bytes, bool])]'})  #215 (line in Coconut source)
    def _cookie_domain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #214 (line in Coconut source)
        """The domain of a cookie, and whether it's only for that host, given the Domain it was set with."""  #214 (line in Coconut source)
        def _coconut_mock_0(*_coconut_match_args, **_coconut_match_kwargs):  # type: (...) -> _coconut.typing.Any  #214 (line in Coconut source)
            return (_coconut_match_args, _coconut_match_kwargs,)  #214 (line in Coconut source)
        while True:  #214 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #214 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #214 (line in Coconut source)

            if TYPE_CHECKING:  #214 (line in Coconut source)
                _coconut_match_args_orig = _coconut_match_args  #214 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #214 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #214 (line in Coconut source)
            if not _coconut_match_check_1:  #217 (line in Coconut source)
                if TYPE_CHECKING:  #217 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_sentinel  #217 (line in Coconut source)
                    host = _coconut_sentinel  #217 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("host" not in _coconut_match_kwargs):  #217 (line in Coconut source)
                    if _coconut_match_args[1] == b"":  #217 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_args[0]  #217 (line in Coconut source)
                        if not _coconut_match_kwargs:  #217 (line in Coconut source)
                            _coconut_match_check_1 = True  #217 (line in Coconut source)
                if _coconut_match_check_1:  #217 (line in Coconut source)
                    host = _coconut_match_set_name_host  #217 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((host, True))  #217 (line in Coconut source)

            if not _coconut_match_check_1:  #218 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #218 (line in Coconut source)
                if TYPE_CHECKING:  #218 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #218 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_sentinel  #218 (line in Coconut source)
                    domain = _coconut_sentinel  #218 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #218 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #218 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_7  #218 (line in Coconut source)
                    if not _coconut_match_kwargs:  #218 (line in Coconut source)
                        _coconut_match_check_1 = True  #218 (line in Coconut source)
                if _coconut_match_check_1:  #218 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #218 (line in Coconut source)
                    if domain.endswith(b"."):  #218 (line in Coconut source)

                        return nothing  #218 (line in Coconut source)
                    else:  #218 (line in Coconut source)
                        _coconut_match_check_1 = False  #218 (line in Coconut source)

            if not _coconut_match_check_1:  #219 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #219 (line in Coconut source)
                if TYPE_CHECKING:  #219 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #219 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_sentinel  #219 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_sentinel  #219 (line in Coconut source)
                    host = _coconut_sentinel  #219 (line in Coconut source)
                    domain = _coconut_sentinel  #219 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #219 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #219 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #219 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_8  #219 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_9  #219 (line in Coconut source)
                    if not _coconut_match_kwargs:  #219 (line in Coconut source)
                        _coconut_match_check_1 = True  #219 (line in Coconut source)
                if _coconut_match_check_1:  #219 (line in Coconut source)
                    host = _coconut_match_set_name_host  #219 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #219 (line in Coconut source)
                    if domain.startswith(b"."):  #219 (line in Coconut source)

                        try:  #219 (line in Coconut source)
                            _coconut_tre_check_0 = _cookie_domain is _coconut_recursive_func_0  #219 (line in Coconut source)
                        except _coconut.NameError:  #219 (line in Coconut source)
                            _coconut_tre_check_0 = False  #219 (line in Coconut source)
                        if _coconut_tre_check_0:  #219 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = _coconut_mock_0(host, domain[1:])  #219 (line in Coconut source)
                            continue  #219 (line in Coconut source)
                        else:  #219 (line in Coconut source)
                            return _coconut_tail_call_of(_cookie_domain)(host, domain[1:])  #219 (line in Coconut source)

                    else:  #219 (line in Coconut source)
                        _coconut_match_check_1 = False  #219 (line in Coconut source)

            if not _coconut_match_check_1:  #220 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #220 (line in Coconut source)
                if TYPE_CHECKING:  #220 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #220 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_sentinel  #220 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_sentinel  #220 (line in Coconut source)
                    host = _coconut_sentinel  #220 (line in Coconut source)
                    domain = _coconut_sentinel  #220 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #220 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #220 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #220 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_10  #220 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_11  #220 (line in Coconut source)
                    if not _coconut_match_kwargs:  #220 (line in Coconut source)
                        _coconut_match_check_1 = True  #220 (line in Coconut source)
                if _coconut_match_check_1:  #220 (line in Coconut source)
                    host = _coconut_match_set_name_host  #220 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #220 (line in Coconut source)
                    if isPublicSuffix(domain):  #220 (line in Coconut source)

                        if domain == host:  #220 (line in Coconut source)
                            return _coconut_tail_call_of(Just)((host, True))  #220 (line in Coconut source)
                        return nothing  #220 (line in Coconut source)
                    else:  #220 (line in Coconut source)
                        _coconut_match_check_1 = False  #220 (line in Coconut source)

            if not _coconut_match_check_1:  #221 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #221 (line in Coconut source)
                if TYPE_CHECKING:  #221 (line in Coconut source)
                    _coconut_match_args = _coconut_match_args_orig  #221 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_sentinel  #221 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_sentinel  #221 (line in Coconut source)
                    host = _coconut_sentinel  #221 (line in Coconut source)
                    domain = _coconut_sentinel  #221 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #221 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #221 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #221 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_12  #221 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_13  #221 (line in Coconut source)
                    if not _coconut_match_kwargs:  #221 (line in Coconut source)
                        _coconut_match_check_1 = True  #221 (line in Coconut source)
                if _coconut_match_check_1:  #221 (line in Coconut source)
                    host = _coconut_match_set_name_host  #221 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #221 (line in Coconut source)

                    if domainMatches(host, domain):  #221 (line in Coconut source)
                        return _coconut_tail_call_of(Just)((domain, False))  #221 (line in Coconut source)
                    return nothing  #221 (line in Coconut source)



            if _coconut_match_check_1 is False:  #214 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _cookie_domain:', _coconut_match_args)  #214 (line in Coconut source)
            return None  #214 (line in Coconut source)

    _coconut_recursive_func_0 = _cookie_domain  #214 (line in Coconut source)



if TYPE_CHECKING:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    def _expiry(expires: Maybe[UTCTime], max_age: Maybe[DiffTime], now: UTCTime) -> UTCTime:  #224 (line in Coconut source)

        return _coconut.typing.cast(_coconut.typing.Any, ...)  #224 (line in Coconut source)
    def _coconut_case_def_exhaustiveness_check_0_0(expires: Maybe[UTCTime], max_age: Maybe[DiffTime], now: UTCTime) -> None:  #224 (line in Coconut source)
        if _coconut.isinstance(max_age, Just):  #224 (line in Coconut source)
            pass  #224 (line in Coconut source)
        elif _coconut.isinstance(max_age, Nothing):  #224 (line in Coconut source)
            _coconut.match_unhandled(max_age)  #224 (line in Coconut source)
            if _coconut.isinstance(expires, Just) or _coconut.isinstance(expires, Nothing):  #224 (line in Coconut source)
                pass  #224 (line in Coconut source)
            else:  #224 (line in Coconut source)
                _coconut.match_must_be_total(expires)  #224 (line in Coconut source)
        else:  #224 (line in Coconut source)
            _coconut.match_must_be_total(max_age)  #224 (line in Coconut source)

else:  #224 (line in Coconut source)
    @_coconut_tco  #224 (line in Coconut source)
    @_coconut_match_params('2 expires, max_age, now', {"expires": 'Maybe[UTCTime]', "max_age": 'Maybe[DiffTime]', "now": 'UTCTime', "return": 'UTCTime'})  #225 (line in Coconut source)
    def _expiry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #224 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #224 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #224 (line in Coconut source)

        if TYPE_CHECKING:  #224 (line in Coconut source)
            _coconut_match_args_orig = _coconut_match_args  #224 (line in Coconut source)
        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #224 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #224 (line in Coconut source)
        if not _coconut_match_check_2:  #226 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #226 (line in Coconut source)
            if TYPE_CHECKING:  #226 (line in Coconut source)
                _coconut_match_set_name_age = _coconut_sentinel  #226 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #226 (line in Coconut source)
                age = _coconut_sentinel  #226 (line in Coconut source)
                now = _coconut_sentinel  #226 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #226 (line in Coconut source)
                _coconut_match_temp_14 = _coconut_match_args[1]  #226 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #226 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_14, Just):  #226 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_fields(_coconut_match_temp_14, Just, 'Just', 1)  #226 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_15  #226 (line in Coconut source)
                    if _coconut_match_temp_16 is not None:  #226 (line in Coconut source)
                        _coconut_match_set_name_age = _coconut_match_temp_16[0]  #226 (line in Coconut source)
                        if not _coconut_match_kwargs:  #226 (line in Coconut source)
                            _coconut_match_check_2 = True  #226 (line in Coconut source)
            if _coconut_match_check_2:  #226 (line in Coconut source)
                age = _coconut_match_set_name_age  #226 (line in Coconut source)
                now = _coconut_match_set_name_now  #226 (line in Coconut source)

                return _coconut_tail_call_of(addUTCTime)(age.seconds(), now)  #226 (line in Coconut source)

        if not _coconut_match_check_2:  #227 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #227 (line in Coconut source)
            if TYPE_CHECKING:  #227 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #227 (line in Coconut source)
                _coconut_match_set_name_t = _coconut_sentinel  #227 (line in Coconut source)
                t = _coconut_sentinel  #227 (line in Coconut source)
            if _coconut_match_args_len == 3:  #227 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[0]  #227 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[1]  #227 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_17, Just)) and (_coconut.isinstance(_coconut_match_temp_18, Nothing)):  #227 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_fields(_coconut_match_temp_17, Just, 'Just', 1)  #227 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Nothing, 'Nothing', 0)  #227 (line in Coconut source)
                    if (_coconut_match_temp_19 is not None) and (_coconut_match_temp_20 is not None):  #227 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_19[0]  #227 (line in Coconut source)
                        if not _coconut_match_kwargs:  #227 (line in Coconut source)
                            _coconut_match_check_2 = True  #227 (line in Coconut source)
            if _coconut_match_check_2:  #227 (line in Coconut source)
                t = _coconut_match_set_name_t  #227 (line in Coconut source)
# (a thousand years from now)
                return t  #227 (line in Coconut source)


        if not _coconut_match_check_2:  #229 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #229 (line in Coconut source)
            if TYPE_CHECKING:  #229 (line in Coconut source)
                _coconut_match_args = _coconut_match_args_orig  #229 (line in Coconut source)
                _coconut_match_set_name_now = _coconut_sentinel  #229 (line in Coconut source)
                now = _coconut_sentinel  #229 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #229 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #229 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #229 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #229 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, Nothing)) and (_coconut.isinstance(_coconut_match_temp_22, Nothing)):  #229 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  #229 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0)  #229 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_23  #229 (line in Coconut source)
                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #229 (line in Coconut source)
                        if not _coconut_match_kwargs:  #229 (line in Coconut source)
                            _coconut_match_check_2 = True  #229 (line in Coconut source)
            if _coconut_match_check_2:  #229 (line in Coconut source)
                now = _coconut_match_set_name_now  #229 (line in Coconut source)

                return _coconut_tail_call_of(UTCTime)(addDays(365000, now.utctDay), secondsToDiffTime(0))  #229 (line in Coconut source)



        if _coconut_match_check_2 is False:  #224 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expiry:', _coconut_match_args)  #224 (line in Coconut source)




@_coconut_tco  #232 (line in Coconut source)
def generateCookie(set_cookie: SetCookie, req: Request, now: UTCTime, is_http_api: bool) -> Maybe[Cookie]:  #232 (line in Coconut source)
    """
    generateCookie :: SetCookie -> Request -> UTCTime -> Bool -> Maybe Cookie
    """  #235 (line in Coconut source)
    _coconut_where_domain_0 = _cookie_domain(req.host, maybe(b"", ident, set_cookie.setCookieDomain))  #237 (line in Coconut source)
    @_coconut_tco  #238 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0', {}, closure={"Cookie": lambda: Cookie})  #238 (line in Coconut source)
    def _coconut_where_make_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any) -> Cookie:  # pyright: ignore[reportRedeclaration]  #238 (line in Coconut source)
        _coconut_match_check_3 = False  #238 (line in Coconut source)
        if TYPE_CHECKING:  #238 (line in Coconut source)
            _coconut_match_set_name_cookie_domain = _coconut_sentinel  #238 (line in Coconut source)
            _coconut_match_set_name_host_only = _coconut_sentinel  #238 (line in Coconut source)
            cookie_domain = _coconut_sentinel  #238 (line in Coconut source)
            host_only = _coconut_sentinel  #238 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #238 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #238 (line in Coconut source)
        if _coconut_match_args_len == 1:  #238 (line in Coconut source)
            _coconut_match_temp_26 = _coconut_match_args[0]  #238 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_26) == 2):  #238 (line in Coconut source)
                _coconut_match_set_name_cookie_domain = _coconut_match_temp_26[0]  #238 (line in Coconut source)
                _coconut_match_set_name_host_only = _coconut_match_temp_26[1]  #238 (line in Coconut source)
                if not _coconut_match_kwargs:  #238 (line in Coconut source)
                    _coconut_match_check_3 = True  #238 (line in Coconut source)
        if _coconut_match_check_3:  #238 (line in Coconut source)
            cookie_domain = _coconut_match_set_name_cookie_domain  #238 (line in Coconut source)
            host_only = _coconut_match_set_name_host_only  #238 (line in Coconut source)
        if _coconut_match_check_3 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #238 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def make((cookie_domain, host_only)) -> Cookie = Cookie(\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #238 (line in Coconut source)
        if _coconut_match_check_3 is False:  #238 (line in Coconut source)
            raise _coconut_FunctionMatchError('def make((cookie_domain, host_only)) -> Cookie = Cookie(', _coconut_match_args)  #238 (line in Coconut source)

        return _coconut_tail_call_of(Cookie)(  #238 (line in Coconut source)
            cookie_name=set_cookie.setCookieName,  #239 (line in Coconut source)
            cookie_value=set_cookie.setCookieValue,  #240 (line in Coconut source)
            cookie_expiry_time=_expiry(set_cookie.setCookieExpires, set_cookie.setCookieMaxAge, now),  #241 (line in Coconut source)
            cookie_domain=cookie_domain,  #242 (line in Coconut source)
            cookie_path=maybe(defaultPath(req), ident, set_cookie.setCookiePath),  #243 (line in Coconut source)
            cookie_creation_time=now,  #244 (line in Coconut source)
            cookie_last_access_time=now,  #245 (line in Coconut source)
            cookie_persistent=isJust(set_cookie.setCookieExpires) or isJust(set_cookie.setCookieMaxAge),  #246 (line in Coconut source)
            cookie_host_only=host_only,  #247 (line in Coconut source)
            cookie_secure_only=set_cookie.setCookieSecure,  #248 (line in Coconut source)
            cookie_http_only=set_cookie.setCookieHttpOnly)  #249 (line in Coconut source)


    if TYPE_CHECKING:  #238 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_make_0)  # type: ignore  #238 (line in Coconut source)
        def _coconut_where_make_0(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #238 (line in Coconut source)


    if set_cookie.setCookieHttpOnly and not is_http_api:  #236 (line in Coconut source)
        return nothing  #236 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_where_make_0, _coconut_where_domain_0)  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateCookie)  #232 (line in Coconut source)


__all__ = [  #253 (line in Coconut source)
    "createCookieJar",  #254 (line in Coconut source)
    "destroyCookieJar",  #255 (line in Coconut source)
    "compareCookies",  #256 (line in Coconut source)
    "insertIntoCookieJar",  #257 (line in Coconut source)
    "removeExistingCookieFromCookieJar",  #258 (line in Coconut source)
    "evictExpiredCookies",  #259 (line in Coconut source)
    "isIpAddress",  #260 (line in Coconut source)
    "domainMatches",  #261 (line in Coconut source)
    "pathMatches",  #262 (line in Coconut source)
    "defaultPath",  #263 (line in Coconut source)
    "isPublicSuffix",  #264 (line in Coconut source)
    "isPotentiallyTrustworthyOrigin",  #265 (line in Coconut source)
    "computeCookieString",  #266 (line in Coconut source)
    "insertCookiesIntoRequest",  #267 (line in Coconut source)
    "updateCookieJar",  #268 (line in Coconut source)
    "receiveSetCookie",  #269 (line in Coconut source)
    "insertCheckedCookie",  #270 (line in Coconut source)
    "generateCookie"]  #271 (line in Coconut source)
