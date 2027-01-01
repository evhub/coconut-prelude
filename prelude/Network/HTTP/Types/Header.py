#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x78d700d4

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../../prelude-source/Network/HTTP/Types/Header.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Types.Header (from the http-types package): the names of headers,
which compare without regard to case, and byte ranges.

    headers: ResponseHeaders = [(hContentType, b"text/html"), (mk(b"x-mine"), b"1")]
    lookup(mk(b"content-type"), headers) == Just(b"text/html")

    parseByteRanges(b"bytes=0-499,-500") == Just([ByteRangeFromTo(0, 499), ByteRangeSuffix(500)])
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #11 (line in Coconut source)
    import typing as T  #11 (line in Coconut source)
else:  #11 (line in Coconut source)
    try:  #11 (line in Coconut source)
        T = _coconut.typing  #11 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #11 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #11 (line in Coconut source)

from prelude.base.classes import bind  #13 (line in Coconut source)
from prelude.base.deriving import deriving  #14 (line in Coconut source)
from prelude.base.deriving import Ord  #14 (line in Coconut source)
from prelude.base.deriving import Read  #14 (line in Coconut source)
from prelude.base.types import Just  #15 (line in Coconut source)
from prelude.base.types import Maybe  #15 (line in Coconut source)
from prelude.base.types import nothing  #15 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #16 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #16 (line in Coconut source)
from prelude.Data.ByteString.Char8 import readInteger  #17 (line in Coconut source)
from prelude.Data.ByteString.Char8 import stripPrefix  #17 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #18 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #18 (line in Coconut source)


#: type HeaderName = CI ByteString
if TYPE_CHECKING:  #22 (line in Coconut source)
    HeaderName = _coconut.TypeAliasType("HeaderName", 'CI[bytes]')  # type: _coconut.typing.TypeAlias  #22 (line in Coconut source)
else:  #22 (line in Coconut source)
    HeaderName = _coconut_type_alias('HeaderName', 'CI[bytes]', _coconut.globals())  #22 (line in Coconut source)

#: type Header = (HeaderName, ByteString)
if TYPE_CHECKING:  #24 (line in Coconut source)
    Header = _coconut.TypeAliasType("Header", '(_coconut.typing.Tuple[HeaderName, bytes])')  # type: _coconut.typing.TypeAlias  #24 (line in Coconut source)
else:  #24 (line in Coconut source)
    Header = _coconut_type_alias('Header', '(_coconut.typing.Tuple[HeaderName, bytes])', _coconut.globals())  #24 (line in Coconut source)

#: type RequestHeaders = [Header]
if TYPE_CHECKING:  #26 (line in Coconut source)
    RequestHeaders = _coconut.TypeAliasType("RequestHeaders", '_coconut.typing.Sequence[Header]')  # type: _coconut.typing.TypeAlias  #26 (line in Coconut source)
else:  #26 (line in Coconut source)
    RequestHeaders = _coconut_type_alias('RequestHeaders', '_coconut.typing.Sequence[Header]', _coconut.globals())  #26 (line in Coconut source)

#: type ResponseHeaders = [Header]
if TYPE_CHECKING:  #28 (line in Coconut source)
    ResponseHeaders = _coconut.TypeAliasType("ResponseHeaders", '_coconut.typing.Sequence[Header]')  # type: _coconut.typing.TypeAlias  #28 (line in Coconut source)
else:  #28 (line in Coconut source)
    ResponseHeaders = _coconut_type_alias('ResponseHeaders', '_coconut.typing.Sequence[Header]', _coconut.globals())  #28 (line in Coconut source)



hAccept: HeaderName = mk(b"Accept")  #31 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #31 (line in Coconut source)
hAcceptCharset: HeaderName = mk(b"Accept-Charset")  #32 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #32 (line in Coconut source)
hAcceptEncoding: HeaderName = mk(b"Accept-Encoding")  #33 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #33 (line in Coconut source)
hAcceptLanguage: HeaderName = mk(b"Accept-Language")  #34 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #34 (line in Coconut source)
hAcceptRanges: HeaderName = mk(b"Accept-Ranges")  #35 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #35 (line in Coconut source)
hAge: HeaderName = mk(b"Age")  #36 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #36 (line in Coconut source)
hAllow: HeaderName = mk(b"Allow")  #37 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #37 (line in Coconut source)
hAuthorization: HeaderName = mk(b"Authorization")  #38 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #38 (line in Coconut source)
hCacheControl: HeaderName = mk(b"Cache-Control")  #39 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #39 (line in Coconut source)
hConnection: HeaderName = mk(b"Connection")  #40 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #40 (line in Coconut source)
hContentDisposition: HeaderName = mk(b"Content-Disposition")  #41 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #41 (line in Coconut source)
hContentEncoding: HeaderName = mk(b"Content-Encoding")  #42 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #42 (line in Coconut source)
hContentLanguage: HeaderName = mk(b"Content-Language")  #43 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #43 (line in Coconut source)
hContentLength: HeaderName = mk(b"Content-Length")  #44 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #44 (line in Coconut source)
hContentLocation: HeaderName = mk(b"Content-Location")  #45 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #45 (line in Coconut source)
hContentMD5: HeaderName = mk(b"Content-MD5")  #46 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #46 (line in Coconut source)
hContentRange: HeaderName = mk(b"Content-Range")  #47 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #47 (line in Coconut source)
hContentType: HeaderName = mk(b"Content-Type")  #48 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #48 (line in Coconut source)
hCookie: HeaderName = mk(b"Cookie")  #49 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #49 (line in Coconut source)
hDate: HeaderName = mk(b"Date")  #50 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #50 (line in Coconut source)
hETag: HeaderName = mk(b"ETag")  #51 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #51 (line in Coconut source)
hExpect: HeaderName = mk(b"Expect")  #52 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #52 (line in Coconut source)
hExpires: HeaderName = mk(b"Expires")  #53 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #53 (line in Coconut source)
hFrom: HeaderName = mk(b"From")  #54 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #54 (line in Coconut source)
hHost: HeaderName = mk(b"Host")  #55 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #55 (line in Coconut source)
hIfMatch: HeaderName = mk(b"If-Match")  #56 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #56 (line in Coconut source)
hIfModifiedSince: HeaderName = mk(b"If-Modified-Since")  #57 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #57 (line in Coconut source)
hIfNoneMatch: HeaderName = mk(b"If-None-Match")  #58 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #58 (line in Coconut source)
hIfRange: HeaderName = mk(b"If-Range")  #59 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #59 (line in Coconut source)
hIfUnmodifiedSince: HeaderName = mk(b"If-Unmodified-Since")  #60 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #60 (line in Coconut source)
hLastModified: HeaderName = mk(b"Last-Modified")  #61 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #61 (line in Coconut source)
hLocation: HeaderName = mk(b"Location")  #62 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #62 (line in Coconut source)
hMaxForwards: HeaderName = mk(b"Max-Forwards")  #63 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #63 (line in Coconut source)
hMIMEVersion: HeaderName = mk(b"MIME-Version")  #64 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #64 (line in Coconut source)
hOrigin: HeaderName = mk(b"Origin")  #65 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #65 (line in Coconut source)
hPragma: HeaderName = mk(b"Pragma")  #66 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #66 (line in Coconut source)
hPrefer: HeaderName = mk(b"Prefer")  #67 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #67 (line in Coconut source)
hPreferenceApplied: HeaderName = mk(b"Preference-Applied")  #68 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #68 (line in Coconut source)
hProxyAuthenticate: HeaderName = mk(b"Proxy-Authenticate")  #69 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #69 (line in Coconut source)
hProxyAuthorization: HeaderName = mk(b"Proxy-Authorization")  #70 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #70 (line in Coconut source)
hRange: HeaderName = mk(b"Range")  #71 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #71 (line in Coconut source)
hReferer: HeaderName = mk(b"Referer")  #72 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #72 (line in Coconut source)
hRetryAfter: HeaderName = mk(b"Retry-After")  #73 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #73 (line in Coconut source)
hServer: HeaderName = mk(b"Server")  #74 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #74 (line in Coconut source)
hSetCookie: HeaderName = mk(b"Set-Cookie")  #75 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #75 (line in Coconut source)
hTE: HeaderName = mk(b"TE")  #76 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #76 (line in Coconut source)
hTrailer: HeaderName = mk(b"Trailer")  #77 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #77 (line in Coconut source)
hTransferEncoding: HeaderName = mk(b"Transfer-Encoding")  #78 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #78 (line in Coconut source)
hUpgrade: HeaderName = mk(b"Upgrade")  #79 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #79 (line in Coconut source)
hUserAgent: HeaderName = mk(b"User-Agent")  #80 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #80 (line in Coconut source)
hVary: HeaderName = mk(b"Vary")  #81 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #81 (line in Coconut source)
hVia: HeaderName = mk(b"Via")  #82 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #82 (line in Coconut source)
hWWWAuthenticate: HeaderName = mk(b"WWW-Authenticate")  #83 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #83 (line in Coconut source)
hWarning: HeaderName = mk(b"Warning")  #84 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #84 (line in Coconut source)


@_coconut_tco  #87 (line in Coconut source)
def _to_bytes(s: _coconut.typing.Union[bytes, str]) -> bytes:  #87 (line in Coconut source)
    if (_coconut.isinstance)(s, str):  #87 (line in Coconut source)
        return _coconut_tail_call_of(s.encode)()  #87 (line in Coconut source)
    return s  #87 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_bytes)  #87 (line in Coconut source)


@_coconut_tco  #90 (line in Coconut source)
def _header_name(name: _coconut.typing.Union[CI[bytes], bytes, str]) -> HeaderName:  #90 (line in Coconut source)
    """The name, which can be given as a str or bytes, as it can in Haskell with OverloadedStrings."""  #91 (line in Coconut source)
    if (isinstance)(name, CI):  #92 (line in Coconut source)
        return name  #92 (line in Coconut source)
    return _coconut_tail_call_of(mk)(_to_bytes(name))  #92 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_header_name)  #90 (line in Coconut source)


def _to_header(header: T.Any) -> Header:  #95 (line in Coconut source)
    return (_header_name(header[0]), _to_bytes(header[1]))  #95 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_to_header)  #95 (line in Coconut source)


@deriving(Ord, Read)  #98 (line in Coconut source)
@_coconut.class_named(_coconut_py_str('ByteRange'))  #99 (line in Coconut source)
class _coconut_union_ByteRange(_coconut.union_base):  #99 (line in Coconut source)
    """
    data ByteRange = ByteRangeFrom Integer | ByteRangeFromTo Integer Integer | ByteRangeSuffix Integer
    -- from a position to the end, from one position to another (including
    --  both), or the last so many bytes
    """  #104 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ByteRangeFrom], _coconut.typing.Type[ByteRangeFromTo], _coconut.typing.Type[ByteRangeSuffix]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ByteRange]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('ByteRangeFrom', 'ByteRangeFromTo', 'ByteRangeSuffix')  #99 (line in Coconut source)
class ByteRangeFrom(_coconut_union_ByteRange, _coconut.NamedTuple("ByteRangeFrom", [("start", 'int')]), _coconut.union_variant):  #105 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    _coconut_is_data = True  #105 (line in Coconut source)
    __match_args__ = ('start',)  #105 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #105 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #105 (line in Coconut source)
    def __eq__(self, other):  #105 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #105 (line in Coconut source)
    def __hash__(self):  #105 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #105 (line in Coconut source)
    if not TYPE_CHECKING:  #105 (line in Coconut source)
        start: int  #105 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #105 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #105 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #105 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #105 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #105 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start,) = _coconut.data_field_getters(1)  #105 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start',))  #105 (line in Coconut source)
class ByteRangeFromTo(_coconut_union_ByteRange, _coconut.NamedTuple("ByteRangeFromTo", [("start", 'int'), ("end", 'int')]), _coconut.union_variant):  #106 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    _coconut_is_data = True  #106 (line in Coconut source)
    __match_args__ = ('start', 'end')  #106 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #106 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #106 (line in Coconut source)
    def __eq__(self, other):  #106 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #106 (line in Coconut source)
    def __hash__(self):  #106 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #106 (line in Coconut source)
    if not TYPE_CHECKING:  #106 (line in Coconut source)
        start: int  #106 (line in Coconut source)
        end: int  #106 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #106 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #106 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #106 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #106 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #106 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (start, end,) = _coconut.data_field_getters(2)  #106 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #106 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('start', 'end'))  #106 (line in Coconut source)
class ByteRangeSuffix(_coconut_union_ByteRange, _coconut.NamedTuple("ByteRangeSuffix", [("size", 'int')]), _coconut.union_variant):  #107 (line in Coconut source)
    __slots__ = ()  #107 (line in Coconut source)
    _coconut_is_data = True  #107 (line in Coconut source)
    __match_args__ = ('size',)  #107 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #107 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #107 (line in Coconut source)
    def __eq__(self, other):  #107 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #107 (line in Coconut source)
    def __hash__(self):  #107 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #107 (line in Coconut source)
    if not TYPE_CHECKING:  #107 (line in Coconut source)
        size: int  #107 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #107 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #107 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #107 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #107 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #107 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #107 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #107 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #107 (line in Coconut source)


#: type ByteRanges = [ByteRange]
if TYPE_CHECKING:  #99 (line in Coconut source)
    ByteRange: _coconut.typing.TypeAlias = ByteRangeFrom | ByteRangeFromTo | ByteRangeSuffix  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union_ByteRange.__union_variants__ = (ByteRangeFrom, ByteRangeFromTo, ByteRangeSuffix)  #99 (line in Coconut source)
    _coconut_union_ByteRange.__union__ = _coconut_union_ByteRange  #99 (line in Coconut source)
    ByteRange = _coconut_union_ByteRange  #99 (line in Coconut source)

if TYPE_CHECKING:  #111 (line in Coconut source)
    ByteRanges = _coconut.TypeAliasType("ByteRanges", '_coconut.typing.Sequence[ByteRange]')  # type: _coconut.typing.TypeAlias  #111 (line in Coconut source)
else:  #111 (line in Coconut source)
    ByteRanges = _coconut_type_alias('ByteRanges', '_coconut.typing.Sequence[ByteRange]', _coconut.globals())  #111 (line in Coconut source)



if TYPE_CHECKING:  #114 (line in Coconut source)
    def renderByteRange(byte_range: ByteRange) -> bytes:  #114 (line in Coconut source)
        """
    renderByteRange :: ByteRange -> ByteString
    """  #114 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #114 (line in Coconut source)
            if _coconut.isinstance(byte_range, ByteRangeFrom) or _coconut.isinstance(byte_range, ByteRangeFromTo) or _coconut.isinstance(byte_range, ByteRangeSuffix):  #114 (line in Coconut source)
                pass  #114 (line in Coconut source)
            else:  #114 (line in Coconut source)
                _coconut.match_must_be_total(byte_range)  #114 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFrom):  #119 (line in Coconut source)
            _coconut_case_start_0 = byte_range.start  #119 (line in Coconut source)
            return b"%d-" % _coconut_case_start_0  #119 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeFromTo):  #120 (line in Coconut source)
            _coconut_case_start_1 = byte_range.start  #120 (line in Coconut source)
            end = byte_range.end  #120 (line in Coconut source)
            return b"%d-%d" % (_coconut_case_start_1, end)  #120 (line in Coconut source)
        if _coconut.isinstance(byte_range, ByteRangeSuffix):  #121 (line in Coconut source)
            size = byte_range.size  #121 (line in Coconut source)
            return b"-%d" % size  #121 (line in Coconut source)


        raise _coconut.NotImplementedError  #114 (line in Coconut source)
else:  #114 (line in Coconut source)
    @_coconut_match_params('1 byte_range', {"byte_range": 'ByteRange', "return": 'bytes'})  #114 (line in Coconut source)
    def renderByteRange(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #114 (line in Coconut source)
        """
    renderByteRange :: ByteRange -> ByteString
    """  #114 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #114 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #114 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #114 (line in Coconut source)
        if not _coconut_match_check_0:  #119 (line in Coconut source)
            if _coconut_match_args_len == 1:  #119 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #119 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_0, ByteRangeFrom):  #119 (line in Coconut source)
                    _coconut_match_temp_1 = _coconut_match_data_fields(_coconut_match_temp_0, ByteRangeFrom, 'ByteRangeFrom', 1)  #119 (line in Coconut source)
                    if _coconut_match_temp_1 is not None:  #119 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_1[0]  #119 (line in Coconut source)
                        if not _coconut_match_kwargs:  #119 (line in Coconut source)
                            _coconut_match_check_0 = True  #119 (line in Coconut source)
            if _coconut_match_check_0:  #119 (line in Coconut source)
                start = _coconut_match_set_name_start  #119 (line in Coconut source)

                return b"%d-" % start  #119 (line in Coconut source)

        if not _coconut_match_check_0:  #120 (line in Coconut source)
            if _coconut_match_args_len == 1:  #120 (line in Coconut source)
                _coconut_match_temp_2 = _coconut_match_args[0]  #120 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_2, ByteRangeFromTo):  #120 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_data_fields(_coconut_match_temp_2, ByteRangeFromTo, 'ByteRangeFromTo', 2)  #120 (line in Coconut source)
                    if _coconut_match_temp_3 is not None:  #120 (line in Coconut source)
                        _coconut_match_set_name_start = _coconut_match_temp_3[0]  #120 (line in Coconut source)
                        _coconut_match_set_name_end = _coconut_match_temp_3[1]  #120 (line in Coconut source)
                        if not _coconut_match_kwargs:  #120 (line in Coconut source)
                            _coconut_match_check_0 = True  #120 (line in Coconut source)
            if _coconut_match_check_0:  #120 (line in Coconut source)
                start = _coconut_match_set_name_start  #120 (line in Coconut source)
                end = _coconut_match_set_name_end  #120 (line in Coconut source)

                return b"%d-%d" % (start, end)  #120 (line in Coconut source)

        if not _coconut_match_check_0:  #121 (line in Coconut source)
            if _coconut_match_args_len == 1:  #121 (line in Coconut source)
                _coconut_match_temp_4 = _coconut_match_args[0]  #121 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_4, ByteRangeSuffix):  #121 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_data_fields(_coconut_match_temp_4, ByteRangeSuffix, 'ByteRangeSuffix', 1)  #121 (line in Coconut source)
                    if _coconut_match_temp_5 is not None:  #121 (line in Coconut source)
                        _coconut_match_set_name_size = _coconut_match_temp_5[0]  #121 (line in Coconut source)
                        if not _coconut_match_kwargs:  #121 (line in Coconut source)
                            _coconut_match_check_0 = True  #121 (line in Coconut source)
            if _coconut_match_check_0:  #121 (line in Coconut source)
                size = _coconut_match_set_name_size  #121 (line in Coconut source)

                return b"-%d" % size  #121 (line in Coconut source)



        if _coconut_match_check_0 is False:  #114 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def renderByteRange', _coconut_match_args, _coconut_match_kwargs)  #114 (line in Coconut source)




@_coconut_tco  #124 (line in Coconut source)
def renderByteRangeBuilder(byte_range: ByteRange) -> Builder:  #124 (line in Coconut source)
    """
    renderByteRangeBuilder :: ByteRange -> Builder
    """  #127 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(  #128 (line in Coconut source)
        (renderByteRange)(byte_range))  #130 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderByteRangeBuilder)  #124 (line in Coconut source)


def renderByteRanges(ranges: ByteRanges) -> bytes:  #135 (line in Coconut source)
    """
    renderByteRanges :: ByteRanges -> ByteString
    """  #138 (line in Coconut source)
    return b"bytes=" + b",".join(map(renderByteRange, ranges))  #139 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderByteRanges)  #135 (line in Coconut source)


@_coconut_tco  #142 (line in Coconut source)
def renderByteRangesBuilder(ranges: ByteRanges) -> Builder:  #142 (line in Coconut source)
    """
    renderByteRangesBuilder :: ByteRanges -> Builder
    """  #145 (line in Coconut source)
    return _coconut_tail_call_of((byteString))(  #146 (line in Coconut source)
        (renderByteRanges)(ranges))  #148 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderByteRangesBuilder)  #142 (line in Coconut source)


if TYPE_CHECKING:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    def _range(start: int, rest: bytes) -> Maybe[(_coconut.typing.Tuple[ByteRange, bytes])]:  #153 (line in Coconut source)
        """The range that starts with the given number, and what's left."""  #153 (line in Coconut source)

        if start < 0:  #156 (line in Coconut source)
            return Just((ByteRangeSuffix(-start), rest))  #156 (line in Coconut source)
        if not rest.startswith(b"-"):  #157 (line in Coconut source)
            return nothing  #157 (line in Coconut source)
        _coconut_case_match_to_0 = readInteger(rest[1:])  #158 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
        if TYPE_CHECKING:  #160 (line in Coconut source)
            _coconut_match_set_name_end = _coconut.unmatched  #160 (line in Coconut source)
            _coconut_match_set_name_after = _coconut.unmatched  #160 (line in Coconut source)
            end = _coconut.unmatched  #160 (line in Coconut source)
            after = _coconut.unmatched  #160 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #160 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #160 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_temp_6[0]  #160 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #160 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut_match_temp_7[0]  #160 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut_match_temp_7[1]  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = True  #160 (line in Coconut source)
        if _coconut_case_match_check_0:  #160 (line in Coconut source)
            end = _coconut_match_set_name_end  #160 (line in Coconut source)
            after = _coconut_match_set_name_after  #160 (line in Coconut source)
        if _coconut_case_match_check_0 and not (end >= start):  #160 (line in Coconut source)
            _coconut_case_match_check_0 = False  #160 (line in Coconut source)

        if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #160 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((end, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
            if TYPE_CHECKING:  #160 (line in Coconut source)
                assert end >= start  #160 (line in Coconut source)
            return Just(  #160 (line in Coconut source)
                (ByteRangeFromTo(start, end), after))  #161 (line in Coconut source)
        return Just((ByteRangeFrom(start), rest[1:]))  #163 (line in Coconut source)


else:  #153 (line in Coconut source)
    @_coconut_tco  #153 (line in Coconut source)
    @_coconut_match_params('0 start, rest', {"start": 'int', "rest": 'bytes', "return": 'Maybe[(_coconut.typing.Tuple[ByteRange, bytes])]'})  #153 (line in Coconut source)
    def _range(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #153 (line in Coconut source)
        """The range that starts with the given number, and what's left."""  #153 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #153 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #153 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #153 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #153 (line in Coconut source)
        if not _coconut_match_check_1:  #156 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #156 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #156 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("start")  #156 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #156 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_8  #156 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_9  #156 (line in Coconut source)
                if not _coconut_match_kwargs:  #156 (line in Coconut source)
                    _coconut_match_check_1 = True  #156 (line in Coconut source)
            if _coconut_match_check_1:  #156 (line in Coconut source)
                start = _coconut_match_set_name_start  #156 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #156 (line in Coconut source)
                if start < 0:  #156 (line in Coconut source)

                    return _coconut_tail_call_of(Just)((ByteRangeSuffix(-start), rest))  #156 (line in Coconut source)
                else:  #156 (line in Coconut source)
                    _coconut_match_check_1 = False  #156 (line in Coconut source)

        if not _coconut_match_check_1:  #157 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #157 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #157 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("start")  #157 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #157 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_10  #157 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_11  #157 (line in Coconut source)
                if not _coconut_match_kwargs:  #157 (line in Coconut source)
                    _coconut_match_check_1 = True  #157 (line in Coconut source)
            if _coconut_match_check_1:  #157 (line in Coconut source)
                start = _coconut_match_set_name_start  #157 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #157 (line in Coconut source)
                if not rest.startswith(b"-"):  #157 (line in Coconut source)

                    return nothing  #157 (line in Coconut source)
                else:  #157 (line in Coconut source)
                    _coconut_match_check_1 = False  #157 (line in Coconut source)

        if not _coconut_match_check_1:  #158 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #158 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("start" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("rest" in _coconut_match_kwargs)):  #158 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("start")  #158 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("rest")  #158 (line in Coconut source)
                _coconut_match_set_name_start = _coconut_match_temp_12  #158 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut_match_temp_13  #158 (line in Coconut source)
                if not _coconut_match_kwargs:  #158 (line in Coconut source)
                    _coconut_match_check_1 = True  #158 (line in Coconut source)
            if _coconut_match_check_1:  #158 (line in Coconut source)
                start = _coconut_match_set_name_start  #158 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #158 (line in Coconut source)

                _coconut_case_match_to_0 = readInteger(rest[1:])  #159 (line in Coconut source)
                _coconut_case_match_check_0 = False  # type: _coconut.bool  #160 (line in Coconut source)
                if TYPE_CHECKING:  #160 (line in Coconut source)
                    _coconut_match_set_name_end = _coconut.unmatched  #160 (line in Coconut source)
                    _coconut_match_set_name_after = _coconut.unmatched  #160 (line in Coconut source)
                    end = _coconut.unmatched  #160 (line in Coconut source)
                    after = _coconut.unmatched  #160 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #160 (line in Coconut source)
                    _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #160 (line in Coconut source)
                    if _coconut_match_temp_6 is not None:  #160 (line in Coconut source)
                        _coconut_match_temp_7 = _coconut_match_temp_6[0]  #160 (line in Coconut source)
                        if ((_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list) or _coconut.isinstance(_coconut_match_temp_7, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_7, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_7) == 2):  #160 (line in Coconut source)
                            _coconut_match_set_name_end = _coconut_match_temp_7[0]  #160 (line in Coconut source)
                            _coconut_match_set_name_after = _coconut_match_temp_7[1]  #160 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #160 (line in Coconut source)
                if _coconut_case_match_check_0:  #160 (line in Coconut source)
                    end = _coconut_match_set_name_end  #160 (line in Coconut source)
                    after = _coconut_match_set_name_after  #160 (line in Coconut source)
                if _coconut_case_match_check_0 and not (end >= start):  #160 (line in Coconut source)
                    _coconut_case_match_check_0 = False  #160 (line in Coconut source)

                if _coconut_case_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_7, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_7, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_7, _coconut.str_like_types)):  #160 (line in Coconut source)
                    _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((end, after))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #160 (line in Coconut source)
                if _coconut_case_match_check_0 is True:  #160 (line in Coconut source)
                    if TYPE_CHECKING:  #160 (line in Coconut source)
                        assert end >= start  #160 (line in Coconut source)
                    return _coconut_tail_call_of(Just)(  #160 (line in Coconut source)
                        (ByteRangeFromTo(start, end), after))  #161 (line in Coconut source)
                return _coconut_tail_call_of(Just)((ByteRangeFrom(start), rest[1:]))  #163 (line in Coconut source)



        if _coconut_match_check_1 is False:  #153 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _range', _coconut_match_args, _coconut_match_kwargs)  #153 (line in Coconut source)




@_coconut_tco  #166 (line in Coconut source)
def _ranges(s: bytes, done: _coconut.typing.Sequence[ByteRange]) -> Maybe[ByteRanges]:  #166 (line in Coconut source)
    _coconut_case_match_to_1 = (bind)(readInteger(s), (lambda found: _range(*found)))  #167 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_sentinel  #168 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #168 (line in Coconut source)
    if not TYPE_CHECKING:  #168 (line in Coconut source)
        _coconut_case_fact_0 = _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))  #168 (line in Coconut source)
    if TYPE_CHECKING or _coconut_case_fact_0:  #168 (line in Coconut source)
        if TYPE_CHECKING:  #168 (line in Coconut source)
            _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #168 (line in Coconut source)
            _coconut_match_set_name_byte_range = _coconut.unmatched  #168 (line in Coconut source)
            byte_range = _coconut.unmatched  #168 (line in Coconut source)
        if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #168 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #168 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #168 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_temp_14[0]  #168 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list) or _coconut.isinstance(_coconut_match_temp_15, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_15, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_15) == 2) and (_coconut_match_temp_15[1] == b""):  #168 (line in Coconut source)
                    _coconut_match_set_name_byte_range = _coconut_match_temp_15[0]  #168 (line in Coconut source)
                    _coconut_case_match_check_1 = True  #168 (line in Coconut source)
        if _coconut_case_match_check_1:  #168 (line in Coconut source)
            byte_range = _coconut_match_set_name_byte_range  #168 (line in Coconut source)
        if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_15, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_15, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_15, _coconut.str_like_types)):  #168 (line in Coconut source)
            _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((byte_range, b""))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #168 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #168 (line in Coconut source)
        return _coconut_tail_call_of(Just)([*done, byte_range])  #168 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #169 (line in Coconut source)
        if TYPE_CHECKING or _coconut_case_fact_0:  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #169 (line in Coconut source)
                _coconut_match_set_name_byte_range = _coconut.unmatched  #169 (line in Coconut source)
                _coconut_match_set_name_rest = _coconut.unmatched  #169 (line in Coconut source)
                byte_range = _coconut.unmatched  #169 (line in Coconut source)
                rest = _coconut.unmatched  #169 (line in Coconut source)
            if (not TYPE_CHECKING or _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just))):  #169 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1) if TYPE_CHECKING or _coconut_match_temp_14 is not _coconut_case_match_to_1 else _coconut_case_match_to_1  # type: _coconut_matched_fields  #169 (line in Coconut source)
                if _coconut_match_temp_16 is not None:  #169 (line in Coconut source)
                    _coconut_match_temp_17 = _coconut_match_temp_16[0]  #169 (line in Coconut source)
                    if ((_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list) or _coconut.isinstance(_coconut_match_temp_17, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_17, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_17) == 2):  #169 (line in Coconut source)
                        _coconut_match_set_name_byte_range = _coconut_match_temp_17[0]  #169 (line in Coconut source)
                        _coconut_match_set_name_rest = _coconut_match_temp_17[1]  #169 (line in Coconut source)
                        _coconut_case_match_check_1 = True  #169 (line in Coconut source)
            if _coconut_case_match_check_1:  #169 (line in Coconut source)
                byte_range = _coconut_match_set_name_byte_range  #169 (line in Coconut source)
                rest = _coconut_match_set_name_rest  #169 (line in Coconut source)
            if _coconut_case_match_check_1 and not (rest.startswith(b",")):  #169 (line in Coconut source)
                _coconut_case_match_check_1 = False  #169 (line in Coconut source)

            if _coconut_case_match_check_1 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_17, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_17, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_17, _coconut.str_like_types)):  #169 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'case Just((byte_range, rest))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #169 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #169 (line in Coconut source)
            if TYPE_CHECKING:  #169 (line in Coconut source)
                assert rest.startswith(b",")  #169 (line in Coconut source)
            return _coconut_tail_call_of(_ranges)(  #169 (line in Coconut source)
                rest[1:], [*done, byte_range])  #170 (line in Coconut source)
    return nothing  #172 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_ranges)  #166 (line in Coconut source)


@_coconut_tco  #175 (line in Coconut source)
def parseByteRanges(header: bytes) -> Maybe[ByteRanges]:  #175 (line in Coconut source)
    """
    parseByteRanges :: ByteString -> Maybe ByteRanges
    -- from the value of a Range header
    """  #179 (line in Coconut source)
    return _coconut_tail_call_of((bind))(stripPrefix(b"bytes=", header), (lambda ranges: _ranges(ranges, [])))  #180 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(parseByteRanges)  #175 (line in Coconut source)


__all__ = [  #183 (line in Coconut source)
    "Header",  #184 (line in Coconut source)
    "HeaderName",  #185 (line in Coconut source)
    "RequestHeaders",  #186 (line in Coconut source)
    "ResponseHeaders",  #187 (line in Coconut source)
    "hAccept",  #188 (line in Coconut source)
    "hAcceptCharset",  #189 (line in Coconut source)
    "hAcceptEncoding",  #190 (line in Coconut source)
    "hAcceptLanguage",  #191 (line in Coconut source)
    "hAcceptRanges",  #192 (line in Coconut source)
    "hAge",  #193 (line in Coconut source)
    "hAllow",  #194 (line in Coconut source)
    "hAuthorization",  #195 (line in Coconut source)
    "hCacheControl",  #196 (line in Coconut source)
    "hConnection",  #197 (line in Coconut source)
    "hContentDisposition",  #198 (line in Coconut source)
    "hContentEncoding",  #199 (line in Coconut source)
    "hContentLanguage",  #200 (line in Coconut source)
    "hContentLength",  #201 (line in Coconut source)
    "hContentLocation",  #202 (line in Coconut source)
    "hContentMD5",  #203 (line in Coconut source)
    "hContentRange",  #204 (line in Coconut source)
    "hContentType",  #205 (line in Coconut source)
    "hCookie",  #206 (line in Coconut source)
    "hDate",  #207 (line in Coconut source)
    "hETag",  #208 (line in Coconut source)
    "hExpect",  #209 (line in Coconut source)
    "hExpires",  #210 (line in Coconut source)
    "hFrom",  #211 (line in Coconut source)
    "hHost",  #212 (line in Coconut source)
    "hIfMatch",  #213 (line in Coconut source)
    "hIfModifiedSince",  #214 (line in Coconut source)
    "hIfNoneMatch",  #215 (line in Coconut source)
    "hIfRange",  #216 (line in Coconut source)
    "hIfUnmodifiedSince",  #217 (line in Coconut source)
    "hLastModified",  #218 (line in Coconut source)
    "hLocation",  #219 (line in Coconut source)
    "hMaxForwards",  #220 (line in Coconut source)
    "hMIMEVersion",  #221 (line in Coconut source)
    "hOrigin",  #222 (line in Coconut source)
    "hPragma",  #223 (line in Coconut source)
    "hPrefer",  #224 (line in Coconut source)
    "hPreferenceApplied",  #225 (line in Coconut source)
    "hProxyAuthenticate",  #226 (line in Coconut source)
    "hProxyAuthorization",  #227 (line in Coconut source)
    "hRange",  #228 (line in Coconut source)
    "hReferer",  #229 (line in Coconut source)
    "hRetryAfter",  #230 (line in Coconut source)
    "hServer",  #231 (line in Coconut source)
    "hSetCookie",  #232 (line in Coconut source)
    "hTE",  #233 (line in Coconut source)
    "hTrailer",  #234 (line in Coconut source)
    "hTransferEncoding",  #235 (line in Coconut source)
    "hUpgrade",  #236 (line in Coconut source)
    "hUserAgent",  #237 (line in Coconut source)
    "hVary",  #238 (line in Coconut source)
    "hVia",  #239 (line in Coconut source)
    "hWWWAuthenticate",  #240 (line in Coconut source)
    "hWarning",  #241 (line in Coconut source)
    "ByteRange",  #242 (line in Coconut source)
    "ByteRangeFrom",  #243 (line in Coconut source)
    "ByteRangeFromTo",  #244 (line in Coconut source)
    "ByteRangeSuffix",  #245 (line in Coconut source)
    "renderByteRangeBuilder",  #246 (line in Coconut source)
    "renderByteRange",  #247 (line in Coconut source)
    "ByteRanges",  #248 (line in Coconut source)
    "renderByteRangesBuilder",  #249 (line in Coconut source)
    "renderByteRanges",  #250 (line in Coconut source)
    "parseByteRanges"]  #251 (line in Coconut source)
