#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x1719234c

# Compiled with Coconut version 3.4.0-post_dev75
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
    _coconut_header_info = ('3.4.0-post_dev75', '39', True)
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
            # (pickling what the header defines needs the name that other processes can import it by)
            _coconut_module_name = ".".join((__name__ if "__path__" in globals() else __name__.rpartition(".")[0]).split(".")[:-1])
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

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


class ServerError(_coconut.NamedTuple("ServerError", [("errHTTPCode", 'int'), ("errReasonPhrase", 'str'), ("errBody", 'bytes'), ("errHeaders", '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]')])):  #21 (line in Coconut source)
    """
    data ServerError = ServerError {errHTTPCode :: Int, errReasonPhrase :: String, errBody :: ByteString, errHeaders :: [Header]}
    -- what a handler fails with: throwError(err404._replace(errBody=b"There's no such user."))
    """  #30 (line in Coconut source)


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
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #21 (line in Coconut source)
    def __hash__(self):  #21 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #21 (line in Coconut source)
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
    def __new__(cls,  #21 (line in Coconut source)
        errHTTPCode: int,  #22 (line in Coconut source)
        errReasonPhrase: str="",  #23 (line in Coconut source)
        errBody: bytes=b"",  #24 (line in Coconut source)
        errHeaders: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]=[]):  #25 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (errHTTPCode, errReasonPhrase, errBody, errHeaders))  #21 (line in Coconut source)
    if not TYPE_CHECKING:  #21 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #21 (line in Coconut source)
        _field_defaults = {"errReasonPhrase": __new__.__defaults__[0], "errBody": __new__.__defaults__[1], "errHeaders": __new__.__defaults__[2]}  #21 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errHTTPCode', 'errReasonPhrase', 'errBody', 'errHeaders'))  #21 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #35 (line in Coconut source)
if TYPE_CHECKING:  #35 (line in Coconut source)
    Handler = _coconut.TypeAliasType("Handler", 'ExceptT[ServerError, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #35 (line in Coconut source)
else:  #35 (line in Coconut source)
    Handler = _coconut_type_alias('Handler', 'ExceptT[ServerError, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #35 (line in Coconut source)



# Clients:


class _coconut_union_Scheme(_coconut.union_base):  #41 (line in Coconut source)
    """
    data Scheme = Http | Https
    """  #44 (line in Coconut source)
    __slots__ = ()  #41 (line in Coconut source)
    if TYPE_CHECKING:  #41 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Http], _coconut.typing.Type[Https]], ...]]'  #41 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Scheme]]'  #41 (line in Coconut source)
    else:  #41 (line in Coconut source)
        _coconut_union_variants = ('Http', 'Https')  #41 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Scheme = _coconut.class_named(_coconut_py_str('Scheme'))(_coconut_union_Scheme)  #41 (line in Coconut source)
class Http(_coconut_union_Scheme, _coconut.collections.namedtuple("Http", ()), _coconut.union_variant):  #45 (line in Coconut source)
    __slots__ = ()  #45 (line in Coconut source)
    _coconut_is_data = True  #45 (line in Coconut source)
    __match_args__ = ()  #45 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #45 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #45 (line in Coconut source)
    def __eq__(self, other):  #45 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #45 (line in Coconut source)
    def __hash__(self):  #45 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #45 (line in Coconut source)
    if not TYPE_CHECKING:  #45 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #45 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #45 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #45 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #45 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #45 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #45 (line in Coconut source)

class Https(_coconut_union_Scheme, _coconut.collections.namedtuple("Https", ()), _coconut.union_variant):  #46 (line in Coconut source)
    __slots__ = ()  #46 (line in Coconut source)
    _coconut_is_data = True  #46 (line in Coconut source)
    __match_args__ = ()  #46 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #46 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #46 (line in Coconut source)
    def __eq__(self, other):  #46 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #46 (line in Coconut source)
    def __hash__(self):  #46 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #46 (line in Coconut source)
    if not TYPE_CHECKING:  #46 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #46 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #46 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #46 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #46 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #46 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #46 (line in Coconut source)



if TYPE_CHECKING:  #41 (line in Coconut source)
    Scheme = Http | Https  #41 (line in Coconut source)
else:  #41 (line in Coconut source)
    _coconut_union_Scheme.__union_variants__ = (Http, Https)  #41 (line in Coconut source)
    _coconut_union_Scheme.__union__ = _coconut_union_Scheme  #41 (line in Coconut source)
    Scheme = _coconut_union_Scheme  #41 (line in Coconut source)

class BaseUrl(_coconut.NamedTuple("BaseUrl", [("baseUrlScheme", 'Scheme'), ("baseUrlHost", 'str'), ("baseUrlPort", 'int'), ("baseUrlPath", 'str')])):  #49 (line in Coconut source)
    """
    data BaseUrl = BaseUrl {baseUrlScheme :: Scheme, baseUrlHost :: String, baseUrlPort :: Int, baseUrlPath :: String}
    -- where an API is: BaseUrl(Http(), "localhost", 8080), or see parseBaseUrl
    """  #58 (line in Coconut source)


    __slots__ = ()  #49 (line in Coconut source)
    _coconut_is_data = True  #49 (line in Coconut source)
    __match_args__ = ('baseUrlScheme', 'baseUrlHost', 'baseUrlPort', 'baseUrlPath')  #49 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #49 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #49 (line in Coconut source)
    def __eq__(self, other):  #49 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #49 (line in Coconut source)
    def __hash__(self):  #49 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        baseUrlScheme: Scheme  #49 (line in Coconut source)
        baseUrlHost: str  #49 (line in Coconut source)
        baseUrlPort: int  #49 (line in Coconut source)
        baseUrlPath: str  #49 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #49 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #49 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #49 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #49 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #49 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (baseUrlScheme, baseUrlHost, baseUrlPort, baseUrlPath,) = _coconut.data_field_getters(4)  #49 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #49 (line in Coconut source)
    def __new__(cls,  #49 (line in Coconut source)
        baseUrlScheme: Scheme,  #50 (line in Coconut source)
        baseUrlHost: str,  #51 (line in Coconut source)
        baseUrlPort: int,  #52 (line in Coconut source)
        baseUrlPath: str=""):  #53 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (baseUrlScheme, baseUrlHost, baseUrlPort, baseUrlPath))  #49 (line in Coconut source)
    if not TYPE_CHECKING:  #49 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #49 (line in Coconut source)
        _field_defaults = {"baseUrlPath": __new__.__defaults__[0]}  #49 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('baseUrlScheme', 'baseUrlHost', 'baseUrlPort', 'baseUrlPath'))  #49 (line in Coconut source)

class Request(_coconut.NamedTuple("Request", [("requestPath", 'bytes'), ("requestQueryString", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]'), ("requestBody", 'Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]'), ("requestAccept", '_coconut.typing.Sequence[MediaType]'), ("requestHeaders", '_coconut.typing.Sequence[Header]'), ("requestHttpVersion", 'HttpVersion'), ("requestMethod", 'bytes')])):  #61 (line in Coconut source)
    """
    data RequestF body path = Request {requestPath :: path, requestQueryString :: Seq QueryItem, requestBody :: Maybe (body, MediaType), ...}
    -- what a client is putting together. The path and the values in the query
    --  string are already encoded, and the body is bytes, or a conduit of them.
    """  #74 (line in Coconut source)

    __slots__ = ()  #61 (line in Coconut source)
    _coconut_is_data = True  #61 (line in Coconut source)
    __match_args__ = ('requestPath', 'requestQueryString', 'requestBody', 'requestAccept', 'requestHeaders', 'requestHttpVersion', 'requestMethod')  #61 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #61 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #61 (line in Coconut source)
    def __eq__(self, other):  #61 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #61 (line in Coconut source)
    def __hash__(self):  #61 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        requestPath: bytes  #61 (line in Coconut source)
        requestQueryString: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]  #61 (line in Coconut source)
        requestBody: Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]  #61 (line in Coconut source)
        requestAccept: _coconut.typing.Sequence[MediaType]  #61 (line in Coconut source)
        requestHeaders: _coconut.typing.Sequence[Header]  #61 (line in Coconut source)
        requestHttpVersion: HttpVersion  #61 (line in Coconut source)
        requestMethod: bytes  #61 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #61 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #61 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #61 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #61 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestPath, requestQueryString, requestBody, requestAccept, requestHeaders, requestHttpVersion, requestMethod,) = _coconut.data_field_getters(7)  #61 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #61 (line in Coconut source)
    def __new__(cls,  #61 (line in Coconut source)
        requestPath: bytes=b"",  #62 (line in Coconut source)
        requestQueryString: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]=(),  #63 (line in Coconut source)
        requestBody: Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]=nothing,  #64 (line in Coconut source)
        requestAccept: _coconut.typing.Sequence[MediaType]=(),  #65 (line in Coconut source)
        requestHeaders: _coconut.typing.Sequence[Header]=(),  #66 (line in Coconut source)
        requestHttpVersion: HttpVersion=http11,  #67 (line in Coconut source)
        requestMethod: bytes=b"GET"):  #68 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestPath, requestQueryString, requestBody, requestAccept, requestHeaders, requestHttpVersion, requestMethod))  #61 (line in Coconut source)
    if not TYPE_CHECKING:  #61 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #61 (line in Coconut source)
        _field_defaults = {"requestPath": __new__.__defaults__[0], "requestQueryString": __new__.__defaults__[1], "requestBody": __new__.__defaults__[2], "requestAccept": __new__.__defaults__[3], "requestHeaders": __new__.__defaults__[4], "requestHttpVersion": __new__.__defaults__[5], "requestMethod": __new__.__defaults__[6]}  #61 (line in Coconut source)

    def __repr__(self) -> str:  #76 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #78 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #78 (line in Coconut source)
            if TYPE_CHECKING:  #78 (line in Coconut source)
                _coconut_match_set_name_name = _coconut_sentinel  #78 (line in Coconut source)
                _coconut_match_set_name_value = _coconut_sentinel  #78 (line in Coconut source)
                name = _coconut_sentinel  #78 (line in Coconut source)
                value = _coconut_sentinel  #78 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #78 (line in Coconut source)
            if _coconut_match_first_arg is not _coconut_sentinel:  #78 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #78 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #78 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #78 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #78 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_0[1]  #78 (line in Coconut source)
            if _coconut_match_kwargs:  #78 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #78 (line in Coconut source)
            name = _coconut_match_set_name_name  #78 (line in Coconut source)
            value = _coconut_match_set_name_value  #78 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #78 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #78 (line in Coconut source)
            return (name, b"<REDACTED>" if name == hAuthorization else value)  #79 (line in Coconut source)

        _coconut_where_hide_0 = _coconut_lambda_0  #78 (line in Coconut source)
        _coconut_where_shown_0 = [(name, (tuple)((map)(_coconut_where_hide_0, x)) if name == "requestHeaders" else x)  #82 (line in Coconut source)
            for name, x in zip(self._fields, self)]  #83 (line in Coconut source)


        return "Request(" + ", ".join((f"{name}={x!r}" for name, x in _coconut_where_shown_0)) + ")"  #77 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestPath', 'requestQueryString', 'requestBody', 'requestAccept', 'requestHeaders', 'requestHttpVersion', 'requestMethod'))  #81 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #87 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #97 (line in Coconut source)
if TYPE_CHECKING:  #87 (line in Coconut source)
    class _coconut_data_fields_Response(_coconut.typing.Tuple['Status', '_coconut.typing.Sequence[Header]', 'HttpVersion', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
        __match_args__ = ('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody')  #87 (line in Coconut source)
        def __new__(cls,  #87 (line in Coconut source)
            responseStatusCode: 'Status',  #88 (line in Coconut source)
            responseHeaders: '_coconut.typing.Sequence[Header]',  #89 (line in Coconut source)
            responseHttpVersion: 'HttpVersion',  #90 (line in Coconut source)
            responseBody: '_coconut_typevar_A_1'):  #91 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def responseStatusCode(self) -> 'Status':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def responseHeaders(self) -> '_coconut.typing.Sequence[Header]':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def responseHttpVersion(self) -> 'HttpVersion':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
        @_coconut.property  #87 (line in Coconut source)
        def responseBody(self) -> '_coconut_typevar_A_1':  #87 (line in Coconut source)
            raise _coconut.NotImplementedError()  #87 (line in Coconut source)
else:  #87 (line in Coconut source)
    class _coconut_data_fields_Response(_coconut.NamedTuple("Response", [("responseStatusCode", 'Status'), ("responseHeaders", '_coconut.typing.Sequence[Header]'), ("responseHttpVersion", 'HttpVersion'), ("responseBody", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
        __slots__ = ()  #87 (line in Coconut source)
class Response(_coconut_data_fields_Response[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #87 (line in Coconut source)
    """
    data ResponseF a = Response {responseStatusCode :: Status, responseHeaders :: Seq Header, responseHttpVersion :: HttpVersion, responseBody :: a}
    """  #95 (line in Coconut source)

    __slots__ = ()  #87 (line in Coconut source)
    _coconut_is_data = True  #87 (line in Coconut source)
    __match_args__ = ('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody')  #87 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #87 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #87 (line in Coconut source)
    def __eq__(self, other):  #87 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #87 (line in Coconut source)
    def __hash__(self):  #87 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #87 (line in Coconut source)
    if not TYPE_CHECKING:  #87 (line in Coconut source)
        responseStatusCode: Status  #87 (line in Coconut source)
        responseHeaders: _coconut.typing.Sequence[Header]  #87 (line in Coconut source)
        responseHttpVersion: HttpVersion  #87 (line in Coconut source)
        responseBody: _coconut_typevar_A_1  #87 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #87 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #87 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #87 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #87 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #87 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (responseStatusCode, responseHeaders, responseHttpVersion, responseBody,) = _coconut.data_field_getters(4)  #87 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #87 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Response[_coconut_typevar_B_0]:  #97 (line in Coconut source)
        return Response(  #98 (line in Coconut source)
            self.responseStatusCode,  #99 (line in Coconut source)
            self.responseHeaders,  #100 (line in Coconut source)
            self.responseHttpVersion,  #101 (line in Coconut source)
            func(self.responseBody))  #102 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody'))  #98 (line in Coconut source)

class _coconut_union_ClientError(_coconut.union_base):  #106 (line in Coconut source)
    """
    data ClientError
        = FailureResponse (RequestF () (BaseUrl, ByteString)) Response
        | DecodeFailure Text Response
        | UnsupportedContentType MediaType Response
        | InvalidContentTypeHeader Response
        | ConnectionError SomeException
    -- a response with another status than the API has, one that isn't of the
    --  API's type (or content type), or none at all
    """  #116 (line in Coconut source)
    __slots__ = ()  #106 (line in Coconut source)
    if TYPE_CHECKING:  #106 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FailureResponse], _coconut.typing.Type[DecodeFailure], _coconut.typing.Type[UnsupportedContentType], _coconut.typing.Type[InvalidContentTypeHeader], _coconut.typing.Type[ConnectionError]], ...]]'  #106 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClientError]]'  #106 (line in Coconut source)
    else:  #106 (line in Coconut source)
        _coconut_union_variants = ('FailureResponse', 'DecodeFailure', 'UnsupportedContentType', 'InvalidContentTypeHeader', 'ConnectionError')  #106 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClientError = _coconut.class_named(_coconut_py_str('ClientError'))(_coconut_union_ClientError)  #106 (line in Coconut source)
class FailureResponse(_coconut_union_ClientError, _coconut.NamedTuple("FailureResponse", [("request", 'Request'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('request', 'response')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        request: Request  #117 (line in Coconut source)
        response: Response[bytes]  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (request, response,) = _coconut.data_field_getters(2)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('request', 'response'))  #117 (line in Coconut source)
class DecodeFailure(_coconut_union_ClientError, _coconut.NamedTuple("DecodeFailure", [("message", 'str'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('message', 'response')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        message: str  #118 (line in Coconut source)
        response: Response[bytes]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, response,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'response'))  #118 (line in Coconut source)
class UnsupportedContentType(_coconut_union_ClientError, _coconut.NamedTuple("UnsupportedContentType", [("contentType", 'MediaType'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('contentType', 'response')  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        contentType: MediaType  #119 (line in Coconut source)
        response: Response[bytes]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType, response,) = _coconut.data_field_getters(2)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType', 'response'))  #119 (line in Coconut source)
class InvalidContentTypeHeader(_coconut_union_ClientError, _coconut.NamedTuple("InvalidContentTypeHeader", [("response", 'Response[bytes]')]), _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('response',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        response: Response[bytes]  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (response,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('response',))  #120 (line in Coconut source)
class ConnectionError(_coconut_union_ClientError, _coconut.NamedTuple("ConnectionError", [("exception", 'Exception')]), _coconut.union_variant):  #121 (line in Coconut source)
    __slots__ = ()  #121 (line in Coconut source)
    _coconut_is_data = True  #121 (line in Coconut source)
    __match_args__ = ('exception',)  #121 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #121 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #121 (line in Coconut source)
    def __eq__(self, other):  #121 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #121 (line in Coconut source)
    def __hash__(self):  #121 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #121 (line in Coconut source)
    if not TYPE_CHECKING:  #121 (line in Coconut source)
        exception: Exception  #121 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #121 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #121 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #121 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #121 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #121 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #121 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #121 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #121 (line in Coconut source)


#: type ClientApplication = Request -> ClientM Response
if TYPE_CHECKING:  #106 (line in Coconut source)
    ClientError = FailureResponse | DecodeFailure | UnsupportedContentType | InvalidContentTypeHeader | ConnectionError  #106 (line in Coconut source)
else:  #106 (line in Coconut source)
    _coconut_union_ClientError.__union_variants__ = (FailureResponse, DecodeFailure, UnsupportedContentType, InvalidContentTypeHeader, ConnectionError)  #106 (line in Coconut source)
    _coconut_union_ClientError.__union__ = _coconut_union_ClientError  #106 (line in Coconut source)
    ClientError = _coconut_union_ClientError  #106 (line in Coconut source)

if TYPE_CHECKING:  #125 (line in Coconut source)
    ClientApplication = _coconut.TypeAliasType("ClientApplication", '_coconut.typing.Callable[[Request], ClientM[Response[T.Any]]]')  # type: _coconut.typing.TypeAlias  #125 (line in Coconut source)
else:  #125 (line in Coconut source)
    ClientApplication = _coconut_type_alias('ClientApplication', '_coconut.typing.Callable[[Request], ClientM[Response[T.Any]]]', _coconut.globals())  #125 (line in Coconut source)

#: type ClientMiddleware = ClientApplication -> ClientApplication
if TYPE_CHECKING:  #127 (line in Coconut source)
    ClientMiddleware = _coconut.TypeAliasType("ClientMiddleware", '_coconut.typing.Callable[[ClientApplication], ClientApplication]')  # type: _coconut.typing.TypeAlias  #127 (line in Coconut source)
else:  #127 (line in Coconut source)
    ClientMiddleware = _coconut_type_alias('ClientMiddleware', '_coconut.typing.Callable[[ClientApplication], ClientApplication]', _coconut.globals())  #127 (line in Coconut source)



class ClientEnv(_coconut.NamedTuple("ClientEnv", [("manager", 'T.Any'), ("baseUrl", 'BaseUrl'), ("cookieJar", 'Maybe[T.Any]'), ("makeClientRequest", '_coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]'), ("middleware", 'ClientMiddleware')])):  #130 (line in Coconut source)
    """
    data ClientEnv = ClientEnv
        {manager :: Manager, baseUrl :: BaseUrl, cookieJar :: Maybe (TVar CookieJar),
         makeClientRequest :: BaseUrl -> Request -> IO Network.HTTP.Client.Request, middleware :: ClientMiddleware}
    -- see mkClientEnv
    """  #142 (line in Coconut source)


    #: newtype ClientM a = ClientM {unClientM :: ReaderT ClientEnv (ExceptT ClientError IO) a}
    #: -- what asks for something, and waits for it
    __slots__ = ()  #130 (line in Coconut source)
    _coconut_is_data = True  #130 (line in Coconut source)
    __match_args__ = ('manager', 'baseUrl', 'cookieJar', 'makeClientRequest', 'middleware')  #130 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #130 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #130 (line in Coconut source)
    def __eq__(self, other):  #130 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #130 (line in Coconut source)
    def __hash__(self):  #130 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        manager: T.Any  #130 (line in Coconut source)
        baseUrl: BaseUrl  #130 (line in Coconut source)
        cookieJar: Maybe[T.Any]  #130 (line in Coconut source)
        makeClientRequest: _coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]  #130 (line in Coconut source)
        middleware: ClientMiddleware  #130 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #130 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #130 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #130 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #130 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #130 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (manager, baseUrl, cookieJar, makeClientRequest, middleware,) = _coconut.data_field_getters(5)  #130 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #130 (line in Coconut source)
    def __new__(cls,  #130 (line in Coconut source)
        manager: T.Any,  #131 (line in Coconut source)
        baseUrl: BaseUrl,  #132 (line in Coconut source)
        cookieJar: Maybe[T.Any]=nothing,  #133 (line in Coconut source)
        makeClientRequest: _coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]=None,  #134 (line in Coconut source)
        middleware: ClientMiddleware=ident):  #135 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (manager, baseUrl, cookieJar, makeClientRequest, middleware))  #130 (line in Coconut source)
    if not TYPE_CHECKING:  #130 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #130 (line in Coconut source)
        _field_defaults = {"cookieJar": __new__.__defaults__[0], "makeClientRequest": __new__.__defaults__[1], "middleware": __new__.__defaults__[2]}  #130 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('manager', 'baseUrl', 'cookieJar', 'makeClientRequest', 'middleware'))  #130 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #147 (line in Coconut source)
if TYPE_CHECKING:  #147 (line in Coconut source)
    ClientM = _coconut.TypeAliasType("ClientM", 'ReaderT[ClientEnv, ExceptT, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #147 (line in Coconut source)
else:  #147 (line in Coconut source)
    ClientM = _coconut_type_alias('ClientM', 'ReaderT[ClientEnv, ExceptT, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #147 (line in Coconut source)



__all__ = [  #150 (line in Coconut source)
    "ServerError",  #151 (line in Coconut source)
    "Scheme",  #152 (line in Coconut source)
    "BaseUrl",  #153 (line in Coconut source)
    "Request",  #154 (line in Coconut source)
    "Response",  #155 (line in Coconut source)
    "ClientError",  #156 (line in Coconut source)
    "ClientEnv",  #157 (line in Coconut source)
    "Handler",  #158 (line in Coconut source)
    "ClientApplication",  #159 (line in Coconut source)
    "ClientMiddleware",  #160 (line in Coconut source)
    "ClientM",  #161 (line in Coconut source)
    "Http",  #162 (line in Coconut source)
    "Https",  #163 (line in Coconut source)
    "FailureResponse",  #164 (line in Coconut source)
    "DecodeFailure",  #165 (line in Coconut source)
    "UnsupportedContentType",  #166 (line in Coconut source)
    "InvalidContentTypeHeader",  #167 (line in Coconut source)
    "ConnectionError"]  #168 (line in Coconut source)
