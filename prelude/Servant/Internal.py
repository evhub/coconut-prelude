#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0x87bec53a

# Compiled with Coconut version 3.4.0-post_dev141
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
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #6 (line in Coconut source)
    import typing as T  #6 (line in Coconut source)
else:  #6 (line in Coconut source)
    try:  #6 (line in Coconut source)
        T = _coconut.typing  #6 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #6 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #6 (line in Coconut source)

from prelude.base.io import IO  #8 (line in Coconut source)
from prelude.base.types import Maybe  #9 (line in Coconut source)
from prelude.base.types import nothing  #9 (line in Coconut source)
from prelude.Control.Monad.Trans.Except import ExceptT  #10 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #11 (line in Coconut source)
from prelude.Network.HTTP.Media import MediaType  #12 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import Header  #13 (line in Coconut source)
from prelude.Network.HTTP.Types.Header import hAuthorization  #13 (line in Coconut source)
from prelude.Network.HTTP.Types.Status import Status  #14 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import HttpVersion  #15 (line in Coconut source)
from prelude.Network.HTTP.Types.Version import http11  #15 (line in Coconut source)

# Servers:


class ServerError(_coconut.NamedTuple("ServerError", [("errHTTPCode", 'int'), ("errReasonPhrase", 'str'), ("errBody", 'bytes'), ("errHeaders", '_coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]')])):  #20 (line in Coconut source)
    """
    data ServerError = ServerError {errHTTPCode :: Int, errReasonPhrase :: String, errBody :: ByteString, errHeaders :: [Header]}
    -- what a handler fails with: throwError(err404._replace(errBody=b"There's no such user."))
    """  #29 (line in Coconut source)


    #: type Handler = ExceptT ServerError IO
    #: -- what answers a request
    __slots__ = ()  #20 (line in Coconut source)
    _coconut_is_data = True  #20 (line in Coconut source)
    __match_args__ = ('errHTTPCode', 'errReasonPhrase', 'errBody', 'errHeaders')  #20 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #20 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #20 (line in Coconut source)
    def __eq__(self, other):  #20 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #20 (line in Coconut source)
    def __hash__(self):  #20 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        errHTTPCode: int  #20 (line in Coconut source)
        errReasonPhrase: str  #20 (line in Coconut source)
        errBody: bytes  #20 (line in Coconut source)
        errHeaders: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]  #20 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #20 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #20 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #20 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #20 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #20 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (errHTTPCode, errReasonPhrase, errBody, errHeaders,) = _coconut.data_field_getters(4)  #20 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #20 (line in Coconut source)
    def __new__(cls,  #20 (line in Coconut source)
        errHTTPCode: int,  #21 (line in Coconut source)
        errReasonPhrase: str="",  #22 (line in Coconut source)
        errBody: bytes=b"",  #23 (line in Coconut source)
        errHeaders: _coconut.typing.Sequence[(_coconut.typing.Tuple[T.Any, _coconut.typing.Union[bytes, str]])]=[]):  #24 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (errHTTPCode, errReasonPhrase, errBody, errHeaders))  #20 (line in Coconut source)
    if not TYPE_CHECKING:  #20 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0], 2: __new__.__defaults__[1], 3: __new__.__defaults__[2]}  #20 (line in Coconut source)
        _field_defaults = {"errReasonPhrase": __new__.__defaults__[0], "errBody": __new__.__defaults__[1], "errHeaders": __new__.__defaults__[2]}  #20 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('errHTTPCode', 'errReasonPhrase', 'errBody', 'errHeaders'))  #20 (line in Coconut source)

_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #34 (line in Coconut source)
if TYPE_CHECKING:  #34 (line in Coconut source)
    Handler = _coconut.TypeAliasType("Handler", 'ExceptT[ServerError, IO, _coconut_typevar_A_0]', type_params=(_coconut_typevar_A_0,))  # type: _coconut.typing.TypeAlias  #34 (line in Coconut source)
else:  #34 (line in Coconut source)
    Handler = _coconut_type_alias('Handler', 'ExceptT[ServerError, IO, _coconut_typevar_A_0]', _coconut.globals(), None, None, (_coconut_typevar_A_0,))  #34 (line in Coconut source)



# Clients:


class _coconut_union_Scheme(_coconut.union_base):  #40 (line in Coconut source)
    """
    data Scheme = Http | Https
    """  #43 (line in Coconut source)
    __slots__ = ()  #40 (line in Coconut source)
    if TYPE_CHECKING:  #40 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Http], _coconut.typing.Type[Https]], ...]]'  #40 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Scheme]]'  #40 (line in Coconut source)
    else:  #40 (line in Coconut source)
        _coconut_union_variants = ('Http', 'Https')  #40 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Scheme = _coconut.class_named(_coconut_py_str('Scheme'))(_coconut_union_Scheme)  #40 (line in Coconut source)
class Http(_coconut_union_Scheme, _coconut.collections.namedtuple("Http", ()), _coconut.union_variant):  #44 (line in Coconut source)
    __slots__ = ()  #44 (line in Coconut source)
    _coconut_is_data = True  #44 (line in Coconut source)
    __match_args__ = ()  #44 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #44 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #44 (line in Coconut source)
    def __eq__(self, other):  #44 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #44 (line in Coconut source)
    def __hash__(self):  #44 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #44 (line in Coconut source)
    if not TYPE_CHECKING:  #44 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #44 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #44 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #44 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #44 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #44 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #44 (line in Coconut source)

class Https(_coconut_union_Scheme, _coconut.collections.namedtuple("Https", ()), _coconut.union_variant):  #45 (line in Coconut source)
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



if TYPE_CHECKING:  #40 (line in Coconut source)
    Scheme: _coconut.typing.TypeAlias = Http | Https  #40 (line in Coconut source)
else:  #40 (line in Coconut source)
    _coconut_union_Scheme.__union_variants__ = (Http, Https)  #40 (line in Coconut source)
    _coconut_union_Scheme.__union__ = _coconut_union_Scheme  #40 (line in Coconut source)
    Scheme = _coconut_union_Scheme  #40 (line in Coconut source)

class BaseUrl(_coconut.NamedTuple("BaseUrl", [("baseUrlScheme", 'Scheme'), ("baseUrlHost", 'str'), ("baseUrlPort", 'int'), ("baseUrlPath", 'str')])):  #48 (line in Coconut source)
    """
    data BaseUrl = BaseUrl {baseUrlScheme :: Scheme, baseUrlHost :: String, baseUrlPort :: Int, baseUrlPath :: String}
    -- where an API is: BaseUrl(Http(), "localhost", 8080), or see parseBaseUrl
    """  #57 (line in Coconut source)


    __slots__ = ()  #48 (line in Coconut source)
    _coconut_is_data = True  #48 (line in Coconut source)
    __match_args__ = ('baseUrlScheme', 'baseUrlHost', 'baseUrlPort', 'baseUrlPath')  #48 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #48 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #48 (line in Coconut source)
    def __eq__(self, other):  #48 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #48 (line in Coconut source)
    def __hash__(self):  #48 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        baseUrlScheme: Scheme  #48 (line in Coconut source)
        baseUrlHost: str  #48 (line in Coconut source)
        baseUrlPort: int  #48 (line in Coconut source)
        baseUrlPath: str  #48 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #48 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #48 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #48 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #48 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #48 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (baseUrlScheme, baseUrlHost, baseUrlPort, baseUrlPath,) = _coconut.data_field_getters(4)  #48 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #48 (line in Coconut source)
    def __new__(cls,  #48 (line in Coconut source)
        baseUrlScheme: Scheme,  #49 (line in Coconut source)
        baseUrlHost: str,  #50 (line in Coconut source)
        baseUrlPort: int,  #51 (line in Coconut source)
        baseUrlPath: str=""):  #52 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (baseUrlScheme, baseUrlHost, baseUrlPort, baseUrlPath))  #48 (line in Coconut source)
    if not TYPE_CHECKING:  #48 (line in Coconut source)
        _coconut_data_defaults = {3: __new__.__defaults__[0]}  #48 (line in Coconut source)
        _field_defaults = {"baseUrlPath": __new__.__defaults__[0]}  #48 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('baseUrlScheme', 'baseUrlHost', 'baseUrlPort', 'baseUrlPath'))  #48 (line in Coconut source)

class Request(_coconut.NamedTuple("Request", [("requestPath", 'bytes'), ("requestQueryString", '_coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]'), ("requestBody", 'Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]'), ("requestAccept", '_coconut.typing.Sequence[MediaType]'), ("requestHeaders", '_coconut.typing.Sequence[Header]'), ("requestHttpVersion", 'HttpVersion'), ("requestMethod", 'bytes')])):  #60 (line in Coconut source)
    """
    data RequestF body path = Request {requestPath :: path, requestQueryString :: Seq QueryItem, requestBody :: Maybe (body, MediaType), ...}
    -- what a client is putting together. The path and the values in the query
    --  string are already encoded, and the body is bytes, or a conduit of them.
    """  #73 (line in Coconut source)

    __slots__ = ()  #60 (line in Coconut source)
    _coconut_is_data = True  #60 (line in Coconut source)
    __match_args__ = ('requestPath', 'requestQueryString', 'requestBody', 'requestAccept', 'requestHeaders', 'requestHttpVersion', 'requestMethod')  #60 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #60 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #60 (line in Coconut source)
    def __eq__(self, other):  #60 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #60 (line in Coconut source)
    def __hash__(self):  #60 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        requestPath: bytes  #60 (line in Coconut source)
        requestQueryString: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]  #60 (line in Coconut source)
        requestBody: Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]  #60 (line in Coconut source)
        requestAccept: _coconut.typing.Sequence[MediaType]  #60 (line in Coconut source)
        requestHeaders: _coconut.typing.Sequence[Header]  #60 (line in Coconut source)
        requestHttpVersion: HttpVersion  #60 (line in Coconut source)
        requestMethod: bytes  #60 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #60 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #60 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #60 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #60 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (requestPath, requestQueryString, requestBody, requestAccept, requestHeaders, requestHttpVersion, requestMethod,) = _coconut.data_field_getters(7)  #60 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #60 (line in Coconut source)
    def __new__(cls,  #60 (line in Coconut source)
        requestPath: bytes=b"",  #61 (line in Coconut source)
        requestQueryString: _coconut.typing.Sequence[(_coconut.typing.Tuple[bytes, Maybe[bytes]])]=(),  #62 (line in Coconut source)
        requestBody: Maybe[(_coconut.typing.Tuple[T.Any, MediaType])]=nothing,  #63 (line in Coconut source)
        requestAccept: _coconut.typing.Sequence[MediaType]=(),  #64 (line in Coconut source)
        requestHeaders: _coconut.typing.Sequence[Header]=(),  #65 (line in Coconut source)
        requestHttpVersion: HttpVersion=http11,  #66 (line in Coconut source)
        requestMethod: bytes=b"GET"):  #67 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (requestPath, requestQueryString, requestBody, requestAccept, requestHeaders, requestHttpVersion, requestMethod))  #60 (line in Coconut source)
    if not TYPE_CHECKING:  #60 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6]}  #60 (line in Coconut source)
        _field_defaults = {"requestPath": __new__.__defaults__[0], "requestQueryString": __new__.__defaults__[1], "requestBody": __new__.__defaults__[2], "requestAccept": __new__.__defaults__[3], "requestHeaders": __new__.__defaults__[4], "requestHttpVersion": __new__.__defaults__[5], "requestMethod": __new__.__defaults__[6]}  #60 (line in Coconut source)

    def __repr__(self) -> str:  #75 (line in Coconut source)
        @_coconut_match_params('1 _coconut_match_arg_0')  #77 (line in Coconut source)
        def _coconut_lambda_0(_coconut_match_first_arg: _coconut.typing.Any = _coconut_sentinel, *_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #77 (line in Coconut source)
            if TYPE_CHECKING:  #77 (line in Coconut source)
                _coconut_match_set_name_name = _coconut.unmatched  #77 (line in Coconut source)
                _coconut_match_set_name_value = _coconut.unmatched  #77 (line in Coconut source)
                name = _coconut.unmatched  #77 (line in Coconut source)
                value = _coconut.unmatched  #77 (line in Coconut source)
            _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #77 (line in Coconut source)
            if not TYPE_CHECKING and (_coconut_match_first_arg is not _coconut_sentinel):  #77 (line in Coconut source)
                _coconut_match_args = (_coconut_match_first_arg,) + _coconut_match_args  #77 (line in Coconut source)
            _coconut_match_args_len = _coconut.len(_coconut_match_args)  #77 (line in Coconut source)
            if not (_coconut_match_args_len == 1):  #77 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)
            _coconut_match_temp_0 = _coconut_match_args[0]  #77 (line in Coconut source)
            if not (((_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list) or _coconut.isinstance(_coconut_match_temp_0, _coconut.abc.Sequence) and (TYPE_CHECKING or _coconut.getattr(_coconut_match_temp_0, "ndim", 1) != 0))) and (_coconut.len(_coconut_match_temp_0) == 2)):  #77 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)
            _coconut_match_set_name_name = _coconut_match_temp_0[0]  #77 (line in Coconut source)
            _coconut_match_set_name_value = _coconut_match_temp_0[1]  #77 (line in Coconut source)
            if _coconut_match_kwargs:  #77 (line in Coconut source)
                raise _coconut_FunctionMatchError('def ((name, value))', _coconut_match_args, _coconut_match_kwargs)  #77 (line in Coconut source)
            name = _coconut_match_set_name_name  #77 (line in Coconut source)
            value = _coconut_match_set_name_value  #77 (line in Coconut source)
            if not TYPE_CHECKING and (not (_coconut.isinstance(_coconut_match_temp_0, _coconut.tuple) or _coconut.isinstance(_coconut_match_temp_0, _coconut.list)) and _coconut.isinstance(_coconut_match_temp_0, _coconut.str_like_types)):  #77 (line in Coconut source)
                _coconut.warnings.warn('found deprecated non-Python pattern-matching behavior in \'def ((name, value))\': a string was matched by a sequence pattern or a non-sequence iterable was matched by a star or tuple pattern, which will no longer match in Coconut v4 for consistency with Python pattern-matching (use a lazy list pattern like \'(| x, *xs |)\' to match any iterable or a string pattern like \'a + "," + b\' to match strings)', _coconut_CoconutWarning)  #77 (line in Coconut source)
            return (name, b"<REDACTED>" if name == hAuthorization else value)  #78 (line in Coconut source)

        _coconut_where_hide_0 = _coconut_lambda_0  #77 (line in Coconut source)
        _coconut_where_shown_0 = [(name, (tuple)((map)(_coconut_where_hide_0, x)) if name == "requestHeaders" else x)  #81 (line in Coconut source)
            for name, x in zip(self._fields, self)]  #82 (line in Coconut source)


        return "Request(" + ", ".join([f"{name}={x!r}" for name, x in _coconut_where_shown_0]) + ")"  #76 (line in Coconut source)


    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('requestPath', 'requestQueryString', 'requestBody', 'requestAccept', 'requestHeaders', 'requestHttpVersion', 'requestMethod'))  #80 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #86 (line in Coconut source)
_coconut_typevar_B_0 = _coconut.typing.TypeVar("_coconut_typevar_B_0", infer_variance=True)  #96 (line in Coconut source)
if TYPE_CHECKING:  #86 (line in Coconut source)
    class _coconut_data_fields_Response(_coconut.typing.Tuple['Status', '_coconut.typing.Sequence[Header]', 'HttpVersion', '_coconut_typevar_A_1'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
        __match_args__ = ('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody')  #86 (line in Coconut source)
        def __new__(cls,  #86 (line in Coconut source)
            responseStatusCode: 'Status',  #87 (line in Coconut source)
            responseHeaders: '_coconut.typing.Sequence[Header]',  #88 (line in Coconut source)
            responseHttpVersion: 'HttpVersion',  #89 (line in Coconut source)
            responseBody: '_coconut_typevar_A_1'):  #90 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def responseStatusCode(self) -> 'Status':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def responseHeaders(self) -> '_coconut.typing.Sequence[Header]':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def responseHttpVersion(self) -> 'HttpVersion':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
        @_coconut.property  #86 (line in Coconut source)
        def responseBody(self) -> '_coconut_typevar_A_1':  #86 (line in Coconut source)
            raise _coconut.NotImplementedError()  #86 (line in Coconut source)
else:  #86 (line in Coconut source)
    class _coconut_data_fields_Response(_coconut.NamedTuple("Response", [("responseStatusCode", 'Status'), ("responseHeaders", '_coconut.typing.Sequence[Header]'), ("responseHttpVersion", 'HttpVersion'), ("responseBody", '_coconut_typevar_A_1')]), _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
        __slots__ = ()  #86 (line in Coconut source)
class Response(_coconut_data_fields_Response[_coconut_typevar_A_1], _coconut.typing.Generic[_coconut_typevar_A_1]):  #86 (line in Coconut source)
    """
    data ResponseF a = Response {responseStatusCode :: Status, responseHeaders :: Seq Header, responseHttpVersion :: HttpVersion, responseBody :: a}
    """  #94 (line in Coconut source)

    __slots__ = ()  #86 (line in Coconut source)
    _coconut_is_data = True  #86 (line in Coconut source)
    __match_args__ = ('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody')  #86 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #86 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #86 (line in Coconut source)
    def __eq__(self, other):  #86 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #86 (line in Coconut source)
    def __hash__(self):  #86 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #86 (line in Coconut source)
    if not TYPE_CHECKING:  #86 (line in Coconut source)
        responseStatusCode: Status  #86 (line in Coconut source)
        responseHeaders: _coconut.typing.Sequence[Header]  #86 (line in Coconut source)
        responseHttpVersion: HttpVersion  #86 (line in Coconut source)
        responseBody: _coconut_typevar_A_1  #86 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #86 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #86 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #86 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #86 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #86 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #86 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (responseStatusCode, responseHeaders, responseHttpVersion, responseBody,) = _coconut.data_field_getters(4)  #86 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #86 (line in Coconut source)

    def __fmap__(self, func: _coconut.typing.Callable[[_coconut_typevar_A_1], _coconut_typevar_B_0]) -> Response[_coconut_typevar_B_0]:  #96 (line in Coconut source)
        return Response(  #97 (line in Coconut source)
            self.responseStatusCode,  #98 (line in Coconut source)
            self.responseHeaders,  #99 (line in Coconut source)
            self.responseHttpVersion,  #100 (line in Coconut source)
            func(self.responseBody))  #101 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('responseStatusCode', 'responseHeaders', 'responseHttpVersion', 'responseBody'))  #97 (line in Coconut source)

class _coconut_union_ClientError(_coconut.union_base):  #105 (line in Coconut source)
    """
    data ClientError
        = FailureResponse (RequestF () (BaseUrl, ByteString)) Response
        | DecodeFailure Text Response
        | UnsupportedContentType MediaType Response
        | InvalidContentTypeHeader Response
        | ConnectionError SomeException
    -- a response with another status than the API has, one that isn't of the
    --  API's type (or content type), or none at all
    """  #115 (line in Coconut source)
    __slots__ = ()  #105 (line in Coconut source)
    if TYPE_CHECKING:  #105 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[FailureResponse], _coconut.typing.Type[DecodeFailure], _coconut.typing.Type[UnsupportedContentType], _coconut.typing.Type[InvalidContentTypeHeader], _coconut.typing.Type[ConnectionError]], ...]]'  #105 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_ClientError]]'  #105 (line in Coconut source)
    else:  #105 (line in Coconut source)
        _coconut_union_variants = ('FailureResponse', 'DecodeFailure', 'UnsupportedContentType', 'InvalidContentTypeHeader', 'ConnectionError')  #105 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_ClientError = _coconut.class_named(_coconut_py_str('ClientError'))(_coconut_union_ClientError)  #105 (line in Coconut source)
class FailureResponse(_coconut_union_ClientError, _coconut.NamedTuple("FailureResponse", [("request", 'Request'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #116 (line in Coconut source)
    __slots__ = ()  #116 (line in Coconut source)
    _coconut_is_data = True  #116 (line in Coconut source)
    __match_args__ = ('request', 'response')  #116 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #116 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #116 (line in Coconut source)
    def __eq__(self, other):  #116 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #116 (line in Coconut source)
    def __hash__(self):  #116 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #116 (line in Coconut source)
    if not TYPE_CHECKING:  #116 (line in Coconut source)
        request: Request  #116 (line in Coconut source)
        response: Response[bytes]  #116 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #116 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #116 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #116 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #116 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #116 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (request, response,) = _coconut.data_field_getters(2)  #116 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #116 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('request', 'response'))  #116 (line in Coconut source)
class DecodeFailure(_coconut_union_ClientError, _coconut.NamedTuple("DecodeFailure", [("message", 'str'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #117 (line in Coconut source)
    __slots__ = ()  #117 (line in Coconut source)
    _coconut_is_data = True  #117 (line in Coconut source)
    __match_args__ = ('message', 'response')  #117 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #117 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #117 (line in Coconut source)
    def __eq__(self, other):  #117 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #117 (line in Coconut source)
    def __hash__(self):  #117 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #117 (line in Coconut source)
    if not TYPE_CHECKING:  #117 (line in Coconut source)
        message: str  #117 (line in Coconut source)
        response: Response[bytes]  #117 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #117 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #117 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #117 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #117 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #117 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (message, response,) = _coconut.data_field_getters(2)  #117 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #117 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('message', 'response'))  #117 (line in Coconut source)
class UnsupportedContentType(_coconut_union_ClientError, _coconut.NamedTuple("UnsupportedContentType", [("contentType", 'MediaType'), ("response", 'Response[bytes]')]), _coconut.union_variant):  #118 (line in Coconut source)
    __slots__ = ()  #118 (line in Coconut source)
    _coconut_is_data = True  #118 (line in Coconut source)
    __match_args__ = ('contentType', 'response')  #118 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #118 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #118 (line in Coconut source)
    def __eq__(self, other):  #118 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #118 (line in Coconut source)
    def __hash__(self):  #118 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #118 (line in Coconut source)
    if not TYPE_CHECKING:  #118 (line in Coconut source)
        contentType: MediaType  #118 (line in Coconut source)
        response: Response[bytes]  #118 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #118 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #118 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #118 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #118 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #118 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contentType, response,) = _coconut.data_field_getters(2)  #118 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #118 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contentType', 'response'))  #118 (line in Coconut source)
class InvalidContentTypeHeader(_coconut_union_ClientError, _coconut.NamedTuple("InvalidContentTypeHeader", [("response", 'Response[bytes]')]), _coconut.union_variant):  #119 (line in Coconut source)
    __slots__ = ()  #119 (line in Coconut source)
    _coconut_is_data = True  #119 (line in Coconut source)
    __match_args__ = ('response',)  #119 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #119 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #119 (line in Coconut source)
    def __eq__(self, other):  #119 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #119 (line in Coconut source)
    def __hash__(self):  #119 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #119 (line in Coconut source)
    if not TYPE_CHECKING:  #119 (line in Coconut source)
        response: Response[bytes]  #119 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #119 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #119 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #119 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #119 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #119 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (response,) = _coconut.data_field_getters(1)  #119 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #119 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('response',))  #119 (line in Coconut source)
class ConnectionError(_coconut_union_ClientError, _coconut.NamedTuple("ConnectionError", [("exception", 'Exception')]), _coconut.union_variant):  #120 (line in Coconut source)
    __slots__ = ()  #120 (line in Coconut source)
    _coconut_is_data = True  #120 (line in Coconut source)
    __match_args__ = ('exception',)  #120 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #120 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #120 (line in Coconut source)
    def __eq__(self, other):  #120 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #120 (line in Coconut source)
    def __hash__(self):  #120 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #120 (line in Coconut source)
    if not TYPE_CHECKING:  #120 (line in Coconut source)
        exception: Exception  #120 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #120 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #120 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #120 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #120 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #120 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (exception,) = _coconut.data_field_getters(1)  #120 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #120 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('exception',))  #120 (line in Coconut source)


#: type ClientApplication = Request -> ClientM Response
if TYPE_CHECKING:  #105 (line in Coconut source)
    ClientError: _coconut.typing.TypeAlias = FailureResponse | DecodeFailure | UnsupportedContentType | InvalidContentTypeHeader | ConnectionError  #105 (line in Coconut source)
else:  #105 (line in Coconut source)
    _coconut_union_ClientError.__union_variants__ = (FailureResponse, DecodeFailure, UnsupportedContentType, InvalidContentTypeHeader, ConnectionError)  #105 (line in Coconut source)
    _coconut_union_ClientError.__union__ = _coconut_union_ClientError  #105 (line in Coconut source)
    ClientError = _coconut_union_ClientError  #105 (line in Coconut source)

if TYPE_CHECKING:  #124 (line in Coconut source)
    ClientApplication = _coconut.TypeAliasType("ClientApplication", '_coconut.typing.Callable[[Request], ClientM[Response[T.Any]]]')  # type: _coconut.typing.TypeAlias  #124 (line in Coconut source)
else:  #124 (line in Coconut source)
    ClientApplication = _coconut_type_alias('ClientApplication', '_coconut.typing.Callable[[Request], ClientM[Response[T.Any]]]', _coconut.globals())  #124 (line in Coconut source)

#: type ClientMiddleware = ClientApplication -> ClientApplication
if TYPE_CHECKING:  #126 (line in Coconut source)
    ClientMiddleware = _coconut.TypeAliasType("ClientMiddleware", '_coconut.typing.Callable[[ClientApplication], ClientApplication]')  # type: _coconut.typing.TypeAlias  #126 (line in Coconut source)
else:  #126 (line in Coconut source)
    ClientMiddleware = _coconut_type_alias('ClientMiddleware', '_coconut.typing.Callable[[ClientApplication], ClientApplication]', _coconut.globals())  #126 (line in Coconut source)



class ClientEnv(_coconut.NamedTuple("ClientEnv", [("manager", 'T.Any'), ("baseUrl", 'BaseUrl'), ("cookieJar", 'Maybe[T.Any]'), ("makeClientRequest", '_coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]'), ("middleware", 'ClientMiddleware')])):  #129 (line in Coconut source)
    """
    data ClientEnv = ClientEnv
        {manager :: Manager, baseUrl :: BaseUrl, cookieJar :: Maybe (TVar CookieJar),
         makeClientRequest :: BaseUrl -> Request -> IO Network.HTTP.Client.Request, middleware :: ClientMiddleware}
    -- see mkClientEnv
    """  #141 (line in Coconut source)


    #: newtype ClientM a = ClientM {unClientM :: ReaderT ClientEnv (ExceptT ClientError IO) a}
    #: -- what asks for something, and waits for it
    __slots__ = ()  #129 (line in Coconut source)
    _coconut_is_data = True  #129 (line in Coconut source)
    __match_args__ = ('manager', 'baseUrl', 'cookieJar', 'makeClientRequest', 'middleware')  #129 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #129 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #129 (line in Coconut source)
    def __eq__(self, other):  #129 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #129 (line in Coconut source)
    def __hash__(self):  #129 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        manager: T.Any  #129 (line in Coconut source)
        baseUrl: BaseUrl  #129 (line in Coconut source)
        cookieJar: Maybe[T.Any]  #129 (line in Coconut source)
        makeClientRequest: _coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]  #129 (line in Coconut source)
        middleware: ClientMiddleware  #129 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #129 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #129 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #129 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #129 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #129 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (manager, baseUrl, cookieJar, makeClientRequest, middleware,) = _coconut.data_field_getters(5)  #129 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #129 (line in Coconut source)
    def __new__(cls,  #129 (line in Coconut source)
        manager: T.Any,  #130 (line in Coconut source)
        baseUrl: BaseUrl,  #131 (line in Coconut source)
        cookieJar: Maybe[T.Any]=nothing,  #132 (line in Coconut source)
        makeClientRequest: _coconut.typing.Optional[(_coconut.typing.Callable[[BaseUrl, Request], IO[T.Any]])]=None,  #133 (line in Coconut source)
        middleware: ClientMiddleware=ident):  #134 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (manager, baseUrl, cookieJar, makeClientRequest, middleware))  #129 (line in Coconut source)
    if not TYPE_CHECKING:  #129 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0], 3: __new__.__defaults__[1], 4: __new__.__defaults__[2]}  #129 (line in Coconut source)
        _field_defaults = {"cookieJar": __new__.__defaults__[0], "makeClientRequest": __new__.__defaults__[1], "middleware": __new__.__defaults__[2]}  #129 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('manager', 'baseUrl', 'cookieJar', 'makeClientRequest', 'middleware'))  #129 (line in Coconut source)

_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #146 (line in Coconut source)
if TYPE_CHECKING:  #146 (line in Coconut source)
    ClientM = _coconut.TypeAliasType("ClientM", 'ReaderT[ClientEnv, ExceptT, _coconut_typevar_A_2]', type_params=(_coconut_typevar_A_2,))  # type: _coconut.typing.TypeAlias  #146 (line in Coconut source)
else:  #146 (line in Coconut source)
    ClientM = _coconut_type_alias('ClientM', 'ReaderT[ClientEnv, ExceptT, _coconut_typevar_A_2]', _coconut.globals(), None, None, (_coconut_typevar_A_2,))  #146 (line in Coconut source)



__all__ = [  #149 (line in Coconut source)
    "ServerError",  #150 (line in Coconut source)
    "Scheme",  #151 (line in Coconut source)
    "BaseUrl",  #152 (line in Coconut source)
    "Request",  #153 (line in Coconut source)
    "Response",  #154 (line in Coconut source)
    "ClientError",  #155 (line in Coconut source)
    "ClientEnv",  #156 (line in Coconut source)
    "Handler",  #157 (line in Coconut source)
    "ClientApplication",  #158 (line in Coconut source)
    "ClientMiddleware",  #159 (line in Coconut source)
    "ClientM",  #160 (line in Coconut source)
    "Http",  #161 (line in Coconut source)
    "Https",  #162 (line in Coconut source)
    "FailureResponse",  #163 (line in Coconut source)
    "DecodeFailure",  #164 (line in Coconut source)
    "UnsupportedContentType",  #165 (line in Coconut source)
    "InvalidContentTypeHeader",  #166 (line in Coconut source)
    "ConnectionError"]  #167 (line in Coconut source)
