#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1238da1e

# Compiled with Coconut version 3.4.0-post_dev142
# This file was compiled from ../../../../prelude-source/Network/HTTP/Semantics/Token.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Semantics.Token (the http-semantics package): the names of header
fields, with what HPACK has to know about each.

    toToken(b"content-type") == tokenContentType
    getFieldValue(tokenContentType, table)
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev142', '39', True)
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



from prelude.Data.CaseInsensitive import CI  #9 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #9 (line in Coconut source)


class Token(_coconut.NamedTuple("Token", [("tokenIx", 'int'), ("shouldBeIndexed", 'bool'), ("isPseudo", 'bool'), ("tokenKey", 'CI[bytes]')])):  #12 (line in Coconut source)
    """
    data Token = Token {
        tokenIx :: Int,             -- its place among those that are known, or tokenMax's
        shouldBeIndexed :: Bool,    -- whether its values are worth remembering
        isPseudo :: Bool,           -- such as :path
        tokenKey :: HeaderName
    }
    """  #20 (line in Coconut source)

    __slots__ = ()  #12 (line in Coconut source)
    _coconut_is_data = True  #12 (line in Coconut source)
    __match_args__ = ('tokenIx', 'shouldBeIndexed', 'isPseudo', 'tokenKey')  #12 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #12 (line in Coconut source)
    if not TYPE_CHECKING:  #12 (line in Coconut source)
        tokenIx: int  #12 (line in Coconut source)
        shouldBeIndexed: bool  #12 (line in Coconut source)
        isPseudo: bool  #12 (line in Coconut source)
        tokenKey: CI[bytes]  #12 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #12 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #12 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #12 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #12 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #12 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (tokenIx, shouldBeIndexed, isPseudo, tokenKey,) = _coconut.data_field_getters(4)  #12 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #12 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #22 (line in Coconut source)
        return ((_coconut.isinstance)(other, Token) and self.tokenKey == other.tokenKey)  #23 (line in Coconut source)


    def __ne__(self, other: object) -> bool:  #26 (line in Coconut source)
        return not self == other  #26 (line in Coconut source)


    def __hash__(self) -> int:  #28 (line in Coconut source)
        return hash(self.tokenKey)  #28 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('tokenIx', 'shouldBeIndexed', 'isPseudo', 'tokenKey'))  #28 (line in Coconut source)

def tokenCIKey(token: Token) -> bytes:  #31 (line in Coconut source)
    """
    tokenCIKey :: Token -> ByteString
    """  #34 (line in Coconut source)
    return token.tokenKey.original  #35 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenCIKey)  #31 (line in Coconut source)


def tokenFoldedKey(token: Token) -> bytes:  #38 (line in Coconut source)
    """
    tokenFoldedKey :: Token -> ByteString
    """  #41 (line in Coconut source)
    return token.tokenKey.foldedCase  #42 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(tokenFoldedKey)  #38 (line in Coconut source)


tokenAuthority: Token = Token(0, True, True, mk(b":authority"))  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
tokenMethod: Token = Token(1, True, True, mk(b":method"))  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
tokenPath: Token = Token(2, False, True, mk(b":path"))  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
tokenScheme: Token = Token(3, True, True, mk(b":scheme"))  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
tokenStatus: Token = Token(4, True, True, mk(b":status"))  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
tokenAcceptCharset: Token = Token(5, True, False, mk(b"Accept-Charset"))  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
tokenAcceptEncoding: Token = Token(6, True, False, mk(b"Accept-Encoding"))  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
tokenAcceptLanguage: Token = Token(7, True, False, mk(b"Accept-Language"))  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
tokenAcceptRanges: Token = Token(8, True, False, mk(b"Accept-Ranges"))  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
tokenAccept: Token = Token(9, True, False, mk(b"Accept"))  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
tokenAccessControlAllowOrigin: Token = Token(  #55 (line in Coconut source)
    10, True, False, mk(b"Access-Control-Allow-Origin"))  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
tokenAge: Token = Token(11, True, False, mk(b"Age"))  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
tokenAllow: Token = Token(12, True, False, mk(b"Allow"))  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
tokenAuthorization: Token = Token(13, True, False, mk(b"Authorization"))  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
tokenCacheControl: Token = Token(14, True, False, mk(b"Cache-Control"))  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
tokenContentDisposition: Token = Token(15, True, False, mk(b"Content-Disposition"))  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
tokenContentEncoding: Token = Token(16, True, False, mk(b"Content-Encoding"))  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
tokenContentLanguage: Token = Token(17, True, False, mk(b"Content-Language"))  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
tokenContentLength: Token = Token(18, False, False, mk(b"Content-Length"))  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
tokenContentLocation: Token = Token(19, False, False, mk(b"Content-Location"))  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
tokenContentRange: Token = Token(20, True, False, mk(b"Content-Range"))  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
tokenContentType: Token = Token(21, True, False, mk(b"Content-Type"))  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
tokenCookie: Token = Token(22, True, False, mk(b"Cookie"))  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
tokenDate: Token = Token(23, True, False, mk(b"Date"))  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
tokenEtag: Token = Token(24, False, False, mk(b"Etag"))  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
tokenExpect: Token = Token(25, True, False, mk(b"Expect"))  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
tokenExpires: Token = Token(26, True, False, mk(b"Expires"))  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
tokenFrom: Token = Token(27, True, False, mk(b"From"))  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
tokenHost: Token = Token(28, True, False, mk(b"Host"))  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
tokenIfMatch: Token = Token(29, True, False, mk(b"If-Match"))  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
tokenIfModifiedSince: Token = Token(30, True, False, mk(b"If-Modified-Since"))  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
tokenIfNoneMatch: Token = Token(31, True, False, mk(b"If-None-Match"))  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
tokenIfRange: Token = Token(32, True, False, mk(b"If-Range"))  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
tokenIfUnmodifiedSince: Token = Token(33, True, False, mk(b"If-Unmodified-Since"))  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
tokenLastModified: Token = Token(34, True, False, mk(b"Last-Modified"))  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
tokenLink: Token = Token(35, True, False, mk(b"Link"))  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
tokenLocation: Token = Token(36, True, False, mk(b"Location"))  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
tokenMaxForwards: Token = Token(37, True, False, mk(b"Max-Forwards"))  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)
tokenProxyAuthenticate: Token = Token(38, True, False, mk(b"Proxy-Authenticate"))  #85 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #85 (line in Coconut source)
tokenProxyAuthorization: Token = Token(39, True, False, mk(b"Proxy-Authorization"))  #86 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #86 (line in Coconut source)
tokenRange: Token = Token(40, True, False, mk(b"Range"))  #87 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #87 (line in Coconut source)
tokenReferer: Token = Token(41, True, False, mk(b"Referer"))  #88 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #88 (line in Coconut source)
tokenRefresh: Token = Token(42, True, False, mk(b"Refresh"))  #89 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #89 (line in Coconut source)
tokenRetryAfter: Token = Token(43, True, False, mk(b"Retry-After"))  #90 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #90 (line in Coconut source)
tokenServer: Token = Token(44, True, False, mk(b"Server"))  #91 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #91 (line in Coconut source)
tokenSetCookie: Token = Token(45, False, False, mk(b"Set-Cookie"))  #92 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #92 (line in Coconut source)
tokenStrictTransportSecurity: Token = Token(  #93 (line in Coconut source)
    46, True, False, mk(b"Strict-Transport-Security"))  #94 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #93 (line in Coconut source)
tokenTransferEncoding: Token = Token(47, True, False, mk(b"Transfer-Encoding"))  #96 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #96 (line in Coconut source)
tokenUserAgent: Token = Token(48, True, False, mk(b"User-Agent"))  #97 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #97 (line in Coconut source)
tokenVary: Token = Token(49, True, False, mk(b"Vary"))  #98 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #98 (line in Coconut source)
tokenVia: Token = Token(50, True, False, mk(b"Via"))  #99 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #99 (line in Coconut source)
tokenWwwAuthenticate: Token = Token(51, True, False, mk(b"Www-Authenticate"))  #100 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #100 (line in Coconut source)
tokenConnection: Token = Token(52, False, False, mk(b"Connection"))  #101 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #101 (line in Coconut source)
tokenTE: Token = Token(53, False, False, mk(b"TE"))  #102 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #102 (line in Coconut source)
tokenAccessControlAllowCredentials: Token = Token(  #103 (line in Coconut source)
    54, True, False, mk(b"Access-Control-Allow-Credentials"))  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #103 (line in Coconut source)
tokenAccessControlAllowHeaders: Token = Token(  #106 (line in Coconut source)
    55, True, False, mk(b"Access-Control-Allow-Headers"))  #107 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #106 (line in Coconut source)
tokenAccessControlAllowMethods: Token = Token(  #109 (line in Coconut source)
    56, True, False, mk(b"Access-Control-Allow-Methods"))  #110 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #109 (line in Coconut source)
tokenAccessControlExposeHeaders: Token = Token(  #112 (line in Coconut source)
    57, True, False, mk(b"Access-Control-Expose-Headers"))  #113 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #112 (line in Coconut source)
tokenAccessControlRequestHeaders: Token = Token(  #115 (line in Coconut source)
    58, True, False, mk(b"Access-Control-Request-Headers"))  #116 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #115 (line in Coconut source)
tokenAccessControlRequestMethod: Token = Token(  #118 (line in Coconut source)
    59, True, False, mk(b"Access-Control-Request-Method"))  #119 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #118 (line in Coconut source)
tokenAltSvc: Token = Token(60, True, False, mk(b"Alt-Svc"))  #121 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #121 (line in Coconut source)
tokenContentSecurityPolicy: Token = Token(  #122 (line in Coconut source)
    61, True, False, mk(b"Content-Security-Policy"))  #123 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #122 (line in Coconut source)
tokenEarlyData: Token = Token(62, True, False, mk(b"Early-Data"))  #125 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #125 (line in Coconut source)
tokenExpectCt: Token = Token(63, True, False, mk(b"Expect-Ct"))  #126 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #126 (line in Coconut source)
tokenForwarded: Token = Token(64, True, False, mk(b"Forwarded"))  #127 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #127 (line in Coconut source)
tokenOrigin: Token = Token(65, True, False, mk(b"Origin"))  #128 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #128 (line in Coconut source)
tokenPurpose: Token = Token(66, True, False, mk(b"Purpose"))  #129 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #129 (line in Coconut source)
tokenTimingAllowOrigin: Token = Token(67, True, False, mk(b"Timing-Allow-Origin"))  #130 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #130 (line in Coconut source)
tokenUpgradeInsecureRequests: Token = Token(  #131 (line in Coconut source)
    68, True, False, mk(b"Upgrade-Insecure-Requests"))  #132 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #131 (line in Coconut source)
tokenXContentTypeOptions: Token = Token(69, True, False, mk(b"X-Content-Type-Options"))  #134 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #134 (line in Coconut source)
tokenXForwardedFor: Token = Token(70, True, False, mk(b"X-Forwarded-For"))  #135 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #135 (line in Coconut source)
tokenXFrameOptions: Token = Token(71, True, False, mk(b"X-Frame-Options"))  #136 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #136 (line in Coconut source)
tokenXXssProtection: Token = Token(72, True, False, mk(b"X-Xss-Protection"))  #137 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #137 (line in Coconut source)
#: tokenMax :: Token
#: -- for every other name
tokenMax: Token = Token(73, True, False, mk(b"for other tokens"))  #140 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #140 (line in Coconut source)


_KNOWN = (  #143 (line in Coconut source)
    tokenAuthority,  #144 (line in Coconut source)
    tokenMethod,  #145 (line in Coconut source)
    tokenPath,  #146 (line in Coconut source)
    tokenScheme,  #147 (line in Coconut source)
    tokenStatus,  #148 (line in Coconut source)
    tokenAcceptCharset,  #149 (line in Coconut source)
    tokenAcceptEncoding,  #150 (line in Coconut source)
    tokenAcceptLanguage,  #151 (line in Coconut source)
    tokenAcceptRanges,  #152 (line in Coconut source)
    tokenAccept,  #153 (line in Coconut source)
    tokenAccessControlAllowOrigin,  #154 (line in Coconut source)
    tokenAge,  #155 (line in Coconut source)
    tokenAllow,  #156 (line in Coconut source)
    tokenAuthorization,  #157 (line in Coconut source)
    tokenCacheControl,  #158 (line in Coconut source)
    tokenContentDisposition,  #159 (line in Coconut source)
    tokenContentEncoding,  #160 (line in Coconut source)
    tokenContentLanguage,  #161 (line in Coconut source)
    tokenContentLength,  #162 (line in Coconut source)
    tokenContentLocation,  #163 (line in Coconut source)
    tokenContentRange,  #164 (line in Coconut source)
    tokenContentType,  #165 (line in Coconut source)
    tokenCookie,  #166 (line in Coconut source)
    tokenDate,  #167 (line in Coconut source)
    tokenEtag,  #168 (line in Coconut source)
    tokenExpect,  #169 (line in Coconut source)
    tokenExpires,  #170 (line in Coconut source)
    tokenFrom,  #171 (line in Coconut source)
    tokenHost,  #172 (line in Coconut source)
    tokenIfMatch,  #173 (line in Coconut source)
    tokenIfModifiedSince,  #174 (line in Coconut source)
    tokenIfNoneMatch,  #175 (line in Coconut source)
    tokenIfRange,  #176 (line in Coconut source)
    tokenIfUnmodifiedSince,  #177 (line in Coconut source)
    tokenLastModified,  #178 (line in Coconut source)
    tokenLink,  #179 (line in Coconut source)
    tokenLocation,  #180 (line in Coconut source)
    tokenMaxForwards,  #181 (line in Coconut source)
    tokenProxyAuthenticate,  #182 (line in Coconut source)
    tokenProxyAuthorization,  #183 (line in Coconut source)
    tokenRange,  #184 (line in Coconut source)
    tokenReferer,  #185 (line in Coconut source)
    tokenRefresh,  #186 (line in Coconut source)
    tokenRetryAfter,  #187 (line in Coconut source)
    tokenServer,  #188 (line in Coconut source)
    tokenSetCookie,  #189 (line in Coconut source)
    tokenStrictTransportSecurity,  #190 (line in Coconut source)
    tokenTransferEncoding,  #191 (line in Coconut source)
    tokenUserAgent,  #192 (line in Coconut source)
    tokenVary,  #193 (line in Coconut source)
    tokenVia,  #194 (line in Coconut source)
    tokenWwwAuthenticate,  #195 (line in Coconut source)
    tokenConnection,  #196 (line in Coconut source)
    tokenTE,  #197 (line in Coconut source)
    tokenAccessControlAllowCredentials,  #198 (line in Coconut source)
    tokenAccessControlAllowHeaders,  #199 (line in Coconut source)
    tokenAccessControlAllowMethods,  #200 (line in Coconut source)
    tokenAccessControlExposeHeaders,  #201 (line in Coconut source)
    tokenAccessControlRequestHeaders,  #202 (line in Coconut source)
    tokenAccessControlRequestMethod,  #203 (line in Coconut source)
    tokenAltSvc,  #204 (line in Coconut source)
    tokenContentSecurityPolicy,  #205 (line in Coconut source)
    tokenEarlyData,  #206 (line in Coconut source)
    tokenExpectCt,  #207 (line in Coconut source)
    tokenForwarded,  #208 (line in Coconut source)
    tokenOrigin,  #209 (line in Coconut source)
    tokenPurpose,  #210 (line in Coconut source)
    tokenTimingAllowOrigin,  #211 (line in Coconut source)
    tokenUpgradeInsecureRequests,  #212 (line in Coconut source)
    tokenXContentTypeOptions,  #213 (line in Coconut source)
    tokenXForwardedFor,  #214 (line in Coconut source)
    tokenXFrameOptions,  #215 (line in Coconut source)
    tokenXXssProtection)  #216 (line in Coconut source)

#: minTokenIx :: Int
minTokenIx: int = 0  #220 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #220 (line in Coconut source)
#: maxTokenIx :: Int
maxTokenIx: int = tokenMax.tokenIx  #222 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #222 (line in Coconut source)

#: maxStaticTokenIx :: Int
#: -- the last of those in HPACK's static table
maxStaticTokenIx: int = tokenWwwAuthenticate.tokenIx  #226 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #226 (line in Coconut source)

_BY_NAME = (  #228 (line in Coconut source)
    (frozendict)(  #231 (line in Coconut source)
    (map)(lambda token: (tokenFoldedKey(token), token), _KNOWN)))  #230 (line in Coconut source)


def isMaxTokenIx(ix: int) -> bool:  #235 (line in Coconut source)
    """
    isMaxTokenIx :: Int -> Bool
    """  #238 (line in Coconut source)
    return ix == maxTokenIx  #239 (line in Coconut source)


#: cookieTokenIx :: Int
if not TYPE_CHECKING: _coconut_lazy_annotate_def(isMaxTokenIx)  #235 (line in Coconut source)


cookieTokenIx: int = tokenCookie.tokenIx  #243 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #243 (line in Coconut source)


def isCookieTokenIx(ix: int) -> bool:  #246 (line in Coconut source)
    """
    isCookieTokenIx :: Int -> Bool
    """  #249 (line in Coconut source)
    return ix == cookieTokenIx  #250 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isCookieTokenIx)  #246 (line in Coconut source)


def isStaticTokenIx(ix: int) -> bool:  #253 (line in Coconut source)
    """
    isStaticTokenIx :: Int -> Bool
    """  #256 (line in Coconut source)
    return ix <= maxStaticTokenIx  #257 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isStaticTokenIx)  #253 (line in Coconut source)


@_coconut_tco  #260 (line in Coconut source)
def isStaticToken(token: Token) -> bool:  #260 (line in Coconut source)
    """
    isStaticToken :: Token -> Bool
    """  #263 (line in Coconut source)
    return _coconut_tail_call_of(isStaticTokenIx)(token.tokenIx)  #264 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isStaticToken)  #260 (line in Coconut source)


@_coconut_tco  #267 (line in Coconut source)
def toToken(name: bytes) -> Token:  #267 (line in Coconut source)
    """
    toToken :: ByteString -> Token
    -- (a known name has to be in lower case)
    """  #271 (line in Coconut source)
    if (__coconut_none_coalesce_0__ := _BY_NAME.get(name)) is None:  #272 (line in Coconut source)
        return _coconut_tail_call_of(_unknown)(name)  #272 (line in Coconut source)
    return __coconut_none_coalesce_0__  #272 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(toToken)  #267 (line in Coconut source)


@_coconut_tco  #275 (line in Coconut source)
def _unknown(name: bytes) -> Token:  #275 (line in Coconut source)
    return _coconut_tail_call_of(tokenMax._replace)(  #275 (line in Coconut source)
        isPseudo=name[:1] == b":", tokenKey=mk(name))  #276 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unknown)  #275 (line in Coconut source)


__all__ = [  #280 (line in Coconut source)
    "cookieTokenIx",  #281 (line in Coconut source)
    "isCookieTokenIx",  #282 (line in Coconut source)
    "isMaxTokenIx",  #283 (line in Coconut source)
    "isStaticToken",  #284 (line in Coconut source)
    "isStaticTokenIx",  #285 (line in Coconut source)
    "maxStaticTokenIx",  #286 (line in Coconut source)
    "maxTokenIx",  #287 (line in Coconut source)
    "minTokenIx",  #288 (line in Coconut source)
    "Token",  #289 (line in Coconut source)
    "tokenAccept",  #290 (line in Coconut source)
    "tokenAcceptCharset",  #291 (line in Coconut source)
    "tokenAcceptEncoding",  #292 (line in Coconut source)
    "tokenAcceptLanguage",  #293 (line in Coconut source)
    "tokenAcceptRanges",  #294 (line in Coconut source)
    "tokenAccessControlAllowCredentials",  #295 (line in Coconut source)
    "tokenAccessControlAllowHeaders",  #296 (line in Coconut source)
    "tokenAccessControlAllowMethods",  #297 (line in Coconut source)
    "tokenAccessControlAllowOrigin",  #298 (line in Coconut source)
    "tokenAccessControlExposeHeaders",  #299 (line in Coconut source)
    "tokenAccessControlRequestHeaders",  #300 (line in Coconut source)
    "tokenAccessControlRequestMethod",  #301 (line in Coconut source)
    "tokenAge",  #302 (line in Coconut source)
    "tokenAllow",  #303 (line in Coconut source)
    "tokenAltSvc",  #304 (line in Coconut source)
    "tokenAuthority",  #305 (line in Coconut source)
    "tokenAuthorization",  #306 (line in Coconut source)
    "tokenCacheControl",  #307 (line in Coconut source)
    "tokenCIKey",  #308 (line in Coconut source)
    "tokenConnection",  #309 (line in Coconut source)
    "tokenContentDisposition",  #310 (line in Coconut source)
    "tokenContentEncoding",  #311 (line in Coconut source)
    "tokenContentLanguage",  #312 (line in Coconut source)
    "tokenContentLength",  #313 (line in Coconut source)
    "tokenContentLocation",  #314 (line in Coconut source)
    "tokenContentRange",  #315 (line in Coconut source)
    "tokenContentSecurityPolicy",  #316 (line in Coconut source)
    "tokenContentType",  #317 (line in Coconut source)
    "tokenCookie",  #318 (line in Coconut source)
    "tokenDate",  #319 (line in Coconut source)
    "tokenEarlyData",  #320 (line in Coconut source)
    "tokenEtag",  #321 (line in Coconut source)
    "tokenExpect",  #322 (line in Coconut source)
    "tokenExpectCt",  #323 (line in Coconut source)
    "tokenExpires",  #324 (line in Coconut source)
    "tokenFoldedKey",  #325 (line in Coconut source)
    "tokenForwarded",  #326 (line in Coconut source)
    "tokenFrom",  #327 (line in Coconut source)
    "tokenHost",  #328 (line in Coconut source)
    "tokenIfMatch",  #329 (line in Coconut source)
    "tokenIfModifiedSince",  #330 (line in Coconut source)
    "tokenIfNoneMatch",  #331 (line in Coconut source)
    "tokenIfRange",  #332 (line in Coconut source)
    "tokenIfUnmodifiedSince",  #333 (line in Coconut source)
    "tokenLastModified",  #334 (line in Coconut source)
    "tokenLink",  #335 (line in Coconut source)
    "tokenLocation",  #336 (line in Coconut source)
    "tokenMax",  #337 (line in Coconut source)
    "tokenMaxForwards",  #338 (line in Coconut source)
    "tokenMethod",  #339 (line in Coconut source)
    "tokenOrigin",  #340 (line in Coconut source)
    "tokenPath",  #341 (line in Coconut source)
    "tokenProxyAuthenticate",  #342 (line in Coconut source)
    "tokenProxyAuthorization",  #343 (line in Coconut source)
    "tokenPurpose",  #344 (line in Coconut source)
    "tokenRange",  #345 (line in Coconut source)
    "tokenReferer",  #346 (line in Coconut source)
    "tokenRefresh",  #347 (line in Coconut source)
    "tokenRetryAfter",  #348 (line in Coconut source)
    "tokenScheme",  #349 (line in Coconut source)
    "tokenServer",  #350 (line in Coconut source)
    "tokenSetCookie",  #351 (line in Coconut source)
    "tokenStatus",  #352 (line in Coconut source)
    "tokenStrictTransportSecurity",  #353 (line in Coconut source)
    "tokenTE",  #354 (line in Coconut source)
    "tokenTimingAllowOrigin",  #355 (line in Coconut source)
    "tokenTransferEncoding",  #356 (line in Coconut source)
    "tokenUpgradeInsecureRequests",  #357 (line in Coconut source)
    "tokenUserAgent",  #358 (line in Coconut source)
    "tokenVary",  #359 (line in Coconut source)
    "tokenVia",  #360 (line in Coconut source)
    "tokenWwwAuthenticate",  #361 (line in Coconut source)
    "tokenXContentTypeOptions",  #362 (line in Coconut source)
    "tokenXForwardedFor",  #363 (line in Coconut source)
    "tokenXFrameOptions",  #364 (line in Coconut source)
    "tokenXXssProtection",  #365 (line in Coconut source)
    "toToken"]  #366 (line in Coconut source)
