#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xf051fc10

# Compiled with Coconut version 3.4.0-post_dev38
# This file was compiled from ../../prelude-source/Servant/Internal.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Servant.Internal: the monads that servers and clients are in, which an API's
type is made of. They're all exported by Servant.Server and Servant.Client.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev38', '39', True)
    _coconut_cached__coconut__ = _coconut_sys.modules.get('__coconut__')
    _coconut_file_dir = _coconut_os.path.dirname(_coconut_os.path.dirname(_coconut_os.path.abspath(__file__)))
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
        raise _coconut.ImportError(_coconut.str(_coconut_imp_err))  #6 (line in Coconut source)

from prelude.base.classes import Monadic  # NOQA (re-exported)  #8 (line in Coconut source)
from prelude.base.io import IO  #9 (line in Coconut source)
from prelude.base.types import Maybe  #10 (line in Coconut source)
from prelude.base.types import nothing  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #11 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #12 (line in Coconut source)
from prelude.Network.HTTP.Media import MediaType  #13 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #16 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http11  #16 (line in Coconut source)

# Servers:


class ServerError(_coconut.typing.NamedTuple("ServerError", [("errHTTPCode", 'int'), ("errReasonPhrase", 'str'), ("errBody", 'bytes'), ("errHeaders", '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]')])):  #21 (line in Coconut source)
    """
    data ServerError = ServerError {errHTTPCode :: Int, errReasonPhrase :: String, errBody :: ByteString, errHeaders :: [Header]}
    -- what a handler fails with: throwError(err404._replace(errBody=b"There's no such user."))
    """  #25 (line in Coconut source)


#: type Handler = ExceptT ServerError IO
#: -- what answers a request
    __slots__ = ()  #21 (line in Coconut source)
    _coconut_is_data = True  #21 (line in Coconut source)
    __match_args__ = ('errHTTPCode', 'errReasonPhrase', 'errBody', 'errHeaders')  #21 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #21 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #21 (line in Coconut source)
    def __eq__(self, other):  #21 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        errHTTPCode: int  #21 (line in Coconut source)
        errReasonPhrase: str  #21 (line in Coconut source)
        errBody: bytes  #21 (line in Coconut source)
        errHeaders: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]  #21 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #21 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #21 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #21 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #21 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #21 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errHTTPCode, errReasonPhrase, errBody, errHeaders,) = _coconut.data_field_getters(4)  #21 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #21 (line in Coconut source)
    def __new__(cls, errHTTPCode: int, errReasonPhrase: str="", errBody: bytes=b"", errHeaders: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]=[]):  #21 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (errHTTPCode, errReasonPhrase, errBody, errHeaders))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #21 (line in Coconut source)
        _field_defaults = {"errReasonPhrase": __new__.__defaults__[0], "errBody": __new__.__defaults__[1], "errHeaders": __new__.__defaults__[2]}  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errHTTPCode', 'errReasonPhrase', 'errBody', 'errHeaders'))  #21 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #30 (line in Coconut source)
if TYPE_CHECKING:  #30 (line in Coconut source)
    Handler = _coconut.TypeAliasType("Handler", 'ExceptT[ServerError, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #30 (line in Coconut source)
else:  #30 (line in Coconut source)
    Handler = _coconut_type_alias('Handler', 'ExceptT[ServerError, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #30 (line in Coconut source)



# Clients:


class _coconut_union_Scheme(_coconut.union_base):  #36 (line in Coconut source)
    """
    data Scheme = Http | Https
    """  #39 (line in Coconut source)
    __slots__ = ()  #36 (line in Coconut source)
    if TYPE_CHECKING:  #36 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Http], _coconut.typing.Type[Https]], ...]]'  #36 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Scheme]]'  #36 (line in Coconut source)
    else:  #36 (line in Coconut source)
        _coconut_union_variants = ('Http', 'Https')  #36 (line in Coconut source)
_coconut.class_named(_coconut_py_str('Scheme'))(_coconut_union_Scheme)  #36 (line in Coconut source)
class Http(_coconut_union_Scheme, _coconut.collections.namedtuple("Http", ()), _coconut.union_variant):  #40 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    _coconut_is_data = True  #40 (line in Coconut source)
    __match_args__ = ()  #40 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #40 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #40 (line in Coconut source)
    def __eq__(self, other):  #40 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #40 (line in Coconut source)
    def __hash__(self):  #40 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #40 (line in Coconut source)
    if not TYPE_CHECKING:  #40 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #40 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #40 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #40 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #40 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #40 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #40 (line in Coconut source)

class Https(_coconut_union_Scheme, _coconut.collections.namedtuple("Https", ()), _coconut.union_variant):  #41 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    _coconut_is_data = True  #41 (line in Coconut source)
    __match_args__ = ()  #41 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #41 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #41 (line in Coconut source)
    def __eq__(self, other):  #41 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #41 (line in Coconut source)
    def __hash__(self):  #41 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #41 (line in Coconut source)
    if not TYPE_CHECKING:  #41 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #41 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #41 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #41 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #41 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #41 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #41 (line in Coconut source)



if TYPE_CHECKING:  #36 (line in Coconut source)
    Scheme = Http | Https  #36 (line in Coconut source)
else:  #36 (line in Coconut source)
    _coconut_union_Scheme.__union_variants__ = (Http, Https)  #36 (line in Coconut source)
    _coconut_union_Scheme.__union__ = _coconut_union_Scheme  #36 (line in Coconut source)
    Scheme = _coconut_union_Scheme  #36 (line in Coconut source)

class BaseUrl(_coconut.typing.NamedTuple("BaseUrl", [("baseUrlScheme", 'Scheme'), ("baseUrlHost", 'str'), ("baseUrlPort", 'int'), ("baseUrlPath", 'str')])):  #44 (line in Coconut source)
    """
    data BaseUrl = BaseUrl {baseUrlScheme :: Scheme, baseUrlHost :: String, baseUrlPort :: Int, baseUrlPath :: String}
    -- where an API is: BaseUrl(Http(), "localhost", 8080), or see parseBaseUrl
    """  #53 (line in Coconut source)


    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ('baseUrlScheme', 'baseUrlHost', 'baseUrlPort', 'baseUrlPath')  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        baseUrlScheme: Scheme  #44 (line in Coconut source)
        baseUrlHost: str  #44 (line in Coconut source)
        baseUrlPort: int  #44 (line in Coconut source)
        baseUrlPath: str  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (baseUrlScheme, baseUrlHost, baseUrlPort, baseUrlPath,) = _coconut.data_field_getters(4)  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)
    def __new__(cls,  #44 (line in Coconut source)
        baseUrlScheme: Scheme,  #45 (line in Coconut source)
        baseUrlHost: str,  #46 (line in Coconut source)
        baseUrlPort: int,  #47 (line in Coconut source)
        baseUrlPath: str=""):  #48 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (baseUrlScheme, baseUrlHost, baseUrlPort, baseUrlPath))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #44 (line in Coconut source)
        _field_defaults = {"baseUrlPath": __new__.__defaults__[0]}  #44 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('baseUrlScheme', 'baseUrlHost', 'baseUrlPort', 'baseUrlPath'))  #44 (line in Coconut source)

class Request(_coconut.typing.NamedTuple("Request", [("requestPath", 'bytes'), ("requestQueryString", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]'), ("requestBody", 'Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]'), ("requestAccept", '_coconut.typing.Sequence[MediaType]'), ("requestHeaders", '_coconut.typing.Sequence[Header]'), ("requestHttpVersion", 'HttpVersion'), ("requestMethod", 'bytes')])):  #56 (line in Coconut source)
    """
    data RequestF body path = Request {requestPath :: path, requestQueryString :: Seq QueryItem, requestBody :: Maybe (body, MediaType), ...}
    -- what a client is putting together. The path and the values in the query
    --  string are already encoded, and the body is bytes, or a conduit of them.
    """  #69 (line in Coconut source)

    __slots__ = ()  #56 (line in Coconut source)
    _coconut_is_data = True  #56 (line in Coconut source)
    __match_args__ = ('requestPath', 'requestQueryString', 'requestBody', 'requestAccept', 'requestHeaders', 'requestHttpVersion', 'requestMethod')  #56 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #56 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #56 (line in Coconut source)
    def __eq__(self, other):  #56 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #56 (line in Coconut source)
    def __hash__(self):  #56 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        requestPath: bytes  #56 (line in Coconut source)
        requestQueryString: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]  #56 (line in Coconut source)
        requestBody: Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]  #56 (line in Coconut source)
        requestAccept: _coconut.typing.Sequence[MediaType]  #56 (line in Coconut source)
        requestHeaders: _coconut.typing.Sequence[Header]  #56 (line in Coconut source)
        requestHttpVersion: HttpVersion  #56 (line in Coconut source)
        requestMethod: bytes  #56 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #56 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #56 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #56 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #56 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestPath, requestQueryString, requestBody, requestAccept, requestHeaders, requestHttpVersion, requestMethod,) = _coconut.data_field_getters(7)  #56 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #56 (line in Coconut source)
    def __new__(cls,  #56 (line in Coconut source)
        requestPath: bytes=b"",  #57 (line in Coconut source)
        requestQueryString: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]=(),  #58 (line in Coconut source)
        requestBody: Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]=nothing,  #59 (line in Coconut source)
        requestAccept: _coconut.typing.Sequence[MediaType]=(),  #60 (line in Coconut source)
        requestHeaders: _coconut.typing.Sequence[Header]=(),  #61 (line in Coconut source)
        requestHttpVersion: HttpVersion=http11,  #62 (line in Coconut source)
        requestMethod: bytes=b"GET"):  #63 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestPath, requestQueryString, requestBody, requestAccept, requestHeaders, requestHttpVersion, requestMethod))  #56 (line in Coconut source)
    if not TYPE_CHECKING:  #56 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #56 (line in Coconut source)
        _field_defaults = {"requestPath": __new__.__defaults__[0], "requestQueryString": __new__.__defaults__[1], "requestBody": __new__.__defaults__[2], "requestAccept": __new__.__defaults__[3], "requestHeaders": __new__.__defaults__[4], "requestHttpVersion": __new__.__defaults__[5], "requestMethod": __new__.__defaults__[6]}  #56 (line in Coconut source)

    def __repr__(self) -> str:  #71 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #72 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #72 (line in Coconut source)
            _coconut_match_check_0 = False  #72 (line in Coconut source)
            if TYPE_CHECKING:  #72 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #72 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #72 (line in Coconut source)
                name = _coconut_sentinel  #72 (line in Coconut source)
                value = _coconut_sentinel  #72 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #72 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #72 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #72 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #72 (line in Coconut source)
            if _coconut_match_args_len == 1:  #72 (line in Coconut source)
                _coconut_match_temp_0 = _coconut_match_args[0]  #72 (line in Coconut source)
                if ((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2):  #72 (line in Coconut source)
                    _coconut_match_set_name_name = _coconut_match_temp_0[0]  #72 (line in Coconut source)
                    _coconut_match_set_name_value = _coconut_match_temp_0[1]  #72 (line in Coconut source)
                    if not _coconut_match_kwargs:  #72 (line in Coconut source)
                        _coconut_match_check_0 = True  #72 (line in Coconut source)
            if _coconut_match_check_0:  #72 (line in Coconut source)
                name = _coconut_match_set_name_name  #72 (line in Coconut source)
                value = _coconut_match_set_name_value  #72 (line in Coconut source)
            if _coconut_match_check_0 and not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #72 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'hide = def ((name, value)) => (name, b"<REDACTED>" if name == hAuthorization else value)\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #72 (line in Coconut source)
            if _coconut_match_check_0 is False:  #72 (line in Coconut source)
                raise _coconut_FunctionMatchError('hide = def ((name, value)) => (name, b"<REDACTED>" if name == hAuthorization else value)', _coconut_match_args, _coconut_match_kwargs)  #72 (line in Coconut source)
            return (name, b"<REDACTED>" if name == hAuthorization else value)  #72 (line in Coconut source)

        _coconut_where_hide_0 = _coconut_lambda_0  #73 (line in Coconut source)
        _coconut_where_shown_0 = [  #74 (line in Coconut source)
            (name, (tuple)((map)(_coconut_where_hide_0, x)) if name == "requestHeaders" else x)  #75 (line in Coconut source)
            for name, x in zip(self._fields, self)]  #76 (line in Coconut source)


        return "Request(" + ", ".join((f"{name}={x!r}" for name, x in _coconut_where_shown_0)) + ")"  #72 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestPath', 'requestQueryString', 'requestBody', 'requestAccept', 'requestHeaders', 'requestHttpVersion', 'requestMethod'))  #71 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #80 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #90 (line in Coconut source)
if TYPE_CHECKING:  #80 (line in Coconut source)
    class _coconut_data_fields_Response(_coconut.typing.Tuple['Status', '_coconut.typing.Sequence[Header]', 'HttpVersion', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
        __match_args__ = ('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody')  #80 (line in Coconut source)
        def __new__(cls,  #80 (line in Coconut source)
            responseStatusCode: 'Status',  #81 (line in Coconut source)
            responseHeaders: '_coconut.typing.Sequence[Header]',  #82 (line in Coconut source)
            responseHttpVersion: 'HttpVersion',  #83 (line in Coconut source)
            responseBody: '_coconut_typevar_A_1'):  #84 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def responseStatusCode(self) -> 'Status':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def responseHeaders(self) -> '_coconut.typing.Sequence[Header]':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def responseHttpVersion(self) -> 'HttpVersion':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
        @_coconut.property  #80 (line in Coconut source)
        def responseBody(self) -> '_coconut_typevar_A_1':  #80 (line in Coconut source)
            raise _coconut.NotImplementedError()  #80 (line in Coconut source)
else:  #80 (line in Coconut source)
    class _coconut_data_fields_Response(_coconut.typing.NamedTuple("Response", [("responseStatusCode", 'Status'), ("responseHeaders", '_coconut.typing.Sequence[Header]'), ("responseHttpVersion", 'HttpVersion'), ("responseBody", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
        __slots__ = ()  #80 (line in Coconut source)
class Response(_coconut_data_fields_Response[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #80 (line in Coconut source)
    """
    data ResponseF a = Response {responseStatusCode :: Status, responseHeaders :: Seq Header, responseHttpVersion :: HttpVersion, responseBody :: a}
    """  #88 (line in Coconut source)

    __slots__ = ()  #80 (line in Coconut source)
    _coconut_is_data = True  #80 (line in Coconut source)
    __match_args__ = ('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody')  #80 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #80 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #80 (line in Coconut source)
    def __eq__(self, other):  #80 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #80 (line in Coconut source)
    def __hash__(self):  #80 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #80 (line in Coconut source)
    if not TYPE_CHECKING:  #80 (line in Coconut source)
        responseStatusCode: Status  #80 (line in Coconut source)
        responseHeaders: _coconut.typing.Sequence[Header]  #80 (line in Coconut source)
        responseHttpVersion: HttpVersion  #80 (line in Coconut source)
        responseBody: _coconut_typevar_A_1  #80 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #80 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #80 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #80 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #80 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #80 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (responseStatusCode, responseHeaders, responseHttpVersion, responseBody,) = _coconut.data_field_getters(4)  #80 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #80 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Response[_coconut_typevar_B_0]:  #90 (line in Coconut source)
        return Response(  #91 (line in Coconut source)
            self.responseStatusCode,  #92 (line in Coconut source)
            self.responseHeaders,  #93 (line in Coconut source)
            self.responseHttpVersion,  #94 (line in Coconut source)
            func(self.responseBody))  #95 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody'))  #91 (line in Coconut source)

class _coconut_union_ClientError(_coconut.union_base):  #99 (line in Coconut source)
    """
    data ClientError
        = FailureResponse (RequestF () (BaseUrl, ByteString)) Response
        | DecodeFailure Text Response
        | UnsupportedContentType MediaType Response
        | InvalidContentTypeHeader Response
        | ConnectionError SomeException
    -- a response with another status than the API has, one that isn't of the
    --  API's type (or content type), or none at all
    """  #109 (line in Coconut source)
    __slots__ = ()  #99 (line in Coconut source)
    if TYPE_CHECKING:  #99 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FailureResponse], _coconut.typing.Type[DecodeFailure], _coconut.typing.Type[UnsupportedContentType], _coconut.typing.Type[InvalidContentTypeHeader], _coconut.typing.Type[ConnectionError]], ...]]'  #99 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClientError]]'  #99 (line in Coconut source)
    else:  #99 (line in Coconut source)
        _coconut_union_variants = ('FailureResponse', 'DecodeFailure', 'UnsupportedContentType', 'InvalidContentTypeHeader', 'ConnectionError')  #99 (line in Coconut source)
_coconut.class_named(_coconut_py_str('ClientError'))(_coconut_union_ClientError)  #99 (line in Coconut source)
class FailureResponse(_coconut_union_ClientError, _coconut.typing.NamedTuple("FailureResponse", [("request", 'Request'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #110 (line in Coconut source)
    __slots__ = ()  #110 (line in Coconut source)
    _coconut_is_data = True  #110 (line in Coconut source)
    __match_args__ = ('request', 'response')  #110 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #110 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #110 (line in Coconut source)
    def __eq__(self, other):  #110 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #110 (line in Coconut source)
    def __hash__(self):  #110 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #110 (line in Coconut source)
    if not TYPE_CHECKING:  #110 (line in Coconut source)
        request: Request  #110 (line in Coconut source)
        response: Response[bytes]  #110 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #110 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #110 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #110 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #110 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #110 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (request, response,) = _coconut.data_field_getters(2)  #110 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #110 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('request', 'response'))  #110 (line in Coconut source)
class DecodeFailure(_coconut_union_ClientError, _coconut.typing.NamedTuple("DecodeFailure", [("message", 'str'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #111 (line in Coconut source)
    __slots__ = ()  #111 (line in Coconut source)
    _coconut_is_data = True  #111 (line in Coconut source)
    __match_args__ = ('message', 'response')  #111 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #111 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #111 (line in Coconut source)
    def __eq__(self, other):  #111 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #111 (line in Coconut source)
    def __hash__(self):  #111 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #111 (line in Coconut source)
    if not TYPE_CHECKING:  #111 (line in Coconut source)
        message: str  #111 (line in Coconut source)
        response: Response[bytes]  #111 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #111 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #111 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #111 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #111 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #111 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, response,) = _coconut.data_field_getters(2)  #111 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #111 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'response'))  #111 (line in Coconut source)
class UnsupportedContentType(_coconut_union_ClientError, _coconut.typing.NamedTuple("UnsupportedContentType", [("contentType", 'MediaType'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #112 (line in Coconut source)
    __slots__ = ()  #112 (line in Coconut source)
    _coconut_is_data = True  #112 (line in Coconut source)
    __match_args__ = ('contentType', 'response')  #112 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #112 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #112 (line in Coconut source)
    def __eq__(self, other):  #112 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #112 (line in Coconut source)
    def __hash__(self):  #112 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #112 (line in Coconut source)
    if not TYPE_CHECKING:  #112 (line in Coconut source)
        contentType: MediaType  #112 (line in Coconut source)
        response: Response[bytes]  #112 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #112 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #112 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #112 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #112 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #112 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType, response,) = _coconut.data_field_getters(2)  #112 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #112 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType', 'response'))  #112 (line in Coconut source)
class InvalidContentTypeHeader(_coconut_union_ClientError, _coconut.typing.NamedTuple("InvalidContentTypeHeader", [("response", 'Response[bytes]')]), _coconut.union_variant):  #113 (line in Coconut source)
    __slots__ = ()  #113 (line in Coconut source)
    _coconut_is_data = True  #113 (line in Coconut source)
    __match_args__ = ('response',)  #113 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #113 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #113 (line in Coconut source)
    def __eq__(self, other):  #113 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #113 (line in Coconut source)
    def __hash__(self):  #113 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #113 (line in Coconut source)
    if not TYPE_CHECKING:  #113 (line in Coconut source)
        response: Response[bytes]  #113 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #113 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #113 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #113 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #113 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #113 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (response,) = _coconut.data_field_getters(1)  #113 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #113 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('response',))  #113 (line in Coconut source)
class ConnectionError(_coconut_union_ClientError, _coconut.typing.NamedTuple("ConnectionError", [("exception", 'Exception')]), _coconut.union_variant):  #114 (line in Coconut source)
    __slots__ = ()  #114 (line in Coconut source)
    _coconut_is_data = True  #114 (line in Coconut source)
    __match_args__ = ('exception',)  #114 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #114 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #114 (line in Coconut source)
    def __eq__(self, other):  #114 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #114 (line in Coconut source)
    def __hash__(self):  #114 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #114 (line in Coconut source)
    if not TYPE_CHECKING:  #114 (line in Coconut source)
        exception: Exception  #114 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #114 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #114 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #114 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #114 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #114 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #114 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #114 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #114 (line in Coconut source)


#: type ClientApplication = Request -> ClientM Response
if TYPE_CHECKING:  #99 (line in Coconut source)
    ClientError = FailureResponse | DecodeFailure | UnsupportedContentType | InvalidContentTypeHeader | ConnectionError  #99 (line in Coconut source)
else:  #99 (line in Coconut source)
    _coconut_union_ClientError.__union_variants__ = (FailureResponse, DecodeFailure, UnsupportedContentType, InvalidContentTypeHeader, ConnectionError)  #99 (line in Coconut source)
    _coconut_union_ClientError.__union__ = _coconut_union_ClientError  #99 (line in Coconut source)
    ClientError = _coconut_union_ClientError  #99 (line in Coconut source)

if TYPE_CHECKING:  #118 (line in Coconut source)
    ClientApplication = _coconut.TypeAliasType("ClientApplication", '_coconut.typing.Callable[[Request], ClientM[Response[T.Any]]]')  # type: _coconut.typing.TypeAlias  #118 (line in Coconut source)
else:  #118 (line in Coconut source)
    ClientApplication = _coconut_type_alias('ClientApplication', '_coconut.typing.Callable[[Request], ClientM[Response[T.Any]]]', _coconut.globals())  #118 (line in Coconut source)

#: type ClientMiddleware = ClientApplication -> ClientApplication
if TYPE_CHECKING:  #120 (line in Coconut source)
    ClientMiddleware = _coconut.TypeAliasType("ClientMiddleware", '_coconut.typing.Callable[[ClientApplication], ClientApplication]')  # type: _coconut.typing.TypeAlias  #120 (line in Coconut source)
else:  #120 (line in Coconut source)
    ClientMiddleware = _coconut_type_alias('ClientMiddleware', '_coconut.typing.Callable[[ClientApplication], ClientApplication]', _coconut.globals())  #120 (line in Coconut source)



class ClientEnv(_coconut.typing.NamedTuple("ClientEnv", [("manager", 'T.Any'), ("baseUrl", 'BaseUrl'), ("cookieJar", 'Maybe[T.Any]'), ("makeClientRequest", '_coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]'), ("middleware", 'ClientMiddleware')])):  #123 (line in Coconut source)
    """
    data ClientEnv = ClientEnv
        {manager :: Manager, baseUrl :: BaseUrl, cookieJar :: Maybe (TVar CookieJar),
         makeClientRequest :: BaseUrl -> Request -> IO Network.HTTP.Client.Request, middleware :: ClientMiddleware}
    -- see mkClientEnv
    """  #135 (line in Coconut source)


#: newtype ClientM a = ClientM {unClientM :: ReaderT ClientEnv (ExceptT ClientError IO) a}
#: -- what asks for something, and waits for it
    __slots__ = ()  #123 (line in Coconut source)
    _coconut_is_data = True  #123 (line in Coconut source)
    __match_args__ = ('manager', 'baseUrl', 'cookieJar', 'makeClientRequest', 'middleware')  #123 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #123 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #123 (line in Coconut source)
    def __eq__(self, other):  #123 (line in Coconut source)
        return (self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple)) and _coconut.tuple.__eq__(self, other)  #123 (line in Coconut source)
    def __hash__(self):  #123 (line in Coconut source)
        return _coconut.tuple.__hash__(self) ^ _coconut.hash(self.__class__)  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        manager: T.Any  #123 (line in Coconut source)
        baseUrl: BaseUrl  #123 (line in Coconut source)
        cookieJar: Maybe[T.Any]  #123 (line in Coconut source)
        makeClientRequest: _coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]  #123 (line in Coconut source)
        middleware: ClientMiddleware  #123 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #123 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #123 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #123 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #123 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #123 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (manager, baseUrl, cookieJar, makeClientRequest, middleware,) = _coconut.data_field_getters(5)  #123 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #123 (line in Coconut source)
    def __new__(cls,  #123 (line in Coconut source)
        manager: T.Any,  #124 (line in Coconut source)
        baseUrl: BaseUrl,  #125 (line in Coconut source)
        cookieJar: Maybe[T.Any]=nothing,  #126 (line in Coconut source)
        makeClientRequest: _coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]=None,  #127 (line in Coconut source)
        middleware: ClientMiddleware=ident):  #128 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (manager, baseUrl, cookieJar, makeClientRequest, middleware))  #123 (line in Coconut source)
    if not TYPE_CHECKING:  #123 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #123 (line in Coconut source)
        _field_defaults = {"cookieJar": __new__.__defaults__[0], "makeClientRequest": __new__.__defaults__[1], "middleware": __new__.__defaults__[2]}  #123 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('manager', 'baseUrl', 'cookieJar', 'makeClientRequest', 'middleware'))  #123 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #140 (line in Coconut source)
if TYPE_CHECKING:  #140 (line in Coconut source)
    ClientM = _coconut.TypeAliasType("ClientM", 'ReaderT[ClientEnv, ExceptT, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #140 (line in Coconut source)
else:  #140 (line in Coconut source)
    ClientM = _coconut_type_alias('ClientM', 'ReaderT[ClientEnv, ExceptT, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #140 (line in Coconut source)



__all__ = [  #143 (line in Coconut source)
    "ServerError",  #144 (line in Coconut source)
    "Scheme",  #145 (line in Coconut source)
    "BaseUrl",  #146 (line in Coconut source)
    "Request",  #147 (line in Coconut source)
    "Response",  #148 (line in Coconut source)
    "ClientError",  #149 (line in Coconut source)
    "ClientEnv",  #150 (line in Coconut source)
    "Handler",  #151 (line in Coconut source)
    "ClientApplication",  #152 (line in Coconut source)
    "ClientMiddleware",  #153 (line in Coconut source)
    "ClientM",  #154 (line in Coconut source)
    "Http",  #155 (line in Coconut source)
    "Https",  #156 (line in Coconut source)
    "FailureResponse",  #157 (line in Coconut source)
    "DecodeFailure",  #158 (line in Coconut source)
    "UnsupportedContentType",  #159 (line in Coconut source)
    "InvalidContentTypeHeader",  #160 (line in Coconut source)
    "ConnectionError"]  #161 (line in Coconut source)
