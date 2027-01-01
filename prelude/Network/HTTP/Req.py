#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# __coconut_hash__ = 0xd0bd925a

# Compiled with Coconut version 3.4.0-post_dev141
# This file was compiled from ../../../prelude-source/Network/HTTP/Req.coco by the Coconut compiler; edit that file rather than this one.
# For a guide to writing Coconut, see http://coconut.readthedocs.io/en/develop/llms.txt (or run 'coconut --ai-docs').

"""
Network.HTTP.Req (the req package): HTTP requests, where everything about one
is an argument of one function.

    data Repo(name: str, stargazers_count: int)

    @do
    async def stars(owner: str, name: str) -> Req[int]:
        r = await req(
            GET,
            https("api.github.com") / "repos" / owner / name,
            NoReqBody(),
            jsonResponse(Repo),
            header("User-Agent", "stars") <> responseTimeout(5_000_000),
        )
        return pure(responseBody(r).stargazers_count)

    unIO(runReq(defaultHttpConfig, stars("evhub", "coconut")))

A response with a status that isn't 2xx is an HttpException, and a request that
times out is tried again, which an HttpConfig can change.

A path is made with /, for Haskell's (/~) and (/:), which encodes what's after
it, and query parameters with param("page", 2) for Haskell's "page" =: 2, joined
with (<>) like all options. req works in any monad that has
__handleHttpException__ (and __getHttpConfig__), or that wraps one, and in IO.
Haskell's types also check that a GET has no body, and that basicAuth is only
used with https; here, these are a TypeError and a ValueError.
"""

# Coconut Header: -------------------------------------------------------------

from __future__ import generator_stop, annotations
import sys as _coconut_sys
TYPE_CHECKING = False
if not TYPE_CHECKING:
    import os as _coconut_os
    _coconut_header_info = ('3.4.0-post_dev141', '39', True)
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



if TYPE_CHECKING:  #31 (line in Coconut source)
    import typing as T  #31 (line in Coconut source)
else:  #31 (line in Coconut source)
    try:  #31 (line in Coconut source)
        T = _coconut.typing  #31 (line in Coconut source)
    except _coconut.AttributeError as _coconut_imp_err:  #31 (line in Coconut source)
        raise _coconut.missing_package(_coconut_imp_err)  #31 (line in Coconut source)
from urllib.parse import unquote as _unquote  #32 (line in Coconut source)

from prelude.base.classes import ByType  #34 (line in Coconut source)
from prelude.base.classes import Polymorphic  #34 (line in Coconut source)
from prelude.base.classes import asTypeOf  #34 (line in Coconut source)
from prelude.base.classes import bind  #34 (line in Coconut source)
from prelude.base.classes import liftIO  #34 (line in Coconut source)
from prelude.base.classes import mconcat  #34 (line in Coconut source)
from prelude.base.classes import noInstance  #34 (line in Coconut source)
from prelude.base.classes import pure  #34 (line in Coconut source)
from prelude.base.instances import defines  #44 (line in Coconut source)
from prelude.base.instances import method  #44 (line in Coconut source)
from prelude.base.do_notation import do  #45 (line in Coconut source)
from prelude.base.io import IO  #46 (line in Coconut source)
from prelude.base.types import Just  #47 (line in Coconut source)
from prelude.base.types import Left  #47 (line in Coconut source)
from prelude.base.types import Maybe  #47 (line in Coconut source)
from prelude.base.types import Right  #47 (line in Coconut source)
from prelude.base.types import Unit  #47 (line in Coconut source)
from prelude.base.types import either  #47 (line in Coconut source)
from prelude.base.types import maybe  #47 (line in Coconut source)
from prelude.base.types import Nothing  #47 (line in Coconut source)
from prelude.base.types import nothing  #47 (line in Coconut source)
from prelude.Control.Exception import Handler  #58 (line in Coconut source)
from prelude.Control.Exception import bracket  #58 (line in Coconut source)
from prelude.Control.Exception import mask_  #58 (line in Coconut source)
from prelude.Control.Exception import throwIO  #58 (line in Coconut source)
from prelude.Control.Monad import mapM_  #59 (line in Coconut source)
from prelude.Control.Monad.Catch import handle  #60 (line in Coconut source)
from prelude.Control.Monad.Catch import try_  #60 (line in Coconut source)
from prelude.Control.Monad.Newtype import MonadNewtype  #61 (line in Coconut source)
from prelude.Control.Monad.Reader import ask  #62 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import ReaderT  #63 (line in Coconut source)
from prelude.Control.Monad.Trans.Reader import runReaderT  #63 (line in Coconut source)
from prelude.Control.Retry import RetryPolicyM  #64 (line in Coconut source)
from prelude.Control.Retry import RetryStatus  #64 (line in Coconut source)
from prelude.Control.Retry import recovering  #64 (line in Coconut source)
from prelude.Control.Retry import retryPolicyDefault  #64 (line in Coconut source)
from prelude.Control.Retry import retrying  #64 (line in Coconut source)
from prelude.Control.Retry import skipAsyncExceptions  #64 (line in Coconut source)
from prelude.Data.Aeson import eitherDecode  #72 (line in Coconut source)
from prelude.Data.Aeson import encode  #72 (line in Coconut source)
from prelude.Data.CaseInsensitive import CI  #73 (line in Coconut source)
from prelude.Data.CaseInsensitive import mk  #73 (line in Coconut source)
from prelude.Data.IORef import newIORef  #74 (line in Coconut source)
from prelude.Data.IORef import readIORef  #74 (line in Coconut source)
from prelude.Data.IORef import writeIORef  #74 (line in Coconut source)
from prelude.Data.List import lookup  #75 (line in Coconut source)
from prelude.Data.List import nubBy  #75 (line in Coconut source)
import prelude.Network.HTTP.Client as L  #76 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import Part  #77 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import renderParts  #77 (line in Coconut source)
from prelude.Network.HTTP.Client.MultipartFormData import webkitBoundary  #77 (line in Coconut source)
from prelude.Network.HTTP.Client.TLS import getGlobalManager  #82 (line in Coconut source)
from prelude.Network.HTTP.Types import HttpVersion  #83 (line in Coconut source)
from prelude.Network.HTTP.Types import QueryText  #83 (line in Coconut source)
from prelude.Network.HTTP.Types import hContentType  #83 (line in Coconut source)
from prelude.Network.HTTP.Types import queryTextToQuery  #83 (line in Coconut source)
from prelude.Network.HTTP.Types import renderQuery  #83 (line in Coconut source)
from prelude.Network.HTTP.Types import urlEncode  #83 (line in Coconut source)
from prelude.Network.URI import URI  #91 (line in Coconut source)
from prelude.Network.URI import parseURI  #91 (line in Coconut source)
from prelude.typevars import TypeForm  #92 (line in Coconut source)
from prelude.Web.Authenticate.OAuth import newCredential  #93 (line in Coconut source)
from prelude.Web.Authenticate.OAuth import newOAuth  #93 (line in Coconut source)
from prelude.Web.Authenticate.OAuth import signOAuth  #93 (line in Coconut source)
from prelude.Web.FormUrlEncoded import toForm  #94 (line in Coconut source)
from prelude.Web.FormUrlEncoded import toListStable  #94 (line in Coconut source)
from prelude.Web.HttpApiData import toQueryParam  #95 (line in Coconut source)
from prelude.Web.HttpApiData import toUrlPiece  #95 (line in Coconut source)


if TYPE_CHECKING:  #98 (line in Coconut source)
    _Bytes = _coconut.TypeAliasType("_Bytes", '_coconut.typing.Union[bytes, str]')  # type: _coconut.typing.TypeAlias  #98 (line in Coconut source)
else:  #98 (line in Coconut source)
    _Bytes = _coconut_type_alias('_Bytes', '_coconut.typing.Union[bytes, str]', _coconut.globals())  #98 (line in Coconut source)



@_coconut_tco  #101 (line in Coconut source)
def _bytes(s: _Bytes) -> bytes:  #101 (line in Coconut source)
    if (_coconut.isinstance)(s, str):  #101 (line in Coconut source)
        return _coconut_tail_call_of(s.encode)()  #101 (line in Coconut source)
    return s  #101 (line in Coconut source)


# Exceptions:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_bytes)  #101 (line in Coconut source)


class HttpException(Exception):  #107 (line in Coconut source)
    """
    data HttpException = VanillaHttpException L.HttpException | JsonHttpException String | ResponseBodyTooLargeException Int
    -- catch this for any of them
    """  #111 (line in Coconut source)

    def __eq__(self, other: object) -> bool:  #113 (line in Coconut source)
        return (type(self) is type(other) and self.args == T.cast(HttpException, other).args)  #114 (line in Coconut source)


    def __hash__(self) -> int:  #117 (line in Coconut source)
        return hash((type(self), self.args))  #117 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #117 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #117 (line in Coconut source)

class VanillaHttpException(HttpException):  #120 (line in Coconut source)
    """
    VanillaHttpException :: L.HttpException -> HttpException
    -- an exception of Network.HTTP.Client's
    """  #124 (line in Coconut source)
    @property  #125 (line in Coconut source)
    def exception(self) -> L.HttpException:  #126 (line in Coconut source)
        return self.args[0]  #126 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #126 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #126 (line in Coconut source)

class JsonHttpException(HttpException):  #129 (line in Coconut source)
    """
    JsonHttpException :: String -> HttpException
    -- why a response's body can't be read as what was asked for
    """  #133 (line in Coconut source)


class ResponseBodyTooLargeException(HttpException):  #136 (line in Coconut source)
    """
    ResponseBodyTooLargeException :: Int -> HttpException
    -- the httpConfigMaxResponseBodySize that a response's body went over
    """  #140 (line in Coconut source)


@_coconut_tco  #143 (line in Coconut source)
def isStatusCodeException(exc: HttpException) -> Maybe[L.Response[Unit]]:  #143 (line in Coconut source)
    """
    isStatusCodeException :: HttpException -> Maybe (L.Response ())
    -- the response, if its status is what was wrong
    """  #147 (line in Coconut source)
    _coconut_case_match_to_0 = _content(exc)  #148 (line in Coconut source)
    _coconut_case_match_check_0 = False  # type: _coconut.bool  #149 (line in Coconut source)
    if TYPE_CHECKING:  #149 (line in Coconut source)
        _coconut_match_set_name_response = _coconut.unmatched  #149 (line in Coconut source)
        response = _coconut.unmatched  #149 (line in Coconut source)
    if _coconut_isinstance(_coconut_case_match_to_0, L.StatusCodeException):  #149 (line in Coconut source)
        _coconut_match_temp_0 = _coconut_match_fields(_coconut_case_match_to_0, L.StatusCodeException, 'L.StatusCodeException', 2)  # type: _coconut_matched_fields  #149 (line in Coconut source)
        if _coconut_match_temp_0 is not None:  #149 (line in Coconut source)
            _coconut_match_set_name_response = _coconut_match_temp_0[0]  #149 (line in Coconut source)
            _coconut_case_match_check_0 = True  #149 (line in Coconut source)
    if _coconut_case_match_check_0:  #149 (line in Coconut source)
        response = _coconut_match_set_name_response  #149 (line in Coconut source)
    if _coconut_case_match_check_0 is True:  #149 (line in Coconut source)
        return _coconut_tail_call_of(Just)(response)  #149 (line in Coconut source)
    return nothing  #150 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(isStatusCodeException)  #143 (line in Coconut source)


def _content(exc: BaseException) -> _coconut.typing.Optional[L.HttpExceptionContent]:  #153 (line in Coconut source)
    inner: object = exc.exception if (_coconut.isinstance)(exc, VanillaHttpException) else exc  #154 (line in Coconut source)
    return inner.content if (isinstance)(inner, L.HttpExceptionRequest) else None  #155 (line in Coconut source)


# Methods:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_content)  #153 (line in Coconut source)


class HttpMethod(_coconut.NamedTuple("HttpMethod", [("httpMethodName", 'bytes'), ("allowsBody", 'bool')])):  #161 (line in Coconut source)
    """
    class HttpMethod a where
        type AllowsBody a :: CanHaveBody
        httpMethodName :: Proxy a -> ByteString
    -- a method is a value of this
    """  #167 (line in Coconut source)


    __slots__ = ()  #161 (line in Coconut source)
    _coconut_is_data = True  #161 (line in Coconut source)
    __match_args__ = ('httpMethodName', 'allowsBody')  #161 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #161 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #161 (line in Coconut source)
    def __eq__(self, other):  #161 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #161 (line in Coconut source)
    def __hash__(self):  #161 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        httpMethodName: bytes  #161 (line in Coconut source)
        allowsBody: bool  #161 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #161 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #161 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #161 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #161 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #161 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (httpMethodName, allowsBody,) = _coconut.data_field_getters(2)  #161 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #161 (line in Coconut source)
    def __new__(cls, httpMethodName: bytes, allowsBody: bool=True):  #161 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (httpMethodName, allowsBody))  #161 (line in Coconut source)
    if not TYPE_CHECKING:  #161 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #161 (line in Coconut source)
        _field_defaults = {"allowsBody": __new__.__defaults__[0]}  #161 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('httpMethodName', 'allowsBody'))  #161 (line in Coconut source)

GET = HttpMethod(b"GET", False)  #170 (line in Coconut source)
POST = HttpMethod(b"POST")  #171 (line in Coconut source)
HEAD = HttpMethod(b"HEAD", False)  #172 (line in Coconut source)
PUT = HttpMethod(b"PUT")  #173 (line in Coconut source)
DELETE = HttpMethod(b"DELETE")  #174 (line in Coconut source)
TRACE = HttpMethod(b"TRACE")  #175 (line in Coconut source)
CONNECT = HttpMethod(b"CONNECT")  #176 (line in Coconut source)
OPTIONS = HttpMethod(b"OPTIONS", False)  #177 (line in Coconut source)
PATCH = HttpMethod(b"PATCH")  #178 (line in Coconut source)


# URLs:


class _coconut_union_Scheme(_coconut.union_base):  #184 (line in Coconut source)
    """
    data Scheme = Http | Https
    """  #187 (line in Coconut source)
    __slots__ = ()  #184 (line in Coconut source)
    if TYPE_CHECKING:  #184 (line in Coconut source)
        __union_variants__: '_coconut.typing.ClassVar[_coconut.typing.Tuple[_coconut.typing.Union[_coconut.typing.Type[Http], _coconut.typing.Type[Https]], ...]]'  #184 (line in Coconut source)
        __union__: '_coconut.typing.ClassVar[_coconut.typing.Type[_coconut_union_Scheme]]'  #184 (line in Coconut source)
    else:  #184 (line in Coconut source)
        _coconut_union_variants = ('Http', 'Https')  #184 (line in Coconut source)
if not TYPE_CHECKING: _coconut_union_Scheme = _coconut.class_named(_coconut_py_str('Scheme'))(_coconut_union_Scheme)  #184 (line in Coconut source)
class Http(_coconut_union_Scheme, _coconut.collections.namedtuple("Http", ()), _coconut.union_variant):  #188 (line in Coconut source)
    __slots__ = ()  #188 (line in Coconut source)
    _coconut_is_data = True  #188 (line in Coconut source)
    __match_args__ = ()  #188 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #188 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #188 (line in Coconut source)
    def __eq__(self, other):  #188 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #188 (line in Coconut source)
    def __hash__(self):  #188 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #188 (line in Coconut source)
    if not TYPE_CHECKING:  #188 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #188 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #188 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #188 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #188 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #188 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #188 (line in Coconut source)

class Https(_coconut_union_Scheme, _coconut.collections.namedtuple("Https", ()), _coconut.union_variant):  #189 (line in Coconut source)
    __slots__ = ()  #189 (line in Coconut source)
    _coconut_is_data = True  #189 (line in Coconut source)
    __match_args__ = ()  #189 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #189 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #189 (line in Coconut source)
    def __eq__(self, other):  #189 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #189 (line in Coconut source)
    def __hash__(self):  #189 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #189 (line in Coconut source)
    if not TYPE_CHECKING:  #189 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #189 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #189 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #189 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #189 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #189 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #189 (line in Coconut source)



if TYPE_CHECKING:  #184 (line in Coconut source)
    Scheme: _coconut.typing.TypeAlias = Http | Https  #184 (line in Coconut source)
else:  #184 (line in Coconut source)
    _coconut_union_Scheme.__union_variants__ = (Http, Https)  #184 (line in Coconut source)
    _coconut_union_Scheme.__union__ = _coconut_union_Scheme  #184 (line in Coconut source)
    Scheme = _coconut_union_Scheme  #184 (line in Coconut source)

class Url(_coconut.NamedTuple("Url", [("urlScheme", 'Scheme'), ("urlHost", 'str'), ("urlPath", 'T.Tuple[str, ...]')])):  #192 (line in Coconut source)
    """
    data Url (scheme :: Scheme)
    -- a scheme, a host, and the pieces of a path, already encoded
    """  #196 (line in Coconut source)

    __slots__ = ()  #192 (line in Coconut source)
    _coconut_is_data = True  #192 (line in Coconut source)
    __match_args__ = ('urlScheme', 'urlHost', 'urlPath')  #192 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #192 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #192 (line in Coconut source)
    def __eq__(self, other):  #192 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #192 (line in Coconut source)
    def __hash__(self):  #192 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        urlScheme: Scheme  #192 (line in Coconut source)
        urlHost: str  #192 (line in Coconut source)
        urlPath: T.Tuple[str, ...]  #192 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #192 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #192 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #192 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #192 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #192 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (urlScheme, urlHost, urlPath,) = _coconut.data_field_getters(3)  #192 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #192 (line in Coconut source)
    def __new__(cls, urlScheme: Scheme, urlHost: str, urlPath: T.Tuple[str, ...]=()):  #192 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (urlScheme, urlHost, urlPath))  #192 (line in Coconut source)
    if not TYPE_CHECKING:  #192 (line in Coconut source)
        _coconut_data_defaults = {2: __new__.__defaults__[0]}  #192 (line in Coconut source)
        _field_defaults = {"urlPath": __new__.__defaults__[0]}  #192 (line in Coconut source)

    @_coconut_tco  #198 (line in Coconut source)
    def __truediv__(self, piece: T.Any) -> Url:  #198 (line in Coconut source)
        """
        (/~) :: ToHttpApiData a => Url scheme -> a -> Url scheme
        (/:) :: Url scheme -> Text -> Url scheme
        -- another piece of the path, which is encoded
        """  #203 (line in Coconut source)
        return _coconut_tail_call_of(rawPiece)(self, _encoded(toUrlPiece(piece)))  #204 (line in Coconut source)


    @_coconut_tco  #206 (line in Coconut source)
    def __str__(self) -> str:  #206 (line in Coconut source)
        return _coconut_tail_call_of(renderUrl)(self)  #206 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('urlScheme', 'urlHost', 'urlPath'))  #206 (line in Coconut source)

@_coconut_tco  #209 (line in Coconut source)
def _encoded(s: str) -> str:  #209 (line in Coconut source)
    return _coconut_tail_call_of(urlEncode(False, s.encode()).decode)()  #209 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_encoded)  #209 (line in Coconut source)


@_coconut_tco  #212 (line in Coconut source)
def rawPiece(url: Url, piece: str) -> Url:  #212 (line in Coconut source)
    """
    (/!) :: Url scheme -> Text -> Url scheme
    -- another piece of the path, just as it is
    """  #216 (line in Coconut source)
    return _coconut_tail_call_of(url._replace)(urlPath=(*url.urlPath, piece))  #217 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(rawPiece)  #212 (line in Coconut source)


def http(host: str) -> Url:  #220 (line in Coconut source)
    """
    http :: Text -> Url 'Http
    """  #223 (line in Coconut source)
    return Url(Http(), host)  #224 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(http)  #220 (line in Coconut source)


def https(host: str) -> Url:  #227 (line in Coconut source)
    """
    https :: Text -> Url 'Https
    """  #230 (line in Coconut source)
    return Url(Https(), host)  #231 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(https)  #227 (line in Coconut source)


def renderUrl(url: Url) -> str:  #234 (line in Coconut source)
    """
    renderUrl :: Url scheme -> Text
    """  #237 (line in Coconut source)
    return _prefix(url.urlScheme) + "/".join([url.urlHost, *url.urlPath])  #238 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(renderUrl)  #234 (line in Coconut source)


if TYPE_CHECKING:  #241 (line in Coconut source)
    def _prefix(scheme: Scheme) -> str:  #241 (line in Coconut source)

        def _coconut_case_def_exhaustiveness_check_0_0() -> None:  #241 (line in Coconut source)
            if _coconut.isinstance(scheme, Http) or _coconut.isinstance(scheme, Https):  #241 (line in Coconut source)
                pass  #241 (line in Coconut source)
            else:  #241 (line in Coconut source)
                _coconut.match_must_be_total(scheme)  #241 (line in Coconut source)
        if _coconut.isinstance(scheme, Http):  #243 (line in Coconut source)
            return "http://"  #243 (line in Coconut source)
        if _coconut.isinstance(scheme, Https):  #244 (line in Coconut source)
            return "https://"  #244 (line in Coconut source)


        raise _coconut.NotImplementedError  #241 (line in Coconut source)
else:  #241 (line in Coconut source)
    @_coconut_match_params('1 scheme', {"scheme": 'Scheme', "return": 'str'})  #241 (line in Coconut source)
    def _prefix(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #241 (line in Coconut source)

        _coconut_match_check_0 = False  # type: _coconut.bool  #241 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #241 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #241 (line in Coconut source)
        if not _coconut_match_check_0:  #243 (line in Coconut source)
            if _coconut_match_args_len == 1:  #243 (line in Coconut source)
                _coconut_match_temp_1 = _coconut_match_args[0]  #243 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_1, Http):  #243 (line in Coconut source)
                    _coconut_match_temp_2 = _coconut_match_temp_1 if _coconut_type(_coconut_match_temp_1) is Http and _coconut.len(_coconut_match_temp_1) == 0 else _coconut_match_data_fields(_coconut_match_temp_1, Http, 'Http', 0)  #243 (line in Coconut source)
                    if _coconut_match_temp_2 is not None:  #243 (line in Coconut source)
                        if not _coconut_match_kwargs:  #243 (line in Coconut source)
                            _coconut_match_check_0 = True  #243 (line in Coconut source)
            if _coconut_match_check_0:  #243 (line in Coconut source)

                return "http://"  #243 (line in Coconut source)

        if not _coconut_match_check_0:  #244 (line in Coconut source)
            if _coconut_match_args_len == 1:  #244 (line in Coconut source)
                _coconut_match_temp_3 = _coconut_match_args[0]  #244 (line in Coconut source)
                if _coconut.isinstance(_coconut_match_temp_3, Https):  #244 (line in Coconut source)
                    _coconut_match_temp_4 = _coconut_match_temp_3 if _coconut_type(_coconut_match_temp_3) is Https and _coconut.len(_coconut_match_temp_3) == 0 else _coconut_match_data_fields(_coconut_match_temp_3, Https, 'Https', 0)  #244 (line in Coconut source)
                    if _coconut_match_temp_4 is not None:  #244 (line in Coconut source)
                        if not _coconut_match_kwargs:  #244 (line in Coconut source)
                            _coconut_match_check_0 = True  #244 (line in Coconut source)
            if _coconut_match_check_0:  #244 (line in Coconut source)

                return "https://"  #244 (line in Coconut source)



        if _coconut_match_check_0 is False:  #241 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _prefix', _coconut_match_args, _coconut_match_kwargs)  #241 (line in Coconut source)




@_coconut_tco  #247 (line in Coconut source)
def useHttpURI(uri: _coconut.typing.Union[URI, str]) -> Maybe[(_coconut.typing.Tuple[Url, Option])]:  #247 (line in Coconut source)
    """
    useHttpURI :: URI -> Maybe (Url 'Http, Option scheme)
    -- its URL, and its port, query, and user, unless it's not http
    """  #251 (line in Coconut source)
    return _coconut_tail_call_of(_used)(["http:",], uri)  #252 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useHttpURI)  #247 (line in Coconut source)


@_coconut_tco  #255 (line in Coconut source)
def useHttpsURI(uri: _coconut.typing.Union[URI, str]) -> Maybe[(_coconut.typing.Tuple[Url, Option])]:  #255 (line in Coconut source)
    """
    useHttpsURI :: URI -> Maybe (Url 'Https, Option scheme)
    """  #258 (line in Coconut source)
    return _coconut_tail_call_of(_used)(["https:",], uri)  #259 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useHttpsURI)  #255 (line in Coconut source)


@_coconut_tco  #262 (line in Coconut source)
def useURI(uri: _coconut.typing.Union[URI, str]) -> Maybe[(_coconut.typing.Tuple[Url, Option])]:  #262 (line in Coconut source)
    """
    useURI :: URI -> Maybe (Either (Url 'Http, Option scheme0) (Url 'Https, Option scheme1))
    -- the URL says which one it is, so there's no Either
    """  #266 (line in Coconut source)
    return _coconut_tail_call_of(_used)(["http:", "https:"], uri)  #267 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(useURI)  #262 (line in Coconut source)


def urlQ(uri: str) -> (_coconut.typing.Tuple[Url, Option]):  #270 (line in Coconut source)
    """
    urlQ :: QuasiQuoter
    -- a URL that's written out, which has to be right
    """  #274 (line in Coconut source)
    found = useURI(uri)  #275 (line in Coconut source)
    _coconut_case_match_to_1 = found  #276 (line in Coconut source)
    _coconut_case_match_check_1 = False  # type: _coconut.bool  #277 (line in Coconut source)
    if TYPE_CHECKING:  #277 (line in Coconut source)
        _coconut_case_match_to_1_orig = _coconut_case_match_to_1  #277 (line in Coconut source)
        _coconut_match_set_name_result = _coconut.unmatched  #277 (line in Coconut source)
        result = _coconut.unmatched  #277 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_1, Just if TYPE_CHECKING or _coconut_type(Just) is _coconut_type else _coconut_checkable(Just)):  #277 (line in Coconut source)
        _coconut_match_temp_5 = _coconut_match_fields(_coconut_case_match_to_1, Just, 'Just', 1)  # type: _coconut_matched_fields  #277 (line in Coconut source)
        if _coconut_match_temp_5 is not None:  #277 (line in Coconut source)
            _coconut_match_set_name_result = _coconut_match_temp_5[0]  #277 (line in Coconut source)
            _coconut_case_match_check_1 = True  #277 (line in Coconut source)
    if _coconut_case_match_check_1:  #277 (line in Coconut source)
        result = _coconut_match_set_name_result  #277 (line in Coconut source)
    if _coconut_case_match_check_1 is True:  #277 (line in Coconut source)
        return result  #278 (line in Coconut source)
    if _coconut_case_match_check_1 is False:  #279 (line in Coconut source)
        if TYPE_CHECKING:  #279 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #279 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_1, Nothing if TYPE_CHECKING or _coconut_type(Nothing) is _coconut_type else _coconut_checkable(Nothing)):  #279 (line in Coconut source)
            _coconut_match_temp_6 = _coconut_match_fields(_coconut_case_match_to_1, Nothing, 'Nothing', 0)  # type: _coconut_matched_fields  #279 (line in Coconut source)
            if _coconut_match_temp_6 is not None:  #279 (line in Coconut source)
                _coconut_case_match_check_1 = True  #279 (line in Coconut source)
        if _coconut_case_match_check_1 is True:  #279 (line in Coconut source)
            raise ValueError(f"not an HTTP or HTTPS URL: {uri}")  #280 (line in Coconut source)


    if _coconut_case_match_check_1 is False:  #276 (line in Coconut source)
        if TYPE_CHECKING:  #276 (line in Coconut source)
            _coconut_case_match_to_1 = _coconut_case_match_to_1_orig  #276 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Just, 1)[0] or Just) or _coconut.isinstance(_coconut_case_match_to_1, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing):  #276 (line in Coconut source)
                _coconut.match_already_handled()  #276 (line in Coconut source)
            else:  #276 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_1)  #276 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_1)  #276 (line in Coconut source)
            assert not _coconut.isinstance(found, (_coconut.unhandled_data_type(Just, 1)[0] or Just, _coconut.unhandled_data_type(Nothing, 0)[0] or Nothing))  #276 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(urlQ)  #270 (line in Coconut source)


if TYPE_CHECKING:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    def _used(schemes: _coconut.typing.Sequence[str], uri: _coconut.typing.Union[URI, str]) -> Maybe[(_coconut.typing.Tuple[Url, Option])]:  #283 (line in Coconut source)

        if _coconut.isinstance(uri, str):  #285 (line in Coconut source)
            _coconut_case_uri_0 = uri  #285 (line in Coconut source)
            return (bind)(parseURI(_coconut_case_uri_0), _coconut_partial(_used, schemes))  #285 (line in Coconut source)
        return (  #286 (line in Coconut source)
            (bind)(uri.uriAuthority, (lambda auth: Just(_from_uri(uri, auth))))  #287 (line in Coconut source)
            if uri.uriScheme.lower() in schemes  #288 (line in Coconut source)
            else nothing)  #289 (line in Coconut source)


else:  #283 (line in Coconut source)
    @_coconut_tco  #283 (line in Coconut source)
    @_coconut_match_params('0 schemes, uri', {"schemes": '_coconut.typing.Sequence[str]', "uri": '_coconut.typing.Union[URI, str]', "return": 'Maybe[(_coconut.typing.Tuple[Url, Option])]'})  #283 (line in Coconut source)
    def _used(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #283 (line in Coconut source)

        _coconut_match_check_1 = False  # type: _coconut.bool  #283 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #283 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #283 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #283 (line in Coconut source)
        if not _coconut_match_check_1:  #285 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #285 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("schemes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("uri" in _coconut_match_kwargs)):  #285 (line in Coconut source)
                _coconut_match_temp_7 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("schemes")  #285 (line in Coconut source)
                _coconut_match_temp_8 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("uri")  #285 (line in Coconut source)
                _coconut_match_set_name_schemes = _coconut_match_temp_7  #285 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_8, str):  #285 (line in Coconut source)
                    _coconut_match_set_name_uri = _coconut_match_temp_8  #285 (line in Coconut source)
                    if not _coconut_match_kwargs:  #285 (line in Coconut source)
                        _coconut_match_check_1 = True  #285 (line in Coconut source)
            if _coconut_match_check_1:  #285 (line in Coconut source)
                schemes = _coconut_match_set_name_schemes  #285 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #285 (line in Coconut source)

                return _coconut_tail_call_of((bind))(parseURI(uri), _coconut_partial(_used, schemes))  #285 (line in Coconut source)

        if not _coconut_match_check_1:  #286 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #286 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("schemes" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("uri" in _coconut_match_kwargs)):  #286 (line in Coconut source)
                _coconut_match_temp_9 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("schemes")  #286 (line in Coconut source)
                _coconut_match_temp_10 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("uri")  #286 (line in Coconut source)
                _coconut_match_set_name_schemes = _coconut_match_temp_9  #286 (line in Coconut source)
                _coconut_match_set_name_uri = _coconut_match_temp_10  #286 (line in Coconut source)
                if not _coconut_match_kwargs:  #286 (line in Coconut source)
                    _coconut_match_check_1 = True  #286 (line in Coconut source)
            if _coconut_match_check_1:  #286 (line in Coconut source)
                schemes = _coconut_match_set_name_schemes  #286 (line in Coconut source)
                uri = _coconut_match_set_name_uri  #286 (line in Coconut source)

                if uri.uriScheme.lower() in schemes:  #288 (line in Coconut source)
                    return _coconut_tail_call_of((bind))(uri.uriAuthority, (lambda auth: Just(_from_uri(uri, auth))))  #287 (line in Coconut source)
                return nothing  #289 (line in Coconut source)



        if _coconut_match_check_1 is False:  #283 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _used', _coconut_match_args, _coconut_match_kwargs)  #283 (line in Coconut source)




def _from_uri(uri: URI, auth: T.Any) -> (_coconut.typing.Tuple[Url, Option]):  #293 (line in Coconut source)
    scheme: Scheme = Http() if uri.uriScheme.lower() == "http:" else Https()  #294 (line in Coconut source)
    url = Url(scheme, _unquote(auth.uriRegName), tuple(uri.uriPath.split("/")[1:]))  #295 (line in Coconut source)
    user, has_user, _ = auth.uriUserInfo.rpartition("@")  #296 (line in Coconut source)
    name, _, password = user.partition(":")  #297 (line in Coconut source)
    return (url,  #298 (line in Coconut source)
        (asTypeOf)(  #302 (line in Coconut source)
        mconcat([  #298 (line in Coconut source)
        *([basicAuthUnsafe(_unquote(name), _unquote(password)),] if has_user else []),  #299 (line in Coconut source)
        *([port(int(auth.uriPort[1:])),] if auth.uriPort[1:] else []),  #300 (line in Coconut source)
        *map(_query_item, filter(None, uri.uriQuery[1:].split("&")))]),  #301 (line in Coconut source)
        Option()))  #302 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_uri)  #293 (line in Coconut source)


@_coconut_tco  #305 (line in Coconut source)
def _query_item(item: str) -> Option:  #305 (line in Coconut source)
    name, has_value, value = item.partition("=")  #306 (line in Coconut source)
    return _coconut_tail_call_of(queryParam)(  #307 (line in Coconut source)
        _from_query(name), Just(_from_query(value)) if has_value else nothing)  #308 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_query_item)  #305 (line in Coconut source)


@_coconut_tco  #312 (line in Coconut source)
def _from_query(s: str) -> str:  #312 (line in Coconut source)
    return _coconut_tail_call_of(_unquote)(s.replace("+", " "))  #312 (line in Coconut source)


# Options:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_from_query)  #312 (line in Coconut source)


def _unchanged(request: L.Request) -> L.Request:  #318 (line in Coconut source)
    return request  #318 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_unchanged)  #318 (line in Coconut source)


class Option(_coconut.NamedTuple("Option", [("optionQuery", 'QueryText'), ("optionRequest", '_coconut.typing.Callable[[L.Request], L.Request]'), ("optionAuth", 'Maybe[_coconut.typing.Callable[[L.Request], IO[L.Request]]]'), ("optionNeedsHttps", 'bool')])):  #321 (line in Coconut source)
    """
    data Option (scheme :: Scheme)
    -- everything about a request that it can also do without, as a Monoid: of
    --  two that set the same thing, the first one wins. Query parameters are
    --  options too, and can be a form with ReqBodyUrlEnc
    """  #332 (line in Coconut source)

    __slots__ = ()  #321 (line in Coconut source)
    _coconut_is_data = True  #321 (line in Coconut source)
    __match_args__ = ('optionQuery', 'optionRequest', 'optionAuth', 'optionNeedsHttps')  #321 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #321 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #321 (line in Coconut source)
    def __eq__(self, other):  #321 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #321 (line in Coconut source)
    def __hash__(self):  #321 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #321 (line in Coconut source)
    if not TYPE_CHECKING:  #321 (line in Coconut source)
        optionQuery: QueryText  #321 (line in Coconut source)
        optionRequest: _coconut.typing.Callable[[L.Request], L.Request]  #321 (line in Coconut source)
        optionAuth: Maybe[_coconut.typing.Callable[[L.Request], IO[L.Request]]]  #321 (line in Coconut source)
        optionNeedsHttps: bool  #321 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #321 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #321 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #321 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #321 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (optionQuery, optionRequest, optionAuth, optionNeedsHttps,) = _coconut.data_field_getters(4)  #321 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #321 (line in Coconut source)
    def __new__(cls,  #321 (line in Coconut source)
        optionQuery: QueryText=[],  #322 (line in Coconut source)
        optionRequest: _coconut.typing.Callable[[L.Request], L.Request]=_unchanged,  #323 (line in Coconut source)
        optionAuth: Maybe[_coconut.typing.Callable[[L.Request], IO[L.Request]]]=nothing,  #324 (line in Coconut source)
        optionNeedsHttps: bool=False):  #325 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (optionQuery, optionRequest, optionAuth, optionNeedsHttps))  #321 (line in Coconut source)
    if not TYPE_CHECKING:  #321 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3]}  #321 (line in Coconut source)
        _field_defaults = {"optionQuery": __new__.__defaults__[0], "optionRequest": __new__.__defaults__[1], "optionAuth": __new__.__defaults__[2], "optionNeedsHttps": __new__.__defaults__[3]}  #321 (line in Coconut source)

    def __mappend__(self, other: Option) -> Option:  #334 (line in Coconut source)
        return Option(  #334 (line in Coconut source)
            [*self.optionQuery, *other.optionQuery],  #335 (line in Coconut source)
            _coconut_base_compose(other.optionRequest, (self.optionRequest, 0, False)),  #336 (line in Coconut source)
            other.optionAuth if self.optionAuth == nothing else self.optionAuth,  #337 (line in Coconut source)
            self.optionNeedsHttps or other.optionNeedsHttps)  #338 (line in Coconut source)


    @staticmethod  #341 (line in Coconut source)
    def __mempty__() -> Option:  #342 (line in Coconut source)
        return Option()  #342 (line in Coconut source)


    def __repr__(self) -> str:  #344 (line in Coconut source)
        return "<Option>"  #344 (line in Coconut source)


    # req has a type of its own for a form's parameters, but it's the same thing:

    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('optionQuery', 'optionRequest', 'optionAuth', 'optionNeedsHttps'))  #344 (line in Coconut source)

FormUrlEncodedParam = Option  #348 (line in Coconut source)


def _with(func: _coconut.typing.Callable[[L.Request], L.Request]) -> Option:  #351 (line in Coconut source)
    return Option([], func)  #351 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_with)  #351 (line in Coconut source)


def queryParam(name: str, value: Maybe[T.Any]) -> Option:  #354 (line in Coconut source)
    """
    queryParam :: (QueryParam param, ToHttpApiData a) => Text -> Maybe a -> param
    """  #357 (line in Coconut source)
    return Option([(name, value.__fmap__(toQueryParam)),])  #358 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryParam)  #354 (line in Coconut source)


@_coconut_tco  #361 (line in Coconut source)
def param(name: str, value: T.Any) -> Option:  #361 (line in Coconut source)
    """
    (=:) :: (QueryParam param, ToHttpApiData a) => Text -> a -> param
    """  #364 (line in Coconut source)
    return _coconut_tail_call_of(queryParam)(name, Just(value))  #365 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(param)  #361 (line in Coconut source)


@_coconut_tco  #368 (line in Coconut source)
def queryFlag(name: str) -> Option:  #368 (line in Coconut source)
    """
    queryFlag :: QueryParam param => Text -> param
    -- a parameter without a value
    """  #372 (line in Coconut source)
    return _coconut_tail_call_of(queryParam)(name, nothing)  #373 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryFlag)  #368 (line in Coconut source)


def queryParamToList(params: Option) -> QueryText:  #376 (line in Coconut source)
    """
    queryParamToList :: QueryParam param => param -> [(Text, Maybe Text)]
    """  #379 (line in Coconut source)
    return params.optionQuery  #380 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(queryParamToList)  #376 (line in Coconut source)


def formToQuery(form: T.Any) -> Option:  #383 (line in Coconut source)
    """
    formToQuery :: (QueryParam param, Monoid param, ToForm f) => f -> param
    -- the fields of a data type or a dict (an empty one has no value)
    """  #387 (line in Coconut source)
    return Option([  #388 (line in Coconut source)
        (name, Just(value) if value else nothing)  #389 (line in Coconut source)
        for name, value in toListStable(toForm(form))])  #390 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(formToQuery)  #383 (line in Coconut source)


@_coconut_tco  #394 (line in Coconut source)
def header(name: _Bytes, value: _Bytes) -> Option:  #394 (line in Coconut source)
    """
    header :: ByteString -> ByteString -> Option scheme
    """  #397 (line in Coconut source)
    return _coconut_tail_call_of(_with)(_coconut_partial(attachHeader, name, value))  #398 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(header)  #394 (line in Coconut source)


@_coconut_tco  #401 (line in Coconut source)
def attachHeader(name: _Bytes, value: _Bytes, request: L.Request) -> L.Request:  #401 (line in Coconut source)
    """
    attachHeader :: ByteString -> ByteString -> L.Request -> L.Request
    """  #404 (line in Coconut source)
    return _coconut_tail_call_of(request._replace)(  #405 (line in Coconut source)
        requestHeaders=[(mk(_bytes(name)), _bytes(value)), *request.requestHeaders])  #406 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(attachHeader)  #401 (line in Coconut source)


@_coconut_tco  #410 (line in Coconut source)
def headerRedacted(name: _Bytes, value: _Bytes) -> Option:  #410 (line in Coconut source)
    """
    headerRedacted :: ByteString -> ByteString -> Option scheme
    -- a header whose value isn't shown with the request
    """  #414 (line in Coconut source)
    return _coconut_tail_call_of(_with)(lambda request: _redacted(mk(_bytes(name)), attachHeader(name, value, request)))  #415 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(headerRedacted)  #410 (line in Coconut source)


@_coconut_tco  #418 (line in Coconut source)
def _redacted(name: CI[bytes], request: L.Request) -> L.Request:  #418 (line in Coconut source)
    return _coconut_tail_call_of(request._replace)(redactHeaders=request.redactHeaders | {name})  #419 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_redacted)  #418 (line in Coconut source)


@_coconut_tco  #422 (line in Coconut source)
def cookieJar(jar: L.CookieJar) -> Option:  #422 (line in Coconut source)
    """
    cookieJar :: CookieJar -> Option scheme
    """  #425 (line in Coconut source)
    return _coconut_tail_call_of(_with)(_coconut.operator.methodcaller("_replace", cookieJar=Just(jar)))  #426 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(cookieJar)  #422 (line in Coconut source)


def customAuth(func: _coconut.typing.Callable[[L.Request], IO[L.Request]]) -> Option:  #429 (line in Coconut source)
    """
    customAuth :: (L.Request -> IO L.Request) -> Option scheme
    -- changes the request once everything else about it has been done
    """  #433 (line in Coconut source)
    return Option([], _unchanged, Just(func))  #434 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(customAuth)  #429 (line in Coconut source)


@_coconut_tco  #437 (line in Coconut source)
def _secret(func: _coconut.typing.Callable[[L.Request], L.Request]) -> Option:  #437 (line in Coconut source)
    return _coconut_tail_call_of(customAuth(_coconut_base_compose(func, (IO.__pure__, 0, False)))._replace)(optionNeedsHttps=True)  #438 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_secret)  #437 (line in Coconut source)


@_coconut_tco  #441 (line in Coconut source)
def basicAuth(username: _Bytes, password: _Bytes) -> Option:  #441 (line in Coconut source)
    """
    basicAuth :: ByteString -> ByteString -> Option 'Https
    """  #444 (line in Coconut source)
    return _coconut_tail_call_of(_secret)(_coconut_partial(L.applyBasicAuth, username, password))  #445 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicAuth)  #441 (line in Coconut source)


@_coconut_tco  #448 (line in Coconut source)
def basicAuthUnsafe(username: _Bytes, password: _Bytes) -> Option:  #448 (line in Coconut source)
    """
    basicAuthUnsafe :: ByteString -> ByteString -> Option scheme
    -- basicAuth, also without encryption
    """  #452 (line in Coconut source)
    return _coconut_tail_call_of(basicAuth(username, password)._replace)(optionNeedsHttps=False)  #453 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicAuthUnsafe)  #448 (line in Coconut source)


@_coconut_tco  #456 (line in Coconut source)
def basicProxyAuth(username: _Bytes, password: _Bytes) -> Option:  #456 (line in Coconut source)
    """
    basicProxyAuth :: ByteString -> ByteString -> Option scheme
    """  #459 (line in Coconut source)
    return _coconut_tail_call_of(_with)(_coconut_partial(L.applyBasicProxyAuth, username, password))  #460 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(basicProxyAuth)  #456 (line in Coconut source)


@_coconut_tco  #463 (line in Coconut source)
def oAuth1(  #463 (line in Coconut source)
    consumer_token: _Bytes,  #464 (line in Coconut source)
    consumer_secret: _Bytes,  #465 (line in Coconut source)
    token: _Bytes,  #466 (line in Coconut source)
    token_secret: _Bytes  #467 (line in Coconut source)
    ) -> Option:  #468 (line in Coconut source)
    """
    oAuth1 :: ByteString -> ByteString -> ByteString -> ByteString -> Option scheme
    -- the consumer's token and secret, and the OAuth token and its secret
    """  #472 (line in Coconut source)
    _coconut_where_app_0 = newOAuth._replace(  #476 (line in Coconut source)
        oauthConsumerKey=_bytes(consumer_token),  #477 (line in Coconut source)
        oauthConsumerSecret=_bytes(consumer_secret))  #478 (line in Coconut source)


    return _coconut_tail_call_of(customAuth)(_coconut_partial(  #473 (line in Coconut source)
        signOAuth, _coconut_where_app_0, newCredential(_bytes(token), _bytes(token_secret))))  #474 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(oAuth1)  #463 (line in Coconut source)


@_coconut_tco  #482 (line in Coconut source)
def oAuth2Bearer(token: _Bytes) -> Option:  #482 (line in Coconut source)
    """
    oAuth2Bearer :: ByteString -> Option 'Https
    """  #485 (line in Coconut source)
    return _coconut_tail_call_of(_secret)(_coconut_partial(attachHeader, "Authorization", b"Bearer " + _bytes(token)))  #486 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oAuth2Bearer)  #482 (line in Coconut source)


@_coconut_tco  #489 (line in Coconut source)
def oAuth2Token(token: _Bytes) -> Option:  #489 (line in Coconut source)
    """
    oAuth2Token :: ByteString -> Option 'Https
    -- like oAuth2Bearer, but with "token" before it (as GitHub has it)
    """  #493 (line in Coconut source)
    return _coconut_tail_call_of(_secret)(_coconut_partial(attachHeader, "Authorization", b"token " + _bytes(token)))  #494 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(oAuth2Token)  #489 (line in Coconut source)


@_coconut_tco  #497 (line in Coconut source)
def port(n: int) -> Option:  #497 (line in Coconut source)
    """
    port :: Int -> Option scheme
    """  #500 (line in Coconut source)
    return _coconut_tail_call_of(_with)(_coconut.operator.methodcaller("_replace", port=n))  #501 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(port)  #497 (line in Coconut source)


@_coconut_tco  #504 (line in Coconut source)
def decompress(func: _coconut.typing.Callable[[bytes], bool]) -> Option:  #504 (line in Coconut source)
    """
    decompress :: (ByteString -> Bool) -> Option scheme
    -- whether to decompress a body, by its type
    """  #508 (line in Coconut source)
    return _coconut_tail_call_of(_with)(_coconut.operator.methodcaller("_replace", decompress=func))  #509 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(decompress)  #504 (line in Coconut source)


@_coconut_tco  #512 (line in Coconut source)
def responseTimeout(microseconds: int) -> Option:  #512 (line in Coconut source)
    """
    responseTimeout :: Int -> Option scheme
    """  #515 (line in Coconut source)
    return _coconut_tail_call_of(_with)(_coconut.operator.methodcaller("_replace", responseTimeout=L.responseTimeoutMicro(microseconds)))  #516 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseTimeout)  #512 (line in Coconut source)


@_coconut_tco  #519 (line in Coconut source)
def httpVersion(major: int, minor: int) -> Option:  #519 (line in Coconut source)
    """
    httpVersion :: Int -> Int -> Option scheme
    """  #522 (line in Coconut source)
    return _coconut_tail_call_of(_with)(_coconut.operator.methodcaller("_replace", requestVersion=HttpVersion(major, minor)))  #523 (line in Coconut source)


# Bodies:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(httpVersion)  #519 (line in Coconut source)


class HttpBody():  #529 (line in Coconut source)
    """
    class HttpBody body where
        getRequestBody :: body -> L.RequestBody
        getRequestContentType :: body -> Maybe ByteString
    """  #534 (line in Coconut source)
    __slots__ = ()  #535 (line in Coconut source)

    def getRequestBody(self) -> L.RequestBody:  #537 (line in Coconut source)
        raise NotImplementedError  #538 (line in Coconut source)


    def getRequestContentType(self) -> Maybe[bytes]:  #540 (line in Coconut source)
        return nothing  #540 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #540 (line in Coconut source)

class NoReqBody(_coconut.collections.namedtuple("NoReqBody", ()), HttpBody):  #543 (line in Coconut source)
    """
    data NoReqBody = NoReqBody
    """  #546 (line in Coconut source)
    __slots__ = ()  #543 (line in Coconut source)
    _coconut_is_data = True  #543 (line in Coconut source)
    __match_args__ = ()  #543 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #543 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #543 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #543 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #543 (line in Coconut source)
    def __eq__(self, other):  #543 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #543 (line in Coconut source)
    def __hash__(self):  #543 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #543 (line in Coconut source)
    if not TYPE_CHECKING:  #543 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #543 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #543 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #543 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #543 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #543 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #543 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #543 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #543 (line in Coconut source)
        __iter_getitem__ = None  #543 (line in Coconut source)

    @_coconut_tco  #547 (line in Coconut source)
    def getRequestBody(self) -> L.RequestBody:  #547 (line in Coconut source)
        return _coconut_tail_call_of(L.RequestBodyBS)(b"")  #547 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #547 (line in Coconut source)

class ReqBodyJson(_coconut.NamedTuple("ReqBodyJson", [("value", 'T.Any')]), HttpBody):  #550 (line in Coconut source)
    """
    newtype ReqBodyJson a = ReqBodyJson a
    """  #553 (line in Coconut source)
    __slots__ = ()  #550 (line in Coconut source)
    _coconut_is_data = True  #550 (line in Coconut source)
    __match_args__ = ('value',)  #550 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #550 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #550 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #550 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #550 (line in Coconut source)
    def __eq__(self, other):  #550 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #550 (line in Coconut source)
    def __hash__(self):  #550 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #550 (line in Coconut source)
    if not TYPE_CHECKING:  #550 (line in Coconut source)
        value: T.Any  #550 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #550 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #550 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #550 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #550 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #550 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (value,) = _coconut.data_field_getters(1)  #550 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #550 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #550 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #550 (line in Coconut source)
        __iter_getitem__ = None  #550 (line in Coconut source)

    @_coconut_tco  #554 (line in Coconut source)
    def getRequestBody(self) -> L.RequestBody:  #554 (line in Coconut source)
        return _coconut_tail_call_of(L.RequestBodyLBS)(encode(self.value))  #554 (line in Coconut source)


    @_coconut_tco  #556 (line in Coconut source)
    def getRequestContentType(self) -> Maybe[bytes]:  #556 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #556 (line in Coconut source)
            b"application/json; charset=utf-8")  #557 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('value',))  #556 (line in Coconut source)

class ReqBodyFile(_coconut.NamedTuple("ReqBodyFile", [("path", 'str')]), HttpBody):  #561 (line in Coconut source)
    """
    newtype ReqBodyFile = ReqBodyFile FilePath
    -- a file, read as it's sent
    """  #565 (line in Coconut source)
    __slots__ = ()  #561 (line in Coconut source)
    _coconut_is_data = True  #561 (line in Coconut source)
    __match_args__ = ('path',)  #561 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #561 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #561 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #561 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #561 (line in Coconut source)
    def __eq__(self, other):  #561 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #561 (line in Coconut source)
    def __hash__(self):  #561 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #561 (line in Coconut source)
    if not TYPE_CHECKING:  #561 (line in Coconut source)
        path: str  #561 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #561 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #561 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #561 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #561 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #561 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (path,) = _coconut.data_field_getters(1)  #561 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #561 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #561 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #561 (line in Coconut source)
        __iter_getitem__ = None  #561 (line in Coconut source)

    @_coconut_tco  #566 (line in Coconut source)
    def getRequestBody(self) -> L.RequestBody:  #566 (line in Coconut source)
        return _coconut_tail_call_of(L.RequestBodyIO)(L.streamFile(self.path))  #566 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('path',))  #566 (line in Coconut source)

class ReqBodyBs(_coconut.NamedTuple("ReqBodyBs", [("contents", 'bytes')]), HttpBody):  #569 (line in Coconut source)
    """
    newtype ReqBodyBs = ReqBodyBs ByteString
    """  #572 (line in Coconut source)
    __slots__ = ()  #569 (line in Coconut source)
    _coconut_is_data = True  #569 (line in Coconut source)
    __match_args__ = ('contents',)  #569 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #569 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #569 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #569 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #569 (line in Coconut source)
    def __eq__(self, other):  #569 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #569 (line in Coconut source)
    def __hash__(self):  #569 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #569 (line in Coconut source)
    if not TYPE_CHECKING:  #569 (line in Coconut source)
        contents: bytes  #569 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #569 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #569 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #569 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #569 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #569 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #569 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #569 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #569 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #569 (line in Coconut source)
        __iter_getitem__ = None  #569 (line in Coconut source)

    @_coconut_tco  #573 (line in Coconut source)
    def getRequestBody(self) -> L.RequestBody:  #573 (line in Coconut source)
        return _coconut_tail_call_of(L.RequestBodyBS)(self.contents)  #573 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #573 (line in Coconut source)

class ReqBodyLbs(_coconut.NamedTuple("ReqBodyLbs", [("contents", 'bytes')]), HttpBody):  #576 (line in Coconut source)
    """
    newtype ReqBodyLbs = ReqBodyLbs ByteString
    """  #579 (line in Coconut source)
    __slots__ = ()  #576 (line in Coconut source)
    _coconut_is_data = True  #576 (line in Coconut source)
    __match_args__ = ('contents',)  #576 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #576 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #576 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #576 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #576 (line in Coconut source)
    def __eq__(self, other):  #576 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #576 (line in Coconut source)
    def __hash__(self):  #576 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #576 (line in Coconut source)
    if not TYPE_CHECKING:  #576 (line in Coconut source)
        contents: bytes  #576 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #576 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #576 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #576 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #576 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #576 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (contents,) = _coconut.data_field_getters(1)  #576 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #576 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #576 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #576 (line in Coconut source)
        __iter_getitem__ = None  #576 (line in Coconut source)

    @_coconut_tco  #580 (line in Coconut source)
    def getRequestBody(self) -> L.RequestBody:  #580 (line in Coconut source)
        return _coconut_tail_call_of(L.RequestBodyLBS)(self.contents)  #580 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('contents',))  #580 (line in Coconut source)

class ReqBodyUrlEnc(_coconut.NamedTuple("ReqBodyUrlEnc", [("params", 'T.Any')]), HttpBody):  #583 (line in Coconut source)
    """
    newtype ReqBodyUrlEnc = ReqBodyUrlEnc FormUrlEncodedParam
    -- params are query parameters, or anything that formToQuery takes
    """  #587 (line in Coconut source)

    __slots__ = ()  #583 (line in Coconut source)
    _coconut_is_data = True  #583 (line in Coconut source)
    __match_args__ = ('params',)  #583 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #583 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #583 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #583 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #583 (line in Coconut source)
    def __eq__(self, other):  #583 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #583 (line in Coconut source)
    def __hash__(self):  #583 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #583 (line in Coconut source)
    if not TYPE_CHECKING:  #583 (line in Coconut source)
        params: T.Any  #583 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #583 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #583 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #583 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #583 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #583 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (params,) = _coconut.data_field_getters(1)  #583 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #583 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #583 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #583 (line in Coconut source)
        __iter_getitem__ = None  #583 (line in Coconut source)

    @_coconut_tco  #589 (line in Coconut source)
    def getRequestBody(self) -> L.RequestBody:  #589 (line in Coconut source)
        return _coconut_tail_call_of(L.RequestBodyLBS)(  #589 (line in Coconut source)
            renderQuery(False, queryTextToQuery(_form_params(self.params).optionQuery)))  #590 (line in Coconut source)


    @_coconut_tco  #593 (line in Coconut source)
    def getRequestContentType(self) -> Maybe[bytes]:  #593 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #593 (line in Coconut source)
            b"application/x-www-form-urlencoded")  #594 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('params',))  #593 (line in Coconut source)

if TYPE_CHECKING:  #598 (line in Coconut source)
    @_coconut_tco  #598 (line in Coconut source)
    def _form_params(params: T.Any) -> Option:  #598 (line in Coconut source)

        if _coconut.isinstance(params, Option):  #600 (line in Coconut source)
            _coconut_case_params_0 = params  #600 (line in Coconut source)
            return _coconut_case_params_0  #600 (line in Coconut source)
        _coconut_case_instance_0 = _coconut.instance_of(Polymorphic, _coconut.typing.cast(Polymorphic, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #601 (line in Coconut source)
        if _coconut.is_instance(params, _coconut_case_instance_0):  #601 (line in Coconut source)
            _coconut_case_params_1 = params  #601 (line in Coconut source)
            return T.cast(  #601 (line in Coconut source)
                Option, (asTypeOf)(_coconut_case_params_1, Option()))  #602 (line in Coconut source)
        form = params  #604 (line in Coconut source)
        return formToQuery(form)  #604 (line in Coconut source)


else:  #598 (line in Coconut source)
    @_coconut_tco  #598 (line in Coconut source)
    @_coconut_match_params('0 params', {"params": 'T.Any', "return": 'Option'})  #598 (line in Coconut source)
    def _form_params(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #598 (line in Coconut source)

        _coconut_match_check_2 = False  # type: _coconut.bool  #598 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #598 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #598 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #598 (line in Coconut source)
        if not _coconut_match_check_2:  #600 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #600 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)):  #600 (line in Coconut source)
                _coconut_match_temp_11 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #600 (line in Coconut source)
                if (_coconut.isinstance)(_coconut_match_temp_11, Option):  #600 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_11  #600 (line in Coconut source)
                    if not _coconut_match_kwargs:  #600 (line in Coconut source)
                        _coconut_match_check_2 = True  #600 (line in Coconut source)
            if _coconut_match_check_2:  #600 (line in Coconut source)
                params = _coconut_match_set_name_params  #600 (line in Coconut source)

                return params  #600 (line in Coconut source)

        if not _coconut_match_check_2:  #601 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #601 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("params" in _coconut_match_kwargs)):  #601 (line in Coconut source)
                _coconut_match_temp_12 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("params")  #601 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_12, Polymorphic):  #601 (line in Coconut source)
                    _coconut_match_set_name_params = _coconut_match_temp_12  #601 (line in Coconut source)
                    if not _coconut_match_kwargs:  #601 (line in Coconut source)
                        _coconut_match_check_2 = True  #601 (line in Coconut source)
            if _coconut_match_check_2:  #601 (line in Coconut source)
                params = _coconut_match_set_name_params  #601 (line in Coconut source)

                return T.cast(  #601 (line in Coconut source)
                    Option, (asTypeOf)(params, Option()))  #602 (line in Coconut source)

        if not _coconut_match_check_2:  #604 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #604 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("form" in _coconut_match_kwargs)):  #604 (line in Coconut source)
                _coconut_match_temp_13 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("form")  #604 (line in Coconut source)
                _coconut_match_set_name_form = _coconut_match_temp_13  #604 (line in Coconut source)
                if not _coconut_match_kwargs:  #604 (line in Coconut source)
                    _coconut_match_check_2 = True  #604 (line in Coconut source)
            if _coconut_match_check_2:  #604 (line in Coconut source)
                form = _coconut_match_set_name_form  #604 (line in Coconut source)

                return _coconut_tail_call_of(formToQuery)(form)  #604 (line in Coconut source)



        if _coconut_match_check_2 is False:  #598 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _form_params', _coconut_match_args, _coconut_match_kwargs)  #598 (line in Coconut source)




class ReqBodyMultipart(_coconut.NamedTuple("ReqBodyMultipart", [("boundary", 'bytes'), ("body", 'L.RequestBody')]), HttpBody):  #607 (line in Coconut source)
    """
    data ReqBodyMultipart
    -- a form with files; make one with reqBodyMultipart
    """  #611 (line in Coconut source)
    __slots__ = ()  #607 (line in Coconut source)
    _coconut_is_data = True  #607 (line in Coconut source)
    __match_args__ = ('boundary', 'body')  #607 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #607 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #607 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #607 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #607 (line in Coconut source)
    def __eq__(self, other):  #607 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #607 (line in Coconut source)
    def __hash__(self):  #607 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #607 (line in Coconut source)
    if not TYPE_CHECKING:  #607 (line in Coconut source)
        boundary: bytes  #607 (line in Coconut source)
        body: L.RequestBody  #607 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #607 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #607 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #607 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #607 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #607 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (boundary, body,) = _coconut.data_field_getters(2)  #607 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #607 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #607 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #607 (line in Coconut source)
        __iter_getitem__ = None  #607 (line in Coconut source)

    def getRequestBody(self) -> L.RequestBody:  #612 (line in Coconut source)
        return self.body  #612 (line in Coconut source)


    @_coconut_tco  #614 (line in Coconut source)
    def getRequestContentType(self) -> Maybe[bytes]:  #614 (line in Coconut source)
        return _coconut_tail_call_of(Just)(  #614 (line in Coconut source)
            b"multipart/form-data; boundary=" + self.boundary)  #615 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('boundary', 'body'))  #614 (line in Coconut source)

@_coconut_tco  #619 (line in Coconut source)
def reqBodyMultipart(parts: _coconut.typing.Sequence[Part]) -> T.Any:  #619 (line in Coconut source)
    """
    reqBodyMultipart :: MonadIO m => [Part] -> m ReqBodyMultipart
    """  #622 (line in Coconut source)
    return _coconut_tail_call_of(liftIO)(webkitBoundary.__bind__(  #623 (line in Coconut source)
        lambda boundary: ((asTypeOf)(renderParts(boundary, parts), IO.__pure__(None))).__fmap__(  #624 (line in Coconut source)
            _coconut_partial(ReqBodyMultipart, boundary))))  #625 (line in Coconut source)


# Responses:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reqBodyMultipart)  #619 (line in Coconut source)


_coconut_typevar_A_0 = _coconut.typing.TypeVar("_coconut_typevar_A_0", infer_variance=True)  #633 (line in Coconut source)
if TYPE_CHECKING:  #633 (line in Coconut source)
    class _coconut_data_fields_HttpResponse(_coconut.typing.Tuple['_coconut.typing.Callable[[L.Response[L.BodyReader]], IO[L.Response[_coconut_typevar_A_0]]]', 'Maybe[bytes]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_0]):  #633 (line in Coconut source)
        __match_args__ = ('getHttpResponse', 'acceptHeader')  #633 (line in Coconut source)
        def __new__(cls,  #633 (line in Coconut source)
            getHttpResponse: '_coconut.typing.Callable[[L.Response[L.BodyReader]], IO[L.Response[_coconut_typevar_A_0]]]',  #634 (line in Coconut source)
            acceptHeader: 'Maybe[bytes]'):  #635 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #633 (line in Coconut source)
        @_coconut.property  #633 (line in Coconut source)
        def getHttpResponse(self) -> '_coconut.typing.Callable[[L.Response[L.BodyReader]], IO[L.Response[_coconut_typevar_A_0]]]':  #633 (line in Coconut source)
            raise _coconut.NotImplementedError()  #633 (line in Coconut source)
        @_coconut.property  #633 (line in Coconut source)
        def acceptHeader(self) -> 'Maybe[bytes]':  #633 (line in Coconut source)
            raise _coconut.NotImplementedError()  #633 (line in Coconut source)
else:  #633 (line in Coconut source)
    class _coconut_data_fields_HttpResponse(_coconut.NamedTuple("HttpResponse", [("getHttpResponse", '_coconut.typing.Callable[[L.Response[L.BodyReader]], IO[L.Response[_coconut_typevar_A_0]]]'), ("acceptHeader", 'Maybe[bytes]')]), _coconut.typing.Generic[_coconut_typevar_A_0]):  #633 (line in Coconut source)
        __slots__ = ()  #633 (line in Coconut source)
class HttpResponse(_coconut_data_fields_HttpResponse[_coconut_typevar_A_0], _coconut.typing.Generic[_coconut_typevar_A_0]):  #633 (line in Coconut source)
    """
    class HttpResponse response where
        type HttpResponseBody response :: Type
        toVanillaResponse :: response -> L.Response (HttpResponseBody response)
        getHttpResponse :: L.Response L.BodyReader -> IO response
        acceptHeader :: Proxy response -> Maybe ByteString
    -- what to make of a response: a value of this is given to req, which then
    --  results in an ordinary response of Network.HTTP.Client's
    """  #645 (line in Coconut source)


    __slots__ = ()  #633 (line in Coconut source)
    _coconut_is_data = True  #633 (line in Coconut source)
    __match_args__ = ('getHttpResponse', 'acceptHeader')  #633 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #633 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #633 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #633 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #633 (line in Coconut source)
    def __eq__(self, other):  #633 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #633 (line in Coconut source)
    def __hash__(self):  #633 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #633 (line in Coconut source)
    if not TYPE_CHECKING:  #633 (line in Coconut source)
        getHttpResponse: _coconut.typing.Callable[[L.Response[L.BodyReader]], IO[L.Response[_coconut_typevar_A_0]]]  #633 (line in Coconut source)
        acceptHeader: Maybe[bytes]  #633 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #633 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #633 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #633 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #633 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #633 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #633 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (getHttpResponse, acceptHeader,) = _coconut.data_field_getters(2)  #633 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #633 (line in Coconut source)
    def __new__(cls,  #633 (line in Coconut source)
        getHttpResponse: _coconut.typing.Callable[[L.Response[L.BodyReader]], IO[L.Response[_coconut_typevar_A_0]]],  #634 (line in Coconut source)
        acceptHeader: Maybe[bytes]=nothing):  #635 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (getHttpResponse, acceptHeader))  #633 (line in Coconut source)
    if not TYPE_CHECKING:  #633 (line in Coconut source)
        _coconut_data_defaults = {1: __new__.__defaults__[0]}  #633 (line in Coconut source)
        _field_defaults = {"acceptHeader": __new__.__defaults__[0]}  #633 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('getHttpResponse', 'acceptHeader'))  #633 (line in Coconut source)

_coconut_typevar_A_1 = _coconut.typing.TypeVar("_coconut_typevar_A_1", infer_variance=True)  #648 (line in Coconut source)

def _consumed(func: _coconut.typing.Callable[[bytes], _coconut_typevar_A_1]) -> (_coconut.typing.Callable[[L.Response[L.BodyReader]], IO[L.Response[_coconut_typevar_A_1]]]):  #648 (line in Coconut source)
    return lambda r: L.brConsume(r.responseBody).__fmap__(  #649 (line in Coconut source)
        lambda chunks: r.__fmap__(lambda _: func(b"".join(chunks))))  #650 (line in Coconut source)


#: ignoreResponse :: Proxy IgnoreResponse
#: -- without reading the body
if not TYPE_CHECKING: _coconut_lazy_annotate_def(_consumed)  #648 (line in Coconut source)


ignoreResponse: HttpResponse[Unit] = HttpResponse(  #656 (line in Coconut source)
    lambda r: IO.__pure__(r.__fmap__(lambda _: ())))  #657 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #656 (line in Coconut source)

#: bsResponse :: Proxy BsResponse
bsResponse: HttpResponse[bytes] = HttpResponse(_consumed(ident))  #661 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #661 (line in Coconut source)

#: lbsResponse :: Proxy LbsResponse
lbsResponse: HttpResponse[bytes] = bsResponse  #664 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #664 (line in Coconut source)


_coconut_typevar_A_2 = _coconut.typing.TypeVar("_coconut_typevar_A_2", infer_variance=True)  #667 (line in Coconut source)

def jsonResponse(tp: TypeForm[_coconut_typevar_A_2]) -> HttpResponse[_coconut_typevar_A_2]:  #667 (line in Coconut source)
    """
    jsonResponse :: Proxy (JsonResponse a)
    -- given the type of the body
    """  #671 (line in Coconut source)
    return HttpResponse(_consumed(_coconut_partial(_decoded, tp)), Just(b"application/json"))  #672 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(jsonResponse)  #667 (line in Coconut source)


_coconut_typevar_A_3 = _coconut.typing.TypeVar("_coconut_typevar_A_3", infer_variance=True)  #675 (line in Coconut source)

def _decoded(tp: TypeForm[_coconut_typevar_A_3], body: bytes) -> _coconut_typevar_A_3:  #675 (line in Coconut source)
    result = eitherDecode(tp, body)  #676 (line in Coconut source)
    _coconut_case_match_to_2 = result  #677 (line in Coconut source)
    _coconut_case_match_check_2 = False  # type: _coconut.bool  #678 (line in Coconut source)
    if TYPE_CHECKING:  #678 (line in Coconut source)
        _coconut_case_match_to_2_orig = _coconut_case_match_to_2  #678 (line in Coconut source)
        _coconut_match_set_name_x = _coconut.unmatched  #678 (line in Coconut source)
        x = _coconut.unmatched  #678 (line in Coconut source)
    if _coconut.isinstance(_coconut_case_match_to_2, Right if TYPE_CHECKING or _coconut_type(Right) is _coconut_type else _coconut_checkable(Right)):  #678 (line in Coconut source)
        _coconut_match_temp_14 = _coconut_match_fields(_coconut_case_match_to_2, Right, 'Right', 1)  # type: _coconut_matched_fields  #678 (line in Coconut source)
        if _coconut_match_temp_14 is not None:  #678 (line in Coconut source)
            _coconut_match_set_name_x = _coconut_match_temp_14[0]  #678 (line in Coconut source)
            _coconut_case_match_check_2 = True  #678 (line in Coconut source)
    if _coconut_case_match_check_2:  #678 (line in Coconut source)
        x = _coconut_match_set_name_x  #678 (line in Coconut source)
    if _coconut_case_match_check_2 is True:  #678 (line in Coconut source)
        return x  #679 (line in Coconut source)
    if _coconut_case_match_check_2 is False:  #680 (line in Coconut source)
        if TYPE_CHECKING:  #680 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #680 (line in Coconut source)
            _coconut_match_set_name_err = _coconut.unmatched  #680 (line in Coconut source)
            err = _coconut.unmatched  #680 (line in Coconut source)
        if _coconut.isinstance(_coconut_case_match_to_2, Left if TYPE_CHECKING or _coconut_type(Left) is _coconut_type else _coconut_checkable(Left)):  #680 (line in Coconut source)
            _coconut_match_temp_15 = _coconut_match_fields(_coconut_case_match_to_2, Left, 'Left', 1)  # type: _coconut_matched_fields  #680 (line in Coconut source)
            if _coconut_match_temp_15 is not None:  #680 (line in Coconut source)
                _coconut_match_set_name_err = _coconut_match_temp_15[0]  #680 (line in Coconut source)
                _coconut_case_match_check_2 = True  #680 (line in Coconut source)
        if _coconut_case_match_check_2:  #680 (line in Coconut source)
            err = _coconut_match_set_name_err  #680 (line in Coconut source)
        if _coconut_case_match_check_2 is True:  #680 (line in Coconut source)
            raise JsonHttpException(err)  #681 (line in Coconut source)


    if _coconut_case_match_check_2 is False:  #677 (line in Coconut source)
        if TYPE_CHECKING:  #677 (line in Coconut source)
            _coconut_case_match_to_2 = _coconut_case_match_to_2_orig  #677 (line in Coconut source)
            if _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Right, 1)[0] or Right) or _coconut.isinstance(_coconut_case_match_to_2, _coconut.unhandled_data_type(Left, 1)[0] or Left):  #677 (line in Coconut source)
                _coconut.match_already_handled()  #677 (line in Coconut source)
            else:  #677 (line in Coconut source)
                _coconut.match_must_be_total(_coconut_case_match_to_2)  #677 (line in Coconut source)
                _coconut.match_unhandled(_coconut_case_match_to_2)  #677 (line in Coconut source)
            assert not _coconut.isinstance(result, (_coconut.unhandled_data_type(Right, 1)[0] or Right, _coconut.unhandled_data_type(Left, 1)[0] or Left))  #677 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_decoded)  #675 (line in Coconut source)


_coconut_typevar_A_4 = _coconut.typing.TypeVar("_coconut_typevar_A_4", infer_variance=True)  #684 (line in Coconut source)

def responseBody(r: L.Response[_coconut_typevar_A_4]) -> _coconut_typevar_A_4:  #684 (line in Coconut source)
    """
    responseBody :: HttpResponse response => response -> HttpResponseBody response
    """  #687 (line in Coconut source)
    return r.responseBody  #688 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseBody)  #684 (line in Coconut source)


def responseStatusCode(r: L.Response[T.Any]) -> int:  #691 (line in Coconut source)
    """
    responseStatusCode :: HttpResponse response => response -> Int
    """  #694 (line in Coconut source)
    return r.responseStatus.statusCode  #695 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseStatusCode)  #691 (line in Coconut source)


def responseStatusMessage(r: L.Response[T.Any]) -> bytes:  #698 (line in Coconut source)
    """
    responseStatusMessage :: HttpResponse response => response -> ByteString
    """  #701 (line in Coconut source)
    return r.responseStatus.statusMessage  #702 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseStatusMessage)  #698 (line in Coconut source)


@_coconut_tco  #705 (line in Coconut source)
def responseHeader(r: L.Response[T.Any], name: _Bytes) -> Maybe[bytes]:  #705 (line in Coconut source)
    """
    responseHeader :: HttpResponse response => response -> ByteString -> Maybe ByteString
    """  #708 (line in Coconut source)
    return _coconut_tail_call_of(lookup)(mk(_bytes(name)), r.responseHeaders)  #709 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseHeader)  #705 (line in Coconut source)


def responseCookieJar(r: L.Response[T.Any]) -> L.CookieJar:  #712 (line in Coconut source)
    """
    responseCookieJar :: HttpResponse response => response -> CookieJar
    """  #715 (line in Coconut source)
    return r.responseCookieJar  #716 (line in Coconut source)


# Configuration:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(responseCookieJar)  #712 (line in Coconut source)


if TYPE_CHECKING:  #722 (line in Coconut source)
    _Checker = _coconut.TypeAliasType("_Checker", '_coconut.typing.Callable[[L.Request, L.Response[T.Any], bytes], Maybe[L.HttpExceptionContent]]')  # type: _coconut.typing.TypeAlias  #722 (line in Coconut source)
else:  #722 (line in Coconut source)
    _Checker = _coconut_type_alias('_Checker', '_coconut.typing.Callable[[L.Request, L.Response[T.Any], bytes], Maybe[L.HttpExceptionContent]]', _coconut.globals())  #722 (line in Coconut source)



@_coconut_tco  #725 (line in Coconut source)
def _check_status(  #725 (line in Coconut source)
    _: L.Request,  #726 (line in Coconut source)
    response: L.Response[T.Any],  #727 (line in Coconut source)
    preview: bytes  #728 (line in Coconut source)
    ) -> Maybe[L.HttpExceptionContent]:  #729 (line in Coconut source)
    if 200 <= responseStatusCode(response) < 300:  #731 (line in Coconut source)
        return nothing  #730 (line in Coconut source)
    return _coconut_tail_call_of(Just)(L.StatusCodeException(response._replace(responseBody=()), preview))  #732 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_check_status)  #725 (line in Coconut source)


@_coconut_tco  #736 (line in Coconut source)
def _no_action(  #736 (line in Coconut source)
    _request: L.Request,  #737 (line in Coconut source)
    _response: L.Response[T.Any],  #738 (line in Coconut source)
    _preview: bytes  #739 (line in Coconut source)
    ) -> IO[Unit]:  #740 (line in Coconut source)
    return _coconut_tail_call_of(IO.__pure__)(())  #741 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_no_action)  #736 (line in Coconut source)


def _timed_out_there(_: RetryStatus, response: L.Response[T.Any]) -> bool:  #744 (line in Coconut source)
    """Whether the response is about a timeout (524, 598, and 599 aren't standard)."""  #745 (line in Coconut source)
    return responseStatusCode(response) in (408, 504, 524, 598, 599)  #746 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed_out_there)  #744 (line in Coconut source)


def _timed_out_here(_: RetryStatus, exc: BaseException) -> bool:  #749 (line in Coconut source)
    return (isinstance)(_content(exc), (L.ResponseTimeoutException, L.ConnectionTimeout))  #750 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_timed_out_here)  #749 (line in Coconut source)


class HttpConfig(_coconut.NamedTuple("HttpConfig", [("httpConfigProxy", 'Maybe[L.Proxy]'), ("httpConfigRedirectCount", 'int'), ("httpConfigAltManager", 'Maybe[L.Manager]'), ("httpConfigCheckResponse", '_Checker'), ("httpConfigOnResponse", '_coconut.typing.Callable[[L.Request, L.Response[T.Any], bytes], IO[Unit]]'), ("httpConfigRetryPolicy", 'RetryPolicyM'), ("httpConfigRetryJudge", '_coconut.typing.Callable[[RetryStatus, L.Response[T.Any]], bool]'), ("httpConfigRetryJudgeException", '_coconut.typing.Callable[[RetryStatus, BaseException], bool]'), ("httpConfigBodyPreviewLength", 'int'), ("httpConfigMaxResponseBodySize", 'Maybe[int]')])):  #753 (line in Coconut source)
    """
    data HttpConfig = HttpConfig { httpConfigProxy :: Maybe L.Proxy, httpConfigRedirectCount :: Int, ... }
    -- the proxy, how many redirects to follow, the manager instead of the global
    --  one, what's wrong with a response (given the start of its body), what to
    --  do with each one, when to try again, how much of a body to give those,
    --  and how long one can be
    """  #771 (line in Coconut source)


    #: defaultHttpConfig :: HttpConfig
    #: -- responses that aren't 2xx are exceptions, and timeouts are tried again, up
    #: --  to 5 times
    __slots__ = ()  #753 (line in Coconut source)
    _coconut_is_data = True  #753 (line in Coconut source)
    __match_args__ = ('httpConfigProxy', 'httpConfigRedirectCount', 'httpConfigAltManager', 'httpConfigCheckResponse', 'httpConfigOnResponse', 'httpConfigRetryPolicy', 'httpConfigRetryJudge', 'httpConfigRetryJudgeException', 'httpConfigBodyPreviewLength', 'httpConfigMaxResponseBodySize')  #753 (line in Coconut source)
    def __add__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    def __mul__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    def __rmul__(self, other): return _coconut.NotImplemented  #753 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #753 (line in Coconut source)
    def __eq__(self, other):  #753 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #753 (line in Coconut source)
    def __hash__(self):  #753 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #753 (line in Coconut source)
    if not TYPE_CHECKING:  #753 (line in Coconut source)
        httpConfigProxy: Maybe[L.Proxy]  #753 (line in Coconut source)
        httpConfigRedirectCount: int  #753 (line in Coconut source)
        httpConfigAltManager: Maybe[L.Manager]  #753 (line in Coconut source)
        httpConfigCheckResponse: _Checker  #753 (line in Coconut source)
        httpConfigOnResponse: _coconut.typing.Callable[[L.Request, L.Response[T.Any], bytes], IO[Unit]]  #753 (line in Coconut source)
        httpConfigRetryPolicy: RetryPolicyM  #753 (line in Coconut source)
        httpConfigRetryJudge: _coconut.typing.Callable[[RetryStatus, L.Response[T.Any]], bool]  #753 (line in Coconut source)
        httpConfigRetryJudgeException: _coconut.typing.Callable[[RetryStatus, BaseException], bool]  #753 (line in Coconut source)
        httpConfigBodyPreviewLength: int  #753 (line in Coconut source)
        httpConfigMaxResponseBodySize: Maybe[int]  #753 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #753 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #753 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #753 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #753 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #753 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (httpConfigProxy, httpConfigRedirectCount, httpConfigAltManager, httpConfigCheckResponse, httpConfigOnResponse, httpConfigRetryPolicy, httpConfigRetryJudge, httpConfigRetryJudgeException, httpConfigBodyPreviewLength, httpConfigMaxResponseBodySize,) = _coconut.data_field_getters(10)  #753 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #753 (line in Coconut source)
    def __new__(cls,  #753 (line in Coconut source)
        httpConfigProxy: Maybe[L.Proxy]=nothing,  #754 (line in Coconut source)
        httpConfigRedirectCount: int=10,  #755 (line in Coconut source)
        httpConfigAltManager: Maybe[L.Manager]=nothing,  #756 (line in Coconut source)
        httpConfigCheckResponse: _Checker=_check_status,  #757 (line in Coconut source)
        httpConfigOnResponse: _coconut.typing.Callable[[L.Request, L.Response[T.Any], bytes], IO[Unit]]=_no_action,  #758 (line in Coconut source)
        httpConfigRetryPolicy: RetryPolicyM=retryPolicyDefault,  #759 (line in Coconut source)
        httpConfigRetryJudge: _coconut.typing.Callable[[RetryStatus, L.Response[T.Any]], bool]=_timed_out_there,  #760 (line in Coconut source)
        httpConfigRetryJudgeException: _coconut.typing.Callable[[RetryStatus, BaseException], bool]=_timed_out_here,  #761 (line in Coconut source)
        httpConfigBodyPreviewLength: int=1024,  #762 (line in Coconut source)
        httpConfigMaxResponseBodySize: Maybe[int]=nothing):  #763 (line in Coconut source)
        return _coconut.tuple.__new__(cls, (httpConfigProxy, httpConfigRedirectCount, httpConfigAltManager, httpConfigCheckResponse, httpConfigOnResponse, httpConfigRetryPolicy, httpConfigRetryJudge, httpConfigRetryJudgeException, httpConfigBodyPreviewLength, httpConfigMaxResponseBodySize))  #753 (line in Coconut source)
    if not TYPE_CHECKING:  #753 (line in Coconut source)
        _coconut_data_defaults = {0: __new__.__defaults__[0], 1: __new__.__defaults__[1], 2: __new__.__defaults__[2], 3: __new__.__defaults__[3], 4: __new__.__defaults__[4], 5: __new__.__defaults__[5], 6: __new__.__defaults__[6], 7: __new__.__defaults__[7], 8: __new__.__defaults__[8], 9: __new__.__defaults__[9]}  #753 (line in Coconut source)
        _field_defaults = {"httpConfigProxy": __new__.__defaults__[0], "httpConfigRedirectCount": __new__.__defaults__[1], "httpConfigAltManager": __new__.__defaults__[2], "httpConfigCheckResponse": __new__.__defaults__[3], "httpConfigOnResponse": __new__.__defaults__[4], "httpConfigRetryPolicy": __new__.__defaults__[5], "httpConfigRetryJudge": __new__.__defaults__[6], "httpConfigRetryJudgeException": __new__.__defaults__[7], "httpConfigBodyPreviewLength": __new__.__defaults__[8], "httpConfigMaxResponseBodySize": __new__.__defaults__[9]}  #753 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('httpConfigProxy', 'httpConfigRedirectCount', 'httpConfigAltManager', 'httpConfigCheckResponse', 'httpConfigOnResponse', 'httpConfigRetryPolicy', 'httpConfigRetryJudge', 'httpConfigRetryJudgeException', 'httpConfigBodyPreviewLength', 'httpConfigMaxResponseBodySize'))  #753 (line in Coconut source)

defaultHttpConfig = HttpConfig()  #777 (line in Coconut source)


# Monads:


class MonadHttp(T.Protocol):  #783 (line in Coconut source)
    """
    class MonadIO m => MonadHttp m where
        handleHttpException :: HttpException -> m a
        getHttpConfig :: m HttpConfig
        getHttpConfig = return defaultHttpConfig
    -- a transformer without the methods uses its inner monad's
    """  #790 (line in Coconut source)
    @staticmethod  #791 (line in Coconut source)
    def __handleHttpException__(exc: HttpException, /) -> T.Any:  #792 (line in Coconut source)
        ...  #792 (line in Coconut source)


    @staticmethod  #794 (line in Coconut source)
    def __getHttpConfig__() -> T.Any:  #795 (line in Coconut source)
        ...  #795 (line in Coconut source)



    if not TYPE_CHECKING:  # type: ignore[misc, unused-ignore]  #795 (line in Coconut source)
        _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals())  #795 (line in Coconut source)

@_coconut_tco  #798 (line in Coconut source)
def handleHttpException(exc: HttpException) -> T.Any:  #798 (line in Coconut source)
    """
    handleHttpException :: MonadHttp m => HttpException -> m a
    """  #801 (line in Coconut source)
    return _coconut_tail_call_of(ByType)("handleHttpException", _coconut_partial(_handled_in, exc))  #802 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(handleHttpException)  #798 (line in Coconut source)


if TYPE_CHECKING:  #805 (line in Coconut source)
    @_coconut_tco  #805 (line in Coconut source)
    def _handled_in(exc: HttpException, example: T.Any) -> T.Any:  #805 (line in Coconut source)

        _coconut_case_example_0 = example  #807 (line in Coconut source)
        if (defines)(_coconut_case_example_0, "__handleHttpException__"):  #807 (line in Coconut source)
            return method(  #807 (line in Coconut source)
                _coconut_case_example_0, "__handleHttpException__"  #808 (line in Coconut source)
                )(exc)  #809 (line in Coconut source)
        _coconut_case_instance_1 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #810 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_1):  #810 (line in Coconut source)
            _coconut_case_example_1 = _coconut_sentinel  #810 (line in Coconut source)
            return throwIO(exc)  #810 (line in Coconut source)
        _coconut_case_example_2 = _coconut_sentinel  #811 (line in Coconut source)
        if (defines)(_coconut_case_example_2, "__lift__"):  #811 (line in Coconut source)
            return method(_coconut_case_example_2, "__lift__")(  #811 (line in Coconut source)
                handleHttpException(exc))  #812 (line in Coconut source)
        _coconut_case_example_3 = _coconut_sentinel  #814 (line in Coconut source)
        return noInstance("MonadHttp", _coconut_case_example_3)  #814 (line in Coconut source)


else:  #805 (line in Coconut source)
    @_coconut_tco  #805 (line in Coconut source)
    @_coconut_match_params('0 exc, example', {"exc": 'HttpException', "example": 'T.Any', "return": 'T.Any'})  #805 (line in Coconut source)
    def _handled_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #805 (line in Coconut source)

        _coconut_match_check_3 = False  # type: _coconut.bool  #805 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #805 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #805 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #805 (line in Coconut source)
        if not _coconut_match_check_3:  #807 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #807 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #807 (line in Coconut source)
                _coconut_match_temp_16 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #807 (line in Coconut source)
                _coconut_match_temp_17 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #807 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_16  #807 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_17  #807 (line in Coconut source)
                if not _coconut_match_kwargs:  #807 (line in Coconut source)
                    _coconut_match_check_3 = True  #807 (line in Coconut source)
            if _coconut_match_check_3:  #807 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #807 (line in Coconut source)
                example = _coconut_match_set_name_example  #807 (line in Coconut source)
                if (defines)(example, "__handleHttpException__"):  #807 (line in Coconut source)

                    return _coconut_tail_call_of(method(  #807 (line in Coconut source)
                        example, "__handleHttpException__"))(  #808 (line in Coconut source)
                        exc)  #809 (line in Coconut source)
                else:  #807 (line in Coconut source)
                    _coconut_match_check_3 = False  #807 (line in Coconut source)

        if not _coconut_match_check_3:  #810 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #810 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #810 (line in Coconut source)
                _coconut_match_temp_18 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #810 (line in Coconut source)
                _coconut_match_temp_19 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #810 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_18  #810 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_19, IO):  #810 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_19  #810 (line in Coconut source)
                    if not _coconut_match_kwargs:  #810 (line in Coconut source)
                        _coconut_match_check_3 = True  #810 (line in Coconut source)
            if _coconut_match_check_3:  #810 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #810 (line in Coconut source)
                example = _coconut_match_set_name_example  #810 (line in Coconut source)

                return _coconut_tail_call_of(throwIO)(exc)  #810 (line in Coconut source)

        if not _coconut_match_check_3:  #811 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #811 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (_coconut_match_args_len <= 2) and ((_coconut_match_args_len > 0) != ("exc" in _coconut_match_kwargs)) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #811 (line in Coconut source)
                _coconut_match_temp_20 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("exc")  #811 (line in Coconut source)
                _coconut_match_temp_21 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #811 (line in Coconut source)
                _coconut_match_set_name_exc = _coconut_match_temp_20  #811 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_21  #811 (line in Coconut source)
                if not _coconut_match_kwargs:  #811 (line in Coconut source)
                    _coconut_match_check_3 = True  #811 (line in Coconut source)
            if _coconut_match_check_3:  #811 (line in Coconut source)
                exc = _coconut_match_set_name_exc  #811 (line in Coconut source)
                example = _coconut_match_set_name_example  #811 (line in Coconut source)
                if (defines)(example, "__lift__"):  #811 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #811 (line in Coconut source)
                        handleHttpException(exc))  #812 (line in Coconut source)
                else:  #811 (line in Coconut source)
                    _coconut_match_check_3 = False  #811 (line in Coconut source)

        if not _coconut_match_check_3:  #814 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #814 (line in Coconut source)
            if _coconut_match_args_len == 2 and not _coconut_match_kwargs or (1 <= _coconut_match_args_len <= 2) and ((_coconut_match_args_len > 1) != ("example" in _coconut_match_kwargs)):  #814 (line in Coconut source)
                _coconut_match_temp_22 = _coconut_match_args[1] if _coconut_match_args_len > 1 else _coconut_match_kwargs.pop("example")  #814 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_22  #814 (line in Coconut source)
                if not _coconut_match_kwargs:  #814 (line in Coconut source)
                    _coconut_match_check_3 = True  #814 (line in Coconut source)
            if _coconut_match_check_3:  #814 (line in Coconut source)
                example = _coconut_match_set_name_example  #814 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadHttp", example)  #814 (line in Coconut source)



        if _coconut_match_check_3 is False:  #805 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _handled_in', _coconut_match_args, _coconut_match_kwargs)  #805 (line in Coconut source)




if TYPE_CHECKING:  #817 (line in Coconut source)
    @_coconut_tco  #817 (line in Coconut source)
    def _config_in(example: T.Any) -> T.Any:  #817 (line in Coconut source)

        _coconut_case_example_4 = example  #819 (line in Coconut source)
        if (defines)(_coconut_case_example_4, "__getHttpConfig__"):  #819 (line in Coconut source)
            return method(  #819 (line in Coconut source)
                _coconut_case_example_4, "__getHttpConfig__"  #820 (line in Coconut source)
                )()  #821 (line in Coconut source)
        _coconut_case_example_5 = _coconut_sentinel  #822 (line in Coconut source)
        if (defines)(_coconut_case_example_5, "__handleHttpException__"):  #824 (line in Coconut source)
            return pure(defaultHttpConfig)  #825 (line in Coconut source)
        _coconut_case_instance_2 = _coconut.instance_of(IO, _coconut.typing.cast(IO, None))  # pyright: ignore[reportGeneralTypeIssues, reportInvalidTypeForm]  #826 (line in Coconut source)
        if _coconut.is_instance(example, _coconut_case_instance_2):  #826 (line in Coconut source)
            _coconut_case_example_6 = _coconut_sentinel  #826 (line in Coconut source)
            return IO.__pure__(defaultHttpConfig)  #826 (line in Coconut source)
        _coconut_case_example_7 = _coconut_sentinel  #827 (line in Coconut source)
        if (defines)(_coconut_case_example_7, "__lift__"):  #827 (line in Coconut source)
            return method(_coconut_case_example_7, "__lift__")(  #827 (line in Coconut source)
                getHttpConfig)  #828 (line in Coconut source)
        _coconut_case_example_8 = _coconut_sentinel  #830 (line in Coconut source)
        return noInstance("MonadHttp", _coconut_case_example_8)  #830 (line in Coconut source)


#: getHttpConfig :: MonadHttp m => m HttpConfig
else:  #817 (line in Coconut source)
    @_coconut_tco  #817 (line in Coconut source)
    @_coconut_match_params('0 example', {"example": 'T.Any', "return": 'T.Any'})  #817 (line in Coconut source)
    def _config_in(*_coconut_match_args: _coconut.typing.Any, **_coconut_match_kwargs: _coconut.typing.Any):  #817 (line in Coconut source)

        _coconut_match_check_4 = False  # type: _coconut.bool  #817 (line in Coconut source)
        _coconut_FunctionMatchError = _coconut_get_function_match_error() if _coconut_pattern_calls else _coconut_MatchError  #817 (line in Coconut source)

        _coconut_match_args_len = _coconut.len(_coconut_match_args)  #817 (line in Coconut source)
        _coconut_match_kwargs_store = _coconut_match_kwargs  #817 (line in Coconut source)
        if not _coconut_match_check_4:  #819 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #819 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #819 (line in Coconut source)
                _coconut_match_temp_23 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #819 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_23  #819 (line in Coconut source)
                if not _coconut_match_kwargs:  #819 (line in Coconut source)
                    _coconut_match_check_4 = True  #819 (line in Coconut source)
            if _coconut_match_check_4:  #819 (line in Coconut source)
                example = _coconut_match_set_name_example  #819 (line in Coconut source)
                if (defines)(example, "__getHttpConfig__"):  #819 (line in Coconut source)

                    return _coconut_tail_call_of(method(  #819 (line in Coconut source)
                        example, "__getHttpConfig__"))()  #820 (line in Coconut source)
                else:  #819 (line in Coconut source)
                    _coconut_match_check_4 = False  #819 (line in Coconut source)

        if not _coconut_match_check_4:  #822 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #822 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #822 (line in Coconut source)
                _coconut_match_temp_24 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #822 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_24  #822 (line in Coconut source)
                if not _coconut_match_kwargs:  #822 (line in Coconut source)
                    _coconut_match_check_4 = True  #822 (line in Coconut source)
            if _coconut_match_check_4:  #822 (line in Coconut source)
                example = _coconut_match_set_name_example  #822 (line in Coconut source)
                if (defines)(example, "__handleHttpException__"):  #824 (line in Coconut source)

                    return _coconut_tail_call_of(pure)(defaultHttpConfig)  #825 (line in Coconut source)
                else:  #824 (line in Coconut source)
                    _coconut_match_check_4 = False  #822 (line in Coconut source)

        if not _coconut_match_check_4:  #826 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #826 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #826 (line in Coconut source)
                _coconut_match_temp_25 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #826 (line in Coconut source)
                if (isinstance)(_coconut_match_temp_25, IO):  #826 (line in Coconut source)
                    _coconut_match_set_name_example = _coconut_match_temp_25  #826 (line in Coconut source)
                    if not _coconut_match_kwargs:  #826 (line in Coconut source)
                        _coconut_match_check_4 = True  #826 (line in Coconut source)
            if _coconut_match_check_4:  #826 (line in Coconut source)
                example = _coconut_match_set_name_example  #826 (line in Coconut source)

                return _coconut_tail_call_of(IO.__pure__)(defaultHttpConfig)  #826 (line in Coconut source)

        if not _coconut_match_check_4:  #827 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store.copy() if _coconut_match_kwargs_store else _coconut_match_kwargs_store  #827 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #827 (line in Coconut source)
                _coconut_match_temp_26 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #827 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_26  #827 (line in Coconut source)
                if not _coconut_match_kwargs:  #827 (line in Coconut source)
                    _coconut_match_check_4 = True  #827 (line in Coconut source)
            if _coconut_match_check_4:  #827 (line in Coconut source)
                example = _coconut_match_set_name_example  #827 (line in Coconut source)
                if (defines)(example, "__lift__"):  #827 (line in Coconut source)

                    return _coconut_tail_call_of(method(example, "__lift__"))(  #827 (line in Coconut source)
                        getHttpConfig)  #828 (line in Coconut source)
                else:  #827 (line in Coconut source)
                    _coconut_match_check_4 = False  #827 (line in Coconut source)

        if not _coconut_match_check_4:  #830 (line in Coconut source)
            _coconut_match_kwargs = _coconut_match_kwargs_store  #830 (line in Coconut source)
            if _coconut_match_args_len == 1 and not _coconut_match_kwargs or (_coconut_match_args_len <= 1) and ((_coconut_match_args_len > 0) != ("example" in _coconut_match_kwargs)):  #830 (line in Coconut source)
                _coconut_match_temp_27 = _coconut_match_args[0] if _coconut_match_args_len > 0 else _coconut_match_kwargs.pop("example")  #830 (line in Coconut source)
                _coconut_match_set_name_example = _coconut_match_temp_27  #830 (line in Coconut source)
                if not _coconut_match_kwargs:  #830 (line in Coconut source)
                    _coconut_match_check_4 = True  #830 (line in Coconut source)
            if _coconut_match_check_4:  #830 (line in Coconut source)
                example = _coconut_match_set_name_example  #830 (line in Coconut source)

                return _coconut_tail_call_of(noInstance)("MonadHttp", example)  #830 (line in Coconut source)




        if _coconut_match_check_4 is False:  #817 (line in Coconut source)
            raise _coconut_FunctionMatchError('case def _config_in', _coconut_match_args, _coconut_match_kwargs)  #817 (line in Coconut source)




getHttpConfig: T.Any = ByType("getHttpConfig", _config_in)  #834 (line in Coconut source)
_coconut_lazy_annotate_namespace(_coconut.globals(), _coconut.globals())  #834 (line in Coconut source)


_coconut_typevar_A_5 = _coconut.typing.TypeVar("_coconut_typevar_A_5", infer_variance=True)  #837 (line in Coconut source)
if TYPE_CHECKING:  #837 (line in Coconut source)
    class _coconut_data_fields_Req(_coconut.typing.Tuple['ReaderT[HttpConfig, IO, _coconut_typevar_A_5]'], _coconut.data_fields, _coconut.typing.Generic[_coconut_typevar_A_5]):  #837 (line in Coconut source)
        __match_args__ = ('unReq',)  #837 (line in Coconut source)
        def __new__(cls, unReq: 'ReaderT[HttpConfig, IO, _coconut_typevar_A_5]'):  #837 (line in Coconut source)
            return _coconut.tuple.__new__(cls)  #837 (line in Coconut source)
        @_coconut.property  #837 (line in Coconut source)
        def unReq(self) -> 'ReaderT[HttpConfig, IO, _coconut_typevar_A_5]':  #837 (line in Coconut source)
            raise _coconut.NotImplementedError()  #837 (line in Coconut source)
else:  #837 (line in Coconut source)
    class _coconut_data_fields_Req(_coconut.NamedTuple("Req", [("unReq", 'ReaderT[HttpConfig, IO, _coconut_typevar_A_5]')]), _coconut.typing.Generic[_coconut_typevar_A_5]):  #837 (line in Coconut source)
        __slots__ = ()  #837 (line in Coconut source)
class Req(_coconut_data_fields_Req[_coconut_typevar_A_5], MonadNewtype[_coconut_typevar_A_5], _coconut.typing.Generic[_coconut_typevar_A_5]):  #837 (line in Coconut source)
    """
    newtype Req a
    -- a monad that makes requests with an HttpConfig, for programs that don't
    --  have one of their own
    """  #842 (line in Coconut source)

    __slots__ = ()  #837 (line in Coconut source)
    _coconut_is_data = True  #837 (line in Coconut source)
    __match_args__ = ('unReq',)  #837 (line in Coconut source)
    __add__ = _coconut.data_add  # type: _coconut.typing.Any  #837 (line in Coconut source)
    __mul__ = _coconut.data_mul  # type: _coconut.typing.Any  #837 (line in Coconut source)
    __rmul__ = _coconut.data_rmul  # type: _coconut.typing.Any  #837 (line in Coconut source)
    __ne__ = _coconut.object.__ne__  #837 (line in Coconut source)
    def __eq__(self, other):  #837 (line in Coconut source)
        return _coconut_fields_eq(self, other) if self.__class__ is other.__class__ or not _coconut.isinstance(other, _coconut.tuple) else False  #837 (line in Coconut source)
    def __hash__(self):  #837 (line in Coconut source)
        return _coconut.hash((self.__class__, _coconut_fields_hash(self)))  #837 (line in Coconut source)
    if not TYPE_CHECKING:  #837 (line in Coconut source)
        unReq: ReaderT[HttpConfig, IO, _coconut_typevar_A_5]  #837 (line in Coconut source)
        _make = _coconut.classmethod(_coconut.data_fields_make)  #837 (line in Coconut source)
        _replace = _coconut.data_fields_replace  #837 (line in Coconut source)
        _asdict = _coconut.data_fields_asdict  #837 (line in Coconut source)
        __repr__ = _coconut.data_fields_repr  #837 (line in Coconut source)
        __replace__ = _coconut.data_copy_replace  #837 (line in Coconut source)
        __class_getitem__ = _coconut.typing.Generic.__dict__.get("__class_getitem__")  #837 (line in Coconut source)
        if _coconut.namedtuple_fields_use_overrides: (unReq,) = _coconut.data_field_getters(1)  #837 (line in Coconut source)
        __reduce__ = _coconut_data_reduce  #837 (line in Coconut source)
        __reduce_ex__ = _coconut.object.__reduce_ex__  #837 (line in Coconut source)
        __reversed__ = _coconut.data_reversed  #837 (line in Coconut source)
        __iter_getitem__ = None  #837 (line in Coconut source)

    @staticmethod  #844 (line in Coconut source)
    @_coconut_tco  #845 (line in Coconut source)
    def __handleHttpException__(exc: HttpException) -> Req[T.Any]:  #845 (line in Coconut source)
        return _coconut_tail_call_of(Req.over)(  #845 (line in Coconut source)
            liftIO(throwIO(exc)))  #846 (line in Coconut source)


    @staticmethod  #849 (line in Coconut source)
    @_coconut_tco  #850 (line in Coconut source)
    def __getHttpConfig__() -> Req[HttpConfig]:  #850 (line in Coconut source)
        return _coconut_tail_call_of(Req.over)(ask)  #850 (line in Coconut source)



    if not TYPE_CHECKING: _coconut_lazy_annotate_namespace(_coconut.locals(), _coconut.globals(), data_fields=('unReq',))  #850 (line in Coconut source)

_coconut_typevar_A_6 = _coconut.typing.TypeVar("_coconut_typevar_A_6", infer_variance=True)  #853 (line in Coconut source)

@_coconut_tco  #856 (line in Coconut source)
def runReq(config: HttpConfig, m: Req[_coconut_typevar_A_6]) -> IO[_coconut_typevar_A_6]:  #853 (line in Coconut source)
    """
    runReq :: MonadIO m => HttpConfig -> Req a -> m a
    """  #856 (line in Coconut source)
    return _coconut_tail_call_of(runReaderT)(Req.resolve(m).unReq, config)  #857 (line in Coconut source)


# Making requests:


if not TYPE_CHECKING: _coconut_lazy_annotate_def(runReq)  #853 (line in Coconut source)


_coconut_typevar_A_7 = _coconut.typing.TypeVar("_coconut_typevar_A_7", infer_variance=True)  #863 (line in Coconut source)

@_coconut_tco  #873 (line in Coconut source)
def req(  #863 (line in Coconut source)
    verb: HttpMethod,  #864 (line in Coconut source)
    url: Url,  #865 (line in Coconut source)
    body: HttpBody,  #866 (line in Coconut source)
    response: HttpResponse[_coconut_typevar_A_7],  #867 (line in Coconut source)
    options: Option=Option()  #868 (line in Coconut source)
    ) -> Req[L.Response[_coconut_typevar_A_7]]:  #869 (line in Coconut source)
    """
    req :: (MonadHttp m, HttpMethod method, HttpBody body, HttpResponse response) => method -> Url scheme -> body -> Proxy response -> Option scheme -> m response
    -- in Req, or any other MonadHttp
    """  #873 (line in Coconut source)
    return _coconut_tail_call_of(reqCb)(verb, url, body, response, options, pure)  #874 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(req)  #863 (line in Coconut source)


_coconut_typevar_A_8 = _coconut.typing.TypeVar("_coconut_typevar_A_8", infer_variance=True)  #877 (line in Coconut source)

@_coconut_tco  #887 (line in Coconut source)
def reqBr(  #877 (line in Coconut source)
    verb: HttpMethod,  #878 (line in Coconut source)
    url: Url,  #879 (line in Coconut source)
    body: HttpBody,  #880 (line in Coconut source)
    options: Option,  #881 (line in Coconut source)
    respond: _coconut.typing.Callable[[L.Response[L.BodyReader]], IO[_coconut_typevar_A_8]]  #882 (line in Coconut source)
    ) -> Req[_coconut_typevar_A_8]:  #883 (line in Coconut source)
    """
    reqBr :: (MonadHttp m, HttpMethod method, HttpBody body) => method -> Url scheme -> body -> Option scheme -> (L.Response L.BodyReader -> IO a) -> m a
    -- req, with a function of the response while its body is still being received
    """  #887 (line in Coconut source)
    return _coconut_tail_call_of(req_)(verb, url, body, options, _coconut_partial(_handler, respond))  #888 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reqBr)  #877 (line in Coconut source)


_coconut_typevar_A_9 = _coconut.typing.TypeVar("_coconut_typevar_A_9", infer_variance=True)  #891 (line in Coconut source)

@_coconut_tco  #902 (line in Coconut source)
def reqCb(  #891 (line in Coconut source)
    verb: HttpMethod,  #892 (line in Coconut source)
    url: Url,  #893 (line in Coconut source)
    body: HttpBody,  #894 (line in Coconut source)
    response: HttpResponse[_coconut_typevar_A_9],  #895 (line in Coconut source)
    options: Option,  #896 (line in Coconut source)
    adjust: _coconut.typing.Callable[[L.Request], T.Any]  #897 (line in Coconut source)
    ) -> Req[L.Response[_coconut_typevar_A_9]]:  #898 (line in Coconut source)
    """
    reqCb :: (MonadHttp m, HttpMethod method, HttpBody body, HttpResponse response) => method -> Url scheme -> body -> Proxy response -> Option scheme -> (L.Request -> m L.Request) -> m response
    -- req, with an action that has the last word on the request
    """  #902 (line in Coconut source)
    return _coconut_tail_call_of(req_)(  #903 (line in Coconut source)
        verb,  #904 (line in Coconut source)
        url,  #905 (line in Coconut source)
        body,  #906 (line in Coconut source)
        mconcat([options, *map(_coconut_partial(header, "Accept"), response.acceptHeader)]),  #907 (line in Coconut source)
        lambda request, manager: (bind)(adjust(request),  #908 (line in Coconut source)
            (_coconut_complex_partial(_handler, {0: response.getHttpResponse, 2: manager}, 3, ()))))  #909 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(reqCb)  #891 (line in Coconut source)


_coconut_typevar_A_10 = _coconut.typing.TypeVar("_coconut_typevar_A_10", infer_variance=True)  #914 (line in Coconut source)

@_coconut_tco  #924 (line in Coconut source)
def req_(  #914 (line in Coconut source)
    verb: HttpMethod,  #915 (line in Coconut source)
    url: Url,  #916 (line in Coconut source)
    body: HttpBody,  #917 (line in Coconut source)
    options: Option,  #918 (line in Coconut source)
    use: _coconut.typing.Callable[[L.Request, L.Manager], T.Any]  #919 (line in Coconut source)
    ) -> Req[_coconut_typevar_A_10]:  #920 (line in Coconut source)
    """
    req' :: (MonadHttp m, HttpMethod method, HttpBody body) => method -> Url scheme -> body -> Option scheme -> (L.Request -> L.Manager -> m a) -> m a
    -- an action with the request, and the manager to send it with
    """  #924 (line in Coconut source)
    checked = _checked(verb, url, body, (asTypeOf)(options, Option()))  #925 (line in Coconut source)
    return _coconut_tail_call_of((bind))(getHttpConfig, (lambda config: (bind)(liftIO(  #926 (line in Coconut source)
        _finalized(checked, _request(config, verb, url, body, checked))),  #927 (line in Coconut source)
        (lambda request: withReqManager(_coconut_partial(use, request))))))  #928 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(req_)  #914 (line in Coconut source)


def _checked(  #931 (line in Coconut source)
    verb: HttpMethod,  #932 (line in Coconut source)
    url: Url,  #933 (line in Coconut source)
    body: HttpBody,  #934 (line in Coconut source)
    options: Option  #935 (line in Coconut source)
    ) -> Option:  #936 (line in Coconut source)
    """The options, if what Haskell's types would check is right."""  #937 (line in Coconut source)
    if not verb.allowsBody and not (_coconut.isinstance)(body, NoReqBody):  #938 (line in Coconut source)
        raise TypeError(  #939 (line in Coconut source)
            f"a {verb.httpMethodName.decode()} request can't have a body")  #940 (line in Coconut source)
    if options.optionNeedsHttps and url.urlScheme != Https():  #942 (line in Coconut source)
        raise ValueError("this way to log in needs https (see basicAuthUnsafe)")  #943 (line in Coconut source)
    return options  #944 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_checked)  #931 (line in Coconut source)


@_coconut_tco  #947 (line in Coconut source)
def _finalized(options: Option, request: L.Request) -> IO[L.Request]:  #947 (line in Coconut source)
    return _coconut_tail_call_of(maybe)(IO.__pure__(request), lambda auth: auth(request), options.optionAuth)  #948 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_finalized)  #947 (line in Coconut source)


@_coconut_tco  #951 (line in Coconut source)
def _request(  #951 (line in Coconut source)
    config: HttpConfig,  #952 (line in Coconut source)
    verb: HttpMethod,  #953 (line in Coconut source)
    url: Url,  #954 (line in Coconut source)
    body: HttpBody,  #955 (line in Coconut source)
    options: Option  #956 (line in Coconut source)
    ) -> L.Request:  #957 (line in Coconut source)
    """What each of them says about the request, where the options go last."""  #958 (line in Coconut source)
    secure = url.urlScheme == Https()  #959 (line in Coconut source)
    changed = options.optionRequest(L.Request(  #960 (line in Coconut source)
        method=verb.httpMethodName,  #961 (line in Coconut source)
        secure=secure,  #962 (line in Coconut source)
        host=urlEncode(False, url.urlHost.encode()),  #963 (line in Coconut source)
        port=443 if secure else 80,  #964 (line in Coconut source)
        path="".join(["/" + _coconut_obj for _coconut_obj in url.urlPath]).encode(),  #965 (line in Coconut source)
        requestHeaders=[(hContentType, tp) for tp in body.getRequestContentType()],  #966 (line in Coconut source)
        requestBody=body.getRequestBody(),  #967 (line in Coconut source)
        proxy=config.httpConfigProxy,  #968 (line in Coconut source)
        redirectCount=config.httpConfigRedirectCount,  #969 (line in Coconut source)
        requestManagerOverride=config.httpConfigAltManager))  #970 (line in Coconut source)
    return _coconut_tail_call_of(changed._replace)(  #972 (line in Coconut source)
        queryString=renderQuery(True, queryTextToQuery(options.optionQuery)),  #973 (line in Coconut source)
        requestHeaders=nubBy(lambda a, b: a[0] == b[0], changed.requestHeaders))  #974 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_request)  #951 (line in Coconut source)


@_coconut_tco  #978 (line in Coconut source)
def withReqManager(func: _coconut.typing.Callable[[L.Manager], T.Any]) -> T.Any:  #978 (line in Coconut source)
    """
    withReqManager :: MonadIO m => (L.Manager -> m a) -> m a
    -- with the manager that all requests share
    """  #982 (line in Coconut source)
    return _coconut_tail_call_of((bind))(liftIO(getGlobalManager), func)  #983 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(withReqManager)  #978 (line in Coconut source)


@_coconut_tco  #986 (line in Coconut source)
def _handler(  #986 (line in Coconut source)
    respond: _coconut.typing.Callable[[L.Response[L.BodyReader]], IO[T.Any]],  #987 (line in Coconut source)
    request: L.Request,  #988 (line in Coconut source)
    manager: L.Manager  #989 (line in Coconut source)
    ) -> T.Any:  #990 (line in Coconut source)
    return _coconut_tail_call_of((bind))((bind)(getHttpConfig, (lambda config: liftIO(  #991 (line in Coconut source)
        try_(_sent(config, respond, request, manager), HttpException)))),  #992 (line in Coconut source)
        _coconut_partial(either, handleHttpException, pure))  #993 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_handler)  #986 (line in Coconut source)


@_coconut_tco  #996 (line in Coconut source)
def _sent(  #996 (line in Coconut source)
    config: HttpConfig,  #997 (line in Coconut source)
    respond: _coconut.typing.Callable[[L.Response[L.BodyReader]], IO[T.Any]],  #998 (line in Coconut source)
    request: L.Request,  #999 (line in Coconut source)
    manager: L.Manager  #1000 (line in Coconut source)
    ) -> IO[T.Any]:  #1001 (line in Coconut source)
    @_coconut_tco  #1002 (line in Coconut source)
    def _coconut_lambda_0(e: L.HttpException):  #1003 (line in Coconut source)
        return _coconut_tail_call_of(throwIO)(VanillaHttpException(e))  #1003 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_0, None, lambda: {"L": lambda: L})  #1002 (line in Coconut source)



    return _coconut_tail_call_of(handle)((_coconut_lambda_0),  #1002 (line in Coconut source)
        bracket(  #1004 (line in Coconut source)
            newIORef(nothing),  #1005 (line in Coconut source)
            lambda opened: (bind)(readIORef(opened), _coconut_partial(mapM_, L.responseClose)),  #1006 (line in Coconut source)
            lambda opened: (bind)(_opened(config, request, manager, opened),  #1007 (line in Coconut source)
                (_coconut_partial(_previewed, config, respond, request)))))  #1008 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_sent)  #996 (line in Coconut source)


@_coconut_tco  #1014 (line in Coconut source)
def _opened(  #1014 (line in Coconut source)
    config: HttpConfig,  #1015 (line in Coconut source)
    request: L.Request,  #1016 (line in Coconut source)
    manager: L.Manager,  #1017 (line in Coconut source)
    opened: T.Any  #1018 (line in Coconut source)
    ) -> IO[L.Response[L.BodyReader]]:  #1019 (line in Coconut source)
    """The first response that doesn't have to be asked for again. opened has the one that's open, to close it."""  #1020 (line in Coconut source)
    _coconut_where_policy_0 = config.httpConfigRetryPolicy  #1026 (line in Coconut source)
    def _coconut_lambda_builder_0(_coconut_lambda_locals_0, _coconut_lambda_refs_0):  #1027 (line in Coconut source)
        if TYPE_CHECKING:  #1027 (line in Coconut source)
            status = _coconut.typing.cast(_coconut.typing.Any, None)  #1027 (line in Coconut source)
        else:  #1027 (line in Coconut source)
            try: status = _coconut_lambda_locals_0['status'] if 'status' in _coconut_lambda_locals_0 else _coconut_lambda_refs_0()[0]()  #1027 (line in Coconut source)
            except _coconut.NameError: pass  #1027 (line in Coconut source)
        @_coconut_tco  #1027 (line in Coconut source)
        def _coconut_lambda_1(e: Exception):  #1030 (line in Coconut source)
            return _coconut_tail_call_of(pure)(  #1030 (line in Coconut source)
                        config.httpConfigRetryJudgeException(status, e))  #1031 (line in Coconut source)
        if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_1, None,  #1027 (line in Coconut source)
                lambda: {"Exception": lambda: Exception})  #1030 (line in Coconut source)




        return _coconut_lambda_1  #1027 (line in Coconut source)
    _coconut_where_handlers_0: T.Any = [  #1027 (line in Coconut source)
        *skipAsyncExceptions,  #1028 (line in Coconut source)
        lambda status: Handler(_coconut_lambda_builder_0(_coconut.locals(), TYPE_CHECKING or  #1029 (line in Coconut source)
                (lambda: (lambda: status, ))))]  #1031 (line in Coconut source)
    _coconut_where_open_next_0 = (  #1035 (line in Coconut source)
        (bind)(  #1040 (line in Coconut source)
        (bind)(  #1039 (line in Coconut source)
        (bind)(  #1038 (line in Coconut source)
        (bind)(  #1037 (line in Coconut source)
        readIORef(opened),  #1036 (line in Coconut source)
        _coconut_partial(mapM_, L.responseClose)),  #1037 (line in Coconut source)
        (lambda _: writeIORef(opened, nothing))),  #1038 (line in Coconut source)
        (lambda _: L.responseOpen(request, manager))),  #1039 (line in Coconut source)
        (lambda r: writeIORef(opened, Just(r)).__fmap__(lambda _: r))))  #1040 (line in Coconut source)


    return _coconut_tail_call_of(retrying)(  #1021 (line in Coconut source)
        _coconut_where_policy_0, lambda status, r: pure(config.httpConfigRetryJudge(status, r)),  #1023 (line in Coconut source)
        lambda _: recovering(_coconut_where_policy_0, _coconut_where_handlers_0, lambda _: mask_(_coconut_where_open_next_0)))  #1024 (line in Coconut source)

if not TYPE_CHECKING: _coconut_lazy_annotate_def(_opened)  #1014 (line in Coconut source)


@do  #1044 (line in Coconut source)
@_coconut_lazy_annotated  #1045 (line in Coconut source)
async def _previewed(  #1045 (line in Coconut source)
    config: HttpConfig,  #1046 (line in Coconut source)
    respond: _coconut.typing.Callable[[L.Response[L.BodyReader]], IO[T.Any]],  #1047 (line in Coconut source)
    request: L.Request,  #1048 (line in Coconut source)
    response: L.Response[L.BodyReader]  #1049 (line in Coconut source)
    ) -> IO[T.Any]:  #1050 (line in Coconut source)
    """Checks the response with the start of its body, and then gives it, with all of it."""  #1051 (line in Coconut source)
    preview, rest = await _read_start(  #1052 (line in Coconut source)
        response.responseBody, config.httpConfigBodyPreviewLength)  #1053 (line in Coconut source)
    pieces = await newIORef([preview, rest])  #1055 (line in Coconut source)
    whole = response._replace(responseBody=_after(pieces, response.responseBody))  #1056 (line in Coconut source)
    await config.httpConfigOnResponse(request, whole, preview)  #1057 (line in Coconut source)
    await mapM_(  #1058 (line in Coconut source)
        lambda content: throwIO(L.HttpExceptionRequest(request, content)),  #1059 (line in Coconut source)
        config.httpConfigCheckResponse(request, whole, preview))  #1060 (line in Coconut source)
    limited = await maybe(  #1062 (line in Coconut source)
        IO.__pure__(whole), _coconut_partial(_limited, whole), config.httpConfigMaxResponseBodySize)  #1063 (line in Coconut source)
    return respond(limited)  #1065 (line in Coconut source)



@_coconut_tco  #1068 (line in Coconut source)
def _read_start(  #1068 (line in Coconut source)
    reader: L.BodyReader,  #1069 (line in Coconut source)
    size: int,  #1070 (line in Coconut source)
    so_far: bytes=b""  #1071 (line in Coconut source)
    ) -> IO[(_coconut.typing.Tuple[bytes, bytes])]:  #1072 (line in Coconut source)
    """The first size bytes, and what was read after them."""  #1073 (line in Coconut source)
    if len(so_far) >= size:  #1074 (line in Coconut source)
        return _coconut_tail_call_of(IO.__pure__)((so_far[:size], so_far[size:]))  #1074 (line in Coconut source)
    return _coconut_tail_call_of(reader.__bind__)(  #1074 (line in Coconut source)
        lambda chunk: _read_start(reader, size, so_far + chunk) if chunk else IO.__pure__(  #1075 (line in Coconut source)
            (so_far, b"")))  #1076 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_read_start)  #1068 (line in Coconut source)


@_coconut_tco  #1081 (line in Coconut source)
def _after(pieces: T.Any, reader: L.BodyReader) -> L.BodyReader:  #1081 (line in Coconut source)
    """A reader of these pieces, and then of what the other one has."""  #1082 (line in Coconut source)
    @_coconut_tco  #1083 (line in Coconut source)
    def _coconut_lambda_2(left: _coconut.typing.Sequence[bytes]):  #1083 (line in Coconut source)
        if left:  #1084 (line in Coconut source)
            return _coconut_tail_call_of(writeIORef(pieces, left[1:]).__bind__)(  #1084 (line in Coconut source)
                    lambda _: IO.__pure__(left[0]) if left[0] else _after(pieces, reader))  #1085 (line in Coconut source)
        return reader  #1084 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_2, None, lambda: {"_coconut": lambda: _coconut, "bytes": lambda: bytes})  #1083 (line in Coconut source)



    return _coconut_tail_call_of(readIORef(pieces).__bind__)(_coconut_lambda_2)  #1083 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_after)  #1081 (line in Coconut source)


@_coconut_tco  #1092 (line in Coconut source)
def _limited(  #1092 (line in Coconut source)
    response: L.Response[L.BodyReader],  #1093 (line in Coconut source)
    size: int  #1094 (line in Coconut source)
    ) -> IO[L.Response[L.BodyReader]]:  #1095 (line in Coconut source)
    return _coconut_tail_call_of(newIORef(0).__fmap__)(lambda seen: response._replace(  #1096 (line in Coconut source)
        responseBody=response.responseBody.__bind__(_coconut_partial(_counted, seen, size))))  #1097 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_limited)  #1092 (line in Coconut source)


@_coconut_tco  #1101 (line in Coconut source)
def _counted(seen: T.Any, size: int, chunk: bytes) -> IO[bytes]:  #1101 (line in Coconut source)
    @_coconut_tco  #1102 (line in Coconut source)
    def _coconut_lambda_3(n: int):  #1102 (line in Coconut source)
        if n + len(chunk) > size:  #1104 (line in Coconut source)
            return _coconut_tail_call_of(throwIO)(ResponseBodyTooLargeException(size))  #1103 (line in Coconut source)
        return _coconut_tail_call_of(writeIORef(seen, n + len(chunk)).__fmap__)(lambda _: chunk)  #1105 (line in Coconut source)
    if not TYPE_CHECKING: _coconut_lazy_annotate_def(_coconut_lambda_3, None, lambda: {"int": lambda: int})  #1102 (line in Coconut source)



    return _coconut_tail_call_of(readIORef(seen).__bind__)(_coconut_lambda_3)  #1102 (line in Coconut source)


if not TYPE_CHECKING: _coconut_lazy_annotate_def(_counted)  #1101 (line in Coconut source)


__all__ = [  #1109 (line in Coconut source)
    "GET",  #1110 (line in Coconut source)
    "POST",  #1111 (line in Coconut source)
    "HEAD",  #1112 (line in Coconut source)
    "PUT",  #1113 (line in Coconut source)
    "DELETE",  #1114 (line in Coconut source)
    "TRACE",  #1115 (line in Coconut source)
    "CONNECT",  #1116 (line in Coconut source)
    "OPTIONS",  #1117 (line in Coconut source)
    "PATCH",  #1118 (line in Coconut source)
    "FormUrlEncodedParam",  #1119 (line in Coconut source)
    "ignoreResponse",  #1120 (line in Coconut source)
    "bsResponse",  #1121 (line in Coconut source)
    "lbsResponse",  #1122 (line in Coconut source)
    "defaultHttpConfig",  #1123 (line in Coconut source)
    "getHttpConfig",  #1124 (line in Coconut source)
    "HttpException",  #1125 (line in Coconut source)
    "VanillaHttpException",  #1126 (line in Coconut source)
    "JsonHttpException",  #1127 (line in Coconut source)
    "ResponseBodyTooLargeException",  #1128 (line in Coconut source)
    "isStatusCodeException",  #1129 (line in Coconut source)
    "HttpMethod",  #1130 (line in Coconut source)
    "Scheme",  #1131 (line in Coconut source)
    "Http",  #1132 (line in Coconut source)
    "Https",  #1133 (line in Coconut source)
    "Url",  #1134 (line in Coconut source)
    "rawPiece",  #1135 (line in Coconut source)
    "http",  #1136 (line in Coconut source)
    "https",  #1137 (line in Coconut source)
    "renderUrl",  #1138 (line in Coconut source)
    "useHttpURI",  #1139 (line in Coconut source)
    "useHttpsURI",  #1140 (line in Coconut source)
    "useURI",  #1141 (line in Coconut source)
    "urlQ",  #1142 (line in Coconut source)
    "Option",  #1143 (line in Coconut source)
    "queryParam",  #1144 (line in Coconut source)
    "param",  #1145 (line in Coconut source)
    "queryFlag",  #1146 (line in Coconut source)
    "queryParamToList",  #1147 (line in Coconut source)
    "formToQuery",  #1148 (line in Coconut source)
    "header",  #1149 (line in Coconut source)
    "attachHeader",  #1150 (line in Coconut source)
    "headerRedacted",  #1151 (line in Coconut source)
    "cookieJar",  #1152 (line in Coconut source)
    "customAuth",  #1153 (line in Coconut source)
    "basicAuth",  #1154 (line in Coconut source)
    "basicAuthUnsafe",  #1155 (line in Coconut source)
    "basicProxyAuth",  #1156 (line in Coconut source)
    "oAuth1",  #1157 (line in Coconut source)
    "oAuth2Bearer",  #1158 (line in Coconut source)
    "oAuth2Token",  #1159 (line in Coconut source)
    "port",  #1160 (line in Coconut source)
    "decompress",  #1161 (line in Coconut source)
    "responseTimeout",  #1162 (line in Coconut source)
    "httpVersion",  #1163 (line in Coconut source)
    "HttpBody",  #1164 (line in Coconut source)
    "NoReqBody",  #1165 (line in Coconut source)
    "ReqBodyJson",  #1166 (line in Coconut source)
    "ReqBodyFile",  #1167 (line in Coconut source)
    "ReqBodyBs",  #1168 (line in Coconut source)
    "ReqBodyLbs",  #1169 (line in Coconut source)
    "ReqBodyUrlEnc",  #1170 (line in Coconut source)
    "ReqBodyMultipart",  #1171 (line in Coconut source)
    "reqBodyMultipart",  #1172 (line in Coconut source)
    "HttpResponse",  #1173 (line in Coconut source)
    "jsonResponse",  #1174 (line in Coconut source)
    "responseBody",  #1175 (line in Coconut source)
    "responseStatusCode",  #1176 (line in Coconut source)
    "responseStatusMessage",  #1177 (line in Coconut source)
    "responseHeader",  #1178 (line in Coconut source)
    "responseCookieJar",  #1179 (line in Coconut source)
    "HttpConfig",  #1180 (line in Coconut source)
    "MonadHttp",  #1181 (line in Coconut source)
    "handleHttpException",  #1182 (line in Coconut source)
    "Req",  #1183 (line in Coconut source)
    "runReq",  #1184 (line in Coconut source)
    "req",  #1185 (line in Coconut source)
    "reqBr",  #1186 (line in Coconut source)
    "reqCb",  #1187 (line in Coconut source)
    "req_",  #1188 (line in Coconut source)
    "withReqManager"]  #1189 (line in Coconut source)
