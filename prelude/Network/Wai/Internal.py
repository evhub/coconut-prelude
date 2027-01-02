#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x789502b5

# Compiled with Coconut version 3.4.0-post_dev144
# This file was compiled from ../../../prelude-source/Network/Wai/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.Wai.Internal: what Network.Wai has, for the modules that it imports.
Request and Middleware are both types and modules of Network.Wai, and it has
to import the modules before the types for its names to be the types.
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



if TYPE_CHECKING:  #7 (line in Coconut source)
    import typing as T  #7 (line in Coconut source)
else:  #7 (line in Coconut source)
    try:  #7 (line in Coconut source)
        T = _coconut.typing  #7 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #7 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #7 (line in Coconut source)

from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.io import unIO  #9 (line in Coconut source)
from prelude.base.show import show  #10 (line in Coconut source)
from prelude.base.types import Just  #11 (line in Coconut source)
from prelude.base.types import Maybe  #11 (line in Coconut source)
from prelude.base.types import Nothing  #11 (line in Coconut source)
from prelude.base.types import Unit  #11 (line in Coconut source)
from prelude.base.types import nothing  #11 (line in Coconut source)
from prelude.Data.ByteString.Builder import Builder  #12 (line in Coconut source)
from prelude.Data.ByteString.Builder import byteString  #12 (line in Coconut source)
from prelude.Data.List import lookup  #13 (line in Coconut source)
from prelude.Data.Vault.Lazy import Vault  #14 (line in Coconut source)
from prelude.Data.Vault.Lazy import empty as _no_vault  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import RequestHeaders  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import ResponseHeaders  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import _to_header  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hHost  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hRange  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hReferer  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hUserAgent  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #24 (line in Coconut source)
from prelude.Network.HTTP.Types.URI import Query  #25 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #26 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http10  #26 (line in Coconut source)


# Requests:


class _coconut_union_RequestBodyLength(_coconut.union_base):  #32 (line in Coconut source)
    """
    data RequestBodyLength = ChunkedBody | KnownLength Word64
    """  #35 (line in Coconut source)
    __slots__ = ()  #32 (line in Coconut source)
    if TYPE_CHECKING:  #32 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ChunkedBody], _coconut.typing.Type[KnownLength]], ...]]'  #32 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_RequestBodyLength]]'  #32 (line in Coconut source)
    else:  #32 (line in Coconut source)
        _coconut_union_variants = ('ChunkedBody', 'KnownLength')  #32 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_RequestBodyLength = _coconut.class_named(_coconut_py_str('RequestBodyLength'))(_coconut_union_RequestBodyLength)  #32 (line in Coconut source)
class ChunkedBody(_coconut_union_RequestBodyLength, _coconut.collections.namedtuple("ChunkedBody", ()), _coconut.union_variant):  #36 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    _coconut_is_data = True  #36 (line in Coconut source)
    __match_args__ = ()  #36 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #36 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #36 (line in Coconut source)
    def __eq__(self, other):  #36 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #36 (line in Coconut source)
    def __hash__(self):  #36 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #36 (line in Coconut source)
    if not TYPE_CHECKING:  #36 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #36 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #36 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #36 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #36 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #36 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #36 (line in Coconut source)

class KnownLength(_coconut_union_RequestBodyLength, _coconut.NamedTuple("KnownLength", [("size", 'int')]), _coconut.union_variant):  #37 (line in Coconut source)
    __slots__ = ()  #37 (line in Coconut source)
    _coconut_is_data = True  #37 (line in Coconut source)
    __match_args__ = ('size',)  #37 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #37 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #37 (line in Coconut source)
    def __eq__(self, other):  #37 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #37 (line in Coconut source)
    def __hash__(self):  #37 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #37 (line in Coconut source)
    if not TYPE_CHECKING:  #37 (line in Coconut source)
        size: int  #37 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #37 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #37 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #37 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #37 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #37 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (size,) = _coconut.data_field_getters(1)  #37 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #37 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('size',))  #37 (line in Coconut source)


if TYPE_CHECKING:  #32 (line in Coconut source)
    RequestBodyLength: _coconut.typing.TypeAlias = ChunkedBody | KnownLength  #32 (line in Coconut source)
else:  #32 (line in Coconut source)
    _coconut_union_RequestBodyLength.__union_variants__ = (ChunkedBody, KnownLength)  #32 (line in Coconut source)
    _coconut_union_RequestBodyLength.__union__ = _coconut_union_RequestBodyLength  #32 (line in Coconut source)
    RequestBodyLength = _coconut_union_RequestBodyLength  #32 (line in Coconut source)

class SockAddr(_coconut.NamedTuple("SockAddr", [("host", 'str'), ("port", 'int')])):  #40 (line in Coconut source)
    """
    data SockAddr
    -- the address of whoever is on the other end of a connection
    """  #44 (line in Coconut source)

    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ('host', 'port')  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        host: str  #40 (line in Coconut source)
        port: int  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (host, port,) = _coconut.data_field_getters(2)  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

    def __show__(self) -> str:  #46 (line in Coconut source)
        return (f"[{self.host}]:{self.port}" if ":" in self.host else f"{self.host}:{self.port}")  #47 (line in Coconut source)


    @_coconut_tco  #50 (line in Coconut source)
    def __str__(self) -> str:  #50 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #50 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('host', 'port'))  #50 (line in Coconut source)

class Request(_coconut.NamedTuple("Request", [("requestMethod", 'bytes'), ("httpVersion", 'HttpVersion'), ("rawPathInfo", 'bytes'), ("rawQueryString", 'bytes'), ("requestHeaders", 'RequestHeaders'), ("isSecure", 'bool'), ("remoteHost", 'SockAddr'), ("pathInfo", '_coconut.typing.Sequence[str]'), ("queryString", 'Query'), ("requestBody", 'IO[bytes]'), ("vault", 'Vault'), ("requestBodyLength", 'RequestBodyLength'), ("requestSendEarlyHints", '_coconut.typing.Callable[[ResponseHeaders], IO[Unit]]')])):  #53 (line in Coconut source)
    """
    data Request = Request {requestMethod :: Method, rawPathInfo :: ByteString, pathInfo :: [Text], queryString :: Query, ...}
    -- pathInfo is the path's segments, decoded. requestBody gives the next
    --  piece of the body, or b"" at the end. The vault is for middleware to
    --  put things in for the application. requestSendEarlyHints sends headers
    --  before the response, such as links to what the page needs.
    """  #74 (line in Coconut source)

    __slots__ = ()  #53 (line in Coconut source)
    _coconut_is_data = True  #53 (line in Coconut source)
    __match_args__ = ('requestMethod', 'httpVersion', 'rawPathInfo', 'rawQueryString', 'requestHeaders', 'isSecure', 'remoteHost', 'pathInfo', 'queryString', 'requestBody', 'vault', 'requestBodyLength', 'requestSendEarlyHints')  #53 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #53 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #53 (line in Coconut source)
    def __eq__(self, other):  #53 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #53 (line in Coconut source)
    def __hash__(self):  #53 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        requestMethod: bytes  #53 (line in Coconut source)
        httpVersion: HttpVersion  #53 (line in Coconut source)
        rawPathInfo: bytes  #53 (line in Coconut source)
        rawQueryString: bytes  #53 (line in Coconut source)
        requestHeaders: RequestHeaders  #53 (line in Coconut source)
        isSecure: bool  #53 (line in Coconut source)
        remoteHost: SockAddr  #53 (line in Coconut source)
        pathInfo: _coconut.typing.Sequence[str]  #53 (line in Coconut source)
        queryString: Query  #53 (line in Coconut source)
        requestBody: IO[bytes]  #53 (line in Coconut source)
        vault: Vault  #53 (line in Coconut source)
        requestBodyLength: RequestBodyLength  #53 (line in Coconut source)
        requestSendEarlyHints: _coconut.typing.Callable[[ResponseHeaders], IO[Unit]]  #53 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #53 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #53 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #53 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #53 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestMethod, httpVersion, rawPathInfo, rawQueryString, requestHeaders, isSecure, remoteHost, pathInfo, queryString, requestBody, vault, requestBodyLength, requestSendEarlyHints,) = _coconut.data_field_getters(13)  #53 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #53 (line in Coconut source)
    def __new__(cls,  #53 (line in Coconut source)
        requestMethod: bytes=b"GET",  #54 (line in Coconut source)
        httpVersion: HttpVersion=http10,  #55 (line in Coconut source)
        rawPathInfo: bytes=b"",  #56 (line in Coconut source)
        rawQueryString: bytes=b"",  #57 (line in Coconut source)
        requestHeaders: RequestHeaders=[],  #58 (line in Coconut source)
        isSecure: bool=False,  #59 (line in Coconut source)
        remoteHost: SockAddr=SockAddr("0.0.0.0", 0),  #60 (line in Coconut source)
        pathInfo: _coconut.typing.Sequence[str]=[],  #61 (line in Coconut source)
        queryString: Query=[],  #62 (line in Coconut source)
        requestBody: IO[bytes]=IO.__pure__(b""),  #63 (line in Coconut source)
        vault: Vault=_no_vault,  #64 (line in Coconut source)
        requestBodyLength: RequestBodyLength=KnownLength(0),  #65 (line in Coconut source)
        requestSendEarlyHints: _coconut.typing.Callable[[ResponseHeaders], IO[Unit]]=const(IO.__pure__(()))):  #66 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestMethod, httpVersion, rawPathInfo, rawQueryString, requestHeaders, isSecure, remoteHost, pathInfo, queryString, requestBody, vault, requestBodyLength, requestSendEarlyHints))  #53 (line in Coconut source)
    if not TYPE_CHECKING:  #53 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9], 10: __new__.__defaults__[10], 11: __new__.__defaults__[11], 12: __new__.__defaults__[12]}  #53 (line in Coconut source)
        _field_defaults = {"requestMethod": __new__.__defaults__[0], "httpVersion": __new__.__defaults__[1], "rawPathInfo": __new__.__defaults__[2], "rawQueryString": __new__.__defaults__[3], "requestHeaders": __new__.__defaults__[4], "isSecure": __new__.__defaults__[5], "remoteHost": __new__.__defaults__[6], "pathInfo": __new__.__defaults__[7], "queryString": __new__.__defaults__[8], "requestBody": __new__.__defaults__[9], "vault": __new__.__defaults__[10], "requestBodyLength": __new__.__defaults__[11], "requestSendEarlyHints": __new__.__defaults__[12]}  #53 (line in Coconut source)

    @_coconut_tco  #76 (line in Coconut source)
    def _header(self, name: T.Any) -> Maybe[bytes]:  #76 (line in Coconut source)
        return _coconut_tail_call_of(lookup)(name, self.requestHeaders)  #76 (line in Coconut source)


    @property  #78 (line in Coconut source)
    @_coconut_tco  #79 (line in Coconut source)
    def requestHeaderHost(self) -> Maybe[bytes]:  #79 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hHost)  #79 (line in Coconut source)


    @property  #81 (line in Coconut source)
    @_coconut_tco  #82 (line in Coconut source)
    def requestHeaderRange(self) -> Maybe[bytes]:  #82 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hRange)  #82 (line in Coconut source)


    @property  #84 (line in Coconut source)
    @_coconut_tco  #85 (line in Coconut source)
    def requestHeaderReferer(self) -> Maybe[bytes]:  #85 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hReferer)  #85 (line in Coconut source)


    @property  #87 (line in Coconut source)
    @_coconut_tco  #88 (line in Coconut source)
    def requestHeaderUserAgent(self) -> Maybe[bytes]:  #88 (line in Coconut source)
        return _coconut_tail_call_of(self._header)(hUserAgent)  #88 (line in Coconut source)


    def __show__(self) -> str:  #90 (line in Coconut source)
        _coconut_where_hidden_0 = {"requestBody": "<IO ByteString>", "vault": "<Vault>"}  #92 (line in Coconut source)
        _coconut_where_shown_0 = [  #93 (line in Coconut source)
            (name, _coconut_where_hidden_0[name] if name in _coconut_where_hidden_0 else show(x))  #94 (line in Coconut source)
            for name, x in zip(self._fields, self)  #95 (line in Coconut source)
            if name != "requestSendEarlyHints"]  #96 (line in Coconut source)

        return "Request {" + ", ".join([f"{name} = {text}" for name, text in _coconut_where_shown_0]) + "}"  #91 (line in Coconut source)


    @_coconut_tco  #99 (line in Coconut source)
    def __repr__(self) -> str:  #99 (line in Coconut source)
        return _coconut_tail_call_of(self.__show__)()  #99 (line in Coconut source)


    #: defaultRequest :: Request
    #: -- for tests

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestMethod', 'httpVersion', 'rawPathInfo', 'rawQueryString', 'requestHeaders', 'isSecure', 'remoteHost', 'pathInfo', 'queryString', 'requestBody', 'vault', 'requestBodyLength', 'requestSendEarlyHints'))  #99 (line in Coconut source)

defaultRequest: Request = Request()  #104 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #104 (line in Coconut source)


def getRequestBodyChunk(req: Request) -> IO[bytes]:  #107 (line in Coconut source)
    """
    getRequestBodyChunk :: Request -> IO ByteString
    -- the next piece of the body, or b"" at the end
    """  #111 (line in Coconut source)
    return req.requestBody  #112 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(getRequestBodyChunk)  #107 (line in Coconut source)


@_coconut_tco  #115 (line in Coconut source)
def setRequestBodyChunks(chunks: IO[bytes], req: Request) -> Request:  #115 (line in Coconut source)
    """
    setRequestBodyChunks :: IO ByteString -> Request -> Request
    """  #118 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestBody=chunks)  #119 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(setRequestBodyChunks)  #115 (line in Coconut source)


@_coconut_tco  #122 (line in Coconut source)
def consumeRequestBodyStrict(req: Request) -> IO[bytes]:  #122 (line in Coconut source)
    """
    consumeRequestBodyStrict :: Request -> IO ByteString
    -- all of the body. Nothing can read it again afterward (unless
    --  setRequestBodyChunks puts it back), and it might be too big for
    --  memory: see Network.Wai.Middleware.RequestSizeLimit.
    """  #128 (line in Coconut source)
    return _coconut_tail_call_of(IO)(lambda: (b"".join)(iter(lambda: unIO(req.requestBody), b"")))  #129 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(consumeRequestBodyStrict)  #122 (line in Coconut source)


strictRequestBody = consumeRequestBodyStrict  #132 (line in Coconut source)
consumeRequestBodyLazy = consumeRequestBodyStrict  #133 (line in Coconut source)
lazyRequestBody = consumeRequestBodyStrict  #134 (line in Coconut source)


@_coconut_tco  #137 (line in Coconut source)
def mapRequestHeaders(func: _coconut.typing.Callable[[RequestHeaders], RequestHeaders], req: Request) -> Request:  #137 (line in Coconut source)
    """
    mapRequestHeaders :: (RequestHeaders -> RequestHeaders) -> Request -> Request
    """  #140 (line in Coconut source)
    return _coconut_tail_call_of(req._replace)(requestHeaders=func(req.requestHeaders))  #141 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(mapRequestHeaders)  #137 (line in Coconut source)


class FilePart(_coconut.NamedTuple("FilePart", [("filePartOffset", 'int'), ("filePartByteCount", 'int'), ("filePartFileSize", 'int')])):  #147 (line in Coconut source)
    """
    data FilePart = FilePart {filePartOffset :: Integer, filePartByteCount :: Integer, filePartFileSize :: Integer}
    """  #150 (line in Coconut source)
    __slots__ = ()  #147 (line in Coconut source)
    _coconut_is_data = True  #147 (line in Coconut source)
    __match_args__ = ('filePartOffset', 'filePartByteCount', 'filePartFileSize')  #147 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #147 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #147 (line in Coconut source)
    def __eq__(self, other):  #147 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #147 (line in Coconut source)
    def __hash__(self):  #147 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #147 (line in Coconut source)
    if not TYPE_CHECKING:  #147 (line in Coconut source)
        filePartOffset: int  #147 (line in Coconut source)
        filePartByteCount: int  #147 (line in Coconut source)
        filePartFileSize: int  #147 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #147 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #147 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #147 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #147 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #147 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (filePartOffset, filePartByteCount, filePartFileSize,) = _coconut.data_field_getters(3)  #147 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #147 (line in Coconut source)
    __record_syntax__ = True  #151 (line in Coconut source)


    #: type StreamingBody = (Builder -> IO ()) -> IO () -> IO ()
    #: -- given a way to send something (a Builder, or here bytes), and one to
    #: --  flush what's been sent
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('filePartOffset', 'filePartByteCount', 'filePartFileSize'))  #151 (line in Coconut source)

if TYPE_CHECKING:  #157 (line in Coconut source)
    StreamingBody = _coconut.TypeAliasType("StreamingBody", '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut.Union[Builder, bytes]], IO[Unit]], IO[Unit]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #157 (line in Coconut source)
else:  #157 (line in Coconut source)
    StreamingBody = _coconut_type_alias('StreamingBody', '_coconut.typing.Callable[[_coconut.typing.Callable[[_coconut.Union[Builder, bytes]], IO[Unit]], IO[Unit]], IO[T.Any]]', _coconut.globals())  #157 (line in Coconut source)



class _coconut_union_Response(_coconut.union_base):  #160 (line in Coconut source)
    """
    data Response
        = ResponseFile Status ResponseHeaders FilePath (Maybe FilePart)
        | ResponseBuilder Status ResponseHeaders Builder
        | ResponseStream Status ResponseHeaders StreamingBody
        | ResponseRaw (IO ByteString -> (ByteString -> IO ()) -> IO ()) Response
    -- see responseFile, responseBuilder, responseLBS, responseStream, and
    --  responseRaw
    """  #169 (line in Coconut source)

    __slots__ = ()  #160 (line in Coconut source)
    if TYPE_CHECKING:  #160 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[ResponseFile], _coconut.typing.Type[ResponseBuilder], _coconut.typing.Type[ResponseStream], _coconut.typing.Type[ResponseRaw]], ...]]'  #160 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Response]]'  #160 (line in Coconut source)
    else:  #160 (line in Coconut source)
        _coconut_union_variants = ('ResponseFile', 'ResponseBuilder', 'ResponseStream', 'ResponseRaw')  #160 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Response = _coconut.class_named(_coconut_py_str('Response'))(_coconut_union_Response)  #160 (line in Coconut source)
class ResponseFile(_coconut_union_Response, _coconut.NamedTuple("ResponseFile", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("path", 'str'), ("part", 'Maybe[FilePart]')]), _coconut.union_variant):  #171 (line in Coconut source)
    __slots__ = ()  #171 (line in Coconut source)
    _coconut_is_data = True  #171 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'path', 'part')  #171 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #171 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #171 (line in Coconut source)
    def __eq__(self, other):  #171 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #171 (line in Coconut source)
    def __hash__(self):  #171 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #171 (line in Coconut source)
    if not TYPE_CHECKING:  #171 (line in Coconut source)
        status: Status  #171 (line in Coconut source)
        headers: ResponseHeaders  #171 (line in Coconut source)
        path: str  #171 (line in Coconut source)
        part: Maybe[FilePart]  #171 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #171 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #171 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #171 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #171 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #171 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, path, part,) = _coconut.data_field_getters(4)  #171 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #171 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'path', 'part'))  #171 (line in Coconut source)

class ResponseBuilder(_coconut_union_Response, _coconut.NamedTuple("ResponseBuilder", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("builder", 'Builder')]), _coconut.union_variant):  #178 (line in Coconut source)
    __slots__ = ()  #178 (line in Coconut source)
    _coconut_is_data = True  #178 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'builder')  #178 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #178 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #178 (line in Coconut source)
    def __eq__(self, other):  #178 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #178 (line in Coconut source)
    def __hash__(self):  #178 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #178 (line in Coconut source)
    if not TYPE_CHECKING:  #178 (line in Coconut source)
        status: Status  #178 (line in Coconut source)
        headers: ResponseHeaders  #178 (line in Coconut source)
        builder: Builder  #178 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #178 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #178 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #178 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #178 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #178 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, builder,) = _coconut.data_field_getters(3)  #178 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #178 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'builder'))  #178 (line in Coconut source)
class ResponseStream(_coconut_union_Response, _coconut.NamedTuple("ResponseStream", [("status", 'Status'), ("headers", 'ResponseHeaders'), ("body", 'StreamingBody')]), _coconut.union_variant):  #179 (line in Coconut source)
    __slots__ = ()  #179 (line in Coconut source)
    _coconut_is_data = True  #179 (line in Coconut source)
    __match_args__ = ('status', 'headers', 'body')  #179 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #179 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #179 (line in Coconut source)
    def __eq__(self, other):  #179 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #179 (line in Coconut source)
    def __hash__(self):  #179 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #179 (line in Coconut source)
    if not TYPE_CHECKING:  #179 (line in Coconut source)
        status: Status  #179 (line in Coconut source)
        headers: ResponseHeaders  #179 (line in Coconut source)
        body: StreamingBody  #179 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #179 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #179 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #179 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #179 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #179 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (status, headers, body,) = _coconut.data_field_getters(3)  #179 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #179 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('status', 'headers', 'body'))  #179 (line in Coconut source)

class ResponseRaw(_coconut_union_Response, _coconut.NamedTuple("ResponseRaw", [("raw", '_coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]]'), ("fallback", 'Response')]), _coconut.union_variant):  #181 (line in Coconut source)
    __slots__ = ()  #181 (line in Coconut source)
    _coconut_is_data = True  #181 (line in Coconut source)
    __match_args__ = ('raw', 'fallback')  #181 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #181 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #181 (line in Coconut source)
    def __eq__(self, other):  #181 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #181 (line in Coconut source)
    def __hash__(self):  #181 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #181 (line in Coconut source)
    if not TYPE_CHECKING:  #181 (line in Coconut source)
        raw: _coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]]  #181 (line in Coconut source)
        fallback: Response  #181 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #181 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #181 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #181 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #181 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #181 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (raw, fallback,) = _coconut.data_field_getters(2)  #181 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #181 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('raw', 'fallback'))  #181 (line in Coconut source)


if TYPE_CHECKING:  #160 (line in Coconut source)
    Response: _coconut.typing.TypeAlias = ResponseFile | ResponseBuilder | ResponseStream | ResponseRaw  #160 (line in Coconut source)
else:  #160 (line in Coconut source)
    _coconut_union_Response.__union_variants__ = (ResponseFile, ResponseBuilder, ResponseStream, ResponseRaw)  #160 (line in Coconut source)
    _coconut_union_Response.__union__ = _coconut_union_Response  #160 (line in Coconut source)
    Response = _coconut_union_Response  #160 (line in Coconut source)

class ResponseReceived(_coconut.collections.namedtuple("ResponseReceived", ())):  #187 (line in Coconut source)
    """
    data ResponseReceived
    -- what respond gives, so that an application has to call it
    """  #191 (line in Coconut source)


    #: type Application = Request -> (Response -> IO ResponseReceived) -> IO ResponseReceived
    __slots__ = ()  #187 (line in Coconut source)
    _coconut_is_data = True  #187 (line in Coconut source)
    __match_args__ = ()  #187 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #187 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #187 (line in Coconut source)
    def __eq__(self, other):  #187 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #187 (line in Coconut source)
    def __hash__(self):  #187 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #187 (line in Coconut source)
    if not TYPE_CHECKING:  #187 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #187 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #187 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #187 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #187 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #187 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #187 (line in Coconut source)

if TYPE_CHECKING:  #195 (line in Coconut source)
    Application = _coconut.TypeAliasType("Application", '_coconut.typing.Callable[[Request, _coconut.typing.Callable[[Response], IO[ResponseReceived]]], IO[ResponseReceived]]')  # type: _coconut.typing.TypeAlias  #195 (line in Coconut source)
else:  #195 (line in Coconut source)
    Application = _coconut_type_alias('Application', '_coconut.typing.Callable[[Request, _coconut.typing.Callable[[Response], IO[ResponseReceived]]], IO[ResponseReceived]]', _coconut.globals())  #195 (line in Coconut source)

#: type Middleware = Application -> Application
if TYPE_CHECKING:  #197 (line in Coconut source)
    Middleware = _coconut.TypeAliasType("Middleware", '_coconut.typing.Callable[[Application], Application]')  # type: _coconut.typing.TypeAlias  #197 (line in Coconut source)
else:  #197 (line in Coconut source)
    Middleware = _coconut_type_alias('Middleware', '_coconut.typing.Callable[[Application], Application]', _coconut.globals())  #197 (line in Coconut source)



def _headers(headers: _coconut.typing.Iterable[T.Any]) -> ResponseHeaders:  #200 (line in Coconut source)
    return ((list)(  #203 (line in Coconut source)
        (map)(_to_header, headers)))  #202 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_headers)  #200 (line in Coconut source)


def responseFile(  #207 (line in Coconut source)
    status: Status,  #208 (line in Coconut source)
    headers: _coconut.typing.Iterable[T.Any],  #209 (line in Coconut source)
    path: str,  #210 (line in Coconut source)
    part: Maybe[FilePart]=nothing  #211 (line in Coconut source)
    ) -> Response:  #212 (line in Coconut source)
    """
    responseFile :: Status -> ResponseHeaders -> FilePath -> Maybe FilePart -> Response
    -- a file, or part of one. If it's all of it, Warp also deals with
    --  requests for a range, or for the file if it's changed since some time.
    """  #217 (line in Coconut source)
    return ResponseFile(status, _headers(headers), path, part)  #218 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseFile)  #207 (line in Coconut source)


def responseBuilder(status: Status, headers: _coconut.typing.Iterable[T.Any], builder: Builder) -> Response:  #221 (line in Coconut source)
    """
    responseBuilder :: Status -> ResponseHeaders -> Builder -> Response
    """  #224 (line in Coconut source)
    return ResponseBuilder(status, _headers(headers), builder)  #225 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseBuilder)  #221 (line in Coconut source)


def responseLBS(status: Status, headers: _coconut.typing.Iterable[T.Any], body: bytes) -> Response:  #228 (line in Coconut source)
    """
    responseLBS :: Status -> ResponseHeaders -> ByteString -> Response
    -- the names of the headers can be strs, as with OverloadedStrings
    """  #232 (line in Coconut source)
    return ResponseBuilder(status, _headers(headers), byteString(body))  #233 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseLBS)  #228 (line in Coconut source)


def responseStream(status: Status, headers: _coconut.typing.Iterable[T.Any], body: StreamingBody) -> Response:  #236 (line in Coconut source)
    """
    responseStream :: Status -> ResponseHeaders -> StreamingBody -> Response
    -- sent as it's made, such as
    --  responseStream(status200, [], (write, flush) => mapM_(n => write(b"%d\\n" % n), range(10**6)))
    """  #241 (line in Coconut source)
    return ResponseStream(status, _headers(headers), body)  #242 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseStream)  #236 (line in Coconut source)


def responseRaw(  #245 (line in Coconut source)
    raw: _coconut.typing.Callable[[IO[bytes], _coconut.typing.Callable[[bytes], IO[Unit]]], IO[T.Any]],  #246 (line in Coconut source)
    fallback: Response  #247 (line in Coconut source)
    ) -> Response:  #248 (line in Coconut source)
    """
    responseRaw :: (IO ByteString -> (ByteString -> IO ()) -> IO ()) -> Response -> Response
    -- takes over the connection, given ways to receive and send bytes. A
    --  server that can't do that uses the other response.
    """  #253 (line in Coconut source)
    return ResponseRaw(raw, fallback)  #254 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseRaw)  #245 (line in Coconut source)


if TYPE_CHECKING:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    def responseStatus(res: Response) -> Status:  #257 (line in Coconut source)
        """
    responseStatus :: Response -> Status
    """  #257 (line in Coconut source)

        if _coconut.isinstance(res, ResponseRaw):  #262 (line in Coconut source)
            fallback = res.fallback  #262 (line in Coconut source)
            return responseStatus(fallback)  #262 (line in Coconut source)
        return T.cast(T.Any, res).status  #263 (line in Coconut source)


else:  #257 (line in Coconut source)
    @_coconut_tco  #257 (line in Coconut source)
    @_coconut_match_params('0 res', {"res": 'Response', "return": 'Status'})  #257 (line in Coconut source)
    def responseStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #257 (line in Coconut source)
        """
    responseStatus :: Response -> Status
    """  #257 (line in Coconut source)
        while True:  #257 (line in Coconut source)

            _coconut_match_check_0 = False  # type: _coconut.bool  #257 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #257 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #257 (line in Coconut source)
            if not _coconut_match_check_0:  #262 (line in Coconut source)
                if _coconut_match_args_len == 1:  #262 (line in Coconut source)
                    _coconut_match_temp_0 = _coconut_match_args[0]  #262 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_0, ResponseRaw):  #262 (line in Coconut source)
                        _coconut_match_temp_1 = _coconut_match_temp_0 if _coconut_type(_coconut_match_temp_0) is ResponseRaw and _coconut.len(_coconut_match_temp_0) == 2 else _coconut_match_data_fields(_coconut_match_temp_0, ResponseRaw, 'ResponseRaw', 2)  #262 (line in Coconut source)
                        if _coconut_match_temp_1 is not None:  #262 (line in Coconut source)
                            _coconut_match_set_name_fallback = _coconut_match_temp_1[1]  #262 (line in Coconut source)
                            if not _coconut_match_kwargs:  #262 (line in Coconut source)
                                _coconut_match_check_0 = True  #262 (line in Coconut source)
                if _coconut_match_check_0:  #262 (line in Coconut source)
                    fallback = _coconut_match_set_name_fallback  #262 (line in Coconut source)

                    try:  #262 (line in Coconut source)
                        _coconut_tre_check_0 = responseStatus is _coconut_recursive_func_0  #262 (line in Coconut source)
                    except _coconut.NameError:  #262 (line in Coconut source)
                        _coconut_tre_check_0 = False  #262 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #262 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (fallback,), {}  #262 (line in Coconut source)
                        continue  #262 (line in Coconut source)
                    else:  #262 (line in Coconut source)
                        return _coconut_tail_call_of(responseStatus)(fallback)  #262 (line in Coconut source)


            if not _coconut_match_check_0:  #263 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("res" in _coconut_match_kwargs)):  #263 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("res")  #263 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_2  #263 (line in Coconut source)
                    if not _coconut_match_kwargs:  #263 (line in Coconut source)
                        _coconut_match_check_0 = True  #263 (line in Coconut source)
                if _coconut_match_check_0:  #263 (line in Coconut source)
                    res = _coconut_match_set_name_res  #263 (line in Coconut source)

                    return T.cast(T.Any, res).status  #263 (line in Coconut source)



            if _coconut_match_check_0 is False:  #257 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def responseStatus', _coconut_match_args, _coconut_match_kwargs)  #257 (line in Coconut source)
            return None  #257 (line in Coconut source)

    _coconut_recursive_func_0 = responseStatus  #257 (line in Coconut source)



if TYPE_CHECKING:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    def responseHeaders(res: Response) -> ResponseHeaders:  #266 (line in Coconut source)
        """
    responseHeaders :: Response -> ResponseHeaders
    """  #266 (line in Coconut source)

        if _coconut.isinstance(res, ResponseRaw):  #271 (line in Coconut source)
            fallback = res.fallback  #271 (line in Coconut source)
            return responseHeaders(fallback)  #271 (line in Coconut source)
        return T.cast(T.Any, res).headers  #272 (line in Coconut source)


else:  #266 (line in Coconut source)
    @_coconut_tco  #266 (line in Coconut source)
    @_coconut_match_params('0 res', {"res": 'Response', "return": 'ResponseHeaders'})  #266 (line in Coconut source)
    def responseHeaders(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #266 (line in Coconut source)
        """
    responseHeaders :: Response -> ResponseHeaders
    """  #266 (line in Coconut source)
        while True:  #266 (line in Coconut source)

            _coconut_match_check_1 = False  # type: _coconut.bool  #266 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #266 (line in Coconut source)

            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #266 (line in Coconut source)
            if not _coconut_match_check_1:  #271 (line in Coconut source)
                if _coconut_match_args_len == 1:  #271 (line in Coconut source)
                    _coconut_match_temp_3 = _coconut_match_args[0]  #271 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_3, ResponseRaw):  #271 (line in Coconut source)
                        _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is ResponseRaw and _coconut.len(_coconut_match_temp_3) == 2 else _coconut_match_data_fields(_coconut_match_temp_3, ResponseRaw, 'ResponseRaw', 2)  #271 (line in Coconut source)
                        if _coconut_match_temp_4 is not None:  #271 (line in Coconut source)
                            _coconut_match_set_name_fallback = _coconut_match_temp_4[1]  #271 (line in Coconut source)
                            if not _coconut_match_kwargs:  #271 (line in Coconut source)
                                _coconut_match_check_1 = True  #271 (line in Coconut source)
                if _coconut_match_check_1:  #271 (line in Coconut source)
                    fallback = _coconut_match_set_name_fallback  #271 (line in Coconut source)

                    try:  #271 (line in Coconut source)
                        _coconut_tre_check_0 = responseHeaders is _coconut_recursive_func_1  #271 (line in Coconut source)
                    except _coconut.NameError:  #271 (line in Coconut source)
                        _coconut_tre_check_0 = False  #271 (line in Coconut source)
                    if not TYPE_CHECKING and _coconut_tre_check_0:  #271 (line in Coconut source)
                        (_coconut_match_args, _coconut_match_kwargs,) = (fallback,), {}  #271 (line in Coconut source)
                        continue  #271 (line in Coconut source)
                    else:  #271 (line in Coconut source)
                        return _coconut_tail_call_of(responseHeaders)(fallback)  #271 (line in Coconut source)


            if not _coconut_match_check_1:  #272 (line in Coconut source)
                if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("res" in _coconut_match_kwargs)):  #272 (line in Coconut source)
                    _coconut_match_temp_5 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("res")  #272 (line in Coconut source)
                    _coconut_match_set_name_res = _coconut_match_temp_5  #272 (line in Coconut source)
                    if not _coconut_match_kwargs:  #272 (line in Coconut source)
                        _coconut_match_check_1 = True  #272 (line in Coconut source)
                if _coconut_match_check_1:  #272 (line in Coconut source)
                    res = _coconut_match_set_name_res  #272 (line in Coconut source)

                    return T.cast(T.Any, res).headers  #272 (line in Coconut source)



            if _coconut_match_check_1 is False:  #266 (line in Coconut source)
                raise _coconut_FunctionMatchError('case def responseHeaders', _coconut_match_args, _coconut_match_kwargs)  #266 (line in Coconut source)
            return None  #266 (line in Coconut source)

    _coconut_recursive_func_1 = responseHeaders  #266 (line in Coconut source)



if TYPE_CHECKING:  #275 (line in Coconut source)
    def mapResponseHeaders(func: _coconut.typing.Callable[[ResponseHeaders], ResponseHeaders], res: Response) -> Response:  #275 (line in Coconut source)
        """
    mapResponseHeaders :: (ResponseHeaders -> ResponseHeaders) -> Response -> Response
    """  #275 (line in Coconut source)

        if _coconut.isinstance(res, ResponseRaw):  #280 (line in Coconut source)
            raw = res.raw  #280 (line in Coconut source)
            fallback = res.fallback  #280 (line in Coconut source)
            return ResponseRaw(  #280 (line in Coconut source)
                raw, mapResponseHeaders(func, fallback))  #281 (line in Coconut source)
        return T.cast(T.Any, res)._replace(  #283 (line in Coconut source)
            headers=_headers(func(responseHeaders(res))))  #284 (line in Coconut source)


else:  #275 (line in Coconut source)
    @_coconut_match_params('0 func, res', {"func": '_coconut.typing.Callable[[ResponseHeaders], ResponseHeaders]', "res": 'Response', "return": 'Response'})  #275 (line in Coconut source)
    def mapResponseHeaders(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #275 (line in Coconut source)
        """
    mapResponseHeaders :: (ResponseHeaders -> ResponseHeaders) -> Response -> Response
    """  #275 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #275 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #275 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #275 (line in Coconut source)
        if not _coconut_match_check_2:  #280 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #280 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #280 (line in Coconut source)
                _coconut_match_temp_6 = _coconut_match_args[1]  #280 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_6, ResponseRaw):  #280 (line in Coconut source)
                    _coconut_match_temp_7 = _coconut_match_temp_6 if _coconut_type(_coconut_match_temp_6) is ResponseRaw and _coconut.len(_coconut_match_temp_6) == 2 else _coconut_match_data_fields(_coconut_match_temp_6, ResponseRaw, 'ResponseRaw', 2)  #280 (line in Coconut source)
                    if _coconut_match_temp_7 is not None:  #280 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_7[0]  #280 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_7[1]  #280 (line in Coconut source)
                        if not _coconut_match_kwargs:  #280 (line in Coconut source)
                            _coconut_match_check_2 = True  #280 (line in Coconut source)
            if _coconut_match_check_2:  #280 (line in Coconut source)
                func = _coconut_match_set_name_func  #280 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #280 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #280 (line in Coconut source)

                return ResponseRaw(  #280 (line in Coconut source)
                    raw, mapResponseHeaders(func, fallback))  #281 (line in Coconut source)

        if not _coconut_match_check_2:  #283 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #283 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #283 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #283 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_8  #283 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_9  #283 (line in Coconut source)
                if not _coconut_match_kwargs:  #283 (line in Coconut source)
                    _coconut_match_check_2 = True  #283 (line in Coconut source)
            if _coconut_match_check_2:  #283 (line in Coconut source)
                func = _coconut_match_set_name_func  #283 (line in Coconut source)
                res = _coconut_match_set_name_res  #283 (line in Coconut source)

                return T.cast(T.Any, res)._replace(  #283 (line in Coconut source)
                    headers=_headers(func(responseHeaders(res))))  #284 (line in Coconut source)



        if _coconut_match_check_2 is False:  #275 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapResponseHeaders', _coconut_match_args, _coconut_match_kwargs)  #275 (line in Coconut source)




if TYPE_CHECKING:  #288 (line in Coconut source)
    def mapResponseStatus(func: _coconut.typing.Callable[[Status], Status], res: Response) -> Response:  #288 (line in Coconut source)
        """
    mapResponseStatus :: (Status -> Status) -> Response -> Response
    """  #288 (line in Coconut source)

        if _coconut.isinstance(res, ResponseRaw):  #293 (line in Coconut source)
            raw = res.raw  #293 (line in Coconut source)
            fallback = res.fallback  #293 (line in Coconut source)
            return ResponseRaw(  #293 (line in Coconut source)
                raw, mapResponseStatus(func, fallback))  #294 (line in Coconut source)
        return T.cast(T.Any, res)._replace(status=func(responseStatus(res)))  #296 (line in Coconut source)


else:  #288 (line in Coconut source)
    @_coconut_match_params('0 func, res', {"func": '_coconut.typing.Callable[[Status], Status]', "res": 'Response', "return": 'Response'})  #288 (line in Coconut source)
    def mapResponseStatus(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #288 (line in Coconut source)
        """
    mapResponseStatus :: (Status -> Status) -> Response -> Response
    """  #288 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #288 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #288 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #288 (line in Coconut source)
        if not _coconut_match_check_3:  #293 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len == 2) and ("func" not in _coconut_match_kwargs):  #293 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_args[0]  #293 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1]  #293 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_10, ResponseRaw):  #293 (line in Coconut source)
                    _coconut_match_temp_11 = _coconut_match_temp_10 if _coconut_type(_coconut_match_temp_10) is ResponseRaw and _coconut.len(_coconut_match_temp_10) == 2 else _coconut_match_data_fields(_coconut_match_temp_10, ResponseRaw, 'ResponseRaw', 2)  #293 (line in Coconut source)
                    if _coconut_match_temp_11 is not None:  #293 (line in Coconut source)
                        _coconut_match_set_name_raw = _coconut_match_temp_11[0]  #293 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_11[1]  #293 (line in Coconut source)
                        if not _coconut_match_kwargs:  #293 (line in Coconut source)
                            _coconut_match_check_3 = True  #293 (line in Coconut source)
            if _coconut_match_check_3:  #293 (line in Coconut source)
                func = _coconut_match_set_name_func  #293 (line in Coconut source)
                raw = _coconut_match_set_name_raw  #293 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #293 (line in Coconut source)

                return ResponseRaw(  #293 (line in Coconut source)
                    raw, mapResponseStatus(func, fallback))  #294 (line in Coconut source)

        if not _coconut_match_check_3:  #296 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("func" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("res" in _coconut_match_kwargs)):  #296 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("func")  #296 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("res")  #296 (line in Coconut source)
                _coconut_match_set_name_func = _coconut_match_temp_12  #296 (line in Coconut source)
                _coconut_match_set_name_res = _coconut_match_temp_13  #296 (line in Coconut source)
                if not _coconut_match_kwargs:  #296 (line in Coconut source)
                    _coconut_match_check_3 = True  #296 (line in Coconut source)
            if _coconut_match_check_3:  #296 (line in Coconut source)
                func = _coconut_match_set_name_func  #296 (line in Coconut source)
                res = _coconut_match_set_name_res  #296 (line in Coconut source)

                return T.cast(T.Any, res)._replace(status=func(responseStatus(res)))  #296 (line in Coconut source)



        if _coconut_match_check_3 is False:  #288 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def mapResponseStatus', _coconut_match_args, _coconut_match_kwargs)  #288 (line in Coconut source)




def _pieces_of(path: str, part: Maybe[FilePart]) -> _coconut.typing.Iterable[bytes]:  #299 (line in Coconut source)
    """A file, or part of one, in pieces."""  #300 (line in Coconut source)
    with open(path, "rb") as f:  #301 (line in Coconut source)
        _coconut_case_match_to_0 = part  #302 (line in Coconut source)
        _coconut_case_match_check_0 = False  # type: _coconut.bool  #303 (line in Coconut source)
        if TYPE_CHECKING:  #303 (line in Coconut source)
            _coconut_case_match_to_0_orig = _coconut_case_match_to_0  #303 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_0, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #303 (line in Coconut source)
            _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_0, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #303 (line in Coconut source)
            if _coconut_match_temp_14 is not None:  #303 (line in Coconut source)
                _coconut_case_match_check_0 = True  #303 (line in Coconut source)
        if _coconut_case_match_check_0 is True:  #303 (line in Coconut source)
            yield from iter(lambda: f.read(65536), b"")  #304 (line in Coconut source)
        if _coconut_case_match_check_0 is False:  #305 (line in Coconut source)
            if TYPE_CHECKING:  #305 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #305 (line in Coconut source)
                _coconut_match_set_name_offset = _coconut.unmatched  #305 (line in Coconut source)
                _coconut_match_set_name_size = _coconut.unmatched  #305 (line in Coconut source)
                offset = _coconut.unmatched  #305 (line in Coconut source)
                size = _coconut.unmatched  #305 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_0, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #305 (line in Coconut source)
                _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_0, Just, 'Just', 1)  # type: _coconut_matched_fields  #305 (line in Coconut source)
                if _coconut_match_temp_15 is not None:  #305 (line in Coconut source)
                    _coconut_match_temp_16 = _coconut_match_temp_15[0]  #305 (line in Coconut source)
                    if _coconut.isinstance(_coconut_match_temp_16, FilePart):  #305 (line in Coconut source)
                        _coconut_match_temp_17 = _coconut_match_temp_16 if _coconut_type(_coconut_match_temp_16) is FilePart and _coconut.len(_coconut_match_temp_16) == 3 else _coconut_match_data_fields(_coconut_match_temp_16, FilePart, 'FilePart', 3)  #305 (line in Coconut source)
                        if _coconut_match_temp_17 is not None:  #305 (line in Coconut source)
                            _coconut_match_set_name_offset = _coconut_match_temp_17[0]  #305 (line in Coconut source)
                            _coconut_match_set_name_size = _coconut_match_temp_17[1]  #305 (line in Coconut source)
                            _coconut_case_match_check_0 = True  #305 (line in Coconut source)
            if _coconut_case_match_check_0:  #305 (line in Coconut source)
                offset = _coconut_match_set_name_offset  #305 (line in Coconut source)
                size = _coconut_match_set_name_size  #305 (line in Coconut source)
            if _coconut_case_match_check_0 is True:  #305 (line in Coconut source)
                f.seek(offset)  #306 (line in Coconut source)
                yield from unfold(  #307 (line in Coconut source)
                    lambda left: (piece, left - len(piece)) if left and (  #308 (line in Coconut source)
                        piece := f.read(min(left, 65536))  #309 (line in Coconut source)
                    ) else None,  #310 (line in Coconut source)
                    size)  #311 (line in Coconut source)


        if _coconut_case_match_check_0 is False:  #302 (line in Coconut source)
            if TYPE_CHECKING:  #302 (line in Coconut source)
                _coconut_case_match_to_0 = _coconut_case_match_to_0_orig  #302 (line in Coconut source)
                if _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #302 (line in Coconut source)
                    _coconut.match_already_handled()  #302 (line in Coconut source)
                elif _coconut.isinstance(_coconut_case_match_to_0, _coconut.unhandled_data_type(Just, 1)[0] or Just):  #302 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #302 (line in Coconut source)
                    _coconut_exhaustiveness_field_0 = _coconut.data_fields_tuple(_coconut.fields_of(Just)(_coconut_case_match_to_0))[0]  #302 (line in Coconut source)
                    if _coconut.isinstance(_coconut_exhaustiveness_field_0, FilePart):  #302 (line in Coconut source)
                        _coconut.match_already_handled()  #302 (line in Coconut source)
                    else:  #302 (line in Coconut source)
                        _coconut.match_must_be_total(_coconut_exhaustiveness_field_0)  #302 (line in Coconut source)
                        _coconut.match_unhandled(_coconut_exhaustiveness_field_0)  #302 (line in Coconut source)
                else:  #302 (line in Coconut source)
                    _coconut.match_must_be_total(_coconut_case_match_to_0)  #302 (line in Coconut source)
                    _coconut.match_unhandled(_coconut_case_match_to_0)  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_pieces_of)  #299 (line in Coconut source)


def _stream_file(path: str, part: Maybe[FilePart]) -> StreamingBody:  #315 (line in Coconut source)
    return lambda write, _flush: IO(  #316 (line in Coconut source)
        lambda: ident((),  #317 (line in Coconut source)
            side_effect=lambda _: (consume)((map)(_coconut_base_compose(write, (unIO, 0, False)), _pieces_of(path, part)))))  #319 (line in Coconut source)


#: type _WithBody = (StreamingBody -> IO a) -> IO a
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_stream_file)  #315 (line in Coconut source)


if TYPE_CHECKING:  #325 (line in Coconut source)
    _WithBody = _coconut.TypeAliasType("_WithBody", '_coconut.typing.Callable[[_coconut.typing.Callable[[StreamingBody], IO[T.Any]]], IO[T.Any]]')  # type: _coconut.typing.TypeAlias  #325 (line in Coconut source)
else:  #325 (line in Coconut source)
    _WithBody = _coconut_type_alias('_WithBody', '_coconut.typing.Callable[[_coconut.typing.Callable[[StreamingBody], IO[T.Any]]], IO[T.Any]]', _coconut.globals())  #325 (line in Coconut source)



if TYPE_CHECKING:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    def responseToStream(res: Response) -> (_coconut.typing.Tuple[Status, ResponseHeaders, _WithBody]):  #328 (line in Coconut source)
        """
    responseToStream :: Response -> (Status, ResponseHeaders, (StreamingBody -> IO a) -> IO a)
    -- any response as a stream, for middleware that changes bodies
    """  #328 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #328 (line in Coconut source)
            if _coconut.isinstance(res, ResponseStream) or _coconut.isinstance(res, ResponseFile) or _coconut.isinstance(res, ResponseBuilder) or _coconut.isinstance(res, ResponseRaw):  #328 (line in Coconut source)
                pass  #328 (line in Coconut source)
            else:  #328 (line in Coconut source)
                _coconut.match_must_be_total(res)  #328 (line in Coconut source)
        if _coconut.isinstance(res, ResponseStream):  #334 (line in Coconut source)
            _coconut_case_status_0 = res.status  #334 (line in Coconut source)
            _coconut_case_headers_0 = res.headers  #334 (line in Coconut source)
            body = res.body  #334 (line in Coconut source)
            return (_coconut_case_status_0, _coconut_case_headers_0, lambda use: use(body))  #334 (line in Coconut source)
        if _coconut.isinstance(res, ResponseFile):  #335 (line in Coconut source)
            _coconut_case_status_1 = res.status  #335 (line in Coconut source)
            _coconut_case_headers_1 = res.headers  #335 (line in Coconut source)
            path = res.path  #335 (line in Coconut source)
            part = res.part  #335 (line in Coconut source)
            return (_coconut_case_status_1, _coconut_case_headers_1, lambda use: use(_stream_file(path, part)))  #336 (line in Coconut source)
        if _coconut.isinstance(res, ResponseBuilder):  #338 (line in Coconut source)
            _coconut_case_status_2 = res.status  #338 (line in Coconut source)
            _coconut_case_headers_2 = res.headers  #338 (line in Coconut source)
            builder = res.builder  #338 (line in Coconut source)
            return (_coconut_case_status_2, _coconut_case_headers_2, lambda use: use(lambda write, _flush: write(builder)))  #339 (line in Coconut source)
        if _coconut.isinstance(res, ResponseRaw):  #341 (line in Coconut source)
            fallback = res.fallback  #341 (line in Coconut source)
            return responseToStream(fallback)  #341 (line in Coconut source)


        # Middleware:


        raise _coconut.NotImplementedError  #328 (line in Coconut source)
else:  #328 (line in Coconut source)
    @_coconut_tco  #328 (line in Coconut source)
    @_coconut_match_params('1 res', {"res": 'Response', "return": '(_coconut.typing.Tuple[Status, ResponseHeaders, _WithBody])'})  #328 (line in Coconut source)
    def responseToStream(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #328 (line in Coconut source)
        """
    responseToStream :: Response -> (Status, ResponseHeaders, (StreamingBody -> IO a) -> IO a)
    -- any response as a stream, for middleware that changes bodies
    """  #328 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #328 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #328 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #328 (line in Coconut source)
        if not _coconut_match_check_4:  #334 (line in Coconut source)
            if _coconut_match_args_len == 1:  #334 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0]  #334 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_18, ResponseStream):  #334 (line in Coconut source)
                    _coconut_match_temp_19 = _coconut_match_temp_18 if _coconut_type(_coconut_match_temp_18) is ResponseStream and _coconut.len(_coconut_match_temp_18) == 3 else _coconut_match_data_fields(_coconut_match_temp_18, ResponseStream, 'ResponseStream', 3)  #334 (line in Coconut source)
                    if _coconut_match_temp_19 is not None:  #334 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_19[0]  #334 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_19[1]  #334 (line in Coconut source)
                        _coconut_match_set_name_body = _coconut_match_temp_19[2]  #334 (line in Coconut source)
                        if not _coconut_match_kwargs:  #334 (line in Coconut source)
                            _coconut_match_check_4 = True  #334 (line in Coconut source)
            if _coconut_match_check_4:  #334 (line in Coconut source)
                status = _coconut_match_set_name_status  #334 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #334 (line in Coconut source)
                body = _coconut_match_set_name_body  #334 (line in Coconut source)

                return (status, headers, lambda use: use(body))  #334 (line in Coconut source)

        if not _coconut_match_check_4:  #335 (line in Coconut source)
            if _coconut_match_args_len == 1:  #335 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0]  #335 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_20, ResponseFile):  #335 (line in Coconut source)
                    _coconut_match_temp_21 = _coconut_match_temp_20 if _coconut_type(_coconut_match_temp_20) is ResponseFile and _coconut.len(_coconut_match_temp_20) == 4 else _coconut_match_data_fields(_coconut_match_temp_20, ResponseFile, 'ResponseFile', 4)  #335 (line in Coconut source)
                    if _coconut_match_temp_21 is not None:  #335 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_21[0]  #335 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_21[1]  #335 (line in Coconut source)
                        _coconut_match_set_name_path = _coconut_match_temp_21[2]  #335 (line in Coconut source)
                        _coconut_match_set_name_part = _coconut_match_temp_21[3]  #335 (line in Coconut source)
                        if not _coconut_match_kwargs:  #335 (line in Coconut source)
                            _coconut_match_check_4 = True  #335 (line in Coconut source)
            if _coconut_match_check_4:  #335 (line in Coconut source)
                status = _coconut_match_set_name_status  #335 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #335 (line in Coconut source)
                path = _coconut_match_set_name_path  #335 (line in Coconut source)
                part = _coconut_match_set_name_part  #335 (line in Coconut source)

                return (status, headers, lambda use: use(_stream_file(path, part)))  #336 (line in Coconut source)

        if not _coconut_match_check_4:  #338 (line in Coconut source)
            if _coconut_match_args_len == 1:  #338 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[0]  #338 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_22, ResponseBuilder):  #338 (line in Coconut source)
                    _coconut_match_temp_23 = _coconut_match_temp_22 if _coconut_type(_coconut_match_temp_22) is ResponseBuilder and _coconut.len(_coconut_match_temp_22) == 3 else _coconut_match_data_fields(_coconut_match_temp_22, ResponseBuilder, 'ResponseBuilder', 3)  #338 (line in Coconut source)
                    if _coconut_match_temp_23 is not None:  #338 (line in Coconut source)
                        _coconut_match_set_name_status = _coconut_match_temp_23[0]  #338 (line in Coconut source)
                        _coconut_match_set_name_headers = _coconut_match_temp_23[1]  #338 (line in Coconut source)
                        _coconut_match_set_name_builder = _coconut_match_temp_23[2]  #338 (line in Coconut source)
                        if not _coconut_match_kwargs:  #338 (line in Coconut source)
                            _coconut_match_check_4 = True  #338 (line in Coconut source)
            if _coconut_match_check_4:  #338 (line in Coconut source)
                status = _coconut_match_set_name_status  #338 (line in Coconut source)
                headers = _coconut_match_set_name_headers  #338 (line in Coconut source)
                builder = _coconut_match_set_name_builder  #338 (line in Coconut source)

                return (status, headers, lambda use: use(lambda write, _flush: write(builder)))  #339 (line in Coconut source)

        if not _coconut_match_check_4:  #341 (line in Coconut source)
            if _coconut_match_args_len == 1:  #341 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0]  #341 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_24, ResponseRaw):  #341 (line in Coconut source)
                    _coconut_match_temp_25 = _coconut_match_temp_24 if _coconut_type(_coconut_match_temp_24) is ResponseRaw and _coconut.len(_coconut_match_temp_24) == 2 else _coconut_match_data_fields(_coconut_match_temp_24, ResponseRaw, 'ResponseRaw', 2)  #341 (line in Coconut source)
                    if _coconut_match_temp_25 is not None:  #341 (line in Coconut source)
                        _coconut_match_set_name_fallback = _coconut_match_temp_25[1]  #341 (line in Coconut source)
                        if not _coconut_match_kwargs:  #341 (line in Coconut source)
                            _coconut_match_check_4 = True  #341 (line in Coconut source)
            if _coconut_match_check_4:  #341 (line in Coconut source)
                fallback = _coconut_match_set_name_fallback  #341 (line in Coconut source)

                return _coconut_tail_call_of(responseToStream)(fallback)  #341 (line in Coconut source)






        if _coconut_match_check_4 is False:  #328 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def responseToStream', _coconut_match_args, _coconut_match_kwargs)  #328 (line in Coconut source)




def ifRequest(pred: _coconut.typing.Callable[[Request], bool], middleware: Middleware) -> Middleware:  #347 (line in Coconut source)
    """
    ifRequest :: (Request -> Bool) -> Middleware -> Middleware
    -- only for some requests
    """  #351 (line in Coconut source)
    return lambda app: lambda req, respond: (middleware(app) if pred(req) else app)(req, respond)  #352 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(ifRequest)  #347 (line in Coconut source)


def modifyRequest(func: _coconut.typing.Callable[[Request], Request]) -> Middleware:  #355 (line in Coconut source)
    """
    modifyRequest :: (Request -> Request) -> Middleware
    """  #358 (line in Coconut source)
    return lambda app: lambda req, respond: app(func(req), respond)  #359 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyRequest)  #355 (line in Coconut source)


def modifyResponse(func: _coconut.typing.Callable[[Response], Response]) -> Middleware:  #362 (line in Coconut source)
    """
    modifyResponse :: (Response -> Response) -> Middleware
    """  #365 (line in Coconut source)
    return lambda app: lambda req, respond: app(req, _coconut_base_compose(func, (respond, 0, False)))  #366 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(modifyResponse)  #362 (line in Coconut source)


__all__ = [  #369 (line in Coconut source)
    "StreamingBody",  #370 (line in Coconut source)
    "Application",  #371 (line in Coconut source)
    "Middleware",  #372 (line in Coconut source)
    "ChunkedBody",  #373 (line in Coconut source)
    "KnownLength",  #374 (line in Coconut source)
    "ResponseFile",  #375 (line in Coconut source)
    "ResponseBuilder",  #376 (line in Coconut source)
    "ResponseStream",  #377 (line in Coconut source)
    "ResponseRaw",  #378 (line in Coconut source)
    "Request",  #379 (line in Coconut source)
    "RequestBodyLength",  #380 (line in Coconut source)
    "SockAddr",  #381 (line in Coconut source)
    "defaultRequest",  #382 (line in Coconut source)
    "getRequestBodyChunk",  #383 (line in Coconut source)
    "setRequestBodyChunks",  #384 (line in Coconut source)
    "consumeRequestBodyStrict",  #385 (line in Coconut source)
    "strictRequestBody",  #386 (line in Coconut source)
    "consumeRequestBodyLazy",  #387 (line in Coconut source)
    "lazyRequestBody",  #388 (line in Coconut source)
    "mapRequestHeaders",  #389 (line in Coconut source)
    "FilePart",  #390 (line in Coconut source)
    "Response",  #391 (line in Coconut source)
    "ResponseReceived",  #392 (line in Coconut source)
    "responseFile",  #393 (line in Coconut source)
    "responseBuilder",  #394 (line in Coconut source)
    "responseLBS",  #395 (line in Coconut source)
    "responseStream",  #396 (line in Coconut source)
    "responseRaw",  #397 (line in Coconut source)
    "responseStatus",  #398 (line in Coconut source)
    "responseHeaders",  #399 (line in Coconut source)
    "mapResponseHeaders",  #400 (line in Coconut source)
    "mapResponseStatus",  #401 (line in Coconut source)
    "responseToStream",  #402 (line in Coconut source)
    "ifRequest",  #403 (line in Coconut source)
    "modifyRequest",  #404 (line in Coconut source)
    "modifyResponse"]  #405 (line in Coconut source)
