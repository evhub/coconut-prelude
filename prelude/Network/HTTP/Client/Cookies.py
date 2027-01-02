#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x9708fc8b

# Compiled with Coconut version 3.4.0-post_dev144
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
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev144', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-3])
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
from prelude.Network.HTTP.Types.Header import hCookie  #28 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hSetCookie  #28 (line in Coconut source)
from prelude.Web.Cookie import SetCookie  #29 (line in Coconut source)
from prelude.Web.Cookie import parseSetCookie  #29 (line in Coconut source)
from prelude.Web.Cookie import renderCookiesBS  #29 (line in Coconut source)


# Jars:


@_coconut_tco  #35 (line in Coconut source)
def createCookieJar(cookies: _coconut.typing.Sequence[Cookie]) -> CookieJar:  #35 (line in Coconut source)
    """
    createCookieJar :: [Cookie] -> CookieJar
    """  #38 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)(cookies)  #39 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(createCookieJar)  #35 (line in Coconut source)


def destroyCookieJar(jar: CookieJar) -> _coconut.typing.Sequence[Cookie]:  #42 (line in Coconut source)
    """
    destroyCookieJar :: CookieJar -> [Cookie]
    """  #45 (line in Coconut source)
    return jar.expose  #46 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(destroyCookieJar)  #42 (line in Coconut source)


def compareCookies(x: Cookie, y: Cookie) -> Ordering:  #49 (line in Coconut source)
    """
    compareCookies :: Cookie -> Cookie -> Ordering
    -- the order to send them in: longer paths first, and then older cookies
    """  #53 (line in Coconut source)
    return lt if _sending_order(x) <= _sending_order(y) else gt  #54 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(compareCookies)  #49 (line in Coconut source)


def _sending_order(cookie: Cookie) -> (_coconut.typing.Tuple[int, UTCTime]):  #57 (line in Coconut source)
    return (-len(cookie.cookie_path), cookie.cookie_creation_time)  #58 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sending_order)  #57 (line in Coconut source)


@_coconut_tco  #62 (line in Coconut source)
def insertIntoCookieJar(cookie: Cookie, jar: CookieJar) -> CookieJar:  #62 (line in Coconut source)
    """
    insertIntoCookieJar :: Cookie -> CookieJar -> CookieJar
    -- without looking for one that it replaces
    """  #66 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)([cookie, *jar.expose])  #67 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertIntoCookieJar)  #62 (line in Coconut source)


def removeExistingCookieFromCookieJar(  #70 (line in Coconut source)
    cookie: Cookie,  #71 (line in Coconut source)
    jar: CookieJar) -> (  #72 (line in Coconut source)
    _coconut.typing.Tuple[Maybe[Cookie], CookieJar]):  #73 (line in Coconut source)
    """
    removeExistingCookieFromCookieJar :: Cookie -> CookieJar -> (Maybe Cookie, CookieJar)
    -- the one that's equivCookie, if there is one, and the rest
    """  #77 (line in Coconut source)
    _coconut_where_found_0 = [other for other in jar.expose if (equivCookie)(other, cookie)]  #82 (line in Coconut source)


    return (  #78 (line in Coconut source)
        Just(_coconut_where_found_0[0]) if _coconut_where_found_0 else nothing,  #79 (line in Coconut source)
        CookieJar([other for other in jar.expose if not (equivCookie)(other, cookie)]))  #80 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(removeExistingCookieFromCookieJar)  #70 (line in Coconut source)


@_coconut_tco  #85 (line in Coconut source)
def evictExpiredCookies(jar: CookieJar, now: UTCTime) -> CookieJar:  #85 (line in Coconut source)
    """
    evictExpiredCookies :: CookieJar -> UTCTime -> CookieJar
    """  #88 (line in Coconut source)
    return _coconut_tail_call_of(CookieJar)([cookie for cookie in jar.expose if cookie.cookie_expiry_time >= now])  #89 (line in Coconut source)


# What cookies are for:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(evictExpiredCookies)  #85 (line in Coconut source)


def isIpAddress(host: bytes) -> bool:  #95 (line in Coconut source)
    """
    isIpAddress :: ByteString -> Bool
    -- an IPv4 one
    """  #99 (line in Coconut source)
    _coconut_where_parts_0 = host.split(b".")  #101 (line in Coconut source)


    return len(_coconut_where_parts_0) == 4 and all((part.isdigit() and int(part) < 256 for part in _coconut_where_parts_0))  #100 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(isIpAddress)  #95 (line in Coconut source)


def domainMatches(host: bytes, domain: bytes) -> bool:  #104 (line in Coconut source)
    """
    domainMatches :: ByteString -> ByteString -> Bool
    -- whether host is the cookie's domain, or in it
    """  #108 (line in Coconut source)
    _coconut_where_folded_host_0, _coconut_where_folded_domain_0 = foldCase(host), foldCase(domain)  #112 (line in Coconut source)


    return _coconut_where_folded_host_0 == _coconut_where_folded_domain_0 or (  #109 (line in Coconut source)
        _coconut_where_folded_host_0.endswith(b"." + _coconut_where_folded_domain_0) and not isIpAddress(host))  #110 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(domainMatches)  #104 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def pathMatches(path: bytes, cookie_path: bytes) -> bool:  #115 (line in Coconut source)
    """
    pathMatches :: ByteString -> ByteString -> Bool
    -- whether path is the cookie's, or below it
    """  #119 (line in Coconut source)
    _coconut_where_whole_0 = path if path.startswith(b"/") else b"/" + path  #123 (line in Coconut source)


    if TYPE_CHECKING:  #120 (line in Coconut source)
        return _coconut_where_whole_0 == cookie_path or _coconut_where_whole_0.startswith(  #120 (line in Coconut source)
            cookie_path if cookie_path.endswith(b"/") else cookie_path + b"/")  #121 (line in Coconut source)
    else:  #120 (line in Coconut source)
        _coconut_tail_operand_0 = _coconut_where_whole_0 == cookie_path  #120 (line in Coconut source)
        if _coconut_tail_operand_0:  #120 (line in Coconut source)
            return _coconut_tail_operand_0  #120 (line in Coconut source)
        return _coconut_tail_call_of(_coconut_where_whole_0.startswith)(  #120 (line in Coconut source)
            cookie_path if cookie_path.endswith(b"/") else cookie_path + b"/")  #121 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(pathMatches)  #115 (line in Coconut source)


def defaultPath(req: Request) -> bytes:  #126 (line in Coconut source)
    """
    defaultPath :: Request -> ByteString
    -- of a cookie that doesn't say: the request's path, up to its last /
    """  #130 (line in Coconut source)
    return (req.path.rpartition(b"/")[0] if req.path.startswith(b"/") else b"") or b"/"  #131 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(defaultPath)  #126 (line in Coconut source)


_SHARED = re.compile(br"(?:ac|co|com|edu|gob|gov|gouv|mil|net|nom|or|org)\.[a-z]{2}")  #134 (line in Coconut source)


def isPublicSuffix(domain: bytes) -> bool:  #137 (line in Coconut source)
    """
    isPublicSuffix :: ByteString -> Bool
    -- a guess: see above
    """  #141 (line in Coconut source)
    return b"." not in domain or bool(_SHARED.fullmatch(foldCase(domain)))  #142 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isPublicSuffix)  #137 (line in Coconut source)


if TYPE_CHECKING:  #145 (line in Coconut source)
    def isPotentiallyTrustworthyOrigin(secure: bool, host: bytes) -> bool:  #145 (line in Coconut source)
        """
    isPotentiallyTrustworthyOrigin :: Bool -> ByteString -> Bool
    -- whether secure cookies can be sent there: given whether it's by HTTPS,
    --  and otherwise only to this computer
    """  #145 (line in Coconut source)

        if _coconut.isinstance(secure, _coconut.bool) and secure is True:  #152 (line in Coconut source)
            return True  #152 (line in Coconut source)
        return _is_loopback(host.strip(b"[]").decode("latin-1")) or bool(  #153 (line in Coconut source)
            re.fullmatch(br"(?:.*\.)?localhost\.?", host))  #154 (line in Coconut source)


else:  #145 (line in Coconut source)
    @_coconut_match_params('1 secure, host', {"secure": 'bool', "host": 'bytes', "return": 'bool'})  #145 (line in Coconut source)
    def isPotentiallyTrustworthyOrigin(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #145 (line in Coconut source)
        """
    isPotentiallyTrustworthyOrigin :: Bool -> ByteString -> Bool
    -- whether secure cookies can be sent there: given whether it's by HTTPS,
    --  and otherwise only to this computer
    """  #145 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #145 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #145 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #145 (line in Coconut source)
        if not _coconut_match_check_0:  #152 (line in Coconut source)
            if _coconut_match_args_len == 2:  #152 (line in Coconut source)
                if _coconut_match_args[0] is True:  #152 (line in Coconut source)
                    if not _coconut_match_kwargs:  #152 (line in Coconut source)
                        _coconut_match_check_0 = True  #152 (line in Coconut source)
            if _coconut_match_check_0:  #152 (line in Coconut source)

                return True  #152 (line in Coconut source)

        if not _coconut_match_check_0:  #153 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("host" in _coconut_match_kwargs)):  #153 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("host")  #153 (line in Coconut source)
                _coconut_match_set_name_host = _coconut_match_temp_0  #153 (line in Coconut source)
                if not _coconut_match_kwargs:  #153 (line in Coconut source)
                    _coconut_match_check_0 = True  #153 (line in Coconut source)
            if _coconut_match_check_0:  #153 (line in Coconut source)
                host = _coconut_match_set_name_host  #153 (line in Coconut source)

                return _is_loopback(host.strip(b"[]").decode("latin-1")) or bool(  #153 (line in Coconut source)
                    re.fullmatch(br"(?:.*\.)?localhost\.?", host))  #154 (line in Coconut source)



        if _coconut_match_check_0 is False:  #145 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def isPotentiallyTrustworthyOrigin', _coconut_match_args, _coconut_match_kwargs)  #145 (line in Coconut source)




def _is_loopback(host: str) -> bool:  #158 (line in Coconut source)
    try:  #159 (line in Coconut source)
        return _ipaddress.ip_address(host).is_loopback  #160 (line in Coconut source)
    except ValueError:  #161 (line in Coconut source)
        return False  #162 (line in Coconut source)


# Sending:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_loopback)  #158 (line in Coconut source)


def _is_for(req: Request, is_http_api: bool, cookie: Cookie) -> bool:  #168 (line in Coconut source)
    return ((foldCase(req.host) == foldCase(cookie.cookie_domain) if cookie.cookie_host_only  #170 (line in Coconut source)
            else domainMatches(req.host, cookie.cookie_domain)  #171 (line in Coconut source)
        ) and pathMatches(req.path, cookie.cookie_path)  #172 (line in Coconut source)
        and (  #173 (line in Coconut source)
            not cookie.cookie_secure_only  #174 (line in Coconut source)
            or isPotentiallyTrustworthyOrigin(req.secure, req.host))  #175 (line in Coconut source)
        and (not cookie.cookie_http_only or is_http_api))  #177 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_is_for)  #168 (line in Coconut source)


def computeCookieString(  #181 (line in Coconut source)
    req: Request,  #182 (line in Coconut source)
    jar: CookieJar,  #183 (line in Coconut source)
    now: UTCTime,  #184 (line in Coconut source)
    is_http_api: bool) -> (  #185 (line in Coconut source)
    _coconut.typing.Tuple[bytes, CookieJar]):  #186 (line in Coconut source)
    """
    computeCookieString :: Request -> CookieJar -> UTCTime -> Bool -> (ByteString, CookieJar)
    -- the Cookie header to send, and the jar, with when they were last used
    """  #190 (line in Coconut source)
    _coconut_where_sent_0 = sorted(  #195 (line in Coconut source)
        (cookie for cookie in jar.expose if _is_for(req, is_http_api, cookie)),  #196 (line in Coconut source)
        key=_sending_order)  #197 (line in Coconut source)
    _coconut_where_used_0 = [  #199 (line in Coconut source)
        cookie._replace(cookie_last_access_time=now) if _is_for(  #200 (line in Coconut source)
            req, is_http_api, cookie  #201 (line in Coconut source)
        ) else cookie  #202 (line in Coconut source)
        for cookie in jar.expose]  #203 (line in Coconut source)


    return (  #191 (line in Coconut source)
        renderCookiesBS([(cookie.cookie_name, cookie.cookie_value) for cookie in _coconut_where_sent_0]),  #192 (line in Coconut source)
        CookieJar(_coconut_where_used_0))  #193 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(computeCookieString)  #181 (line in Coconut source)


def insertCookiesIntoRequest(  #207 (line in Coconut source)
    req: Request,  #208 (line in Coconut source)
    jar: CookieJar,  #209 (line in Coconut source)
    now: UTCTime) -> (  #210 (line in Coconut source)
    _coconut.typing.Tuple[Request, CookieJar]):  #211 (line in Coconut source)
    """
    insertCookiesIntoRequest :: Request -> CookieJar -> UTCTime -> (Request, CookieJar)
    """  #214 (line in Coconut source)
    _coconut_where_header_0, _coconut_where_used_1 = computeCookieString(req, jar, now, True)  #219 (line in Coconut source)
    _coconut_where_others_0 = [(name, value) for name, value in req.requestHeaders if name != hCookie]  #220 (line in Coconut source)


    # Receiving:


    return (  #215 (line in Coconut source)
        req._replace(requestHeaders=[(hCookie, _coconut_where_header_0), *_coconut_where_others_0]) if _coconut_where_header_0 else req, _coconut_where_used_1)  #216 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertCookiesIntoRequest)  #207 (line in Coconut source)


_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #226 (line in Coconut source)

def updateCookieJar(  #226 (line in Coconut source)
    res: Response[_coconut_typevar_B_0],  #227 (line in Coconut source)
    req: Request,  #228 (line in Coconut source)
    now: UTCTime,  #229 (line in Coconut source)
    jar: CookieJar) -> (  #230 (line in Coconut source)
    _coconut.typing.Tuple[CookieJar, Response[_coconut_typevar_B_0]]):  #231 (line in Coconut source)
    """
    updateCookieJar :: Response a -> Request -> UTCTime -> CookieJar -> (CookieJar, Response a)
    -- with the cookies that the response sets, whose headers are taken out
    """  #235 (line in Coconut source)
    _coconut_where_set_cookies_0 = [  #237 (line in Coconut source)
        parseSetCookie(value)  #238 (line in Coconut source)
        for name, value in res.responseHeaders  #239 (line in Coconut source)
        if name == hSetCookie]  #240 (line in Coconut source)
    _coconut_where_others_1 = [  #242 (line in Coconut source)
        (name, value) for name, value in res.responseHeaders if name != hSetCookie]  #243 (line in Coconut source)

    @_coconut_tco  #246 (line in Coconut source)
    def _coconut_where_receive_0(so_far: CookieJar, set_cookie: SetCookie) -> CookieJar:  #246 (line in Coconut source)
        return _coconut_tail_call_of(receiveSetCookie)(set_cookie, req, now, True, so_far)  #247 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_where_receive_0, None, lambda: {"CookieJar": lambda: CookieJar, "SetCookie": lambda: SetCookie})  #246 (line in Coconut source)


    return (reduce(_coconut_where_receive_0, _coconut_where_set_cookies_0, jar), res._replace(responseHeaders=_coconut_where_others_1))  #236 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(updateCookieJar)  #226 (line in Coconut source)


@_coconut_tco  #250 (line in Coconut source)
def receiveSetCookie(  #250 (line in Coconut source)
    set_cookie: SetCookie,  #251 (line in Coconut source)
    req: Request,  #252 (line in Coconut source)
    now: UTCTime,  #253 (line in Coconut source)
    is_http_api: bool,  #254 (line in Coconut source)
    jar: CookieJar  #255 (line in Coconut source)
    ) -> CookieJar:  #256 (line in Coconut source)
    """
    receiveSetCookie :: SetCookie -> Request -> UTCTime -> Bool -> CookieJar -> CookieJar
    -- the same jar if the cookie isn't one that the server can set
    """  #260 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(  #261 (line in Coconut source)
        jar,  #262 (line in Coconut source)
        _coconut_complex_partial(insertCheckedCookie, {1: jar, 2: is_http_api}, 3, ()),  #263 (line in Coconut source)
        generateCookie(set_cookie, req, now, is_http_api))  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(receiveSetCookie)  #250 (line in Coconut source)


@_coconut_tco  #268 (line in Coconut source)
def insertCheckedCookie(cookie: Cookie, jar: CookieJar, is_http_api: bool) -> CookieJar:  #268 (line in Coconut source)
    """
    insertCheckedCookie :: Cookie -> CookieJar -> Bool -> CookieJar
    -- in place of any that it's equivCookie to
    """  #272 (line in Coconut source)
    _coconut_case_match_to_0 = removeExistingCookieFromCookieJar(cookie, jar)  #273 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        _coconut_match_temp_1 = _coconut_sentinel  #274 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #274 (line in Coconut source)
    if not TYPE_CHECKING:  #274 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #274 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #274 (line in Coconut source)
        if TYPE_CHECKING:  #274 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #274 (line in Coconut source)
            _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #274 (line in Coconut source)
            _coconut_match_set_name_old = _coconut.unmatched  #274 (line in Coconut source)
            old = _coconut.unmatched  #274 (line in Coconut source)
        if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #274 (line in Coconut source)
            _coconut_match_temp_2 = _coconut_case_match_to_0[0]  #274 (line in Coconut source)
            if _coconut.isinstance(_coconut_match_temp_2, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #274 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_fields(_coconut_match_temp_2, Just, 'Just', 1)  # type: _coconut_matched_fields  #274 (line in Coconut source)
                if _coconut_match_temp_1 is not None:  #274 (line in Coconut source)
                    _coconut_match_set_name_old = _coconut_match_temp_1[0]  #274 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #274 (line in Coconut source)
        if _coconut_case_match_check_0:  #274 (line in Coconut source)
            old = _coconut_match_set_name_old  #274 (line in Coconut source)
        if _coconut_case_match_check_0 and not (old.cookie_http_only and not is_http_api):  #274 (line in Coconut source)
            _coconut_case_match_check_0 = False  #274 (line in Coconut source)
            if not TYPE_CHECKING:  #274 (line in Coconut source)
                _coconut_case_fact_0 = _coconut.len(_coconut_case_match_to_0) if (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0)) else -1  #274 (line in Coconut source)

        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #274 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(old), _)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #274 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #274 (line in Coconut source)
        if TYPE_CHECKING:  #274 (line in Coconut source)
            assert old.cookie_http_only and not is_http_api  #274 (line in Coconut source)
        return jar  #274 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #275 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #275 (line in Coconut source)
            if TYPE_CHECKING:  #275 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #275 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #275 (line in Coconut source)
                _coconut_match_set_name_old = _coconut.unmatched  #275 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #275 (line in Coconut source)
                old = _coconut.unmatched  #275 (line in Coconut source)
                rest = _coconut.unmatched  #275 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #275 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_case_match_to_0[0]  #275 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #275 (line in Coconut source)
                if (not TYPE_CHECKING and _coconut_match_temp_1 is _coconut_match_temp_3 or _coconut.isinstance(_coconut_match_temp_3, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #275 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_fields(_coconut_match_temp_3, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_1 is not _coconut_match_temp_3 else _coconut_match_temp_3  # type: _coconut_matched_fields  #275 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #275 (line in Coconut source)
                        _coconut_match_set_name_old = _coconut_match_temp_4[0]  #275 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #275 (line in Coconut source)
            if _coconut_case_match_check_0:  #275 (line in Coconut source)
                old = _coconut_match_set_name_old  #275 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #275 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #275 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Just(old), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #275 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #275 (line in Coconut source)
            return _coconut_tail_call_of(insertIntoCookieJar)(  #275 (line in Coconut source)
                cookie._replace(cookie_creation_time=old.cookie_creation_time), rest)  #276 (line in Coconut source)
    if _coconut_case_match_check_0 is False:  #278 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0 == 2:  #278 (line in Coconut source)
            if TYPE_CHECKING:  #278 (line in Coconut source)
                old = _coconut_sentinel  #278 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #278 (line in Coconut source)
                _coconut.must_not_be_text(_coconut.matched_text((_coconut_case_match_to_0,)))  #278 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #278 (line in Coconut source)
                rest = _coconut.unmatched  #278 (line in Coconut source)
            if ((_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_case_match_to_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_case_match_to_0) == 2):  #278 (line in Coconut source)
                _coconut_match_temp_5 = _coconut_case_match_to_0[0]  #278 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_case_match_to_0[1]  #278 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_5, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #278 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_match_temp_5, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #278 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #278 (line in Coconut source)
                        _coconut_case_match_check_0 = True  #278 (line in Coconut source)
            if _coconut_case_match_check_0:  #278 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #278 (line in Coconut source)
            if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) or _coconut.isinstance(_coconut_case_match_to_0, _coconut.list)) and _coconut.isinstance(_coconut_case_match_to_0, _coconut.str_like_types)):  #278 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case (Nothing(), rest)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #278 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #278 (line in Coconut source)
            return _coconut_tail_call_of(insertIntoCookieJar)(cookie, rest)  #278 (line in Coconut source)


    if _coconut_case_match_check_0 is False:  #273 (line in Coconut source)
        if TYPE_CHECKING:  #273 (line in Coconut source)
            _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #273 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) and _coconut.len(_coconut_case_match_to_0) == 2:  #273 (line in Coconut source)
                _coconut_exhaustiveness_field_0 = _coconut_case_match_to_0[0]  #273 (line in Coconut source)
                if _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_exhaustiveness_field_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #273 (line in Coconut source)
                    _coconut.match_already_handled()  #273 (line in Coconut source)
                else:  #273 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #273 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #273 (line in Coconut source)
            else:  #273 (line in Coconut source)
                _coconut.match_must_be_total(_coconut.tuple_leftover(_coconut_case_match_to_0, _coconut_case_match_to_0 if not _coconut.isinstance(_coconut_case_match_to_0, _coconut.tuple) else _coconut.typing.cast(_coconut.typing.NoReturn, None)))  #273 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_0)  #273 (line in Coconut source)

    raise _coconut_MatchError('match removeExistingCookieFromCookieJar(cookie, jar):', _coconut_case_match_to_0)  #273 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(insertCheckedCookie)  #268 (line in Coconut source)


if TYPE_CHECKING:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    def _cookie_domain(host: bytes, domain: bytes) -> Maybe[(_coconut.typing.Tuple[bytes, bool])]:  #281 (line in Coconut source)
        """The domain of a cookie, and whether it's only for that host, given the Domain it was set with."""  #281 (line in Coconut source)

        if _coconut.bool():  #284 (line in Coconut source)
            return Just((host, True))  #284 (line in Coconut source)
        if domain.endswith(b"."):  #285 (line in Coconut source)
            return nothing  #285 (line in Coconut source)
        if domain.startswith(b"."):  #286 (line in Coconut source)
            return _cookie_domain(host, domain[1:])  #286 (line in Coconut source)
        if isPublicSuffix(domain):  #287 (line in Coconut source)
            return (Just((host, True)) if domain == host else nothing)  #288 (line in Coconut source)
        return (  #290 (line in Coconut source)
            Just((domain, False)) if domainMatches(host, domain) else nothing)  #291 (line in Coconut source)


else:  #281 (line in Coconut source)
    @_coconut_tco  #281 (line in Coconut source)
    @_coconut_match_params('0 host, domain', {"host": 'bytes', "domain": 'bytes', "return": 'Maybe[(_coconut.typing.Tuple[bytes, bool])]'})  #281 (line in Coconut source)
    def _cookie_domain(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #281 (line in Coconut source)
        """The domain of a cookie, and whether it's only for that host, given the Domain it was set with."""  #281 (line in Coconut source)
        while True:  #281 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #281 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #281 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #281 (line in Coconut source)
            _coconut_match_kwargs_store = _coconut_match_kwargs  #281 (line in Coconut source)
            if not _coconut_match_check_1:  #284 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("host" not in _coconut_match_kwargs):  #284 (line in Coconut source)
                    if _coconut_match_args[1] == b"":  #284 (line in Coconut source)
                        _coconut_match_set_name_host = _coconut_match_args[0]  #284 (line in Coconut source)
                        if not _coconut_match_kwargs:  #284 (line in Coconut source)
                            _coconut_match_check_1 = True  #284 (line in Coconut source)
                if _coconut_match_check_1:  #284 (line in Coconut source)
                    host = _coconut_match_set_name_host  #284 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((host, True))  #284 (line in Coconut source)

            if not _coconut_match_check_1:  #285 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #285 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_7  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_1 = True  #285 (line in Coconut source)
                if _coconut_match_check_1:  #285 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #285 (line in Coconut source)
                    if domain.endswith(b"."):  #285 (line in Coconut source)

                        return nothing  #285 (line in Coconut source)
                    else:  #285 (line in Coconut source)
                        _coconut_match_check_1 = False  #285 (line in Coconut source)

            if not _coconut_match_check_1:  #286 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #286 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                    _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #286 (line in Coconut source)
                    _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #286 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_8  #286 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_9  #286 (line in Coconut source)
                    if not _coconut_match_kwargs:  #286 (line in Coconut source)
                        _coconut_match_check_1 = True  #286 (line in Coconut source)
                if _coconut_match_check_1:  #286 (line in Coconut source)
                    host = _coconut_match_set_name_host  #286 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #286 (line in Coconut source)
                    if domain.startswith(b"."):  #286 (line in Coconut source)

                        try:  #286 (line in Coconut source)
                            _coconut_tre_check_0 = _cookie_domain is _coconut_recursive_func_0  #286 (line in Coconut source)
                        except _coconut.NameError:  #286 (line in Coconut source)
                            _coconut_tre_check_0 = False  #286 (line in Coconut source)
                        if not TYPE_CHECKING and _coconut_tre_check_0:  #286 (line in Coconut source)
                            (_coconut_match_args, _coconut_match_kwargs,) = (host, domain[1:],), {}  #286 (line in Coconut source)
                            continue  #286 (line in Coconut source)
                        else:  #286 (line in Coconut source)
                            return _coconut_tail_call_of(_cookie_domain)(host, domain[1:])  #286 (line in Coconut source)

                    else:  #286 (line in Coconut source)
                        _coconut_match_check_1 = False  #286 (line in Coconut source)

            if not _coconut_match_check_1:  #287 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #287 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #287 (line in Coconut source)
                    _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #287 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #287 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_10  #287 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_11  #287 (line in Coconut source)
                    if not _coconut_match_kwargs:  #287 (line in Coconut source)
                        _coconut_match_check_1 = True  #287 (line in Coconut source)
                if _coconut_match_check_1:  #287 (line in Coconut source)
                    host = _coconut_match_set_name_host  #287 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #287 (line in Coconut source)
                    if isPublicSuffix(domain):  #287 (line in Coconut source)

                        if domain == host:  #288 (line in Coconut source)
                            return _coconut_tail_call_of(Just)((host, True))  #288 (line in Coconut source)
                        return nothing  #288 (line in Coconut source)
                    else:  #287 (line in Coconut source)
                        _coconut_match_check_1 = False  #287 (line in Coconut source)

            if not _coconut_match_check_1:  #290 (line in Coconut source)
                _coconut_match_kwargs = _coconut_match_kwargs_store  #290 (line in Coconut source)
                if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("host" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("domain" in _coconut_match_kwargs)):  #290 (line in Coconut source)
                    _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("host")  #290 (line in Coconut source)
                    _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("domain")  #290 (line in Coconut source)
                    _coconut_match_set_name_host = _coconut_match_temp_12  #290 (line in Coconut source)
                    _coconut_match_set_name_domain = _coconut_match_temp_13  #290 (line in Coconut source)
                    if not _coconut_match_kwargs:  #290 (line in Coconut source)
                        _coconut_match_check_1 = True  #290 (line in Coconut source)
                if _coconut_match_check_1:  #290 (line in Coconut source)
                    host = _coconut_match_set_name_host  #290 (line in Coconut source)
                    domain = _coconut_match_set_name_domain  #290 (line in Coconut source)

                    if domainMatches(host, domain):  #291 (line in Coconut source)
                        return _coconut_tail_call_of(Just)((domain, False))  #291 (line in Coconut source)
                    return nothing  #291 (line in Coconut source)



            if _coconut_match_check_1 is False:  #281 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def _cookie_domain', _coconut_match_args, _coconut_match_kwargs)  #281 (line in Coconut source)
            return None  #281 (line in Coconut source)

    _coconut_recursive_func_0 = _cookie_domain  #281 (line in Coconut source)



if TYPE_CHECKING:  #295 (line in Coconut source)
    @_coconut_tco  #295 (line in Coconut source)
    def _expiry(expires: Maybe[UTCTime], max_age: Maybe[DiffTime], now: UTCTime) -> UTCTime:  #295 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #295 (line in Coconut source)
            if _coconut.isinstance(max_age, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #295 (line in Coconut source)
                pass  #295 (line in Coconut source)
            elif _coconut.isinstance(max_age, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #295 (line in Coconut source)
                _coconut.match_unhandled(max_age)  #295 (line in Coconut source)
                if _coconut.isinstance(expires, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(expires, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #295 (line in Coconut source)
                    pass  #295 (line in Coconut source)
                else:  #295 (line in Coconut source)
                    _coconut.match_must_be_total(expires)  #295 (line in Coconut source)
            else:  #295 (line in Coconut source)
                _coconut.match_must_be_total(max_age)  #295 (line in Coconut source)
        _coconut_case_fields_0 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
        _coconut_case_fields_1 = _coconut_match_fields(None, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
        _coconut_case_fields_2 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #298 (line in Coconut source)
        _coconut_case_fields_3 = _coconut_match_fields(None, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
        if _coconut.isinstance(max_age, Just):  #297 (line in Coconut source)
            age = _coconut.data_fields_tuple(_coconut.fields_of(Just)(max_age))[0]  #297 (line in Coconut source)
            return addUTCTime(age.seconds(), now)  #297 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #298 (line in Coconut source)
        if _coconut.isinstance(expires, Just) and _coconut.is_instance(max_age, _coconut_case_instance_0):  #298 (line in Coconut source)
            t = _coconut.data_fields_tuple(_coconut.fields_of(Just)(expires))[0]  #298 (line in Coconut source)
            return t  #298 (line in Coconut source)
        # (a thousand years from now)
        _coconut_case_instance_1 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #300 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(Nothing, _coconut.typing.cast(Nothing, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #300 (line in Coconut source)
        if _coconut.is_instance(expires, _coconut_case_instance_1) and _coconut.is_instance(max_age, _coconut_case_instance_2):  #300 (line in Coconut source)
            return UTCTime(  #300 (line in Coconut source)
                addDays(365000, now.utctDay), secondsToDiffTime(0))  #301 (line in Coconut source)


        raise _coconut.NotImplementedError  #295 (line in Coconut source)
else:  #295 (line in Coconut source)
    @_coconut_tco  #295 (line in Coconut source)
    @_coconut_match_params('2 expires, max_age, now', {"expires": 'Maybe[UTCTime]', "max_age": 'Maybe[DiffTime]', "now": 'UTCTime', "return": 'UTCTime'})  #295 (line in Coconut source)
    def _expiry(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #295 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #295 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #295 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #295 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #295 (line in Coconut source)
        if not TYPE_CHECKING:  #295 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_sentinel  #295 (line in Coconut source)
        if not _coconut_match_check_2:  #297 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #297 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #297 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_args[1]  #297 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #297 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_15, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #297 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_fields(_coconut_match_temp_15, Just, 'Just', 1)  # type: _coconut_matched_fields  #297 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_16  #297 (line in Coconut source)
                    if _coconut_match_temp_17 is not None:  #297 (line in Coconut source)
                        _coconut_match_set_name_age = _coconut_match_temp_17[0]  #297 (line in Coconut source)
                        if not _coconut_match_kwargs:  #297 (line in Coconut source)
                            _coconut_match_check_2 = True  #297 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_17 is None:  #297 (line in Coconut source)
                        _coconut_match_check_2 = None  #297 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_15, Just, 'Just', 1, ())  #297 (line in Coconut source)
            if _coconut_match_check_2:  #297 (line in Coconut source)
                age = _coconut_match_set_name_age  #297 (line in Coconut source)
                now = _coconut_match_set_name_now  #297 (line in Coconut source)

                return _coconut_tail_call_of(addUTCTime)(age.seconds(), now)  #297 (line in Coconut source)

        if not _coconut_match_check_2:  #298 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #298 (line in Coconut source)
            if _coconut_match_args_len == 3:  #298 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #298 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1]  #298 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_18, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))) and (_coconut.isinstance(_coconut_match_temp_19, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))):  #298 (line in Coconut source)
                    _coconut_match_temp_20 = _coconut_match_fields(_coconut_match_temp_18, Just, 'Just', 1)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                    _coconut_match_temp_14 = _coconut_match_fields(_coconut_match_temp_19, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #298 (line in Coconut source)
                    if (_coconut_match_temp_20 is not None) and (_coconut_match_temp_14 is not None):  #298 (line in Coconut source)
                        _coconut_match_set_name_t = _coconut_match_temp_20[0]  #298 (line in Coconut source)
                        if not _coconut_match_kwargs:  #298 (line in Coconut source)
                            _coconut_match_check_2 = True  #298 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_20 is None:  #298 (line in Coconut source)
                        _coconut_match_check_2 = None  #298 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_18, Just, 'Just', 1, ())  #298 (line in Coconut source)
            if _coconut_match_check_2:  #298 (line in Coconut source)
                t = _coconut_match_set_name_t  #298 (line in Coconut source)

                return t  #298 (line in Coconut source)


        if not _coconut_match_check_2:  #300 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #300 (line in Coconut source)
            if _coconut_match_args_len == 3 and not _coconut_match_kwargs or (2 <= _coconut_match_args_len <= 3) and ((_coconut_match_args_len > 2) != ("now" in _coconut_match_kwargs)):  #300 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[0]  #300 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1]  #300 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[2] if _coconut_match_args_len > 2 else _coconut_match_kwargs.pop("now")  #300 (line in Coconut source)
                if (_coconut.isinstance(_coconut_match_temp_21, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing))) and ((not TYPE_CHECKING and _coconut_match_temp_14 is _coconut_match_temp_22 or _coconut.isinstance(_coconut_match_temp_22, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)))):  #300 (line in Coconut source)
                    _coconut_match_temp_24 = _coconut_match_fields(_coconut_match_temp_21, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #300 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_fields(_coconut_match_temp_22, Nothing, 'Nothing', 0) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_match_temp_22 else _coconut_match_temp_22  # type: _coconut_matched_fields  #300 (line in Coconut source)
                    _coconut_match_set_name_now = _coconut_match_temp_23  #300 (line in Coconut source)
                    if (_coconut_match_temp_24 is not None) and (_coconut_match_temp_25 is not None):  #300 (line in Coconut source)
                        if not _coconut_match_kwargs:  #300 (line in Coconut source)
                            _coconut_match_check_2 = True  #300 (line in Coconut source)
                    elif not TYPE_CHECKING and _coconut_match_temp_24 is None:  #300 (line in Coconut source)
                        _coconut_match_check_2 = None  #300 (line in Coconut source)
                        _coconut_match_left_out_0 = (_coconut_match_temp_21, Nothing, 'Nothing', 0, ())  #300 (line in Coconut source)
            if _coconut_match_check_2:  #300 (line in Coconut source)
                now = _coconut_match_set_name_now  #300 (line in Coconut source)

                return _coconut_tail_call_of(UTCTime)(  #300 (line in Coconut source)
                    addDays(365000, now.utctDay), secondsToDiffTime(0))  #301 (line in Coconut source)



        if not _coconut_match_check_2:  #295 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _expiry', _coconut_match_args, _coconut_match_kwargs, not TYPE_CHECKING and _coconut_match_check_2 is None and _coconut_match_left_out_0)  #295 (line in Coconut source)




@_coconut_tco  #305 (line in Coconut source)
def generateCookie(  #305 (line in Coconut source)
    set_cookie: SetCookie,  #306 (line in Coconut source)
    req: Request,  #307 (line in Coconut source)
    now: UTCTime,  #308 (line in Coconut source)
    is_http_api: bool  #309 (line in Coconut source)
    ) -> Maybe[Cookie]:  #310 (line in Coconut source)
    """
    generateCookie :: SetCookie -> Request -> UTCTime -> Bool -> Maybe Cookie
    """  #313 (line in Coconut source)
    _coconut_where_domain_0 = _cookie_domain(req.host, maybe(b"", ident, set_cookie.setCookieDomain))  #319 (line in Coconut source)

    @_coconut_tco  #321 (line in Coconut source)
    @_coconut_match_params('1 _coconut_match_arg_0', {}, closure={"Cookie": lambda: Cookie})  #321 (line in Coconut source)
    def _coconut_where_make_0(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any) -> Cookie:  # pyright: ignore[reportRedeclaration]  #321 (line in Coconut source)
        if TYPE_CHECKING:  #321 (line in Coconut source)
            _coconut_match_set_name_cookie_domain = _coconut.unmatched  #321 (line in Coconut source)
            _coconut_match_set_name_host_only = _coconut.unmatched  #321 (line in Coconut source)
            cookie_domain = _coconut.unmatched  #327 (line in Coconut source)
            host_only = _coconut.unmatched  #334 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #321 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #321 (line in Coconut source)
        if not (_coconut_match_args_len == 1):  #321 (line in Coconut source)
            raise _coconut_FunctionMatchError('def make((cookie_domain, host_only))', _coconut_match_args, _coconut_match_kwargs)  #321 (line in Coconut source)
        _coconut_match_temp_26 = _coconut_match_args[0]  #321 (line in Coconut source)
        if not (((_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list) or _coconut.isinstance(_coconut_match_temp_26, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_26, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_26) == 2)):  #321 (line in Coconut source)
            raise _coconut_FunctionMatchError('def make((cookie_domain, host_only))', _coconut_match_args, _coconut_match_kwargs)  #321 (line in Coconut source)
        _coconut_match_set_name_cookie_domain = _coconut_match_temp_26[0]  #321 (line in Coconut source)
        _coconut_match_set_name_host_only = _coconut_match_temp_26[1]  #321 (line in Coconut source)
        if _coconut_match_kwargs:  #321 (line in Coconut source)
            raise _coconut_FunctionMatchError('def make((cookie_domain, host_only))', _coconut_match_args, _coconut_match_kwargs)  #321 (line in Coconut source)
        cookie_domain = _coconut_match_set_name_cookie_domain  #321 (line in Coconut source)
        host_only = _coconut_match_set_name_host_only  #321 (line in Coconut source)
        if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_26, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_26, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_26, _coconut.str_like_types)):  #321 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def make((cookie_domain, host_only))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #321 (line in Coconut source)

        return _coconut_tail_call_of(Cookie)(  #321 (line in Coconut source)
            cookie_name=set_cookie.setCookieName,  #322 (line in Coconut source)
            cookie_value=set_cookie.setCookieValue,  #323 (line in Coconut source)
            cookie_expiry_time=_expiry(  #324 (line in Coconut source)
                set_cookie.setCookieExpires, set_cookie.setCookieMaxAge, now),  #325 (line in Coconut source)
            cookie_domain=cookie_domain,  #327 (line in Coconut source)
            cookie_path=maybe(defaultPath(req), ident, set_cookie.setCookiePath),  #328 (line in Coconut source)
            cookie_creation_time=now,  #329 (line in Coconut source)
            cookie_last_access_time=now,  #330 (line in Coconut source)
            cookie_persistent=isJust(set_cookie.setCookieExpires) or isJust(  #331 (line in Coconut source)
                set_cookie.setCookieMaxAge),  #332 (line in Coconut source)
            cookie_host_only=host_only,  #334 (line in Coconut source)
            cookie_secure_only=set_cookie.setCookieSecure,  #335 (line in Coconut source)
            cookie_http_only=set_cookie.setCookieHttpOnly)  #336 (line in Coconut source)


    if TYPE_CHECKING:  #321 (line in Coconut source)
        @_coconut_match_signature(_coconut_where_make_0)  # type: ignore  #321 (line in Coconut source)
        def _coconut_where_make_0(_coconut_match_arg_0: _coconut.typing.Any, /): ...  #321 (line in Coconut source)


    if set_cookie.setCookieHttpOnly and not is_http_api:  #316 (line in Coconut source)
        return nothing  #315 (line in Coconut source)
    return _coconut_tail_call_of(fmap)(_coconut_where_make_0, _coconut_where_domain_0)  #317 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(generateCookie)  #305 (line in Coconut source)


__all__ = [  #340 (line in Coconut source)
    "createCookieJar",  #341 (line in Coconut source)
    "destroyCookieJar",  #342 (line in Coconut source)
    "compareCookies",  #343 (line in Coconut source)
    "insertIntoCookieJar",  #344 (line in Coconut source)
    "removeExistingCookieFromCookieJar",  #345 (line in Coconut source)
    "evictExpiredCookies",  #346 (line in Coconut source)
    "isIpAddress",  #347 (line in Coconut source)
    "domainMatches",  #348 (line in Coconut source)
    "pathMatches",  #349 (line in Coconut source)
    "defaultPath",  #350 (line in Coconut source)
    "isPublicSuffix",  #351 (line in Coconut source)
    "isPotentiallyTrustworthyOrigin",  #352 (line in Coconut source)
    "computeCookieString",  #353 (line in Coconut source)
    "insertCookiesIntoRequest",  #354 (line in Coconut source)
    "updateCookieJar",  #355 (line in Coconut source)
    "receiveSetCookie",  #356 (line in Coconut source)
    "insertCheckedCookie",  #357 (line in Coconut source)
    "generateCookie"]  #358 (line in Coconut source)
